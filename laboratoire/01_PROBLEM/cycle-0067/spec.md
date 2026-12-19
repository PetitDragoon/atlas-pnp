# CYC-0067 · La borne de transfert peut-elle valoir à toute longueur ?

## Acquis repris

**Théorème de transfert (C-427).** Il existe W ∈ E^NP et des entiers d, K ≥ 1 tels que, pour toute fonction T et tout solveur déterministe exact décidant en au plus T(v) pas toute 3-CNF à v variables déclarées et au plus 5v clauses, on ait C_W(dn) > B(n) pour une infinité de n, avec B(n) = ⌊U_T(n)/K⌋ et U_T(n) = max {0} ∪ {1 ≤ v ≤ 2^n : T(v) ≤ 2^n}.

**Construction.** Une source L ∈ NTIME(2^O(n)) \ NTIME(2^(6n)) sur machines multirubans ; τ_x est le premier tableau acceptant de x, nul si x ∉ L ; W(x, j, z) = τ_x(j) ⊕ parité(z) avec |z| = 2n, et W = 0 aux longueurs non multiples de d. Si W avait un circuit d’au plus B(n) portes à toute longueur dn assez grande, une machine non déterministe déciderait L en temps O(2^(6n)) : elle devine le circuit et fait vérifier par le solveur, en 2^n pas, qu’il ne décrit aucune faute.

**Séparation utilisée.** Elle est redémontrée par diagonalisation retardée : sur les entrées y = w0^r où w code une machine M et m = |w|, on simule M(y0) tant que |y| < 2^(9m), et on inverse M(w) à la longueur 2^(9m).

**Limite connue (C-429).** La séparation seule ne donne pas la borne à toute longueur : pour une source admissible vide aux longueurs impaires, W vaut la parité de 2n bits à ces longueurs et C_W(dn) = 2n − 1 exactement.

**Seuil de non-trivialité.** L’énoncé est sans contenu tant que B(n) < 2n − 1.

## Modèle et conventions

Ceux de CYC-0062 : circuits à portes binaires arbitraires, taille hors entrées ; 3-CNF à v variables et au plus 5v clauses ; machines multirubans ; hypothèse H(T) d’un solveur déterministe exact de temps T au pire cas. « Longueur difficile » : un n tel que C_W(dn) > B(n). On ne considère que les longueurs multiples de d.

## Question

Sous H(T), peut-on garantir des longueurs difficiles plus denses que « une infinité » : toutes les longueurs assez grandes, ou au moins une dans tout intervalle [N, g(N)] pour une fonction g explicite ? Pour quel langage, dans quelle classe, et avec quelle perte sur la borne ?

## Résultats attendus

- **R1 · Écart de la construction actuelle.** Donner une fonction g explicite telle que, pour le W de C-427 ou une variante immédiate, tout intervalle [N, g(N)] contient une longueur difficile dès que N est assez grand ; ou montrer qu’aucune g ne se déduit de la preuve. Dire de quoi g dépend (machine source, solveur, constantes).
- **R2 · Réduire l’écart.** Chercher une source ou une construction donnant un écart g polynomial, ou linéaire. Pour chaque proposition : théorème, obstacle démontré, ou étape ouverte avec l’hypothèse exacte qui manque.
- **R3 · Toute longueur.** Énoncer la propriété de la source qui suffirait à une borne à toute longueur assez grande, dire si une hiérarchie de temps la fournit, et sinon si elle est un problème ouvert connu. Examiner aussi une voie sans source difficile, où le langage diagonalise directement contre les petits circuits à chaque longueur.
- **R4 · Sens de chaque maillon.** « Suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- La source vide aux longueurs impaires de C-429.
- Une source unaire.
- Un solveur garanti seulement à une infinité de tailles.
- Le cas T polynomial, où P = NP : que sait-on alors de la borne à toute longueur pour E ?

## Hors périmètre

La validité du solveur annoncé, la classe du langage (traitée par CYC-0066) et toute conclusion sur P contre NP.

## Réussite

Niveau 3 visé : une fonction d’écart g démontrée et relue pour au moins une construction, et pour « toute longueur » un verdict par voie examinée (théorème, obstacle, ou réduction à une hypothèse nommée). Aucune cible Lean dans ce cycle.
