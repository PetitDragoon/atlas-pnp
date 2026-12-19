# Dépendances pour le comptage de clauses et de parités

La cible intermédiaire est une famille de formules pour laquelle un algorithme exploite les dépendances linéaires à un coût prouvé. Le laboratoire dispose déjà d’un compteur de référence, d’un contre-exemple à une factorisation naïve et d’une borne publiée de comparaison.

| Étape | Dépend de | Ce qui est acquis ou reste à démontrer |
|---|---|---|
| Référence exacte | Entrée entièrement spécifiée | **Acquis.** Pour t clauses, appliquer l’inclusion-exclusion sur leurs violations demande 2ᵗ résolutions de systèmes affines. Sur des petites entrées, l’énumération directe fournit une seconde référence. [Identité et données](../../fiches/17-clauses-mixtes.md) |
| Réunion de deux groupes | Système compatible, paramètres libres et bases des formes | **Argument élémentaire disponible.** Après fixation d’une base de l’intersection des deux espaces de formes, les coordonnées complémentaires des deux groupes sont indépendantes sous la loi uniforme. Pour compter, garder la multiplicité des paramètres libres. [Justification](../../fiches/17-clauses-mixtes.md) |
| Récurrence sur un arbre | Réunion de deux groupes | **À démontrer pour le découpage choisi.** Spécifier pour chaque sous-arbre les informations transmises au reste de la formule. Montrer que les combinaisons préservent les comptes, y compris les zéros et les variables libres. Le triplet U,V,U⊕V teste la perte d’une dépendance collective. |
| Famille candidate | Récurrence et règle de découpage | **À construire.** Donner un générateur de taille variable et des clauses non linéaires. Prouver une borne sur chaque table, identifier le temps pour choisir l’arbre et payer les calculs sur les entiers de comptage. |
| Comparaison | Famille et borne de coût total | **Référence publiée.** Le corollaire 25 donne un algorithme paramétré par la largeur d’incidence quand la décomposition est fournie. Évaluer aussi le prétraitement affine suivi d’une décomposition classique. Une borne supérieure coûteuse d’un concurrent ne prouve pas qu’il doive effectivement la payer. [Corollaire 25](https://ijcai.org/proceedings/2024/367) |
| Couverture des instances arbitraires | Algorithme uniforme et borne polynomiale sur toutes les 3-CNF | **Question du millénaire ouverte.** Une garantie sur une famille apporte un résultat structurel. Le passage à toutes les entrées demande un nouvel argument. [Énoncé exact](PROBLEM_SPEC.md) |

## Comment décider de poursuivre

Fixer avant les essais la famille candidate, l’encodage et la quantité à comparer. Une divergence avec l’énumération impose de corriger la récurrence. Une table intermédiaire exponentielle sur une famille écarte la borne polynomiale annoncée pour cette construction. Une comparaison favorable à taille finie motive une preuve asymptotique. [Tentatives déjà éprouvées](../02_LITERATURE/PREVIOUS_ATTEMPTS.md) · [Travaux antérieurs sur la compilation](../../fiches/19-comptage-structure.md)
