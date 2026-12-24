# Sites bloqués ou non surveillés

**Document unique** : tout site que le bot ne lit pas, ou pas en entier, est listé ici, quel que
soit le type de blocage. Le reste de la doc renvoie ici.

Règle du projet : le bot ne contourne aucun CAPTCHA ni aucune protection anti-bot. Une page
bloquée donne une erreur, et l'offre ou l'entreprise est suivie à la main.

Dernière vérification : 15 octobre 2026 (`config.yaml` : 216 entreprises, dont 190 automatiques
et 26 suivies à la main ; `notation/notes.json` : 126 offres illisibles).

## Résumé

| Type | Ce que ça veut dire | Combien |
|---|---|---|
| [1. Interdit par le site (robots.txt)](#1-interdit-par-le-site-robotstxt) | le site demande aux robots de ne pas lire ses offres | 9 entreprises |
| [2. Protection anti-bot](#2-protection-anti-bot) | le site renvoie « accès refusé » (HTTP 403) aux robots | 4 entreprises |
| [3. Conditions d'utilisation](#3-conditions-dutilisation) | lecture automatique interdite par les CGU | 1 entreprise |
| [4. Pas de source exploitable](#4-pas-de-source-exploitable) | liste chargée en JavaScript, pas d'API publique ni d'ATS connu | 10 entreprises |
| [5. Déjà couvertes ailleurs](#5-déjà-couvertes-ailleurs) | pas bloquées : leurs offres arrivent par une autre entreprise | 2 entreprises |
| [6. Liste lue, texte des offres bloqué](#6-liste-lue-texte-des-offres-bloqué) | le bot voit l'offre mais ne peut pas lire l'annonce | 126 offres (IBM, RTX) |
| [7. Accès partiel, passage par le sitemap](#7-accès-partiel-passage-par-le-sitemap) | une partie du site est interdite, le bot lit le sitemap autorisé | 4 entreprises |
| [8. Pas encore trouvées](#8-pas-encore-trouvées) | aucune source trouvée pour l'instant, pas dans `config.yaml` | 16 entreprises |

Les types 1 à 5 sont les entreprises `provider: manual` de `config.yaml` : aucune requête, elles
apparaissent dans `--status` et `/status` avec leur raison.

## 1. Interdit par le site (robots.txt)

`robots.txt` est le fichier où un site dit aux robots ce qu'ils ont le droit de lire. Ici, le
site l'interdit pour ses offres.

| Entreprise | Ce qui est interdit | Que faire |
|---|---|---|
| [Google](https://www.google.com/about/careers/applications/jobs/results?q=intern) | `/about/careers/applications/jobs/results` | Bouton « Get job alerts » sur la page de résultats (compte Google) |
| [Meta](https://www.metacareers.com/jobs?q=intern) | toute collecte sans autorisation écrite (metacareers.com) | « Create job alert » sur metacareers.com (profil candidat) |
| [ByteDance](https://jobs.bytedance.com/en/position?keywords=intern) | tout lifeattiktok.com ; en plus, l'API jobs.bytedance.com exige un jeton de session ; compte SmartRecruiters « Bytedance » abandonné | Alerte e-mail du site (compte candidat) ; voir aussi https://lifeattiktok.com/search?keyword=intern |
| [Valve](https://www.valvesoftware.com/en/jobs) | `/jobs` | Vérification manuelle mensuelle (Valve publie rarement des stages) |
| [Shopify](https://www.shopify.com/careers/search?keywords=intern) | tout shopify.com (`Disallow: /`) ; Workday « shopify » non public | Page https://internships.shopify.com (inscription aux annonces de la prochaine promo) |
| [Walmart Global Tech](https://careers.walmart.com/results?q=intern) | `/api` et `/results` ; le sitemap ne donne que des ID sans titre | « Job Alerts » sur careers.walmart.com |
| [Eviden](https://eviden.com/careers/) | `/api/` (source de la liste d'offres) | Alerte e-mail sur le portail carrières Eviden |
| [OVHcloud](https://careers.ovhcloud.com/fr/) | tout careers.ovhcloud.com (`Disallow: /`) | Alerte e-mail SuccessFactors (« Recevez les offres par e-mail ») |
| [Renault](https://www.renaultgroup.com/carrieres/nos-offres/) | `/api/` (source de la liste d'offres) | Alerte e-mail depuis l'espace candidat Renault Group |

## 2. Protection anti-bot

| Entreprise | Blocage | Que faire |
|---|---|---|
| [Tesla](https://www.tesla.com/careers/search/?query=intern) | Akamai, HTTP 403 « Access Denied » | Pas d'alerte e-mail publique : vérification manuelle hebdomadaire |
| [Akamai](https://www.akamai.com/careers) | HTTP 403 ; Workday non public | Alerte d'emploi du portail carrières (compte candidat) |
| [Safran](https://www.safran-group.com/fr/offres) | HTTP 403 sur safran-group.com | Compte candidat + « alerte emploi » (mot-clé stage) |
| [EDF](https://www.edf.fr/edf-recrute/offres) | HTTP 403 | Alerte (mot-clé stage) depuis l'espace candidat EDF Recrute |

## 3. Conditions d'utilisation

| Entreprise | Blocage | Que faire |
|---|---|---|
| [LinkedIn](https://www.linkedin.com/jobs/search/?keywords=intern&f_C=1337) | offres publiées uniquement sur linkedin.com, dont les CGU interdisent la lecture automatique ; le compte Lever « linkedin » est un bac à sable de test | Alerte d'emploi LinkedIn (bouton « Créer une alerte » sur cette recherche) |

## 4. Pas de source exploitable

Pas d'interdiction ici : le site affiche ses offres en JavaScript via une API non documentée, et
aucun ATS public (Workday, Greenhouse, Lever…) n'a été trouvé. Piste possible pour chacune : un
provider dédié qui appelle la même API que la page, s'il n'y a ni interdiction robots.txt ni
anti-bot.

| Entreprise | Détail | Que faire |
|---|---|---|
| [SAP](https://jobs.sap.com/search/?q=intern) | site Next.js, offres chargées côté navigateur | « Job alerts » / Talent Community sur jobs.sap.com |
| [HubSpot](https://www.hubspot.com/careers/jobs?q=intern) | API non documentée ; Workday « hubspot » non public (HTTP 401) | « Join our Talent Network » sur hubspot.com/careers |
| [Wayfair](https://www.wayfair.com/careers/jobs) | Workday « wayfair » non public (HTTP 401) ; compte SmartRecruiters avec 1 seule offre | « Job alerts » sur la page carrières Wayfair |
| [Naval Group](https://www.naval-group.com/en/candidates) | aucune API ni ATS public trouvé | Alerte e-mail depuis l'espace candidat |
| [Capgemini](https://www.capgemini.com/fr-fr/carrieres/rejoignez-nous/nos-offres-demploi/) | API non documentée ; pas de sitemap d'offres | « Créer une alerte » sur la page des offres |
| [Amadeus](https://jobs.amadeus.com/) | sitemap vide, aucun ATS public trouvé | « Job alert » sur jobs.amadeus.com |
| [Klarna](https://www.klarna.com/careers/) | aucun ATS public (Greenhouse, Ashby, Lever, Workday testés) | Alerte e-mail sur klarna.com/careers |
| [Nokia](https://jobs.nokia.com/) | les endpoints Oracle HCM supposés répondent 404 | « Job alerts » sur jobs.nokia.com |
| [DeepSeek](https://www.deepseek.com/) | pas d'ATS public (recrutement via plateformes chinoises) ; postes en Chine, exclue par les filtres | Rien à faire tant que la Chine est exclue |
| [Moonshot AI](https://www.moonshot.cn/) | pas d'ATS public ; le compte Workable « moonshot » est une autre entreprise ; postes en Chine | Rien à faire tant que la Chine est exclue |

## 5. Déjà couvertes ailleurs

| Entreprise | Pourquoi | Que faire |
|---|---|---|
| [X](https://x.ai/careers) | careers.x.com redirige vers x.ai/careers, déjà suivi via xAI (Greenhouse « xai ») | Rien |
| [Splunk](https://cisco.wd5.myworkdayjobs.com/Cisco_Careers?q=splunk) | filiale de Cisco, offres publiées sur le Workday de Cisco, déjà surveillé | Rien |

## 6. Liste lue, texte des offres bloqué

Le bot trouve ces offres (elles sont dans `/offres`), mais la page de l'annonce ne se lit pas.
Elles ont le statut `illisible` dans `notation/notes.json` et restent visibles, à trier à la main.
Le même cas donne une ligne `erreur` dans `--a-noter` et `--exporter-textes`.

| Entreprise | Offres | Blocage | Que faire |
|---|---|---|---|
| IBM | 124 | page `careers.ibm.com/careers/JobDetail` protégée (anti-bot AWS WAF) : 0 caractère lisible | Ouvrir le lien dans un navigateur et lire l'annonce |
| RTX | 2 | HTTP 410 : offre retirée du site | Rien : l'offre n'existe plus |

## 7. Accès partiel, passage par le sitemap

La page de recherche est interdite aux robots par robots.txt, mais le sitemap (publié pour les
robots, et autorisé) liste toutes les offres. Le bot lit donc le sitemap (`provider: sitemap`).
Ces entreprises sont surveillées normalement.

| Plateforme | Partie interdite | Entreprises |
|---|---|---|
| Radancy / TalentBrew | `/search-jobs/` | Intuit, Arm |
| SuccessFactors (RMK) | `/services/` | Engie, Seagate |

## 8. Pas encore trouvées

Absentes de `config.yaml` : aucune source supportée trouvée pour l'instant (site maison ou
plateforme non supportée). Pour en ajouter une, trouvez l'URL « Apply » d'une offre et lancez
`python -m internbot --discover "Nom=URL"`.

| Entreprise | Ce qu'on sait |
|---|---|
| Bank of America | Workday `ghr` / wd1 / `Lateral-US` trouvé, mais seulement des postes expérimentés (aucun stage le 9 oct. 2026) ; les stages passent a priori par campus.bankofamerica.com |
| Millennium | Workday `mlp` / wd5 existe, mais le site `mlpcareers` est vide ; vrai site inconnu |
| Bloomberg | tenant Workday `bloomberg` (wd1) existant, aucun site trouvé |
| Electronic Arts | jobs.ea.com / ea.gr8people.com (Avature / gr8people, non supporté) |
| Rippling | ATS maison (Rippling ATS) |
| American Express, Citadel, Citadel Securities, Two Sigma, D. E. Shaw, Susquehanna (SIG), Goldman Sachs, UBS | site carrières maison |

## Employeurs franciliens suivis à la main (16 décembre 2026)

Ces portails figurent dans `config.yaml` et dans `--status`. Une source automatique a été activée pour les 44 autres employeurs du lot francilien.

| Entreprise | Résultat de la vérification |
|---|---|
| [Parrot](https://www.jobteaser.com/fr/companies/parrot/job-offers) | La page publique des stages sur JobTeaser renvoie un HTTP 403 au bot. |
| [SNCF Connect & Tech](https://www.sncf-connect-tech.fr/fr/offres-emploi/) | Le portail carrières renvoie un HTTP 403 avec protection anti-bot. |
| [BNP Paribas](https://group.bnpparibas/emploi-carriere/toutes-offres-emploi/informatique) | Le portail carrières renvoie un HTTP 403 au bot. |
| [Viveris](https://www.viveris.fr/nous-rejoindre/) | Le sitemap ne fournit que des identifiants, sans les titres ni les lieux. |
| [Enchanted Tools](https://enchanted.tools/jobs/) | Le portail d'offres est rendu en JavaScript et son sitemap ne contient pas les annonces. |
| [Leboncoin](https://leboncoincorporate.com/rejoignez-nous/) | Le portail HiBob est rendu en JavaScript. Le site institutionnel affiche une sélection d'offres. |
| [Groupe BPCE](https://recrutement.bpce.fr/) | Le portail Groupe repose sur une application JavaScript. Pas de flux vérifié. |
| [RTE](https://www.rte-france.com/carrieres/recrutement) | Le portail qui liste les offres est inaccessible au client du bot. |
| [SUEZ](https://www.suez.com/fr/carrieres/etudiants-et-jeunes-diplomes) | Le sitemap institutionnel ne liste pas les offres. Pas de flux vérifié. |

## SBF 120 suivi à la main (23 décembre 2026)

Les autres sociétés du SBF 120 sont lues automatiquement. Workday répond HTTP 429 aux machines
GitHub : ses entreprises se lisent depuis un PC avec `internbot run --provider workday`.

| Entreprise | Pourquoi |
|---|---|
| [Saint-Gobain](https://joinus.saint-gobain.com/fr) | Le site refuse les robots (HTTP 403) |
| [Bouygues](https://www.bouygues.com/talents/) | Le site refuse les robots (HTTP 403) |
| [Bolloré](https://www.bollore.com/carrieres/) | Le site refuse les robots (HTTP 403) |
| [Imerys](https://www.imerys.com/careers) | Le site refuse les robots (HTTP 403) |
| [Mersen](https://www.mersen.com/en/careers) | Le site refuse les robots (HTTP 403) |
| [Nexity](https://www.nexity.group/carrieres) | Le site refuse les robots (HTTP 403) |
| [bioMérieux](https://careers.biomerieux.com/) | Le site refuse les robots (HTTP 403) |
| [Voltalia](https://www.voltalia.com/careers) | Le site refuse les robots (HTTP 403) |
| [Carmila](https://www.carmila.com/carrieres/) | Le site refuse les robots (HTTP 403) |
| [Esso](https://corporate.exxonmobil.com/locations/france) | Le site refuse les robots (HTTP 403) |
| [Canal+](https://jobs.canalplus.com/) | Le site refuse les robots (HTTP 403) |
| [Publicis](https://www.publicisgroupe.com/fr/le-groupe/carrieres/offres-d-emploi) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [Eurazeo](https://eurazeo.csod.com/ux/ats/careersite/1/home?c=eurazeo) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [SEB](https://www.groupeseb-careers.com/en/Opportunities/Our-jobs) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [OPmobility](https://www.opmobility.com/fr/rejoignez-nous/offres-demploi) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [ID Logistics](https://id-logistics.taleez.com/) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [Michelin](https://recrutement.michelin.fr/) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [JCDecaux](https://www.jcdecaux.com/fr/talents/carrieres) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [Emeis](https://www.emeis.com/fr/carrieres/rejoindre-emeis) | La liste des offres est chargée en JavaScript, pas de flux vérifié |
| [Solvay](https://www.solvay.com/en/career/job-opportunities) | Le sitemap donne le numéro des offres, sans leur titre |
| [Spie](https://www.spie-job.com/search) | Le sitemap donne le numéro des offres, sans leur titre |
| [Elior](https://www.eliorgroup.com/career/job-offers) | Liste paginée surtout composée d'offres de restauration, pas de filtre stage |
| [Rubis](https://www.rubis.fr/fr/carrieres) | Le site limite les robots (HTTP 429) |
| [Valneva](https://apply.workable.com/valneva/) | Workable limite les robots (HTTP 429) |
| [Soitec](https://careers-soitec.icims.com/jobs/search) | Portail iCIMS injoignable par le client du bot |
| [Vivendi](https://www.vivendi.com/) | Certificat du site refusé par le client du bot |
| [Vallourec](https://www.vallourec.com/fr/talent-room/rejoignez-nous/) | robots.txt du portail SuccessFactors interdit la lecture |
| [Crédit Agricole SA](https://groupecreditagricole.jobs/fr/nos-offres/) | Portail en maintenance le 23 décembre 2026 ; Crédit Agricole CIB est lue à part |
| [Abivax](https://www.abivax.com/) | Pas de liste d'offres lisible trouvée sur le site |
| [Argan](https://www.argan.fr/) | Pas de liste d'offres lisible trouvée sur le site |
| [Ayvens](https://www.ayvens.com/) | Pas de liste d'offres lisible trouvée sur le site |
| [Derichebourg](https://www.derichebourg.com/fr/carrieres) | Pas de liste d'offres lisible trouvée sur le site |
| [Interparfums](https://www.interparfums-finance.fr/) | Pas de liste d'offres lisible trouvée sur le site |
| [Maurel & Prom](https://www.maureletprom.fr/fr/talents/offers) | Pas de liste d'offres lisible trouvée sur le site |
| [MedinCell](https://www.medincell.com/fr/nous-rejoindre/) | Pas de liste d'offres lisible trouvée sur le site |
| [Mercialys](https://www.mercialys.fr/carriere) | Pas de liste d'offres lisible trouvée sur le site |
| [Robertet](https://www.robertet.com/carrieres/nos-offres-demplois/) | Pas de liste d'offres lisible trouvée sur le site |
| [Vicat](https://www.vicat.fr/) | Pas de liste d'offres lisible trouvée sur le site |
| [Wendel](https://www.wendelgroup.com/) | Pas de liste d'offres lisible trouvée sur le site |
| [Louis Hachette](https://www.louishachettegroup.com/) | Pas de liste d'offres lisible trouvée sur le site |
| [Nanobiotix](https://nanobiotix.com/fr/careers/) | Pas de liste d'offres lisible trouvée sur le site |
| [74Software](https://www.74software.com/) | Pas de liste d'offres lisible trouvée sur le site |
| [Kering](https://www.kering.com/fr/talent/) | Le portail Workday public ne renvoie aucune offre |

Hors SBF 120, non branchées : Bpifrance, Framatome (refusent les robots), INRIA (`robots.txt`),
Groupama, Orano, ONERA, Station F (pas de flux lisible).

## Cabinets de conseil suivis à la main (24 décembre 2026)

Lus automatiquement : BCG, Roland Berger, Oliver Wyman, Kearney, Accenture, AlixPartners, BearingPoint, Eleven,
Deloitte, PwC, EY, KPMG, Wavestone, Sia, Artefact, Ekimetrics.

| Cabinet | Raison |
|---|---|
| [McKinsey](https://www.mckinsey.com/careers/search-jobs) | Le site ne répond pas aux robots (délai dépassé). Inclut QuantumBlack |
| [Bain & Company](https://www.bain.com/careers/find-a-role/) | La source de la liste d'offres refuse les accès directs (HTTP 403) |
| [Strategy&](https://www.strategyand.pwc.com/fr/fr/carrieres.html) | Le site refuse les robots (HTTP 403) |
| [L.E.K. Consulting](https://www.lek.com/careers) | Le portail tal.net limite fortement les robots (`robots.txt`) |
| [Simon-Kucher](https://www.simon-kucher.com/en/careers) | Liste chargée en JavaScript par Cornerstone, sans source publique |
| [Mars & Co](https://www.marsandco.com/careers/) | Pas de liste d'offres, candidature par formulaire |

## Mettre ce document à jour

- Nouvelle entreprise suivie à la main : l'ajouter dans `config.yaml` (`provider: manual`, avec
  `careers_url`, `reason`, `alert`) **et** dans la bonne section ici. Un test
  (`tests/test_docs.py`) échoue si une entreprise `manual` de `config.yaml` manque ici.
- Entreprise de la section 8 ajoutée à `config.yaml` : la retirer d'ici.
- Offres illisibles : recompter avec le statut `illisible` de `notation/notes.json`.
