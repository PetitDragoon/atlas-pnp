# Preuve Lean de Riemann (Alpöge et Claude) : le plan du navire, lu dans l'édition lisible

Lecture du 3 décembre 2026 de l'édition lisible `grh/` du dépôt `lsernau/grh-lean` (commit 72fead10, 25 novembre 2026, Apache 2.0, une seule révision), clonée en lecture seule dans `bibliotheque/.externes/grh-lean/`. Rien n'a été compilé ni exécuté ; les chiffres viennent de la lecture des fichiers et d'un script qui compte lignes et imports. Les noms Lean omettent le préfixe `New.` quand le guide du dépôt le fait.

## Questions et réponses

**Existe-t-il un texte lisible de la preuve de l'hypothèse de Riemann de novembre 2026 ?** Oui. Le dépôt `lsernau/grh-lean` (Sernau 2026) en donne une réécriture d'environ 300 000 lignes de code commentées, avec un guide de lecture, un index des résultats et une liste de références. Ce n'est pas un article : le dépôt dit qu'aucun mathématicien ne l'a lue en entier, et seules des machines l'ont contrôlée.

**Le code confirme-t-il que la multiplicité de Stepanov vient d'une chaîne de relèvements thêta ?** Oui, avec une précision que l'annonce ne donnait pas. Une chaîne de m relèvements thêta entre groupes unitaires définis demande à chaque nombre premier m fois la divisibilité d'un seul relèvement, et l'erreur finale est divisée par m, avec m entre √x et 2√x. La « dérivée » qui manque sur les entiers est fabriquée ailleurs : ce sont les coefficients de Taylor de fonctions thêta de courbes elliptiques à multiplication complexe, dont la divisibilité par un premier inerte compte les nombres premiers.

**Comment passe-t-on de cette construction aux zéros ?** Par une borne d'un seul côté. L'inégalité principale (`star_inequality`) borne par le haut un reste de somme pondérée de nombres premiers. Une borne en x^(−1/2+ε) de ce reste, d'un seul côté, interdit tout zéro des fonctions L de Dirichlet à droite de la droite critique, par le lemme de Landau sur les intégrales de Dirichlet de signe constant. L'équation fonctionnelle fait le reste.

## En mots simples

On veut montrer qu'une certaine somme de nombres premiers ne dépasse jamais sa valeur attendue de plus d'une racine carrée. Le navire tient en trois ponts. Sur le premier, on fabrique un très gros objet arithmétique, une famille de formes automorphes sur des groupes unitaires, construite par m passages successifs d'un groupe à un plus grand. Sur le deuxième, on mesure cet objet de deux façons : sa taille, comme on mesure un nombre réel, et sa divisibilité par chaque nombre premier, comme on mesure un entier. Chaque passage ajoute une part de divisibilité exactement réglée par les nombres premiers ; c'est l'imitation des zéros multiples de Stepanov. Sur le troisième pont, une règle qui vaut pour tout nombre algébrique non nul s'applique : un tel nombre ne peut pas être à la fois petit partout et très divisible partout (formule du produit). Les deux mesures se compensent exactement, sauf le reste de la somme de nombres premiers, multiplié par m. Comme m vaut environ √x, le reste est d'ordre 1/√x. Il ne reste qu'à traduire cette borne en absence de zéros.

## 1. L'architecture

### Les étapes dans l'ordre de l'argument

Le guide (`GUIDE.md`, l. 9 à 30) et `CONTENTS.md` rangent `src/New` dans l'ordre de l'argument. Lu à rebours depuis les cinq énoncés :

