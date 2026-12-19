# Définitions de travail

| Terme | Convention du laboratoire |
|---|---|
| Langage et encodage | Un langage est un ensemble de mots sur un alphabet fini. La longueur L d’une entrée désigne le nombre de bits effectivement lus dans son encodage. Le nombre de variables n et le nombre de clauses m sont reportés séparément. |
| P | Une seule machine déterministe décide l’appartenance sur toutes les entrées en un temps borné au pire cas par un polynôme en L. |
| NP | Il existe un vérificateur déterministe polynomial et un polynôme q tels que x appartient au langage exactement quand il existe un témoin y de longueur ≤ q(∣x∣) accepté avec x. |
| Non-uniformité | Une famille de circuits dispose d’un circuit pour chaque longueur d’entrée. P/poly exige une taille polynomiale et autorise le choix de ces circuits sans algorithme uniforme de construction. |
| 3-CNF | Conjonction de clauses comportant au plus trois littéraux. SAT demande s’il existe une affectation qui satisfait la formule. Un compteur exact renvoie un entier dont la positivité donne la réponse à SAT. |
| Parité ou XOR | Somme de bits modulo deux. Un système Hx=b sur le corps à deux éléments possède zéro solution s’il est incompatible et 2 à la puissance n−rang(H) solutions sinon. |
| Formule mixte | Conjonction d’un système de parités et de clauses ordinaires. Pour compter, on fixe l’ensemble des variables, y compris les libres. Rendre une entrée équivalente pour la décision peut changer le comptage en ajoutant plusieurs témoins auxiliaires. |
| Graphe d’incidence | Un sommet par variable et un par contrainte, reliés par les occurrences. La largeur d’arbre est le minimum de la taille maximale d’un sac moins un parmi les décompositions valides. Quand la décomposition est fournie, on compte séparément le coût qu’aurait exigé sa recherche. |

[Définitions officielles de P et NP](https://www.claymath.org/library/monographs/MPPc.pdf) · [Exemples sur les auxiliaires](../../fiches/15-controles-representation.md) · [Comptage sur décomposition d’incidence](https://ijcai.org/proceedings/2024/367)

## Comparer deux représentations

Après élimination de Gauss, chaque littéral dépend de paramètres libres au moyen d’une forme affine. Pour un groupe de clauses, on peut prendre le sous-espace engendré par les parties linéaires de ces formes. L’intersection des sous-espaces de deux groupes définit des formes à fixer en commun. Sa dimension est à distinguer du **rang de la matrice de vérité** d’une coupure des variables. Cette dernière a une ligne et une colonne par affectation de chaque côté. Dans les frais d’une méthode à base de tables figurent aussi leurs tailles maximales et le coût pour les produire. [Identité de rang](../../fiches/16-coupures-affines.md) · [Comptage conditionnel](../../fiches/17-clauses-mixtes.md)
