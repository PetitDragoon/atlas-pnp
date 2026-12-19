<!-- CYC-0083, rédacteur de la démonstration (phase 6). Session Claude (Opus 5.5), 3 décembre 2026, contexte distinct des explorateurs, de la direction, du contradicteur et de l'auditeur. Pièces lues en entier : énoncé, carte, confrontation, explorations A, B et C, cible Lean figée ; lus en partie : dossier du bibliothécaire (passages sur Asimi et Barto), CYC-0082 (§0 et proposition 6), fiche du test cyclique du 3 décembre. Non lus : notes de la direction, memoire/evaluation. Contrôle écrit pour ce document : /tmp/session (et test_adverse.py). Aucune opération git. Brouillon non relu par le contradicteur ni par l'audit. -->

# CYC-0083 · Démonstration : aucune symétrie cyclique, pliée et idempotente de (A, OU₅) à une arité impaire au moins 9

## Questions et réponses

**Que démontre ce document ?** Pour tout n impair ≥ 9, aucune fonction f : {0,1}ⁿ → {0,1} n'est à la fois une symétrie de (A, OU₅), pliée, idempotente et invariante par rotation des coordonnées. La preuve est écrite en entier, sans solveur ni certificat. Elle tient en un lemme de fermeture, une récurrence sur les arcs à trois matrices, puis une chaîne finale : quatre matrices pour n ≥ 13, cinq pour n = 11, trois pour n = 9. Elle prouve exactement l'énoncé Lean figé du cycle.

**Où servent les hypothèses ?** f(0…0) = 0 sert une seule fois, dans le lemme de fermeture. f(1…1) = 1 ne sert pas : il découle du pliage. Le pliage sert à chaque passage au complément, la rotation à identifier deux mots de la même classe. Sans f(0…0) = 0, l'énoncé est faux : la négation de la majorité est pliée, cyclique, et c'est une symétrie à toute arité impaire.

**Qu'est-ce que cela ferme, et que laisse ouvert ?** La voie de contre-exemple de la proposition 6 du cycle 82 est fermée à toutes les arités : il n'existe pas de symétries cycliques à des arités impaires arbitrairement grandes. La condition 2-à-1 aléatoire de Banakh et Michno, la borne C2 et la dureté du cas nº 16 restent ouvertes.

## Statuts employés

- **démontré** : preuve complète écrite ici, chaque ligne de matrice recalculée à la main ;
- **contrôlé** : recalculé par programme sur une plage finie d'arités, en plus de la preuve ;
- **[Inférence]** : déduction à partir d'énoncés de sources que je n'ai pas relus sur le texte.

## Ce que le carnet savait déjà

Requêtes lancées le 3 décembre 2026, depuis la racine du projet :

| Requête | Ce qu'elle a rendu |
|---|---|
| `mots_sens.py … "symétrie cyclique pliée idempotente du cas 16, fermeture par union disjointe et arcs" -k 10` | Le blocage « point d'appui qui grandit », la fiche du cycle 82 (influence bornée), l'état de l'art des promesses, des familles OpenAI sans rapport. Rien sur une fermeture par union disjointe ni sur des arcs. |
| `memoire.py mots "cyclique"` | La fiche `2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23` (absence certifiée de 9 à 23, majorité seule à 3, 5, 7), la fiche du cycle 82, des familles sans rapport. |
| `mots_sens.py … "absence de polymorphismes cycliques à toute arité par une preuve uniforme en n" -k 10` | État de l'art des promesses (reconnaissance du cas nº 16), cycle 82, blocage « point d'appui », quatre pistes de transformation. Aucune preuve uniforme en n. |

Le reste vient des pièces du cycle. La fiche du test cyclique disait : « Cet argument reste à démontrer ». La seconde recherche de la phase 5 (`02_LITERATURE/CYC-0083-recherche-c.md`) n'a trouvé aucun antécédent à la méthode. Ce que le carnet ne savait pas : la fermeture par union disjointe, le forçage de la majorité sur les arcs et les chaînes finales sur des unions de deux arcs.

## 0. L'énoncé démontré

La cible Lean figée (`laboratoire/06_LEAN/CYC-0083/cible.lean.txt`) :

```lean
(
let C : Fin 6 → Fin 5 → Bool := fun c r => ([7, 11, 12, 13, 17, 18].getD c.val 0).testBit (4 - r.val)
∀ (n : Nat) (hn : 9 ≤ n), n % 2 = 1 → ∀ f : (Fin n → Bool) → Bool,
  (∀ M : Fin n → Fin 6, ∃ r : Fin 5, f (fun i => C (M i) r) = true) →
  (∀ x : Fin n → Bool, f (fun i => !x i) = !f x) →
  f (fun _ => false) = false →
  f (fun _ => true) = true →
  (∀ x : Fin n → Bool, f (fun i => x ⟨(i.val + 1) % n, Nat.mod_lt _ (by omega)⟩) = f x) →
  False
)
```

Les cinq hypothèses de f, dans l'ordre : (Sym) la condition des matrices, (Pli) le pliage, (Id0) f(0…0) = 0, (Id1) f(1…1) = 1, (Rot) l'invariance par la rotation i ↦ (i + 1) mod n.

**Traduction.** Les positions sont 0, …, n − 1, lues modulo n. Un mot x : Fin n → Bool est identifié à l'ensemble X = {i : x i = true} ⊆ ℤ_n. On note F = {X : f(X) = 1} ; « X ∉ F » signifie f(X) = 0.

**Colonnes.** La colonne c ∈ Fin 6 est le mot a_{c+1} de A, et la ligne r ∈ Fin 5 lit le bit 4 − r de son code, c'est-à-dire le (r + 1)-ième caractère du mot écrit de gauche à droite. Avec les codes 7 = 00111, 11 = 01011, 12 = 01100, 13 = 01101, 17 = 10001 et 18 = 10010, on retrouve exactement A = {a₁, …, a₆} = {00111, 01011, 01100, 01101, 10001, 10010} de l'énoncé. Dans tout le texte, les lignes sont numérotées de 1 à 5 : R_j est la ligne r = j − 1 de la cible.

**Théorème.** Pour tout n impair ≥ 9 et toute f vérifiant (Sym), (Pli), (Id0) et (Rot), on aboutit à une contradiction. (Id1) n'est pas utilisée.

## 1. Faits élémentaires

**Fait 1 (une fonction cyclique ne dépend que de la classe de rotation).** Pour tout X ⊆ ℤ_n et tout s ∈ ℤ, f(X + s) = f(X).
*Preuve.* Le mot i ↦ x((i + 1) mod n) a pour ensemble X − 1 = {i : i + 1 ∈ X}. (Rot) donne donc f(X − 1) = f(X). Par récurrence sur t ∈ ℕ, f(X − t) = f(X). Tout s s'écrit s ≡ −t (mod n) avec t = (n − s mod n) ∈ ℕ. ∎

**Fait 2 (arcs de même longueur).** Pour a ∈ ℤ et 0 ≤ ℓ ≤ n, l'arc I(a, ℓ) = {a, a + 1, …, a + ℓ − 1} (mod n) vérifie I(a, ℓ) = I(0, ℓ) + a. Par le fait 1, h(ℓ) := f(I(a, ℓ)) ne dépend pas de a. On a I(a, ℓ) ∪ I(a + ℓ, ℓ′) = I(a, ℓ + ℓ′), union disjointe, si ℓ + ℓ′ ≤ n. On note I_ℓ un arc quelconque de longueur ℓ.

