# CYC-0090 · Carte des obligations

Direction, 7 décembre 2026. Transmise à l'explorateur B avec l'énoncé. Chaque lemme porte sa dépendance, sa difficulté et le test qui pourrait le réfuter. Notations de l'énoncé : terme élémentaire g = 1_A · i^ℓ · (−1)^q sur 𝔽₂ⁿ ; C_k = 1 − δ₀ ; R(k, m) et R_ℝ(k, m).

## Ce que le carnet savait déjà et qui touche les obligations

- **Fiche de cadrage** ([blocage de la route des blocs](../../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md)) : pour deux clauses binaires, trois termes suffisent, par l'identité C₂ ⊗ C₂ = ½ − d ⊗ d + ½ v ⊗ v avec v = (−1)^d ; résultat publié. Pour trois clauses binaires, cinq termes, publié.
- **Sondage du lead, non audité** (`laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/sondage.py`) : avec des indicatrices de sous-espaces affines seules (ni phase ni signe dans le terme, coefficients rationnels libres), C₂ ⊗ C₂ exige quatre termes : aucune écriture à trois termes parmi les 307 sous-espaces affines de 𝔽₂⁴. Le gain de la largeur deux vient donc de la phase quadratique.
- **Sondage du lead, non audité** (`paires.py`, même dossier) : l'identité de paire, contrôlée sur 600 instances, et un programme exact pour la somme d'une phase quadratique.
- **Fiche 17** : l'inclusion-exclusion écrit t clauses en 2ᵗ termes affines ; c'est la majoration R(k, m) ≤ 2^m.
- **Fiche 16** : rang de coupure d'un système de parités ; sans emploi direct ici, mais même vocabulaire d'aplatissement.

## Lemmes

| Nº | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L0 | **Identification.** Les termes élémentaires de l'énoncé sont exactement, à un scalaire près, les états stabilisateurs. En particulier il y en a 6 pour n = 1 et 60 pour n = 2, à un scalaire près. | — | faible | Énumérer les termes pour n = 1, 2, 3 et comparer aux effectifs 6, 60, 1 080. |
| L1 | **Invariance.** R et R_ℝ sont invariants par les bijections affines de 𝔽₂ⁿ et par la multiplication par un terme élémentaire de support plein. Le stabilisateur de C₃^{⊗2} contient GL(3, 2) × GL(3, 2) et l'échange des deux blocs (ordre 56 448) ; celui de C₂^{⊗3} contient GL(2, 2)³ et les permutations des blocs (ordre 1 296). | L0 | faible | Appliquer un élément du groupe à une écriture connue et revérifier ses valeurs. |
| L2 | **Bornes de départ.** 2 ≤ R(3, 2) ≤ 4 et 2 ≤ R(2, 3) ≤ 5. | énoncé | faible | — |
| L3 | **Pas deux termes.** R(3, 2) ≥ 3 : C₃^{⊗2} n'est pas la somme de deux termes élémentaires. De même R(2, 3) ≥ 3. | L0 | moyenne | Chercher une écriture à deux termes : le support (49 points sur 64, resp. 27 sur 64) doit être couvert par deux sous-espaces affines avec des valeurs de module constant sur chaque morceau. |
| L4 | **Restriction.** Restreindre une écriture de f à un sous-espace affine B donne une écriture de f restreinte à B avec au plus autant de termes. Donc R(k, m) ≥ R(k′, m′) pour k′ ≤ k et m′ ≤ m, et en particulier R(3, 2) ≥ R(2, 2). | L0 | faible | Vérifier sur l'identité de paire restreinte à une droite par bloc. |
| L5 | **Valeur de R(2, 2).** R(2, 2) = 3 : la majoration est l'identité publiée ; il reste à exclure deux termes. | L3 | moyenne | Recherche exhaustive sur quatre qubits (36 720 états stabilisateurs). |
| L6 | **Cible principale.** R(3, 2) vaut 3 ou 4. Majoration : une écriture explicite à trois termes. Minoration : exclure toute écriture à trois termes parmi les états stabilisateurs de six qubits, à symétrie près. | L1, L3, L4 | élevée | Toute écriture candidate se vérifie sur 64 valeurs. Pour la minoration : un programme d'énumération dont la réduction par symétrie est prouvée, rejoué par un autre intervenant. |
| L7 | **Trois clauses binaires.** R(2, 3) vaut 3, 4 ou 5. Même espace 𝔽₂⁶ que L6. | L1, L3 | élevée | Comme L6. |
| L8 | **Versions réelles.** R_ℝ(3, 2) et R_ℝ(2, 3) : mêmes questions avec ℓ = 0 et coefficients réels. Espace de recherche plus petit. | L0 | moyenne | Énumération des termes réels sur six variables. |
| L9 | **Croissance.** Si R(3, 2) = 3, alors R(3, m) ≤ 3^⌊m/2⌋ · 2^(m mod 2). Si R(3, 2) = 4, dire si la preuve donne R(3, 3) = 8 ou laisse 5, 6 ou 7 possibles. | L6 | moyenne | Chercher une écriture de trois clauses ternaires (neuf variables) en moins de huit termes. |

## Obligations de forme

- **Rang exact, pas approché.** Une écriture approchée ne compte pas ; les coefficients sont exacts (rationnels, ou dans ℚ[i, √2] si une normalisation l'impose).
- **Phases.** Ne pas oublier les termes à phase i^ℓ : une minoration qui ne parcourt que les termes réels ne borne que R_ℝ.
- **Certificat d'une minoration.** Donner le nombre de termes énumérés, le nombre d'orbites, le critère de rejet et le temps de calcul ; l'échec d'une recherche aléatoire n'est pas une minoration.
- **Lien au comptage (admis par l'énoncé).** La somme d'un terme élémentaire sur un sous-espace affine se calcule en temps polynomial.

## Ordre conseillé

L0 et L1 d'abord (ils fixent l'espace de recherche), puis L3 et L5 (petits cas qui éprouvent le programme sur une réponse connue), puis L6 et L7, enfin L8 et L9.
