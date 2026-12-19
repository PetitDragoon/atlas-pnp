# CYC-0079 · Démonstration

Statut : preuve sur papier, rédigée à partir de l'énoncé de `spec`. Aucun calcul ni aucune compilation Lean n'a été exécuté. **Cité, non refait** : la preuve de CYC-0078 et son statut C-472, ainsi que l'`#eval` de la table par la direction. Tout le reste est démontré ici.

## 0. Codage et notations

U = {0, …, n−1}. Un point est x : U → {vrai, faux}, et S(x) = {i : xᵢ = vrai} est son support. On confond x et S(x) : on écrit f(X) pour X ⊆ U, ∅ pour le point tout faux et U pour le point tout vrai. Le **poids** w(x) = |S(x)| est le nombre de coordonnées vraies. **Table** : R(r, c) est vrai ssi r = c, ou r = 4 et c ∈ {2, 3}. Les lignes r = 0..4 valent donc 1000, 0100, 0010, 0001, 0011. Pour r < 4, le second disjoint est faux. Pour r = 4, on a c ≤ 3 < 4. Colonne c de M : i ↦ R(M(i), c).

**L2 (quadruplet → matrice).** Soient S₀, S₁, S₂, S₃ ⊆ U de réunion U, avec S₀, S₁ et S₂ ∪ S₃ deux à deux disjoints. Posons M(i) = 0 si i ∈ S₀ ; 1 si i ∈ S₁ ; 4 si i ∈ S₂ ∩ S₃ ; 2 si i ∈ S₂ ∖ S₃ ; 3 si i ∈ S₃ ∖ S₂. Ces cas sont exhaustifs (couverture) et exclusifs (disjonction). Pour chaque cas, la ligne choisie a un 1 exactement aux indices c tels que i ∈ S_c. La colonne c est donc l'indicatrice de S_c. Avec (P), **suffit** : f(S₀), …, f(S₃) ne sont pas toutes égales. En particulier, trois valeurs fausses forcent la quatrième à vrai. Comme les valeurs sont booléennes, une valeur ≠ faux vaut vrai.

## 1. Cas n = 0

U est vide. Pour la M vide, les quatre colonnes sont la fonction vide (extensionnalité), donc les quatre valeurs sont égales, contre (P). La conclusion suit par l'absurde, sans (N) ; c'est la seule voie, « ∃ i ∈ ∅ » étant faux. La suite n'invoque pas n ≥ 1.

## 2. Lemmes auxiliaires

**L3 (couverture).** Si f(Z) = faux et Z ∪ X = U, alors f(X) = vrai. On prend (∅, ∅, Z, X) : M(i) = 4 sur Z ∩ X, 2 sur Z ∖ X, 3 sur X ∖ Z. Les valeurs sont f(∅) = f(∅) = faux par (N), puis f(Z) = faux, donc f(X) = vrai. Avec Z = ∅, on obtient **f(U) = vrai**.

**L4 (poids).** Si S(y) ⊊ S(x), alors w(y) < w(x), puisque l'inclusion stricte de parties finies fait baisser le cardinal.

**L5 (existence du minimum).** Soit Q une propriété des points vérifiée par au moins un point. L'ensemble {w(Y) : Q(Y)} ⊆ ℕ est non vide. Il a un plus petit élément m (bon ordre de ℕ, par récurrence forte). On choisit A avec Q(A) et w(A) = m. Alors Q(Y) ⇒ w(A) ≤ w(Y).

**AUX.** Soit A de poids minimal parmi les points vérifiant Q. Si Y ⊊ A et si Q(Y) découle de f(Y) = vrai, alors f(Y) = faux. En effet, si f(Y) = vrai, alors Q(Y), donc w(A) ≤ w(Y) < w(A) par L4, ce qui est absurde. On l'emploie avec Q_A(Y) ≡ f(Y) = vrai, puis avec Q_B(Y) ≡ S(Y) ⊆ U ∖ A ∧ f(Y) = vrai. Pour Y ⊊ B ⊆ U ∖ A, l'inclusion est héritée.

## 3. Preuve du lemme

Par L3, U est vrai, donc Q_A est habitée. L5 donne A vrai de poids minimal. A ≠ ∅ par (N). On fixe a ∈ A.

**Cas 1 : f(U ∖ A) = faux. On prend i = j = a.** Soit x avec x_a = vrai et X = S(x). Quadruplet (A ∖ X, ∅, U ∖ A, X), avec :

| coordonnée i | M(i) | ligne |
|---|---|---|
| i ∈ A, xᵢ = faux | 0 | 1000 |
| i ∈ A, xᵢ = vrai | 3 | 0001 |
| i ∉ A, xᵢ = faux | 2 | 0010 |
| i ∉ A, xᵢ = vrai | 4 | 0011 |

Colonnes : la 0 (ligne 0 seule) vaut A ∖ X ; la 1 (aucune ligne) vaut ∅ ; la 2 (lignes 2, 4) vaut U ∖ A ; la 3 (lignes 3, 4) vaut {xᵢ = vrai} = X. On a A ∖ X ⊊ A, car a ∈ A ∩ X, donc f(A ∖ X) = faux par AUX. De plus f(∅) = faux par (N), et f(U ∖ A) = faux par hypothèse. Par (P), f(x) = vrai. Le cas i = j est indispensable : pour n = 1 et f(x) = x₀, on a A = {0}, U ∖ A = ∅, et il n'existe qu'une coordonnée.

