from __future__ import annotations

import pytest

from internbot.filters_v3 import (
    DROP,
    NOTIFY,
    REVIEW,
    FilterConfig,
    classify,
    classify_location,
    classify_title,
    matches_query,
    norm,
    tech_a_paris,
)


@pytest.mark.parametrize(
    ("title", "location", "status", "priority"),
    [
        ("Software Engineer Intern (BS/MS/PhD)", "San Francisco, CA", NOTIFY, False),
        ("Machine Learning Intern - PhD", "London", DROP, False),
        ("Forward Deployed Engineer Intern", "New York", NOTIFY, False),
        ("Data Analyst Intern", "Sydney, Australia", NOTIFY, False),
        ("Hardware Performance Engineer Intern", "Austin, TX", DROP, False),
        ("Performance Engineer Intern", "Santa Clara, CA", DROP, False),
        ("GPU Software Performance Intern", "Munich", NOTIFY, False),
        ("Hardware Machine Learning Research Intern", "Chicago", REVIEW, True),
        ("AI Solution Architect Intern", "Paris, France", REVIEW, True),
        ("Software Engineer Intern, Machine Learning", "Melbourne, Australia", NOTIFY, True),
        ("Internal Tools Engineer", "London", DROP, False),
        ("Validation Engineer Intern", "Toronto", DROP, False),
        ("Embedded Software Engineer Intern", "Grenoble, France", DROP, False),
        ("Embedded Software Engineer Intern", "Toulouse Area", DROP, False),
        ("Software Engineer Intern", "Nantes Area", DROP, False),
        ("Software Engineer Intern", "Paris ; Toulouse", NOTIFY, False),
        ("Software Engineer Intern", "La Défense, Île-de-France, France", NOTIFY, False),
        ("Software Engineer Intern", "France", NOTIFY, False),
        ("Software Engineer Intern", "New Orleans, LA", NOTIFY, False),
        ("Silicon Hardware Engineering - Intern", "US, Oregon, Hillsboro", DROP, False),
        ("Software Engineer Intern, Backend", "Mexico City, Mexico", DROP, False),
        ("Machine Learning Intern", "BLANK,BLANK,Multiple Locations", REVIEW, True),
    ],
)
def test_classify_reference_cases(title: str, location: str, status: str, priority: bool) -> None:
    verdict = classify(title, location)
    assert verdict.status == status, f"{title} @ {location} -> {verdict}"
    if status != DROP:
        assert verdict.priority is priority


def test_drop_reasons_are_explicit() -> None:
    assert classify("Internal Tools Engineer", "London").reason == "pas un stage"
    assert classify("Machine Learning Intern - PhD", "London").reason == "PhD uniquement"
    assert classify("Software Engineer Intern, Backend", "Mexico City").reason == "hors zone"
    assert classify("Validation Engineer Intern", "Toronto").reason.startswith("hardware")


def test_software_signal_beats_hardware() -> None:
    assert classify("GPU Software Performance Intern", "Munich").status == NOTIFY
    assert classify("Hardware Engineer Intern", "Munich").status == DROP
    assert classify("Silicon Firmware Developer Intern", "Austin, TX").status == NOTIFY


def test_quant_research_dropped_but_quant_engineer_reviewed() -> None:
    assert classify("Quantitative Research Intern", "Chicago").status == DROP
    assert classify("Quantitative Trader Intern", "London").status == DROP
    assert classify("Quant Trading Engineer Intern", "London").status == REVIEW
    cfg = FilterConfig(include_quant_research=True)
    assert classify("Quantitative Research Intern", "Chicago", cfg).status == NOTIFY


def test_non_tech_dropped() -> None:
    for title in ("UX Research Intern", "Internal Audit Intern", "Sales Intern"):
        assert classify(title, "Paris").status == DROP, title


@pytest.mark.parametrize(
    "title",
    [
        # Vus en prod chez Apple / Cisco le 9 oct. 2026 (passaient en notify ou review).
        "AMS Lab Validation Intern",
        "Design for Test Intern (m/f/d)",
        "GPU Internships - Architecture Validation, Performance Modelling & Platform Architecture",
        "Engineering Program Management Masters Internships",
        "Engineering Product Management Specialist I (Intern)",
        "Project Management Intern",
    ],
)
def test_hardware_and_management_variants_dropped(title: str) -> None:
    assert classify(title, "Munich, Germany").status == DROP, title


def test_software_still_wins_over_new_hardware_words() -> None:
    title = "GPU Internships - Design Verification and Emulation & Driver Live"
    assert classify(title, "London, United Kingdom").status == NOTIFY


