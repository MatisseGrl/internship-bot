"""Rippling ATS (endpoint public des portails `ats.rippling.com/{board}`).

GET https://api.rippling.com/platform/api/ats/v1/board/{board}/jobs

Une offre ouverte dans plusieurs villes revient une fois par ville, avec le même identifiant :
ces lignes sont regroupées en une seule offre, pour ne pas notifier deux fois.
"""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING, Any

from internbot.errors import HttpError, ProviderError, ProviderFormatError
from internbot.models import Job
from internbot.providers.base import Provider, get_path, join_locations, parse_items, register

if TYPE_CHECKING:
    from internbot.config import CompanyConfig

API = "https://api.rippling.com/platform/api/ats/v1/board/{board}/jobs"


@register
class RipplingProvider(Provider):
    name = "rippling"
    required_fields = ("board",)

    def fetch_jobs(self, company: CompanyConfig) -> list[Job]:
        try:
            data = self.http.get_json(API.format(board=company.opt("board")))
        except HttpError as exc:
            raise ProviderError(f"[rippling] {company.name} : {exc}") from None
        if not isinstance(data, list):
            raise ProviderFormatError(
                f"[rippling] {company.name} : liste attendue, reçu {type(data).__name__}"
            )
        offres: dict[str, Job] = {}
        for job in parse_items(data, lambda j: self._parse(company, j), provider=self.name):
            deja = offres.get(job.job_id)
            offres[job.job_id] = (
                replace(deja, location=join_locations(deja.location, job.location)) if deja else job
            )
        return list(offres.values())

    def _parse(self, company: CompanyConfig, j: dict[str, Any]) -> Job | None:
        if not j.get("uuid") or not j.get("name") or not j.get("url"):
            return None
        return Job(
            company=company.name,
            job_id=str(j["uuid"]),
            title=" ".join(str(j["name"]).split()),
            url=str(j["url"]),
            source=self.name,
            location=join_locations(get_path(j, "workLocation.label")),
        )
