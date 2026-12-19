---
aliases:
  - "Résolution · Peut-on décider 3-SAT avec un exposant aussi petit qu’on veut par une seule déformation à paramètre fixé ?"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md"
---

# Résolution · Peut-on décider 3-SAT avec un exposant aussi petit qu’on veut par une seule déformation à paramètre fixé ?

Statut — Résultat annoncé : exposé non relu par des pairs (Kintali 2026, daté du 26 octobre 2026, 22 pages) d’un résultat lui-même annoncé, le manuscrit d’OpenAI d’octobre 2026. Les 22 pages ont été lues en entier sur l’image par un agent Claude Opus le 7 décembre 2026 ; formules relues sur l’image, exemple de la section 2.4 recalculé à la main. Aucune vérification indépendante de la preuve.  
Relevé — 2026-12-07  
Mots-clés — ETH, 3-SAT, exposé simplifié, décision déterministe, 2^{εn} pour tout ε fixé, sparsification de décision, occurrences bornées, copies et cycle d’implications, remplacement spectral, matrices d’échange qui commutent, base tensorielle, polynôme d’interpolation des signes, correction de petit rang, directions exceptionnelles, queue binomiale, désaccords creux, formes de bas degré, mesures entières, groupes, horaires équilibrés, espérances conditionnelles, données de Taylor, multilinéarisation booléenne, inclusion-exclusion, interpolation de Hermite, arithmétique rationnelle exacte, élimination sans fraction, algébrisation, décomposition, séparer des groupes reliés par toutes leurs contraintes  
Concepts — transfert, decision, comptage, asymptotique, sparsification_decision

## Questions et réponses

**Comment décider si une formule à clauses de trois littéraux a une solution avec un exposant aussi petit qu’on veut, quand ses clauses relient entre eux tous les groupes de variables ?** On déforme chaque occurrence de variable en une forme linéaire qui dépend d’un paramètre, égale à la variable en zéro. En quelques entiers positifs, chaque clause ne lit plus qu’un groupe et quelques mesures entières ; une fois ces mesures fixées, on somme groupe par groupe. Des coefficients de Taylor pris en ces entiers redonnent, par interpolation, le compte en zéro. Le taux exponentiel est fixé à l’avance par un seul entier, et il tend vers zéro quand cet entier grandit.

**Que démontre l’exposé de Kintali, et en quoi diffère-t-il du manuscrit d’OpenAI ?** Son théorème 1.1 : pour tout ε > 0 fixé, il existe des constantes C_ε, c_ε et un algorithme déterministe qui décide 3-SAT en au plus C_ε(n + m + 1)^{c_ε}·2^{εn} opérations sur les bits. C’est une famille d’algorithmes, un par ε, et un résultat de décision pour 3-SAT seulement ; le manuscrit annonce un comptage exact pour toute largeur fixée, en 2^{o(n)} avec un exposant explicite et en espace polynomial. L’exposé garde le remplacement spectral et la récupération de Taylor du manuscrit, mais fixe tous les paramètres par un entier s et n’emploie ni sparsification qui conserve le compte, ni solveur de systèmes creux, ni contraction de tenseurs.

**Où s’arrête cette preuve ?** Le taux obtenu, a_s = O(log s / s), n’est petit que si s est grand, et la construction n’est valable qu’à partir de N₀(s) = max{12D², 2Qr²} variables, avec D = s^{2s⁴} ; en dessous, l’exposé paie une recherche exhaustive absorbée dans la constante. L’exposé ne dit rien d’une limite de la méthode, d’une borne inférieure ni d’un exposant en o(n).

## En mots simples

On veut savoir si une liste de petites contraintes sur des variables à deux valeurs peut être satisfaite toute entière. Si les variables se rangeaient en petits groupes sans contrainte à cheval, on compterait les solutions de chaque groupe et on multiplierait. Ici, presque chaque contrainte relie plusieurs groupes. L’idée est de tordre le problème selon un curseur : au réglage zéro, c’est le problème de départ ; à quelques réglages choisis, chaque contrainte ne regarde plus qu’un groupe et quelques totaux partagés, qu’on peut passer en revue un par un. On calcule le problème tordu à ces réglages, avec assez de précision autour de chacun, puis on revient au réglage zéro par un calcul d’interpolation. Le prix dépend d’un seul nombre entier choisi à l’avance : plus il est grand, plus la dépense exponentielle est faible, mais plus la constante devient énorme.

## Ce qui a débloqué

