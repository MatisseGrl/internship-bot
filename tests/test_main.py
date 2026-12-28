from __future__ import annotations

import json
from pathlib import Path

import pytest
import responses

from internbot.errors import ProviderError
from internbot.main import EXIT_CONFIG, EXIT_FAILURE, EXIT_OK, main
from tests.conftest import FakeProvider, job

CONFIG = """
notifier: {type: console}
filters: {year_hint: []}
companies:
  - {name: Acme, provider: fake}
  - {name: Other, provider: fake, enabled: false}
"""


@pytest.fixture
def cfg_path(tmp_path: Path) -> Path:
    p = tmp_path / "config.yaml"
    p.write_text(CONFIG, encoding="utf-8")
    return p


def test_invalid_config_exit_code(tmp_path: Path) -> None:
    p = tmp_path / "bad.yaml"
    p.write_text("companies:\n  - {name: X, provider: nope}\n", encoding="utf-8")
    assert main(["run", "-c", str(p)]) == EXIT_CONFIG
    assert main(["run", "-c", str(tmp_path / "missing.yaml")]) == EXIT_CONFIG


def test_list_companies(cfg_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--list-companies", "-c", str(cfg_path)]) == EXIT_OK
    out = capsys.readouterr().out
    assert "Acme" in out and "[désactivée]" in out


def test_run_then_new_job(
    cfg_path: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    state = tmp_path / "s" / "state.json"
    FakeProvider.jobs["Acme"] = [job("1")]
    assert main(["run", "-c", str(cfg_path), "--state", str(state)]) == EXIT_OK
    assert state.exists()
    assert "🆕" not in capsys.readouterr().out  # seed silencieux
    FakeProvider.jobs["Acme"] = [job("1"), job("2", title="Backend Intern")]
    assert main(["-c", str(cfg_path), "--state", str(state)]) == EXIT_OK
    assert "Backend Intern" in capsys.readouterr().out


def test_dry_run_does_not_create_state(cfg_path: Path, tmp_path: Path) -> None:
    state = tmp_path / "state.json"
    FakeProvider.jobs["Acme"] = [job("1")]
    assert main(["run", "--dry-run", "-c", str(cfg_path), "--state", str(state)]) == EXIT_OK
    assert not state.exists()


def test_all_sources_failed_exit_code(cfg_path: Path, tmp_path: Path) -> None:
    FakeProvider.errors["Acme"] = ProviderError("down")
    assert main(["-c", str(cfg_path), "--state", str(tmp_path / "s.json")]) == EXIT_FAILURE


def test_company_option(cfg_path: Path, tmp_path: Path) -> None:
    FakeProvider.errors["Acme"] = ProviderError("down")
    # --company force une entreprise désactivée ; Acme (en échec) n'est pas traitée
    assert (
        main(["-c", str(cfg_path), "--state", str(tmp_path / "s.json"), "--company", "other"])
        == EXIT_OK
    )
    assert main(["-c", str(cfg_path), "--company", "Unknown"]) == EXIT_CONFIG


def test_telegram_without_secrets_is_config_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.delenv("TELEGRAM_CHAT_ID", raising=False)
    monkeypatch.chdir(tmp_path)  # pas de .env
    p = tmp_path / "c.yaml"
    p.write_text("companies:\n  - {name: Acme, provider: fake}\n", encoding="utf-8")
    assert main(["--test-notify", "-c", str(p)]) == EXIT_CONFIG


MANUAL_CONFIG = """
notifier: {type: console}
filters: {keywords_any: []}
companies:
  - {name: Acme, provider: fake}
  - {name: Broken, provider: fake}
  - name: Google
    provider: manual
    careers_url: https://www.google.com/about/careers/applications/jobs/results
    reason: robots.txt interdit la page de résultats
"""


def test_manual_companies_are_never_fetched_and_status_lists_them(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    cfg = tmp_path / "config.yaml"
    cfg.write_text(MANUAL_CONFIG, encoding="utf-8")
    state = tmp_path / "state.json"
    FakeProvider.jobs["Acme"] = [job("1"), job("2", title="Marketing Coordinator")]
    FakeProvider.errors["Broken"] = ProviderError("HTTP 503")
    assert main(["run", "-c", str(cfg), "--state", str(state)]) == EXIT_OK
    capsys.readouterr()

    assert main(["--status", "-c", str(cfg), "--state", str(state)]) == EXIT_OK
    out = capsys.readouterr().out
    lines = {line.split()[0]: line for line in out.splitlines() if line[:1].isalpha()}
    assert " ok " in lines["Acme"] and lines["Acme"].split()[-2:] == ["1", "0"]
    assert " error " in lines["Broken"] and "1 échec(s) d'affilée" in lines["Broken"]
    assert " manual " in lines["Google"] and "robots.txt" in lines["Google"]
    assert out.splitlines()[1].startswith("Broken")  # erreurs en tête
    assert "3 entreprise(s) : 1 error, 1 ok, 1 manual" in out

    # --company sur une entreprise manuelle : message clair, pas de requête
    assert main(["-c", str(cfg), "--state", str(state), "--company", "google"]) == EXIT_CONFIG


def test_status_without_any_run(
    cfg_path: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(["--status", "-c", str(cfg_path), "--state", str(tmp_path / "s.json")]) == EXIT_OK
    out = capsys.readouterr().out
    assert "pending" in out and "disabled" in out and "jamais" in out


def _jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text("utf-8").splitlines()]


@responses.activate
def test_exporter_textes_selection_absente_erreur_et_reprise(
    cfg_path: Path, tmp_path: Path
) -> None:
    """Export ciblé pour l'agent de candidatures : identifiant absent
    signalé sans requête, erreur de lecture gardée, relance sans retéléchargement."""
    state = tmp_path / "s" / "state.json"
    FakeProvider.jobs["Acme"] = [job("1", title="ML Intern"), job("2", title="Data Intern")]
    assert main(["run", "-c", str(cfg_path), "--state", str(state)]) == EXIT_OK
    texte = "You will train and evaluate ranking models with a dedicated mentor. " * 10
    responses.get("https://example.com/jobs/1", body=f"<p>{texte}</p>")
    responses.get("https://example.com/jobs/2", status=403)

    selection = tmp_path / "selection.jsonl"
    selection.write_text(
        "\n".join(
            json.dumps(s)
            for s in (
                {"company": "Acme", "job_id": "1"},
                {"company": "Acme", "job_id": 2},  # job_id numérique accepté
                {"company": "Acme", "job_id": "999"},
                {"company": "Acme", "job_id": "1"},  # doublon ignoré
            )
        ),
        encoding="utf-8",
    )
    sortie = tmp_path / "prive" / "textes.jsonl"
    args = ["--exporter-textes", str(selection), "--sortie", str(sortie)]
    args += ["-c", str(cfg_path), "--state", str(state)]
    assert main(args) == EXIT_OK
    rows = {r["job_id"]: r for r in _jsonl(sortie)}
    assert set(rows) == {"1", "2", "999"}
    assert rows["1"]["title"] == "ML Intern"
    assert rows["1"]["url"] == "https://example.com/jobs/1"
    assert "ranking models" in str(rows["1"]["texte"])
    assert rows["1"]["source"] == "page"
    assert "erreur" not in rows["1"]
    assert "403" in str(rows["2"]["erreur"]) and "texte" not in rows["2"]
    assert rows["999"]["url"] is None and "absente" in str(rows["999"]["erreur"])
    assert len(responses.calls) == 2

    # Relance : aucune requête, une seule ligne par offre.
    assert main(args) == EXIT_OK
    assert len(responses.calls) == 2
    assert sorted(str(r["job_id"]) for r in _jsonl(sortie)) == ["1", "2", "999"]

    # --relancer-erreurs : seule l'offre en erreur est relue, sa ligne est remplacée.
    responses.replace(responses.GET, "https://example.com/jobs/2", body=f"<p>{texte}</p>")
    assert main([*args, "--relancer-erreurs"]) == EXIT_OK
    assert [c.request.url for c in responses.calls[2:]] == ["https://example.com/jobs/2"]
    rows = {r["job_id"]: r for r in _jsonl(sortie)}
    assert len(rows) == 3 and rows["2"]["source"] == "page" and "erreur" not in rows["2"]


def test_exporter_textes_selection_invalide(cfg_path: Path, tmp_path: Path) -> None:
    selection = tmp_path / "selection.jsonl"
    selection.write_text('{"company": "Acme"}\n', encoding="utf-8")
    sortie = tmp_path / "textes.jsonl"
    base = ["-c", str(cfg_path), "--state", str(tmp_path / "state.json")]
    assert main(["--exporter-textes", str(selection), "--sortie", str(sortie), *base]) == (
        EXIT_CONFIG
    )
    assert main(["--exporter-textes", str(selection), *base]) == EXIT_CONFIG
    selection.write_text('["Acme", "1"]\n', encoding="utf-8")  # pas un objet
    assert main(["--exporter-textes", str(selection), "--sortie", str(sortie), *base]) == (
        EXIT_CONFIG
    )
    assert not sortie.exists()


def test_provider_option(cfg_path: Path, tmp_path: Path) -> None:
    etat = ["--state", str(tmp_path / "s.json")]
    assert main(["-c", str(cfg_path), *etat, "--provider", "fake"]) == EXIT_OK
    assert main(["-c", str(cfg_path), *etat, "--provider", "workday"]) == EXIT_CONFIG
