"""Lit les portails Workday depuis ce PC et dépose le relevé sur la branche `releves`.

    .venv/Scripts/python agent_local/releve_workday.py

Workday refuse les machines de GitHub mais accepte une connexion ordinaire. Le bot en ligne lit
ce relevé quand la lecture directe échoue. La branche ne contient qu'un commit, remplacé à chaque
fois, et aucun autre fichier : ni `main`, ni `state`, ni le dossier de travail ne sont touchés.

La tâche planifiée Windows « InternshipBot-Workday » le lance deux fois par jour, sans fenêtre.
Journal du dernier relevé : `state/releve_workday.log`.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "state" / "workday.json"
JOURNAL = RACINE / "state" / "releve_workday.log"
BRANCHE = "refs/heads/releves"
SANS_FENETRE = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def git(*args: str, entree: str | None = None) -> str:
    r = subprocess.run(
        ["git", *args],
        cwd=RACINE,
        input=entree,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},  # jamais d'attente sans personne devant
        creationflags=SANS_FENETRE,
    )
    if r.returncode:
        raise SystemExit(f"git {args[0]} a échoué : {r.stderr.strip()}")
    return r.stdout.strip()


def publier(fichier: Path) -> str:
    """Commit sans parent contenant le seul relevé, poussé à la place du précédent."""
    blob = git("hash-object", "-w", str(fichier))
    # -z : entrée finie par un octet nul, car Windows change « \n » en « \r\n » dans le nom.
    arbre = git("mktree", "-z", entree=f"100644 blob {blob}\tworkday.json\0")
    commit = git("commit-tree", arbre, "-m", f"Relevé Workday du {datetime.now():%d/%m/%Y %H:%M}")
    git("push", "--force", "origin", f"{commit}:{BRANCHE}")
    return commit


def main() -> int:
    python = Path(sys.executable)
    if python.name.lower() == "pythonw.exe":
        python = python.with_name("python.exe")
    JOURNAL.parent.mkdir(parents=True, exist_ok=True)
    with JOURNAL.open("w", encoding="utf-8") as journal:
        code = subprocess.run(
            [
                *(str(python), "-X", "utf8", "-m", "internbot"),
                *("--provider", "workday", "--relever", str(SORTIE)),
            ],
            cwd=RACINE,
            stdout=journal,
            stderr=subprocess.STDOUT,
            creationflags=SANS_FENETRE,
        ).returncode
        journal.flush()
        try:
            fin = "Relevé vide : rien n'a été envoyé." if code else f"Envoyé : {publier(SORTIE)}"
        except SystemExit as exc:
            code, fin = 1, str(exc)
        journal.write(fin + "\n")
    print(fin)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