- **Familles** — algébrisation, spectral
- **Sphère de départ** — complexité et algorithmes (décision de 3-SAT, comptage exact à occurrences bornées)
- **Transformation** — remplacer le compte par un polynôme H(T) d’un paramètre, avec H(0) = #F, où chaque occurrence de variable devient une forme linéaire de degré au plus R − 1 en T ; aux nœuds T = 1, …, Q, chaque forme ne lit qu’un groupe de variables et au plus 2τN mesures entières partagées
- **Sphère d’accueil** — algèbre (matrices de permutation qui commutent, base propre tensorielle, interpolation de Lagrange et de Hermite, anneau tronqué ℚ[z]/(z^J)), probabilités (queue binomiale, espérances conditionnelles)
- **Outil** — l’opérateur A = V f(W), produit de la permutation qui échange toutes les paires et d’un polynôme de degré au plus R − 1 en la somme des demi-différences, corrigé sur ses directions exceptionnelles par quelques mesures explicites — ancrage : « La matrice A = V f(W) fixe tout vecteur de base dont le nombre de facteurs négatifs tombe dans la fenêtre I₀ ; la correction I − A est de rang au plus c, où c est le nombre de vecteurs de base exceptionnels, et elle se lit sur les c mesures ⟨ψ, ζ⟩, à coefficients entiers de norme ℓ₁ au plus D. »
- **Hypothèse qui rend l’outil applicable** — chaque variable a au plus trois occurrences et chaque clause au plus trois littéraux, de sorte que le nombre d’incidences M vérifie N ≤ M ≤ 3N ; les paramètres r, Q, R, τ sont des constantes fixées par s, et la formule a au moins N₀(s) variables pour que toutes les étiquettes du tableau auxiliaire soient peuplées — ancrage : « La proposition 3.1 exige r ≥ 2, R ≥ 32, Q ≥ 6R, D = r^{2Q}, 12D² ≤ M, 2Qr² ≤ N et 2e^{−R²/(8Q)} ≤ τ/(3r). »
- **Forme d’obstacle levé** — il fallait séparer en groupes une formule dont presque toutes les clauses traversent les frontières, alors qu’on savait seulement sommer groupe par groupe quand aucune clause n’en traverse — ancrage : « Si les variables se rangeaient en petits groupes sans contrainte à cheval, on compterait les solutions de chaque groupe et on multiplierait. Ici, presque chaque contrainte relie plusieurs groupes. »
- **Ce que l’outil ne donne pas** — un exposant en o(n) par un seul algorithme ; le comptage exact pour une 3-CNF quelconque (la sparsification employée ne conserve que la décision) ; les largeurs de clause supérieures à trois ; une borne d’espace ; une analyse des limites de la méthode
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

**Énoncé et réduction (section 1, p. 1 à 4).**

1. Théorème 1.1 (p. 1) : pour tout ε > 0 fixé, décision déterministe de 3-SAT en C_ε(n + m + 1)^{c_ε}·2^{εn} opérations sur les bits. ETH y est prise sous sa forme à taux positif d’Impagliazzo et Paturi (2001), p. 368 ; ε = δ/2 la contredit.
2. Lemme 1.2 (p. 2), sparsification de décision d’Impagliazzo, Paturi et Zane (2001), corollaire 1, p. 523 : pour η > 0 fixé, F ≡ F₁ ∨ … ∨ F_L avec L ≤ 2^{ηn}, chaque F_i ayant au plus C_η·n clauses. Seule l’équivalence booléenne compte : les ensembles de solutions n’ont pas à être disjoints.
3. Lemme 1.3 (p. 3), occurrences bornées : une variable de d ≥ 2 occurrences est remplacée par des copies x₁, …, x_d reliées par le cycle d’implications (¬x_i ∨ x_{i+1}), avec x_{d+1} = x₁. On obtient N ≤ n + 3m variables, au plus trois occurrences chacune, au plus 4m clauses ; le prolongement d’une solution est même unique.
4. Proposition 1.4 (p. 3) : pour tout entier s ≥ 64, comptage exact des solutions d’une 3-CNF à au plus trois occurrences par variable en poly_s(N + m + 1)·2^{a_s N} opérations sur les bits, avec a_s > 0 et a_s = O(log s / s). L’exposé la démontre sans les lemmes nouveaux du manuscrit.
5. Déduction (section 1.2, p. 4) : η = ε/2 pour la sparsification, puis N_i ≤ (1 + 3C_η)n =: B_η·n, puis s ≥ 64 tel que a_s·B_η ≤ ε/2. Il y a au plus 2^{εn/2} formules, chacune en poly_ε(n + 1)·2^{εn/2} ; on accepte si un compte est positif.

