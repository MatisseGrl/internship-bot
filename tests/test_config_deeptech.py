"""Motifs de config.yaml pour les portails deeptech (robotique, électronique, spatial)."""

from __future__ import annotations

from pathlib import Path

import pytest
import responses

from internbot.config import CompanyConfig, load_config
from internbot.providers import get_provider_class
from tests.conftest import make_http

RACINE = Path(__file__).resolve().parents[1]
UUID = "f68e1a39-75bb-4c6f-a5ba-74467292b126"


@pytest.fixture(scope="module")
def entreprises() -> dict[str, CompanyConfig]:
    return {c.name: c for c in load_config(RACINE / "config.yaml").companies}


CAS = [
    (
        "Flying Whales",
        """<div class="job"><h3 class="job_title">DÉVELOPPEUR BANC DE TEST</h3>
        <div class="job_city">Suresnes</div> <div class="job_type">Stage</div>
        <div class="arrow"></div>
        <a href="https://www.flying-whales.com/job/dev-banc/" class="job_link"></a></div>
        <div class="job"><h3 class="job_title">ACHETEUR</h3>
        <div class="job_city">Bordeaux</div> <div class="job_type">CDI</div>
        <a href="https://www.flying-whales.com/job/acheteur/" class="job_link"></a></div>""",
        [
            ("dev-banc", "Stage - DÉVELOPPEUR BANC DE TEST", "Suresnes"),
            ("acheteur", "CDI - ACHETEUR", "Bordeaux"),
        ],
    ),
    (
        "Gama",
        f'<h3><a class="card-link" href="/gama/sales-{UUID}">\n Software Intern \n</a></h3>',
        [(UUID, "Software Intern", "")],
    ),
    (
        "Coyote",
        """<h2 class="title-offers"><a
        href="/fr/company/coyotesystem/vacancy/w67mk-dev-h-f/">Développeur (H/F)</a></h2>
        <p><strong class="contract_type">Stage</strong><span class="locality">Suresnes</span></p>
        """,
        [("w67mk", "Stage - Développeur (H/F)", "Suresnes")],
    ),
    (
        "Welinq",
        """<div role="listitem" class="job_item w-dyn-item"><p id="a">Software Intern</p>
        <p id="b">Algo</p><p id="c">Paris, France</p>
        <a id="d" href="/career/software-intern" class="btn">Apply</a></div>""",
        [("software-intern", "Software Intern", "Paris, France")],
    ),
    (
        "STRYX AI",
        """<a class="listing__row" href="/careers/cv-intern"> <div>
        <h2 class="listing__title">Computer Vision Intern</h2><p>IA</p></div>
        <span class="listing__meta">France</span> </a>""",
        [("cv-intern", "Computer Vision Intern", "France")],
    ),
    # Une page sans offre, mais avec la candidature spontanée, n'est pas une panne.
    ("Stanley Robotics", '<a href="/jobs/candidatures-spontanees">Spontaneous</a>', []),
]


@pytest.mark.parametrize(("nom", "page", "attendu"), CAS, ids=[c[0] for c in CAS])
@responses.activate
def test_portail_html(
    entreprises: dict[str, CompanyConfig],
    nom: str,
    page: str,
    attendu: list[tuple[str, str, str]],
) -> None:
    config = entreprises[nom]
    responses.get(config.opt("url"), body=page)

    jobs = get_provider_class(config.provider)(make_http()).fetch_jobs(config)

    assert [(j.job_id, j.title, j.location) for j in jobs] == attendu


@responses.activate
def test_greenerwave_lit_le_flux_welcomekit(entreprises: dict[str, CompanyConfig]) -> None:
    config = entreprises["Greenerwave"]
    offre = {
        "reference": "GREEN_1",
        "name": "Software Engineer – Internship",
        "slug": "software-engineer-internship_paris",
        "office": {"city": "Paris"},
        "published_at": "2026-12-23T12:03:47.893+01:00",
    }
    responses.get(config.opt("url"), json={"name": "Greenerwave", "jobs": [offre]})

    (job,) = get_provider_class(config.provider)(make_http()).fetch_jobs(config)

    assert (job.job_id, job.location, job.posted_at) == ("GREEN_1", "Paris", "2026-12-23")
    assert job.url.endswith("/greenerwave/jobs/software-engineer-internship_paris")
    assert "organization_reference=rMhj57" in str(responses.calls[0].request.url)


@responses.activate
def test_netatmo_demande_toutes_les_offres(entreprises: dict[str, CompanyConfig]) -> None:
    """« intern » seul ratait les titres en « Stage - … »."""
    config = entreprises["Netatmo"]
    responses.get(
        "https://api.smartrecruiters.com/v1/companies/Netatmo/postings",
        json={"totalFound": 1, "content": [{"id": "1", "name": "Stage - Dev embarqué"}]},
    )

    (job,) = get_provider_class(config.provider)(make_http()).fetch_jobs(config)

    assert job.title == "Stage - Dev embarqué"
    assert "q=" not in str(responses.calls[0].request.url)
