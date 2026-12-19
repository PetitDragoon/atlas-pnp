# CYC-0062 · Du temps d’un solveur 3-SAT à une borne de circuits pour E^NP

## Question

Le corollaire 1.4 du manuscrit *The Exponential Time Hypothesis is False* (OpenAI, révision du 25 octobre 2026) tire d’un solveur 3-SAT sous-exponentiel un langage W de E^NP tel que C_W(t) > c·t·√(log t) pour une infinité de longueurs t. Ce cycle demande la forme générale de ce transfert : pour un solveur de temps T quelconque, quelle borne de circuits obtient-on, sous quelles conditions sur T, et quel maillon de l’argument limite la borne, la classe du langage et l’ensemble des longueurs ?

## Modèle et conventions

- **Circuits.** DAG de portes booléennes à deux entrées au plus, toutes fonctions binaires permises, sorties réutilisables librement. La taille compte les portes hors entrées. C_L(t) est la taille minimale d’un circuit décidant L sur toutes les entrées de longueur t.
- **Formules.** 3-CNF à V variables déclarées et au plus 5V clauses de largeur au plus trois.
- **Machines.** Machines de Turing multirubans. E^NP : temps déterministe 2^O(t) avec oracle NP. NTIME(f) : temps non déterministe f.
- **Longueurs.** « Pour une infinité de t » et « pour tout t assez grand » sont deux garanties distinctes ; chaque énoncé dit laquelle il donne.

## Hypothèse paramétrée H(T)

Il existe une machine déterministe multirubans qui décide la satisfaisabilité de toute 3-CNF à V variables déclarées et au plus 5V clauses en temps au plus T(V). T est une fonction de V seul, à valeurs entières, non décroissante. Le cycle précise les conditions de régularité supplémentaires dont la preuve a besoin (calculabilité, croissance, espace).

**Cas de référence.** T(V) = V^b·2^(A·V/√(log₂ V)) pour des constantes A, b > 0. C’est ce que le manuscrit déduit de son théorème 1.1 à densité bornée. Ce cycle ne vérifie pas ce théorème : il est pris comme hypothèse.

## Cible

Déterminer une fonction explicite S_T et les conditions sur T telles que H(T) entraîne : il existe un langage W ∈ E^NP et un entier d ≥ 1 avec C_W(d·n) > S_T(n) pour une infinité de n. Le cas de référence doit redonner S_T(n) de l’ordre de n·√(log n).

## Résultats attendus

- **R1 · Théorème général.** Énoncé complet avec quantificateurs, définition de S_T, conditions sur T et constantes dont dépend la conclusion.
- **R2 · Table.** Valeur de S_T, à constante près, pour T(V) = 2^(A·V/√(log V)), 2^(V/log V), 2^(V^δ) avec 0 < δ < 1, 2^((log V)^k) et V^k.
- **R3 · Sens de chaque maillon.** Pour chaque étape de la preuve, dire si elle est suffisante pour l’étape suivante, quelle hypothèse elle consomme, et ce qui se perd (facteur constant, polynomial, classe, longueurs).
- **R4 · Goulots.** Pour chacune des trois limites suivantes, soit une preuve que la méthode ne peut pas faire mieux, soit une voie précise pour la lever, soit l’étape ouverte :
  - le langage est dans E^NP et non dans une classe plus petite ;
  - la borne vaut pour une infinité de longueurs et non pour toute longueur assez grande ;
  - le transfert exige un solveur à densité bornée (au plus 5V clauses).
- **R5 · Contrôle aux extrêmes.** Vérifier que le théorème ne donne rien d’absurde pour T(V) = 2^V, et qu’il est compatible avec ce qu’on sait des conséquences de P = NP pour T polynomial.

## Exemples limites à traiter

- T(V) = 2^V : aucune information, la borne ne doit pas dépasser le trivial.
- T dont l’exposant varie vite, de sorte que le gain à V variables et le gain à n variables ne sont pas comparables.
- Solveur valable seulement pour une infinité de V, ou seulement en moyenne.

## Hors périmètre

La validité du théorème 1.1 du manuscrit, la chaîne Gap-MCSP, et toute conclusion sur P contre NP : un langage de E^NP n’est pas un langage de NP, et ce cycle ne prétend pas combler cet écart.

## Réussite

Niveau 3 visé : théorème R1 démontré et relu, table R2 recalculée par une expérience exécutable, et pour R4 un verdict par goulot. Aucune cible Lean dans ce cycle.