**Ce que la déformation doit fournir (section 2.1, p. 4 et 5).** On ajoute un facteur constant égal à un pour chaque variable sans occurrence, si bien que les portées I_e vérifient |I_e| ≤ 3, chaque variable a entre une et trois incidences et N ≤ M ≤ 3N (2.1). Le polynôme de clause est Φ_e = 1 − ∏(1 − ℓ_{e,v}(X_v)), avec ℓ égal à X_v ou 1 − X_v selon le signe ; #F est la somme, sur {0,1}^N, du produit des Φ_e (2.2). Pour chaque incidence (e, v), on cherche une forme L_{e,v}(T; X) = Σ_i p_{e,v,i}(T)X_i, linéaire et homogène en X, à coefficients dans ℚ[T], avec L_{e,v}(0; X) = X_v et deg_T ≤ R. En chaque nœud t ∈ [Q] on exige : (i) une partition [N] = S_{t,1} ⊔ … ⊔ S_{t,r} en groupes d’au plus 2N/r variables ; (ii) un groupe σ_t(e) par facteur, le même pour toutes ses entrées ; (iii) au plus 2τN mesures entières, chacune de norme ℓ₁ au plus D, chacune portant sur un seul groupe ; (iv) en T = t, L_{e,v} est une combinaison rationnelle explicite des variables de S_{t,σ_t(e)} et des mesures.

**Proposition 2.1 (p. 5).** Sous ces exigences, avec q = ⌊3NR/Q⌋, le compte se récupère de façon déterministe en poly(N + 1)·(Σ_{j ≤ min(q,N)} C(N, j)·2^j)·(2D + 1)^{2τN}·2^{2N/r} opérations sur ℚ (2.3).

**Sommer à mesures fixées (section 2.2, p. 6 et 7).** Au nœud t, on énumère les uplets y = (y₁, …, y_r), y_g ∈ {−D, …, D}^{c_g}, valeurs possibles des mesures C_g·x_g de chaque groupe. Une fois y fixé, chaque facteur rattaché au groupe g ne dépend plus que de x_g. On travaille dans ℚ[z]/(z^J), avec des corrections b_{e,v}(z) indépendantes de l’affectation sommée et un ensemble E de bits fixés à un. L’identité (2.4) écrit la somme sur les affectations comme une somme sur y d’un produit, sur les groupes, de sommes de groupe A_g restreintes aux x_g qui réalisent y_g. Elle tient par distributivité finie : chaque affectation a un seul uplet de mesures, et les uplets infaisables contribuent zéro, sans exigence de positivité. Coût (2.5) : (2D + 1)^{2τN}·2^{2N/r} opérations dans l’anneau, à facteur polynomial près.

**Récupérer les données de Taylor sans perdre la séparation (section 2.3, p. 7 et 8).**

- H(T) est défini en (2.6) ; H(0) = #F et deg H ≤ MR ≤ 3NR. Avec J = q + 1 (2.7), les J premiers coefficients de Taylor en chacun des Q nœuds déterminent H, puisque QJ > 3NR : deux polynômes de degré < QJ ayant les mêmes données diffèrent d’un multiple de ∏(T − t)^J. C’est l’interpolation de Hermite.
- Pour une affectation x fixée, les entrées de base L_{e,v}(t; x) restent en place et les écarts L_{e,v}(t + z; X) − L_{e,v}(t; X) passent dans un vecteur formel séparé X ; on note G_x(X, z) le produit obtenu, et H(t + z) = Σ_x G_x(x, z). Chaque écart est divisible par z, donc le coefficient de z^j est de degré au plus j en X (2.8). Après multilinéarisation booléenne (X_i^k remplacé par X_i), seuls les supports E de taille au plus q interviennent.
- Le coefficient a_E(x, z) s’extrait de valeurs booléennes par inclusion-exclusion : a_E = Σ_{U ⊆ E} (−1)^{|E|−|U|}·G_x(1_U, z) modulo z^J. Pour deux variables, b₁₂ = p(1,1) − p(1,0) − p(0,1) + p(0,0).
- En remettant X = x, le monôme ∏_{i∈E} x_i vaut un exactement quand les bits de E valent un. D’où (2.9) : H(t + z) est la somme sur (E, U), avec |E| ≤ q et U ⊆ E, du signe (−1)^{|E|−|U|} fois la somme sur les x dont les bits de E valent un de G_x(1_U, z). Chaque somme intérieure a exactement la forme (2.4), avec les corrections b_{e,v}(z) = L_{e,v}(t + z; 1_U) − L_{e,v}(t; 1_U). L’algorithme ne construit jamais le développement multivarié : il énumère les Σ_j C(N, j)·2^j paires (E, U) et fait de l’arithmétique univariée tronquée.

