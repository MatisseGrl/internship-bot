# Notation v2 des offres de stage

**Règles officielles en vigueur au 22 décembre 2026.** Ce fichier fait foi pour toute personne ou tout agent qui note une offre (Claude, Codex, Grok). Il remplace `GRILLE.md` et `CONSIGNES.md`, qui ne servent plus qu'à la notation de `/offres` sur Telegram (`notes.json`).

Où vivent les choses :
- Notes brutes, textes des annonces et filtre 2 (`travail/v3.py`) : en local, hors git, car ils contiennent des éléments du profil.
- Résultat : `silver_notation` dans Supabase, puis les vues `gold_*` calculées automatiquement. On ne modifie jamais une vue Gold à la main.
- Toute décision qui change une règle se reporte ici et dans `travail/v3.py` en même temps.

Population : les offres de `current.json` (elles ont passé le premier filtre, celui de `config.yaml`) et les collectes manuelles franciliennes.

Le profil de Matisse est dans `notation/profil.local.md` (local, hors git). La notation v2 **compare l'offre à ce profil**, contrairement à l'ancienne grille.

## Principes

1. On juge les **missions et les exigences écrites**, jamais le titre ni un mot-clé seul.
2. Chaque note de 1 à 5 a **une preuve** : une phrase copiée mot pour mot de l'offre (3 mots ou plus), ou « non précisé ».
3. En cas d'hésitation, la note la plus basse.
4. **Rien n'est jamais caché.** La notation classe et étiquette, elle ne supprime aucune offre. Seule l'inéligibilité claire (étape 0) met une offre de côté, avec sa raison.
5. Les trois notes sont **séparées, jamais moyennées**. Une offre parfaite côté intérêt mais irréaliste reste visible, avec son étiquette.

## Étape 0 : éligibilité

Offre clairement fermée à Matisse : motif `fin_etudes` (stage de fin d'études, dernière année ou « Bac+5 / M2 et plus » exigés), `niveau` (MBA seul, diplôme imposé hors juin 2028), `phd`, `fermee` (expirée, saison 2026), `nationalite` (citoyenneté ou habilitation exigée ; un visa sans sponsoring n'est pas un motif), `dates` (période imposée incompatible avec un début entre février et juin 2027), `recherche` (poste de recherche : Research Intern, Researcher, Research Scientist, thèse. Les Research **Engineer** restent notés). Une éligibilité simplement floue n'exclut pas : on note et on l'écrit dans `conditions`.

Restent notées : « prépare un Bac+5 / Master 2 ou école d'ingénieur » sans dernière année ni fin d'études exigée ; « à partir de janvier 2027 » sans période imposée (date à confirmer).

Pas un stage (alternance, CDI, VIE, Werkstudent) : `stage: false`. Le filtre 2 l'écarte.

## Les trois notes

### Intérêt (1-5) : est-ce que cette offre vaut le coup pour son objectif ?
Objectif : meilleurs postes d'ingénierie IA appliquée / logicielle, chemin vers SF. On regarde ensemble le **métier**, ce qu'il y **apprend** et la **valeur de la boîte** pour la suite.
- **5** : cœur de cible (Applied AI / ML Engineer, FDE IA, SWE dans une équipe IA/ML) dans une boîte très reconnue, avec projet en prod, mentor ou programme.
- **4** : bon métier (SWE solide, data science de modélisation, FDE hors IA) dans une boîte reconnue, ou cœur de cible dans une boîte moyenne.
- **3** : métier proche (data engineering, full-stack, DevOps) ou bon métier dans une boîte peu lisible ; encadrement non précisé.
- **2** : lien faible (analyste, BI, front/mobile pur, avant-vente).
- **1** : hors métier (hardware, embedded, QA manuel, support, business, ESN générique).

L'intérêt ne dépend pas du CV : un nouveau CV ne le fait pas monter. Un titre ou un slogan ne suffit pas comme preuve.