| Étape | Dossier | Fichier et nom Lean qui font foi | En mots simples |
|---|---|---|---|
| 0. Énoncés | `src/` | `Statements.lean` (définitions `RiemannZetaZerosOnLine`, `DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine`) ; `Main.lean` : `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` | `Statements.lean` n'importe que Mathlib. Les cinq théorèmes découlent tous de `New.grh`. |
| 1. De la demi-droite à la droite critique | `New/Main` | `zeros_on_line`, `zeta_zeros_on_line` | Symétrie s ↦ 1 − s des zéros par l'équation fonctionnelle de Mathlib. |
| 2. Théorème en demi-plan | `New/Reduction/OneSidedBound` | `grh` (l. 239) | Aucune fonction L de Dirichlet ne s'annule pour Re s > 1/2 (pôle exclu). Appliqué au module q₀ = 18480·q et à d₀ = q₀/2 − 1. |
| 3. Critère unilatéral | `New/Reduction/Zeros/Criterion` | `LFunction_ne_zero_of_primeRemainder_le` (l. 37) | Une borne supérieure R_q(x) ≤ x^(β−1), pour tous les premiers d d'une classe, exclut les zéros dans Re s > β. |
| 4. Borne unilatérale | `New/Reduction/OneSidedBound` | `Data.primeRemainder_le` (l. 33), `eventually_primeRemainder_natCast_le` (l. 125), `eventually_primeRemainder_le_rpow` (l. 200) | R_{q₀}(x) ≤ φ(q₀)·log⁶ b / m plus deux termes au second seuil x₁, donc ≤ C·x^(−1/2+6ε). |
| 5. Inégalité principale | `New/Reduction/MainInequality` | `star_inequality` (l. 87) : `D.m * D.totalRemainder ≤ D.f * D.a * D.logB ^ 5` | Le montant principal s'annule entre borne haute (A, B) et borne basse (C) ; il reste m fois le reste. |
| 6. Théorème A | `New/Reduction/ShortAndEnough` | `span_short_integralRamified_eq_top` (l. 254), `indexLe_normalizedPoincare` (l. 373) | Des formes sources entières dont les relèvements sont courts engendrent tout ; leur indice est petit. |
| 7. Théorème B | `New/Reduction/ShortAndEnough`, `New/Spanning` | `enough_forms` (l. 448) ; `isSpread_of_second_moment`, `IsSpread.exists_few_le_finrank_iSup_range` (`Spanning/SecondMoment/FewTranslates`, l. 320 et 479) | Peu de translatés de la série de Poincaré engendrent presque toutes les formes cibles (moment second). |
| 8. Théorème C | `New/Determinant/Twist/LongForms` | `integral_forms_long` (l. 214), avec `TwistedLattice.covolume_add_index_nonneg` (`Reduction/Lattices/TwistedLattice`, l. 477) | Des formes entières indépendantes ne peuvent pas être toutes courtes : covolume + 2 × indice ≥ dim × montant principal, aux erreurs près. |
| 9. Divisibilité des dérivées | `New/Derivatives` | `exists_negLogTheta_frobenius_congruence` (`FormalGroup/FrobeniusCongruence`, l. 257), `norm_jet_minorProd_le_of_hasNormalForm` (`Divisibility/Count`, l. 707), `leastValLE_twelve` (`Sharpness/Cases`, l. 672) | Les coefficients de Taylor des fonctions thêta à multiplication complexe sont divisibles par les premiers non scindés, d'une quantité qui est une somme de nombres premiers ; la borne est atteinte. |
| 10. Borne haute | `New/UpperBound` | `seesaw_identity` (`Seesaw/SeesawIdentity`, l. 624), `le_divisibilityBound` (`Divisibility/JetExponent`, l. 504), `gain` (`Size/ShortColumns`, l. 83) | Le relèvement composé : la chaîne de m relèvements, sa taille et sa divisibilité premier par premier. |
| 11. Borne basse | `New/Determinant`, `New/OneLift`, `New/Congruences` | `heightLe_liftDeterminant_ratio` (`OneLift/LiftVolumeHeight`, l. 729), `heightLe_chainDeterminant_one_div` (`LongForms`, l. 180), `exists_isRegularFamily` (`Congruences/FitTwistsExist`, l. 517) | Le déterminant de Gram de la chaîne se factorise en valeurs de fonctions L de Hecke (formule de Rallis) ; une torsion choisie pour chaque premier ℓ en contrôle la hauteur, par des arguments de groupes de Selmer. |

Les données `D : Data P` fixent tout (`GUIDE.md`, section 3, l. 106 à 129) : un corps à multiplication complexe E = K(ζ), K = ℚ(√−d), avec d premier ≡ 7 mod 8 ; des échelles x ≪ x₁ ≪ b ≪ M ≪ N ; m ∈ [√x, 2√x] relèvements, une puissance de 2 ; des rangs r ∈ [x⁵, 3x⁵], k = r + 1 − m, t = 5r ; des espaces hermitiens définis X_j de rang k + j(t + 1) ; un nombre de places infinies f entre x¹¹ et x¹².

### Les théorèmes A, B, C et l'inégalité principale

- **Théorème A, formes courtes** (`ShortAndEnough`, l. 254 et 373). Partie (a) : l'espace des formes sources ramifiées est engendré par des formes entières φ dont le relèvement par la chaîne non tordue `D.Θ 1` du translaté normalisé de la série de Poincaré a, à chaque conjugué, une norme au carré au plus exp(montant principal − m·rem + f·a·log⁴ b). Partie (b) : une famille de telles images a un indice logarithmique au plus #t · dim(source) · 2 f a log³ b. En clair : on dispose de beaucoup de vecteurs entiers petits.
- **Théorème B, assez de formes** (`enough_forms`, l. 448). Un ensemble t de translatés, avec #t · dim(source) ≤ 5·dim(cible)·log(1 + 2b²), engendre au moins (1 − 4/b²) de la dimension de la cible. En clair : ces vecteurs petits remplissent presque tout l'espace.
- **Théorème C, les formes entières sont longues** (`integral_forms_long`, `LongForms`, l. 214). Pour n ≥ (1 − 4/b²)·dim formes cibles indépendantes, d'indice δ et de covolume c, on a c + 2δ ≥ dim · (montant principal − 3 f a log⁴ b). En clair : un réseau qui contient beaucoup de vecteurs entiers ne peut pas avoir un volume trop petit.
- **Inégalité principale** (`star_inequality`, `MainInequality`, l. 87). Son en-tête (l. 7 à 16) résume : montant principal ≤ (V + 2δ)/dim ≤ montant principal − (n/dim)·m·rem, aux erreurs près. Le montant principal s'annule, il reste m·rem ≤ f·a·log⁵ b.

Le montant principal est `mainAmount = m · k · directionAmount` (`PrimeSums`, l. 62), où `directionAmount` = Σ_σ (s_∞(κ(σ)) − s_fin(κ(σ), σ)) (`AdmissibleData`, l. 264) : la taille d'une dérivée d'ordre κ, moins la somme de nombres premiers qui mesure sa divisibilité garantie. Le reste `totalRemainder` = Σ sur les a-places de (s_fin(a, τ) − s_main) (`PrimeSums`, l. 73).