**L’exemple complet à quatre variables (section 2.4, p. 9 et 10).** Il illustre la récupération sans gain asymptotique.

- Formule : F = (x₁ ∨ x₃) ∧ (x₂ ∨ ¬x₄), de polynômes Φ₁ = X₁ + (1 − X₁)X₃ et Φ₂ = 1 − (1 − X₂)X₄. Réponse attendue : 3 · 3 = 9.
- Groupes S₁ = {1, 2} et S₂ = {3, 4}, une seule mesure y = x₃ + x₄ sur S₂. Formes : L₁ = X₁, L₂ = X₂, L₃ = X₃ + T·X₄, L₄ = X₄ + T·X₃. En T = 0 ce sont les variables.
- Au nœud t = 1, L₃ et L₄ valent tous deux x₃ + x₄ = y ; les deux clauses sont rattachées au groupe 1. À y fixé : A = x₁ + (1 − x₁)y et B = 1 − (1 − x₂)y. Somme du groupe 1 : Σ_{x₁,x₂} AB = (1 + y)(2 − y). Le groupe 2 n’a aucun facteur ; sa somme compte les (x₃, x₄) tels que x₃ + x₄ = y.

| y | 0 | 1 | 2 |
|---|---|---|---|
| somme du groupe 1 | 2 | 2 | 0 |
| somme du groupe 2 | 1 | 2 | 1 |
| produit | 2 | 4 | 0 |

  Donc H(1) = 6. En y = 2, B prend les valeurs −1 et 1 : les termes pondérés peuvent s’annuler.
- Chaque facteur déformé est affine en T, donc deg H ≤ 2 : un seul nœud t = 1 et trois coefficients modulo z³ suffisent, et seuls les supports de taille au plus deux interviennent (l’exposé emploie ici ce degré exact au lieu de la borne générale 3NR).
- Produit décalé : G_x(X, z) = (A + z(1 − x₁)X₄)(B − z(1 − x₂)X₃) = AB − zA(1 − x₂)X₃ + z(1 − x₁)B·X₄ − z²(1 − x₁)(1 − x₂)X₃X₄, déjà multilinéaire. Par exemple a_{3,4} = G_x(1_{3,4}, z) − G_x(1_{3}, z) − G_x(1_{4}, z) + G_x(0, z) = −z²(1 − x₁)(1 − x₂), à sommer sur les x avec x₃ = x₄ = 1, donc y = 2 : contribution −z².
- Contributions par support et par valeur de mesure :

| E | y = 0 | y = 1 | y = 2 | somme sur les x avec x_i = 1 pour i ∈ E |
|---|---|---|---|---|
| ∅ | 2 | 4 | 0 | 6 |
| {3} | 0 | −2z | −3z | −5z |
| {4} | 0 | z | 0 | z |
| {3, 4} | 0 | 0 | −z² | −z² |

  Pour E = {3}, une seule affectation du groupe 2 est faisable en y = 1 et en y = 2, et la somme du groupe 1 vaut −z(1 + y). Pour E = {4}, la somme du groupe 1 vaut z(2 − y).
- Total : H(1 + z) = 6 − 4z − z². Comme deg H ≤ 2, c’est une identité exacte ; en z = −1, H(0) = 6 + 4 − 1 = 9.

**Construire la déformation (section 3, p. 10 à 16).** Proposition 3.1 (p. 10). La proposition 3.1 exige r ≥ 2, R ≥ 32, Q ≥ 6R, D = r^{2Q}, 12D² ≤ M, 2Qr² ≤ N et 2e^{−R²/(8Q)} ≤ τ/(3r). Elle fournit alors, en temps polynomial pour r, Q, R, τ fixés, des formes de degré au plus R − 1 et toutes les données (i) à (iv).

