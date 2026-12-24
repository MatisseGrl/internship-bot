"""Relevé Workday du PC : écriture, relecture par le bot, garanties anti-spam."""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path

import pytest

from internbot.errors import ProviderError
from internbot.releve import VALABLE, Releve, relever
from internbot.tri import ModeleTri
from tests.conftest import FakeProvider, make_http
from tests.test_runner import NOW, RecordingNotifier, config, job, run

BLOCAGE = ProviderError("[fake] HTTP 429")


def ecrire(tmp_path: Path, cfg, now=NOW, **kw) -> Path:  # type: ignore[no-untyped-def]
    path = tmp_path / "releve.json"
    relever(cfg, cfg.companies, make_http(), path, now, **kw)
    return path


def test_releve_utilise_seulement_si_la_lecture_directe_echoue(tmp_path: Path) -> None:
    cfg = config()
    FakeProvider.jobs["Acme"] = [job("1")]
    run(tmp_path, cfg, RecordingNotifier())  # seed en direct
    FakeProvider.jobs["Acme"] = [job("1"), job("2", title="Data Intern 2027")]
    releve = Releve.load(ecrire(tmp_path, cfg))

    FakeProvider.jobs["Acme"] = [job("1")]
    n = RecordingNotifier()
    run(tmp_path, cfg, n, releve=releve)
    assert n.sent == []  # le site répond : le relevé est ignoré

    FakeProvider.errors["Acme"] = BLOCAGE
    report, _ = run(tmp_path, cfg, n, releve=releve)
    assert report.results[0].ok
    assert [j.job_id for j in n.sent] == ["2"]
    run(tmp_path, cfg, n, releve=releve)
    assert len(n.sent) == 1  # même relevé relu : pas de doublon


def test_premier_passage_par_releve_reste_silencieux(tmp_path: Path) -> None:
    cfg = config()
    FakeProvider.jobs["Acme"] = [job("1"), job("2")]
    releve = Releve.load(ecrire(tmp_path, cfg))
    FakeProvider.errors["Acme"] = BLOCAGE
    n = RecordingNotifier()
    report, _ = run(tmp_path, cfg, n, releve=releve)
    assert report.results[0].seeded and n.sent == []


def test_releve_trop_ancien_absent_ou_casse(tmp_path: Path) -> None:
    cfg = config()
    FakeProvider.jobs["Acme"] = [job("1")]
    path = ecrire(tmp_path, cfg)
    assert Releve.load(path).jobs("Acme", NOW) == [job("1")]
    assert Releve.load(path).jobs("Acme", NOW + VALABLE + timedelta(hours=1)) is None
    assert Releve.load(tmp_path / "rien.json").jobs("Acme", NOW) is None
    path.write_text("{pas du json", encoding="utf-8")
    assert Releve.load(path).jobs("Acme", NOW) is None
    path.write_text('{"companies": {"Acme": {"jobs": [{}]}}}', encoding="utf-8")
    assert Releve.load(path).jobs("Acme", NOW) is None


def test_echec_garde_le_releve_precedent_et_sa_date(tmp_path: Path) -> None:
    cfg = config("A", "B")
    FakeProvider.jobs = {"A": [job("1", company_name="A")], "B": [job("2", company_name="B")]}
    ecrire(tmp_path, cfg)
    FakeProvider.errors["A"] = BLOCAGE
    data = Releve.load(ecrire(tmp_path, cfg, NOW + timedelta(days=1))).companies
    assert data["A"]["updated_at"] == NOW.isoformat()
    assert data["B"]["updated_at"] == (NOW + timedelta(days=1)).isoformat()


def test_scores_repris_sans_relire_ni_publier_le_texte(tmp_path: Path) -> None:
    cfg = config()
    FakeProvider.jobs["Acme"] = [
        job("1", title="Software Engineering Intern 2027", location="Austin, TX")
    ]
    tri = ModeleTri.load(Path(__file__).parents[1] / "notation" / "tri_tfidf.json.gz")
    lus: list[str] = []

    def texte(j) -> str:  # type: ignore[no-untyped-def]
        lus.append(j.job_id)
        return "texte confidentiel python"

    path = ecrire(tmp_path, cfg, tri=tri, texte=texte)
    ecrire(tmp_path, cfg, NOW + timedelta(days=1), tri=tri, texte=texte)
    assert lus == ["1"]
    assert "confidentiel" not in path.read_text(encoding="utf-8")
    assert Releve.load(path).score("Acme", "1", tri.version) is not None
    assert Releve.load(path).score("Acme", "1", "autre") is None


def test_releve_interrompu_reprend_ou_il_s_est_arrete(tmp_path: Path) -> None:
    cfg = config("A", "B")
    FakeProvider.jobs = {"A": [job("1", company_name="A")], "B": [job("2", company_name="B")]}
    FakeProvider.errors["B"] = KeyboardInterrupt()  # type: ignore[assignment]
    with pytest.raises(KeyboardInterrupt):
        ecrire(tmp_path, cfg)
    assert list(Releve.load(tmp_path / "releve.json").companies) == ["A"]
    FakeProvider.jobs["A"] = []
    del FakeProvider.errors["B"]
    releve = Releve.load(ecrire(tmp_path, cfg, NOW + timedelta(hours=1)))
    assert releve.jobs("A", NOW) == [job("1", company_name="A")]  # pas relue
    assert releve.jobs("B", NOW) == [job("2", company_name="B")]
