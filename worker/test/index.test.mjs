// Tests hors-ligne du relais : `node --test worker/test` (fetch est simulé).
import assert from "node:assert/strict";
import { afterEach, beforeEach, test } from "node:test";

import worker, {
  buildGradedMessages,
  buildHealthMessages,
  buildListingMessages,
  filterJobs,
  flattenSnapshot,
  formatAge,
  handleCommand,
  matchesQuery,
} from "../src/index.js";

const ENV = {
  TELEGRAM_BOT_TOKEN: "123:abc",
  TELEGRAM_CHAT_ID: "42",
  GITHUB_TOKEN: "ghp_test",
  WEBHOOK_SECRET: "s3cret",
  GITHUB_REPO: "me/internship-bot",
};

const SNAPSHOT = {
  version: 1,
  updated_at: new Date(Date.now() - 30 * 60000).toISOString(),
  companies: {
    Datadog: {
      jobs: [
        { job_id: "1", title: "Software Engineering Intern", location: "Paris, France", url: "https://x/1" },
        { job_id: "2", title: "Software Engineering Intern", location: "Madrid, Spain", url: "https://x/2" },
      ],
    },
    Stripe: { jobs: [{ job_id: "3", title: "Software Engineer, Intern", location: "London", url: "https://x/3" }] },
  },
};

let calls;
let routes;

beforeEach(() => {
  calls = [];
  routes = [];
  globalThis.fetch = async (url, init = {}) => {
    calls.push({ url: String(url), init });
    for (const [pattern, handler] of routes) {
      if (String(url).includes(pattern)) return handler(url, init);
    }
    if (String(url).includes("api.telegram.org")) return Response.json({ ok: true });
    return new Response("not found", { status: 404 });
  };
});

afterEach(() => {
  delete globalThis.fetch;
});

const telegramTexts = () =>
  calls.filter((c) => c.url.includes("/sendMessage")).map((c) => JSON.parse(c.init.body).text);

function update(text, chatId = 42) {
  return new Request("https://relay.example/telegram", {
    method: "POST",
    headers: { "X-Telegram-Bot-Api-Secret-Token": "s3cret", "Content-Type": "application/json" },
    body: JSON.stringify({ message: { text, chat: { id: chatId } } }),
  });
}

async function dispatch(request) {
  const pending = [];
  const res = await worker.fetch(request, ENV, { waitUntil: (p) => pending.push(p) });
  await Promise.all(pending);
  return res;
}

test("rejette un appel sans le secret du webhook", async () => {
  const req = new Request("https://relay.example/telegram", { method: "POST", body: "{}" });
  const res = await dispatch(req);
  assert.equal(res.status, 403);
  assert.equal(calls.length, 0);
});

test("ignore en silence les messages d'un autre utilisateur", async () => {
  const res = await dispatch(update("/offres", 999));
  assert.equal(res.status, 200);
  assert.equal(calls.length, 0);
});

test("/offres renvoie la liste depuis current.json (branche state)", async () => {
  routes.push(["contents/current.json?ref=state", () => Response.json(SNAPSHOT)]);
  await dispatch(update("/offres"));
  const ghCall = calls.find((c) => c.url.includes("current.json"));
  assert.equal(ghCall.init.headers.Authorization, "Bearer ghp_test");
  const [text] = telegramTexts();
  assert.match(text, /3 offre\(s\) ouverte\(s\)/);
  assert.match(text, /<b>Datadog<\/b> \(2\)/);
  assert.match(text, /il y a 30 min/);
});

test("/offres paris filtre sans tenir compte des accents ni de la casse", async () => {
  routes.push(["current.json", () => Response.json(SNAPSHOT)]);
  await dispatch(update("/offres PARÍS"));
  const [text] = telegramTexts();
  assert.match(text, /1 offre\(s\)/);
  assert.match(text, /filtre « PARÍS » : 1\/3/);
  assert.doesNotMatch(text, /Madrid/);
});

const SUPA_ENV = { ...ENV, SUPABASE_URL: "https://proj.supabase.co/", SUPABASE_KEY: "sb_secret_test" };

const GOLD = [
  { liste: "accessible", entreprise: "Planisware", titre: "Stage IA", lieu: "Paris, France", interet: 4, competences: 3, realisme: 5, url: "https://p/1?a=1&b=2" },
  { liste: "tentable", entreprise: "Waymo", titre: "ML <Intern>", lieu: "San Francisco", interet: 5, competences: 4, realisme: 2, url: "https://w/1" },
];

