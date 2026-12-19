# CYC-0082 · Cas nº 16 : les symétries vérifient-elles les hypothèses du lemme de préservation de l'influence de Banakh et Michno ?

## Question

Le blocage « point d'appui qui grandit » (`fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`) montre que le critère de dureté d'Austrin, Håstad et Martinsson (théorème 2.15, affectation fixante de taille bornée) ne s'applique pas tel quel au cas nº 16. La plus petite affectation fixante vaut 3, 3, 4, 4, 5 aux arités 5 à 9 : les symétries se comportent comme des votes. Une autre voie existe dans la littérature. Le cas ordonné avait été classé par une preuve combinatoire qui dépend de la monotonie (Brakensiek, Guruswami et Sandeep, lemme 4.4). Banakh et Michno (arXiv 2604.22742, 2026) l'ont reprouvé par l'analyse de Fourier : leur lemme 3.6 vaut pour toute fonction booléenne, sous une loi « raisonnable », si l'influence totale est assez petite. Avec leur théorème 3.4, il donne la dureté sous la conjecture « Rich 2-to-1 ». Ce cycle demande si les symétries du cas nº 16 vérifient ces hypothèses. C'est l'application directe du schéma de la preuve de Riemann : une preuve liée à un cadre restreint, reprise par une preuve transportable (`laboratoire/02_LITERATURE/schema-transportable/GRILLE.md`, ligne « Point d'appui »).

## Modèle et conventions

- **Le couple.** A = {00111, 01011, 01100, 01101, 10001, 10010} ⊆ {0,1}⁵ ; B = OU₅ = {0,1}⁵ ∖ {00000}.
- **Symétrie (polymorphisme) d'arité n.** Une fonction f : {0,1}ⁿ → {0,1} telle que, pour toute matrice 5 × n dont chaque colonne est dans A, le mot de longueur 5 obtenu en appliquant f à chaque ligne est dans B.
- **Pliée** : f(¬x) = ¬f(x). **Idempotente** : f(0…0) = 0 et f(1…1) = 1. Le cycle ne considère que les symétries pliées et idempotentes, comme le carnet.
- **Programmes existants** : `laboratoire/07_EXPERIMENTS/promesses/cas16.py` (codage des contraintes) et `cas16_sat.py` (appel à CaDiCaL ou Kissat), relevé `cas16-resultats.txt`. Les solveurs `cadical` et `kissat` sont installés.
- **Influences.** Influence de la coordonnée i sous une loi produit μ_p (biais p) : probabilité que changer xᵢ change f. Influence de Shapley : moyenne des influences biaisées sur p ∈ [0,1] (formule d'Owen). Influence totale : somme sur i. Tout énoncé de Banakh et Michno doit être ramené à ces conventions, en disant laquelle la source emploie, y compris la normalisation exacte de l'hypothèse « influence totale au plus γ·2n » rapportée par le jet du 2 décembre.
- **Mineur 2-à-1 aléatoire** : tel que le définissent Banakh et Michno. Le reprendre exactement de la source.

## Résultats attendus

- **R1 · Antériorité et énoncés exacts.** Le lemme 3.6, le théorème 3.4, la définition d'une famille de lois « raisonnable », la condition 2-à-1 aléatoire et la conjecture « Rich 2-to-1 », recopiés fidèlement avec leurs numéros. Puis leur traduction dans le modèle ci-dessus. Dire aussi si la prépublication de Brakensiek, Guruswami, Kozik et Ren (26 novembre 2026, dichotomie annoncée pour le cas unate sans conjecture) ou un autre résultat classe déjà le cas nº 16, ou s'applique à une partie de ses symétries.
- **R2 · Recompte indépendant.** Avec un programme écrit pour ce cycle, sans réutiliser les scripts `maj16.py`, `alt16.py`, `unate16.py` du jet : le nombre de symétries pliées et idempotentes aux arités 3, 4 et 5, le nombre de symétries unates, et l'arité à partir de laquelle la majorité cesse d'être une symétrie. Le jet annonce 7, 56 et 1 046 symétries ; 7, 52 et 851 unates ; la majorité perdue à l'arité 9. Confirmer ou infirmer.
- **R3 · Mesures.** Aux arités 5 à 9 (énumération complète là où elle est faisable, témoins tirés par SAT au-delà, en disant comment), mesurer pour chaque symétrie : l'influence totale et l'influence maximale sous la loi uniforme, sous des lois biaisées et sous la loi de Shapley ; le nombre de coordonnées d'influence au moins δ pour quelques δ fixés ; la préservation de l'influence sous des mineurs 2-à-1 aléatoires. Rendre les minima et les maxima par arité, et les témoins extrêmes.
- **R4 · Énoncé pour le carnet.** Soit une preuve, à toute arité, qu'une des hypothèses de Banakh et Michno tient pour toutes les symétries du cas nº 16 (influence totale bornée, influence maximale minorée, nombre borné de coordonnées influentes), soit une famille explicite de symétries qui met une hypothèse en défaut à toute arité. À défaut, l'énoncé le plus fort démontré, avec sa portée.
- **R5 · Portée.** Ce qu'un résultat positif donne (dureté conditionnelle à « Rich 2-to-1 », par le théorème 3.4), ce qu'un résultat négatif exclut (cette méthode seulement, pas la dureté), et ce que le cycle dit du blocage « point d'appui qui grandit ». Rapport aux barrières : le résultat visé est une dureté conditionnelle d'un problème à promesse, pas une borne inférieure inconditionnelle ; dire ce que disent les sources, sans inférence.
- **R6 · Expérience.** Un programme exécutable, bibliothèque standard plus les solveurs installés, qui reproduit R2 et R3 et contrôle chaque témoin SAT par un recalcul indépendant des contraintes.

## Exemples limites à traiter

- La majorité d'arité 3 et d'arité 5 : ses influences sous la loi uniforme et sous la loi de Shapley.
- Une symétrie non unate d'arité 5 : sur quelles coordonnées la monotonie échoue-t-elle ?
- Une symétrie qui atteint la plus petite affectation fixante ⌈n/2⌉ : son influence maximale.
- Le cas d'une coordonnée fictive (sans influence) : la symétrie reste-t-elle admissible pour le lemme ?

## Hors périmètre

Toute conclusion sur P contre NP. Un résultat positif donne au mieux une dureté sous une conjecture. Un résultat négatif ne classe pas le cas nº 16 comme facile.

## Réussite

Niveau 3 visé : un énoncé démontré ou déduit d'un théorème publié, critiqué et audité, avec une expérience exécutable. Si la littérature classe déjà le cas, le cycle le dit et se limite à la traduction, au contrôle des hypothèses et à l'expérience.

## Transformation déclarée

Familles : spectral, probabilités. Sphère de départ : complexité et algorithmes (minion des symétries d'un problème à promesse). Sphère d'accueil : analyse (Fourier sur le cube, influences biaisées et de Shapley). Outil : lemme 3.6 et théorème 3.4 de Banakh et Michno. Source du choix : `laboratoire/02_LITERATURE/schema-transportable/jets/08-point-d-appui.md`, proposition D1.
