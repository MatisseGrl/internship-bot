# Internship Bot

[![Tests](https://github.com/MatisseGrl/internship-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/MatisseGrl/internship-bot/actions/workflows/tests.yml)

**A bot that watches the career sites of 700+ companies and sends me every new internship that matches my criteria on Telegram.**
It runs unattended on GitHub Actions. Postings are then scored and ranked in a Postgres database.

```
🆕 Salesforce
Summer 2027 Intern - Software Engineer
📍 California - San Francisco · California - Palo Alto · New York - New York · …
📅 2026-08-31
🔗 View posting
```

*Example alert, translated: the bot writes to me in French.*

## Why I built it

Internships open at different times on hundreds of separate sites, and the good ones close fast.
Job boards are late or noisy, so I went straight to the source: each company's own career site.

## How it works

```mermaid
flowchart LR
    A[Career sites] --> B[Python bot<br>GitHub Actions]
    B --> C[Filter 1<br>role, location, year]
    C --> D[Telegram alerts]
    C --> E[(Supabase<br>Postgres)]
    E --> F[Scoring<br>interest, skills, realism]
    F --> G[Filter 2<br>dates, duration, location]
    G --> H[Ranked postings<br>and tracking]
```

1. **Collect.** One module per hiring platform: Workday, Greenhouse, Lever, Ashby, SmartRecruiters, Eightfold, Oracle HCM and more. Sites that refuse bots are followed by hand.
2. **Filter.** Rules on the title and location remove irrelevant postings.
3. **Alert.** New matches go to Telegram. A Cloudflare Worker answers the `/offres` (postings), `/refresh` and `/statut` (status) commands.
4. **Score.** Each posting gets three grades from 1 to 5, each backed by an exact quote from the posting.
5. **Rank.** SQL views list the open postings worth applying to.

## Design guarantees

| Guarantee | How |
|---|---|
| No flood of alerts | The first time a company is checked, its postings are saved silently |
| No duplicates | A posting is identified by its company and its ID |
| No lost posting | It is marked as seen only after the message was sent |
| Isolated failures | One broken site never blocks the others |
| Polite scraping | One request at a time, a delay per domain, no anti-bot workaround |

## Tech stack

- **Bot:** Python 3.11+, `requests`, `pydantic`
- **Infrastructure:** GitHub Actions, Supabase (Postgres), Cloudflare Workers (JavaScript)
- **Quality:** `pytest` with no network access, `ruff`, `mypy` in strict mode, CI on every push

| Folder | Content |
|---|---|
| [`src/internbot/`](src/internbot) | The bot: collection, filters, notifications, state |
| [`tests/`](tests) | Tests and recorded site responses |
| [`worker/`](worker) | Cloudflare relay for the Telegram commands |
| [`supabase/migrations/`](supabase/migrations) | Database schema |
| [`notation/`](notation) | Scoring rules |
| [`agent_local/`](agent_local) | Local tools: application tracking, sync |
| [`config.yaml`](config.yaml) | Companies and filters |

The `state` branch is the bot's memory: it stores the postings already seen.

## Try it

```bash
git clone https://github.com/MatisseGrl/internship-bot.git
cd internship-bot
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
python -m internbot run --dry-run --company Salesforce   # sends and writes nothing
pytest
```

## Documentation

Code comments and detailed docs are in French:
[full guide](docs/GUIDE.md) · [scoring rules](notation/GRILLE_V2.md) · [blocked sites](docs/SITES_BLOQUES.md) · [false-positive study](docs/RECHERCHE_FAUX_POSITIFS.md)
