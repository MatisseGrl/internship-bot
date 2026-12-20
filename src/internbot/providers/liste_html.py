"""Listes d'offres rendues en HTML sur des portails publics.

Le motif isole chaque annonce et nomme au minimum les groupes « url » et « title ».
Un groupe « id » conserve l'identifiant du portail ; « location » et « contrat »
peuvent apporter des informations affichées à côté du titre.
"""

from __future__ import annotations

import logging
import re
from html import unescape
from typing import TYPE_CHECKING
from urllib.parse import urljoin, urlsplit

from internbot.errors import HttpError, ProviderError, ProviderFormatError
from internbot.models import Job
from internbot.providers.base import Provider, register

if TYPE_CHECKING:
    from internbot.config import CompanyConfig

log = logging.getLogger(__name__)
_BALISE = re.compile(r"<[^>]*>")


def _texte(fragment: str | None) -> str:
    return " ".join(unescape(_BALISE.sub(" ", fragment or "")).split())


@register
class ListeHtmlProvider(Provider):
    name = "liste_html"
    required_fields = ("url", "motif")
    optional_fields = ("motif_suivant", "marqueur_vide", "max_pages")

    def fetch_jobs(self, company: CompanyConfig) -> list[Job]:
        url = str(company.opt("url"))
        origine = urlsplit(url).netloc
        motif = re.compile(str(company.opt("motif")), re.DOTALL | re.IGNORECASE | re.VERBOSE)
        if not {"url", "title"} <= motif.groupindex.keys():
            raise ProviderError(f"[liste_html] {company.name} : groupes url et title requis")
        suivant = company.opt("motif_suivant")
        max_pages = int(company.opt("max_pages", 10))
        if max_pages < 1:
            raise ProviderError(f"[liste_html] {company.name} : max_pages doit être positif")
        jobs: dict[str, Job] = {}
        visites: set[str] = set()

        for _ in range(max_pages):
            visites.add(url)
            try:
                reponse = self.http.request("GET", url)
            except HttpError as exc:
                raise ProviderError(f"[liste_html] {company.name} : {exc}") from None
            compte = 0
            for match in motif.finditer(reponse.text):
                champs = match.groupdict()
                lien = urljoin(reponse.url, unescape(champs["url"]))
                titre = _texte(champs["title"])
                contrat = _texte(champs.get("contrat"))
                if not titre or urlsplit(lien).netloc != origine:
                    continue
                if contrat and contrat.casefold() not in titre.casefold():
                    titre = f"{contrat} - {titre}"
                identifiant = champs.get("id") or lien
                jobs[identifiant] = Job(
                    company=company.name,
                    job_id=identifiant,
                    title=titre,
                    url=lien,
                    source=self.name,
                    location=_texte(champs.get("location")),
                )
                compte += 1
            marqueur_vide = company.opt("marqueur_vide")
            if not compte and not (marqueur_vide and marqueur_vide in reponse.text):
                raise ProviderFormatError(f"[liste_html] {company.name} : aucune annonce reconnue")
            liens = re.findall(suivant, reponse.text, re.IGNORECASE) if suivant else []
            pages = (urljoin(reponse.url, unescape(lien)) for lien in liens)
            prochaine = next((page for page in pages if page not in visites), None)
            if prochaine is None:
                break
            if urlsplit(prochaine).netloc != origine:
                raise ProviderFormatError(f"[liste_html] {company.name} : pagination inattendue")
            url = prochaine
        else:
            log.warning("[liste_html] %s : limite de %d pages atteinte", company.name, max_pages)
        return list(jobs.values())