**Cas 2 : f(U ∖ A) = vrai.** Q_B est habitée par U ∖ A. L5 donne B, et (N) donne B ≠ ∅. Le second point minimal est donc pris **parmi les points disjoints de A**, et A ∩ B = ∅. On fixe b ∈ B et on pose W = U ∖ (A ∪ B).

*f(W) = faux.* Prendre M(i) = 0 sur A, 1 sur B, 4 sur W. Les colonnes valent A, B, W, W, car la ligne 0011 met W dans les colonnes 2 et 3. Si f(W) était vrai, les quatre valeurs vaudraient vrai, ce que (P) interdit.

*On prend i = a, j = b.* Soit x avec x_a = x_b = vrai et X = S(x). Quadruplet (A ∖ X, B ∖ X, W, X), avec :

| coordonnée i | M(i) | ligne |
|---|---|---|
| i ∈ A, xᵢ = faux | 0 | 1000 |
| i ∈ B, xᵢ = faux | 1 | 0100 |
| i ∈ A ∪ B, xᵢ = vrai | 3 | 0001 |
| i ∈ W, xᵢ = faux | 2 | 0010 |
| i ∈ W, xᵢ = vrai | 4 | 0011 |

A, B, W partitionnent U : cas exhaustifs et exclusifs. Colonnes : A ∖ X, B ∖ X, W (lignes 2, 4), X (lignes 3, 4). On a f(A ∖ X) = faux, car A ∖ X ⊊ A (a ∈ X), et f(B ∖ X) = faux, car B ∖ X ⊊ B (b ∈ X), tous deux par AUX. On a aussi f(W) = faux. Par (P), f(x) = vrai. Ici a ≠ b, mais la conclusion ne l'exige pas. ∎

Implications : (P) ∧ (N) ⇒ conclusion **suffit**, sans être nécessaire (f ≡ vrai vérifie la conclusion et viole (N)). L2–L5 et AUX **suffisent** chacun à leur étape. Le sens réciproque de L2 (toute M donne un tel quadruplet S_c = {i : R(M(i), c)}) est vrai, **non utilisé** ici, et sert à R3.

## 4. Correspondance avec la cible (R3)

| Énoncé français | Cible Lean | Écart |
|---|---|---|
| pour tout entier n ≥ 0 | `∀ (n : Nat)` | aucun |
| toute f : {0,1}ⁿ → {0,1} | `(f : (Fin n → Bool) → Bool)`, 1 = `true` | forme : coordonnées 0..n−1 (1..n dans CYC-0078) |
| R ⊆ {0,1}⁴, cinq mots | `let R : Fin 5 → Fin 4 → Bool` | forme : table indexée, non ensemble. Ses 5 lignes sont distinctes et égales à R (§0) |
| matrice n × 4 à lignes dans R | `∀ M : Fin n → Fin 5` | bijection, par injectivité de la table |
| colonne c | `fun i => R (M i) c`, c = 0..3 | aucun |
| pas toutes égales | `¬ (v₀ = v₁ ∧ v₁ = v₂ ∧ v₂ = v₃)` | équivalent par transitivité et symétrie |
| (P) puis (N), « on suppose » | `Poly n f → f (fun _ => false) = false → …` | ordre curryfié, sans effet |
| ∃ i, j tels que tout x… | `∃ i j : Fin n, ∀ x, x i = true → x j = true → f x = true` | ordre ∃∀ conforme |
| éventuellement égales | rien n'impose `i ≠ j` | aucun |
| n = 0 vrai par vacuité | `Fin 0` vide, `Poly 0 f` faux | conforme (§1) |
| — | enveloppe `let R … let Poly …` | forme : un `intro` naïf lie d'abord `R` et `Poly` |

Je ne relève aucun écart sémantique. La cible ne fixe aucun nom de déclaration.

## 5. Non-vacuité (R4)

**Témoin.** n = 1, f(x) = x₀. (N) : f(faux) = faux. (P) : pour M(0) = r, la colonne c est le bit R(r, c), donc les quatre valeurs forment le mot de la ligne r. Ce mot contient un 1 et un 0 pour chacun des cinq mots. Les deux hypothèses sont donc satisfaites, et la conclusion vaut avec i = j = 0.

**Retrait de 0011.** R′ = {1000, 0100, 0010, 0001}, n = 3, f(x) = x₀ ⊕ x₁ ⊕ x₂. (N) est vérifiée. (P) pour R′ : chaque ligne a un seul 1, donc les poids des quatre colonnes totalisent 3. Si les quatre parités étaient égales, la somme de quatre entiers de même parité serait paire, alors que 3 est impair. La conclusion tombe : pour tous i, j, éventuellement égaux, on choisit k ∉ {i, j} si i ≠ j, ou k ≠ i si i = j (possible puisque n = 3). Le point de support {i, j} ou {i, k} a poids 2, donc f = faux. Pour R, cette f viole (P) : lignes 1000, 0100, 0011, colonnes {0}, {1}, {2}, {2}, quatre fois vrai.

## 6. Portée (R5)

**Couvert** : le lemme H de CYC-0078 pour tout n ≥ 0 (n = 0 par vacuité), témoin {i, j} de taille un ou deux, obtenu par minimalité de poids et non d'inclusion. C'est un pur énoncé d'existence.

**Non couvert par la cible** : « toute paire transversale à deux supports vrais minimaux disjoints force 1 » en général (démontré ici pour le seul couple (A, B) construit) ; la borne de trois singletons vrais ; la borne sur les ensembles forçants disjoints ; le choix compatible avec les mineurs ; la réduction et la NP-dureté de (R, NAE₄). Tout cela reste au niveau 3, cité de CYC-0078. C'est un sous-problème local, sans conséquence sur P contre NP.
