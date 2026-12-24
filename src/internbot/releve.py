"""Relevé Workday fait depuis un PC.

Workday répond HTTP 429 aux machines de GitHub, mais pas à une connexion ordinaire. Le PC de
Matisse lit donc ces portails au même rythme poli que le bot et dépose le résultat sur la branche
`releves` (voir `agent_local/releve_workday.py`). En ligne, le bot interroge toujours le site
d'abord ; il n'utilise le relevé que si la lecture directe échoue.

Le relevé ne contient que des données publiques : les offres, et le score du tri automatique pour
celles qui passent les filtres. Le texte des annonces n'y figure pas (le dépôt est public).
"""

from __future__ import annotations

import json
import logging
import os
from collections.abc import Callable, Mapping, Sequence
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from internbot.config import AppConfig, CompanyConfig
from internbot.errors import InternbotError
from internbot.filters import JobClassifier
from internbot.filters_v3 import DROP
from internbot.http import HttpClient
from internbot.models import Job
from internbot.providers import get_provider_class
from internbot.tri import ModeleTri

log = logging.getLogger(__name__)

# Au-delà, mieux vaut signaler l'échec que montrer des offres sans doute fermées.
VALABLE = timedelta(days=7)
# Une lecture plus récente n'est pas refaite : un relevé interrompu reprend où il s'était arrêté.
FRAIS = timedelta(hours=3)
CHAMPS = ("job_id", "title", "url", "source", "location", "posted_at", "location_complete", "extra")


class Releve:
    def __init__(self, data: Mapping[str, Any] | None = None) -> None:
        companies = (data or {}).get("companies")
        self.companies: dict[str, Any] = dict(companies) if isinstance(companies, dict) else {}

    @classmethod
    def load(cls, path: Path) -> Releve:
        """Un relevé absent ou illisible ne bloque jamais un passage : il est ignoré."""
        if not path.is_file():
            return cls()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            log.warning("Relevé illisible, ignoré : %s (%s)", path, exc)
            return cls()
        return cls(data if isinstance(data, dict) else None)

    def age(self, company: str, now: datetime) -> timedelta:
        """Âge du relevé de l'entreprise, très grand s'il n'y en a pas de lisible."""
        try:
            return now - datetime.fromisoformat(self.companies[company]["updated_at"])
        except (KeyError, TypeError, ValueError):
            return timedelta.max

    def jobs(self, company: str, now: datetime) -> list[Job] | None:
        """Offres relevées pour l'entreprise, None si elles manquent ou sont trop anciennes."""
        entree = self.companies.get(company)
        try:
            if entree is None or self.age(company, now) > VALABLE:
                return None
            return [Job(company=company, **{k: j[k] for k in CHAMPS}) for j in entree["jobs"]]
        except (KeyError, TypeError, ValueError) as exc:
            log.warning("Relevé de %s mal formé, ignoré (%s)", company, exc)
            return None

    def score(self, company: str, job_id: str, version: str) -> float | None:
        """Score du tri calculé sur le PC, si le modèle est resté le même."""
        entree = self.companies.get(company)
        scores = entree.get("scores") if isinstance(entree, dict) else None
        trouve = scores.get(job_id) if isinstance(scores, dict) else None
        if isinstance(trouve, list) and len(trouve) == 2 and trouve[0] == version:
            return float(trouve[1])
        return None


def relever(
    cfg: AppConfig,
    companies: Sequence[CompanyConfig],
    http: HttpClient,
    path: Path,
    now: datetime,
    *,
    tri: ModeleTri | None = None,
    texte: Callable[[Job], str] | None = None,
) -> tuple[int, int]:
    """Lit les entreprises et écrit le relevé. Renvoie (entreprises lues, échecs).

    Une entreprise en échec garde son relevé précédent, avec sa date d'origine. Les lieux et les
    scores déjà connus sont repris : seules les nouvelles offres coûtent une requête de plus."""
    ancien = Releve.load(path)
    noms = {c.name for c in cfg.companies}
    sortie = {nom: e for nom, e in ancien.companies.items() if nom in noms}
    echecs = 0
    for company in companies:
        if ancien.age(company.name, now) < FRAIS:
            log.info("%s : déjà relevée il y a peu", company.name)
            continue
        provider = get_provider_class(company.provider)(http)
        classifier = JobClassifier(cfg.filters_for(company))
        connus = {j.job_id: j for j in ancien.jobs(company.name, now) or []}
        jobs: list[Job] = []
        scores: dict[str, list[str | float]] = {}
        try:
            lues = provider.fetch_jobs(company)
        except InternbotError as exc:
            echecs += 1
            log.error("%s : ÉCHEC — %s", company.name, exc)
            continue
        for job in lues:
            if not job.location_complete and classifier.classify(job).status != DROP:
                connu = connus.get(job.job_id)
                if connu is not None and connu.location_complete:
                    job = job.with_updates(location=connu.location, location_complete=True)
                else:
                    job = provider.enrich(company, job)
            jobs.append(job)
            if tri is None or texte is None or classifier.classify(job).status == DROP:
                continue
            if classifier.tech_a_paris(job):
                continue  # jamais masquée par le tri : score inutile
            score = ancien.score(company.name, job.job_id, tri.version)
            if score is None:
                try:
                    score = tri.score(job.title, texte(job))
                except InternbotError as exc:
                    log.info("%s : texte illisible « %s » (%s)", company.name, job.title, exc)
                    continue
            scores[job.job_id] = [tri.version, score]
        sortie[company.name] = {
            "updated_at": now.isoformat(),
            "jobs": [{k: getattr(j, k) for k in CHAMPS} for j in jobs],
            "scores": scores,
        }
        _ecrire(path, sortie, now)
        log.info("%s : %d offre(s) relevée(s)", company.name, len(jobs))
    return len(companies) - echecs, echecs


def _ecrire(path: Path, companies: Mapping[str, Any], now: datetime) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    data = {"updated_at": now.isoformat(), "companies": companies}
    tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)
