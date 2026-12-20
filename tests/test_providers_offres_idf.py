from __future__ import annotations

from pathlib import Path

import pytest
import responses

from internbot.config import load_config
from internbot.errors import ProviderFormatError
from internbot.providers.liste_html import ListeHtmlProvider
from internbot.providers.rss import RssProvider
from tests.conftest import company, make_http

RACINE = Path(__file__).resolve().parents[1]


def _config(nom: str):
    return next(c for c in load_config(RACINE / "config.yaml").companies if c.name == nom)


@responses.activate
def test_alstom_lit_les_pages_sans_reprendre_les_doublons() -> None:
    config = _config("Alstom")
    url = config.opt("url")
    offre = """
        <tr><td><a href="/job/Saint-Ouen-Stage-Logiciel/1450/" class="jobTitle-link">
        Stage Logiciel &amp; IA</a></td><td><span class="jobLocation">Saint-Ouen, FR</span>
        </td></tr>
    """
    autre = offre.replace("1450", "1480").replace("Saint-Ouen", "Champigny")
    responses.get(
        url,
        body=offre
        + '<a href="?q=stage&amp;locationsearch=France&amp;startrow=25" title="Page 2">2</a>',
    )
    responses.get(f"{url}&startrow=25", body=offre + autre)

    jobs = ListeHtmlProvider(make_http()).fetch_jobs(config)

    assert [(j.job_id, j.title, j.location) for j in jobs] == [
        ("1450", "Stage Logiciel & IA", "Saint-Ouen, FR"),
        ("1480", "Stage Logiciel & IA", "Champigny, FR"),
    ]
    assert len(responses.calls) == 2


@responses.activate
def test_societe_generale_assemble_contrat_titre_et_lieu() -> None:
    config = _config("Société Générale")
    carte = """
        <div data-offer-id="1542" class="blog-text">
          <a href="https://careers.societegenerale.com/offres-d-emploi/data-engineer-1542-fr">
            DATA ENGINEER</a>
          <div class="tags"><span class="nobreak"><i class="fa"></i>Puteaux, France</span>
            <span class="nobreak"><i class="fa"></i>Stage</span></div>
        </div>
    """
    responses.get(
        config.opt("url"), body=carte + carte.replace("1542", "999").replace("Stage", "CDI")
    )

    jobs = ListeHtmlProvider(make_http()).fetch_jobs(config)

    assert [(j.job_id, j.title, j.location) for j in jobs] == [
        ("1542", "Stage - DATA ENGINEER", "Puteaux, France")
    ]


@responses.activate
def test_liste_html_inconnue_ne_signale_pas_une_liste_vide() -> None:
    config = _config("Alstom")
    responses.get(config.opt("url"), body="<html>Portail en maintenance</html>")

    with pytest.raises(ProviderFormatError, match="aucune annonce reconnue"):
        ListeHtmlProvider(make_http()).fetch_jobs(config)


@responses.activate
def test_rss_talentsoft_utilise_le_lieu_et_le_contrat_de_l_offre() -> None:
    url = "https://emplois.example.org/offres.rss"
    responses.get(
        url,
        body="""<rss version="2.0"><channel><item>
          <title>2026-16064 - Ingénieur IA</title>
          <link>https://emplois.example.org/offre?idOrigine=502&amp;idOffre=16064</link>
          <category>Système d'information</category>
          <description><![CDATA[<b>Type de contrat : </b>Stage<br />
          <b>Lieu de travail : </b>Saint-Cloud &amp; Paris<br />]]></description>
        </item></channel></rss>""",
    )

    jobs = RssProvider(make_http()).fetch_jobs(company("Acme", "rss", url=url, talentsoft=True))

    assert [(j.job_id, j.title, j.location) for j in jobs] == [
        ("16064", "Stage - Ingénieur IA", "Saint-Cloud & Paris")
    ]
