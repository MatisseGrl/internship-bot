# STATUS — internship-bot

Source de vérité sur l'avancement. À lire au début de chaque session, à mettre à jour à la fin de chaque action.

Dernière mise à jour : 24 décembre 2026 (tout en prod, relevé Workday fait par le PC deux fois par jour).

Journal détaillé des sessions du 8 octobre au 22 décembre : `travail/archives/STATUS_2026-10-08_au_2026-12-22.md` (local, hors git).

## État actuel

| Élément | État |
|---|---|
| Prod | branche `main`, workflow `check.yml`, cron toutes les heures. En pratique GitHub le lance toutes les 4 à 8 h et un passage dure 35 à 70 min |
| Mémoire du bot | branche `state` : `state.json` et `current.json`, écrits par le bot seul |
| Entreprises | 547 dans `config.yaml`, dont 84 suivies à la main. Toutes en prod |
| Relais Telegram | Cloudflare Worker `internbot-relay`, dernière version à redéployer (voir « À faire ») |
| Supabase | bronze, silver, gold, suivi. 3 439 lignes notées ou écartées. `gold_a_postuler` : 295 offres (24 décembre, après 9 candidatures passées dans le suivi) |
| Notation des nouvelles offres | tâche planifiée Claude « stages-notation-nouvelles-offres », 9 h 45 et 20 h 45. Scripts dans `travail/routine/` (local). Demande l'appli ouverte et le PC allumé |
| Règles de notation | `notation/GRILLE_V2.md`, appliquées par `travail/v3.py` (local) |
| Écriture dans Supabase | règles pour les agents (Grok, Claude, Codex) dans `docs/REGLES_SUPABASE.md` |
| `/offres` | utilise encore l'ancienne notation (`notation/notes.json`) et le tri automatique, pas la v2 |

