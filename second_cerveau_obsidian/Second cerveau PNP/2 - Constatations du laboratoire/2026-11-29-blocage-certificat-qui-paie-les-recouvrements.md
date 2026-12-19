---
aliases:
  - "Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md"
---

# Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?

Statut — Blocage ouvert. Constat d’une reconnaissance de la direction du 29 novembre 2026 ; critère démontré à la main et mesures, non audités, rien au registre.  
Relevé — 2026-11-29  
Mots-clés — certificat quadratique, degré, inclusion-exclusion, recouvrement, cercle de lampes, 3-SAT, Linial–Nisan, découpage disjoint, comptage, borne inférieure  
Concepts — barriere, borne, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 3)

## Questions et réponses
**Comment prouver qu’aucune affectation ne respecte toutes les règles quand une même affectation peut en enfreindre plusieurs à la fois ?** Le certificat compte les affectations qui enfreignent ensemble les règles de chaque petit groupe. Sur les formules construites, la taille des groupes à examiner augmente avec celle du problème. Une piste serait de répartir les affectations en groupes disjoints pour pouvoir additionner leurs effectifs sans correction.

**Que voit-on ?** Le degré nécessaire grandit avec le cercle : au moins un neuvième du nombre de lampes sur une famille construite, et de 2 à 4 entre huit et dix-huit lampes sur des formules tirées au hasard.

**Est-ce propre aux formules fabriquées ?** Non. Les formules tirées au hasard, sans lampe imposée, montrent la même montée.

## En mots simples

On veut prouver qu’aucun objet ne respecte toutes les règles d’une liste, en comptant seulement combien d’objets enfreignent chaque petit groupe de règles. Tant que les groupes restent petits, le calcul est rapide. Mais quand beaucoup de règles peuvent être enfreintes ensemble par les mêmes objets, les comptes des petits groupes ne suffisent plus. Il faut regarder des groupes de plus en plus grands, et leur taille croît avec celle du problème. L’obstacle est le recouvrement : chaque façon d’enfreindre plusieurs règles à la fois doit être corrigée une par une. Il manque une manière de ranger les objets en paquets qui ne se recouvrent pas, ou une quantité qui se calcule sans corriger les recouvrements.

## Ce qui manquait

Un degré d fixé tel que le résidu Q_d soit strictement inférieur à un pour toute formule sans solution du cercle. Aucune affirmation du registre ne porte cet énoncé.

## Témoin

- Critère : si d + 1 règles sont telles que chaque partie non vide est enfreinte exactement par assez de réglages, le degré d échoue. Démontré à la main, non relu.
- Construction remplissant le critère sur 9d + 3 lampes : calculée pour d = 1, 2, 3.
- Formules minimales tirées au hasard, sans lampe imposée : degré requis moyen 2,0 à huit lampes, 3,0 à douze, 4,0 à dix-huit.

[[2 - Constatations du laboratoire/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle|Fiche]] · [Relevé](../../../laboratoire/07_EXPERIMENTS/certificats/resultats.txt)

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un découpage des solutions en paquets disjoints, dont les comptes s’ajoutent sans correction. La [[3 - Veille OpenAI Math/openai-math-378|famille 378]] annonce un tel découpage pour compter les solutions de SAT.
- Un certificat d’une autre nature, dont le coût ne dépend pas du nombre de règles enfreintes ensemble.
- Une pondération des réglages qui rende les recouvrements rares.
- Familles : décomposition, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : combinatoire et graphes ou probabilités.

## Conditions de réexamen

- Un audit infirme le critère ou la construction.
- Un découpage du cercle en paquets disjoints est exhibé, avec un degré borné dans chaque paquet.
- La preuve Lean de la famille 378 est compilée et son découpage se transporte au cercle.

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 3).** Au témoin, lire « sur au plus 9d + 3 lampes », et non « sur 9d + 3 lampes ». Les trois constructions calculées comptent 12, 18 et 27 lampes pour d = 1, 2 et 3 ([[2 - Constatations du laboratoire/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle|fiche de la construction]], question 1 et tableau). La borne du degré nécessaire en fonction du nombre de lampes est inchangée.

## Suite : ce que la littérature dit du découpage en paquets (4 décembre 2026)

Contrôle d'antériorité du corbeau des recouvrements ([pièce](../../../laboratoire/02_LITERATURE/2026-12-04-anteriorite-corbeau-recouvrements.md)), lu par la direction, non audité.
- **Le découpage existe dans la littérature.** Un certificat d'absence de solution par une partition des affectations en sous-cubes disjoints, vérifié en additionnant des effectifs sans correction, est un système de preuve publié : « Hitting » (Filmus 2024 ; l'idée de vérifier par comptage remonte à Iwama 1989). Un arbre DPLL en fournit un (Filmus 2024, théorème 4.7).
- **Il ne lève pas le blocage tel quel.** La vérification publiée par inclusion-exclusion demande l'ordre k quand une affectation peut violer k règles (Filmus 2024, théorème 3.10). Pour des ensembles quelconques, les comptes d'ordre fixé ne déterminent pas la réunion (Linial 1990). `[Inférence]` Pour la version exacte, les bornes de degré connues sur les 3-CNF aléatoires interdisent un ordre fixé.
- **Ce qui reste ouvert.** Aucune borne n'a été trouvée pour Q_d < 1 sur la famille du cercle. Le plus proche est Fleming 2022, où le degré Sherali–Adams se lit sur le nombre de règles violées. C'est la lecture à faire avant tout cycle sur ce blocage.

## Pièces

[[2 - Constatations du laboratoire/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle|Fiche de la reconnaissance]] · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Cycle 32, d’où vient le certificat]] · [Programmes](../../../laboratoire/07_EXPERIMENTS/certificats)

## Autres questions

**Qu’espérait-on ?** Qu’un certificat de degré fixé, calculable vite, prouve l’absence de solution sur tous les cercles de lampes.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle|Quel degré de certificat faut-il sur un cercle de lampes, et croît-il avec sa taille ?]] (isole l’obstacle des recouvrements constaté dans)
- compare : [[3 - Veille OpenAI Math/openai-math-378|Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection]] (relie ce blocage au découpage en paquets disjoints annoncé par)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md`](../../../fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md)