def test_locations_remote_unknown_and_disabled_regions() -> None:
    cfg = FilterConfig()
    assert classify_location("Remote - EMEA", cfg).status == NOTIFY
    assert classify_location("Hybrid", cfg).status == NOTIFY
    assert classify_location("", cfg).status == REVIEW
    assert classify_location("Multiple Locations", cfg).status == REVIEW
    assert classify_location("Tel Aviv, Israel", cfg).status == DROP  # désactivé par défaut
    assert classify_location("Tel Aviv, Israel", FilterConfig({"israel"})).status == NOTIFY
    assert classify_location("Shanghai, China", cfg).status == DROP
    # Offre multi-lieux : un seul lieu dans une zone suffit.
    assert classify_location("China, Shanghai · US, CA, Santa Clara", cfg).status == NOTIFY
    assert classify_location("Le Plessis Robinson (92)", cfg).status == NOTIFY
    assert classify_location("Bourges (18)", cfg).status == DROP  # France hors Île-de-France


def test_matching_is_whole_word_and_accent_insensitive() -> None:
    assert norm("Développeur C++ / Zürich") == " developpeur c++ zurich "
    assert classify("Stagiaire Développeur", "Zürich, Suisse").status == NOTIFY
    assert classify("Internal Systems Engineer", "London").status == DROP  # internal ≠ intern


def test_matches_query_reference_cases() -> None:
    known = {"Cisco"}
    assert not matches_query(
        "cisco", "Lyft", "Software Engineer Intern", "San Francisco, CA", known
    )
    assert matches_query("cisco", "Cisco", "Software Engineer Intern", "San Jose, CA", known)
    assert matches_query("paris", "Datadog", "SWE Intern", "Paris, France", known)


def test_matches_query_other_cases() -> None:
    known = {"Cisco", "Capital One"}
    assert matches_query("", "Lyft", "SWE Intern", "NYC", known)  # vide : tout passe
    assert matches_query("CAPITAL one", "Capital One", "Data Intern", "McLean, VA", known)
    assert not matches_query("capital one", "Lyft", "Capital One Intern", "NYC", known)
    assert matches_query("machine learning", "Lyft", "Machine Learning Intern", "NYC", known)
    assert not matches_query("fran", "Lyft", "SWE Intern", "San Francisco, CA", known)


def test_france_hors_ile_de_france_dropped() -> None:
    assert (
        classify_location("Sophia Antipolis", FilterConfig()).reason == "France hors Île-de-France"
    )
    assert classify_location("Paris, France", FilterConfig()).status == NOTIFY


@pytest.mark.parametrize(
    "location",
    [
        "Nanterre",
        "Boulogne-Billancourt (92)",
        "Vélizy-Villacoublay",
        "Saint-Germain-en-Laye",
        "Massy",
        "Saint-Denis (93)",
        "Créteil",
        "Cergy-Pontoise",
        "Marne-la-Vallée (77)",
        "Quelque part (78)",
        "La Défense",
        "Grand Paris",
        "Île-de-France",
    ],
)
def test_ile_de_france_toujours_gardee(location: str) -> None:
    assert classify_location(location, FilterConfig()).status == NOTIFY


def test_hors_ile_de_france_meme_avec_departement_ailleurs() -> None:
    assert classify_location("Lyon (69)", FilterConfig()).status == DROP
    assert classify_location("Toulouse, France", FilterConfig()).status == DROP
    assert classify_location("Boulogne-sur-Mer", FilterConfig()).status == DROP  # hors zone


@pytest.mark.parametrize(
    "location",
    [
        "Lannion, France",
        "Brest",
        "Colomiers",
        "Mérignac",
        "Cesson-Sévigné, Bretagne, France",
        "Saint-Nazaire",
        "Villeneuve-d'Ascq",
        "La Ciotat",
    ],
)
def test_sites_francais_hors_idf_vus_dans_les_offres(location: str) -> None:
    assert classify_location(location, FilterConfig()).reason == "France hors Île-de-France"


@pytest.mark.parametrize(
    ("title", "status"),
    [
        ("Software Engineer Intern (Winter 2027)", DROP),
        ("Software Engineering Intern - Winter '27", DROP),
        ("Venture Capital Intern (Part-time, Fall/Winter)", DROP),
        ("Software Engineering Co Op Summer Fall 2027", NOTIFY),
        ("Software Engineer, Intern (Summer or Winter)", NOTIFY),
        ("Spring 2027 Software Engineering Internship/Co-op", NOTIFY),
        ("Software Engineer Stage (6 mois) Janvier 2027", DROP),
        ("Software Engineer Stage (6 mois)", NOTIFY),
    ],
)
def test_hors_saison(title: str, status: str) -> None:
    verdict = classify(title, "San Francisco, CA")
    assert verdict.status == status, f"{title} -> {verdict}"
    if status == DROP:
        assert verdict.reason.startswith("hors saison")


ZONES_MATISSE = FilterConfig(enabled_regions={"us", "ile_de_france", "london", "newcastle"})


