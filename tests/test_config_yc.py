"""Portails des entreprises Y Combinator : motifs de config.yaml et provider Rippling."""

from __future__ import annotations

from pathlib import Path

import pytest
import responses

from internbot.config import CompanyConfig, load_config
from internbot.errors import ProviderError, ProviderFormatError
from internbot.providers import get_provider_class
from internbot.providers.rippling import RipplingProvider
from tests.conftest import company, make_http

RACINE = Path(__file__).resolve().parents[1]
ID = "928ffdca-b316-40ce-b82b-94b570919bcd"
RIPPLING = "https://api.rippling.com/platform/api/ats/v1/board/acme/jobs"


@pytest.fixture(scope="module")
def entreprises() -> dict[str, CompanyConfig]:
    return {c.name: c for c in load_config(RACINE / "config.yaml").companies}


CAS = [
    (
        # Chaque offre a deux liens : le titre, puis « postuler » (à ne pas compter).
        "Whatnot",
        f"""<a href="/careers/roles/{ID}"><p class="t">Software Engineer Intern</p></a>
        <section><div><svg></svg></div><strong class="b">New York, NY</strong></section>
        <a href="/careers/roles/{ID}"><strong>Apply</strong></a>""",
        [(ID, "Software Engineer Intern", "New York, NY")],
        f"https://www.whatnot.com/careers/roles/{ID}",
    ),
    (
        "Deel",
        f"""## Open jobs

- [Engineer [AI] | EMEA](https://jobs.deel.com/deel/job-details/{ID}/overview): France, Spain · Full
""",
        [(ID, "Engineer [AI] | EMEA", "France, Spain")],
        f"https://jobs.deel.com/deel/job-details/{ID}/overview",
    ),
    (
        "Corgi",
        """<a href="/careers#open-positions">Jobs</a>
        <a class="r" href="/careers/intern-1a"><div><h3>Software Intern</h3><p>Engineering ·
        London · San Francisco, CA · £35K – £45K · Any experience</p></div></a>
        <a class="r" href="/careers/dev-2b"><div><h3>Dev</h3><p>Design · London · Any experience</p>
        </div></a>""".replace("·\n        ", "· "),
        [
            ("intern-1a", "Software Intern", "London · San Francisco, CA"),
            ("dev-2b", "Dev", "London"),
        ],
        "https://corgi.com/careers/intern-1a",
    ),
    (
        "Starcloud",
        """<source><job> <title><![CDATA[GNC Intern]]></title> <date>Tue</date>
        <referencenumber>job-20</referencenumber>
        <url>https://starcloud.octbr.ai/jobs/gnc-x?utm_source=indeed&amp;utm_medium=b</url>
        <city><![CDATA[Woodinville, WA]]></city></job></source>""",
        [("job-20", "GNC Intern", "Woodinville, WA")],
        "https://starcloud.octbr.ai/jobs/gnc-x",
    ),
    (
        "Hightouch",
        f"""<a class="g" href="/careers/{ID}"><p class="a">Software Intern </p>
        <div class="b"><p class="c">New York</p></div></a>""".replace("\n        ", ""),
        [(ID, "Software Intern", "New York")],
        f"https://hightouch.com/careers/{ID}",
    ),
    (
        "OneChronos",
        '<a href="/pdfs/intern-nyc.pdf" target="_blank"><li class="f"><div><h3 class="t">Quant Dev'
        ' Intern</h3><h4 class="s">NYC</h4></div></li></a>',
        [("intern-nyc", "Quant Dev Intern", "NYC")],
        "https://www.onechronos.com/pdfs/intern-nyc.pdf",
    ),
]


@pytest.mark.parametrize(("nom", "page", "attendu", "lien"), CAS, ids=[c[0] for c in CAS])
@responses.activate
def test_portail_html(
    entreprises: dict[str, CompanyConfig],
    nom: str,
    page: str,
    attendu: list[tuple[str, str, str]],
    lien: str,
) -> None:
    config = entreprises[nom]
    responses.get(config.opt("url"), body=page)

    jobs = get_provider_class(config.provider)(make_http()).fetch_jobs(config)

    assert [(j.job_id, j.title, j.location) for j in jobs] == attendu
    assert jobs[0].url == lien


@responses.activate
def test_rippling_regroupe_les_villes_d_une_meme_offre() -> None:
    def ligne(uuid: str, ville: str) -> dict[str, object]:
        return {
            "uuid": uuid,
            "name": "Software Intern",
            "url": f"https://ats.rippling.com/acme/jobs/{uuid}",
            "workLocation": {"label": ville, "id": ville},
        }

    responses.get(
        RIPPLING, json=[ligne("a", "San Francisco, CA"), ligne("b", "Paris"), ligne("a", "NYC")]
    )

    jobs = RipplingProvider(make_http()).fetch_jobs(company("Acme", "rippling", board="acme"))

    assert [(j.job_id, j.location) for j in jobs] == [
        ("a", "San Francisco, CA · NYC"),
        ("b", "Paris"),
    ]
    assert jobs[0].url == "https://ats.rippling.com/acme/jobs/a"


@responses.activate
def test_rippling_signale_un_format_inattendu() -> None:
    responses.get(RIPPLING, json={"jobs": []})
    with pytest.raises(ProviderFormatError):
        RipplingProvider(make_http()).fetch_jobs(company("Acme", "rippling", board="acme"))


@responses.activate
def test_rippling_portail_introuvable() -> None:
    responses.get(RIPPLING, status=404)
    with pytest.raises(ProviderError):
        RipplingProvider(make_http()).fetch_jobs(company("Acme", "rippling", board="acme"))