- *Tableau auxiliaire et correction de petit rang (section 3.1, p. 10 à 12).* Étiquettes B = ([r] × [r])^Q, au nombre de D = r^{2Q} ; u = ((a_u(t), d_u(t)))_t, où a_u(t) est le groupe de la coordonnée et d_u(t) celui de la forme. Π_t échange les deux entrées de la paire t ; ces matrices symétriques commutent et Π_t² = I. On pose V = ∏Π_t et W = ½Σ(I − Π_t). V respecte les groupes à chaque nœud mais ne redonne pas les variables en T = 0. Base propre : pour une paire, e_aa et e_ab + e_ba (valeur propre +1, r(r + 1)/2 vecteurs), e_ab − e_ba (valeur propre −1, r(r − 1)/2 vecteurs) ; les produits tensoriels ψ forment une base orthogonale de ℚ^B à entrées dans {0, 1, −1}, avec Wψ = j(ψ)ψ et Vψ = (−1)^{j(ψ)}ψ, où j(ψ) compte les facteurs négatifs et suit la loi Bin(Q, p), p = (r − 1)/(2r). Avec μ = Qp, b = ⌊μ − (R − 1)/2⌋ et la fenêtre I₀ = {b, …, b + R − 1}, f est le polynôme de degré au plus R − 1 tel que f(j) = (−1)^j sur I₀ (formule de Lagrange explicite). La matrice A = V f(W) fixe tout vecteur de base dont le nombre de facteurs négatifs tombe dans la fenêtre I₀ ; la correction I − A est de rang au plus c, où c est le nombre de vecteurs de base exceptionnels, et elle se lit sur les c mesures ⟨ψ, ζ⟩, à coefficients entiers de norme ℓ₁ au plus D. Lemme 3.2 : c ≤ 2D·exp(−R²/(8Q)) (3.2), par la queue binomiale de l’annexe A avec h = R/4, et ((I − A)ζ)_u = Σ_{ψ exceptionnel} β_{u,ψ}⟨ψ, ζ⟩, β_{u,ψ} = (1 − (−1)^{j(ψ)} f(j(ψ)))ψ_u / ⟨ψ, ψ⟩ (3.3), le dénominateur étant une puissance de deux. Aucun calcul d’espace ligne n’est nécessaire.
- *Du désaccord creux au bas degré (section 3.2, p. 12 et 13).* Lemme 3.3 : si A[u, w] ≠ 0, l’ensemble E_{u,w} des nœuds où a_w(t) ≠ d_u(t) a au plus R − 1 éléments (3.4), car f(W) développé est une combinaison de produits d’au plus R − 1 échanges, qui ne font perdre la concordance des groupes qu’en ces nœuds. On pose φ_{u,w}(T) = ∏_{t ∈ E_{u,w}}(1 − T/t), qui vaut 1 en zéro et s’annule aux nœuds de désaccord, puis P_u(T; ζ) = Σ β_{u,ψ}⟨ψ, ζ⟩ + Σ A[u, w]φ_{u,w}(T)ζ_w (3.5) : P_u(0; ζ) = ζ_u, degré au plus R − 1, et en un nœud t, P_u ne lit que les coordonnées de son groupe et les c mesures.
- *Copies équilibrées du tableau (section 3.3, p. 13 à 16).* Chaque variable reçoit un horaire a_v ∈ [r]^Q, chaque facteur un horaire d_e ∈ [r]^Q, et l’incidence (e, v) l’étiquette (a_v, d_e). Lemme 3.4 : si 12D² ≤ M et 2Qr² ≤ N, on construit de façon déterministe des horaires avec c_u ≤ 2M/D incidences par étiquette et n_{t,g} ≤ 2N/r variables par groupe. Preuve (p. 14) : potentiels Φ = Σ(c_u − M/D)² et Ξ = ΣΣ(n_{t,g} − N/r)², avec EΦ ≤ 6M et EΞ ≤ QN pour des horaires uniformes ; on fixe les horaires un à un sans faire croître l’espérance conditionnelle de Φ/(6M) + Ξ/(QN), calculée exactement par énumération de K⁴ choix, K = r^Q. On prend h = max c_u copies du tableau, au plus hD ≤ 2M ≤ 6N positions, sans nouvelle variable booléenne : les copies d’un même X_v sont évaluées sur le même bit. La forme est L_{e,v}(T; X) = P_{u(e,v)}(T; ζ^{(j(e,v))}(X)). Chaque mesure ⟨ψ, ζ^{(j)}⟩ est scindée en ses r restrictions m_{t,j,ψ,g} aux groupes réels S_{t,g} = {v : a_v(t) = g} ; sans ce scindage, fixer une somme qui touche deux groupes les laisserait couplés. Au total rhc ≤ hDτ/3 ≤ 2τN mesures par nœud, de norme ℓ₁ au plus D.

