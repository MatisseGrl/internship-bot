-- Organisation médaillon (décision de Matisse, 15 déc. 2026), par préfixe dans le schéma public :
--   bronze_  données brutes, une table par source, jamais retouchées
--   silver_  données nettoyées : offres qui passent le filtre 1 (config.yaml), notes I/C/R
--   gold_    vues prêtes à lire : filtre 2 (accessibles + tentables), à postuler, suivi
--   suivi_   candidatures, mails, offres masquées (données personnelles, pas des offres)
-- acces_excel n'est pas touchée. Les clés étrangères et les vues suivent les renommages.

-- ---------------------------------------------------------------- renommages ----
alter table public.swelist_annonces       rename to bronze_swelist_annonces;
alter table public.offres                 rename to silver_offres_filtre1;
alter table public.notation_v2            rename to silver_notation;
alter table public.candidatures           rename to suivi_candidatures;
alter table public.evenements_candidature rename to suivi_evenements_candidature;
alter table public.mails                  rename to suivi_mails;
alter table public.offres_masquees        rename to suivi_offres_masquees;

-- ---------------------------------------------------------------- bronze bot ----
-- Toutes les offres vues par le bot sur les sites carrières (state.json), avant tout filtre.
create table if not exists public.bronze_bot_offres (
  cle           text primary key,            -- entreprise || U+001F || identifiant
  entreprise    text not null,
  identifiant   text not null,
  titre         text,
  lieu          text,
  premiere_vue  timestamptz,
  retiree_le    timestamptz,
  notifiee_le   timestamptz,
  charge_le     timestamptz not null default now()
);
create index if not exists bronze_bot_offres_entreprise on public.bronze_bot_offres (entreprise);

-- Textes complets des annonces lues (export --exporter-textes + relectures Playwright).
create table if not exists public.bronze_bot_textes (
  cle           text primary key,
  entreprise    text not null,
  identifiant   text not null,
  titre         text,
  lieu          text,
  url           text,
  texte         text,
  erreur        text,
  charge_le     timestamptz not null default now()
);

alter table public.bronze_bot_offres enable row level security;
alter table public.bronze_bot_textes enable row level security;
revoke all on public.bronze_bot_offres from anon, authenticated;
revoke all on public.bronze_bot_textes from anon, authenticated;

-- ---------------------------------------------------------------- gold ----
drop view if exists public.offres_accessibles;

-- Filtre 2 : accessibles + tentables, déjà postulées comprises (signalées).
create view public.gold_offres_filtre2 with (security_invoker = true) as
select
  row_number() over (order by n.liste = 'accessible' desc, n.realisme desc, n.competences desc,
                     n.interet desc, n.entreprise, n.titre) as position,
  n.liste, n.entreprise, n.titre, n.lieu, n.interet, n.competences, n.realisme,
  n.manque, n.etiquettes, n.conditions, n.url, n.cle,
  exists (select 1 from public.suivi_candidatures c where c.cle_offre = n.cle) as deja_postulee
from public.silver_notation n
where n.liste is not null;

-- À postuler : filtre 2 moins les candidatures et les offres masquées.
create view public.gold_a_postuler with (security_invoker = true) as
select
  row_number() over (order by f.position) as position,
  f.liste, f.entreprise, f.titre, f.lieu, f.interet, f.competences, f.realisme,
  f.manque, f.etiquettes, f.conditions, f.url, f.cle
from public.gold_offres_filtre2 f
where not f.deja_postulee
  and not exists (select 1 from public.suivi_offres_masquees m where m.cle = f.cle);

-- Suivi : une ligne par candidature avec l'offre et le dernier événement.
create view public.gold_suivi_candidatures with (security_invoker = true) as
select
  c.cle_offre, o.entreprise, o.titre, o.lieu, o.url, c.statut, c.modifie_le,
  e.type_evenement as dernier_evenement, e.cree_le as dernier_evenement_le
from public.suivi_candidatures c
left join public.silver_offres_filtre1 o on o.cle = c.cle_offre
left join lateral (
  select type_evenement, cree_le from public.suivi_evenements_candidature ev
  where ev.cle_offre = c.cle_offre order by cree_le desc limit 1
) e on true;

revoke all on public.gold_offres_filtre2, public.gold_a_postuler, public.gold_suivi_candidatures
  from anon, authenticated;