### Le graphe des dépendances, calculé sur les imports

Script `floki/riemann/graphe.py` (bloc-notes de session), lecture des lignes `import` des 803 fichiers. Totaux : 477 927 lignes, 299 902 lignes de code hors commentaires et lignes vides, 18 129 déclarations `theorem` ou `lemma`, aucun `sorry`, aucun `axiom`. `Lib` n'importe rien de `New` (0 import), comme le dit `GUIDE.md`, l. 133.

Taille par dossier de `New` (lignes de code) :

| Dossier | Fichiers | Lignes de code | Rôle |
|---|---|---|---|
| `New/Spanning` | 91 | 39 368 | théorème B, moment second |
| `New/Congruences` | 53 | 22 283 | choix des torsions, méthode de Ribet, Selmer, théorie de Hodge p-adique |
| `New/UpperBound` | 55 | 21 744 | relèvement composé, seesaw, divisibilité, diviseurs élémentaires |
| `New/Determinant` | 33 | 13 759 | théorème C, identité d'échange, normes de chaînes |
| `New/OneLift` | 24 | 10 681 | coût d'un relèvement, valeurs de Hecke |
| `New/Derivatives` | 23 | 7 669 | dérivées des fonctions thêta |
| `New/Reduction` | 17 | 3 527 | données, réduction, inégalité principale, zéros |
| `New/Appendix` | 9 | 3 328 | séries discrètes, méthode de Laplace |
| `New/Main`, `Main`, `Statements` | 3 | 51 | énoncés et dernier pas |
| `Lib` (18 dossiers) | 495 | ≈ 177 500 | théories classiques reprouvées |