async function dispatchSupa(text) {
  const pending = [];
  await worker.fetch(update(text), SUPA_ENV, { waitUntil: (p) => pending.push(p) });
  await Promise.all(pending);
}

test("/offres : liste notée de Supabase, trois notes séparées, sans current.json", async () => {
  routes.push(["supabase.co/rest/v1/gold_a_postuler", () => Response.json(GOLD)]);
  await dispatchSupa("/offres");
  const supa = calls.filter((c) => c.url.includes("supabase.co"));
  assert.equal(supa.length, 1);
  assert.match(supa[0].url, /^https:\/\/proj\.supabase\.co\/rest\/v1\/gold_a_postuler\?.*order=position&limit=1000&offset=0$/);
  assert.equal(supa[0].init.headers.apikey, "sb_secret_test");
  assert.equal(supa[0].init.headers.Authorization, undefined); // clé sb_secret_ : apikey seul
  assert.ok(!calls.some((c) => c.url.includes("current.json")));
  const [text] = telegramTexts();
  assert.match(text, /2 offre\(s\) à postuler/);
  assert.ok(text.includes('<a href="https://p/1?a=1&amp;b=2">Stage IA</a> — Paris, France (I4 · C3 · R5)'));
  assert.ok(text.includes("ML &lt;Intern&gt;</a> — San Francisco (I5 · C4 · R2)"));
  assert.ok(text.indexOf("Accessibles") < text.indexOf("Planisware"));
  assert.ok(text.indexOf("Planisware") < text.indexOf("À tenter"));
  assert.ok(text.indexOf("À tenter") < text.indexOf("Waymo"));
});

test("/offres paris filtre la liste notée", async () => {
  routes.push(["gold_a_postuler", () => Response.json(GOLD)]);
  await dispatchSupa("/offres paris");
  const [text] = telegramTexts();
  assert.match(text, /filtre « paris » : 1\/2/);
  assert.doesNotMatch(text, /Waymo/);
});

test("/offres : liste notée vide -> message clair, pas de retour à la liste brute", async () => {
  routes.push(["gold_a_postuler", () => Response.json([])]);
  await dispatchSupa("/offres");
  assert.match(telegramTexts()[0], /0 offre\(s\) à postuler[\s\S]*Aucune offre ne correspond/);
  assert.ok(!calls.some((c) => c.url.includes("current.json")));
});

test("/offres lit toutes les pages au-delà de 1000 offres", async () => {
  const page = Array.from({ length: 1000 }, () => GOLD[0]);
  routes.push(["offset=0", () => Response.json(page)]);
  routes.push(["offset=1000", () => Response.json([GOLD[1]])]);
  await dispatchSupa("/offres waymo");
  assert.match(telegramTexts()[0], /1\/1001/);
});

test("/offres : base injoignable -> liste brute avec avertissement", async () => {
  routes.push(["current.json", () => Response.json(SNAPSHOT)]);
  routes.push(["supabase.co", () => new Response("paused", { status: 540 })]);
  await dispatchSupa("/offres");
  const [text] = telegramTexts();
  assert.match(text, /3 offre\(s\) ouverte\(s\)/);
  assert.match(text, /base des notes injoignable/);
});

test("liste notée : découpage à 4096 caractères sans perdre d'offre", () => {
  const jobs = Array.from({ length: 300 }, (_, i) => ({
    company: `C${i}`, title: "x".repeat(100), location: "Paris", url: `https://x/${i}`,
    list: i < 150 ? "accessible" : "tentable", grades: [3, 3, 3],
  }));
  const messages = buildGradedMessages(jobs, "");
  assert.ok(messages.length > 1);
  for (const m of messages) assert.ok(m.length <= 4096);
  assert.equal(messages.join("\n").match(/• <b>C/g).length, 300);
});

test("/offres sans base configurée : aucun appel Supabase", async () => {
  routes.push(["current.json", () => Response.json(SNAPSHOT)]);
  await dispatch(update("/offres"));
  assert.ok(!calls.some((c) => c.url.includes("supabase")));
  assert.doesNotMatch(telegramTexts()[0], /masquée|injoignable/);
});

test("/offres sans liste encore créée", async () => {
  await dispatch(update("/offres"));
  assert.match(telegramTexts()[0], /pas encore/);
});

test("/refresh déclenche le workflow avec --send-all", async () => {
  routes.push(["runs?status=", () => Response.json({ total_count: 0 })]);
  routes.push(["/dispatches", () => new Response(null, { status: 204 })]);
  await dispatch(update("/refresh"));
  const call = calls.find((c) => c.url.includes("/dispatches"));
  assert.equal(call.init.method, "POST");
  assert.deepEqual(JSON.parse(call.init.body), { ref: "main", inputs: { args: "--send-all" } });
  assert.match(telegramTexts()[0], /Recherche lancée/);
});

