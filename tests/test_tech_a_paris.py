from __future__ import annotations

import pytest

from internbot.filters_v3 import FilterConfig, tech_a_paris


@pytest.mark.parametrize(
    ("titre", "lieu", "attendu"),
    [
        ("Software Engineer (H/F) - Stage - Paris", "Paris", True),
        ("Data Science Intern", "London, UK", True),
        ("Data Science Intern", "Berlin, Germany", False),
        ("Stage Data Scientist", "Toulouse, France", False),
        ("Data Science Intern", "", False),  # titre anglais sans lieu : rien ne dit Paris
        ("Stage de fin d'études - Développeur", "Paris", False),
        ("Stage Contrôle de gestion", "Paris", False),
        ("Consultant stagiaire Data & IA (H/F)", "Paris La Défense", True),
        ("Consultant stagiaire SAP ERP", "Paris La Défense", False),
        ("Stage Marketing IA", "Paris", False),  # IA mais ni tech ni conseil
        ("Engineering Intern", "Paris", False),  # ingénierie sans précision
    ],
)
def test_tech_a_paris(titre: str, lieu: str, attendu: bool) -> None:
    assert tech_a_paris(titre, lieu, FilterConfig()) is attendu