@pytest.mark.parametrize(
    ("lieu", "statut"),
    [
        ("Paris, France", NOTIFY),
        ("Les Mureaux", NOTIFY),
        ("France", NOTIFY),
        ("London, UK", NOTIFY),
        ("New York, NY", NOTIFY),
        ("San Francisco, CA", NOTIFY),
        ("Berlin ; Paris", NOTIFY),
        ("Remote", NOTIFY),
        ("", REVIEW),
        ("Berlin, Germany", DROP),
        ("Berlin (hybrid)", DROP),
        ("Toronto, ON, CA", DROP),
        ("Cambridge, UK", DROP),
        ("Newcastle - Bank", NOTIFY),
        ("Newcastle, NSW, Australia", DROP),
        ("Singapore", DROP),
        ("Toulouse, France", DROP),
        ("Maine-et-Loire", DROP),
    ],
)
def test_zones_paris_us_londres(lieu: str, statut: str) -> None:
    assert classify_location(lieu, ZONES_MATISSE).status == statut


@pytest.mark.parametrize(
    "lieu",
    [
        "Farmington Hills, MI",
        "Marietta, GA",
        "Jersey City, NJ",
        "Cincinnati, OH",
        "Boise, ID - Main Site",
        "Tampa FL 4050 Call Center",
        "Wilmington, DE",
        "Greensburg, IN",
        "Riverwoods, IL",
        "Longmont, CO",
        "Waltham, MA",
        "Dublin, OH",  # ville américaine qui porte un nom européen
        "Milan, IL",
        "Vancouver, WA",
        "Ann Arbor, Michigan",
        "New Orleans, LA",  # pas Orléans
        "USA - Seattle, WA · USA - New Orleans, LA",
        "Toronto, ON, Canada · Madison, WI",
        "Bangalore, IN · Omaha, NE",
    ],
)
def test_tous_les_etats_americains_sont_gardes(lieu: str) -> None:
    """Le 28 décembre 2026, 1 016 annonces américaines étaient jetées faute d'État reconnu."""
    assert classify_location(lieu, ZONES_MATISSE).status == NOTIFY


@pytest.mark.parametrize(
    "lieu",
    [
        "Berlin, DE",
        "Bengaluru, KA, IN",
        "Hyderabad, IN",
        "Tel Aviv, IL",
        "Bogota, CO",
        "Casablanca, MA",
        "Buenos Aires, AR",
        "Jakarta, ID",
        "San Antonio de Belen",
        "Mississauga, ON, Canada",
        "Orleans, France",
        "IN OR ME",  # des mots, pas des États
    ],
)
def test_codes_pays_ne_sont_pas_des_etats(lieu: str) -> None:
    assert classify_location(lieu, ZONES_MATISSE).status == DROP


@pytest.mark.parametrize(
    "titre",
    [
        "Stage – Data Analyst / Power BI et IA H/F",
        "Stage Ingénieur logiciel F/H",
        "Stage Intelligence artificielle",
        "Stage ingénieur développement informatique chatbot",
        "Stage - Analyste quantitatif",
    ],
)
def test_titres_tech_francais(titre: str) -> None:
    assert classify_title(titre, FilterConfig()).status == NOTIFY


@pytest.mark.parametrize(
    "titre",
    [
        "Account Executive, Early Stage - UK&I",
        "Software Engineer, Early-Stage Startups",
        "Senior Manager, Global Late-Stage Partnering (Business Development)",
        "Stage Responsible Engineer (RE)",
        "Stage Responsible Engineer, Sr. - New Glenn Second Stage (Gen 1.1)",
        "Sr Vehicle Systems Engineer - New Glenn Stage 2",
        "Propulsion Engineer, Stage Systems (Starship)",
        "Sr Manager, Vehicle Test, Transfer Stage",
        "Sr. Mechanical Design Engineer - Wafer Positioning/Motion Stages",
    ],
)
def test_stage_anglais_n_est_pas_un_stage(titre: str) -> None:
    assert classify_title(titre, FilterConfig()).reason == "pas un stage"


@pytest.mark.parametrize(
    "titre",
    [
        "Software Engineer Intern, Early Stage",
        "Software Engineering Intern (Starship)",
        "Stage - Software Engineer, early-stage startup",
        "Software Engineer Growth - Stage",
        "Développeur Python Paris Stage 1",
        "Stage Systems Engineer Python",
    ],
)
def test_vrais_stages_gardes_malgre_un_mot_anglais(titre: str) -> None:
    assert classify_title(titre, FilterConfig()).status == NOTIFY


def test_stage_anglais_sans_lieu_reste_soumis_au_tri() -> None:
    assert not tech_a_paris("Software Engineer Intern, Early Stage", "", ZONES_MATISSE)
    assert tech_a_paris("Stage Software Engineer", "", ZONES_MATISSE)
