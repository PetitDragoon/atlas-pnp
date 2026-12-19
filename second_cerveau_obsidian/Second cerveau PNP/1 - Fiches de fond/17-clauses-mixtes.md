---
aliases:
  - "Compter les interactions entre clauses après élimination des parités"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/17-clauses-mixtes.md"
---

# Compter les interactions entre clauses après élimination des parités

Statut — Identité élémentaire, contre-exemple vérifié et piste à discuter  
Relevé — 2026-11-27  
Mots-clés — 3-CNF, XOR, Gauss, inclusion-exclusion, indépendance, clauses mixtes, interface affine  
Concepts — comptage, compression, recherche, verification, uniforme, affine, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment compter les solutions communes quand chaque paire de contraintes semble indépendante mais que toutes ensemble elles ne le sont pas ?** On compte les solutions pour lesquelles toutes les clauses d’un sous-ensemble donné sont fausses. Ces comptes se calculent sur des systèmes affines et se combinent avec des signes alternés. Faire intervenir tous les sous-ensembles conserve les interactions qui échappent aux tests par paires.

**Comment compter les solutions d’un système XOR complété par t clauses ternaires ?** Pour chaque sous-ensemble de clauses, forcer ces clauses à être fausses ajoute des équations affines. Une élimination de Gauss par sous-ensemble et une somme d’inclusion-exclusion donnent le compte exact en 2ᵗ calculs polynomiaux.

**Pourquoi l’indépendance deux à deux des clauses ne suffit-elle pas au comptage ?** Pour trois mots de trois bits avec W = U ⊕ V, demander que chacun soit non nul donne 42 des 64 entrées. Chaque paire réussit 49 fois, mais multiplier les trois probabilités donnerait 343/8.

## En mots simples

Des contraintes peuvent paraître indépendantes quand on les examine deux à deux. Une relation entre trois d’entre elles peut pourtant changer le nombre total de solutions. Pour tenir compte de cette relation, on compte combien de choix rendent fausses toutes les clauses de chaque groupe possible. En ajoutant et en retranchant ces comptes, on retrouve exactement le nombre de choix autorisés. Le nombre de groupes à traiter croît toutefois de façon exponentielle avec le nombre de clauses ordinaires.

## Ce qui a débloqué

- **Familles** — combinatoire, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Pour chaque sous-ensemble de clauses, on traduit leur fausseté simultanée en équations affines que l’on ajoute au système de parités.
- **Sphère d’accueil** — algèbre
- **Outil** — Combiner par inclusion-exclusion les comptes des systèmes affines augmentés. — ancrage : « Une élimination de Gauss par sous-ensemble et une somme d’inclusion-exclusion donnent le compte exact en 2ᵗ calculs polynomiaux. »
- **Hypothèse qui rend l’outil applicable** — Rendre fausses les clauses d’un sous-ensemble revient à fixer des littéraux, ce qui conserve un système affine. — ancrage : « Pour chaque sous-ensemble S de clauses, imposons que toutes les clauses de S soient fausses. Cela fixe leurs littéraux et ajoute des équations affines à Hx=b. »
- **Forme d’obstacle levé** — Il fallait garder la contrainte collective que des comptes par paires peuvent perdre. — ancrage : « Les interactions par paires perdent donc une contrainte. »
- **Ce que l’outil ne donne pas** — Le nombre de clauses ordinaires peut atteindre le nombre total de clauses. Le découpage par formes communes reste une piste dont le coût global doit être établi.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Point de départ.** Prenons des équations modulo deux Hx=b et t clauses ordinaires, chacune de largeur au plus trois. Pour chaque sous-ensemble S de clauses, imposons que toutes les clauses de S soient fausses. Cela fixe leurs littéraux et ajoute des équations affines à Hx=b. Une élimination de Gauss donne le nombre N(S) de solutions du système augmenté, zéro s’il est contradictoire. L’inclusion-exclusion donne le compte exact de la formule mixte par la somme des (−1)^|S| N(S). Cela coûte 2ᵗ calculs polynomiaux. Pour 3-SAT arbitraire, t peut être le nombre total de clauses.

**Un piège mesuré.** Prenons trois mots de trois bits U, V et W, avec W=U⊕V. Demandons que chaque mot contienne au moins un 1. Chacune des trois paires de conditions accepte 49 des 64 affectations libres. Les conditions sont indépendantes deux à deux. Ensemble, elles en acceptent **42**. Il y a sept possibilités non nulles pour U puis six pour V, car V doit différer de U pour que W soit non nul. Multiplier les trois probabilités de succès prédirait 64×(7/8)³ = 343/8. Les interactions par paires perdent donc une contrainte. L’exemple est un contrôle élémentaire, sans revendication de nouveauté. [Calcul et comparaison avec l’énumération](../../../experiences/clauses_mixtes.py) · [Données complètes](../../../experiences/clauses-mixtes.json)

**Piste de recherche.** Après résolution de Hx=b, chaque littéral est une forme affine sur les paramètres libres. Deux groupes de clauses interagissent à travers les formes linéaires que leurs espaces engendrés ont en commun. Sur une fibre où ces formes communes sont fixées, les autres coordonnées linéaires des deux groupes varient indépendamment. Cela suit en complétant une base de l’intersection en une base de chaque espace. On peut donc comparer un comptage conditionné sur l’intersection à l’inclusion-exclusion et à l’énumération.

Le premier objectif serait d’obtenir une **borne de coût par famille** incluant la recherche des groupes, la taille de toutes les tables et le coût de leur combinaison. Les cas témoins doivent inclure des systèmes affines faciles à fort rang, des contraintes collectives comme le triplet ci-dessus, et des 3-CNF satisfiables et insatisfiables. Une borne pour un paramètre petit sur une famille identifiée serait déjà un résultat interprétable. Pour atteindre P = NP, il faudrait encore couvrir toute 3-CNF avec une construction et un coût polynomiaux.

## Liaisons

- prolonge : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (ajoute des contraintes non linéaires au cas facile analysé dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/17-clauses-mixtes.md`](../../../fiches/17-clauses-mixtes.md)
