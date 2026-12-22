# STATUS — internship-bot

Source de vérité sur l'avancement. À lire au début de chaque session, à mettre à jour à la fin de chaque action.

Dernière mise à jour : 22 décembre 2026 (rangement du dépôt).

Journal détaillé des sessions du 8 octobre au 22 décembre : `travail/archives/STATUS_2026-10-08_au_2026-12-22.md` (local, hors git).

## État actuel

| Élément | État |
|---|---|
| Prod | branche `main`, workflow `check.yml`, cron toutes les heures. En pratique GitHub le lance toutes les 4 à 8 h et un passage dure 35 à 70 min |
| Mémoire du bot | branche `state` : `state.json` et `current.json`, écrits par le bot seul |
| Entreprises | 269 dans `config.yaml`, dont 35 suivies à la main et 1 en pause. Les 53 employeurs franciliens sont en prod |
| Relais Telegram | Cloudflare Worker `internbot-relay`, dernière version à redéployer (voir « À faire ») |
| Supabase | bronze, silver, gold, suivi. 1 355 notes. Gold : 242 offres, dont 47 en Île-de-France |
| Règles de notation | `notation/GRILLE_V2.md`, appliquées par `travail/v3.py` (local) |
| `/offres` | utilise encore l'ancienne notation (`notation/notes.json`) et le tri automatique, pas la v2 |

Secrets en place (noms seulement) :
- GitHub Actions : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`
- Cloudflare : `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, `GITHUB_TOKEN`, `WEBHOOK_SECRET`

## À faire

Tâches reprises de l'ancien journal. Celles marquées (à vérifier) n'ont pas été recontrôlées.

- [ ] Redéployer le relais : `cd worker && npx wrangler@4 deploy` (Matisse). Sans cela, `/offres` ne masque pas les offres déjà postulées. (à vérifier)
- [ ] Alimenter `silver_offres_filtre1` depuis `current.json` à chaque mise à jour. Aujourd'hui la synchro se relance à la main.
- [ ] Brancher la notation v2 sur Telegram, après accord de Matisse.
- [ ] Relire 109 annonces sans description (Carrefour 80, Forvia 14, Wavestone 5, Sia 4, CEA 3, Groupe ADP 2, Dassault Aviation 1) et 3 offres Seagate au texte tronqué.
- [ ] Synchro lancée depuis l'ancienne copie de Codex : récupérer la version de ce dépôt. (à vérifier)
- [ ] Choisir la source de vérité des candidatures entre le registre local (SQLite) et Supabase.
- [ ] Contrôler que le suivi des candidatures de décembre est complet dans Supabase (détail dans le journal local). (à vérifier)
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
