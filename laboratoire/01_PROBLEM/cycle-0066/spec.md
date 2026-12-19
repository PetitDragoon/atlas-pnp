# CYC-0066 · Choisir le témoin sans oracle : quelle classe sous E^NP ?

## Acquis repris de CYC-0062

**Théorème de transfert, version 2 (C-427).** Il existe un langage W ∈ E^NP et des entiers d, K ≥ 1 tels que, pour toute fonction T et tout solveur déterministe exact décidant en au plus T(v) pas toute 3-CNF à v variables déclarées et au plus 5v clauses, on ait C_W(dn) > ⌊U_T(n)/K⌋ pour une infinité de n, avec U_T(n) = max {0} ∪ {1 ≤ v ≤ 2^n : T(v) ≤ 2^n}.

**Construction.** Une source L ∈ NTIME(2^O(n)) \ NTIME(2^(6n)) sur machines multirubans. Pour |x| = n, τ_x est le premier tableau de calcul acceptant de x dans l’ordre lexicographique, nul si x ∉ L. W(x, j, z) = τ_x(j) ⊕ parité(z), avec |z| = 2n. Si W avait de petits circuits à toute longueur assez grande, une machine non déterministe devinerait un tel circuit et ferait vérifier par le solveur, en temps 2^n, qu’il ne décrit aucune faute ; elle déciderait L en temps O(2^(6n)).

**Où intervient l’oracle.** Uniquement dans le choix de τ_x : la recherche de préfixe demande 2^O(n) requêtes NP adaptatives. Tout tableau acceptant cohérent, le même à chaque appel, suffirait.

**Réserves de l’audit à intégrer.** Le champ de parité impose déjà 2n − 1 portes : l’énoncé est sans contenu tant que ⌊U_T(n)/K⌋ < 2n − 1. Pour T = 2^(cV), il faut c < 1/(2K).

## Modèle et conventions

Celles de CYC-0062 : circuits à portes binaires arbitraires, taille hors entrées, C_L(t) taille minimale à longueur t ; 3-CNF à v variables et au plus 5v clauses ; machines multirubans ; hypothèse H(T) d’un solveur déterministe exact de temps T au pire cas. E = DTIME(2^O(n)), NE = NTIME(2^O(n)), E^NP avec requêtes adaptatives, E^NP_∥ avec requêtes non adaptatives.

## Question

Pour quelles classes 𝒞 strictement plus petites que E^NP existe-t-il un langage W′ ∈ 𝒞 vérifiant une borne de transfert de la même forme, et que perd-on sur la borne ? Lorsque la descente échoue, quelle hypothèse exacte manque ?

## Résultats attendus

- **R0 · Énoncé consolidé.** Reformuler en une seule pièce l’énoncé de C-427 avec son seuil de non-trivialité, sans le redémontrer.
- **R1 · Classe E.** Soit un théorème de transfert pour un langage de E, soit l’énoncé exact de l’hypothèse qui manque, avec les deux sens : cette hypothèse suffit-elle, et un transfert pour E l’entraînerait-il ? Dire si cette hypothèse est un problème ouvert connu.
- **R2 · Classes intermédiaires.** Pour NE ∩ coNE, NE, E^NP_∥ et E^NP à nombre de requêtes borné : théorème avec sa borne, obstacle démontré, ou étape ouverte.
- **R3 · Témoins faciles.** Si un lemme de témoins faciles permet de quitter le choix canonique, donner l’énoncé utilisé, sa source à contrôler, et la perte qu’il impose sur la borne dans chaque régime de la table de CYC-0062 : n·√(log n), n·log n, n^(1/δ), 2^(n^(1/k)), 2^(n/k).
- **R4 · Sens de chaque maillon.** Pour chaque implication : « suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- Source déterministe : le tableau est unique, aucun choix n’est à faire. Que devient la séparation requise ?
- Source à témoin unique (calcul non déterministe non ambigu).
- Solveur polynomial : P = NP, donc E^NP = E ; le théorème pour E doit redonner ce cas.
- Cas du manuscrit, borne n·√(log n) : une perte polynomiale sur la taille la détruit-elle ?

## Hors périmètre

La validité du solveur annoncé, la borne à toute longueur (autre goulot), et toute conclusion sur P contre NP : même E reste très au-dessus de NP.

## Réussite

Niveau 3 visé : pour chaque classe de R1 et R2, un verdict démontré et relu (théorème, obstacle, ou réduction à une hypothèse nommée). Aucune cible Lean dans ce cycle.
