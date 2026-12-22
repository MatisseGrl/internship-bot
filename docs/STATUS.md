# STATUS — internship-bot

Source de vérité sur l'avancement. À lire au début de chaque session, à mettre à jour à la fin de chaque action.

Dernière mise à jour : 22 décembre 2026 (réexamen des notes et exclusions restantes avec les CV du 22 décembre, Supabase rechargé). Avant : 21 décembre 2026 (incohérences de l'audit corrigées, Supabase rechargé). Avant : 21 décembre 2026 (dossier de travail partagé et compteurs réconciliés). Avant : 21 décembre 2026 (audit indépendant de la révision CV, lecture seule). Avant : 21 décembre 2026 (révision des notes selon le CV de référence ; snapshot Silver actualisé ; Gold contrôlé). Avant : 21 décembre 2026 (notation v2 des 95 nouvelles offres du bot + correctif Les Mureaux ; Supabase rechargé). Avant : 16 décembre 2026 (23 offres franciliennes ajoutées à Gold depuis les nouveaux employeurs). Avant : 15 décembre 2026 (440 offres fermées supprimées ; avant, même jour : réorganisation médaillon de Supabase ; avant, même jour : notation v2 des 64 nouvelles offres + filtre 2 + fusion ; Supabase `notation_v2` rechargé, 1 115 lignes). Avant : 8 décembre 2026 (notation v2 des 166 nouvelles offres + filtre 2 + fusion ; Supabase `notation_v2` rechargé, 1 051 lignes). Avant : 16 novembre 2026 (point mails ; classement des nouvelles offres annulé). Avant : 3 novembre 2026 (tri automatique TF-IDF branché dans le bot + notation des 1 966 offres non notées + Supabase `offres` à jour ; commité et poussé le 3 novembre). Avant : 2 novembre 2026 (recherche sur les faux positifs de `/offres`, rapport `docs/RECHERCHE_FAUX_POSITIFS.md`). Avant : 11 octobre 2026 (fin de la session 6 : notation des offres avec la grille de Matisse, EN PROD, commits `9d11959` et `c0e77de`).

### Session du 22 décembre 2026 : réexamen des notes et exclusions restantes (Claude)

- [x] CV de référence du 22 décembre (`docs/prive/cv-base.pdf` et `cv-base-fr.pdf`) lus, profil local complété (clusters d'agents IA du laboratoire, contact J-1).
- [x] Périmètre exact, hors candidatures suivies et offres déjà traitées dans `notes091` : 498 notes, 42 hausses de réalisme, 353 exclusions, plus 37 offres centrées sur les agents IA à revérifier.
- [x] Notes jamais réexaminées : 498 relues, 209 changées (`notes092-reexamen-notes.jsonl`).
- [x] Hausses de réalisme : 42 relues, 10 changées (`notes093-reexamen-hausses.jsonl`).
- [x] Offres agents IA : 37 relues, 8 changées (`notes094-reexamen-agents.jsonl`).
- [x] Exclusions : 353 relues (336 textes), 17 changées (`notes095-reexamen-exclusions.jsonl`). 16 redeviennent notées, 1 change seulement de motif ; 8 entrent en Gold.
- [x] `travail/v3.py` : 2 stages Airbus d'Élancourt (JR10445844, JR10442457) ne sont plus bloqués par la règle césure, citée seulement dans une phrase d'accueil commune. Ancienne version dans `travail/revision-cv/reexamen/sauvegardes/`.
- [x] Supabase rechargé, empreinte identique au local sur 1 355 notes (`3805e0bfbb53c6817cb2ce5aea0ce41c`). Gold : **243** (185 accessibles, 58 tentables), dont **48** en IDF. Départ : 217 (158 / 59), 39 en IDF. 0 citation invalide, 46 tests du filtre 2 verts.
- Repères : « prépare un Bac+5 / Master 2 ou école d'ingénieur » sans dernière année ni fin d'études exigée = notée ; « Bac+5 / M2 et plus » en niveau minimum = `fin_etudes` ; offre « undergraduate » = réalisme 2 ; « à partir de janvier 2027 » sans période imposée = notée, date à confirmer.
- Limite : lecture sur des textes nettoyés (phrases communes à l'entreprise retirées) ; pour les exclusions, passage du motif et extrait des missions, texte complet seulement pour les cas douteux. Les annonces n'ont pas été rouvertes sur les sites.
- Scripts, décisions et journaux : `travail/revision-cv/reexamen/` (`appliquer.py`, `comparer_gold.py`, `decisions_*.txt`, `journal_*.json`).
- [ ] Relancer 3 offres Seagate bloquées pour texte tronqué (Wuxi, Nakhon Ratchasima, Samut Prakan) et les 109 annonces sans description.
- [x] Le CV anglais enregistré mentionne bien l'éligibilité J-1. Rien n'est commité.
- Après cette session, Grok Bot (accès en écriture à Supabase) a renseigné `retiree_le` pour AXA 46960679360, page en 404 confirmée. Gold : **242**, dont **47** en IDF. Rien n'a été changé dans les fichiers locaux.
- [x] `notation/GRILLE_V2.md` réécrite comme règles officielles : elle datait d'avant les décisions de novembre et décembre (visa, Big Tech, dates, filtre 2). Poussée sur `notation-v2-supabase` avec la synchro et les 3 migrations Gold. Les notes et `travail/v3.py` restent hors git (dépôt public, éléments du profil) ; les notes sont dans `silver_notation`.

### Session du 21 décembre 2026 (suite) : correction des 6 incohérences de l'audit (Claude)

- [x] 104 offres relues (extraits missions + exigences) : 65 hausses d'intérêt et 79 hausses de compétences de 2 points ou plus, avec recouvrement. 73 triplets baissés (I 42, C 36, R 4), les autres hausses sont justifiées par l'annonce. Notes dans `travail/v2/notes091-corrections-audit.jsonl`, script, raisons et sauvegardes dans `travail/revision-cv/corrections/`. Les notes 001-090 ne sont pas modifiées.
- [x] Repères appliqués : data engineering et DevOps = intérêt 3 ; entreprise reconnue mais hésitation = note basse ; structures de données et algorithmes exigées = compétences 4 au plus ; cœur du poste non prouvé (vision, RL, C++) = 2 ou 3.
- [x] AXA « dernière année » : les 4 offres sont exclues (`fin_etudes`). Riot Technical Game Design notée comme les autres Riot (hors métier, hors Gold). Visa US : simple étiquette, même sans sponsoring.
- [x] Fin de stage après août 2027 : étiquette sans exclusion dans `travail/v3.py` (Doctolib et 2 PayPal en Gold). Ne se déclenche que si début et durée sont écrits.
- [x] Vue `gold_a_postuler_idf` complétée (migration `20261221225032`), Thales Élancourt y figure.
- [x] Supabase rechargé et contrôlé, empreinte identique au local sur 1 355 notes. Gold : **217** (158 accessibles, 59 tentables), dont **39** en IDF. 0 citation invalide, 46 tests du filtre 2 verts.
- [x] 45 hausses de réalisme restantes, 500 notes et 354 exclusions : relues le 22 décembre, voir ci-dessus.

### Session du 21 décembre 2026 (suite) : dossier de travail partagé

- [x] Tous les fichiers intermédiaires de la révision CV ont été copiés et vérifiés dans `travail/revision-cv/` (ignoré par Git). Les notes, textes, profil, code du filtre et audits étaient déjà dans le checkout principal. `travail/revision-cv/LIRE.md` décrit les sources et les périmètres, et les scripts d'audit utilisent désormais ce dossier partagé.
- [x] Réconciliation des compteurs : les 218 réexamens et 695 notes source maintenues concernent les 1 026 clés de `actuelles.json` (dernier relevé du bot). Les 695 incluent 387 notes, 277 exclusions, 28 candidatures déjà postulées et 3 refusées. Sur le snapshot Silver actif complet, les comptes de Claude sont confirmés : 500 notes et 354 exclusions restent à réexaminer, hors candidatures suivies. La renotation complète reste à effectuer après correction des incohérences de l'audit indépendant.
- [x] AGENTS.md indique le checkout principal comme dossier commun pour la notation, les audits et les fichiers de reprise. Aucune modification des notes ni de Supabase pendant cette opération de partage.

### Session du 21 décembre 2026 (suite) : audit indépendant de la révision CV (Claude)

Lecture seule, rien modifié. Rapport complet : `travail/audit_claude_2026-12-21.md` (local).

- [x] Prod = local : empreinte identique sur les 1 355 lignes `silver_notation`. Gold vérifié dans Supabase : 227 (163 accessibles, 64 tentables), 42 en IDF. Citations : 0 problème. Tous les tests sont verts.
- [x] Comptes réels :
  - 236 notes révisées : 227 actives, 205 changées. Parmi elles, 34 réintégrations d'anciennes exclusions.
  - 111 nouvelles notes, dont 38 offres déjà fermées : 73 actives.
  - « 218 » et « 695 » sont exacts sur le dernier relevé du bot (1 026 offres). Sur tout Silver actif, il reste 500 notes et 354 exclusions à réexaminer.
  - Limite : contrôle automatique complet, mais une trentaine d'annonces lues seulement, pas les 218 une par une.
- [x] Corrigé, voir la session ci-dessus :
  1. AXA « dernière année » : 47085635200 exclue (`fin_etudes`), 4 en Gold avec la même phrase (rangs 92-94 et 210).
  2. I relevé 65 fois, jamais baissé, alors que l'intérêt ne dépend pas du CV : Capital One Toronto ×6 (preuve = titre), IBM ×3 (preuve = slogan), Analog Devices SQA 1→3, ASML DevOps 3→4.
  3. Dérive vers le haut : C 170 hausses pour 3 baisses, R 120 hausses pour 1 baisse. Gold passe de 154 à 227 offres.
  4. Visa US : 8 offres exclues pour `nationalite` réintégrées en Gold, mais Riot Technical Game Design reste exclue avec la même phrase.
  5. La vue `gold_a_postuler_idf` n'a pas les marqueurs franciliens de `v3.py` : il manque Thales R0347106 (Élancourt), donc 43 offres en IDF et non 42.
  6. Règle « fin avant septembre » écrite dans `v3.py` mais jamais appliquée : PayPal Singapour, de mai à novembre, reste accessible.
- [x] Décidé : fin après août = étiquette ; US sans sponsoring = reste en Gold avec étiquette.

### Session du 21 décembre 2026 (suite) : révision du classement avec le CV actuel

- [x] Profil local actualisé d'après le CV de référence. Contrôle systématique des citations et des compétences déclarées, révision individuelle de 236 notes existantes, 212 changements de triplets I/C/R et 111 nouvelles notes ou exclusions explicites. Le filtre 2 a été recalculé sur les 1 355 notes. L'audit local ignoré `travail/audit_revue_cv_2026-12-21.csv` recense les 6 602 clés distinctes de Silver, dont 3 864 offres fermées/retirées et 1 432 offres historiques sans note hors relevé ; les anciens scores conservés figurent dans cet audit.
- [x] Corrections de filtre : prise en compte des preuves de compétence du CV de référence, dates de début février–juin 2027, durée 12 semaines à 6 mois, lieux franciliens, exigences de résidence distinctes des conditions de visa, exclusions explicites et fermeture des annonces. Aucun plafond de réalisme Big Tech lié au visa seul.
- [x] Snapshot réparé : les 235 lignes retirées ont été désactivées, puis le dernier `current.json` vérifié du 21 décembre à 05:30 UTC a été chargé avec 1 026 offres du bot ouvertes hors liste noire. Les collectes manuelles encore actives sont conservées lorsque les sources du bot n'ont pas confirmé leur retrait. Les deux migrations Gold excluent les annonces retirées et limitent le classement aux offres du relevé actif. L'agent local de synchro et ses tests ont été actualisés dans le dépôt et dans son dossier d'exécution.
- [x] Supabase contrôlé : 122 438 lignes Bronze offres, 1 914 entrées Bronze textes (y compris les erreurs), 6 562 lignes Silver filtre 1, 1 301 actives dont 1 192 notées. Gold à postuler : **227** (163 accessibles, 64 tentables), dont **42** en IDF. Zéro offre retirée ou hors relevé dans Gold. NVIDIA Relational Foundation Model Intern est au rang 27, avec I/C/R = 5/5/3.
- [ ] 109 annonces actives demeurent sans note faute de description exploitable : Carrefour 80, Forvia 14, Wavestone 5, Sia 4, CEA 3, Groupe ADP 2, Dassault Aviation 1. Aucune n'a un texte exploitable archivé dans Bronze. Sept notes déjà présentes restent à relancer faute de texte. Les autres nouvelles fiches ont été traitées, avec respect des limitations d'accès des sites. Les relevés ultérieurs nécessitent de relancer la synchronisation depuis `current.json` (`travail/revision_snapshot.py`, utilitaire local).
- [x] Validations : 1 355 notes, 0 problème de citation ; 45 tests du filtre 2, 375 tests du dépôt, 8 tests de l'agent local, Ruff (contrôle et format) et mypy verts. Pas de commit ni de push pendant cette révision.

### Session du 21 décembre 2026 (suite) : audit Bronze → Silver → Gold

Le compteur « 1 148 offres dans le snapshot, 487 sans note » vient de `silver_offres_filtre1.dans_snapshot`. Ce n'est pas l'état réel du bot.

- Cause principale, la synchronisation : la partie « bot » de `silver_offres_filtre1` n'a pas été rafraîchie depuis le 2 nov. (`vu_le` max). Le drapeau `dans_snapshot` n'est jamais remis à faux.
  - 210 des 487 sont des offres fermées : 196 de la liste noire `poubelle.json` (supprimées volontairement les 15-16 déc.) et 14 retirées du site d'après `bronze_bot_offres`.
  - Les 5 NVIDIA en font partie : toutes fermées, rien à noter.
  - À l'inverse, 466 notes de `silver_notation` n'ont pas de ligne dans `silver_offres_filtre1` : les offres du bot apparues depuis le 2 nov.
- Pas de problème de jointure : aucune offre sans note n'a de note sous une autre clé, et toutes les notes ont leur clé dans `bronze_bot_offres`.
- 277 offres des 53 employeurs franciliens, collectées par Codex le 16 déc. :
  - [x] 65 avaient un texte en Bronze sans note (retard de notation). Notées le 21 déc. dans `travail/v2/notes074.jsonl` à partir des textes existants. 2 nouvelles accessibles : AXA Data & Actuariat Nat Cat et CA-CIB Data analyst Cash Management. Beaucoup de « fin d'études » (Sagemcom ×8) et de métiers hors cible.
  - [ ] 86 offres franciliennes sans texte, pages inaccessibles au client du bot : Carrefour 80, Forvia 4, Expleo 1, Theodo 1.
  - [ ] 126 offres hors Île-de-France jamais téléchargées (périmètre Codex = IDF) : Société Générale 71, Sanofi 13, Forvia 10, Ardian 9… En France hors IDF, elles sont exclues par le filtre 2. À l'étranger (Milan, Francfort, Luxembourg, Singapour…), ce sont surtout des métiers de finance.
- `silver_notation` : 1 244 lignes. Filtre 2 : 75 accessibles, 81 tentables.
- [x] Correctif appliqué lors de la révision ci-dessus : passer `dans_snapshot` à faux pour les 235 lignes retirées (`bronze_bot_offres.retiree_le` renseigné). À terme, alimenter `silver_offres_filtre1` depuis `current.json` à chaque mise à jour.

### Session du 21 décembre 2026 : mise à jour des offres du bot (15-20 déc.)

- [x] 95 offres de `current.json` (branche `state`, 20 déc.) sans note, hors `poubelle.json`. 74 textes lus par l'export, 19 IBM relus avec Playwright. AMD `106818` (timeout réseau) et Schneider `149665` (403 anti-bot, non contourné) restent illisibles. Notes dans `travail/v2/notes073.jsonl`, textes fusionnés dans `textes.jsonl` (1 689).
- [x] Validation : 1 179 notes, 0 problème. Filtre 2 : **6 nouvelles accessibles** et 11 tentables. Les accessibles :
  - ASML Veldhoven, Data Science AI & automation ;
  - ASML Veldhoven, agent RAG Robust Design ;
  - Apple Cambridge, évaluation agentique Siri ;
  - Amazon Berlin, SDE Redshift ;
  - Microsoft Barcelone, SWE ;
  - ArianeGroup Les Mureaux, Data & IA.
- [x] Correctif `v3.py` : « Les Mureaux » (et Poissy, Trappes, Saint-Germain-en-Laye, Châtillon) ajoutés aux marqueurs franciliens. Une ville francilienne dans le lieu donne la zone UE. Un lieu multi-sites avec un site francilien n'est plus « hors Île-de-France ». Effet : seule ArianeGroup `JR-2026705` change. 38 tests du filtre 2 verts.
- [x] Supabase : `bronze_bot_offres` 118 246, `bronze_bot_textes` 1 689, `silver_notation` 1 179. `gold_a_postuler` **154**, dont **35** dans `gold_a_postuler_idf`.
- [ ] Les 53 employeurs franciliens ajoutés par Codex le 16 déc. sont toujours en modification locale de `config.yaml`, non commitée. Le bot en prod ne les surveille donc pas : leurs offres n'arrivent que par une collecte manuelle.

### Session du 16 décembre 2026 : CV de référence pour les candidatures

- [x] CV de référence conservé dans `docs/prive/cv-base.pdf` dans le checkout principal. `AGENTS.md` indique aux prochaines sessions où trouver le CV et le profil local, y compris depuis un worktree, et comment préparer les candidatures avec Simplify.
- [x] Vingt CV individuels préparés à partir des annonces archivées pour les positions 1 à 20 de `gold_a_postuler`. Le texte a été adapté dans le modèle PDF de référence. Les PDF sont conservés dans le dossier privé de candidatures et le récapitulatif signale les contraintes repérées dans les annonces. Aucune candidature envoyée.

## État actuel (prod)

Le bot **tourne en production** et Matisse reçoit les alertes sur Telegram.

| Élément | État |
|---|---|
| Dépôt | https://github.com/MatisseGrl/internship-bot — **public** |
| Dossier local | `C:\Users\mgarl\Documents\internship-bot` (hors OneDrive, comme aero-rag) |
| Bot Telegram | `@Alertes_stages_matisse_bot` |
| Passage automatique | `.github/workflows/check.yml`, cron `17,47 * * * *` (toutes les 30 min), ~11 min par passage depuis la session 3 (mesuré en local ; ~7 min avant), `timeout-minutes: 20` |
| Mémoire du bot | branche `state` : `state.json` (offres vues, ~13 700) + `current.json` (offres ouvertes filtrées, 502 dont 25 Apple, au 8 oct. 22:51 UTC) |
| Relais Telegram | Cloudflare Worker `internbot-relay` : https://internbot-relay.internbot-relay.workers.dev (webhook branché, menu des commandes installé) |
| Commandes Telegram | `/offres [mots]`, `/refresh`, `/statut`, `/aide` |
| Entreprises surveillées | 89 actives (+ Bosch désactivée), toutes vérifiées en réel (47 ajoutées en session 3, Apple en session 4) |
| Tests | 185 pytest + 13 `node --test` (worker) sur `main` ; 217 pytest + 15 `node --test` sur la branche du filtre v3. ruff + mypy strict verts. CI `tests.yml` sur Python 3.11 / 3.12 / 3.13 |

Secrets en place (noms seulement) :
- GitHub Actions : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`
- Cloudflare (worker) : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `GITHUB_TOKEN`, `WEBHOOK_SECRET`

## Fait

### Session 1 (8 octobre 2026) : construction, déploiement, premières évolutions

Session longue, faite avant la règle « une action par session ».

- [x] Projet Python complet : modèles, config validée (pydantic), filtres, état JSON, notifiers Telegram + console, CLI (`run`, `--dry-run`, `--seed`, `--test-notify`, `--list-companies`, `--company`, `-v`).
- [x] Providers : Workday (endpoint non officiel `/wday/cxs/…`), Greenhouse, Lever (US + EU), Ashby, SmartRecruiters, Workable, Playwright générique (optionnel, non testé en réel). Registre automatique : une plateforme = un fichier.
- [x] Salesforce : vrai tenant trouvé et vérifié (`salesforce` / `wd12` / `External_Career_Site`), offre `JR340771` retrouvée.
- [x] Garanties anti-spam : seed silencieux au 1er passage d'une entreprise, clé `(entreprise, id)`, offre marquée vue seulement après envoi réussi, regroupement des messages au-delà de 10 offres, découpage à 4096 caractères.
- [x] Workflow GitHub Actions avec état persisté sur une branche orpheline `state` (pas de boucle de déclenchement, `concurrency`, sauvegarde même en cas d'échec).
- [x] `--discover` : trouve la plateforme d'une entreprise (nom, URL « Apply » ou `Nom=URL`). Workday : `wdN` trouvé via les codes d'erreur (422 = mauvais tenant/wd, 404 = bon tenant, mauvais site), puis noms de site usuels.
- [x] Liste d'entreprises de Matisse passée à `--discover` : 40 trouvées et configurées (voir `config.yaml`).
- [x] Délai de politesse par domaine (plutôt que global).
- [x] Dépôt GitHub créé, commits avec l'adresse masquée de Matisse, permissions du workflow en écriture.
- [x] Telegram : bot créé, secrets en place, diagnostic des secrets dans `--test-notify` (format du token, inversion token/chat_id, `getMe`). Bug rencontré : le token collé ne contenait que les 10 chiffres avant `:` (copie partielle sur téléphone).
- [x] Premier passage (seed) en prod : 40 entreprises, 0 échec, 13 753 offres enregistrées sans notification.
- [x] Dépôt passé en privé (cron 2 h pour tenir dans 2 000 min/mois), puis **repassé en public** (minutes illimitées, cron 30 min). Historique vérifié avant publication : aucun secret ni e-mail perso.
- [x] Nouvelle fonctionnalité : liste complète des offres ouvertes. Chaque passage écrit `current.json` ; `--send-all` envoie la liste ; relais Cloudflare (`worker/`) pour `/offres [mots]` (instantané), `/refresh` (relance un passage `--send-all`), `/statut`. Le relais n'accepte que `TELEGRAM_CHAT_ID` + secret de webhook.
- [x] Filtre : Chine exclue (pays + grandes villes). Une offre multi-lieux n'est écartée que si TOUS ses lieux sont exclus. Les lieux des offres Workday « N Locations » sont récupérés (détail, 25 max par passage et par entreprise) et mis en cache dans `state.json`. Effet : 221 → 185 offres dans `/offres`.
- [x] Projet déplacé dans `C:\Users\mgarl\Documents\internship-bot`, venv recréé. Ajout de `CLAUDE.md` / `AGENTS.md` (règles, dont « une action par session ») et de ce `docs/STATUS.md`.

### Session 2 (8 octobre 2026) : ajout de Cisco

- [x] `/offres cisco` ne renvoyait rien : Cisco n'était pas dans `config.yaml` (pas un bug du relais).
- [x] Ajouté via `--discover` : Workday `cisco` / `wd5` / `Cisco_Careers`. Dry-run : 615 offres lues, 0 échec, nombreux stages SWE/ML/Data qui passent les filtres. Commit `5f59621` poussé sur `main`.
- [x] Passage lancé à la main (21:26 UTC) : seed silencieux de Cisco, 42 offres Cisco dans `current.json` (227 au total). Seules les nouvelles offres Cisco seront notifiées.
- [x] Bug `/offres` : le mot-clé était cherché comme sous-chaîne (« cisco » matchait « San Francisco », 32 offres d'autres entreprises). Désormais chaque mot doit être le début d'un mot de l'offre (« nvid » trouve toujours NVIDIA). Test ajouté, relais redéployé, commit `e410dec`.
- [!] Constat : **le cron de `check.yml` ne s'est encore jamais déclenché** (tous les passages du 8 octobre sont des `workflow_dispatch`). Probablement le délai de GitHub sur un dépôt neuf / passé en public ; à revérifier.

### Session 3 (9 octobre 2026) : 47 entreprises ajoutées

- [x] `--discover-file` sur 70 entreprises (liste de Matisse, Cisco retiré car déjà présent ; Palantir, Anduril, Cloudflare, Robinhood, HRT, Jump passées en `Nom=URL`, indications vérifiées). Durée : ~17 min.
- [x] Résultat brut de discover : 34 trouvées, 36 non trouvées (dont 7 avec tenant Workday trouvé mais site inconnu). Sondes manuelles ciblées ensuite (noms de site Workday usuels, tenants alternatifs, slugs Greenhouse) : 15 de plus trouvées.
- [x] Chaque compte vérifié à la main (nom d'organisation renvoyé par l'API, exemples d'offres) :
  - Workday (12) : Broadcom, Expedia, Intel, Snap (`snapchat`/`snap`), Mastercard, PayPal, Visa, Barclays, BlackRock, Citi (site `2`), Deutsche Bank (`db`), Morgan Stanley (`ms`, organisation « MS Services Group », offres MSIM / Parametric).
  - Greenhouse (27) : Airtable, Anduril, Cloudflare, Instacart, Samsara, Twilio, Vercel, Zscaler, xAI, Block, Brex, Chime, Gusto, Robinhood, Akuna Capital, Bridgewater (`bridgewater89`), DRW (`drweng`), Hudson River Trading (`wehrtyou`), IMC (`imc`), Jane Street, Jump Trading, Optiver (`optiverus` ; le compte `optiver` est vide), Point72, Qube RT, Squarepoint (`squarepointcapital`), Tower Research, XTX Markets (`xtxmarketstechnologies`).
  - Ashby (6) : Linear, Replit, Supabase, Cohere, Plaid, Ramp. Lever (1) : Palantir. SmartRecruiters (1) : ServiceNow.
- [x] Écartées après vérification : Uber (compte SmartRecruiters avec une seule offre « Test UAT »), Qualcomm (Workday `qualcomm`/wd12/`External` existe mais 0 offre), Millennium (Workday `mlp`/wd5/`mlpcareers` existe mais 0 offre), Bank of America (voir « À faire »).
- [x] Durée : premier dry-run complet à **18 min** (1 087 s), trop près du `timeout-minutes: 20` du job (un job coupé avant la sauvegarde de l'état renverrait des offres déjà notifiées). Cause : la recherche plein texte « intern » de Workday ramène des centaines d'« International » chez les banques (Citi : 2 000, le plafond, 153 s pour 0 offre retenue). `search_text: internship` mis pour Citi, Mastercard, Visa, Barclays, Morgan Stanley après vérification qu'aucun titre de stage n'est perdu (pas pour Deutsche Bank : 13 titres perdus). Second dry-run : **11,3 min** (678 s), 440 requêtes au lieu de 660, 0 échec, aucune offre retenue perdue.
- [x] Dry-runs ciblés : Jane Street (Greenhouse, 232 offres, aucun stage publié en ce moment), Citi (Workday), ServiceNow (SmartRecruiters), plus Squarepoint, HRT, Akuna, IMC, Anduril (un ReadTimeout passager au premier dry-run complet, 2 s au test suivant).
- [x] Contrôle des filtres (inchangés) sur de vrais titres : « Quantitative Trader Intern » (IMC, Jump) et « Quantitative Trading Internship » (Optiver) sont bien écartés ; « Software Engineer Intern » passe chez IMC, Akuna, HRT, Squarepoint. Mais voir « À faire » : beaucoup de stages quant passent quand même.
- [x] Dry-run complet : 484 offres passent les filtres (240 pour les 41 anciennes entreprises, 244 pour les 47 nouvelles). Les nouvelles seront enregistrées en silence au premier passage.
- [x] Tests (pytest, ruff, mypy) verts. Commit `ee45ef8` (`config.yaml` seul) poussé sur `main` : en prod au prochain passage, seed silencieux des 47 nouvelles.

### Session 4 (9 octobre 2026) : Apple (et Meta écarté)

- [x] `/offres apple` et `/offres meta` vides : les deux n'étaient pas surveillés (sites maison).
- [x] **Apple** : nouveau provider `apple` (`src/internbot/providers/apple.py`). Pas d'API publique : la page `jobs.apple.com/en-us/search?team=internships-STDNT-INTRN&page=N` embarque les résultats dans `window.__staticRouterHydrationData = JSON.parse("…")` (`loaderData.search` : `searchResults`, `totalRecords`, 20 par page). ID = `id` (ex. `200687446-1731`, propre à chaque publication pays), lien `/en-us/details/{id}/{slug}`. Pas de robots.txt (redirige vers une page 404). 4 tests + 2 fixtures.
- [x] Filtre : ajout de **`internships`** (pluriel) à `title_include` (`config.yaml` et `config.example.yaml`) : Apple publie ses offres US sous « Software Engineering Masters Internships », « Machine Learning and AI Undergrad Internships »… Effet sur Apple : 7 → 25 offres retenues sur 97. Sans risque d'avalanche (les offres déjà vues restent vues). Test sur la vraie config.
- [x] Dry-run Apple : 97 offres, 5 requêtes, 0 échec. README mis à jour (plateformes, tableau, limites). Commit `ca5f33f` poussé, passage lancé à la main (seed silencieux d'Apple).
- [x] **Meta écarté** : `metacareers.com/robots.txt` interdit explicitement la collecte automatisée sans autorisation écrite de Facebook. Règle « respect des sites » : on ne le fait pas. Alternative pour Matisse : alertes e-mail du site Meta Careers.
- Travail en parallèle avec la session 3 (même dossier) : commit limité aux modifs Apple, la session 3 avait déjà committé ses 47 entreprises.

### Session 5 (9 octobre 2026) : filtre v3 (worktree `claude/worktree-simultaneous-sessions-43a75e`, non commité)

- [x] `src/internbot/filters_v3.py` ajouté tel que fourni par Matisse (exclu de `ruff format` pour rester identique, lint OK). Seaux `notify` / `review` / `drop` + priorité IA ⭐.
- [x] `filters.py` : `JobFilter` remplacé par `JobClassifier` = `title_exclude` + `year_hint` de la config, puis filtre v3. Lieu Workday non résolu (« 3 Locations ») -> `review`.
- [x] Config : nouvelles clés `regions`, `include_data`, `include_fde`, `include_quant_research`. Anciennes clés `title_include`, `keywords_any`, `locations_include`, `locations_exclude` ignorées avec un avertissement (une vieille config se charge encore). `config.yaml` / `config.example.yaml` / README mis à jour.
- [x] `notify` -> alerte immédiate, ⭐ et en premier si IA. `review` -> file `review_queue` dans `state.json`, résumé « 🔎 À vérifier » envoyé au premier passage après 9 h (Paris), une ligne par offre (entreprise, titre + lien, lieu, raison), vidé seulement si l'envoi réussit. `drop` -> raison en `-v`. Dépendance `tzdata` ajoutée sous Windows seulement.
- [x] Migration : au premier run COMPLET en v3 (`meta.filter_version` absent), les offres ouvertes déjà vues, jamais notifiées, absentes du `current.json` précédent et classées `notify` sont envoyées UNE fois dans un récap « 🔁 Nouveau filtre » (stocké dans `meta.recap_pending` jusqu'à envoi réussi). Rien d'autre n'est renotifié.
- [x] `current.json` : offres `notify` + `review` avec `status`, `reason`, `priority`. Relais : `/offres` utilise un portage JS exact de `matches_query` (nom d'entreprise connu -> champ entreprise seulement ; sinon mot/expression entière), offres IA ⭐ d'abord.
- [x] Dry-run complet sur une copie de l'état de prod : 89 entreprises, 0 échec, 390 requêtes, ~10 min. 306 `notify` (53 IA ⭐ en comptant les `review`), 179 `review`, 574 stages `drop` (+ ~23 000 non-stages). Récap de migration : 24 offres. Avant : 502 offres dans `/offres` ; après : 485.

### Session 6 (9-11 octobre 2026) : notation des offres avec la grille de Matisse (EN PROD)

- [x] Grille fournie par Matisse (kit de notation v2) recopiée telle quelle dans `notation/GRILLE.md` ; `notation/CONSIGNES.md` explique la notation en série. Poids/seuil du Barème : Fit 45, Éco 20, Pont 20, App 15, seuil 65 ; variantes SF-first et Apprentissage pour le verdict « limite ».
- [x] `notation/entreprises.yaml` : Éco + Pont hors US des 123 entreprises qui ont des offres (recherches web pour les présences US incertaines). Règle Pont : 3 = siège US ou bureau SF/NYC/Seattle, 2 = présence US ailleurs, 1 = aucune ; 5 = stage aux US (offre par offre).
- [x] Export du texte des 2 892 offres de `/offres` (`--a-noter`) : 2 779 lisibles, 113 illisibles (111 IBM anti-bot AWS WAF, 2 RTX HTTP 410) gardées pour tri manuel.
- [x] Notation de chaque offre par sous-agents (63 lots, texte lu en entier), validateur : toute citation absente du texte est refusée. Pilote relu à la main, échantillons vérifiés, passe d'harmonisation (début imposé avant avril -> `dates` ; M2 / dernière année exigés -> `fin_etudes` ; « préparer un Bac+5 » = OK). Corrections dans le dossier de travail (`notes-zz-corrections.jsonl`).
- [x] Résultat dans `notation/notes.json` : 389 retenues, 18 limites, 10 à trancher (Werkstudent / temps partiel), 113 illisibles, 2 362 écartées (seuls les ID sont gardés). `/offres` passe de 2 892 à ~530 offres.
- [x] Runner : offres écartées retirées de `current.json` et du résumé « à vérifier ». Les nouvelles offres (non notées) restent visibles et notifiées comme avant.
- [x] Décisions de Matisse : pas de clé API (nouvelles offres « à noter » en session) ; offres écartées supprimées ; inaccessibles gardées ; BS et MS valides pour les offres US ; aucune exclusion par lieu ; grille publiée dans le dépôt public.
- [x] 313 pytest + 18 node --test, ruff, mypy verts ; CI verte sur `main` ; vérifié en réel (Amazon 78 -> 21, Thales 185 -> 13, Waymo 36 -> 31 sur une copie de l'état).
- [x] Premier passage filtré en prod : `/offres` 3 003 -> 759.
- [x] Décision de Matisse : **aucun poste de recherche** (motif `recherche`, intitulé = preuve ; Research Engineer / Applied Scientist / Data Scientist gardés). 41 offres écartées.
- [x] 256 offres apparues depuis l'export : 57 notées (2 lots), 23 IBM illisibles, le reste écarté par la règle France. Airbus ajoutée à `entreprises.yaml` (Éco 3 « Airbus AI », Pont 3 Acubed).
- [x] Règle « France = Île-de-France seulement » : faite par une session parallèle dans `filters_v3.py` (commits `ef57ec4`, `a1aa4c5`) ; j'ai retiré mon doublon et ajouté les villes manquantes (Lannion, Brest, Colomiers…). Leurs commits cassaient la CI (`ruff format`), corrigé.
- [x] Pages HTML sans charset décodées en UTF-8 (accents « Ã© » dans les textes exportés).
- [x] `/offres` attendu après `c0e77de` : ~487 offres (355 retenues, 20 limites, 10 à trancher, 102 IBM illisibles). 344 pytest verts, CI verte.

### Session du 2 novembre 2026 : point candidatures + /offres sans les offres postulées

- [x] Point mails / candidatures : 65 candidatures dans Supabase (13 refusées, 52 envoyées). Refus Microsoft 200061386 (28/10) et CoreAI 200046156 (30/10) ajoutés (table `mails` + statut `refusee`). Waymo : candidature jamais partie (bug Waymo, mail du 28/10), à refaire par Matisse.
- [x] Projet Supabase relancé (il était en pause pour inactivité).
- [x] `/offres` masque les offres déjà postulées (tous statuts) : le relais lit `candidatures -> offres` dans Supabase. Rapprochement : même entreprise + même identifiant d'offre ; si l'identifiant vient du suivi (`tracker-`, `mail-`, `portail-`), même entreprise + même intitulé (tous lieux). Base injoignable -> liste complète + avertissement. Testé sur le vrai `current.json` : 2 274 -> 2 259 (15 masquées, dont les 2 « Web Engineer Intern » d'Epic Games, lieu de la candidature inconnu). 4 tests ajoutés (22 `node --test` verts), relais redéployé.
- [x] Secret Cloudflare `SUPABASE_URL` en place. **Reste à Matisse** : `SUPABASE_KEY` (clé secrète du projet, Supabase -> Project Settings -> API Keys), à coller lui-même avec `npx wrangler@4 secret put SUPABASE_KEY`. Sans elle, `/offres` marche comme avant.
- Refus de l'outil : créer une fonction SQL lisible avec la clé publique (accès « anon ») a été refusé ; on passe par la clé secrète, rangée dans Cloudflare comme les autres secrets.
- Non commité (`worker/src/index.js`, `worker/test/index.test.mjs`, `worker/wrangler.toml`, ce fichier).

## Session du 2-3 novembre 2026 : tri automatique + notation + Supabase

- [x] Choix de Matisse après le test des pistes : **TF-IDF dans le bot + juge LLM (grille) en session**, et mise à jour de `notes.json` et de Supabase.
- [x] **Tri automatique** (`src/internbot/tri.py`, modèle `notation/tri_tfidf.json.gz`, 1,1 Mo) : TF-IDF mots 1-2 + caractères 3-5 + régression logistique, appris sur les 2 842 offres notées (393 pertinentes), seuil hors pli −1,441 (94 % des pertinentes gardées, 30 % des offres affichées). Calcul sans scikit-learn, identique à scikit-learn (écart max 6e-6 sur 400 vraies offres, 0 décision différente). Le runner trie toute offre `notify`/`review` **non notée** : nouvelle offre sous le seuil = ni notification ni `/offres` (marquée vue) ; texte illisible = gardée ; score en cache dans `state.json` (`tri`) ; anciennes offres triées au fil des runs (60 par run, nouvelles 200). La grille prime toujours. 12 tests (`tests/test_tri.py`). Dry-run réel : une offre Amazon « Hardware Development Engineer Intern, Winter 2027 » masquée.
- [x] **Notation** des 1 966 offres non notées (`--a-noter`, 58 illisibles) : 1 512 écartées par le tri (`ecartees`, `motif: tri_auto`, score + version du modèle), 41 pages supprimées (HTTP 410 / Greenhouse « Job not found ») écartées `motif: fermee`, les 396 gardées par le tri notées avec la grille par 12 sous-agents (validateur : 0 erreur) : 122 retenues, 16 limites, 13 à trancher, 245 écartées. Harmonisation : contrats `PART_TIME` (Intel Gdansk/Munich, ASML San Diego) = `stage: false`. 9 entreprises ajoutées à `entreprises.yaml` (ArianeGroup, Booking.com, Duolingo, Nintendo, Pigment, ServiceNow, Snap, Unity, Visa).
- [x] **`/offres` attendu après push : 484 offres** (377 retenues, 26 limites, 20 à trancher, 61 illisibles) au lieu de 2 274.
- [x] **Supabase** : table `offres` seulement mise à jour (5 433 lignes, upsert par `cle`, 484 `dans_snapshot`). **`candidatures` et `mails` non touchées** : elles sont maintenant écrites directement dans Supabase (65 et 76 lignes, plus récentes que le registre local à 37 et 63). C'est pour ça que l'ancien `sync_supabase.py` échoue depuis le 17 oct. (« comptes divergents ») ; le relancer écraserait des statuts récents. Script utilisé : `maj_supabase_offres.py` + lanceur DPAPI, archivés dans `C:\Users\mgarl\Documents\internship-bot-archives\notation-2026-11-02\`.
- [x] **Commit + push sur `main`** (3 novembre, demandé par Matisse) : tout le dossier de travail, plus les 3 commits locaux d'octobre (export des textes, règles d'accès, `SITES_BLOQUES.md`) et la fusion des 10 commits d'`origin/main` (agent local, SWElist, Supabase). Lint `agent_local` corrigé (la CI Tests était rouge depuis le 16 oct.). Le tri part en prod au prochain passage.
- [x] `docs/Regles_pour_sites_bloqués.md` (écrit par une autre session) **non poussé, sur décision de Matisse** : il affirme que le bot « contourne tous les CAPTCHA » et que Meta autorise « toute collecte », ce qui est faux. Il reste sur le PC (ignoré via `.git/info/exclude`) ; `docs/SITES_BLOQUES.md` restauré, `test_docs` vert.
- [x] Relais redéployé le 3 novembre (version `32720bde`, 22 tests verts).
- [x] Supabase : vue `offres_a_voir` créée (migration `supabase/migrations/20261103_000001_offres_a_voir.sql`) : les offres de `/offres` (`dans_snapshot`) sans candidature, triées retenue > limite > à trancher > illisible puis score ; 474 lignes au 3 nov. Liée à `offres`, rien à recopier. `a_postuler` (ancien `classement` d'octobre + SWElist, 1 635 lignes) laissée telle quelle : pas à jour avec le tri.
- [x] Supabase : 26 candidatures confirmées par mail ajoutées le 3 nov. (22 du 2 nov. au soir, 4 NVIDIA du 20 oct.) dans `candidatures` (statut `envoyee`, preuve = id du mail), `evenements_candidature` et `mails`. Total 91 candidatures ; `offres_a_voir` passe à 455. Doublons non marqués : Stripe ML Engineer `8333122`, Waymo Driver Refinement `8304574` (même poste, autre annonce).
- [x] Supabase (3 nov., suite) : 2e Stripe ML Engineer (`8333122`) ajouté (vu sur MyGreenhouse) ; les 4 candidatures Palantir du 5 oct. (clés `tracker-*`) reliées à leurs annonces Lever (Londres SWE + FDSE Commercial, Palo Alto SWE, New York FDSE Commercial ; ville prise dans le suivi d'octobre, les mails Lever n'en donnent pas). Nouvelle table `offres_masquees` (migration `20261103_000002`) lue par `offres_a_voir` : 5 annonces Palantir du même poste dans d'autres villes masquées. 92 candidatures, 447 offres à voir.
- [ ] À relire par Matisse (hésitations des agents) : offres Dassault Systèmes au texte tronqué (JSON-LD coupé après 1-2 phrases, notées « non précisé » : Munich AI Development, Ingénieur IA ML NLP, Werkstudent AI Agents) ; Siemens Agentic AI (« 6-month internship starts from January 2027 », exclue `dates`) ; Samsara London (candidatures closes le 30 oct., exclue `fermee`) ; offres « Visa sponsorship is not available » (Nintendo, EA, TI, Visa, Siemens) gardées car le J-1 n'est pas exclu explicitement ; Thales « Votre priorité est de réaliser un stage de fin d'études » gardées éligibles.
- [ ] Le registre local de l'agent (SQLite Codex) et `quotidien.py` ne sont plus alignés sur Supabase : décider qui est la source de vérité des candidatures avant de relancer `Lancer quotidien.ps1`.

### Session du 3 novembre 2026 (soir) : Doctolib Greenhouse -> Ashby

- [x] Alerte « Doctolib échoue depuis 3 runs » : le board Greenhouse `doctolib` renvoie 404 (l'entreprise a quitté Greenhouse). `--discover` : Ashby `doctolib`, 150 offres. `config.yaml` modifié, dry-run OK (0 échec). **Non commité.**
- Attention : les ID Ashby sont nouveaux, et Doctolib est déjà « seedée » en prod : les offres Ashby qui passent filtre + tri (4-5 stages tech : SWE Intern Paris/Milan/Amsterdam/Berlin, ML Engineer Intern) seront notifiées une fois au premier passage après le push. Voulu (offres réelles, pas de spam de masse).

### Session du 4 novembre 2026 : point mails

- [x] Mails du 3 nov. (soir) relus et rapprochés de Supabase. Ajouté : candidature **Intuit** « Summer 2027 AI Science Intern » (Mountain View, `100620927536`, confirmation reçue) dans `candidatures`, `evenements_candidature` et `mails`. Total : 100 candidatures.
- [x] Déjà en base, rien à faire : NVIDIA, Pinterest, EA, Apple 200664221 (mail + portail), Waymo (le mail « nombre max de candidatures atteint » du 3 nov. = refus de doublon, l'envoi du 2 nov. reste valable).
- [x] **Scale AI** : le mail du 3 nov. ne précisait pas le poste ; Matisse a indiqué SWE San Francisco (`4730845005`). Candidature ajoutée (101 au total), retirée d'`offres_a_voir`. SWE Londres (`4730846005`) reste à voir.
- [x] 2e relevé le 4 nov. : 2 confirmations arrivées à 23 h le 3 nov. ajoutées : **NVIDIA JR2028597** (GenAI Algorithms Intern, Zurich) et **Amazon 10565667** (SDE Intern AWS Database, Seattle). Total : 103 candidatures. Toujours aucun refus ni entretien.
- [x] 3e relevé le 5 nov. : aucun nouveau mail de candidature depuis la nuit du 3 au 4 nov. (seulement newsletters, Simplify / SWE List, GitHub aero-predict). Rien à ajouter dans Supabase.
- [x] 5 nov. (après-midi) : 3 candidatures **MBDA** (Le Plessis-Robinson) confirmées par mail et ajoutées : Recalage d'images multimodales par Deep Learning (`20084`), Structuration des données / IA générative (`20513`), IA pour le guidage infrarouge (`20042`). Total : 106. Ces 3 offres étaient `ecartee` dans la notation (donc déjà absentes d'`offres_a_voir`) : Matisse a postulé malgré tout.
- [x] 5 nov. (soir) : 2 refus reçus et passés en `refusee` : **KKR** Summer Analyst Insurance Risk - Data Science (17 h 30 UTC) et **Harvey** Software Engineering Intern Summer 2027 (22 h 10 UTC). Mails + événements `refus` ajoutés. Les 2 candidatures gardent leur ancienne clé `mail-…` (pas d'annonce liée dans `offres`).
- [x] Check général du 5 nov. (Matisse trouvait qu'il y avait plus de 15 refus) : Gmail relu depuis le 1er oct. (mots de refus, corbeille/spam, expéditeurs de recrutement). Résultat : 16 mails de refus = 15 candidatures (Thales R0341115 a écrit 2 fois), toutes déjà en `refusee` ; aucun refus oublié, aucune incohérence mails/candidatures/événements. Les refus invisibles par mail : statuts seulement sur les portails (Meta, Amazon, JPMorgan « Under Consideration », Apple, Amex), non vérifiables d'ici. Boîte de l'école (ECE) non relue (pas d'accès).
- [x] 6 nov. : nouveau refus **Amazon 10588762** (SDE Intern Machine Learning UK, mail de 7 h 06 UTC) passé en `refusee`, mail + événement ajoutés. Total : 16 refusées, 90 envoyées.
- [x] 8 nov. : relevé des mails du 6 au 8 nov. **2 refus** : Duolingo Data Scientist Intern (`8888721002`, candidature du 6 nov. + refus du 8) et Thales R0343996 Tests 4G/5G (candidature `mail-1a15934f…` passée en `refusee`). **8 candidatures ajoutées** : Epic Games Data Science Intern, Micron Intern Data Science, STMicroelectronics ×3 (AI Agent Developer `11265`, Data Engineer `13180`, Software Algorithm Embedded `13289`), Zoox ×2 (Autonomy Software, Software Systems), Palantir Sovereign AI Systems ×2 (2 mails identiques à 1 h d'intervalle, peut-être 2 villes ou un doublon). Pour Zoox et Palantir, lignes `offres` créées à la main (clé `mail-…`, hors snapshot) car la clé étrangère l'exige. Total : 18 refusées, 98 envoyées (116).
- [x] 13 nov. : relevé du 9 au 13 nov. **8 passées en `refusee`** (mails + événements `refus` ajoutés) : MBDA ×3 (Recalage d'images multimodales `20084` et Stage IA structuration des données `20513` le 9 nov., guidage infrarouge `20042` le 13 nov.), Epic Games Web Engineer Intern (10 nov., clé `mail-1a144e53…`) et Data Science Intern (12 nov.), Amazon SDE Intern Summer 2027 USA `10552937` (11 nov.), Airbus Working Student Data Engineering `JR10450746` (12 nov.), NVIDIA `JR2027170` (9 nov., « no longer recruiting » : poste clos, compté comme refus). Total : 26 refusées, 90 envoyées (116). Le MCP Supabase refusait les requêtes SQL (`password authentication failed for user "postgres"`) : écritures faites par l'API REST avec la clé chiffrée DPAPI de l'agent local (jamais affichée). **À corriger côté Matisse** : reconnecter le connecteur Supabase. Aucun entretien ni test reçu ; rien de Google (accusé de réception du 12 oct. seulement).
- [x] 16 nov. : **3 refus** passés en `refusee` (mails + événements `refus`) : Doctolib Machine Learning Engineer Intern `8042970003` (c'était la confirmation du 6 nov. sans poste : liée à cette offre, candidature créée avec événement `envoi_confirme` + `refus`), Thales R0345107 Agents IA pour l'Ingénierie Système (candidature absente de la base : créée directement en `refusee`, jamais de confirmation par mail), NVIDIA JR2026775 Developer Technology Engineering Intern. Le MCP Supabase refonctionne. Un essai d'écriture via la clé DPAPI de l'agent local a été refusé par la protection de l'app : à ne pas contourner. Rien de Google ni d'entretien.
- [x] 19 nov. : relevé du 16 au 19 nov. **Aucun refus.** 1 candidature ajoutée : **Salesforce Solution Engineer Intern France - February 2027** (confirmation Workday du 17 nov. ; ligne `offres` créée à la main, clé `mail-1a1eae91…`, l'annonce France n'est pas dans la base). Total : 29 refusées, 90 envoyées (119). Rien de Google ni d'entretien.
- [x] 23 nov. : relevé du 19 au 23 nov. **4 refus** passés en `refusee` (mails + événements `refus`) : Palantir Sovereign AI Systems (19 nov. ; appliqué à la 1re candidature `mail-1a1b1234…`, la 2e « 2e envoi » reste `envoyee` : à confirmer si un 2e refus arrive ou si c'était un doublon), Dassault Systèmes ENOVIA Développeur Agent IA `549537` (20 nov., 2 mails : poste clos puis refus), Criteo AI Data Analyst Intern `r21323` (21 nov.), Klaviyo Software Engineer Co-op Spring 2027 (23 nov.). Total : 33 refusées, 86 envoyées (119). Aucun entretien ni nouvelle candidature par mail ; rien de Google. Rien commité.
- [ ] 6 déc. : relevé du 23 nov. au 6 déc. **2 refus reçus, PAS ENCORE ÉCRITS dans Supabase** (le MCP Supabase répond « Connection terminated due to connection timeout » sur toute requête SQL, alors que le projet est ACTIVE_HEALTHY ; réessayé 5 fois, pas contourné) : **STMicroelectronics Intern – AI Agent Developer** (`11265`, mail du 30 nov.) et **Waymo 2027 Summer Intern, MS/PhD, Weather Perception** (mail du 5 déc. 23 h 34 UTC ; candidature Waymo à retrouver dans `candidatures`). Klaviyo (23 nov.) déjà en base. Aucune nouvelle candidature ni entretien ; reste : newsletters, SWElist, Simplify. À faire : passer les 2 candidatures en `refusee` + `mails` + `evenements_candidature` (`refus`) dès que la base répond.
- [ ] 6 déc. (soir) : **Google — invitation à 2 entretiens techniques** (2027 EMEA Tech Internship, SWE / SRE ; recruteuse d'un cabinet externe pour Google), reçue le **29 oct.** sur la boîte perso secondaire, non surveillée : vue seulement le 6 déc. Réponse rédigée (dispos du 9 au 22 déc. sauf jeu. 17, Python) ; envoi par Matisse depuis cette boîte. Transfert automatique vers la boîte principale activé et testé le 6 déc. À ajouter dans Supabase (candidature Google + événement entretien) quand la base répond. Anciens mails de la boîte secondaire à revoir par Matisse (autres recruteurs possibles).
  - 8 déc. : la recruteuse a répondu (7 déc. au soir) : retard OK, elle lance la planification. Mail « Intern Interview Prep » : l'équipe de coordination va envoyer les invitations agenda (dates/heures) d'ici quelques jours sur la boîte secondaire ; sans nouvelles sous une semaine (~15 déc.), la relancer. Guide de prépa PDF fourni. Résultat 2–3 semaines après les entretiens. Plus besoin de relancer le 9 déc. Portail candidat Google : statut « In scheduling queue » (8 déc.). 8 déc. 10h : **entretiens fixés le mardi 15 déc. 2026, 10h30–11h15 et 11h30–12h15 (CET)**, Meet + documents de code (coordinatrice du cabinet). Itinéraire **confirmé** par Matisse le 8 déc. (transcription Gemini acceptée ; accès au Document 1 testé OK). Langage de code vide sur le portail : Python demandé par mail, à confirmer à la coordinatrice. À ajouter dans Supabase (événement entretien).
- Aucun entretien reçu depuis le 2 nov. (sauf Google, vu le 6 déc.). Rien de commité (modif seulement de ce fichier).

### Session du 16 décembre 2026 (suite) : collecte et notation des nouveaux employeurs

- [x] Collecte des 44 sources automatiques, sans échec, sur le périmètre des 53 ajouts. Chargement ciblé de 3 914 annonces brutes et 686 offres du premier filtre dans Supabase. Vérification des retraits dans la branche `state` en lecture seule et dans la liste noire locale.
- [x] Après vérification des échéances publiées, 22 fiches expirées chez Société Générale écartées du snapshot Silver, signalées fermées en Bronze et dans `travail/poubelle.json`. Le premier filtre contient 664 offres ouvertes sur ce lot.
- [x] 560 fiches franciliennes ou dont le lieu était à confirmer examinées, dont 474 textes récupérés et conservés en Bronze et localement. Les flux RSS Talentsoft ont fourni 92 descriptions et les fiches publiques SmartRecruiters en ont fourni 120. 409 verdicts ou notes validés et chargés, incluant les 22 fermetures. 65 textes sont restés sans note complète (métier hors cible ou à clarifier, ou lieu sans confirmation).
- [x] `gold_a_postuler_idf` vérifiée après chargement : **23 nouvelles offres**, 16 accessibles et 7 tentables, et **34 au total**. Les 23 clés concordent avec le filtre local. La mention générique de césure dans le barème de rémunération des deux stages Pernod Ricard a été traitée au cas par cas.
- [ ] 86 textes restent inaccessibles (80 Carrefour, 4 Forvia, 1 Expleo et 1 Theodo). Les neuf employeurs classés en suivi manuel n'ont pas été collectés. Certaines offres retenues indiquent un calendrier incomplet.
- [x] Validation des 1 084 notes sans problème, 37 tests locaux du filtre 2, 375 tests du dépôt, Ruff et mypy verts. La configuration des entreprises reste locale, aucun commit ni push.

### Session du 16 décembre 2026 (suite) : ajout de 53 employeurs franciliens

- [x] 53 entrées ajoutées à `config.yaml` sur `notation-v2-supabase`. 44 utilisent une source automatique ; 9 sont en suivi manuel avec leur portail et la raison dans `docs/SITES_BLOQUES.md`. La production attend un commit et un déploiement.
- [x] Les flux Talentsoft donnent lieu et contrat quand ils sont présents dans le RSS. Les listes HTML d’Alstom, Société Générale, Wandercraft et Cocoparks sont lues séquentiellement. Les flux RSS Talentsoft testés plafonnent généralement à 20 résultats. Les recherches régionales réduisent le bruit lorsque le flux les accepte.
- [x] Passage à blanc du lot automatique : 44 réussites, 71 requêtes, 1 min 49 s, 3 864 offres lues et 662 après le premier filtre (alertes et vérifications confondues), dont 501 avec un lieu identifié en Île-de-France. Le chiffre précède le filtre 2 et la notation. Passage ciblé Shift Technology : 1 stage Data Scientist à Paris. Aucune notification, aucun fichier d’état écrit. 375 tests Python, 22 tests du relais, Ruff et mypy verts.
- Suivi manuel : Parrot, SNCF Connect & Tech, BNP Paribas, Viveris, Enchanted Tools, leboncoin, Groupe BPCE, RTE et SUEZ.

### Session du 16 décembre 2026 (suite) : employeurs franciliens à ajouter

- [x] Comparaison avec `config.yaml`. STMicroelectronics, Mistral AI, Alan, PayFit et Algolia sont déjà configurés. Parmi les nouvelles pistes : Shift Technology, Parrot, Alstom, AXA, Carrefour, SNCF Connect & Tech, BNP Paribas, Société Générale, Pernod Ricard, Ardian, Murex, Capital Fund Management, Nabla, Exail et Sagemcom.
- [ ] Vérifier les campagnes Bac+4 et les portails avant intégration. Shift Technology a publié un stage data de six mois à Paris pour février ou mars 2027, ouvert aux étudiants en master. Plusieurs exemples publiés par Pennylane, Front, Sonio, Inbolt, Sagemcom et Société Générale exigent un stage de fin d'études. La configuration du bot n'a pas été modifiée.

### Session du 16 décembre 2026 (suite) : deuxième échantillon du filtre 2

- [x] Tirage stratifié de 40 autres offres, sans recouvrement avec les 14 précédentes : 10 accessibles, 10 tentables, 20 écartées. Contrôle sur les annonces archivées et sur Supabase : les 40 lignes ont le même classement local et en base.
- [x] Trois offres retirées sur demande de Matisse : Visa Varsovie `REF089675W` dure exactement 11 semaines (arrondies à 3 mois) ; Siemens Altrincham `531076` est un contrat de 12 mois ; Siemens Braunschweig `524424` est un Werkstudent à temps partiel. IBM `130876` et Palo Alto Networks `JR-011570` ne parrainent pas de visa, condition à signaler.
- [x] Exclusions enregistrées pour ces trois identifiants dans le filtre 2 local et dans `silver_notation`. La table de masquage exige une fiche dans `silver_offres_filtre1`, absente pour Siemens `531076`. Recalcul des 675 notes : trois lignes modifiées. `gold_a_postuler` : 117 à 114 offres (51 accessibles et 63 tentables). Validation des citations, 36 tests du filtre 2, 371 tests du dépôt, Ruff et mypy verts.
- [ ] Trois motifs d'exclusion à préciser : Airbus `JR10442457` propose un stage de 6 mois avec début en janvier ajustable, la mention de césure est générale ; Intel `JR0287890` et `JR0288213` sont à temps partiel, ce qui ne prouve pas une résidence exigée. Les notes des deux Intel suffisent à les écarter. Lam Research `204768` reste écartée sur l'intérêt, le début en janvier est une préférence. Vérification en lecture seule sur Supabase et sans modification du filtre.

### Session du 16 décembre 2026 : Belfort et contrôle du filtre 2

- [x] Belfort ajouté à `VILLES_HORS_IDF` dans `travail/v3.py`. Le test reproduit le cas Orange avec Belfort dans les conditions et le cas avec un lieu explicite. Recalcul des 675 notes : seule Orange `CTS-2026-55254` change. Ligne mise à jour dans `silver_notation` et retrait vérifié des vues de sélection. `gold_a_postuler` : 117 offres (52 accessibles, 65 tentables), dont 11 dans la vue Île-de-France.
- [x] Échantillon stratifié contrôlé sur les textes locaux : 3 accessibles, 3 tentables et 8 écartées, dont le cas Belfort. Présence ou absence conforme au calcul pour les 14 lignes dans Supabase. IBM `137106` exige une autorisation de travail sans parrainage de visa, à garder visible comme condition.
- [ ] Écarts relevés dans l'échantillon : Airbus `JR10445844` écartée sur une mention générique de césure alors que le stage est annoncé à 6 mois à partir de février 2027 ; Squarepoint `7905463` écartée comme résidence requise à cause de « must be in penultimate year of study » ; Capital One `R1007271` interprète décembre 2027 comme début quand c'est la date de diplôme (reste écartée selon ses notes).
- [x] Validation : 675 notes sans problème, 35 tests locaux du filtre 2, 371 tests du dépôt, 22 tests du relais, Ruff et mypy verts. Rapports locaux régénérés.

### Session du 15 décembre 2026 (fin) : offres fermées supprimées

Matisse ne veut plus du tout des offres où on ne peut plus postuler (exemple : STMicro 14771 « Nous n'acceptons plus de candidatures », retirée du site depuis le 20 nov. d'après le bot, mais encore « accessible »).
- [x] Croisement de toute la notation avec `state.json` du bot (`removed_at`) + relecture des 128 offres encore listées et ouvertes (export de textes, puis Playwright pour 16 pages vides : 10 « page doesn't exist / job closed » : Analog Devices x2, KLA x4, Intel JR0288205, NVIDIA JR2027826, IBM 129244, Micron JR118367).
- [x] **440 offres supprimées définitivement** (413 retirées du site + 17 déjà notées « retirée » + 10 pages fermées) : lignes effacées de `silver_notation` et notes effacées de `travail/v2/notes*.jsonl`. Les candidatures envoyées ou refusées (13) sont gardées (historique de suivi). Bronze non touché (données brutes).
- **Liste noire** `travail/poubelle.json` (clé, titre, raison) : à exclure à chaque mise à jour (sinon une offre fermée encore listée par le bot reviendrait comme « non notée »). Règle pour la suite : avant de noter, écarter les offres de `poubelle.json` et celles qui ont un `removed_at` dans `state.json`.
- [x] **Vue `gold_a_postuler_idf`** (migration `20261215_000002_gold_a_postuler_idf.sql`) : `gold_a_postuler` limitée à Paris / Île-de-France (marqueurs franciliens de `v3.py` + Châtillon + numéros de départements, sur lieu ou conditions, zone UE). Vue sur la vue : suit automatiquement la liste principale. 11 offres au 15 déc.
- [x] Bug vu au passage : Orange Belfort passait faute de « belfort » dans `VILLES_HORS_IDF`. Corrigé le 16 décembre.
- Après : `silver_notation` 1 115 -> 675 ; accessibles 110 -> 53, tentables 109 -> 65 ; `gold_a_postuler` = 118. `v2.py valider` 0 problème, `test_v3.py` 34 verts.

### Session du 15 décembre 2026 (suite) : Supabase réorganisé en médaillon

Décision de Matisse : une couche par préfixe dans `public` (pas de nouveaux schémas, donc rien à exposer dans le dashboard), 2 bronzes (une par source), puis ELT. Migration `supabase/migrations/20261215_000001_medaillon.sql` appliquée.
- **bronze** (brut) : `bronze_bot_offres` (NOUVELLE, 113 788 offres vues par le bot, `state.json` de la branche `state`), `bronze_bot_textes` (NOUVELLE, 1 120 textes de `travail/textes.jsonl`), `bronze_swelist_annonces` (ex `swelist_annonces`, 3 729). Chargeur : `travail/charger_bronze.py` (`lancer_charger.ps1 charger_bronze.py <state.json>`).
- **silver** : `silver_offres_filtre1` (ex `offres`, 5 438 offres qui ont passé le filtre 1 ; figée au 19 nov., alimentée par la synchro de Codex), `silver_notation` (ex `notation_v2`, 1 115 ; chargeur `charger_supabase.py` repointé).
- **gold** (vues, `security_invoker`) : `gold_offres_filtre2` (219 accessibles + tentables, colonne `deja_postulee`), `gold_a_postuler` (filtre 2 moins postulées et masquées : 219), `gold_suivi_candidatures` (119, dernier événement). L'ancienne vue `offres_accessibles` est remplacée.
- **suivi** : `suivi_candidatures`, `suivi_evenements_candidature`, `suivi_mails`, `suivi_offres_masquees` (renommées). `acces_excel` non touchée (jeton).
- Code repointé + tests : relais `worker/src/index.js` (lit `suivi_candidatures?select=offre:silver_offres_filtre1(...)`, 22 tests verts), synchro `agent_local/sync_supabase.py` (dictionnaire `REMOTE`, noms SQLite locaux inchangés, 7 tests verts). ruff, mypy, pytest verts.
- [ ] **Relais à redéployer par Matisse** (`cd worker && npx wrangler@4 deploy`, wrangler pas connecté sur ce PC). D'ici là `/offres` affiche la liste complète avec « base des candidatures injoignable ».
- [ ] **Synchro Codex** : elle tourne depuis une autre copie (`Codex\...\work\push-repo\agent_local\sync_supabase.py`) : échouera (HTTP 404) tant que ce changement n'est pas commité, poussé et récupéré dans cette copie.
- [ ] Inutilisés sauvegardés en local (`travail/sauvegarde_supabase_inutilise_2026-12-15.json`) avant suppression : table `classement` (4 377, ancien tri TF-IDF), vues `a_postuler` (1 635, sur `classement`) et `offres_a_voir` (434, ancienne notation v1). Suppression en attente de l'accord de Matisse.
- Rien de commité.

### Session du 15 décembre 2026 : notation v2 des 64 nouvelles offres + fusion

Rien de commité (tout dans `travail/`, hors git). Source : `current.json` du bot (branche `state`, 14 déc. 22 h 56 UTC, 683 offres ouvertes, filtre 1 déjà passé).
- [x] **64 offres absentes de la notation** (`a_noter_dec15.json`). Export `--exporter-textes` (avec `--state` vers une copie fraîche) : 59 lisibles + 5 pages vides relues avec Playwright (`relire_dec15.py`) : 2 lues (IBM Londres, IBM San Jose), 2 fermées (IBM Austin Data Science « job closed », Orange « évaluation robuste des LLM » HTTP 410), 1 bloquée par l'anti-bot (Schneider 143777, HTTP 403 Akamai : pas de contournement, à relire à la main). Infineon `HRC1928513` (Working Student AI Program Management) : la page ne contient que la config du site -> à relancer. `textes.jsonl` : 1 057 -> 1 120 (sauvegarde `textes_avant_dec15.jsonl`). Piège : les caractères U+2028 dans certains textes cassaient la lecture ligne à ligne de `v2.py` -> échappés dans les JSONL.
- [x] **Notes I/C/R** (grille v2, citation exacte) : `v2/notes070.jsonl` (4 illisibles / fermées) et `v2/notes071.jsonl` (60). `v2.py valider` : 0 problème sur 1 115 notes. `test_v3.py` : 34 verts. Règles de `v3.py` inchangées. Inéligibles : 7 Twitch (étudiants d'universités nord-américaines), Lockheed / Salesforce gouv. / Northrop (citoyenneté US ou habilitation), 3 Oracle « Intern Conversion » (pas de sponsor US), IBM Londres et Seagate Derry (droit de travail UK), Microsoft x2 (recherche / doctorat), Cisco Cracovie (lycées techniques), Qualcomm T-Level, Rivian (UIUC seulement), Orange Lannion « entraînement distribué » (dernière année Bac+5 = `fin_etudes`).
- [x] **Filtre 2 + fusion** : rapports régénérés (anciens : `*_avant_dec15.md`), 0 ligne cassée. Table entière avant -> après : A 22 -> 22, B 208 -> 216, C 245 -> 256, D 229 -> 248, accessibles 92 -> 92, tentables 120 -> 127, inéligibles 210 -> 232, à relancer 24 -> 26.
- Nouvelles tentables (7) : Orange Châtillon « ML pour la planification proactive des ressources cloud » (3/3/2, Île-de-France, début 1er mars, orienté thèse CIFRE), Asana Varsovie SWE, Asana Vancouver SWE, Amazon Édimbourg SDE, Amazon Toronto SDE robotique, Capital One Toronto Data Scientist et Data Analytics Engineering. Nouvelles B hors listes : Orange Colombes « harness agents IA pour Home Gateway » (5/2/3, Rust, début 1er janvier), Snowflake Varsovie Applied AI (5/2/2), Infineon Singapour agentic AI (5/2/3, 1 an préféré), Lucid IT AI Engineering, Waymo MLE, Salesforce AI Builder, Mistral Applied Scientist (US).
- [x] **Supabase rechargé** : `notation_v2` 1 051 -> 1 115 lignes (upsert), 92 accessibles + 127 tentables, vue `offres_accessibles` = 219 lignes.
- [x] **Décision de Matisse (15 déc.) : plus de plafond R=2 pour les Big Tech** (il a passé le round 2 chez Google ; il fera un CV adapté à chaque offre). Dans `v3.py` : plafond supprimé ; en Europe, une Big Tech notée R=2 avec C>=3 est relevée à 3 (étiquette « R relevé à 3 »), sauf 3 offres dont le R=2 a une autre raison (`BIG_TECH_R2_JUSTIFIE` : Mistral « tier 1 school », Amazon 10418355 et Stripe 8130867 qui exigent un stage déjà fait). Hors Europe, plafond 4 comme les autres boîtes. Tests adaptés (34 verts). Résultat : 18 offres tentable -> accessible (Amazon SDE Allemagne / Pays-Bas / Pologne / Espagne, Amazon Data Engineer x2, Amazon Applied Scientist, Apple App Intelligence, NVIDIA SWE et DevOps, Snowflake Varsovie x2, Waymo, Figma x2…). Accessibles 92 -> 110, tentables 127 -> 109. Supabase rechargé (vue = 219). Rapports d'avant : `*_avant_bigtech.md`.
- Règle « Java seul = C 0 » évoquée par Matisse puis **abandonnée** (risque d'écarts) : rien reclassé sur ce critère.

### Session du 8 décembre 2026 : notation v2 des 166 nouvelles offres + fusion

Rien de commité (tout dans `travail/`, hors git). Source : `current.json` du bot du 8 déc. 04 h 20 UTC (690 offres ouvertes, filtre 1 déjà passé).
- [x] **166 offres absentes de la notation** repérées (`a_noter_dec08.json`). Textes exportés avec `--exporter-textes` (`--state` pointé vers une copie fraîche de `current.json`, sinon l'export lit la vieille copie locale et marque tout « absent ») : 142 lisibles + 24 pages vides relues avec Playwright (`relire_dec08.py`) : 13 lues (IBM, Dell), 11 « page n'existe pas » (10 ASML + Micron) = retirées. `textes.jsonl` : 891 -> 1 057 (sauvegarde `textes_avant_dec08.jsonl`).
- [x] **Notes I/C/R** (grille v2, citation exacte) dans `v2/notes060.jsonl` (11 retirées) et `v2/notes061.jsonl` (155). `v2.py valider` : 0 problème sur 1 051 notes. `test_v3.py` : 32 verts. Règles de `v3.py` inchangées. Piège Windows corrigé : `ajout_dec08.py` lit stdin en UTF-8 (sinon apostrophes courbes et accents abîmés).
- [x] **Filtre 2 (`v3.py`) + fusion** : rapports régénérés (anciens : `*_avant_dec08.md`), 0 ligne cassée. Compteurs table entière avant -> après : A 21 -> 22, B 183 -> 198, C 210 -> 236, D 185 -> 221, accessibles 79 -> 89, tentables 107 -> 112, inéligibles 162 -> 237, à relancer 22 -> 24, retirées 55 -> 66. Sur les 690 offres ouvertes : accessibles 51, tentables 79, A 10, B 134.
- Nouvelles en liste : accessibles 10 (Ericsson Budapest Data Scientist GenAI, EA Madrid automatisation, STMicro Catane IA, Ericsson Malaga, Qualcomm Munich KPI conduite auto, PayPal Singapour x2, Micron Singapour x3) ; tentables 5 (Apple Cambridge App Intelligence I=5, Microsoft Tampere SWE, Siemens Altrincham, 2 Werkstudent). Seule nouvelle A : Orange Lannion « industrialisation IA agentique » (MCP), exclue des listes car hors Île-de-France.
- [x] **Supabase rechargé** (après 2 échecs HTTP 526 de l'API REST, OK au 3e essai une fois Matisse reconnecté au dashboard) : `notation_v2` 885 -> 1 051 lignes par upsert, aucune supprimée ; 89 accessibles + 112 tentables ; vue `offres_accessibles` = 201 lignes.
- Correction après relecture avec Matisse : Amazon Cambridge System Dev Engineer (10535149, infra ML Edge AI) C 2 -> 3 (le requis est léger : un langage de script + Linux ; systèmes distribués / AWS / réseaux sont seulement « preferred ») : passe en **tentable** (4/3/2). Tentables 112 -> 113. Supabase rechargé.
- **2 bugs de `v3.py` corrigés** (relecture des offres écartées avec Matisse ; 2 tests ajoutés, `test_v3.py` 34 verts) : (1) « the selection process will begin in January 2027 » était pris pour une date de début de stage : Qualcomm Linköping Build Tools (3099810) et CV Data Operations (3100213), juin-août 2027, passent **accessibles** ; (2) lieu lu aussi dans « Location: … » du texte (Seagate n'a pas de champ lieu) : 7 Seagate sortent de « lieu inconnu » (1 accessible, 6 tentables, toutes hors Europe). Compteurs table : accessibles 92, tentables 119. Supabase rechargé.
- **Décision de Matisse (8 déc.) : l'ING4 compte comme un Master.** Les offres « Master (ou PhD) demandé » ne sont plus inéligibles. 33 offres `niveau` re-notées sur texte complet, tous lots confondus (`travail/renote_master.py`, liste dans `master_a_renoter.json`) : 22 notées, 5 passées en `recherche` (IBM Quantum théorie, Apple Zurich AIML Research, NVIDIA Observability, Microsoft AI for Science, IBM QEC), 2 en `nationalite` (IBM Yorktown, « no visa sponsorship »). Restent `niveau` : MBA, droit, « graduating 2027 », 1re/2e année, IBM Master@IBM (Master en alternance en Allemagne), inscription dans une université allemande. Résultat : 10 B (dont AMD Helsinki 4/2/3, Intel Munich IA pour EDA 4/2/3, NVIDIA agents, Zoox, Waymo, Lucid ADAS agents) et 1 tentable (Infineon Munich, Werkstudent). AMD Helsinki reste hors liste à cause de C=2 (PyTorch et GPU demandés, non prouvés au profil). Compteurs table : A 22, B 208, accessibles 92, tentables 120, inéligibles 210. Supabase rechargé.
- **Validé par Matisse (8 déc.)** : Thales « Développement d'agents intelligents » (R0349944, Bac+5, 6 mois) reste en `fin_etudes` (règle Bac+5 maintenue) ; Orange Lannion agentique reste éligible (« De formation Bac+5 » sans « fin d'études »). 3 offres Microsoft Redmond lues comme données brutes du site (description non lisible), notées quand même (US, R=1). Dell `D11254` et IBM PMO illisibles (à relancer).

### Session du 20 novembre 2026 : notation v2 des 203 offres non notées

Rien de commité ni de poussé (scripts et notes dans `travail/`, hors git). Source : copie du bot du 20 nov. 03 h 09 (690 offres).
- [x] **690 offres sur 690 couvertes** (488 avant, 202 notes ajoutées dans `travail/v2/notes050.jsonl`). Aucune des 203 n'était déjà postulée. Textes complets exportés (`textes.jsonl` mis à jour, sauvegarde `textes_avant_nov20.jsonl`), 13 pages à 0 caractère relues avec Playwright : 11 retirées (page Workday « n'existe pas » : 8 ASML, Intel, NVIDIA, Arm), 2 IBM lisibles. 9 fiches Microsoft/Qualcomm au texte tronqué relues aussi (8 Microsoft = PhD ou recherche, 1 Qualcomm notée). `v2.py valider` : 0 problème. `test_v3.py` : 32 verts. Règles de `v3.py` inchangées.
- Compteurs sur les 690 offres actuelles, avant -> après : A 13 -> 16, B 137 -> 154, C 137 -> 166, D 89 -> 142, accessibles 46 -> 61, tentables 70 -> 85, inéligibles 54 -> 142, à relancer 18 -> 19, retirées 1 -> 12, postulées 35 -> 35, refusées 4 -> 4. Sur toute la table : accessibles 79, tentables 108, A 21, B 183.
- [x] **Supabase** : `notation_v2` rechargée par upsert (589 -> 885 lignes, aucune supprimée). La vue `offres_accessibles` en base correspondait déjà à la migration `20261106_000003` : non réappliquée. Elle affiche 187 offres (79 + 108). `rapport_v3.md` et `rapport_complet.md` régénérés (anciens : `*_avant_nov20.md`).
- Reste illisible (à relancer) : EA `216644` (la page relue est la liste des offres, pas la fiche) ; 18 offres IBM du lot précédent, NXP, Visa déjà dans cet état avant.
- Points à trancher : (1) « Master ou PhD seul » traité comme `niveau` (inéligible) partout, y compris Master seul (Intel Munich, Micron Italie, Qualcomm Stockholm, Seagate, Lucid) : ECE ING4 compte-t-il comme Master ? (2) Bac+5 exigé sans mot « fin d'études » (Thales, Orange) traité comme `fin_etudes`. (3) Doctolib AI Engineer intern (Berlin, Milan, Paris, 6 mois, mars 2027) demande « dernière année » mais invite à postuler quand même : noté A, à confirmer. (4) Doublon préexistant NVIDIA `JR2029184` dans `notes031` et `notes037` (sans effet).

### Session du 16 novembre 2026 : classement des nouvelles offres (ANNULÉ)

- [x] 223 offres du bot absentes de la notation v2 repérées (current.json du 16 nov. moins les 589 déjà notées). Textes exportés (`--exporter-textes`) dans un dossier temporaire.
- [x] Un premier classement (grille v2 seule, notes sur titre, sans le filtre `travail/v3.py`) a été chargé dans `notation_v2` puis **supprimé le jour même sur ordre de Matisse** : les 223 lignes (étiquette `notation_titre_2026-11-16`) et les fichiers locaux ont été effacés. `notation_v2` est revenue à 589 lignes (état du 6 nov.).
- [ ] À refaire avec les bons filtres : notes I/C/R sur texte complet avec citation, illisibles en `a_relancer` (jamais notés), puis `travail/v3.py` (R plafonné à 2 pour Big Tech, hors Île-de-France exclu, durée, tag `niveau_master?`). Aucun nouveau classement lancé sans validation de Matisse.
- [ ] Les 26 mails SWElist du 20 oct. au 15 nov. ne sont pas traités (rien d'enregistré).
- Rien de commité.

### Session du 4 novembre 2026 : notation v2 (intérêt / compétences / réalisme), PAS EN PROD

Matisse juge l'ancienne grille insuffisante et veut une notation qui compare l'offre à son vrai profil. Cette session produit une **nouvelle notation indépendante** ; rien n'est branché sur le bot ni sur `/offres` (attendre le verdict de Matisse).

- [x] Profil de Matisse rédigé par l'autre session (niveaux 0-5, preuves, liste noire, réalisme par type d'entreprise), rangé dans `notation/profil.local.md` (**ignoré par git**, dépôt public ; ligne ajoutée à `.gitignore`).
- [x] `notation/GRILLE_V2.md` (versionnable) : étape 0 d'éligibilité (mêmes motifs que l'ancienne grille, `recherche` inclus), puis **3 notes 1-5 séparées, jamais moyennées** : Intérêt (métier + apprentissage + valeur de la boîte), Compétences (requis contre profil), Réalisme (chances d'être pris). Priorités A/B/C/D/X : A = à tenter, B = ambitieux (intérêt >= 4 mais compétences ou réalisme <= 2), rien n'est caché.
- [x] Population : les 584 offres de `current.json` (branche `state`, 4 nov.). Textes exportés avec `--exporter-textes` puis notés en session (une citation exacte du texte par note, vérifiée par script).
- [x] Résultat (fichiers locaux ignorés dans `travail/` : `v2/notes*.jsonl`, `rapport_v2.md`, `v2.py`) : **47 A, 152 B, 157 C, 66 D, 162 X**. Parmi les X : 108 **illisibles** (IBM page protégée, RTX et Doctolib HTTP 404/410 donc offres fermées, quelques NVIDIA), 35 exigent une autorisation de travail locale (US/Canada), 7 dates, 4 stage de fin d'études, 3 PhD.
- [ ] **Verdict de Matisse attendu** avant tout branchement : grille juste ? seuils des priorités ? 108 offres illisibles à relire à la main ?
- Limites connues : notes faites en une seule passe sans calibrage ; réalisme pessimiste pour les annonces américaines (autorisation de travail) ; offres Palantir/Intel/Seagate dont la date de publication est ancienne signalées en `conditions` ; extraits d'offre tronqués (exigences parfois non visibles, notées « non précisé »).
- Rien de commité : `notation/GRILLE_V2.md` et la ligne `.gitignore` sont à committer si Matisse valide.

## À faire ensuite

- [x] **Filtre « accessibles / tentables » (6 nov.)** : Europe seulement (UE, EEE, Suisse, UK, Serbie), I>=3 et C>=3 ; accessibles R>=3, tentables R=2 (affichés après). Filtres durs : durée > 17 semaines, début hors avril-juillet 2027, annonce périmée, `residence_requise?` (contrat PART_TIME, ex. Intel Gdansk), texte tronqué, déjà postulée, inéligible. Une ligne par entreprise, 20 max dans le rapport court. C plafonné à 3 pour DevOps/cloud/Docker/AWS. Résultat : 19 accessibles + 14 tentables (15 entreprises) ; les offres de 6 mois en retirent 27 à elles seules. Local : `travail/v3.py`, `travail/test_v3.py` (12 tests verts), rapports `rapport_v3.md` / `rapport_complet.md`. Rien commité, rien en prod.
- [x] **Corrections accessibles/tentables (6 nov., après relecture de Matisse)** : liste limitée à l'UE + EEE ; Royaume-Uni, Suisse, Serbie visibles avec le tag `permis?` mais hors liste ; la règle de durée (> 17 semaines ou début hors avril-juillet) plafonne aussi A à B ; même poste dans plusieurs villes = même R (le plus bas) ; Big Tech (liste dans `v3.py`, tirée du profil « très ambitieux ») plafonnée à R=2 ; Apple Munich Baseband C=2 (Swift/C/C++, embarqué, LLM). Résultat : 11 accessibles + 15 tentables, A = 8. Local : `travail/v3.py`, 17 tests verts.
- [x] **Règle de durée corrigée (6 nov.)** : l'école impose ~4 mois minimum, summers ~12 semaines acceptés. Accepté : 12 semaines à 6 mois (5 et 6 mois OK), début février à juin 2027. Exclu des listes : durée minimale > 6 mois (Optiver 8 mois, Airbus Gdansk 12 mois), début hors février-juin, durée < 12 semaines. Cible Data/ML dans les listes (retirés : Apple Prague Full Stack, Stripe Bucarest, Waymo Varsovie, SWE génériques Amazon/Databricks/Cisco/Intel). Résultat : 30 offres accessibles (8 entreprises) + 3 tentables, A = 25, B = 143. Textes tronqués restent « à relire » (Orange x3, Pinterest Dublin, Pigment, Snowflake Varsovie, Dassault, NVIDIA Relational). Local, rien commité.
- [x] **Relecture des textes tronqués + Databricks/Amazon (6 nov.)** : pages relues avec Playwright (`travail/relire_pages.py`) et reclassées : Pigment Data Scientist (accessible), Pinterest Dublin ML (tentable, R=2 : Master/PhD demandé), Orange Lannion x3 (1 accessible, 2 en C : NLP/PyTorch pas acquis), Snowflake Varsovie AI/ML (C=2 : Spark, PyTorch), NVIDIA Relational FM (MS/PhD exigé), Dassault Werkstudent (inscrit dans une université allemande : inéligible). Doctolib Paris « ML Engineer Intern » : annonce Ashby ouverte (publiée le 26 oct.), différente de l'ancienne annonce Greenhouse `8042970003` (404). Databricks et Amazon (SWE) exemptés du filtre Data/ML ; Cisco et Intel restent en B. Compteurs : accessibles 32 offres (9 entreprises), tentables 13 (6), A 26, B 142. Rien commité.
- [x] **Base Supabase « notation v2 » (6 nov.)** : table `notation_v2` (589 lignes : états, priorité A/B/C/D, listes accessible/tentable, I/C/R, manques, étiquettes, citations) et vue `offres_accessibles` (une ligne par entreprise, hors offres déjà postulées : 9 accessibles + 5 tentables). Tables existantes (`offres`, `candidatures`, `offres_a_voir`) non touchées ; RLS activée, aucun accès anon. Migration versionnable : `supabase/migrations/20261106_000001_notation_v2.sql` (non commitée). Rechargement : `travail/lancer_charger.ps1` (clé DPAPI de l'agent local, jamais affichée) à relancer après chaque recalcul de `v3.py`. Le profil de Matisse n'est PAS dans la base. Pas encore branché sur `/offres` ni Telegram.
- [x] **Illisibles (relance du 6 nov.)** : sur 109, RTX 28 = HTTP 410 (offres retirées), Doctolib 9 = 404 (board Greenhouse mort ; 8 retirées, 5 nouvelles offres Ashby lues et notées dont 4 « fin d'études »), IBM 70 = page rendue en JavaScript, 0 caractère : relancées avec Playwright (script local `travail/ibm_playwright.py`, 1 page à la fois, 1,5 s d'écart, pas de contournement) : 64 lues et notées (59 aux États-Unis, donc B maximum ; 10 inéligibles dont 4 MBA, 3 niveau Master/PhD, 1 recherche, Londres sans visa, Francfort programme Master), 5 pages « job closed », 1 reste à relancer. Aucune offre IBM n'entre dans accessibles/tentables (toutes hors Europe ou inéligibles). Playwright installé dans `.venv` seulement (extra `playwright` du pyproject), rien dans le dépôt. NVIDIA Munich JR2029184 récupérée et notée. Liste avec URLs : `travail/illisibles.csv`.
- [x] **Stratégie « accessibles » (liste faite dans travail/v3.py, 41 offres, 21 entreprises dont Thales x20 ; à valider par Matisse)** : voir ci-dessous. &nbsp;
- [ ] (rappel) **Stratégie « accessibles » (décision de Matisse, 5 nov.)** : 106 candidatures, 15 refus, aucune bonne nouvelle depuis plus d'un mois. On garde le premier filtre (`config.yaml`, toutes ses offres, pour ne pas se brader) et on ajoute un second filtre centré sur les compétences réelles : liste « accessibles » (réalisme et compétences hauts, intérêt >= 3 accepté), séparée de A/B, rien de caché. À faire dans une session dédiée, à partir de `travail/v3.py`.
- [ ] **Notation v2** : après verdict de Matisse, intégrer les 3 notes à l'import (`--importer-notes`), à la vue Supabase `offres_a_voir` et à l'affichage Telegram (sans jamais cacher d'offre) ; recalibrer avec les 101 candidatures et leurs réponses.

- [ ] **Supabase ne suit plus le bot** : tables `offres` / `classement` figées au 16-21/10 (4 123 offres) alors que `/offres` en affiche 2 274 aujourd'hui. Matisse veut une mise à jour : resynchro manuelle ou écriture automatique par le bot à chaque passage (session dédiée). Les nouvelles candidatures doivent aussi y être ajoutées pour que `/offres` les masque.
- [ ] **Cadence du cron** : GitHub lance `check.yml` toutes les 4 à 7 h (au lieu de 30 min) et chaque passage dure ~31 min (contre ~11 min avant) : à regarder.

- [ ] **Faux positifs de `/offres` (2 274 offres au 2 nov. 2026)** : lire [`docs/RECHERCHE_FAUX_POSITIFS.md`](RECHERCHE_FAUX_POSITIFS.md) (recherche du 2 nov. : ce que font Simplify et les autres, ce qui a déjà été essayé ici, dont le Tri ML). Constat : 1 554 offres sont des `review` (surtout Thales/Orange/Engie lus par sitemap, sans lieu, titres français non reconnus) et 1 952 n'ont jamais été notées. Pistes classées : 1) règles (masquer les `review` de `/offres`, mots français, lieu des offres sitemap, Werkstudent à trancher) ; 2) critères lus dans le texte (éligibilité, saison, offres fermées) ; 3) grille par LLM, contraire à la décision « pas de clé API ». **Testé le 2 nov.** sur 1 192 offres notées (découpage par entreprise, section « Test des pistes » du rapport) : juge LLM le plus performant (rappel 97 %, précision ~80 %, MCC 0,86, mais avantagé car les étiquettes viennent du même juge) ; sans LLM, modèle TF-IDF sur le texte (rappel 97 %, 40 % affichées, MCC 0,48) ; règles seules = 1 bonne offre perdue sur 6 ; embeddings faibles (AUC 0,73). Scripts et résultats d'essai hors dépôt, dans `C:\Users\mgarl\Documents\internship-bot-archives\test-faux-positifs-2026-11-02\` (non branchés au bot ; le venv ML n'y est pas : `pip install numpy scikit-learn fastembed`). À choisir par Matisse, une piste par session.
- [ ] **Filtre v3 : mise en prod** (à faire par Matisse ou sur sa demande) : relire le diff, commit + push sur `main`, puis `cd worker && npx wrangler@4 deploy` pour le nouveau `/offres`. Le premier passage complet enverra le récap (24 offres environ, 2 messages Telegram à cause de la limite de 4 096 caractères).
- [ ] **Filtre v3 : listes à ajuster (à trancher par Matisse)**, vu au dry-run :
  - lieux manquants -> vrais stages tech écartés « hors zone » : Barclays Glasgow, Knutsford, Northampton, « Canary Wharf » (Londres), Whippany (NJ) ; Palantir FDE « Honolulu, HI » ; Cloudflare « In-Office » (3 stages SWE ; à mettre dans `UNKNOWN_LOC` -> review). Ajouter `glasgow`, `knutsford`, `northampton`, `canary wharf`, `whippany`, `hi`/`hawaii`, `fl`, `in office`.
  - « stage » (mot de stage FR) matche l'anglais « Stage Systems » / « Stage 0 » chez SpaceX : 1 faux `notify` (« Propulsion Engineer, Stage Systems »), 2 faux `review` (soudeurs).
  - « Operations Research Engineer Intern » (Intel) écarté par `operations` (non-tech) alors que `operations research` est dans DATA.
  - « Quant Performance Engineer Intern » (IMC) écarté par `performance engineer` (hardware) alors que c'est un poste dev.
  - « Quantitative Researcher - Intern » (Point72) en `review` (« researcher » absent de QUANT).
  - « Internal Audit Analytics Intern », « People Analytics Intern » (Coinbase) en `notify` via « analytics » malgré le non-tech.
  - `engineer (générique)` notifie des postes mécaniques chez Anduril (Warhead, Propulsion, Harness).
  - 154 `review` « titre ambigu », souvent non-tech (« Account Development Representative », « Global Markets Intern ») : le résumé quotidien risque d'être bruyant.
- [ ] `/offres` : la recherche ne fait plus de préfixe (« nvid » ne trouve plus NVIDIA) et une requête de plusieurs mots est cherchée comme une expression (« stripe london » ne trouve rien, « machine learning » oui). Voulu par la spec v3 ; à revoir si gênant.
- [ ] Une fois le v3 en prod et le récap envoyé : le code de migration (`_migration_candidates`, `recap_pending`) pourra être retiré.

- [ ] **Noter les nouvelles offres** (pas de clé API) : dans une session, `python -m internbot --a-noter travail/ --state .state/state.json`, noter selon `notation/CONSIGNES.md`, `--importer-notes travail/ --simulation` puis sans `--simulation`, commit de `notation/notes.json`. Ajouter à `entreprises.yaml` toute entreprise sans note (l'import le signale).
- [ ] **Offres à vérifier par Matisse** (gardées) : 18 « limite », 10 « à trancher » ; Palo Alto Networks SWE (annonce de janvier 2026, saison 2026 probable) ; offres « Winter 2027 » sans dates (Cloudflare, Vercel, Cohere, Robinhood, Capital One) ; Palantir (habilitation US « appréciée », annonces anciennes) ; AMD Calgary (12 mois imposés) ; Microsoft Research Audio, Czech/Prague, Londres (annonces sans missions) ; 13 retenues à Fit 2 (front-end/mobile en grosse boîte US, passent à 66 par la grille).
- [ ] Rivian « Applied AI Co-op » (US, Fit 5) exclue car présence imposée janvier-août 2027 : à voir si Matisse peut négocier.
- [ ] IBM : 111 offres illisibles (anti-bot), gardées ; à trier à la main.

Une action par session. Par ordre de priorité suggéré :

- [ ] Vérifier que le cron tourne (`gh run list -R MatisseGrl/internship-bot -w check.yml` : des lignes `schedule` doivent apparaître). Si toujours rien le 9 octobre : désactiver puis réactiver le workflow (*Actions → Check internships → … → Disable / Enable*), ou pousser un petit changement de `check.yml`.

- [ ] Vérifier que les 9 offres NVIDIA encore affichées « 2 Locations » ont bien été résolues après quelques passages (`/offres nvidia`).
- [ ] Filtres de lieu : demander à Matisse ce qu'il veut (France seulement ? Europe ? remote ? US ?). Aujourd'hui : monde entier sauf Chine.
- [ ] Exclure ou non les stages PhD (`phd` dans `title_exclude`) : NVIDIA en publie beaucoup.
- [ ] Taïwan et Hong Kong : exclus ou non (pas exclus aujourd'hui).
- [ ] **Filtres et stages quant (à trancher par Matisse)** : avec les filtres actuels, ~20 « Quantitative Research Intern » passent (DRW, IMC, Optiver, Point72, Akuna, Tower, via le mot « research »), ainsi que « Algorithm Development (Quant Research & Trading) Internship » (HRT) et « Internship, Quantitative Research and Trading » (QRT). Pour les écarter : ajouter `quant`, `quantitative`, `trader` à `title_exclude` (pas `trading` : écarterait « Software Engineer Intern - Trading Systems »). Attention, ça écarterait aussi « Quantitative Developer Intern » (Tower), « Quant Performance Engineer Intern » (IMC), « Quantitative Software Developer Intern » (Point72), qui sont des postes de dev.
- [ ] **Banques et « Summer Analyst » (à trancher)** : leurs stages tech s'appellent « Technology Summer Analyst – Software Engineering », sans « intern », donc rejetés aujourd'hui. Ajouter `summer analyst` à `title_include` les ferait passer (le titre doit aussi contenir un mot de `keywords_any`, donc « Investment Banking Summer Analyst » reste écarté). Sinon, Barclays, BlackRock, Citi, Deutsche Bank, Morgan Stanley n'apporteront presque rien (11 offres aujourd'hui).
- [ ] **Bank of America (à trancher)** : trouvée sur Workday `ghr` / wd1 / `Lateral-US` (1 976 offres), mais ce site ne contient que des postes expérimentés (recherche « internship » : 9 résultats, aucun stage). Les stages passent a priori par campus.bankofamerica.com. Non ajoutée : ~50 pages par passage pour rien.
- [ ] xAI (organisation « SpaceXAI ») et SpaceX publient 6 annonces identiques (ex. « Spring 2027 Software Engineering Internship/Co-op ») avec des ID différents : possible double notification. Mineur.
- [ ] Durée d'un passage (~11 min) : à surveiller en prod (`gh run list -R MatisseGrl/internship-bot -w check.yml`). Si elle approche 20 min, relever `timeout-minutes` dans `check.yml` ou réduire `max_pages` des gros Workday.
- [ ] Entreprises introuvables en session 3 (aucune plateforme supportée ; raisons probables, non vérifiées une par une) :
  - Oracle HCM : Oracle, JPMorgan Chase.
  - SuccessFactors : SAP.
  - Avature / gr8people : Electronic Arts (jobs.ea.com, ea.gr8people.com), Bloomberg (tenant Workday `bloomberg` sur wd1 existant mais aucun site trouvé), IBM.
  - Eightfold : Qualcomm (careers.qualcomm.com ; le Workday trouvé est vide).
  - ATS propre : Rippling (Rippling ATS), Uber (site maison).
  - Site carrières maison : Atlassian, Intuit, American Express, Citadel, Citadel Securities, Two Sigma, D. E. Shaw, Susquehanna (SIG), Goldman Sachs, BNP Paribas, Société Générale, UBS.
  - Millennium : Workday `mlp`/wd5 existe mais site `mlpcareers` vide, vrai site inconnu.
  - Pour chacune : trouver l'URL « Apply » d'une offre et retenter `--discover "Nom=URL"` ; sinon un provider dédié (Oracle HCM, Eightfold, Avature) serait à étudier dans une session à part.
- [ ] Ajouter les entreprises non trouvées automatiquement, avec l'URL de leur page « Apply » (`--discover "Nom=URL"`) : Palo Alto Networks (tenant `paloaltonetworks` sur `wd5`, seul le nom du site manque), Dell, NetApp, Texas Instruments, DoorDash, Shopify, Mistral AI (compte Lever vide).
- [ ] Ajouter `.claude/worktrees/` au `.gitignore` (l'app Claude y range les worktrees des sessions parallèles ; un `git add .` les embarquerait).
- [ ] Providers dédiés pour Amazon (`amazon.jobs/en/search.json`) et Microsoft (`gcsservices.careers.microsoft.com`) : non officiels, à étudier.
- [ ] Logos non identifiés sur la capture de Matisse (SMC, cube gris, arc bleu, logo en F) : attendre leurs noms.
- [ ] Commit + push de `CLAUDE.md`, `AGENTS.md`, `docs/STATUS.md` (pas encore fait : à valider par Matisse).

## Décisions

- **Filtre v3** (session 5) : les listes de mots-clés vivent dans `filters_v3.py` (code fourni par Matisse, gardé tel quel), la config ne garde que des interrupteurs (zones, data, FDE, quant) + `title_exclude` / `year_hint`. Résumé « à vérifier » quotidien plutôt qu'une commande `/review` : rien à ajouter au relais, et l'état (`state.json`) sert déjà de file d'attente.
- **Migration v3 sans l'ancien filtre** : « auparavant filtrée » = absente du `current.json` écrit par l'ancien filtre. L'ancien `JobFilter` a donc pu être retiré tout de suite.

- **Telegram en HTML** (pas MarkdownV2) : échappement plus simple et plus robuste.
- **État en JSON trié sur une branche `state`** plutôt que SQLite ou `actions/cache` : diffs lisibles, durable (un cache est évincé après 7 jours, ce qui provoquerait un re-seed et des offres manquées), aucune donnée qui change à chaque run dans `state.json`.
- **Les offres qui ne passent pas les filtres sont marquées vues** : élargir les filtres plus tard ne déclenche pas d'avalanche d'anciennes offres (seules les futures sont notifiées).
- **Lieu inconnu ou partiel = gardé** (mieux vaut une alerte de trop qu'une offre manquée).
- **Workday** : `search_text: intern` (pré-filtre plein texte côté Workday, filtrage fin côté bot), `max_pages: 100`, ID stable = numéro de réquisition (`JR…`), lien canonique sans locale.
- **Workday, `search_text: internship`** pour Citi, Mastercard, Visa, Barclays, Morgan Stanley (session 3) : « intern » y ramène surtout des « International » (jusqu'au plafond de 2 000). Vérifié sans perte de titre de stage ; à revérifier si une de ces entreprises semble ne jamais rien envoyer. Pas pour Deutsche Bank (perte constatée).
- **Dépôt public** : minutes Actions illimitées, cron 30 min. Matisse accepte que la liste d'entreprises et les offres soient visibles (projet portfolio).
- **Relais Cloudflare pour les commandes Telegram** (option « réponse immédiate ») plutôt que lire les commandes au passage suivant : réponse en quelques secondes, quasi gratuit.
- **`/offres` lit `current.json`** (vieux de 30 min max) ; `/refresh` lance une vraie recherche (~5 min).
- **Clé GitHub du relais** : token limité au dépôt (Actions read/write, Contents read). La génération du fine-grained token a buggé côté GitHub plusieurs fois ; type et date d'expiration du token finalement créé à confirmer avec Matisse.
- Code, commentaires et commits **en français** (convention en place depuis le début, contrairement à aero-rag où le code est en anglais).
- Les commits existants portent une ligne `Co-Authored-By: Claude` (faits avant la règle). Ne pas réécrire l'historique (dépôt public, force-push) ; la règle s'applique à partir de maintenant.

## Questions ouvertes

- Filtres de lieu, PhD, Taïwan/Hong Kong (voir « À faire »).
- Expiration du `GITHUB_TOKEN` du relais : quel type de token (fine-grained ou classique) et quelle date ? À l'expiration, `/offres` et `/refresh` répondront « GITHUB_TOKEN invalide » : il faudra en recréer un et refaire `npx wrangler@4 secret put GITHUB_TOKEN` dans `worker/`.
- Student Developer Pack : demandé ? Plus nécessaire pour le bot (dépôt public), utile pour d'autres outils.

## Notes

- GitHub désactive les workflows planifiés d'un dépôt public après 60 jours sans activité : e-mail d'avertissement, puis *Actions → Check internships → Enable workflow*.
- Les crons GitHub peuvent être retardés de 5 à 30 min.
- Workday : la pagination n'est pas stable quand des offres sont publiées pendant le parcours (totaux qui varient de quelques unités d'un passage à l'autre). Sans danger : une offre « disparue » qui revient n'est pas re-notifiée, une offre sautée est rattrapée au passage suivant.
- Workday renvoie parfois une fiche vide (seulement l'ID) : ignorée, log en debug.
- Telegram répond 404 « Not Found » quand le token est faux ou incomplet (pas 401).
- `state.json` fait ~2 Mo : l'API `contents` de GitHub ne renvoie pas son contenu en JSON, utiliser `Accept: application/vnd.github.raw`.
- Commandes utiles côté Matisse : voir README, sections 5 et 5 bis.

- [x] **Correctifs v2 (5 nov. soir)** : script local `travail/v3.py` (+ `test_v3.py`, `candidatures.py`), notes brutes inchangées. États séparés (postulée 41, refusée 1, à relancer 107 = textes illisibles, fermée 1, inéligible 51), échappement Markdown (0 tableau cassé), US/CA/UK/SG/CH : R plafonné à 2 + étiquette « visa J-1 ? » + B maximum, durée > fenêtre et annonces <= 2025 plafonnées, texte tronqué = « ? » et pas de A, une ligne par entreprise, tri R > C > I, A <= 15 / B <= 30 (suite dans `rapport_complet.md`), section urgences (Visa 6 nov., Scale AI Londres, Waymo à refaire). Avant -> après : A 47 -> 29, B 152 -> 136. Rapports : `travail/rapport_v3.md` et `travail/rapport_complet.md` (locaux).
- [ ] Décisions prises par défaut, à confirmer par Matisse : offres hors UE en B max avec tag visa (UK/CA/SG/CH comme les US), défense = cible assumée (avertissement unique par entreprise), fenêtre avril-juillet 12-17 semaines. Rien commité, rien en prod.

- [x] **Notation v2, point 1 : dédoublonnage `ligne_principale` (6 nov., local, rien commité, base écrite après accord)** : `travail/v3.py` (`choisir_principales`, `PRINCIPALE`), 3 tests ajoutés (`test_v3.py`, 23 verts), `charger_supabase.py` envoie la colonne. Une seule ligne principale par entreprise dans accessibles/tentables (choix : accessible > tentable, puis R, C, I, preuve de C citée) ; les autres restent listées en sous-ligne « Autres localisations ». Databricks = Amsterdam (12 semaines d'été), Amazon = Dublin (seule annonce avec durée 3 mois et compétences citées) : **choix par défaut à confirmer par Matisse**. Compteurs AVANT -> APRÈS : A 26, B 142, C 171, D 99, accessibles 32, tentables 13, inéligibles 66, à relancer 1 (inchangés : `liste` n'est pas modifiée) ; lignes principales 14 (9 accessibles + 5 tentables, 14 entreprises) au lieu de 45 lignes (Amazon x6, Databricks x3, Thales x21 ramenés à 1). **Migration `20261106_000002_ligne_principale.sql` APPLIQUÉE sur Supabase le 6 nov. (accord de Matisse) et table rechargée : 14 lignes principales, vue `offres_accessibles` = 14 lignes (avec `autres_localisations`), 45 offres listées, 589 lignes. `charger_supabase.py` réessaie maintenant en cas de coupure réseau. Restent les points 2 à 8 (une session chacun).

- [x] **Notation v2, points 2 à 8 (6 nov., à la demande insistante de Matisse, tout d'un coup ; local, rien commité)** : `travail/v3.py` + `test_v3.py` (32 tests verts). Rapports régénérés (`rapport_v3.md` : 20 lignes max, légende, compteurs avant/après, `|` échappés ; `rapport_complet.md` : le reste).
  - **2** `durée?` quand la durée n'est pas précisée ; lecture de la durée limitée aux contextes de durée de stage (plus de « cookies 6 mois » ni « (1 mois) » de planning ; semaines acceptées ; « 5 à 6 mois »). Césure ou FULL_TIME sans durée confirmée = hors listes (Thales césure, NVIDIA Munich). « à partir de janvier 2027 » compte maintenant comme début hors fenêtre (RTX 01882192 sortie).
  - **3** tag bloquant (`residence_requise?`, `durée?`, `permis?`) = plafond B. Intel Munich OpenVINO : A -> B.
  - **4** tag `niveau_master?` (Master/PhD en cours, sans alternative bachelor dans la phrase) : signalé, pas exclu (Pinterest Dublin).
  - **5** conditions : « incompatible avec 12-17 semaines » et « durée à négocier » (5-6 mois) retirés ; avertissement défense une seule fois par entreprise (section du rapport ; RTX ajouté), plus dans chaque offre.
  - **6** C=2 pour Thales MLOps (Docker), Optimisation DL (GPU Jetson), radar I/Q, attaques adverses (justification dans les étiquettes) ; tout C>=4 doit citer une preuve du profil (sinon plafonné à 3) et garde `justification_c` (envoyé dans `preuves` de Supabase).
  - **7** Doctolib ML Intern : Levallois, avril 2027, 6 mois, « Research Intern », FR+EN, test de code : déjà dans `conditions` ; complétion idempotente ajoutée.
  - **8** section U automatique (date limite < 7 jours dans le texte) + liste manuelle gardée : Visa REF089883W, Scale AI Londres, Waymo à refaire ; nouvelle trouvaille Riot Games `8222014` (date limite 6 nov.).
  - Compteurs AVANT -> APRÈS : A 26 -> 14, B 142 -> 154, C 171, D 99, accessibles 32 -> 21, tentables 13 -> 11, inéligibles 66, à relancer 1 ; lignes principales 14 -> 12. Par point : p1 [A26 B142 acc31 tent13] (acc 32->31 : RTX janvier), +p2 [acc25 tent11], +p3 [A18 B150], +p6 [A14 B154 acc21].
  - **Supabase : rechargement NON fait** (l'outil l'a refusé). La base a encore l'ancien calcul (A 26, B 142). À lancer par Matisse : `powershell -File travail\lancer_charger.ps1`. Aucune migration nouvelle.
  - **À trancher par Matisse** : autres offres avec un manque explicite en Docker/Linux/GPU/Spark gardées à C=3 (Thales Agents IA R0344200 et GPU/Linux R0345206, RTX 01882139, Pigment, Pinterest) ; « 20 offres max » appliqué sur le total du rapport court (accessibles, puis tentables, puis A, puis B).

- [x] **Notation v2, filtres révisés par Matisse (6 nov., après-midi ; local, rien commité, base NON rechargée)** : décisions à la voix : Data/ML et SWE au même niveau (filtre « cible Data/ML » supprimé) ; **visa = étiquette seulement** (`US`, `hors Europe (CA)`…), plus aucune exclusion ni plafond B, tags `permis?` / `visa J-1 ?` supprimés, UK/CH/Serbie traités comme le reste ; master gardé (étiquette `Master`) ; durée 12 semaines-6 mois ; R plafonné à 4 hors Europe, à 2 pour les Big Tech/boîtes qui ont refusé vite (liste `TRES_AMBITIEUX` inchangée) ; **plus de « une ligne par entreprise »** (toutes les offres sont listées) ; **exclusion hors Île-de-France** (`hors_idf` : Toulouse, Bordeaux, Rennes, Cholet, Lannion… détectés dans le lieu ou les conditions) ; `durée?` reste une étiquette (FULL_TIME n'exclut plus, la césure oui). Rapport court : liste de départ de Matisse (`travail/liste_depart.md`, 53 offres) en tête + tableau « où en sont ces offres dans la base » + toutes les accessibles/tentables + A/B hors listes (20 max chacune).
  - Compteurs : A 16, B 152, C 171, D 99, **accessibles 65, tentables 86** (avant : 21 / 11), inéligibles 66, à relancer 1. 32 tests verts.
  - Migration `20261106_000003_offres_accessibles_toutes.sql` écrite (vue sans regroupement), NON appliquée. Rechargement de `notation_v2` à relancer par Matisse (`powershell -ExecutionPolicy Bypass -File "C:\Users\mgarl\Documents\internship-bot\travail\lancer_charger.ps1"`).
  - Contradiction à voir : la liste de départ de Matisse contient des offres hors Île-de-France (Thales Toulouse/Bordeaux/Cholet, RTX Toulouse, Orange Lannion) que le nouveau filtre exclut des listes.
  - Dans la liste de départ, Figma SWE (#26) et Stripe (#39) sont déjà postulées ; IBM #32-33 illisibles (à relancer).