**Fait 3 (complément d'un arc).** ℤ_n ∖ I(a, ℓ) = I(a + ℓ, n − ℓ). Par (Pli), h(n − ℓ) = ¬h(ℓ). En particulier f(1…1) = h(n) = ¬h(0) = ¬f(∅) = 1 par (Id0) : (Id1) est une conséquence et ne sert jamais.

**Fait 4 (mots à deux arcs ; rotation et complément).** Pour x₁, y₁, x₂, y₂ ≥ 1 de somme n, on pose
D(a; x₁, y₁, x₂, y₂) = I(a, x₁) ∪ I(a + x₁ + y₁, x₂),
c'est-à-dire le mot cyclique 1^{x₁} 0^{y₁} 1^{x₂} 0^{y₂} lu à partir de la position a. Par le fait 1, d(x₁, y₁, x₂, y₂) := f(D(a; x₁, y₁, x₂, y₂)) ne dépend pas de a. On note (x₁, y₁, x₂, y₂) la classe de rotation de ce mot. Deux identités exactes :

- **(Rot)** D(a; x₁, y₁, x₂, y₂) = D(a + x₁ + y₁; x₂, y₂, x₁, y₁), donc (x₁, y₁, x₂, y₂) ~ (x₂, y₂, x₁, y₁) et d(x₁, y₁, x₂, y₂) = d(x₂, y₂, x₁, y₁).
- **(Comp)** ℤ_n ∖ D(a; x₁, y₁, x₂, y₂) = D(a + x₁; y₁, x₂, y₂, x₁) : lu à partir de a + x₁, le complément s'écrit 1^{y₁} 0^{x₂} 1^{y₂} 0^{x₁}. Donc d(y₁, x₂, y₂, x₁) = ¬d(x₁, y₁, x₂, y₂) par (Pli). On écrit (x₁, y₁, x₂, y₂)ᶜ = (y₁, x₂, y₂, x₁).

*Mise en garde.* Le mot miroir, lu à l'envers, (y₂, x₂, y₁, x₁), n'est pas en général une rotation de (x₁, y₁, x₂, y₂). La preuve n'utilise jamais de réflexion.

**Fait 5 (lignes d'une matrice).** Une matrice est une application M : ℤ_n → {1, …, 6} ; S_k = M⁻¹(k) est l'ensemble des positions de la colonne a_k. D'après les colonnes de A (a₁ a ses 1 aux lignes 3, 4, 5 ; a₂ aux lignes 2, 4, 5 ; a₃ aux lignes 2, 3 ; a₄ aux lignes 2, 3, 5 ; a₅ aux lignes 1, 5 ; a₆ aux lignes 1, 4), les lignes valent :

| Ligne | Ensemble |
|---|---|
| R₁ | S₅ ∪ S₆ |
| R₂ | S₂ ∪ S₃ ∪ S₄ |
| R₃ | S₁ ∪ S₃ ∪ S₄ |
| R₄ | S₁ ∪ S₂ ∪ S₆ |
| R₅ | S₁ ∪ S₂ ∪ S₄ ∪ S₅ |

(Sym) dit que l'une au moins des cinq lignes est dans F. On l'emploie sous deux formes :
- **forçage** : si quatre lignes sont hors de F, la cinquième est dans F ;
- **conflit** : si les cinq lignes sont hors de F, contradiction.

**Mot de plages.** On écrit une matrice c₁^{ℓ₁} c₂^{ℓ₂} … c_k^{ℓ_k}, avec ℓ_j ≥ 1 et Σ ℓ_j = n. Les positions de l'intervalle [σ_{j−1}, σ_j) reçoivent la colonne a_{c_j}, où σ_j = ℓ₁ + … + ℓ_j. On note [u, v) = {u, u + 1, …, v − 1}. Chaque ligne est une réunion de plages, et des plages voisines sur le cercle se fondent en un arc.

## 2. Lemme 1 : fermeture par union disjointe (démontré)

**Énoncé.** Si P, Q ∈ F et P ∩ Q = ∅, alors P ∪ Q ∈ F.

*Preuve.* On pose S₁ = P, S₂ = Q, S₃ = R := ℤ_n ∖ (P ∪ Q), et S₄ = S₅ = S₆ = ∅. Les lignes sont :

- R₁ = ∅, hors de F par (Id0) ;
- R₂ = Q ∪ R = ℤ_n ∖ P, hors de F par (Pli), car P ∈ F ;
- R₃ = P ∪ R = ℤ_n ∖ Q, hors de F par (Pli) ;
- R₄ = R₅ = P ∪ Q.

Le forçage donne P ∪ Q ∈ F. ∎ **C'est le seul usage de (Id0) dans toute la preuve.**

Pour des arcs, la matrice est le mot de plages 1^x 2^y 3^{n−x−y}. Ses lignes sont ∅, I(x, n − x), I(x + y, n − y), I(0, x + y) et I(0, x + y).

**Corollaire 1b.** Si h(ℓ) = 1, j ≥ 1 et jℓ < n, alors h(jℓ) = 1.
*Preuve.* Récurrence sur j : I(0, (j − 1)ℓ) et I((j − 1)ℓ, ℓ) sont disjoints, de réunion I(0, jℓ) (fait 2). ∎

**Corollaire 1c.** Si 1 ≤ ℓ < n et ℓ divise n, alors h(ℓ) = 0. En particulier h(1) = 0.
*Preuve.* Supposons h(ℓ) = 1. Avec j = n/ℓ − 1 ≥ 1, on a jℓ = n − ℓ < n, donc h(n − ℓ) = 1 par 1b. Mais h(n − ℓ) = ¬h(ℓ) = 0 par le fait 3. ∎

## 3. Lemme 2 : les arcs suivent la majorité (démontré)

**Énoncé.** Soit n impair ≥ 3 et m = (n − 1)/2. Pour tout 1 ≤ ℓ ≤ m, h(ℓ) = 0. Par le fait 3, h(n − ℓ) = 1.

*Preuve.* Récurrence forte sur ℓ. Le cas ℓ = 1 est 1c. Soit 2 ≤ ℓ ≤ m. On suppose h(x) = 0 pour 1 ≤ x < ℓ, et h(ℓ) = 1, pour aboutir à une contradiction. Si ℓ divise n, 1c conclut. Sinon, on pose :

- k = ⌊(n − 1)/ℓ⌋ − 1, qui vérifie k ≥ 1 car 2ℓ ≤ n − 1 ;
- L = n − kℓ ;
- b = 2ℓ − L = (k + 2)ℓ − n ;
- q = n − 2ℓ.

Par définition de la partie entière, (k + 1)ℓ ≤ n − 1 et (k + 2)ℓ ≥ n. Comme ℓ ne divise pas n, (k + 2)ℓ ≥ n + 1. Donc 1 ≤ b ≤ ℓ − 1, q ≥ 1 et L = 2ℓ − b ∈ [ℓ + 1, 2ℓ − 1].

Quatre faits disponibles :
- (i) h(b) = 0, car 1 ≤ b < ℓ ;
- (ii) h(L) = 0 : h(kℓ) = 1 par 1b (kℓ ≤ n − 1 − ℓ < n), et I_L est le complément de I_{kℓ} ;
- (iii) h(q) = 0 : h(2ℓ) = 1 par 1b (2ℓ < n), et I_q est le complément de I_{2ℓ} ;
- (iv) h(n − ℓ) = 0, par le fait 3.

On nomme T = (ℓ − b, ℓ, q, b) et T′ = (q, ℓ, ℓ − b, b). Ce sont des classes à deux arcs, de paramètres ≥ 1, de somme n.

**G1 = 1^{ℓ−b} 3^{ℓ} 2^{q} 5^{b}.** Plages : S₁ = [0, ℓ − b), S₃ = [ℓ − b, 2ℓ − b), S₂ = [2ℓ − b, n − b), S₅ = [n − b, n).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ | [n − b, n) | I(n − b, b) | 0 par (i) |
| R₂ = S₃ ∪ S₂ | [ℓ − b, n − b) | I(ℓ − b, n − ℓ) | 0 par (iv) |
| R₃ = S₁ ∪ S₃ | [0, 2ℓ − b) | I(0, L) | 0 par (ii) |
| R₄ = S₁ ∪ S₂ | [0, ℓ − b) ∪ [2ℓ − b, n − b) | D(0; ℓ − b, ℓ, q, b) = T | forcée |
| R₅ = S₂ ∪ S₅ ∪ S₁ | [2ℓ − b, n) ∪ [0, ℓ − b) | I(2ℓ − b, n − ℓ) | 0 par (iv) |

Forçage : **T ∈ F**.

**G2 = 1^{q} 3^{ℓ} 2^{ℓ−b} 5^{b}.** Plages : S₁ = [0, q), S₃ = [q, q + ℓ), S₂ = [q + ℓ, n − b), S₅ = [n − b, n).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ | [n − b, n) | I(n − b, b) | 0 par (i) |
| R₂ = S₃ ∪ S₂ | [q, n − b) | I(q, L) | 0 par (ii) |
| R₃ = S₁ ∪ S₃ | [0, q + ℓ) | I(0, n − ℓ) | 0 par (iv) |
| R₄ = S₁ ∪ S₂ | [0, q) ∪ [q + ℓ, n − b) | D(0; q, ℓ, ℓ − b, b) = T′ | forcée |
| R₅ = S₂ ∪ S₅ ∪ S₁ | [q + ℓ, n) ∪ [0, q) | I(q + ℓ, n − ℓ) | 0 par (iv) |

Forçage : **T′ ∈ F**. Si ℓ − b = q, alors T′ = T et G2 n'apporte rien de neuf ; la suite reste valable.

**G3 = 1^{b} 2^{ℓ−b} 3^{ℓ−b} 4^{b} 6^{q}.** Plages : S₁ = [0, b), S₂ = [b, ℓ), S₃ = [ℓ, 2ℓ − b), S₄ = [2ℓ − b, 2ℓ), S₆ = [2ℓ, n).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₆ | [2ℓ, n) | I(2ℓ, q) | 0 par (iii) |
| R₂ = S₂ ∪ S₃ ∪ S₄ | [b, 2ℓ) | I(b, L) | 0 par (ii) |
| R₃ = S₁ ∪ S₃ ∪ S₄ | [0, b) ∪ [ℓ, 2ℓ) | D(0; b, ℓ − b, ℓ, q) | 0, voir ci-dessous |
| R₄ = S₆ ∪ S₁ ∪ S₂ | [2ℓ, n) ∪ [0, ℓ) | I(2ℓ, n − ℓ) | 0 par (iv) |
| R₅ = S₁ ∪ S₂ ∪ S₄ | [0, ℓ) ∪ [2ℓ − b, 2ℓ) | D(0; ℓ, ℓ − b, b, q) | 0, voir ci-dessous |

Les deux lignes à deux arcs :
- (b, ℓ − b, ℓ, q) ~ (ℓ, q, b, ℓ − b) par (Rot), et (ℓ, q, b, ℓ − b) = (ℓ − b, ℓ, q, b)ᶜ = Tᶜ par (Comp). Exactement : R₃ = (ℤ_n ∖ T₀) + b, où T₀ = D(0; ℓ − b, ℓ, q, b). Donc f(R₃) = ¬f(T) = 0.
- (ℓ, ℓ − b, b, q) = (q, ℓ, ℓ − b, b)ᶜ = T′ᶜ par (Comp). Exactement : R₅ = (ℤ_n ∖ D(0; q, ℓ, ℓ − b, b)) − q. Donc f(R₅) = 0.

Les cinq lignes de G3 sont hors de F : conflit. Donc h(ℓ) = 0. ∎

*Remarque.* Le lemme 2 vaut pour tout n impair ≥ 3. À n = 3, 5, 7, la majorité le satisfait, et il ne contredit rien.

## 4. Proposition 3 : fin pour n ≥ 13 (démontré)

**Énoncé.** Soit n impair ≥ 13, p = (n − 9)/2 ≥ 2, donc m = p + 4. Si h(6) = h(p + 3) = h(p + 4) = 0, aucune f pliée et cyclique n'est une symétrie. Les trois valeurs sont données par le lemme 2, car 6 ≤ m ⟺ p ≥ 2.

On nomme trois classes, de somme 2p + 9 = n :
- T₁ = (p + 3, 3, p, 3) ;
- T₂ = (p + 2, 1, p + 3, 3) ;
- T₃ = (p + 3, 1, 2, p + 3).

Par (Comp), T₁ᶜ = (3, p, 3, p + 3), T₂ᶜ = (1, p + 3, 3, p + 2) et T₃ᶜ = (1, 2, p + 3, p + 3).

**M1 = 1^{p} 3^{3} 2^{p} 5^{3} 6^{3}.** Plages : S₁ = [0, p), S₃ = [p, p + 3), S₂ = [p + 3, 2p + 3), S₅ = [2p + 3, 2p + 6), S₆ = [2p + 6, 2p + 9).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ ∪ S₆ | [2p + 3, 2p + 9) | I(2p + 3, 6) | 0, h(6) |
| R₂ = S₃ ∪ S₂ | [p, 2p + 3) | I(p, p + 3) | 0, h(p + 3) |
| R₃ = S₁ ∪ S₃ | [0, p + 3) | I(0, p + 3) | 0, h(p + 3) |
| R₄ = S₆ ∪ S₁ ∪ S₂ | [2p + 6, n) ∪ [0, p) ∪ [p + 3, 2p + 3) | D(2p + 6; p + 3, 3, p, 3), classe T₁ | inconnue |
| R₅ = S₁ ∪ S₂ ∪ S₅ | [0, p) ∪ [p + 3, 2p + 6) | D(0; p, 3, p + 3, 3) = D(p + 3; p + 3, 3, p, 3), classe T₁ | inconnue |

R₄ et R₅ sont dans la même classe T₁ (la seconde par (Rot)). Le forçage donne **T₁ ∈ F**.

**M2 = 1^{3} 2^{p} 3^{3} 5^{p+2} 6^{1}.** Plages : S₁ = [0, 3), S₂ = [3, p + 3), S₃ = [p + 3, p + 6), S₅ = [p + 6, 2p + 8), S₆ = {2p + 8}.

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ ∪ S₆ | [p + 6, n) | I(p + 6, p + 3) | 0, h(p + 3) |
| R₂ = S₂ ∪ S₃ | [3, p + 6) | I(3, p + 3) | 0, h(p + 3) |
| R₃ = S₁ ∪ S₃ | [0, 3) ∪ [p + 3, p + 6) | D(0; 3, p, 3, p + 3), classe T₁ᶜ | 0, car T₁ ∈ F |
| R₄ = S₆ ∪ S₁ ∪ S₂ | {2p + 8} ∪ [0, p + 3) | I(2p + 8, p + 4) | 0, h(p + 4) |
| R₅ = S₁ ∪ S₂ ∪ S₅ | [0, p + 3) ∪ [p + 6, 2p + 8) | D(0; p + 3, 3, p + 2, 1) = D(p + 6; p + 2, 1, p + 3, 3), classe T₂ | forcée |

Forçage : **T₂ ∈ F**.

**M3 = 1^{1} 2^{2} 5^{p} 6^{3} 3^{p+3}.** Plages : S₁ = {0}, S₂ = [1, 3), S₅ = [3, p + 3), S₆ = [p + 3, p + 6), S₃ = [p + 6, 2p + 9).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ ∪ S₆ | [3, p + 6) | I(3, p + 3) | 0, h(p + 3) |
| R₂ = S₃ ∪ S₂ | [p + 6, n) ∪ [1, 3) | D(p + 6; p + 3, 1, 2, p + 3), classe T₃ | forcée |
| R₃ = S₃ ∪ S₁ | [p + 6, n) ∪ {0} | I(p + 6, p + 4) | 0, h(p + 4) |
| R₄ = S₁ ∪ S₂ ∪ S₆ | [0, 3) ∪ [p + 3, p + 6) | D(0; 3, p, 3, p + 3), classe T₁ᶜ | 0, car T₁ ∈ F |
| R₅ = S₁ ∪ S₂ ∪ S₅ | [0, p + 3) | I(0, p + 3) | 0, h(p + 3) |

R₂ se lit dans l'ordre cyclique S₃, S₁, S₂, S₅ ∪ S₆ : 1^{p+3} 0^{1} 1^{2} 0^{p+3}. Forçage : **T₃ ∈ F**.

**M4 = 1^{1} 3^{p+3} 2^{1} 5^{2} 6^{p+2}.** Plages : S₁ = {0}, S₃ = [1, p + 4), S₂ = {p + 4}, S₅ = [p + 5, p + 7), S₆ = [p + 7, 2p + 9).

| Ligne | Ensemble | Forme | Valeur |
|---|---|---|---|
| R₁ = S₅ ∪ S₆ | [p + 5, n) | I(p + 5, p + 4) | 0, h(p + 4) |
| R₂ = S₃ ∪ S₂ | [1, p + 5) | I(1, p + 4) | 0, h(p + 4) |
| R₃ = S₁ ∪ S₃ | [0, p + 4) | I(0, p + 4) | 0, h(p + 4) |
| R₄ = S₆ ∪ S₁ ∪ S₂ | [p + 7, n) ∪ {0} ∪ {p + 4} | D(p + 7; p + 3, p + 3, 1, 2) | 0, voir ci-dessous |
| R₅ = S₁ ∪ S₂ ∪ S₅ | {0} ∪ [p + 4, p + 7) | D(0; 1, p + 3, 3, p + 2), classe T₂ᶜ | 0, car T₂ ∈ F |

Pour R₄ : (p + 3, p + 3, 1, 2) ~ (1, 2, p + 3, p + 3) = T₃ᶜ par (Rot). Exactement, R₄ = (ℤ_n ∖ D(0; p + 3, 1, 2, p + 3)) + 1. Donc f(R₄) = 0 car T₃ ∈ F.

Les cinq lignes de M4 sont hors de F : conflit. ∎

*Remarques.* Les seuls arcs invoqués ont les longueurs 6, p + 3 = m − 1 et p + 4 = m. Le seuil n ≥ 13 vient de h(6) = 0, qui exige 6 ≤ m. Les effectifs de colonnes sont (p, p, 3, 0, 3, 3) pour M1 et (1, 1, p + 3, 0, 2, p + 2) pour M4. Seule M4 à p = 0 (la matrice N9c de la section 6) a les effectifs (1, 1, 3, 0, 2, 2) de la loi q* ; pour p grand, M1 et M4 s'en éloignent (écart 8).

## 5. Proposition 4 : fin pour n ≥ 11, employée ici pour n = 11 (démontré ; lemme 4 de A)

**Choix pour n = 11.** La proposition 3 ne s'applique pas (p = 1, et I₆ est alors un arc de longueur > m = 5). J'emploie la chaîne finale de A (son lemme 4, cinq matrices) plutôt que l'énumération de 2⁸ cas de B. Trois raisons :
- chaque pas est un forçage ou un conflit lisible, comme dans le reste de la preuve ;
- cette chaîne ne demande que des valeurs d'arcs, h(4) = h(5) = h(m − 2) = h(m − 1) = h(m) = 0, que le lemme 2 de B fournit sans aucune condition de divisibilité. L'hypothèse 3 ∤ n de A, et son lemme sur les paires, ne servent donc pas ici ;
- l'énumération de B reste un contrôle indépendant (`verifier_preuve.py`, 9 matrices, 8 orbites inconnues, 2⁸ cas).

**Énoncé.** Soit n = 2m + 1 avec m ≥ 5. Si h(4) = h(5) = h(m − 2) = h(m − 1) = h(m) = 0, aucune f pliée et cyclique n'est une symétrie. Les hypothèses sont données par le lemme 2.

On nomme quatre classes « arc + point », de somme 2m + 1 :
- Xa = (4, m − 4, 1, m) ;
- Xb = (m − 2, m, 1, 2) ;
- Xc = (4, m − 3, 1, m − 1) ;
- Xd = (m − 2, m − 1, 1, 3).

Tous les paramètres sont ≥ 1 car m ≥ 5.

**Ta = 1^{m−4} 5^{1} 6^{4} 2^{m−4} 3^{1} 4^{3}.** Plages : S₁ = [0, m − 4), S₅ = {m − 4}, S₆ = [m − 3, m + 1), S₂ = [m + 1, 2m − 3), S₃ = {2m − 3}, S₄ = [2m − 2, 2m + 1).

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₅ ∪ S₆ | I(m − 4, 5) | 0, h(5) |
| R₂ = S₂ ∪ S₃ ∪ S₄ | I(m + 1, m) | 0, h(m) |
| R₃ = S₃ ∪ S₄ ∪ S₁ | I(2m − 3, m) | 0, h(m) |
| R₄, de complément S₃ ∪ S₄ ∪ S₅ | ℤ_n ∖ D(2m − 3; 4, m − 4, 1, m) | ¬f(Xa) |
| R₅, de complément S₆ ∪ S₃ | ℤ_n ∖ D(m − 3; 4, m − 4, 1, m) | ¬f(Xa) |

Forçage : ¬f(Xa) = 1, donc **f(Xa) = 0**.

**Tb = 1^{2} 6^{m−2} 5^{1} 2^{2} 4^{m−3} 3^{1}.** Plages : S₁ = [0, 2), S₆ = [2, m), S₅ = {m}, S₂ = [m + 1, m + 3), S₄ = [m + 3, 2m), S₃ = {2m}.

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₆ ∪ S₅ | I(2, m − 1) | 0, h(m − 1) |
| R₂ = S₂ ∪ S₄ ∪ S₃ | I(m + 1, m) | 0, h(m) |
| R₃ = S₄ ∪ S₃ ∪ S₁ | I(m + 3, m) | 0, h(m) |
| R₄, de complément S₅ ∪ S₄ ∪ S₃ | ℤ_n ∖ D(m + 3; m − 2, m, 1, 2) | ¬f(Xb) |
| R₅, de complément S₆ ∪ S₃ | ℤ_n ∖ D(2; m − 2, m, 1, 2) | ¬f(Xb) |

Forçage : **f(Xb) = 0**.

**Tc = 1^{1} 6^{1} 5^{m−1} 3^{4} 2^{m−4}.** Plages : S₁ = {0}, S₆ = {1}, S₅ = [2, m + 1), S₃ = [m + 1, m + 5), S₂ = [m + 5, 2m + 1).

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₆ ∪ S₅ | I(1, m) | 0, h(m) |
| R₂ = S₃ ∪ S₂ | I(m + 1, m) | 0, h(m) |
| R₃ = S₃ ∪ S₁ | D(m + 1; 4, m − 4, 1, m), classe Xa | 0 par Ta |
| R₄ = S₂ ∪ S₁ ∪ S₆ | I(m + 5, m − 2) | 0, h(m − 2) |
| R₅, de complément S₃ ∪ S₆ | ℤ_n ∖ D(m + 1; 4, m − 3, 1, m − 1) | ¬f(Xc) |

Forçage : **f(Xc) = 0**.

**Td = 1^{2} 3^{m−2} 6^{m−1} 5^{1} 2^{1}.** Plages : S₁ = [0, 2), S₃ = [2, m), S₆ = [m, 2m − 1), S₅ = {2m − 1}, S₂ = {2m}.

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₆ ∪ S₅ | I(m, m) | 0, h(m) |
| R₂ = S₃ ∪ S₂ | D(2; m − 2, m, 1, 2), classe Xb | 0 par Tb |
| R₃ = S₁ ∪ S₃ | I(0, m) | 0, h(m) |
| R₄, de complément S₃ ∪ S₅ | ℤ_n ∖ D(2; m − 2, m − 1, 1, 3) | ¬f(Xd) |
| R₅ = S₅ ∪ S₂ ∪ S₁ | I(2m − 1, 4) | 0, h(4) |

Forçage : **f(Xd) = 0**.

**K = 1^{1} 6^{3} 5^{m−3} 2^{1} 3^{m−1}.** Plages : S₁ = {0}, S₆ = [1, 4), S₅ = [4, m + 1), S₂ = {m + 1}, S₃ = [m + 2, 2m + 1).

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₆ ∪ S₅ | I(1, m) | 0, h(m) |
| R₂ = S₂ ∪ S₃ | I(m + 1, m) | 0, h(m) |
| R₃ = S₃ ∪ S₁ | I(m + 2, m) | 0, h(m) |
| R₄ = S₁ ∪ S₆ ∪ S₂ | D(0; 4, m − 3, 1, m − 1), classe Xc | 0 par Tc |
| R₅ = S₅ ∪ S₂ ∪ S₁ | D(4; m − 2, m − 1, 1, 3), classe Xd | 0 par Td |

Les cinq lignes de K sont hors de F : conflit. ∎

**Instance n = 11 (m = 5).** Arcs invoqués : h(3), h(4) et h(5), tous nuls par le lemme 2. Matrices :
- Ta = 1¹ 5¹ 6⁴ 2¹ 3¹ 4³ ;
- Tb = 1² 6³ 5¹ 2² 4² 3¹ ;
- Tc = 1¹ 6¹ 5⁴ 3⁴ 2¹ ;
- Td = 1² 3³ 6⁴ 5¹ 2¹ ;
- K = 1¹ 6³ 5² 2¹ 3⁴.

Classes : Xa = (4, 1, 1, 5), Xb = (3, 5, 1, 2), Xc = (4, 2, 1, 4) et Xd = (3, 4, 1, 3). Ce sont les tableaux ci-dessus avec m = 5.

## 6. L'arité 9 (démontré, trois matrices)

Le lemme 2 donne h(1) = h(2) = h(3) = h(4) = 0 (m = 4). On pose U = (2, 1, 3, 3) et V = (3, 1, 2, 3). Par (Comp), Uᶜ = (1, 3, 3, 2) et Vᶜ = (1, 2, 3, 3) ~ (3, 3, 1, 2).

**N9a = 1² 2¹ 3³ 5² 6¹.** Plages : S₁ = [0, 2), S₂ = {2}, S₃ = [3, 6), S₅ = [6, 8), S₆ = {8}.

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₅ ∪ S₆ | I(6, 3) | 0 |
| R₂ = S₂ ∪ S₃ | I(2, 4) | 0 |
| R₃ = S₁ ∪ S₃ | D(0; 2, 1, 3, 3), classe U | inconnue |
| R₄ = S₆ ∪ S₁ ∪ S₂ | I(8, 4) | 0 |
| R₅ = S₅ ∪ S₁ ∪ S₂ | D(6; 2, 1, 3, 3), classe U | inconnue |

R₅ = [6, 8) ∪ [0, 3) se lit à partir de 6 : 1² 0¹ 1³ 0³. R₃ et R₅ sont dans la classe U (B écrit R₅ = (3, 3, 2, 1), qui est U par (Rot)). Forçage : **U ∈ F**.

**N9b = 1¹ 2² 5¹ 6² 3³.** Plages : S₁ = {0}, S₂ = [1, 3), S₅ = {3}, S₆ = [4, 6), S₃ = [6, 9).

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₅ ∪ S₆ | I(3, 3) | 0 |
| R₂ = S₃ ∪ S₂ | D(6; 3, 1, 2, 3), classe V | inconnue |
| R₃ = S₃ ∪ S₁ | I(6, 4) | 0 |
| R₄ = S₁ ∪ S₂ ∪ S₆ | D(0; 3, 1, 2, 3), classe V | inconnue |
| R₅ = S₁ ∪ S₂ ∪ S₅ | I(0, 4) | 0 |

Forçage : **V ∈ F**.

**N9c = 1¹ 3³ 2¹ 5² 6².** C'est M4 pour p = 0. Plages : S₁ = {0}, S₃ = [1, 4), S₂ = {4}, S₅ = [5, 7), S₆ = [7, 9).

| Ligne | Forme | Valeur |
|---|---|---|
| R₁ = S₅ ∪ S₆ | I(5, 4) | 0 |
| R₂ = S₃ ∪ S₂ | I(1, 4) | 0 |
| R₃ = S₁ ∪ S₃ | I(0, 4) | 0 |
| R₄ = S₆ ∪ S₁ ∪ S₂ | D(7; 3, 3, 1, 2), classe Vᶜ | 0, car V ∈ F |
| R₅ = S₁ ∪ S₂ ∪ S₅ | D(0; 1, 3, 3, 2), classe Uᶜ | 0, car U ∈ F |

Conflit. ∎

## 7. Le théorème et le rôle des hypothèses

**Théorème (démontré).** Pour tout n impair ≥ 9, aucune f : {0,1}ⁿ → {0,1} ne vérifie à la fois (Sym), (Pli), (Id0) et (Rot).

*Preuve.* Le lemme 1 et le lemme 2 valent pour tout n impair. On distingue trois cas :
- n = 9 : section 6 ;
- n = 11 : proposition 4 avec m = 5 ;
- n ≥ 13 : proposition 3. ∎

Avec la remarque démontrée du cycle 82 (en arité paire, aucune fonction pliée n'est cyclique), aucune symétrie cyclique pliée et idempotente n'existe à une arité ≥ 8. Aux arités 3, 5 et 7, la majorité existe.

| Hypothèse | Où elle sert |
|---|---|
| (Id0) f(0…0) = 0 | Lemme 1 seulement (R₁ = ∅) ; donc 1b, 1c et le lemme 2 en dépendent. Les propositions 3 et 4 et la section 6 n'ont aucune ligne vide. |
| (Id1) f(1…1) = 1 | Nulle part. Elle se déduit de (Pli) et (Id0) (fait 3). |
| (Pli) | Lemme 1 (R₂, R₃) ; fait 3 (complément d'un arc), donc 1c et le lemme 2, (ii) à (iv) ; fait 4 (Comp) dans G3, M2, M3, M4, N9c ; lignes « de complément … » de Ta à Td. |
| (Rot) | Faits 1, 2, 4 : un seul h(ℓ) par longueur, une seule valeur par classe à deux arcs. |
| (Sym) | Une fois par matrice : lemme 1, G1, G2, G3, M1 à M4, Ta, Tb, Tc, Td, K, N9a, N9b, N9c. |
| n impair | m = (n − 1)/2 entier, 2ℓ < n pour ℓ ≤ m, p = (n − 9)/2 entier. |
| n ≥ 9 | La section 6 exige m = 4 ; la proposition 4, m ≥ 5 ; la proposition 3, p ≥ 2. |

## 8. Exemples limites : l'idempotence est nécessaire, et n = 7 (démontré)

**L'idempotence est nécessaire.** Soit ¬MAJ_n(x) = 1 si et seulement si |x| < n/2, pour n impair.
- Elle est pliée : |¬x| < n/2 ⟺ |x| > n/2.
- Elle est cyclique.
- Elle vérifie ¬MAJ_n(0…0) = 1, donc elle n'est pas idempotente.
- C'est une symétrie à toute arité impaire. Aucune colonne de A n'a un 1 aux lignes 1 et 2 à la fois, donc R₁ ∩ R₂ = ∅ et |R₁| + |R₂| ≤ n. L'une des deux lignes a au plus m éléments, et ¬MAJ_n y vaut 1.

L'énoncé est donc faux sans (Id0). La preuve ne l'emploie qu'au lemme 1 : pour ¬MAJ_n, la ligne R₁ = ∅ y vaut 1, et la fermeture tombe. C remarque aussi un autre témoin non idempotent à l'arité 9, contrôlé sur les 6⁹ choix de colonnes.

**Pourquoi l'argument s'arrête à 7.** Les lemmes 1 et 2 valent à 3, 5 et 7, et la majorité les satisfait. Ce qui manque, c'est une chaîne finale. La majorité n'est exclue que par une matrice dont les cinq lignes ont au plus m éléments, et il n'en existe pas si n ≤ 7. On le voit avec le poids y = (3, 2, 2, 1, 1)/9 sur les lignes.

Pour une colonne a, la contribution de a aux compléments des lignes est Σ_j y_j (1 − a_j) = 1 − y·a. Les valeurs de y·a sont :
- 4/9 pour a₁, a₂, a₃, a₅ et a₆ ;
- 5/9 pour a₄.

Chaque colonne apporte donc au plus 5/9. Si les cinq lignes ont au plus m éléments, leurs compléments en ont au moins m + 1 = (n + 1)/2, d'où (n + 1)/2 ≤ Σ_j y_j |ℤ_n ∖ R_j| ≤ 5n/9, soit n ≥ 9. À l'inverse, pour n ≥ 9, les effectifs (1, 1, 3, p, 2, p + 2) donnent cinq lignes de m éléments exactement.

Dans la preuve, le seuil se lit ainsi :
- la proposition 3 exige 6 ≤ m ;
- la proposition 4 exige m ≥ 5 ;
- la section 6 est propre à m = 4.

Aucune des trois ne se construit à n = 7.

## 9. Écarts avec les rapports

J'ai recalculé chaque ligne à la main, puis par programme avec ses points de départ exacts (section 10).

1. **Lignes des matrices : aucun écart.** Les lignes, les classes et les compléments annoncés par B (G1, G2, G3, M1 à M4, N9a, N9b, N9c, matrice de fermeture), par A (Ta, Tb, Tc, Td, K, matrice du lemme 3) et par C (lemmes 3 et 4, treize matrices) sont exacts.
2. **A, étape 3 (transitivité), compte sans effet.** A écrit « au plus cinq valeurs de t ≠ 0 ». Les valeurs non nulles de t pour lesquelles {x + t, z + t} rencontre {x, y, z} sont au plus quatre : y − x, z − x, x − z et y − z. La conclusion tient, et n ≥ 6 suffirait.
3. **Portée du lemme 4 de A, plus large que ne le dit A.** Il n'utilise que des arcs de longueurs 4, 5, m − 2, m − 1 et m. L'hypothèse 3 ∤ n du théorème A n'entre que par le lemme 2 de A (les paires), dont dépend son lemme 3 (ligne R₄ = paire). Avec le lemme 2 de B, la proposition 4 vaut pour tout n impair ≥ 11, sans condition de divisibilité. C'est la raison du choix pour n = 11. Cela donne aussi, pour n ≥ 13, une seconde fin complète, indépendante de la proposition 3.
4. **C, corollaire.** Une fois le lemme 2 de B acquis, g(h₀) = h(m) = 0 et le lemme 3 de C suffit seul. Le lemme 4 de C ne sert que dans son cadre conditionnel, où T pouvait contenir h₀.
5. **Remarque sur N9c.** La matrice q* de B à l'arité 9 est M4 pour p = 0. N9a et N9b ne sont pas des cas de M1 à M3, qui exigent p ≥ 1.
6. **Portée, inférence BLP.** La conclusion « BLP ne résout pas fiPCSP(A, OU₅) » n'a pas besoin du théorème. Une fonction pliée et symétrique d'arité 2 vérifierait f(0, 1) = f(1, 0) = ¬f(0, 1). Il n'y a donc pas de symétrie (au sens du cycle 82) invariante par toutes les permutations à l'arité 2, ni à aucune arité paire. Voir la section 12.
7. **Portée, « pas finiment traitable ».** Ce qui se déduit, sous l'énoncé du théorème 6 d'Asimi et Barto tel que le rapporte le bibliothécaire, c'est que tout C fini avec 𝔸 → C → 𝔹 a un CSP NP-complet. Dire qu'aucun tel C n'a un CSP résoluble en temps polynomial demande en plus P ≠ NP, ou la définition de « traitable » employée par Asimi et Barto. A et la confrontation écrivent « n'est pas finiment traitable » sans cette précision. Voir la section 12.
8. **Commentaire sur la loi q*, sans effet sur la preuve.** B écrit que M1 est « l'analogue, à cinq plages » de la matrice q*. C écrit que les types de C1 à C8 « approchent » l'optimum (1, 1, 3, 0, 2, 2)/9, et la confrontation reprend ces deux remarques. Or les effectifs de M1 et de C1 sont tous deux (k − 1, k − 1, 3, 0, 3, 3), avec p = k − 1. Leurs proportions tendent vers (1/2, 1/2, 0, 0, 0, 0), loin de q*. Seule la matrice N9c (= M4 à p = 0) réalise exactement q*. Le lien avec q* tient seulement au seuil 9 (section 8), pas à la forme des chaînes pour n grand.

## 10. Contrôles exécutés

**Mon contrôle** (`cyc83-redac/controle_lignes.py lo hi`, bibliothèque standard, écrit sans lire le code de A ni celui de B) fait quatre choses :
- il vérifie que les codes de la cible Lean, lus au bit 4 − r, redonnent les six mots de A ;
- il vérifie exhaustivement les identités (Rot), (Comp) et le complément d'un arc pour tout n ≤ 14, tous paramètres et tous points de départ ;
- pour chaque n impair, il construit chaque matrice par ses plages et calcule ses lignes bit à bit depuis les codes. Il compare chaque ligne **exactement**, point de départ compris, à l'ensemble écrit dans les tableaux ci-dessus : fermeture, G1, G2, G3 (tous ℓ ≤ m, ℓ ∤ n), M1 à M4, Ta à K, N9a à N9c, matrice du lemme 3 de A. Pour les classes, il vérifie les translations exactes annoncées (R₃ de G3 = ¬T + b, R₄ de M4 = ¬T₃ + 1, etc.) ;
- pour n ≤ 151, il recalcule en plus chaque classe par rotation minimale en force brute ; il rejoue les lemmes 3 et 4 de C sur leurs classes pour n ≤ 251.

Résultat : **toutes les lignes sont conformes** :
- lemme 2 (G1, G2, G3), propositions 3 et 4 : toutes les arités impaires de 3 à 401 ;
- matrice de fermeture : tous (x, y) jusqu'à n = 151, puis les seules instances (x, y) = ((j − 1)ℓ, ℓ) employées par 1b et 1c, jusqu'à 401 ;
- lemmes 3 et 4 de C : de 13 (ou 15) à 251 ;
- lemme 3 de A : de 5 à 151.

Durée : 25 s jusqu'à 151, 44 s de 153 à 401.

**Tests adverses** (`test_adverse.py`, n = 29). Quatre variantes fausses sont toutes refusées :
- R₅ de M2 lue par réflexion, (p + 3, 1, p + 2, 3) ;
- M3 avec ses deux premières plages permutées ;
- G1 avec b décalé d'une unité, dont R₃ n'est plus I_L ;
- R₄ de M4 identifiée à T₂ᶜ au lieu de T₃ᶜ.

**Contrôles des explorateurs, relancés.**
- `cyc83-b/verifier_preuve.py 3 101` : lemme 2, proposition 3 et vérifications finies de 9 et 11, toutes réussies (1 s).
- `cyc83-a/preuve_uniforme.py balayage 9 201` : réussi pour les 64 arités impaires non multiples de 3 de 11 à 199. Il refuse, comme prévu, les multiples de 3 et 9.

Ces contrôles couvrent une plage finie. La validité pour tout n repose sur les tableaux des sections 3 à 6, dont les bornes sont affines en n, ℓ, b, q, p et m, sans coïncidence numérique.

## 11. Pour le formaliseur

- **Ensembles.** Représenter un ensemble par un mot Fin n → Bool. Définir le décalage `off a i` (pour a < n) par `if a ≤ i then i − a else i + n − a`, sans `%`, pour que `omega` décide les égalités. Puis :
  - `arc a ℓ i := off a i < ℓ` ;
  - `D a x₁ y₁ x₂ y₂ i := off a i < x₁ ∨ (x₁ + y₁ ≤ off a i ∧ off a i < x₁ + y₁ + x₂)`.
- **Fait 1.** Par récurrence sur t, `f (fun i => x ⟨(i + t) % n, _⟩) = f x`. Il en découle `f (arc a ℓ) = f (arc 0 ℓ)` et `f (D a …) = f (D 0 …)`.
- **Matrices.** Une matrice de plages est `M i := if i < σ₁ then c₁ else if i < σ₂ then c₂ else …`. Chaque ligne s'obtient en évaluant `C (M i) r` ; les tableaux donnent, ligne par ligne, l'ensemble exact et son point de départ. Chaque égalité de lignes est une égalité de fonctions sur Fin n qui se prouve par cas sur la plage de i, puis `omega` : toutes les bornes sont linéaires.
- **Lemme 2.** Le seul produit est kℓ. On peut l'éviter en posant K := kℓ, avec les faits K + ℓ ≤ n − 1, K + 2ℓ ≥ n + 1 et h(K) = 1, ce dernier par 1b. Ensuite b = K + 2ℓ − n et L = n − K. Le cas ℓ | n se traite par 1c (`n % ℓ = 0`). La récurrence forte se fait avec `Nat.strong_induction_on`.
- **Assemblage.** Trois cas : n = 9 (paramètres numériques, lignes vérifiables par `decide`), n = 11 et n ≥ 13. Option plus courte : la proposition 4 vaut pour tout n ≥ 11 (écart 3). Elle peut remplacer la proposition 3 et ramener l'assemblage à deux cas, n = 9 et n ≥ 11. Je garde la proposition 3 dans le texte principal, conformément au choix de la confrontation.
- (Id1) n'est pas utilisée ; (Id0) ne l'est que dans le lemme 1.

## Annexe A. La seconde preuve de A (n impair ≥ 11, 3 ∤ n) : contrôle indépendant

**Portée.** Elle démontre l'absence pour tout n impair ≥ 11 non multiple de 3. Elle force les arcs par une autre voie que le lemme 2 : les paires, puis une récurrence à une matrice par longueur. Elle partage avec la preuve principale le lemme de fermeture, et la proposition 4 (qui en est issue). Elle est indépendante du lemme 2 et de la proposition 3. Sans la proposition 6 du cycle 82 et les certificats de 9, 15 et 21, elle ne couvre pas les multiples de 3. J'ai relu chaque pas.

1. **Règle G.** Soient A, B, C, D, E ⊆ ℤ_n deux à deux disjoints, et S₁ = A, S₂ = B, S₅ = C, S₃ = D, S₆ = E, S₄ = le reste. Alors :
   - R₁ = C ∪ E ;
   - R₂ = ℤ_n ∖ (A ∪ C ∪ E) ;
   - R₃ = ℤ_n ∖ (B ∪ C ∪ E) ;
   - R₄ = A ∪ B ∪ E ;
   - R₅ = ℤ_n ∖ (D ∪ E).

   Toute matrice en est une instance. Si C ∪ E ∉ F et si A ∪ C ∪ E, B ∪ C ∪ E et D ∪ E sont dans F, alors A ∪ B ∪ E ∈ F.
2. **Fermeture** (c'est le lemme 1 ci-dessus, avec C = E = ∅ et f(∅) = 0) ; f({x}) = 0 (c'est 1c pour ℓ = 1).
3. **Paires (lemme 2 de A ; n ≥ 7, 3 ∤ n).** On pose x ~ y si x = y ou si {x, y} ∈ F.
   - *Transitivité.* Soient {x, z} ∈ F et {z, y} ∈ F. On choisit t avec D = {x + t, z + t} disjoint de {x, y, z} : il y a au plus quatre valeurs de t non nulles à exclure (écart 2). La règle G, avec A = {x}, B = {y}, C = {z}, D et E = ∅, donne {x, y} ∈ F.
   - *Sous-groupe.* La classe H de 0 est un sous-groupe, d'ordre h impair.
   - *Si h ≥ 5.* On place, dans chaque classe a + H, une colonne de chacun des types 1, 2, 3, 4, 6 et le type 5 ailleurs. Les lignes coupent alors chaque classe en h − 4, 3, 3, 3 et h − 2 points, tous impairs. Leurs compléments, non vides, coupent chaque classe en un nombre pair de points, donc sont des unions disjointes de paires de F, donc dans F par fermeture. Les cinq lignes sont hors de F : conflit.
   - *Conclusion.* h = 3 est exclu par 3 ∤ n, donc h = 1.
4. **Arcs (lemme 3 de A).** On procède par récurrence sur k ≤ m, avec la matrice 1¹ 5^{k−1} 2¹ 3^{k} 4^{2m−2k}, où le bloc de 4 est vide si k = m. Ses lignes sont :
   - R₁ = I(1, k − 1) ;
   - R₂ = ℤ_n ∖ I(0, k) ;
   - R₃ = ℤ_n ∖ I(1, k) ;
   - R₄ = {0, k}, une paire ;
   - R₅ = ℤ_n ∖ I(k + 1, k).

   Sous l'hypothèse h(k) = 1, R₂ et R₃ sont hors de F par le fait 3, R₅ aussi (complément d'un arc de longueur k ≤ m), R₁ par récurrence et R₄ par le point 3 : conflit. Si k = m, le bloc de 4 est vide et la matrice s'écrit 1¹ 5^{m−1} 2¹ 3^{m}. *Contrôlé* : lignes exactes, par mon programme, pour toutes les arités impaires de 5 à 151 et tout 2 ≤ k ≤ m.
5. **Fin.** C'est la proposition 4 (section 5).

## Annexe C. La fin de C (lemmes 3 et 4) : contrôle indépendant

**Portée.** On note n = 2k + 7, donc h₀ = m = k + 3, et h(a, b, c, d) = d(a, b, c, d).
- Le lemme 3 de C (n ≥ 13) conclut dès que h(4) = h(6) = h(k + 2) = h(k + 3) = 0. Le lemme 2 de B le fournit : c'est donc une troisième fin complète pour n ≥ 13, indépendante des propositions 3 et 4.
- Le lemme 4 de C (n ≥ 15) traite le cas h(k + 3) = 1, que le lemme 2 exclut. Il n'est pas nécessaire ici, mais je l'ai vérifié aussi.

Les familles de C sont des mots de plages :
- S2 = 1^{u₁} 6^{u₂} 5^{u₃} 2^{u₄} 3^{u₅} ;
- S3 = 1^{u₁} 6^{u₂} 5^{u₃} 3^{u₄} 2^{u₅} ;
- S4 = 1^{u₁} 6^{u₂} 3^{u₃} 4^{u₄} 2^{u₅}.

**Lemme 3 de C.** On pose :
- P = (k + 2, 3, k − 1, 3) ;
- Q = (k + 2, 1, k + 1, 3) ;
- X = (2, 1, k + 3, k + 1) ;
- Y = (3, k, 3, k + 1) ;
- Z = (k, 1, k + 3, 3) ;
- W = (k + 1, 1, k + 2, 3) ;
- U = (1, 2, k + 2, k + 2).

| Matrice | Lignes R₁ à R₅ (classes) | Conclusion |
|---|---|---|
| S2(k − 1, 3, 3, k − 1, 3) | I₆, I_{k+2}, I_{k+2}, P, P | P ∈ F |
| S3(3, 1, k + 1, 3, k − 1) | I_{k+2}, I_{k+2}, Pᶜ, I_{k+3}, Q | Q ∈ F |
| S2(2, 1, k + 2, 1, k + 1) | I_{k+3}, I_{k+2}, I_{k+3}, Qᶜ, X | X ∈ F |
| S3(1, k, 3, k + 1, 2) | I_{k+3}, I_{k+3}, Xᶜ, I_{k+3}, Y | Y ∈ F |
| S2(k, 1, 3, k, 3) | I₄, I_{k+3}, I_{k+3}, Yᶜ, Z | Z ∈ F |
| S3(1, 1, k + 2, 3, k) | I_{k+3}, I_{k+3}, Zᶜ, I_{k+2}, W | W ∈ F |
| S2(1, 2, k + 1, 1, k + 2) | I_{k+3}, I_{k+3}, I_{k+3}, Wᶜ, U | U ∈ F |
| S3(2, k − 1, 3, k + 2, 1) | I_{k+2}, I_{k+3}, Uᶜ, I_{k+2}, Pᶜ | conflit |

Remarque : S2(k − 1, 3, 3, k − 1, 3) = 1^{k−1} 6³ 5³ 2^{k−1} 3³ est le miroir de M1 = 1^p 3³ 2^p 5³ 6³ (p = k − 1), lu dans l'ordre inverse des plages.

**Lemme 4 de C.** On suppose h(k + 3) = 1, donc h(k + 4) = 0, et h(4) = h(6) = h(k) = h(k + 1) = h(k + 2) = 0. On pose :
- U′ = (1, k + 2, k + 2, 2) ;
- V′ = (3, k, 2, k + 2) ;
- W′ = (1, k + 4, 3, k − 1) ;
- Z′ = (k, k + 3, 1, 3).

| Matrice | Lignes R₁ à R₅ (classes) | Conclusion |
|---|---|---|
| S2(k − 1, 3, 3, k − 1, 3) | I₆, I_{k+2}, I_{k+2}, P, P | P ∈ F |
| S3(1, k − 1, 3, k + 2, 2) | I_{k+2}, I_{k+4}, U′, I_{k+2}, Pᶜ | U′ ∈ F |
| S2(2, 1, k, 2, k + 2) | I_{k+1}, I_{k+4}, I_{k+4}, V′, U′ᶜ | V′ ∈ F |
| S3(1, 2, k + 2, 3, k − 1) | I_{k+4}, I_{k+2}, W′, I_{k+2}, V′ᶜ | W′ ∈ F |
| S2(k − 1, 1, k + 3, 1, 3) | I_{k+4}, I₄, I_{k+2}, Z′, W′ᶜ | Z′ ∈ F |
| S4(3, k, 3, k, 1) | I_k, I_{k+4}, Z′ᶜ, I_{k+4}, I_{k+4} | conflit |

Chaque ligne de ces deux tableaux a été recalculée à la main, puis par programme, par classes, pour toutes les arités impaires de 13 à 251 (lemme 3) et de 15 à 251 (lemme 4). **Aucun écart** avec le rapport de C.

## 12. Portée

**Ce que le théorème ferme (démontré).**
- La proposition 6 du cycle 82 dit : s'il existe des symétries invariantes par rotation à des arités impaires arbitrairement grandes, la condition 2-à-1 aléatoire de Banakh et Michno (2026) échoue pour tout choix (C, τ, Sel). Une symétrie y est pliée et idempotente (CYC-0082, §0, fait 0.1).
- Le théorème dit qu'il n'y en a à aucune arité impaire ≥ 9 ; la remarque du cycle 82 l'exclut en arité paire. L'hypothèse de la proposition 6 est donc fausse, et cette voie de contre-exemple est fermée à toutes les arités, y compris aux arités premières.

**Ce qu'il ne dit pas.**
- Rien sur la condition 2-à-1 aléatoire elle-même. L'absence de symétries cycliques est une conséquence attendue de la dureté, pas une preuve de la condition.
- Rien sur la borne d'influence C2, ni sur la dureté conditionnelle du cas nº 16 (théorème 9 du cycle 82).
- Rien sur les symétries invariantes par d'autres groupes transitifs que le groupe cyclique.
- Rien sur les fonctions non idempotentes : ¬MAJ_n existe à toute arité impaire (section 8).
- Aucune conclusion sur P contre NP.

**[Inférence] Pas de sandwich fini traitable.** L'argument repose sur l'énoncé du théorème 6 d'Asimi et Barto (2021), relevé par le bibliothécaire et non relu par moi : si CSP(C) n'est pas NP-complet, C a un polymorphisme cyclique d'arité p pour tout premier p > |C| (Barto et Kozik, 2012). On prend 𝔸 = ({0,1} ; A, ≠, {0}, {1}) et 𝔹 = ({0,1} ; OU₅, ≠, {0}, {1}) comme au cycle 82, et un C fini avec des homomorphismes h₁ : 𝔸 → C et h₂ : C → 𝔹.
- Soit c un polymorphisme cyclique de C d'arité p. Alors x ↦ h₂(c(h₁(x₁), …, h₁(x_p))) est une symétrie cyclique d'arité p, au sens du fait 0.1 du cycle 82.
- Pour p premier > max(|C|, 7), c'est impossible par le théorème. Donc **CSP(C) est NP-complet pour tout tel C**.
- « fiPCSP(A, OU₅) n'est pas finiment traitable » en découle si « traitable » signifie « non NP-complet », ou sous P ≠ NP si cela signifie « résoluble en temps polynomial » (écart 7).
- Il suffirait de l'absence à une infinité d'arités premières.

**[Inférence] BLP.** La caractérisation de Barto, Bulín, Krokhin et Opršal (2021) dit que BLP résout un PCSP si et seulement s'il a des polymorphismes symétriques de toutes les arités. Elle donne que BLP ne résout pas fiPCSP(A, OU₅), mais l'arité 2 suffit déjà (écart 6) : le théorème n'ajoute rien à cette conclusion. Rien n'est dit de BLP + AIP.

**Outil réutilisable** (proposé par les trois rapports, non éprouvé ailleurs) : fermeture par union disjointe ; puis forçage de la majorité sur les arcs par récurrence ; puis chaîne finale sur des mots à deux arcs, à paramètres affines en n. Candidats pour l'éprouver : d'autres couples (A, OU_k) du carnet, ou d'autres groupes transitifs.

## Références

- Banakh et Michno (2026) : D. Banakh, K. Michno, *Boolean PCSPs through the lens of Fourier Analysis*, arXiv 2604.22742 ; cité pour la condition 2-à-1 aléatoire, d'après l'énoncé et le cycle 82 ; non relu ici.
- Asimi et Barto (2021) : K. Asimi, L. Barto, *Finitely (In)tractable Promise Constraint Satisfaction Problems*, MFCS 2021, DOI 10.4230/LIPIcs.MFCS.2021.11, arXiv 2010.04618 ; théorème 6, d'après le dossier du bibliothécaire ; non relu ici.
- Barto et Kozik (2012) : L. Barto, M. Kozik, *Absorbing Subalgebras, Cyclic Terms, and the Constraint Satisfaction Problem*, Logical Methods in Computer Science 8(1:7), arXiv 1201.0557 ; lu à travers Asimi et Barto (2021) par le bibliothécaire.
- Barto, Bulín, Krokhin et Opršal (2021) : *Algebraic approach to promise constraint satisfaction*, Journal of the ACM 68(4), DOI 10.1145/3457606, arXiv 1811.00970 ; caractérisation de BLP, numéro de théorème non vérifié.
- Pièces du dépôt :
  - `laboratoire/01_PROBLEM/cycle-0083/spec.md` et `carte.md` ;
  - `laboratoire/03_EXPLORATION/CYC-0083-A.md`, `-B.md`, `-C.md` et `-confrontation.md` ;
  - `laboratoire/02_LITERATURE/CYC-0083-sources.md` et `CYC-0083-recherche-c.md` ;
  - `laboratoire/05_PROOFS/DRAFTS/CYC-0082.md` (§0, proposition 6) ;
  - `laboratoire/06_LEAN/CYC-0083/cible.lean.txt` ;
  - `fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md`.
- Programmes, dans le dossier de travail `/tmp/session` :
  - `cyc83-redac/controle_lignes.py` et `cyc83-redac/test_adverse.py` (ce document) ;
  - `cyc83-b/verifier_preuve.py` (B) ;
  - `cyc83-a/preuve_uniforme.py` (A).

## Coût

Rédaction : environ 190 000 tokens, sans compter les explorations. Calcul : environ 2 minutes sur un cœur pour les passes complètes (25 s jusqu'à 151, 44 s de 153 à 401, 23 s pour les reprises du lemme 3 de A, 2 s pour les contrôles relancés de A et de B), plus une première passe abandonnée d'environ 20 minutes, où la matrice de fermeture était testée pour tous (x, y) jusqu'à 401. Aucun solveur n'a été appelé.
