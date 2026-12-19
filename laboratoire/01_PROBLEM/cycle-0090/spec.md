# CYC-0090 · Deux clauses à trois littéraux s'écrivent-elles en moins de quatre termes sommables ?

## Question

Pour les fonctions C_k définies ci-dessous et le rang R(k, m) défini ci-dessous :

1. **Deux clauses ternaires.** Déterminer R(3, 2). On sait que 2 ≤ R(3, 2) ≤ 4. Vaut-il 2, 3 ou 4 ?
2. **Trois clauses binaires.** Déterminer R(2, 3). On sait que R(2, 3) ≤ 5. Vaut-il 5, ou moins ?
3. **Version réelle.** Mêmes questions pour R_ℝ(3, 2) et R_ℝ(2, 3).
4. **Croissance.** Existe-t-il m ≥ 2 avec R(3, m) < 2^m ? Si oui, donner la meilleure constante c < 2 que l'on sait prouver avec R(3, m) ≤ c^m pour une infinité de m. Si l'on prouve R(3, 2) = 4, dire ce que la preuve donne pour m = 3.

## Objets et conventions

**Espace.** n ≥ 1 et x ∈ 𝔽₂ⁿ. Les fonctions sont à valeurs complexes.

**Terme élémentaire.** Une fonction g : 𝔽₂ⁿ → ℂ de la forme

g(x) = 1_A(x) · i^{ℓ(x)} · (−1)^{q(x)},

où A est un sous-espace affine de 𝔽₂ⁿ (éventuellement un point, éventuellement tout l'espace), ℓ est une forme 𝔽₂-linéaire dont la valeur 0 ou 1 est lue comme un entier, et q est un polynôme de degré au plus deux sur 𝔽₂. Un terme élémentaire **réel** a ℓ = 0.

**Rang.** Pour f : 𝔽₂ⁿ → ℂ, R(f) est le plus petit r tel que f = c₁g₁ + … + c_r g_r avec des g_j élémentaires et des c_j complexes. R_ℝ(f) est le même minimum avec des termes réels et des coefficients réels. On a R(f) ≤ R_ℝ(f).

**Clause.** Pour k ≥ 1, C_k : 𝔽₂ᵏ → {0, 1} vaut 0 au point 0 et 1 ailleurs. C'est l'indicatrice d'une clause de k littéraux positifs. Changer le signe d'un littéral translate la fonction, ce qui ne change pas son rang.

**Produit.** C_k^{⊗m} : 𝔽₂^{km} → {0, 1} est le produit de m copies de C_k sur m blocs disjoints de k variables : c'est l'indicatrice de m clauses sans variable commune. On pose R(k, m) = R(C_k^{⊗m}) et R_ℝ(k, m) = R_ℝ(C_k^{⊗m}).

**Faits admis.**
- C_k = 1 − δ₀, où δ₀ est l'indicatrice du point 0 : donc R(k, 1) ≤ 2 et R(k, m) ≤ 2^m. Pour k ≥ 2, C_k n'est pas élémentaire (son support a 2ᵏ − 1 points), donc R(k, 1) = 2.
- Pour k = 2, avec d = δ₀ et v = 1 − 2d = (−1)^d, qui est une phase quadratique : C₂ ⊗ C₂ = ½ − d ⊗ d + ½ v ⊗ v. Donc R(2, 2) ≤ 3. Résultat publié.
- R(2, 3) ≤ 5. Résultat publié, trouvé par recherche automatique.
- Pour k = 3, la fonction (−1)^{δ₀} est une phase de degré trois : elle n'est pas élémentaire.

**Pourquoi ce rang.** La somme d'un terme élémentaire sur les solutions d'un système d'équations de parité se calcule en temps polynomial. Une borne R(k, m) = r donne donc le nombre de solutions de « parités + t clauses de largeur k » en r^{t/m} sommes polynomiales, au lieu de 2ᵗ par inclusion-exclusion. Ce fait motive la question ; il n'est pas à redémontrer.

## Ce qui compte comme réponse

- **Une majoration** : une écriture explicite, avec ses termes et ses coefficients, vérifiable sur les 2^{km} valeurs par un programme joint.
- **Une minoration** : une démonstration, ou une recherche exhaustive certifiée. Dans ce second cas : le programme, l'ensemble des termes énumérés, les symétries employées pour réduire et la preuve qu'elles ne perdent aucun cas.
- **Une réponse partielle utile** : la version réelle seule ; ou la version restreinte aux écritures invariantes par l'échange des deux blocs, à condition de nommer la restriction.
- **Ce qui ne compte pas** : l'échec d'une recherche aléatoire ou d'une optimisation numérique n'est pas une minoration.

## Exemple d'échec qui motive la question

Pour k = 2, l'identité à trois termes existe parce que 1, d et (−1)^d sont tous trois élémentaires. Pour k = 3, le troisième ne l'est plus : la même identité donne un terme de phase cubique, dont la somme sur un système de parités est difficile. On ne sait pas si une autre écriture à trois termes existe.
