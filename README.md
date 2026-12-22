# internbot

[![Tests](https://github.com/MatisseGrl/internship-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/MatisseGrl/internship-bot/actions/workflows/tests.yml)

Un bot qui surveille les sites carrières de plus de 260 entreprises et envoie sur Telegram
chaque nouvelle offre de stage qui correspond à mes critères. Il tourne seul sur GitHub Actions.
Les offres sont ensuite notées et classées dans une base Supabase.

```
🆕 Salesforce
Summer 2027 Intern - Software Engineer
📍 California - San Francisco · California - Palo Alto · New York - New York · …
📅 2026-08-31
🔗 Voir l'offre
```

## Fonctionnement

```mermaid
flowchart LR
    A[Sites carrières] --> B[Bot Python<br>GitHub Actions]
    B --> C[Filtre 1<br>métier, lieu, année]
    C --> D[Alertes Telegram]
    C --> E[(Supabase)]
    E --> F[Notation<br>intérêt, compétences, réalisme]
    F --> G[Filtre 2<br>dates, durée, lieu]
    G --> H[Offres classées<br>et suivi]
```

1. **Collecte.** Un module par plateforme : Workday, Greenhouse, Lever, Ashby, SmartRecruiters,
   Eightfold, Oracle HCM et d'autres. Les sites qui refusent les robots sont suivis à la main.
2. **Filtre 1.** Des règles sur le titre et le lieu écartent ce qui est hors sujet.
3. **Alertes.** Telegram pour les nouvelles offres. Un relais Cloudflare répond aux commandes
   `/offres`, `/refresh` et `/statut`.
4. **Notation.** Trois notes de 1 à 5, chacune justifiée par une citation exacte de l'annonce.
   Les règles sont dans [GRILLE_V2.md](notation/GRILLE_V2.md).
5. **Classement.** Des vues SQL donnent les offres encore ouvertes auxquelles postuler.

## Garanties

- **Pas d'avalanche** : au premier passage d'une entreprise, ses offres sont enregistrées sans alerte.
- **Pas de doublon** : une offre est identifiée par son entreprise et son numéro.
- **Pas d'offre perdue** : elle n'est marquée vue qu'après un envoi réussi.
- **Pannes isolées** : un site qui échoue ne bloque pas les autres.
- **Respect des sites** : une requête à la fois, délai par domaine, aucun contournement d'anti-bot.

## Technique

Python 3.11+ (`requests`, `pydantic`), Supabase (Postgres), Cloudflare Workers (JavaScript).
Tests sans réseau avec `pytest`, contrôle avec `ruff` et `mypy` strict.

| Dossier | Contenu |
|---|---|
| [`src/internbot/`](src/internbot) | le bot : collecte, filtres, notifications, état |
| [`tests/`](tests) | tests et réponses de sites enregistrées |
| [`worker/`](worker) | relais Cloudflare pour les commandes Telegram |
| [`supabase/migrations/`](supabase/migrations) | schéma de la base |
| [`notation/`](notation) | règles de notation et notes utilisées par `/offres` |
| [`agent_local/`](agent_local) | outils locaux : suivi des candidatures, synchro |
| [`docs/`](docs) | guide, avancement, sites bloqués, archives |
| [`config.yaml`](config.yaml) | entreprises surveillées et filtres |

La branche `state` est la mémoire du bot : il y écrit seul les offres déjà vues.

## Essayer

```bash
git clone https://github.com/MatisseGrl/internship-bot.git
cd internship-bot
python -m venv .venv
source .venv/bin/activate              # Windows : .venv\Scripts\activate
pip install -e ".[dev]"
python -m internbot run --dry-run --company Salesforce   # n'envoie et n'écrit rien
pytest
```

## Documentation

- [Guide complet](docs/GUIDE.md) : installation, configuration, déploiement, dépannage
- [Règles de notation](notation/GRILLE_V2.md)
- [Sites bloqués](docs/SITES_BLOQUES.md) : ce que le bot ne lit pas, et pourquoi
- [Recherche sur les faux positifs](docs/RECHERCHE_FAUX_POSITIFS.md) : mesures du tri automatique
- [Avancement](docs/STATUS.md)
