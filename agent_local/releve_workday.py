"""Lit les portails Workday depuis ce PC et dépose le relevé sur la branche `releves`.

    .venv/Scripts/python agent_local/releve_workday.py

Workday refuse les machines de GitHub mais accepte une connexion ordinaire. Le bot en ligne lit
ce relevé quand la lecture directe échoue. La branche ne contient qu'un commit, remplacé à chaque
fois, et aucun autre fichier : ni `main`, ni `state`, ni le dossier de travail ne sont touchés.
"""

from __future__ import annotations

import subprocess
import sys
from datetime import datetime
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "state" / "workday.json"
BRANCHE = "refs/heads/releves"


def git(*args: str, entree: str | None = None) -> str:
    r = subprocess.run(
        ["git", *args], cwd=RACINE, input=entree, capture_output=True, encoding="utf-8"
    )
    if r.returncode:
        raise SystemExit(f"git {args[0]} a échoué : {r.stderr.strip()}")
    return r.stdout.strip()


def publier(fichier: Path) -> str:
    """Commit sans parent contenant le seul relevé, poussé à la place du précédent."""
    blob = git("hash-object", "-w", str(fichier))
    arbre = git("mktree", entree=f"100644 blob {blob}\tworkday.json\n")
    commit = git("commit-tree", arbre, "-m", f"Relevé Workday du {datetime.now():%d/%m/%Y %H:%M}")
    git("push", "--force", "origin", f"{commit}:{BRANCHE}")
    return commit


def main() -> int:
    code = subprocess.run(
        [
            *(sys.executable, "-X", "utf8", "-m", "internbot"),
            *("--provider", "workday", "--relever", str(SORTIE)),
        ],
        cwd=RACINE,
    ).returncode
    if code:
        print("Relevé vide : rien n'a été envoyé.")
        return code
    print("Relevé envoyé :", publier(SORTIE)[:8])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