Arêtes entre dossiers de `New` (importeur → importé : nombre d'imports) : Reduction → UpperBound 3, Derivatives 2, Determinant 2, Spanning 1 ; Derivatives → Reduction 2, UpperBound 2 ; UpperBound → Reduction 6, Derivatives 4, Spanning 3, OneLift 2 ; Spanning → UpperBound 8, Determinant 3, Appendix 1 ; Determinant → OneLift 11, UpperBound 8, Reduction 2, Spanning 2, Appendix 2, Congruences 1 ; OneLift → UpperBound 9, Determinant 7, Congruences 1, Derivatives 1, Spanning 1 ; Congruences → OneLift 9, Reduction 2, Determinant 1, Spanning 1, UpperBound 1 ; New/Main → Reduction 1. Les dossiers ne sont pas des couches : il y a des allers-retours (Determinant ↔ OneLift, Reduction ↔ Derivatives), ce que le guide signale (l. 17). Vers `Lib`, les plus fortes arêtes sont UpperBound → Lib/Weil (18), Spanning → Lib/DiscreteSeries (17), Congruences → Lib/GaloisRep (10), Reduction → Lib/Analytic (6).

## 2. Où vit la multiplicité de Stepanov

**L'annonce le disait, le code le confirme, en le précisant.** Le mot « multiplicité » n'est jamais employé pour ce mécanisme dans `New`. La multiplicité est le nombre m de relèvements de la chaîne, et elle agit par un facteur m sur la divisibilité demandée :

- `gain` (`UpperBound/Size/ShortColumns`, l. 81 à 83) : la divisibilité demandée à la chaîne en p vaut m fois (Σ sur les a-places de s_p(a, τ) + k·F(p)), c'est-à-dire m fois celle d'un relèvement.
- `le_divisibilityBound` (`Divisibility/JetExponent`, l. 504) et l'en-tête de `Divisibility/LocalDivisibility` (l. 33 à 36) : les bornes des relèvements simples s'additionnent jusqu'au gain, moins une perte et m fois une somme de collisions.
- `Data.primeRemainder_le` (`OneSidedBound`, l. 33) : l'inégalité principale divisée par m donne R_{q₀}(x) ≤ φ(q₀) log⁶ b / m + …, et m ≥ √x donne l'exposant −1/2. C'est l'analogue du choix p^μ = √q de Bombieri `[Inférence]`, que l'annonce n'expliquait que par « what else could it be? ».

**Les « Derivatives of theta functions ».** Le glossaire (`GUIDE.md`, l. 56) définit un jet comme P(∂)F(0), un coefficient de Taylor d'une fonction thêta. Les fichiers de `New/Derivatives` montrent d'où vient la divisibilité :

- `FormalGroup/FrobeniusCongruence` (en-tête l. 3 à 35 ; `exists_rescale_theta_eq_pow_mul_one_add_smul`, l. 224) : pour une courbe elliptique à multiplication complexe par l'anneau des entiers de K = ℚ(√−d), et p non scindé dans K, le quotient θ(π_p z)/θ(z)^{q_p} vaut 1 modulo π_p. C'est une congruence de Frobenius sur le groupe formel.
- `Divisibility/NormalForm` et `Divisibility/Count` : après changement d'échelle, la série thêta s'écrit comme une série entière fois l'exponentielle d'une combinaison de « couplages » entre une place τ et sa partenaire −p^e τ. Les jets le long de produits de mineurs ont alors la divisibilité prédite, à une erreur près.
- `Vacuum/Divisibility` : la même borne pour les données standard du « vide intégral » (la fonction thêta normalisée de la représentation de Weil).
- `Sharpness/BoundAttained` et `Sharpness/Cases` : la borne est atteinte (inégalité v(l!) + val₁₂(l) ≤ S_p + 2 Σ v(B_τ)), ce qui sert à la borne basse.

La divisibilité prédite en p, sommée sur les places et pondérée par log p, est exactement la somme de nombres premiers s_fin(y, σ) = Σ_{ν ≤ a} Λ_K(ν)(y/ν − κ(−ν σ))₊, avec Λ_K(ν) = Λ(ν)(1 − χ_K(ν)) (`primeSum`, `AdmissibleData`, l. 251). Seuls les premiers inertes ou ramifiés dans K comptent. La taille archimédienne d'une dérivée d'ordre j est s_∞(j) = log j! + j log(M/Ω) (`jetSize`, l. 259).

**Le rôle de chaque pièce de Stepanov** `[Inférence]`, d'après les fichiers cités :

| Pièce de Stepanov–Bombieri | Objet du code | Où |
|---|---|---|
| dérivée, zéro d'ordre élevé | jet P(∂)F(0) d'une fonction thêta CM, divisible par les premiers non scindés | `New/Derivatives` |
| puissance p^μ du Frobenius | congruence θ(π_p z) ≡ θ(z)^{q_p} mod π_p ; partenaires −p^e τ dans le groupe des places (ℤ/q₁)ˣ | `FrobeniusCongruence`, `localPrimeSum` |
| fonction auxiliaire | famille de formes cibles y_i (images courtes de la série de Poincaré) et leur déterminant de Gram | `star_inequality`, `TwistedLattice` |
| multiplicité | nombre m de relèvements ; `gain` = m × divisibilité d'un relèvement | `ShortColumns`, `JetExponent` |
| degré | taille archimédienne (borne de Hadamard sur le covolume, `jetSize`) | `covolumeLe_of_normSqAt_le`, `ArchimedeanSize` |
| non-nullité de la fonction auxiliaire | injectivité des relèvements, déterminant Z(ξ) = det(Θ_ξ* Θ_ξ) calculé par la formule de Rallis | `Determinant/Chain/NormOfChain` |
| comparaison zéros contre degré | formule du produit pour un déterminant de Gram : covolume + 2 × indice + hauteur ≥ 0 | `covolume_add_index_nonneg` |

Le comptage de Stepanov au sens littéral existe aussi, mais ailleurs : `stepanov_count` (`UpperBound/ElementaryDivisors/RootLemma`, l. 58 à 61) dit qu'un polynôme non nul divisible par (X − ι x)^E pour tous les x d'un anneau local à q classes résiduelles a un degré au moins E·q. Il sert à borner les diviseurs élémentaires d'un opérateur de Hecke aux premiers exceptionnels, sur un corps fini. C'est un lemme local, pas le squelette.

## 3. Le comptage final

- **La borne unilatérale** : `eventually_primeRemainder_le_rpow` (`OneSidedBound`, l. 200). Pour q₀ multiple de 18480, d premier ≡ q₀/2 − 1 mod q₀ et ε > 0, R(y) ≤ y^(−1/2+ε) pour y grand, où R_q(x) = Σ_{n ≤ x} λ(n)(1/n − 1/x) − log x/φ(q) − c_q et λ(n) = Λ(n)(1 − (n/d)) si n ≡ 1 mod q, 0 sinon.
- **D'où elle vient** : `Data.primeRemainder_le` réécrit R_{q₀}(x) avec le reste total de l'inégalité principale (`totalRemainder_eq`, `PrimeSums`, l. 177), puis un second seuil x₁ ≥ x^(10⁶) où le théorème des nombres premiers en progressions (`eventually_abs_primeRemainder_le`, `Reduction/Zeros/PrimeNumberTheorem`) rend les restes plus petits que x^(−2).
- **Des restes aux zéros** : `LFunction_ne_zero_of_primeRemainder_le` (`Zeros/Criterion`, l. 37). La transformée du reste a des pôles aux zéros des L(s, ψ), ψ mod q₀, avec un résidu n(s)/(φ(q₀) s(1 − s)), où n(s) somme les ordres des zéros : il est positif sur l'axe réel. Les zéros des fonctions tordues par le caractère quadratique (·/d) entreraient avec le signe opposé ; on choisit d pour qu'aucune n'en ait dans une boîte (`exists_entireL_quadTwist_ne_zero`, `Lib/Analytic/QuadraticTwist`, l. 796, une estimation de densité de zéros par Pólya–Vinogradov). Le lemme de Landau (`Lib/Analytic/Landau`) dit qu'une borne d'un seul côté empêche tout pôle à droite de β. L'en-tête cite Landau 1905, Suzuki 2024 (arXiv 2411.07436) et Montgomery 2007 (§ 15.1–15.2).
- **Derniers pas** : `grh` applique le critère au caractère induit modulo 18480·q ; `zeros_on_line` et `zeta_zeros_on_line` (`New/Main`) passent du demi-plan à la droite par l'équation fonctionnelle de Mathlib.

## 4. Ce que le code ajoute à l'annonce, et ce qu'il contredit ou laisse de côté

Le dépôt prévient que la réécriture suit la méthode de la preuve d'origine, mais que beaucoup d'étapes y sont prouvées autrement (`grh/README.md`, l. 10). Une pièce de l'annonce absente du code n'est donc pas une pièce fausse de la preuve d'origine. Le relevé ci-dessous compare l'annonce (points de la chronologie, résumés dans la fiche du 1er décembre) à l'édition lisible.

| Point de l'annonce, ou phrase de la fiche | Dans l'édition lisible |
|---|---|
| Squelette de Stepanov, « déterminant de Stepanov » (point 1) | Confirmé dans l'esprit : taille contre divisibilité d'un déterminant de Gram par la formule du produit. Le comptage de Stepanov littéral n'est qu'un lemme de `RootLemma`. |
| Automorphie de la fonction de Möbius par une thêta sur un revêtement de GL₅ (point 3) | Absente. Aucun fichier ne mentionne Patterson ni GL₅ ; Kubota n'apparaît que pour les fonctions L p-adiques de Kubota–Leopoldt (`Lib/Cyclotomic/Voronoi`). Les nombres premiers sont comptés par la divisibilité des jets des fonctions thêta CM sur K = ℚ(√−d). |
| Positivité W(𝟙_S) ≥ 0, formule de Guinand–Weil qui « avait le signe » (points 4 à 6) | Absente : ni Guinand ni formule explicite dans `src`. La positivité utilisée est celle du lemme de Landau (résidus positifs), avec la torsion quadratique pour éliminer l'autre signe. |
| Somme Σ Λ(n)(X/n − 1)₊ − X log X + (1 + γ)X (point 5) | Remplacée par une somme lissée de même forme, restreinte aux n ≡ 1 mod q₀ et pondérée par 1 − χ_K(n) (`primeRemainder`, `primeSum`). |
| Multiplicité 2 sur O(2, n) (p. 3) | Absente. |
| Chaîne U(X₀) → ⋯ → U(Xₘ) entre groupes unitaires totalement définis, m ≈ √X (point 8) | Confirmée : X_j définis sur E, de rang k + j(t + 1), m ∈ [√x, 2√x], puissance de 2. |
| Normes, niveau, divisibilité par Chowla–Selberg, Weyl, formule de masse de Siegel (point 9) | Chowla–Selberg normalise l'échelle des jets (`Lib/CM/ChowlaSelberg`, `jetScale`) ; masse de Siegel dans `Lib/SiegelWeil/OneVector` ; « Weyl » est sans doute le module de Weyl ou la formule des caractères (`weylGauge`, `weylNormSq`, `Lib/DiscreteSeries/Character`) `[Inférence]`. |
| Borne inférieure sur la divisibilité du relèvement itéré (point 10) | Confirmée : `gain`, `le_divisibilityBound`, `LocalDivisibility`, avec un traitement à part des premiers « exceptionnels » par les diviseurs élémentaires d'opérateurs de Hecke. |
| Tour d'Iwasawa, tiroirs sur F_{qⁿ}/F_q (point 11), choix par Behrend (point 19) | Le corps E = K(ζ_{q₁}), q₁/q₀ = 3^c·2^s avec 2^s = m²², joue le rôle d'une tour cyclotomique `[Inférence]` ; le mot Iwasawa n'y désigne que la décomposition d'Iwasawa. Behrend reste : les b-places forment un ensemble creux construit d'après Shapira 2006 (`Reduction/Data/Existence`). |
| Seesaw : période du relèvement itéré = période de Bessel indépendante des caractères (point 12) | Confirmé : `seesaw_identity` donne une seule constante c ≠ 0 pour toutes les torsions. |
| Inégalité de pente de Bost (point 13) | Le rôle existe (réseaux tordus, formule du produit), mais le code cite Bost 2001 et Laurent 1994, pas un énoncé de pente. |
| Arrêt à 2/3 a priori, « division », « pgcd » sur les caractères de Hecke (points 14, 15) | Aucune trace de 2/3. Le geste qui en tient lieu semble être « une torsion pour chaque premier » : pour chaque ℓ, une torsion de conducteur premier à ℓ (`TwistedLattice`, `exists_isRegularFamily`) `[Inférence]`. |
| Formule des traces relative (point 16) | Présente sous forme de séries de Poincaré, sommes de Kloosterman et fonctions de Bessel (`New/Spanning`), et d'une formule des traces simple dans `Lib/Adelic/TraceFormula`. |
| Affaiblissement de Vandiver (point 17) | Les classes paires, « où vit la conjecture de Vandiver », n'entrent pas (`Congruences/FirstOrder/DenominatorBound`, l. 47) ; seules les classes impaires sont bornées (`Lib/Cyclotomic/OddSha`). |

**Ce que l'annonce ne disait pas du tout.**

1. Le dossier le plus gros, `New/Spanning` (39 000 lignes), sert seulement au théorème B : un moment second de la série de Poincaré, puis un recouvrement glouton (Welch 1974, Wolsey 1982 cités dans `FewTranslates`).
2. La borne basse demande des représentations galoisiennes attachées aux formes propres sur des groupes unitaires, la méthode de Ribet, des groupes de Selmer et de la théorie de Hodge p-adique (`New/Congruences`, `Lib/GaloisRep`, `Lib/PadicHodge`, `Lib/Shimura`). Elles servent à choisir des torsions dont les dénominateurs restent petits.
3. Les échelles sont énormes : log b ≈ x^ε, x₁ ≥ x^(10⁶), b ≥ x₁^(10⁶), rangs ≈ x⁵, degré du corps ≈ x¹¹ (`Reduction/Data/Sizes`).
4. Le reste compté n'est pas celui de ψ(x) : c'est une somme sur les n ≡ 1 mod q₀, pondérée par 1 − (n/d), pour tous les premiers d d'une classe. Le passage à toutes les fonctions L de Dirichlet se fait par le critère unilatéral.
5. Les fonctions L de Hecke apparaissent dans la preuve (valeurs critiques, formule de Rallis), mais seules les fonctions L de Dirichlet sont dans les énoncés.

## 5. Ce qui est dans `Lib`

`GUIDE.md` (l. 30) : `Lib` reprouve des morceaux de plusieurs théories classiques, souvent sous une forme plus faible qui suffit ici. Exemple donné : les représentations galoisiennes ne correspondent aux polynômes de Hecke que pour la plupart des Frobenius, à η > 0 près ; aucune représentation de Weil–Deligne n'est construite. Liste des théories, avec le théorème que le guide désigne :

- **Corps de classes et dualité** : `artin_reciprocity` ; Grunwald–Wang en exposant premier, Chebotarev en forme d'existence, corps de classes local, dualité de Tate locale en degré 1 (`Lib/ClassField`).
- **Cohomologie ℓ-adique et de Hodge** : `Variety.ellAdicCohom.woods_hole` (moitié de la formule de Lefschetz holomorphe) ; changement de base propre et lisse, Künneth, formule de la droite projective (`Lib/Cohomology`).
- **Classes impaires sur les corps cyclotomiques** : `exists_length_shaOdd_le` ; Stickelberger, système d'Euler des sommes de Gauss (Kolyvagin, Rubin) (`Lib/Cyclotomic`).
- **Représentations galoisiennes des formes propres** : `GaloisRep.sphericalCompat_std` ; changement de base cyclique, pseudocaractères, liberté de Taylor–Wiles (`Lib/GaloisRep`).
- **Comparaison p-adique** : `Variety.ellAdicCohom.isCrystalline_and_linearFrob_rel` ; comparaison primitive, comparaison cristalline, descente pour la v-topologie (`Lib/PadicComparison`).
- **Théorie de Hodge p-adique** : `GaloisRep.local_clauses_of_trace_limit` ; anneaux de Fontaine, Bloch–Kato, Ax–Sen–Tate (`Lib/PadicHodge`).
- **Modules de Kisin** : `Lift.KummerChart.JumpLattice.frame_theorem`.
- **Variétés de Shimura** : `Variety.Model.exists_galois_rep` ; modèles entiers de Kuga–Sato, relation d'Eichler–Shimura, uniformisation complexe (`Lib/Shimura`).
- **Autres entrées** : formules de Siegel–Weil et de Rallis (`Lib/SiegelWeil`), formule des traces simple (`Lib/Adelic/TraceFormula`), formule de Chowla–Selberg (`Lib/CM/ChowlaSelberg`), nombres premiers en progressions avec zone sans zéro grossière (`Lib/Analytic/PrimeNumberTheorem`), densité de zéros des tordues quadratiques (`Lib/Analytic/QuadraticTwist`), représentation de Weil et relèvements thêta (`Lib/Weil`), séries discrètes de U(p, q) (`Lib/DiscreteSeries`), multiplication complexe et groupes formels (`Lib/CM`), caractères de Green de GL_n(F_q) (`Lib/LocalGL`).

**Pris de Mathlib** (lu dans `Statements.lean`, `New/Main.lean` et `OneSidedBound.lean`) : les définitions `riemannZeta`, `RiemannHypothesis`, `DirichletCharacter.LFunction`, `DirichletCharacter.IsPrimitive` ; l'équation fonctionnelle (`gammaFactor_eq_zero_or_LFunction_one_sub_eq_zero`, `completedRiemannZeta_one_sub`) ; la non-annulation sur Re s ≥ 1 (`LFunction_ne_zero_of_one_le_re`) ; et le fonds général (corps de nombres, ℂ_p, mesures de Haar, polynômes cyclotomiques). Je n'ai pas fait l'inventaire complet des lemmes de Mathlib utilisés.

## 6. Pour la grammaire des transformations

Gestes repérés, formulés pour être comparés à d'autres résolutions. Chaque geste dit ce qui est transformé et où le code le fait.

1. **Fabriquer dans un autre monde l'outil qui manque.** La dérivée n'existe pas sur les entiers ; on dérive des fonctions thêta de courbes elliptiques CM, dont les coefficients de Taylor ont une divisibilité réglée par les nombres premiers (`New/Derivatives`). Le Frobenius, qui donnait gratuitement les zéros multiples sur un corps fini, est remplacé par l'endomorphisme π_p du groupe formel (`FrobeniusCongruence`) `[Inférence]`.
2. **Obtenir la multiplicité par composition.** Chaque relèvement thêta ajoute une copie de la divisibilité ; m relèvements donnent m copies, et l'erreur est divisée par m (`gain`, `Data.primeRemainder_le`). La longueur m ≈ √x équilibre le gain et le coût.
3. **Un objet auxiliaire beaucoup plus gros que le problème.** Rangs ≈ x⁵, corps de degré ≈ x¹¹, poids ≥ x₁^(10⁶) pour une somme de longueur x. Les erreurs sont relatives à ces tailles (`Reduction/Data/Sizes`).
4. **Taille contre divisibilité par la formule du produit.** Un nombre algébrique non nul ne peut être petit à toutes les places et très divisible à toutes les places premières. C'est le ressort des méthodes de transcendance (Gelfond–Schnirelman d'après Pritsker 2005, Granville 2000, déterminants d'interpolation de Laurent 1994, cités dans `MainInequality` et `TwistedLattice`).
5. **Annulation exacte du terme principal.** Le même montant figure dans la borne haute et la borne basse ; seul le reste signé survit (`star_inequality`).
6. **Une borne d'un seul côté suffit, par positivité.** Le lemme de Landau transforme une borne supérieure en zone sans zéro, parce que les résidus sont positifs (`Zeros/Criterion`).
7. **Tordre pour supprimer un signe gênant.** La torsion quadratique par (·/d), choisie par un argument de densité de zéros, ôte les contributions de mauvais signe (`exists_entireL_quadTwist_ne_zero`).
8. **Une perturbation choisie premier par premier.** Pour chaque ℓ, une torsion de conducteur premier à ℓ dont les groupes de Selmer sont petits ; les tailles se lisent sans torsion, les valuations avec (`TwistedLattice`, `exists_isRegularFamily`).
9. **Échanger l'ordre de deux constructions (seesaw).** La chaîne appliquée à la série de Poincaré égale une constante fois une combinaison de chaînes définies, côté où l'intégralité se voit (`seesaw_identity`).
10. **Rendre l'objet fini et entier.** Sur des groupes unitaires définis, les formes automorphes sont des fonctions sur un ensemble fini de classes (formes modulaires algébriques, Gross 1999), donc la divisibilité a un sens `[Inférence]`.
11. **Remplir l'espace par un moment second.** Si le moment second des translatés est presque minimal, peu de translatés engendrent presque tout (`isSpread_of_second_moment`, d'après Welch 1974 et Wolsey 1982).
12. **Reprouver une théorie seulement dans la force nécessaire.** Représentations galoisiennes pour la plupart des Frobenius, corps de classes, comparaison p-adique : versions faibles dans `Lib`.
13. **Deux seuils.** Le reste à l'échelle x est ramené à une échelle x₁ beaucoup plus grande, où un résultat plus faible (théorème des nombres premiers) suffit (`Data.primeRemainder_le`).
14. **Un ensemble creux pour éviter les collisions.** Places b choisies d'après Behrend et Shapira, pour que peu de places partenaires se rencontrent (`Parameters.IsSparse`).

