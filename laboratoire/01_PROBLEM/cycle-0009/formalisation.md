# CYC-0009 · Formalisation papier indépendante

**Avis.** La construction du quotient, les deux inégalités de transport, les maxima des deux jouets et le transfert conditionnel correspondent à l’énoncé. La propriété pour les circuits généraux de taille nN demeure ouverte, tout comme sa négation. Ce rapport vérifie une démonstration sur papier et des calculs finis. Aucune proposition Lean n’a été compilée.

## Types et lois finies

Prendre n entier ≥ 1, X = 𝔽₂ⁿ, N = |X| et V = (X → 𝔽₂). L’ordre lexicographique numérote les adresses pour les DAG. Les constantes, les entrées et les portes sont des fils distinctement identifiés. Une porte de rang j, à partir de zéro, choisit deux fils parmi les entrées, les deux constantes et les j portes précédentes, puis une des seize fonctions binaires. Les fils peuvent coïncider ou servir plusieurs fois. La sortie choisit un fil disponible, y compris quand le DAG a zéro porte. L’image des descriptions intérieures de taille au plus m par évaluation donne l’ensemble dédupliqué Eₘ ⊆ V. Il contient les constantes, donc M = |Eₘ| > 0. En extérieur, une entrée par adresse donne le type des tests V → 𝔽₂.

Soient P = (0,e₁,…,eₙ), J l’ensemble des adresses hors de P, r = |J| = N−n−1 et Q = (J → 𝔽₂). Les pivots sont distincts. Pour p ∈ 𝔽₂ⁿ⁺¹, le masque Lₚ(x) = p₀ + Σᵢ xᵢ(pᵢ+p₀) interpole p. Son évaluation aux pivots restitue p, et tout masque affine est de cette forme. Le tirage uniforme du couple (λ,d) donne donc l’uniforme sur le groupe H de 2^(n+1) masques. Poser S(t)(x) = t(x)+Lₚ(x) pour x ∈ J et p la restriction de t aux pivots. L’inverse de t ↦ (p,S(t)) recopie p aux pivots et donne s(x)+Lₚ(x) sur J. L’application S est linéaire, son noyau est H, et toutes ses fibres ont 2^(n+1) éléments. Cette construction inclut n = 1, où J est vide et Q singleton.

Écrire kₛ pour le nombre de F ∈ Eₘ tels que S(F) = s et ν(s) = kₛ/M. Toute cible t de syndrome s est atteinte par exactement kₛ couples (F,h) ∈ Eₘ × H, car h = t+F est imposé. En coordonnées (p,s), les deux lois sont donc le produit de l’uniforme des pivots avec, respectivement, ν et l’uniforme sur Q. La distance de variation sur V vaut celle sur Q, soit la moitié de la somme des |ν(s)−2^(−r)|. L’événement ν(s) > 2^(−r) atteint cette valeur par sommation des écarts positifs. L’indépendance linéaire des colonnes (1,x) établit aussi l’accord exact des deux lois sur toute restriction à des adresses affinement indépendantes.

## Deux transports et budgets

Définir A_V(g) et A_Q(g) comme les maxima d’écart absolu entre probabilités d’acceptation pour les DAG de taille au plus g entier naturel, sur les lois correspondantes. Les classes de circuits sont finies et contiennent une constante. Pour D sur V, fixer p donne un test Dₚ(s) = D(t(p,s)). L’écart **signé** de D est la moyenne uniforme des écarts signés des Dₚ. Dans le signe de la moyenne, une section atteint au moins sa valeur absolue. À p fixé, les entrées deviennent des constantes aux pivots et des littéraux ailleurs. Pour chaque porte, remplacer sa fonction binaire par la fonction obtenue en complémentant les arguments correspondant aux entrées complémentées. L’induction topologique conserve la valeur des nœuds, même en présence de lectures répétées. Si la sortie initiale est un fil d’entrée, son avantage est nul sous les lois sur V, le masque contenant un bit constant uniforme. Une sortie constante suffit sur Q dans ce cas, y compris pour g = 0. On a donc **A_V(g) ≤ A_Q(g)**. Le pivot favorable peut dépendre de D.

Inversement, les n XOR pᵢ+p₀ fournissent les coefficients. Les valeurs Lₚ aux pivots sont déjà des entrées. Pour chaque x ∈ J, choisir un indice présent dans son support et calculer Lₚ(x) = Lₚ(x+eᵢ) + (pᵢ+p₀) en ordre de poids croissant. Un deuxième XOR donne S(t)(x). Ces h = n+2r = 2N−n−2 portes constituent une borne supérieure pour le calcul simultané avec partage. Pour tout test C du quotient, C ∘ S a exactement le même écart signé et coûte au plus |C|+h. Ainsi **A_Q(g) ≤ A_V(g+h)** pour tout g, et **A_Q(g−h) ≤ A_V(g) ≤ A_Q(g)** si h ≤ g. Une majoration pour le quotient à budget nN suffit à majorer les tables. Un témoin de quotient de taille au plus nN−h et d’écart strictement supérieur à 1/4 suffit à violer la propriété locale dès que h ≤ nN. Ces implications conservent les sens et le décalage des budgets.

