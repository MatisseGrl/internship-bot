"""Publication du relevé : un seul fichier, au bon nom, sans toucher au dossier de travail."""

from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "agent_local" / "releve_workday.py"


def _git(dossier: Path, *args: str) -> str:
    r = subprocess.run(["git", *args], cwd=dossier, capture_output=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return r.stdout


def test_publier(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    spec = importlib.util.spec_from_file_location("releve_workday", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    distant, local = tmp_path / "distant", tmp_path / "local"
    distant.mkdir()
    local.mkdir()
    _git(distant, "init", "-q", "--bare")
    _git(local, "init", "-q")
    _git(local, "config", "user.name", "Test")
    _git(local, "config", "user.email", "test@example.com")
    _git(local, "remote", "add", "origin", str(distant))
    monkeypatch.setattr(module, "RACINE", local)
    fichier = tmp_path / "workday.json"
    for contenu in ('{"n": 1}', '{"n": 2}'):
        fichier.write_text(contenu, encoding="utf-8")
        module.publier(fichier)
    assert _git(distant, "ls-tree", "--name-only", "-z", "releves") == "workday.json\0"
    assert _git(distant, "show", "releves:workday.json") == '{"n": 2}'
    assert _git(distant, "rev-list", "--count", "releves").strip() == "1"
    assert _git(local, "status", "--short") == ""