## Limites

- **Lu** : les quatre documents du dépôt en entier (README, `GUIDE.md`, `INDEX.md`, `REFERENCES.md`), `CONTENTS.md` pour `New` en entier et pour `Lib` par ses titres ; `Statements.lean`, `Main.lean`, `New/Main.lean`, `MainInequality.lean`, `Zeros/Criterion.lean`, `OneSidedBound.lean` et `LongForms.lean` en entier ; l'en-tête et les énoncés principaux d'une trentaine d'autres fichiers (liste dans les sources). Soit environ 2 000 lignes sur 477 927.
- **Pas lu** : les preuves elles-mêmes de `New/UpperBound`, `New/Spanning`, `New/Determinant`, `New/OneLift`, `New/Congruences`, `New/Appendix` ; tout `Lib` hors en-têtes listés dans `INDEX.md` ; l'édition compacte (seulement comptée) ; la preuve d'origine (17 millions de lignes), non disponible ici.
- **Rien n'est vérifié par un humain.** Le dépôt dit qu'aucun mathématicien ne l'a lue en entier et qu'aucun article ne l'accompagne (README racine, l. 33 à 34). Les commentaires et les documents ont été écrits par Claude (`grh/README.md`, l. 6). Les rapprochements avec la littérature sont une classification de travail ; sur 228 citations comparées, 66 seulement ont une place confirmée sur la source (`REFERENCES.md`, l. 3 à 10).
- **Ce que garantit la machine** : que Lean accepte les cinq énoncés, tels que Mathlib et `Statements.lean` les définissent, à partir des trois axiomes usuels (page de Sutherland). Pas que les commentaires décrivent fidèlement les preuves, ni que les lectures `[Inférence]` ci-dessus sont justes.
- **Différences entre éditions** : la page de Sutherland note que la course `comparator --paranoid` de l'édition lisible n'a abouti que sur une machine. L'édition lisible et la preuve d'origine ne sont pas sur la même version de Mathlib.