**Paramètres et temps total (section 4, p. 16 à 18).** Pour un entier s ≥ 64 : r = s, Q = s⁴, R = s³, τ = s⁻⁶, D = r^{2Q} = s^{2s⁴} (4.1). La condition de queue se vérifie par e^{s²/8} ≥ (s²/8)⁷/7! ≥ 6s⁷. La construction vaut pour N ≥ N₀(s) = max{12D², 2Qr²} ; en dessous, recherche exhaustive en 2^{N₀(s)}·poly(N + m + 1), absorbée dans la constante. Ici q = ⌊3N/s⌋ et Σ_{j ≤ q} C(N, j)·2^j ≤ (N + 1)·2^{N(H₂(3/s) + 3/s)} par la borne d’entropie binaire. Les trois coûts exponentiels (tableau 1, p. 17) :

| Ce qu’on énumère | Ce qui le contrôle | Taux |
|---|---|---|
| supports E et sous-ensembles U ⊆ E | q/N ≤ 3R/Q = 3/s | H₂(3/s) + 3/s |
| uplets de mesures y | au plus 2τN mesures, valeurs dans [−D, D] | 2τ log₂(2D + 1) = O(log s / s²) |
| affectations d’un groupe | taille de S_{t,g} au plus 2N/r | 2/s |

Les taux s’ajoutent car les énumérations sont imbriquées : a_s = H₂(3/s) + 5/s + 2s⁻⁶·log₂(2s^{2s⁴} + 1) (4.2), et a_s = O(log s / s).

**Arithmétique exacte (section 4.1, p. 18 ; annexe B, p. 20 et 21).** Lemme 4.1 : les sommes groupées et les coefficients de Taylor tiennent sur des rationnels de O_s(N) bits, avec un dénominateur commun B_s^{3N} ; le système de Hermite a O_s(N) lignes et se résout avec des entiers de O_s(N² + N log(N + 1)) bits. La résolution emploie une élimination de Gauss sans fraction, dont les divisions sont exactes par l’identité de Sylvester sur les déterminants (même procédé que Bareiss 1968, que l’exposé ne cite pas), et la borne de Hadamard borne les mineurs. La matrice de Hermite a pour entrées C(d, j)·t^{d−j}.

**Annexe A (p. 19).** Preuve élémentaire de P(|Y − μ| ≥ h) ≤ 2e^{−2h²/Q} pour une somme de Q variables de Bernoulli : g″ ≤ 1/4, donc g(λ) ≤ λ²/8, puis inégalité de Markov avec λ = 4h/Q. C’est l’inégalité de Hoeffding (Hoeffding 1963), redémontrée sans être citée.

**Ce que l’exposé a simplifié, selon lui (« What was simplified », p. 18).** Il garde le remplacement spectral et la récupération de Taylor des sections 2 à 4 du manuscrit, mais seulement pour des formules de largeur trois à trois occurrences. Un seul entier s remplace l’optimisation, selon l’entrée, de plusieurs paramètres logarithmiques. Le développement orthogonal explicite (3.3) remplace la résolution dans l’espace ligne. Les données auxiliaires étant de taille fixe, leurs coefficients peuvent dépendre de s sans contrôle. La sparsification ordinaire de décision suffit. Le comptage exact reste un outil interne, car l’interpolation emploie additions et soustractions rationnelles, mais la conclusion n’est qu’un théorème de décision. Ni sparsification qui conserve le compte, ni solveur de systèmes polynomiaux creux, ni théorème de contraction de tenseurs.

**Usage de l’IA (p. 22).** L’auteur dit avoir interrogé Claude et ChatGPT pour simplifier les preuves, en visant seulement la réfutation de l’énoncé de base d’ETH sans optimiser les facteurs logarithmiques, puis avoir développé les preuves à la main et ajouté l’exemple.

## Ce que l’exposé laisse de côté