test("/refresh ne relance pas si une recherche tourne déjà", async () => {
  routes.push(["status=in_progress", () => Response.json({ total_count: 1 })]);
  routes.push(["status=queued", () => Response.json({ total_count: 0 })]);
  await dispatch(update("/refresh"));
  assert.ok(!calls.some((c) => c.url.includes("/dispatches")));
  assert.match(telegramTexts()[0], /déjà en cours/);
});

test("erreur GitHub : message clair renvoyé sur Telegram", async () => {
  routes.push(["runs?status=", () => new Response("bad", { status: 401 })]);
  await dispatch(update("/refresh"));
  assert.match(telegramTexts()[0], /GITHUB_TOKEN invalide/);
});

test("commande inconnue -> aide ; /offres@MonBot reconnu", async () => {
  await handleCommand("bonjour", ENV);
  assert.match(telegramTexts()[0], /\/offres/);
  routes.push(["current.json", () => Response.json(SNAPSHOT)]);
  await handleCommand("/offres@Alertes_bot", ENV);
  assert.match(telegramTexts()[1], /3 offre/);
});

test("/setup exige la clé et branche le webhook avec le secret", async () => {
  let res = await worker.fetch(new Request("https://relay.example/setup?key=nope"), ENV, {});
  assert.equal(res.status, 403);
  res = await worker.fetch(new Request("https://relay.example/setup?key=s3cret"), ENV, {});
  assert.equal(res.status, 200);
  const hook = calls.find((c) => c.url.endsWith("/setWebhook"));
  const body = JSON.parse(hook.init.body);
  assert.equal(body.url, "https://relay.example/telegram");
  assert.equal(body.secret_token, "s3cret");
});

test("découpage : jamais plus de 4096 caractères, en-tête répété (suite)", () => {
  const jobs = Array.from({ length: 300 }, (_, i) => ({
    company: `C${i % 4}`,
    title: `Software Intern ${i} ` + "x".repeat(60),
    location: "Paris <FR>",
    url: `https://x/${i}?a=1&b=2`,
  }));
  const messages = buildListingMessages(jobs, "maj");
  assert.ok(messages.length > 1);
  for (const m of messages) assert.ok(m.length <= 4096, `message de ${m.length} caractères`);
  const lines = messages.join("").match(/• <a href=/g);
  assert.equal(lines.length, 300);
  assert.ok(messages.some((m) => m.includes("(suite)")));
  assert.ok(messages[0].includes("Paris &lt;FR&gt;"));
  assert.ok(messages[0].includes('href="https://x/0?a=1&amp;b=2"'));
});

test("utilitaires", () => {
  assert.equal(flattenSnapshot(SNAPSHOT).length, 3);
  assert.equal(filterJobs(flattenSnapshot(SNAPSHOT), "london", ["Stripe"]).length, 1);
  const now = Date.parse("2026-10-08T12:00:00Z");
  assert.equal(formatAge("2026-10-08T11:58:00Z", now), "il y a 2 min");
  assert.equal(formatAge("2026-10-08T09:30:00Z", now), "il y a 2 h 30");
  assert.equal(formatAge(null, now), "inconnue");
});

test("matchesQuery : mêmes cas que tests/test_filters_v3.py", () => {
  const known = ["Cisco"];
  assert.equal(matchesQuery("cisco", "Lyft", "Software Engineer Intern", "San Francisco, CA", known), false);
  assert.equal(matchesQuery("cisco", "Cisco", "Software Engineer Intern", "San Jose, CA", known), true);
  assert.equal(matchesQuery("paris", "Datadog", "SWE Intern", "Paris, France", known), true);
  const known2 = ["Cisco", "Capital One"];
  assert.equal(matchesQuery("", "Lyft", "SWE Intern", "NYC", known2), true);
  assert.equal(matchesQuery("CAPITAL one", "Capital One", "Data Intern", "McLean, VA", known2), true);
  assert.equal(matchesQuery("capital one", "Lyft", "Capital One Intern", "NYC", known2), false);
  assert.equal(matchesQuery("machine learning", "Lyft", "Machine Learning Intern", "NYC", known2), true);
  assert.equal(matchesQuery("fran", "Lyft", "SWE Intern", "San Francisco, CA", known2), false);
});

