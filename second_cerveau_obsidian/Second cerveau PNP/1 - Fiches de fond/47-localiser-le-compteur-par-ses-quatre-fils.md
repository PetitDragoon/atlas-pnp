---
aliases:
  - "Localiser le compteur à partir de ses quatre fils et de son comportement"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/47-localiser-le-compteur-par-ses-quatre-fils.md"
---

# Localiser le compteur à partir de ses quatre fils et de son comportement

Statut — Résultat expérimental reproduit sur le témoin de la fiche 46 et ses contrôles  
Relevé — 2026-11-28  
Mots-clés — SAT, localisation, coupure à quatre variables, parité gardée, compteur recâblé, leurre  
Concepts — verification, coupure, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment retrouver les clauses d’un compteur quand on ignore quels sont ses quatre fils visibles et comment ses portes sont orientées ?** On cherche de petits groupes connexes de variables reliés à exactement quatre variables extérieures. Pour chaque candidat, on compare les affectations permises sur ces quatre fils à la relation attendue. Cette comparaison écarte même un leurre qui admet autant de choix que le compteur.

**Comment repérer un compteur à quatre ports sans connaître l’orientation de ses portes ?** On énumère les groupes connexes d’une à six variables internes ayant exactement quatre voisins extérieurs. On reprend leurs clauses incidentes et on vérifie la relation sur les quatre fils partagés.

**Pourquoi recompter douze réglages admis sur les quatre ports ne suffit-il pas à reconnaître le compteur ?** Sur 24 présentations d’un leurre de neuf clauses, les incidences et le nombre de réglages admis coïncident. Le contrôle de la relation exacte les écarte toutes.

## En mots simples

On ignore où commence le compteur et quels fils le relient au reste de la formule. On essaie de petits groupes de variables reliées entre elles, avec exactement quatre voisines à l’extérieur. Pour chaque groupe, on vérifie quels choix sur les quatre fils peuvent être prolongés à l’intérieur. Deux blocs peuvent autoriser le même nombre de choix tout en les répartissant différemment. La liste exacte de ces choix permet de les départager.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Délimiter les candidats par leur voisinage dans le graphe des variables, puis reconnaître le compteur par sa relation sur le bord.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Énumérer les petits groupes connexes à quatre voisins extérieurs et vérifier les clauses incidentes sur les fils partagés. — ancrage : « On énumère les groupes connexes d’une à six variables internes ayant exactement quatre voisins extérieurs. On reprend leurs clauses incidentes et on vérifie la relation sur les quatre fils partagés. »
- **Hypothèse qui rend l’outil applicable** — L’intérieur est une composante privée connexe de taille bornée avec quatre voisins, et chaque clause cherchée touche une variable privée. — ancrage : « La garantie d’énumération porte sur les composantes privées connexes de la taille fixée, avec quatre voisins et dont chaque clause à retrouver touche un privé. »
- **Forme d’obstacle levé** — La relation complète départage le compteur et un bloc qui a les mêmes incidences et autant de choix admis. — ancrage : « Sur 24 présentations d’un leurre de neuf clauses, les incidences et le nombre de réglages admis coïncident. Le contrôle de la relation exacte les écarte toutes. »
- **Ce que l’outil ne donne pas** — La recherche a une garantie d’énumération pour le type de composante privée spécifié.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Recherche du bloc à quatre ports

Le [[1 - Fiches de fond/46-recabler-le-compteur-de-parite|compteur recâblé]] avait échappé au repérage par les portes de la fiche 45. Le nouveau programme reçoit la formule DIMACS seule. Il cherche un bloc avec un groupe connexe d’une à six variables internes et quatre fils qui le relient au reste de la formule. La borne de six couvre la taille connue de l’intérieur du témoin. Le nombre de clauses du bloc, la forme des portes, l’identité des quatre fils et le rôle de chacun sont inconnus du programme.

## Comment il choisit et vérifie les morceaux

Deux variables sont voisines si une même clause les mentionne. On cherche tous les groupes connexes d’au plus six variables dont le voisinage extérieur contient exactement quatre variables. Pour un tel groupe, le candidat contient toutes les clauses qui citent au moins une de ses variables. Le programme recalcule les fils effectivement partagés avec le reste. Le parcours itératif part du plus petit nom de chaque groupe. Il classe chaque voisin rencontré comme variable intérieure ou comme port et abandonne une branche dès que les six places intérieures et les quatre places extérieures ne suffisent plus. [Sélecteur](../../../experiences/localiser_parite.py)