Secrets en place (noms seulement) :
- GitHub Actions : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`
- Cloudflare : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `GITHUB_TOKEN`, `WEBHOOK_SECRET`

## À faire

Tâches reprises de l'ancien journal. Celles marquées (à vérifier) n'ont pas été recontrôlées.

- [ ] Workday : vérifier pendant quelques jours que la tâche Windows « InternshipBot-Workday » (8 h et 19 h) tourne bien. Journal : `state/releve_workday.log`.
- [ ] Notation automatique : vérifier le premier passage de la tâche Claude (24 décembre, 20 h 45).
- [ ] Bot Danone : correction de l'adresse des offres dans `config.yaml` à mettre en prod (après accord de Matisse). Le site sert en alternance deux listes d'adresses, dont une périmée.
- [ ] NXP : portail Workday en erreur (422, 429), même depuis le PC. À revoir ou à mettre en pause.
- [ ] Carrefour : site de recrutement en panne (« incident technique », pages en 410) ; 80 anciennes offres sans texte, à relire quand il remarche. Le serveur GitHub y est refusé (403).
- [ ] Tri : « Stage 2 » dans un titre américain (« New Glenn Stage 2 ») passe à tort pour un stage français.
- [ ] Fenêtre de début de stage : la grille dit février à juin 2027, des corrections du 22 décembre citent avril à juin. À trancher par Matisse.
- [ ] Relire les annonces SWElist illisibles (`bronze_swelist_annonces`, `premier_filtre = a_revoir`, raison « annonce illisible, a relire »).
- [ ] Redéployer le relais : `cd worker && npx wrangler@4 deploy` (Matisse). Sans cela, `/offres` ne masque pas les offres déjà postulées. (à vérifier)
- [ ] Alimenter `silver_offres_filtre1` depuis `current.json` à chaque mise à jour. Aujourd'hui la synchro se relance à la main.
- [ ] Brancher la notation v2 sur Telegram, après accord de Matisse.
- [ ] 3 offres Seagate au texte tronqué à relire.
- [ ] Synchro lancée depuis l'ancienne copie de Codex : récupérer la version de ce dépôt. (à vérifier)
- [ ] Choisir la source de vérité des candidatures entre le registre local (SQLite) et Supabase.
- [ ] Rattraper le suivi des candidatures de décembre dans Supabase : contrôle fait le 23 décembre, il manque des mails, des événements et quelques statuts. Attendre que Grok ait fini d'écrire.
- [ ] Supprimer les tables et vues Supabase inutilisées, après accord de Matisse (sauvegarde locale faite). (à vérifier)
- [ ] Cadence et durée des passages : comprendre pourquoi GitHub saute des heures.
- [ ] Filtre 1, listes à ajuster : lieux manquants (Glasgow, Knutsford, Northampton, Canary Wharf, Whippany, Hawaii, « In-Office »), « stage » anglais chez SpaceX, « operations research », « quant performance engineer ». (à vérifier)
- [ ] Entreprises jamais trouvées : reprendre la liste de `docs/SITES_BLOQUES.md`, section 8.

## Décisions

- **Notation** : toutes les règles sont dans `notation/GRILLE_V2.md`. Les notes et le profil restent hors git, car le dépôt est public.
- **Visa** : simple étiquette, sans effet sur les notes ni sur Gold.
- **France** : Île-de-France uniquement. Aucun poste de recherche.
- **Pas de clé API** pour la notation : elle se fait en session.
- **Filtre 1** : les mots-clés vivent dans `filters_v3.py`, la config ne garde que des interrupteurs. Un lieu inconnu est gardé.
- **Offres filtrées marquées vues** : élargir les filtres ne déclenche pas d'avalanche d'anciennes offres.
- **État en JSON sur la branche `state`** plutôt que SQLite ou `actions/cache` : lisible et durable.
- **Workday** : `search_text: intern`, sauf `internship` pour Citi, Mastercard, Visa, Barclays et Morgan Stanley. Identifiant stable = numéro de réquisition.
- **Telegram en HTML**, plus simple à échapper que MarkdownV2.
- **Relais Cloudflare** pour répondre aux commandes en quelques secondes. `/offres` lit `current.json`, `/refresh` lance un vrai passage.
- **Français** pour le code, les commentaires et les commits. Matisse est le seul auteur ; l'historique n'est pas réécrit.

## Questions ouvertes

- Filtre 1 : garder les stages PhD, Taïwan, Hong Kong et la recherche quantitative ?
- Banques : accepter les titres « Summer Analyst » de type technologie ?
- Type et date d'expiration du `GITHUB_TOKEN` du relais ? À l'expiration, `/offres` et `/refresh` ne répondront plus.

## Bon à savoir

- GitHub désactive les crons d'un dépôt public après 60 jours sans activité : *Actions → Check internships → Enable workflow*.
- La pagination Workday bouge pendant un passage : une offre sautée est rattrapée au suivant.
- Telegram répond 404, et non 401, quand le token est faux.
- `state.json` est trop gros pour l'API `contents` en JSON : utiliser `Accept: application/vnd.github.raw`.

## Dernières sessions

### 24 décembre 2026 : toutes les offres restantes notées

- [x] Décision de Matisse : plus de tri au titre, tout est lu. 627 offres lues et notées (dont Danone et LVMH, devenues lisibles), plus 25 anciennes annonces sans texte (Forvia, Wavestone, Sia, CEA, Groupe ADP, Dassault Aviation).
- [x] Entrées dans la liste : Forvia R&D (prototypes avec agents IA, Nanterre), Forvia informatique industrielle (Python), Dassault Aviation Cergy, Palantir FDSE Paris (déjà dans le suivi).
- [x] La routine de notation lit tout elle aussi. Outil de lecture rapide : `travail/routine/court.py`.
- [ ] Lemrock AI R&D (Paris, 5/4/3) reste hors liste à cause de la règle « pas de stage de césure » : à trancher.

### 24 décembre 2026 : notation des nouvelles offres et routine

- [x] Relevé Workday complet publié : 70 entreprises sur 71 (NXP en erreur). Tâche Windows testée en réel.
- [x] 305 nouvelles offres traitées (Workday et bot en ligne) : 217 notées, 88 inéligibles, preuves contrôlées mot pour mot. Notes dans `travail/v2/notes110-routine.jsonl`.
- [x] Tâche Claude créée pour refaire ce travail deux fois par jour. Elle n'ajoute que des lignes nouvelles dans Supabase, et seulement ses propres notes.
- [x] À savoir : le premier envoi a aussi emporté les 69 notes de start-ups d'une autre session, avant l'accord prévu. Script corrigé depuis.

### 24 décembre 2026 : stages dans les start-ups françaises

- [x] Environ 150 start-ups et scale-ups françaises relues en direct : 168 stages et alternances ouverts, la plupart des postes tech réservés à la dernière année.
- [x] 3 offres absentes de Supabase notées et ajoutées : Alan (CTO Founder Associate), Planisware (analyse de conversations), Linkup (New York). Notes dans `travail/v2/notes102-dec24-startups.jsonl`, outils dans `travail/startups-dec24/`.
- [x] Les 70 offres de start-ups restantes lues : 69 notées en local (`travail/v2/notes103-dec24-startups.jsonl`), 1 annonce Scaleway trop vide. Une seule entre dans la liste : Pelico (candidature spontanée).
- [x] Ces 69 lignes sont dans Supabase (vérifié une par une), contrôles de `docs/REGLES_SUPABASE.md` à 0.
- [ ] Lecture de Cocoparks à réparer (aucune annonce reconnue).

### 24 décembre 2026 : cabinets de conseil et chargement de Supabase

- [x] 14 cabinets ajoutés. Lus automatiquement : Oliver Wyman, Kearney, Accenture, EY, KPMG, BearingPoint, AlixPartners, Eleven. À la main avec un lien : McKinsey (et QuantumBlack), Bain, Strategy&, L.E.K., Simon-Kucher, Mars & Co.
- [x] Big Four lus en réel. Deloitte et KPMG publient des stages tech à Paris, presque tous réservés à la fin d'études ; aucun stage chez EY Paris ni stage tech chez PwC Paris ce jour-là.
- [x] Tri : un « consultant stagiaire Data & IA » à Paris n'est plus masqué. Workday : ville lue dans l'adresse quand le lieu est vide (Accenture).
- [x] Newcastle ajouté aux zones voulues (décision de Matisse), dans le bot et dans la grille. Oliver Wyman Data & Analytics (10 semaines, candidature avant le 15 janvier 2027) accepté par exception.
- [x] Relevé Workday fait par le PC (`agent_local/releve_workday.py`, tâche Windows à 8 h et 19 h), déposé sur la branche `releves` et lu par le bot quand Workday le refuse.
- [x] Supabase chargé avec `travail/corrections-dec23/charger_paris.py` (ne pas utiliser `charger_supabase.py`, qui écrase tout). Contrôles de `docs/REGLES_SUPABASE.md` à 0, aucune candidature modifiée.

### 23 décembre 2026 : Paris, États-Unis et Londres

- [x] SBF 120 : chaque société est lue automatiquement ou suivie à la main avec un lien (`docs/SITES_BLOQUES.md`). 19 entreprises Workday ajoutées.
- [x] Tri, refus périmés, zones et lecture des annonces corrigés dans le code, avec des tests.
- [x] Environ 570 offres lues et notées.

### 23 décembre 2026 : deuxième lot d'employeurs parisiens

- 628 noms cherchés (SBF 120, French Tech, start-ups IA) sur Ashby, Greenhouse, Lever, SmartRecruiters, Teamtailor, Recruitee et Welcomekit, plus les portails des grands groupes. Workable a bloqué la recherche : non couvert.
- 168 entreprises ajoutées à `config.yaml`, toutes relues avec les vrais lecteurs : 113 offres « à notifier » au filtre 1, dont 78 en Île-de-France, avant le tri automatique.
- SBF 120 (liste élargie de 136 noms, base décembre 2024) : 44 lues automatiquement, 5 suivies à la main, 87 absentes. Raisons connues dans `docs/SITES_BLOQUES.md`.
- `check.yml` : limite d'un passage portée de 50 à 100 min.
- Outils et résultats : `travail/paris-dec23/` (`generer.py`, `ecrire.py`, `verif.py`).

### 23 décembre 2026 : contrôle des écritures de Grok

- [x] Mails comparés à Supabase, en lecture seule : aucune donnée modifiée. Les contrôles de `docs/REGLES_SUPABASE.md` sont à 0 et les corrections signées `maj_grok` ont survécu au rechargement du 23 décembre.
- [x] Écarts trouvés : des mails non enregistrés, donc des offres déjà postulées encore en Gold, et des statuts changés le 21 décembre sans preuve à jour ni événement (auteur inconnu).
- [x] Grok applique une fenêtre de début d'avril à juin 2027, la grille dit février à juin : 3 offres écartées pour un début en mars. Dépend de la décision en attente dans « À faire ».

### 23 décembre 2026 : nouvelles offres du bot et de SWElist

- [x] Bot : relevé du 23 décembre, 23 offres notées, 116 offres fermées ou écartées sorties du snapshot Silver actif.
- [x] SWElist : 2 995 annonces ajoutées en Bronze, 284 offres notées.
- [x] Snapshot Silver actif (bot et collectes manuelles) : 1 489 offres. `gold_a_postuler` passe de 196 à 354.
- [x] Contrôles de `docs/REGLES_SUPABASE.md` passés. Priorité vidée pour AXA 46960679360 et MBDA 20110 (plus à trier). Fichiers de travail dans `travail/maj-dec23/`.

### 22 décembre 2026 : règles Supabase pour les agents

- [x] `docs/REGLES_SUPABASE.md` : droits par table, valeurs permises, modèles SQL, contrôles et compte rendu. Rédigé d'après le schéma réel, aucune donnée modifiée dans la base.

### 22 décembre 2026 : rangement du dépôt

- [x] README court pour présenter le projet, documentation complète déplacée dans `docs/GUIDE.md`.
- [x] Anciens documents dans `docs/archives/`, racine nettoyée, STATUS raccourci.
- [x] Aucun changement du comportement du bot : seuls des messages d'aide pointent vers `docs/GUIDE.md`.
- [x] Fusion dans `main`. Branches `claude/` déjà intégrées supprimées sur GitHub ; `claude/reprise-tri-ml` gardée, car elle contient du travail non fusionné.

### 22 décembre 2026 : règles officielles

- [x] `notation/GRILLE_V2.md` mise d'accord avec le filtre réel, synchro et 3 migrations Gold publiées.
- [x] AXA 46960679360 retirée (page en 404 confirmée).

### 21 et 22 décembre 2026 : révision des notes

- [x] Notes et exclusions relues avec les CV du 22 décembre, Supabase rechargé et identique au local. Détails et scripts dans `travail/revision-cv/`.