- **Plus faible que le manuscrit, sur quatre points.** (1) Taux : 2^{εn} pour chaque ε fixé, par une famille d’algorithmes ; le manuscrit annonce un seul algorithme en 2^{O_k(n log log n / √log n)} (fiche de la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution par déformation]]). (2) Problème : décision de 3-SAT ; le comptage exact n’est démontré que pour les 3-CNF à au plus trois occurrences par variable (proposition 1.4), car la sparsification employée ne conserve pas le compte. (3) Largeur : trois seulement, au lieu de toute largeur k fixée. (4) Espace : non borné dans l’énoncé. Il est en revanche déterministe, comme le manuscrit, et compté en opérations sur les bits.
- **Rien sur les limites.** L’exposé ne contient aucune borne inférieure, aucune discussion de l’optimalité de la queue binomiale, aucune question ouverte. Sa seule remarque de limite est locale : le degré de H dépasse en général le nombre de nœuds, si bien que les valeurs seules ne suffisent pas et qu’il faut des coefficients de Taylor (section 2.3, p. 7).
- **Ordres de grandeur, calcul du rédacteur à partir de (4.1) et (4.2), non donné par l’exposé.** Pour s = 64 : a₆₄ ≈ 0,357 (H₂(3/64) ≈ 0,273, 5/64 ≈ 0,078, terme de mesures ≈ 0,006), et log₂ N₀(64) ≈ 4,03·10⁸ : la recherche exhaustive de secours coûte 2^{N₀}. Pour s = 1 024 : a ≈ 0,034. Le taux est en outre appliqué à N ≤ (1 + 3C_η)n et non à n.
- `[Inférence]` Si l’on laissait s croître avec N sous la contrainte N ≥ 12D² = 12·s^{4s⁴}, on aurait s d’ordre (log N)^{1/4} au plus, donc un exposant d’ordre N·log log N / (log N)^{1/4}, moins bon que celui du manuscrit. L’exposé ne fait pas ce calcul. Avec R = s³ et Q = s⁴, R vaut s fois l’écart-type √Q du nombre de facteurs négatifs : c’est la contrainte décrite dans le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|blocage de l’écart-type]], et la constante 1/8 de (3.2) est celle du manuscrit, que le [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|cycle 89]] ramène à 1/2.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de l’exposé lue sur l’image (trois références, p. 22), complétée des outils classiques qu’il emploie sans les citer.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *The Exponential Time Hypothesis Is False* (manuscrit, révisé le 25 octobre) | 2026 | Source de la construction reconstruite (sections 2 à 4 du manuscrit ; annexe B.4 pour l’arithmétique exacte) | [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation\|résolution par déformation et interpolation]], [[3 - Veille OpenAI Math/openai-math-378\|famille 378]] |
| Russell Impagliazzo et Ramamohan Paturi, *On the complexity of k-SAT* | 2001 | Forme d’ETH employée (taux positif, p. 368) | à verser |
| Russell Impagliazzo, Ramamohan Paturi et Francis Zane, *Which problems have strongly exponential complexity?* | 2001 | Lemme 1.2 : sparsification de décision (corollaire 1, p. 523), seul résultat sur SAT admis sans preuve | [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement\|fiche 68, sparsification]] (sans fiche dédiée) · à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* (non cité par l’exposé) | 1963 | Queue binomiale de l’annexe A, redémontrée | non versé : outil classique, déjà au registre bibliographique |
| Erwin H. Bareiss, *Sylvester’s identity and multistep integer-preserving Gaussian elimination* (non cité par l’exposé) | 1968 | Élimination sans fraction de l’annexe B | non versé : outil classique |

En citant Impagliazzo et Paturi (2001) et Impagliazzo, Paturi et Zane (2001), l’exposé renvoie à des pages précises ; la méthode des espérances conditionnelles du lemme 3.4 n’est rattachée à aucune référence (le manuscrit, lui, cite Raghavan 1988).

## Ce qui avait échoué avant

L’exposé ne parle d’aucune tentative antérieure. Les algorithmes exponentiels connus pour 3-SAT et la lignée algébrique que cite le manuscrit sont rapportés dans la fiche de la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution par déformation et interpolation]] : tentatives arrêtées à un exposant linéaire, pas impossibilités démontrées.

## Ce que le carnet savait déjà

Recherche par les mots (`memoire.py mots`, 7 décembre 2026) :

- « remplacement spectral matrices d’échange » : seulement la famille 278, sans rapport.
- « sparsification occurrences bornées » : la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution par déformation]] et le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|blocage de l’écart-type]].
- « interpolation Hermite Taylor inclusion-exclusion » : la seule résolution par déformation.
- « Kintali » : le blocage de l’écart-type et le [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|cycle 89]], qui le citent comme non lu ou lu par recherche de termes.
- « espérances conditionnelles horaires équilibrés » : aucune fiche avec tous les mots ; les plus proches sont le blocage, le cycle 89, la résolution par déformation et la famille 378.
- `rg -i` sur « Kintali » et sur l’exposé voisin d’O’Donnell (2026) dans `fiches/` : les deux fiches du 7 décembre seulement.