### Compétences (1-5) : est-ce que je sais faire ce qui est demandé ?
Comparaison des exigences **requises** avec le profil (niveau >= 3 prouvé = acquis ; niveau 1-2 = à moitié ; inconnu = non). Le « nice to have » ne pèse presque pas.
- **5** : tout le requis est acquis.
- **4** : l'essentiel est acquis, 1 manque mineur.
- **3** : la moitié environ est acquise, le reste apprenable en quelques semaines.
- **2** : manque important sur le cœur du poste (ex. React avancé, C++ système, cloud en prod).
- **1** : le cœur du poste est hors de portée aujourd'hui.

Structures de données et algorithmes exigées : 4 au plus. Cœur du poste non prouvé par le profil (vision, RL, C++...) : 2 ou 3. Une note de 4 ou 5 cite la preuve du profil qui la justifie. Offre Java seul : pas de reclassement automatique.

### Réalisme (1-5) : chances raisonnables d'être pris ?
Regarde : expérience exigée (stage précédent, années), sélectivité de la boîte, niveau d'études, exigences dures non remplies. **Aucun plafond automatique pour les Big Tech** (décision du 15 décembre). **Le visa ne baisse pas la note** : c'est une étiquette, même sans sponsoring. Offre réservée aux « undergraduate » : 2.
- **5** : profil de départ attendu, boîte accessible, aucune exigence dure manquante.
- **4** : bonnes chances, boîte moyennement sélective.
- **3** : possible mais compétitif (scale-up connue, ou un manque notable).
- **2** : ambitieux (boîte très sélective, ou expérience en entreprise tech attendue).
- **1** : quasi impossible (exigence dure non remplie : expérience, diplôme, très haute sélectivité).

## Sorties par offre

`manque` : 1 à 4 compétences ou exigences requises que Matisse n'a pas. `conditions` : dates, durée, salaire, friction (hors notes).

## Priorité (calculée, jamais cachée)

| Priorité | Règle |
|---|---|
| **A : à tenter** | Intérêt >= 4 et Compétences >= 3 et Réalisme >= 3 |
| **B : ambitieux** | Intérêt >= 4 et (Compétences <= 2 ou Réalisme <= 2) : à tenter si l'envie est là, en sachant ce qui manque |
| **C : réaliste, moins fort** | Intérêt = 3 |
| **D : peu utile** | Intérêt <= 2 |
| **X : inéligible** | Étape 0 |

Une offre A passe en B si la durée n'est pas précisée (étiquette `durée?`), si la résidence sur place semble exigée, si le texte est tronqué, si l'annonce date de 2025 ou avant, ou si la durée ou le début sort de la fenêtre. Une offre 4/4/4 classée B avec `durée?` est donc normale.

## Filtre 2 : ce qui arrive en Gold

- **Accessible** : Intérêt >= 3, Compétences >= 3, Réalisme >= 3.
- **Tentable** : Intérêt >= 3, Compétences >= 3, Réalisme = 2.

Une offre n'entre dans aucune des deux listes si :
- la durée écrite sort de 12 semaines à 6 mois (exception : Oliver Wyman Data & Analytics à Newcastle, 10 semaines, 24 décembre 2026) ;
- le début imposé sort de février à juin 2027 ;
- elle est hors des zones voulues : États-Unis, Île-de-France, Londres, Newcastle (décisions des 23 et 24 décembre 2026 ; « France » sans ville est gardé), ou son lieu est inconnu ;
- c'est un stage de césure, ou il faut déjà résider sur place ;
- le texte est tronqué ou l'annonce périmée ;
- elle est inéligible, fermée ou retirée.

Simples étiquettes, sans exclusion : visa et pays, durée non précisée, fin après août 2027, Master demandé.

Le même poste publié dans plusieurs villes prend partout le réalisme le plus bas.

Tri en Gold : accessibles d'abord, puis Réalisme, Compétences, Intérêt. Les offres déjà dans `suivi_candidatures` ou `suivi_offres_masquees` sortent de `gold_a_postuler`.