## Vérification indépendante des jouets

Une énumération déterministe a parcouru les 16 fonctions binaires et toutes les paires ordonnées de fils. Pour la seconde porte, les seules valeurs ajoutées aux sources sont les sorties possibles de la première, une à la fois. L’évaluation déduplique les tables avant le produit par les 16 masques. Les calculs ci-dessous utilisent des entiers et des fractions exactes. La récurrence de Lₚ et la bijection ont aussi été vérifiées sur **toutes** les tables à n = 1, 2, 3, 4.

À n = 3, les coefficients de la forme algébrique normale de degré deux et trois déterminent la classe. Par classe non cubique, les comptes dans E₁ aux poids quadratiques 0, 1, 2, 3 sont 14, 8, 0, 0, et dans E₂, 16, 16, 8, 0. Chacune des huit classes cubiques en contient respectivement 0 et 8. Cela donne 38 et 152 tables distinctes.

| Contrôle | m = 1 | m = 2 |
|---|---:|---:|
| Avantages des 255 parités non vides, avec multiplicité entre parenthèses | 0 (240), 3/38 (6), 5/38 (2), 11/38 (6), 1/2 (1) | 0 (240), 1/38 (8), 3/38 (7) |
| Parité totale, probabilité sous la loi masquée | 0 | 8/19 |
| ET de deux parités de plans qui se partagent un XOR, intérieur accepté | 0/38 | 24/152 |
| NOR des mêmes parités, intérieur accepté | 22/38 | 48/152 |
| Triples acceptés par le DAG de 16 portes | 608/608 | 1024/2432 |
| Variation totale et maximum à 24 portes | 3/4 | 13/76 |

Sous l’uniforme, les ET et NOR ont probabilité 1/4. Le DAG de 16 portes a été évalué sur les 256 tables et accepte exactement les 64 tables de l’événement « coefficient cubique nul et au plus un coefficient quadratique non nul ». Les poids par classe montrent que cet événement réunit exactement les classes surpondérées pour chacun des deux m. Cela permet de conclure pour **tous** les tests du deuxième jouet. Les histogrammes de parités seuls auraient établi une borne pour cette famille. À n = 3, a ≤ ⌊2^(3/4)/3⌋ = 0 pour les paramètres permis. Aucun jouet ne fournit une longueur admissible.

## Transfert et quantificateurs

Chaque table tirée appartient à Eₘ₊ₙ₊₁ = Eₐ, avec au plus n XOR pour le masque et un pour la combinaison. Pour j ≤ b, une description choisit j fonctions binaires et 2j arguments, puis sa sortie. Le surcomptage |Eᵦ| ≤ (b+1)(n+b+2)[16(n+b+2)²]^b a son logarithme binaire en O(n 2^(βn)) = o(2ⁿ) pour chaque β fixée dans l’intervalle. Un séparateur correct a donc avantage au moins 1−|Eᵦ|/2ᴺ > 1/4 à partir d’un rang. La propriété locale impliquerait à de telles longueurs le minorant strict > nN pour chaque séparateur. L’événement de support donne de même une variation totale tendant vers 1, sans borne supérieure de taille pour son indicatrice déduite de ce calcul. Les hypothèses extérieures de magnification sont celles de l’énoncé. Le quotient nN/N^(1+ε) = n/2^(εn) tend vers zéro pour chaque ε > 0 fixé.

Pour une spécification Lean ultérieure, utiliser des sous-types réels c ≥ 1, 0 < β ≤ 1/4, des planchers naturels explicites et l’hypothèse a ≥ n+1 pour convertir la soustraction naturelle en identité m+n+1 = a. Le prédicat demandé est « pour tout c et tout β permis, puis tout n₀ ≥ 1, il existe n ≥ n₀ avec a ≥ n+1 tel que pour tout D, |D| ≤ nN implique avantage(D) ≤ 1/4 ». Sa négation est l’existence d’un couple permis et d’un n₀ ≥ 1 tels qu’à **chaque** longueur admissible n ≥ n₀ un DAG du budget a avantage > 1/4. Le test peut varier avec n. L’admissibilité est éventuelle pour un couple fixé.

À n, m et budget donnés, si B couples intérieurs masqués et A tables uniformes sont acceptés, le test du seuil pour un DAG revient à l’inégalité entière 4·|B·2ᴺ−A·M·2^(n+1)| ≤ M·2^(n+1)·2ᴺ. Il reste à borner tous les circuits à une même longueur, puis à justifier l’existence de longueurs arbitrairement grandes pour chaque couple. Aucun calcul fini rapporté ici ne résout ces deux obligations.