Recherche par le sens (`mots_sens.py`, -k 10) :

- « Comment décider 3-SAT en temps 2^{εn} pour tout ε fixé en séparant les variables en groupes ? » : fiche 11, fiche 01, fiche 64 (recollement des blocs), famille 378, veille CIKP 2008, blocage de l’écart-type, résolution par déformation, fiche 69.
- « Comment remplacer une permutation par un polynôme de bas degré qui la corrige sur quelques directions exceptionnelles ? » : méthode polynomiale, résolution par déformation, IP = PSPACE, familles 200 et 127, parité hors de AC⁰[p] ; aucune fiche sur le remplacement spectral lui-même.
- « Comment retrouver la valeur en zéro d’un polynôme à partir de coefficients de Taylor en quelques points entiers ? » : blocage de l’écart-type (section T1, Barvinok), résolution de Riemann, familles 068, 159 et 004, fiche 69.

Lues en entier : la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution par déformation]], la [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11]], les parties « Questions et réponses », « Ce qui manquait » et « Ce que le carnet savait déjà » du [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|blocage de l’écart-type]], le [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|cycle 89]] jusqu’à « Provenance », le [dossier P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md). Lus en tête : [[3 - Veille OpenAI Math/openai-math-378|famille 378]], [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement|fiche 68]], [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|fiche 64]], [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]].

Bilan.

- Le carnet connaissait la construction du manuscrit (déformation, conception (r, τ, D), Taylor, Hermite) et sa borne en n·(log log n)²/√log n, mais seulement en aperçu : la résolution par déformation ne décrit ni la matrice V f(W), ni les vecteurs propres tensoriels, ni l’extraction des coefficients par inclusion-exclusion sur des valeurs booléennes.
- Le blocage de l’écart-type et le cycle 89 décrivent déjà le tableau ([r] × [r])^Q, la condition 12D² ≤ M et la queue binomiale, à partir du TeX du manuscrit. Le cycle 89 montre que l’ordre de l’exposant est forcé dans ce modèle.
- Le dossier P avait lu cet exposé par recherche de termes et l’avait résumé correctement sur l’essentiel (mêmes objets, 2^{εn}, aucune borne inférieure). Le carnet ne savait pas que l’exposé est une preuve complète du seul théorème de décision, à paramètres constants, avec un exemple entièrement calculé.

## Sources

- Shiva Kintali, *A simplified proof of ETH is false*, 26 octobre 2026, 22 pages, [PDF](https://shivakintali.github.io/papers/ETH.pdf), copie locale `bibliotheque/12-comptage-sat-et-codage-d-index/kintali-2026/` `[lu : pages 1 à 22 sur l’image, en entier]`.
- OpenAI, *The Exponential Time Hypothesis Is False*, révision du 25 octobre 2026 `[lu à travers la fiche de la résolution par déformation ; non relu pour cette fiche]`.
- Impagliazzo et Paturi (2001), Impagliazzo, Paturi et Zane (2001) `[non lus : cités par l’exposé, pages données par lui]`.
- Hoeffding 1963, Bareiss 1968 `[non lus : rapprochés par le rédacteur]`.

## Non vérifié

- La justesse de la preuve : seul l’exemple de la section 2.4 a été recalculé à la main (tableaux et H(1 + z) = 6 − 4z − z² confirmés). Les lemmes 3.2 à 3.4 et 4.1 sont rapportés, pas contrôlés.
- La fidélité de l’exposé au manuscrit : l’exposé l’affirme pour les sections 2 à 4 du manuscrit ; non comparé ligne à ligne.
- Les ordres de grandeur pour s = 64 et s = 1 024 et l’inférence sur s croissant sont des calculs du rédacteur.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?]] (reprend le remplacement spectral et la récupération de Taylor du manuscrit, restreints à la décision de 3-SAT avec des paramètres fixés par un seul entier, que résume)
- éclaire : [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement|Autoriser un modèle dans plusieurs feuilles réduit-il le prix de la sparsification ?]] (illustre la limite du recouvrement : sa sparsification de décision, dont les branches partagent des modèles, ne conserve que le verdict, d'où un théorème de décision seulement, distinction étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Découper en feuilles clairsemées en conservant le verdict|Découper en feuilles clairsemées en conservant le verdict]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md`](../../../fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md)