La vérification réutilise la [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|projection de la fiche 44]]. Sur quatre fils, un modèle intact exige que l’une des deux positions de la garde autorise huit réglages et que l’autre autorise exactement les quatre réglages de la parité annoncée. Le vérificateur compare la relation complète. Il rend chaque bloc confirmé avec ses indices et ses quatre fils. [Programme et commande sur fichier](../../../experiences/essai_localisation_parite.py)

## Résultat

Sur le [DIMACS recâblé de la graine 0](../../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf), 16 groupes sont proposés et un seul est retenu. Les clauses portent les numéros 2, 4, 13, 15, 22, 24, 26, 32, 33, 35, 38, 43, 49, 53, 58, 64, 65, 67 et 71 dans le fichier, en commençant à 1. La garde est la variable 21. À 0, elle impose un nombre impair de 1 parmi les variables 1, 8 et 28. À 1, les huit réglages sont admis. Les inversions de signe de l’anonymisation expliquent la phase impaire sur ce fichier. [Sortie du programme](../../../laboratoire/07_EXPERIMENTS/RESULTS/localisation-parite-temoin.json)

| Formules en entrée | Résultat exact |
|---|---:|
| 24 décors initiaux, compteur d’origine / recâblé | 24/24 dans chaque série |
| 8 décors supplémentaires, graines 128 à 135, compteur d’origine / recâblé | 8/8 dans chaque série |
| Compteur implémenté en 9 clauses avec deux variables internes | 24/24 |
| Leurre de 9 clauses ayant les mêmes incidences et aussi 12 réglages admis | 0 bloc annoncé sur 24 |
| Décor seul | 0 bloc annoncé sur 24 |
| Formule contenant deux compteurs disjoints | Les 2 blocs et leurs rôles retrouvés |

La campagne vérifie la liste exacte des indices, les quatre ports, la garde, la valeur activante et la phase. Les huit décors supplémentaires sont distincts du lot de la fiche 46. Le leurre et le compteur à neuf clauses diffèrent d’un seul signe et autorisent deux tables différentes. Un relecteur a retrouvé les mêmes résultats sur les 24 paires historiques en faisant croître les groupes connexes par une autre méthode et en énumérant leurs affectations. Sur 500 petites CNF, tous les ensembles de candidats du sélecteur ont coïncidé avec son énumération indépendante. [Mesures](../../../laboratoire/07_EXPERIMENTS/RESULTS/localisation-parite-mesures.json) · [Contrôles de comportement](../../../experiences/controles_parite_locale.py)

La garantie d’énumération porte sur les composantes privées connexes de la taille fixée, avec quatre voisins et dont chaque clause à retrouver touche un privé. Le test reconnaît le support local d’un candidat. Plusieurs blocs distincts peuvent satisfaire le même critère et sont alors rendus ensemble. Le coût de la recherche des coupures dépend de la taille du graphe. L’essai concerne ce problème local et laisse ouverte la localisation sur une 3-CNF arbitraire sans ces hypothèses.

Un chemin disjoint de 1 200 clauses binaires positives, sur 1 201 noms frais, faisait dépasser la pile Python de l’ancien parcours par retraits de sommets. Le parcours corrigé explore les groupes localement avec une pile explicite. Sur la graine 0 avec et sans le chemin, les diagnostics JSON des commandes à quatre ports et à une liaison coïncident chacun avec sa référence. Ils identifient les mêmes 19 clauses, les ports 1, 8, 21 et 28 et la garde 21 active à zéro avec parité impaire. La première commande conserve ses 16 candidats et la seconde signale un bloc isolé et aucune dérivation. [Test des deux commandes](../../../experiences/controle_chemin_localisation.py)

Depuis la racine du projet, la commande suivante retrouve le compteur dans le fichier complet.

```sh
python3 -B experiences/essai_localisation_parite.py --cnf laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf
```

Sans argument, le programme rejoue la campagne. La commande `python3 -B experiences/controles_parite_locale.py` contrôle séparément les tables du troisième câblage et du leurre.

## Liaisons

- résout : [[1 - Fiches de fond/46-recabler-le-compteur-de-parite|Le compteur recâblé échappe au repérage]] (retrouve par coupure et projection le témoin perdu dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/47-localiser-le-compteur-par-ses-quatre-fils.md`](../../../fiches/47-localiser-le-compteur-par-ses-quatre-fils.md)