## Sources

- `lsernau/grh-lean`, commit 72fead10 (Sernau 2026) `[lu]` : `README.md` racine (l. 1 à 39) ; `grh/README.md` (l. 1 à 44) ; `grh/GUIDE.md` (l. 1 à 155) ; `grh/INDEX.md` (l. 1 à 371, colonnes de résultats lues en entier, sources en partie) ; `grh/REFERENCES.md` (l. 1 à 368) ; `grh/CONTENTS.md` (l. 1 à 448 lus, l. 448 à 1232 par titres) ; `grh/Challenge.lean`, `grh/comparator.json`.
- Fichiers `.lean` `[lu]` en entier : `src/Statements.lean` (16 l.), `src/Main.lean` (22 l.), `src/New/Main.lean` (65 l.), `New/Reduction/MainInequality.lean` (158 l.), `New/Reduction/Zeros/Criterion.lean` (91 l.), `New/Reduction/OneSidedBound.lean` (l. 1 à 260), `New/Determinant/Twist/LongForms.lean` (250 l.).
- `[lu]` en-têtes et énoncés : `New/Reduction/ShortAndEnough` (l. 7 à 27, 240 à 300, 365 à 470), `PrimeSums` (l. 1 à 80), `Data/Sizes`, `Data/AdmissibleData` (en-tête, l. 240 à 270), `Data/FieldsAndPlaces`, `Lattices/TwistedLattice` (en-tête, l. 477 à 489) ; `New/Derivatives/Divisibility/{NullFrames, NormalForm, Count}`, `FormalGroup/{FrobeniusCongruence, Exponent}`, `Vacuum/{TightFrames, IntegralVacuum, Divisibility}`, `Sharpness/{BoundAttained, Cases}` ; `New/UpperBound/Seesaw/SeesawIdentity` (en-tête, l. 610 à 640), `Objects/{Columns, Weights, LiftChains}`, `ElementaryDivisors/RootLemma` (l. 3 à 61), `Divisibility/{JetExponent, LocalDivisibility}`, `Size/{ShortColumns (l. 6 à 90), ArchimedeanSize}`, `Kernels/JetConjugatesAndBounds` ; `New/Spanning/SecondMoment/{PositiveType, FewTranslates, SpanningTheorem}`, `Unfolding/Moments` ; `New/Determinant/Chain/NormOfChain`, `Twist/FitTwists` ; `New/OneLift/LiftVolumeHeight` (en-tête, l. 700 à 745) ; `New/Congruences/FitTwistsExist`, `Selmer/TwistingTheorem`, `FirstOrder/DenominatorBound` (l. 1 à 70) ; `Lib/Analytic/Landau` (en-tête).
- Recherches par mots dans `src` (`grep`) : Stepanov, multiplicity, Vandiver, Iwasawa, Möbius, Guinand, explicit formula, Kubota, Patterson, Gan–Gross–Prasad, Bost, Chowla, 2/3, Behrend, O(2, GL₅, Parseval, Rallis.
- Script de comptage `floki/riemann/graphe.py` (bloc-notes de session, lecture seule du texte des fichiers).
- A. Sutherland, [page de la preuve courte](https://math.mit.edu/~drew/shortgrh/), 25 novembre 2026, mise à jour du 27 novembre (Sutherland 2026) `[lu]` en ligne le 3 décembre : commit, tailles des deux éditions (477 124 et 112 827 lignes), vérificateurs et résultats, réserves.
- L. Alpöge, annonce `alpo.ge/remark.pdf` (Alpöge 2026) : `[résumé seulement]`, par la fiche du 1er décembre, non relue ici.
- Travaux cités d'après les en-têtes du code, non lus : Bombieri 1974, van Frankenhuijsen 2008, Landau 1905, Suzuki 2024, Montgomery 2007, Bost 2001, Laurent 1994, Gaudron 2006, Bombieri 2006 (Bombieri–Gubler), Pritsker 2005, Granville 2000, Katz 1981b, Bannai 2010, Kudla 1984, Rallis 1984, Rallis 1987, Gross 1999, Wang 2025b, Gan 2012, Gan 2014, Behrend 1946, Shapira 2006, Welch 1974, Wolsey 1982, Mazur 2018, Prasanna 2006, Chowla 1967, Mazur 1984 `[résumé seulement]`.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "grh-lean"` : la fiche 18 et la fiche Riemann du 1er décembre. `… "Riemann Lean"` : les mêmes, plus la famille 003 et la bibliothèque transversale, lues en entier pour les deux premières lors de la fiche du 1er décembre.
- `mots_sens.py` sur « Comment la preuve Lean de l'hypothèse de Riemann obtient-elle la multiplicité par des dérivées de fonctions thêta ? » : la fiche Riemann (rang 1), la fiche 18, le concept « Transporter un résultat entre deux problèmes », la famille 003, la fiche du lemme de forçage vérifié par Lean. Sur « taille contre divisibilité par la formule du produit pour un déterminant » : des familles OpenAI (108, 012, 197…) sans rapport direct avec cette preuve.
- `rg "grh-lean|shortgrh|lsernau"` hors évaluation et repasse : la fiche Riemann et `memoire/sources.csv` (S1197, page de la preuve courte).
- Ce que le carnet savait : la preuve existe, ses contrôles machine sont décrits (fiche 18), la réécriture courte et ses tailles sont mentionnées (fiche Riemann, section « Ce qui est certifié »). Il croyait qu'aucun texte lisible n'existait, et décrivait le mécanisme d'après l'annonce seule (Möbius sur GL₅, Guinand–Weil, pente de Bost, Iwasawa). Les travaux antérieurs (`riemann-travaux-anterieurs.md`) listaient Stepanov–Bombieri, Rallis, Kudla, Gan–Gross–Prasad, Bost, Chowla–Selberg, Behrend ; le code confirme Rallis, Kudla, Chowla–Selberg, Behrend, et remplace Guinand–Weil par Landau.