test("filtre /offres : entreprise connue ou mot entier, jamais une sous-chaîne", () => {
  const jobs = [
    { company: "Adobe", title: "2027 Intern - Software Engineer", location: "San Francisco" },
    { company: "Cisco", title: "Software Engineer Data & AI I (Intern)", location: "San Jose, California, US" },
    { company: "NVIDIA", title: "Deep Learning Intern", location: "Santa Clara" },
    { company: "Datadog", title: "Software Engineering Intern", location: "Paris, France" },
  ];
  const known = jobs.map((j) => j.company);
  const names = (q) => filterJobs(jobs, q, known).map((j) => j.company);
  assert.deepEqual(names("cisco"), ["Cisco"]); // pas « San Francisco »
  assert.deepEqual(names("Cisco"), ["Cisco"]);
  assert.deepEqual(names("nvid"), []); // plus de préfixe : mot entier seulement
  assert.deepEqual(names("francisco"), ["Adobe"]);
  assert.deepEqual(names("san jose"), ["Cisco"]);
  assert.deepEqual(names("pâris"), ["Datadog"]); // accents ignorés
  assert.deepEqual(names("ai"), ["Cisco"]); // pas « Paris », « Santa Clara »…
  assert.deepEqual(names("data"), ["Cisco"]); // « Datadog » n'est pas le mot « data »
});

test("liste : offres IA (⭐) d'abord, jamais de « drop »", () => {
  const snapshot = {
    companies: {
      Alpha: { jobs: [{ job_id: "1", title: "Backend Intern", url: "u1", status: "notify" }] },
      Zeta: {
        jobs: [
          { job_id: "2", title: "ML Intern", url: "u2", status: "review", priority: true },
          { job_id: "3", title: "Hardware Intern", url: "u3", status: "drop" },
        ],
      },
    },
  };
  const jobs = flattenSnapshot(snapshot);
  assert.deepEqual(jobs.map((j) => j.job_id), ["1", "2"]);
  const [text] = buildListingMessages(jobs, "");
  assert.ok(text.indexOf("Zeta") < text.indexOf("Alpha"));
  assert.ok(text.includes('⭐ <b>Zeta</b> (1)\n• ⭐ <a href="u2">ML Intern</a>'));
});

const HEALTH = {
  Adobe: { provider: "workday", status: "ok", last_success: "2026-10-08T11:30:00+00:00", fetched: 120, notify: 4, review: 2, error: null, failures: 0 },
  Broken: { provider: "greenhouse", status: "error", last_success: "2026-10-07T10:00:00+00:00", fetched: 12, notify: 1, review: 0, error: "HTTP 404 <board>", failures: 3 },
  Google: { provider: "manual", status: "manual", reason: "robots.txt", careers_url: "https://g.co/?a=1&b=2", failures: 0 },
  Bosch: { provider: "smartrecruiters", status: "disabled", failures: 0 },
};

test("/status : santé par entreprise, erreurs en tête", async () => {
  routes.push(["current.json", () => Response.json({ ...SNAPSHOT, health: HEALTH })]);
  await dispatch(update("/status"));
  const [text] = telegramTexts();
  assert.match(text, /Santé : 4 entreprise\(s\)/);
  assert.match(text, /❌ 1 error · ✅ 1 ok · ✋ 1 manual · ⏸ 1 disabled/);
  assert.ok(text.indexOf("Broken") < text.indexOf("Adobe"), "erreurs en premier");
  assert.match(text, /Adobe <i>\(workday\)<\/i> 120 · 4 · 2/);
  assert.match(text, /3 échec\(s\) d'affilée : HTTP 404 &lt;board&gt;/);
  assert.match(text, /href="https:\/\/g\.co\/\?a=1&amp;b=2"/);
});

test("/statut reste le résumé court ; /status sans données de santé", async () => {
  routes.push(["current.json", () => Response.json(SNAPSHOT)]);
  await dispatch(update("/statut"));
  await dispatch(update("/status"));
  const [statut, status] = telegramTexts();
  assert.match(statut, /3 offre\(s\) ouverte\(s\)/);
  assert.match(status, /Pas encore de données de santé/);
});

test("santé : découpage à 4096 caractères", () => {
  const health = {};
  for (let i = 0; i < 300; i++) {
    health[`Entreprise ${i}`] = { provider: "workday", status: i % 7 ? "ok" : "error", fetched: 10, notify: 1, review: 0, error: "x".repeat(150), failures: 3 };
  }
  const messages = buildHealthMessages(health, "à l'instant");
  assert.ok(messages.length > 1);
  for (const m of messages) assert.ok(m.length <= 4096);
  assert.equal(messages.join("\n").match(/Entreprise \d+/g).length, 300);
});
