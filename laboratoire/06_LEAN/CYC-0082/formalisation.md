<!-- CYC-0082, formalisateur (n'a participé ni aux explorations ni à la démonstration). Session Claude (Opus 5.5), 2 décembre 2026. Formalisation mathématique, pas de Lean compilé. Rien déposé au registre. -->

# CYC-0082 · Formalisation mathématique des énoncés

Renvois : « S l. » = `01_PROBLEM/cycle-0082/spec.md`, « L l. » = `02_LITERATURE/CYC-0082-sources.md`, « D l. » = `05_PROOFS/DRAFTS/CYC-0082.md`. Sources externes : [BM] arXiv 2604.22742 v2 ; [OD] O'Donnell, arXiv 2105.10386 ; [BGWŽ] arXiv 1907.04383 v3 ; [AHM] arXiv 2511.21450 (D l.21–23, L l.15–17).

Statuts : **[I]** démontré dans D sans prémisse externe ; **[I+calc]** démontré avec une vérification finie exhaustive exécutée par le programme (QUALITY_GATES l.26) ; **[S : x]** déduit de la source x ; **[C : x]** conditionnel à x ; **[M]** mesuré ; **[P]** piste non démontrée.

## 1. Objets

- **Cube.** Q_n = {0,1}ⁿ, n ≥ 1 ; e_i, x ⊕ e_i, |x|, ¬x. Pour S ⊆ [n], 1_S est l'indicatrice et f(S) := f(1_S) (D l.51).
- **Le couple** (S l.9, D l.39). A = (a1, …, a6) = (00111, 01011, 01100, 01101, 10001, 10010) ⊆ Q₅, dans cet ordre ; OU₅ = Q₅ ∖ {00000} ; A ⊆ OU₅. Une matrice est M ∈ Aⁿ (n colonnes) ; sa ligne j ∈ [5] est M_j ∈ Q_n. Si le type t apparaît c_t fois : R₁ = c₅ + c₆, R₂ = c₂ + c₃ + c₄, R₃ = c₁ + c₃ + c₄, R₄ = c₁ + c₂ + c₆, R₅ = c₁ + c₂ + c₄ + c₅ (D l.41).
- **Polymorphisme** (S l.10). f : Q_n → {0,1} avec ∀M ∈ Aⁿ, ∃j ∈ [5], f(M_j) = 1.
- **Symétrie** (S l.11, D l.39). Polymorphisme **plié**, ∀x f(¬x) = 1 − f(x), et **idempotent**, f(0ⁿ) = 0 ; f(1ⁿ) = 1 s'en déduit. Sym_n est l'ensemble des symétries d'arité n ; Sym = ⊔_{n≥1} Sym_n. Sym₀ = ∅, car ¬x = x sur Q₀.
- **Gabarit** (D l.43). 𝔸 = ({0,1} ; A, ≠, {0}, {1}), 𝔹 = ({0,1} ; OU₅, ≠, {0}, {1}) ; l'identité est un homomorphisme 𝔸 → 𝔹. **fiPCSP(A, OU₅) := PCSP(𝔸, 𝔹)**, identification rapportée d'AHM §2 (L l.169).
- **Minion** ([BM] p.8, L l.67 ; D l.45). Pour π : [n] → [m] quelconque, f^π(y) = f(y_{π(1)}, …, y_{π(n)}), d'arité m. Une coordonnée i est **fictive** si Inf_i = 0 sous μ_{1/2}, c'est-à-dire si f ne dépend pas de x_i.
- **Applications 2-à-1** (L l.69). T_n = {π : [2n] → [n] : ∀i, |π⁻¹(i)| = 2}, |T_n| = (2n)!/2ⁿ ; Pr_π est la loi uniforme sur T_n. Le **mineur 2-à-1 aléatoire** de f d'arité 2n est f^π, π ∼ U(T_n). Toute π ∈ T_n est surjective.
- **Lois** (L l.59–61). μ_pⁿ(x) = p^{|x|}(1 − p)^{n−|x|}, p ∈ [0,1] ; Φ_n(x) = 1/((n+1)·C(n,|x|)) = ∫₀¹ μ_pⁿ(x) dp. Φ est donc un mélange de lois produit. **Attention :** D écrit aussi μ_q(f) pour E_{x∼μ_q}[f(x)] = Pr[f = 1] (D l.57) ; Pr_{|x|=k} désigne la loi uniforme sur la tranche k.
- **Influences** ([BM] p.9, L l.53–63 ; [OD] déf. 2.13). Inf_i^Ω[f] = E_{x∼Ω_n}[(f(x) − f(x ⊕ e_i))²] = Pr_{x∼Ω_n}[f(x) ≠ f(x ⊕ e_i)] pour f à valeurs {0,1}, **sans facteur 4** (L l.145). I^Ω[f] = Σ_i Inf_i^Ω[f] ; MaxInf^Ω[f] = max_i Inf_i^Ω[f] ; Inf^{(p)} := Inf^{μ_p} ; sans indice, Inf := Inf^{(1/2)} et I := I^{(1/2)}. On a Inf_i^Φ = ∫₀¹ Inf_i^{(p)} dp ([BM] prop. 2.3, Owen). Passage à ±1 (D l.138) : F = (−1)^f, z = (−1)^x ; Inf_i[F] := Pr[F(z) ≠ F(z^{⊕i})] = Inf_i[f] ; F̂(S), Var F = 1 − F̂(∅)², W^{>k}[F] = Σ_{|S|>k} F̂(S)².
- **Famille raisonnable** ([BM] p.17, L l.88–95). Ω = (Ω_n)_{n≥1} raisonnable si (1) Ω_n(x) ne dépend que de |x| ; (2) ∃C > 0 ∀n ∀x ∈ Q_{2n}, |x| pair ⇒ PB^Ω_{2n}(x) ≥ C·Ω_{2n}(x), où PB^Ω_{2n}(x) = E_π Pr_{y∼Ω_n}[x = y∘π] ; (3) ∀ε > 0 ∃[α, β] ⊆ [0,1] ∃λ ∈ (0,1) ∃N ∀n ≥ N : masse ≥ 1 − ε sur les poids de [αn, βn], masse de chaque tranche < ε, rapports Ω_n(k±1)/Ω_n(k) et Ω_{n±1}(k)/Ω_n(k) dans (λ, 1/λ) pour k ∈ [αn, βn]. [BM] prop. 3.7 : μ_p (p ∈ (0,1)) et Φ sont raisonnables.
- **Condition 2-à-1 aléatoire** ([BM] p.16, L l.71–73). Pour un minion 𝓜 : **R2A(𝓜)** ⟺ ∃C > 0 ∃τ > 0 ∃Sel (∀f ∈ 𝓜, Sel(f) ⊆ [ar f]) tels que (1) ∀f ∈ 𝓜, |Sel(f)| ≤ C ; (2) ∀n ≥ 1 ∀f ∈ 𝓜 d'arité 2n, Pr_{π∼U(T_n)}[π(Sel f) ∩ Sel(f^π) ≠ ∅] ≥ τ.
- **Conjecture Rich 2-to-1** ([BM] annexe E.1, conj. 1, L l.129–137). Label Cover biparti à contraintes 2-à-1, « riche » au sens de BGS23 : pour tout sommet gauche, une contrainte adjacente uniforme suit la loi uniforme sur T_n. **RICH** : ∀ε ∈ (0,1), Gap-Rich-2-to-1_n[1, ε] est NP-difficile « pour n assez grand ». Je lis : ∃n₀(ε) ∀n ≥ n₀.
- **Objets propres à D.** X_k (D l.74) ; Maj_n (n impair) ; M(a,b)(x, y) = [|x| + b − |y| ≥ (n+1)/2], n = a + b impair, puis M(a,b)(0^a, 0^b) := 0 et M(a,b)(1^a, 1^b) := 1 (D l.115) ; seuil linéaire f = [Σ w_i x_i ≥ θ], w ∈ ℝⁿ, θ ∈ ℝ, W_P = Σ_{w_i>0} w_i, W_N = Σ_{w_i<0} w_i, w_max = max |w_i| (D l.109) ; f **cyclique** : f(x∘ρ) = f(x) pour la rotation ρ de [m] ; f **bloc-symétrique (L+1, L)** d'arité 2L + 1 : invariante par permutation à l'intérieur de chacun des deux blocs (D l.191) ; **fonction du poids** : f(x) ne dépend que de |x| ; **unate** ([BM] p.5) : chaque coordonnée est croissante ou décroissante ; ρ(Ω_j ; ∏_{i≠j} Ω_i) : corrélation maximale de Mossel entre la ligne j et les quatre autres d'une colonne de loi q sur A (non définie dans D).

## 2. Énoncés

### Inconditionnels (D)

- **É0.1** (D l.43) [I] Pour tout n ≥ 1, Pol(𝔸, 𝔹)_n = Sym_n. Le nom « fiPCSP » relève de [S : AHM §2, non relu par D].
- **É0.2** (D l.45) [I] ∀n, m ≥ 1 ∀π : [n] → [m] ∀f ∈ Sym_n, f^π ∈ Sym_m. Si π : [n] ↪ [m] est une injection, alors ∀p ∀i ∈ [n] Inf^{(p)}_{π(i)}[f^π] = Inf^{(p)}_i[f], et les coordonnées hors de π([n]) ont une influence nulle. D le dit des lois produit ; c'est vrai aussi pour Φ, par mélange.
- **É1 · Lemme 1** (D l.51) [I] ∀n ≥ 1 ∀f ∈ Sym_n ∀(S₁, S₂, S₃) partition de [n] (parties vides permises) : ¬(f(S₁) = f(S₂) = f(S₃) = 1). Forme équivalente pour f pliée et idempotente : ∀S, T ⊆ [n] disjointes, f(S) = f(T) = 1 ⇒ f(S ∪ T) = 1.
- **É2 · Lemme 2** (D l.57) [I] ∀n ≥ 1 ∀k ∈ ℤ avec 4n/9 ≤ k ≤ n/2 ∀f ∈ Sym_n : Pr_{|x|=k}[f = 1] ≥ 1/5 et Pr_{|x|=n−k}[f = 1] ≤ 4/5. ∀q ∈ [4/9, 1/2] : E_{μ_q} f ≥ 1/5 et E_{μ_{1−q}} f ≤ 4/5. La forme en tranches est vide pour n ∈ {1, 3, 5, 7}, faute d'entier k ; la forme produit vaut toujours.
- **É2′ · Certificat dual** (D l.61) [I] ∀n ∀M ∈ Aⁿ, max_j R_j ≥ 4n/9, avec y = (3, 2, 2, 1, 1)/9. La borne est atteinte en loi par s(4/9) = (1, 1, 3, 0, 2, 2)/9. det [A ; 1] = −1 (recalculé ici).
- **É3 · Proposition 3** (D l.65) [I] ∀n impair ≥ 1 : Maj_n ∈ Sym_n ⟺ n ∈ {1, 3, 5, 7}. ∀n pair ≥ 2 : aucune fonction pliée ne dépend que de |x|. **É3′** (D l.69) [I] ∀m, k impairs : si Sym_m ne contient aucune fonction du poids, Sym_{km} n'en contient pas. Les prémisses « aucune à l'arité m » sont [M] pour m impair de 9 à 59 (voir l'écart 6).
- **É4 · Proposition 4** (D l.73–87) [I ; le décompte des 20 triplets du cas (i) est fait à la main et refait par le programme] ∀k ≥ 1 : X_k ∈ Sym_{k+3}, X_k n'est pas unate, et ∀p ∈ [0,1] Inf^{(p)}_{x_i} = 1 − (1−p)^{k+2} − p^{k+2}, Inf^{(p)}_{y_i} = (1−p)^{k+2} + p^{k+2} (pour k = 1 aussi). D'où I[X_k] = 3 + (k−3)/2^{k+1} et I^Φ[X_k] = 3 + 2(k−3)/(k+3) < 5. sup_k I[X_k] = 97/32, atteint en k = 4 et k = 5.
- **É5 · Proposition 5** (D l.93) [I] (a) ∀j ∈ [4], la j-ième lettre d'un mot de A est fonction des quatre autres lettres ; pour la 5ᵉ lettre, c'est vrai sur supp q ⟺ q(a3)·q(a4) = 0. Si, sous q, une ligne j ≤ 4 n'est pas constante, alors ρ(Ω_j ; ∏_{i≠j} Ω_i) = 1 (voir l'écart 7). (b) ∀b₁, b₂, b₃ ∈ A, b₁ ⊕ b₂ ⊕ b₃ ≠ 11111 ; a4 ⊕ a6 = 11111 ; a1 ⊕ a2 ⊕ a3 = 00000. (c) ∀r ≥ 2 ∀s ≥ 2 ∀f : Q_{r+s} → {0,1} avec f(x, y) = 1 ⊕ x₁ ⊕ … ⊕ x_r pour tout y ∈ Q_s non constant : r pair ⇒ f n'est pas pliée ; r impair ≥ 5 ⇒ f ∉ Sym.
- **É6 · Proposition 6** (D l.101) [I] Forme quantifiée : ∀C, τ > 0 ∀Sel ∀m > 2C²/τ ∀f ∈ Sym_m cyclique, la condition (2) échoue pour g = f augmentée de m coordonnées fictives, d'arité 2m. Donc R2A(Sym) ⇒ toute symétrie cyclique a une arité ≤ 2C²/τ. Contraposée : ∀m₀ ∃m ≥ m₀ avec une symétrie cyclique d'arité m ⇒ ¬R2A(Sym). Remarques [I] : aucune fonction pliée d'arité paire n'est cyclique ; une symétrie cyclique d'arité km en donne une d'arité m.
- **É7 · Théorème 7** (D l.109) [I] ∀n ≥ 1 ∀w ∈ ℝⁿ ∀θ ∈ ℝ : [w·x ≥ θ] ∈ Sym_n ⇒ w_max ≥ W_P/63. Si de plus w ∈ ℤⁿ et ∀i |w_i| ≤ W : |{i : w_i ≠ 0}| ≤ 126·W.
- **É8 · Théorème 8** (D l.117) [I+calc] ∀a, b ≥ 0 avec a + b impair ≥ 3 : M(a,b) ∈ Sym_{a+b} ⟺ (a, b) ∈ 𝓛₁₈ (liste de D l.118) ; max_{𝓛₁₈}(a + b) = 13. Les cas (i) à (iii) sont démontrés pour toute taille ; le cas (iv) (a ≤ 7, b ≤ a + 1, n ≤ 15) est une vérification finie. Contrôle du formalisateur : une énumération indépendante des compositions, pour toutes les arités impaires de 3 à 15, rend exactement les 18 couples.
- **É9.1 · Étape 1, forme ponctuelle** (D l.137–138) [S : OD, « KKL Edge-Isoperimetric Theorem », §9.6 p.267 ; Poincaré p.52]. ∀n ∀f ∈ Sym_n : MaxInf[f] ≥ g(I[f]), où g(t) = 9t⁻²·9^{−t}. Seuls le pliage (E F = 0, Var F = 1) et I[f] ≥ 1 servent. La conséquence uniforme est conditionnelle : (∀f ∈ Sym, I[f] ≤ K) ⇒ ∀f ∈ Sym, MaxInf[f] ≥ δ₀(K) := g(K), car g décroît sur ]0, ∞[.
- **É9.1′ · Variante de Friedgut** (D l.140) [S : OD thm 9.28 p.268, prop. 3.2 p.69 ; C : I ≤ K] MaxInf[f] ≥ (1/16)·K⁻²·9^{−⌈2K⌉}.
- **É11 · Point 1** (D l.158–160) [I] ∀f pliée ∀p ∀i : Inf^{(p)}_i[f] = Inf^{(1−p)}_i[f]. [S : formule de Russo–Margulis, non citée] f ∈ Sym croissante ⇒ I^Φ[f] = 1. [P] I^Φ ≤ K ⇒ (H1) sous Φ.

### Externes, conditionnels ou mesurés

- **É9.2 · Étape 2** (D l.142) [S : BM cor. 3.8, conséquence du lemme 3.6 et de la prop. 3.7 ; preuve en annexe A, lue seulement en partie par le bibliothécaire, L l.261]. Instance λ = 1/4, p = 1/2, δ = δ₀ : ∃N, γ, τ > 0, fonctions de δ₀ seul, donc de K seul, tels que ∀n ∀f : Q_{2n} → {0,1} quelconque, [2n ≥ N ∧ I[f] ≤ γ·2n] ⇒ ∀i ∈ [2n] (Inf_i[f] ≥ δ₀ ⇒ Pr_π[Inf_{π(i)}[f^π] ≥ τ] ≥ τ). Ces constantes ne sont pas explicites (L l.147).
- **É9.3 · Étape 3** (D l.144–148) [I, sous É9.1 et É9.2] Voir le §3.
- **É9.4 · Étape 4** (D l.150) [S : BM thm 3.4, d'après BGS23, preuve en annexe E] Pour tout gabarit (𝔸, 𝔹) : R2A(Pol(𝔸, 𝔹)) ⇒ (RICH ⇒ PCSP(𝔸, 𝔹) NP-difficile).
- **É9 · Remarques** (D l.152). (1) [I] (∀f ∈ Sym d'arité paire, I[f] ≤ K) ⇒ (∀f ∈ Sym, I[f] ≤ K), par É0.2. (2) et (3) sont méta (« dans cette preuve », « aucune famille connue ») et ne se formalisent pas en énoncés.
- **É10 · Point 4** (D l.191) [S : BGWŽ thm 4 ; M] BLP+AIP résout PCSP(𝔸, 𝔹) ⟺ ∀L ≥ 1, Sym_{2L+1} contient une fonction bloc-symétrique (L+1, L). Donc [∄f ∈ Sym₁₇ bloc-symétrique (9, 8)] ⇒ BLP+AIP ne résout pas fiPCSP(A, OU₅). La prémisse entre crochets est **[M]** : UNSAT par CaDiCaL et par le DPLL du programme, sans certificat.
- **C2** (D l.209) conjecture : ∃K ∀n ≥ 1 ∀f ∈ Sym_n, I[f] ≤ K. Forme forte : K = 97/32. Appuis : max I = 23/8 et 3 aux arités 5 et 6 [I+calc, énumération complète] ; 97/32 à l'arité 7 [M, UNSAT non certifié pour 98/32].
- **Tableaux** (D l.164–179, 199–203). Chaque témoin SAT recontrôlé est un fait fini, ∃f ∈ Sym_n avec MaxInf[f] = v [I+calc]. Son optimalité est [M] dès l'arité 7.

## 3. Énoncé principal (théorème 9, D l.133)

**Implication formelle.** Soit K ∈ ℝ. Notons C2_K : ∀n ≥ 1 ∀f ∈ Sym_n, I[f] ≤ K.

- **(M0)** [I] C2_K ⇒ K ≥ 1, puisque la projection appartient à Sym₁ avec I = 1.
- **(M1) KKL** [É9.1] C2_K ⇒ ∀f ∈ Sym, MaxInf[f] ≥ δ₀ := 9K⁻²9^{−K} > 0.
- **(M2) Cor. 3.8** [É9.2] Il existe N, γ, τ, fonctions de K, avec la propriété de préservation pour δ₀.
- **(M3) Sélection** [I] τ' := min(τ, δ₀) ; N' := max(N, ⌈K/γ⌉) ; Sel(f) := {i : Inf_i[f] ≥ τ'} si ar f ≥ N', et [ar f] sinon. Alors C2_K ∧ (M1) ∧ (M2) ⇒ R2A(Sym), avec pour témoins C := max(N' − 1, ⌊K/τ'⌋) et τ'.
- **(M4) Gabarit** [É0.1] Sym = Pol(𝔸, 𝔹).
- **(M5) Thm 3.4** [É9.4] R2A(Pol(𝔸, 𝔹)) ⇒ (RICH ⇒ PCSP(𝔸, 𝔹) NP-difficile).

**Conclusion.** (∃K, C2_K) ∧ RICH ⇒ PCSP(𝔸, 𝔹) NP-difficile. Le nom fiPCSP(A, OU₅) demande en plus AHM §2. Prémisses externes nommées : KKL [OD §9.6] (ou OD thm 9.28 avec prop. 3.2), [BM] cor. 3.8, [BM] thm 3.4, et RICH comme hypothèse de complexité. Ce que D démontre en propre : (M0), (M3), (M4), le passage à ±1 et le calcul E F = 0 de (M1).

**Pour le niveau 4.**

- **Règle de procédure.** QUALITY_GATES l.14 exige une cible Lean figée avant la démonstration. La démonstration existe déjà et S l.38 vise le niveau 3 : le niveau 4 demanderait donc un nouveau cycle, ou une décision explicite de la direction.
- **Cible réaliste.** Il s'agit de l'implication jusqu'à R2A, en arithmétique finie. Les influences uniformes et les probabilités sur T_n sont des rapports d'entiers (comptes sur Q_n et sur T_n). Esquisse de déclaration :
  `theorem cyc82 (hKKL : KKLq) (hCor : Cor38demi) (K : ℚ) (hC2 : ∀ n f, IsSym f → totalInf f ≤ K) : R2A IsSym`.
  Ici `KKLq` est la forme qualitative « ∀K ≥ 1 ∃δ > 0 ∀n ∀F : Q_n → Bool équilibrée, I[F] ≤ K → MaxInf F ≥ δ », qui suffit à la chaîne et évite les puissances réelles. `Cor38demi` est l'instance p = 1/2 du corollaire 3.8, quantifiée « ∀δ > 0 ∃N γ τ > 0 ∀n f… ». L'auditeur devra vérifier que `KKLq` et `Cor38demi` sont des conséquences fidèles d'[OD] et de [BM], et non des renforcements.
- **Hors de portée.** Le théorème 3.4 et RICH ne se formalisent pas : NP-difficulté et réductions polynomiales n'existent pas dans Mathlib. La cible s'arrête à R2A, et (M5) reste une prémisse citée.
- **Bibliothèques.** Le projet du laboratoire (Lean 4.24, Std seul, README de 06_LEAN) n'a pas Mathlib. La copie locale de Mathlib (`~/pequalnp-proofs`, Lean 4.36, révision du 16 novembre 2026), parcourue par recherche de texte, contient la dualité et l'orthogonalité des caractères des groupes abéliens finis (`Analysis/Fourier/FiniteAbelian`), Kruskal–Katona, Harris–Kleitman, le théorème des quatre fonctions et LYM. Elle ne contient **ni influences, ni base de Walsh sur le cube, ni lemme de Bonami ou hypercontractivité, ni KKL, ni Friedgut, ni Russo–Margulis**. Prouver KKL demanderait la base de Walsh et Parseval sur Q_n (adaptables des caractères de (ℤ/2)ⁿ), la décomposition de Fourier des influences et la proposition 3.2 d'OD, Bonami (hypercontractivité (2, 4)), puis KKL. C'est un chantier séparé. Le lemme 3.6 de BM (annexe A, 71 pages au total, non lue en entier) est encore plus loin.
- **Énoncés finis.** É1, É3, É5, É6, É7 se prouvent sans analyse. É2 se prouve par comptage sur les tranches, et É4 par cas finis plus une algèbre de polynômes en p. Pour É8 (iv), il faut énumérer environ 10⁶ couples de compositions : `decide` dans le noyau risque d'être trop lent, et `native_decide` ajoute l'axiome `Lean.ofReduceBool`, que `verifier.py` refuse (trois axiomes admis).

## 4. Écarts

1. **Constante numérique.** D l.140 annonce « δ₀ ≥ 1,3·10⁻³ si K = 97/32 ». Recalcul : 9K⁻²9^{−K} ≈ 1,254·10⁻³ < 1,3·10⁻³. L'inégalité est fausse, l'arrondi « ≈ 1,3·10⁻³ » de D l.183 est acceptable. L'écart est sans effet logique. La variante de Friedgut donne ≈ 1,4·10⁻⁹.
2. **L'étape 1 est ponctuelle.** MaxInf[f] ≥ g(I[f]) vaut pour toute symétrie, sans C2 (É9.1). C2 n'apporte que l'uniformité. L'expression « le cas sans biais » (D l.138) est ambiguë, car elle peut désigner la loi uniforme ou E F = 0 ; les deux tiennent ici. Le bibliothécaire présentait (H1) comme « la première étape qui reste à prouver » (L l.223) ; D la déduit de (H2) bornée. C'est un apport de D, absent des sources du cycle.
3. **Prémisses hors du dossier de sources.** [OD] (KKL non numéroté, thm 9.28, prop. 3.2, Poincaré) et [BGWŽ] thm 4 n'ont été lus que par le démonstrateur (D l.22–23). Le bibliothécaire ne cite O'Donnell que « de mémoire » (L l.194, l.276). Ces énoncés sont recopiés de D et non recontrôlés ici.
4. **Identification fiPCSP(A, OU₅) = PCSP(𝔸, 𝔹).** Elle est rapportée (L l.169), mais non relue par D (D l.43). La conclusion sur PCSP(𝔸, 𝔹) n'en dépend pas ; son nom, si.
5. **RICH.** C'est la formulation de BM d'après BGS23, plus forte que la richesse de BKM21 (L l.137). Le quantificateur « pour n assez grand » est implicite. Le théorème 3.4 n'utilise qu'une instance (ε, n) qui dépend de (C, τ), donc de K, ce qu'aucun texte du cycle n'explicite. La conjecture n'est pas démontrée (L l.139).
6. **Convention de statut des calculs finis.** D l.15 compte les vérifications finies du programme comme démonstration (É8 (iv), É4 (i)). Pourtant, D l.69 classe en « mesuré » l'énumération DPLL complète des fonctions du poids aux arités 9 à 29, et D l.212 qualifie l'arité 7 d'« exacte » sur un UNSAT non certifié. Il faut une seule règle : exhaustivité établie ⇒ fait fini prouvé (QUALITY_GATES l.26), et solveur sans certificat ⇒ mesure.
7. **Proposition 5 (a).** L'expression « c'est-à-dire pour toute loi dont le support n'est pas contenu dans {a3, a4} » est fausse pour une loi de Dirac sur a1, a2, a5 ou a6 : toutes les lignes sont alors constantes et ρ n'est pas égal à 1. La condition juste : |supp q| ≥ 2 et supp q ≠ {a3, a4}. La corrélation ρ de Mossel n'est pas définie dans D. L'écart est sans effet sur s(q).
8. **Proposition 6.** L'hypothèse « impaires » ne sert pas dans la preuve ; elle est seulement cohérente avec la remarque sur les arités paires. « Arbitrairement grandes » se lit ∀m₀ ∃m ≥ m₀. La forme quantifiée d'É6 est plus forte et plus utile.
9. **Théorème 8, notation.** « M(0,0) = 0, M(1,1) = 1 » (D l.115) confond paramètres et entrées. Il faut lire M(a,b)(0^a, 0^b) et M(a,b)(1^a, 1^b). La restriction n ≥ 3 écarte (1,0) et (0,1) ; or M(0,1), une fois corrigée, est la projection, qui est une symétrie.
10. **Proposition 4.** Les formules « pour k ≥ 2 » valent aussi pour k = 1 : I = 5/2 et I^Φ = 2.
11. **Point 1.** Le 36K de l'esquisse est lâche : l'inégalité de Markov sur une fenêtre de longueur 1/9 donne 18K. L'esquisse reste [P], le KKL p-biaisé n'ayant pas été relu.
12. **Point 4.** La mention « déduit de la source » (D l.191) dépend d'une prémisse [M] non certifiée. AHM annexe A.1 donnerait la même conclusion (L l.205), mais D ne l'a pas relue.
13. **Écart entre l'énoncé et la démonstration.** S l.13 et S l.20 demandent les lois biaisées et Shapley ; l'énoncé principal ne porte que sur μ_{1/2}, et Φ reste [P]. R4 (S l.21) est rempli par sa troisième branche, l'« énoncé le plus fort démontré » : aucune des trois hypothèses n'est établie à toute arité. R2 et R3 (S l.19–20) sont renvoyés à l'expérience, et D l.239 cite 46 816 solutions à l'arité 6 sans lien avec R2. Parmi les exemples limites, Maj₃ et la symétrie qui atteint l'affectation fixante ⌈n/2⌉ ne sont pas traités dans D.
14. **Portée.** D l.245 attribue la croissance 3, 3, 4, 4, 5 à des majorités signées « (B) » sans le démontrer. « Le blocage se ramène à C2 » ne vaut que pour la méthode par l'influence uniforme, pas pour le critère d'AHM.
15. **Tacites.** L'arité 0 est exclue d'office (Sym₀ = ∅). Pour une fonction d'arité impaire, Sel est défini mais la condition (2) ne la regarde pas. Dans (M3), si 2n ≥ N' > n, l'événement voulu est certain, puisque Sel(f^π) = [n].

## 5. Non couvert

- R2, R3, R6 et le programme `cyc0082.py` ne sont pas relus.
- Les preuves de KKL, du thm 9.28 d'O'Donnell, du lemme 3.6, du corollaire 3.8 et du théorème 3.4 de BM, du thm 4 de BGWŽ et d'AHM §2 ne sont pas vérifiées.
- Les contrôles du formalisateur sont ponctuels, faits par un script hors dépôt : δ₀ ; det [A ; 1] = −1 ; les 18 couples d'É8 pour n ≤ 15 ; X₁, X₂, X₃ symétries pliées et idempotentes, d'influences totales 5/2, 23/8 et 3.
- Aucun Lean n'est écrit ni compilé.
