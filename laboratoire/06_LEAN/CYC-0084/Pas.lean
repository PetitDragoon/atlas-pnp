/-
CYC-0084 · Pièces autonomes du théorème 1, sans Mathlib (préambule `Init` seul).

* `identite`      : 2·binom(n,2) + 3·binom(n,3) = n·binom(n,2), pour tout n (lemme 4, d = n·p).
* `pas_entier`    : passage de l'isopérimétrie, sous sa forme entière 4^e ≤ s^s, à un pas
                    N·a ≤ L·s, si N·a ≤ 2e et s ≤ 2^L (proposition 3 sans logarithme réel).
* `iteration`     : q pas multiplicatifs N·f(j − n) ≤ L·f(j) donnent N^q·f(m − qn) ≤ L^q·f(m).
* `theoreme1_reduit` : la forme multiplicative du théorème 1, (2^n)^p·f(m − d) ≤ L^p·f(m),
                    pour toute suite f qui vérifie le pas jusqu'à m.

Cas témoin n = 103 : `a_103`, `d_103`, `certificat_103` (L^p·2^412241 ≤ N^p, L = 24 102 120),
`corollaire_103` (θ₁₀₃ ≤ 2^(−412 241) si le pas vaut).

Ce qui n'est PAS prouvé ici : le modèle de circuits, E(j), le lemme 2 (coût n),
l'isopérimétrie 4^e(S) ≤ |S|^|S| elle-même. Ils restent des hypothèses explicites.
-/

namespace Cyc84

/-- Coefficient binomial par la règle de Pascal. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- p = binom(n, 2). -/
def p (n : Nat) : Nat := binom n 2

/-- d = 2p + 3·binom(n, 3), comme dans l'énoncé du cycle. -/
def d (n : Nat) : Nat := 2 * binom n 2 + 3 * binom n 3

theorem binom_zero (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem binom_one (n : Nat) : binom n 1 = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [binom, binom_zero, ih]; omega

theorem binom_succ_two (n : Nat) : binom (n + 1) 2 = n + binom n 2 := by
  show binom n 1 + binom n 2 = n + binom n 2
  rw [binom_one]

theorem binom_succ_three (n : Nat) : binom (n + 1) 3 = binom n 2 + binom n 3 := rfl

theorem binom_two (n : Nat) : 2 * binom n 2 + n = n * n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [binom_succ_two]
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega

/-- Lemme 4 : d = n·p, pour tout n. -/
theorem identite (n : Nat) : 2 * binom n 2 + 3 * binom n 3 = n * binom n 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h2 := binom_two n
    rw [binom_succ_two, binom_succ_three]
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul]
    omega

theorem d_eq (n : Nat) : d n = p n * n := by
  unfold d p
  rw [identite, Nat.mul_comm]

/-- Proposition 3 en entiers : si chaque point de A (a points) a ses N voisins dans S
(s points), la somme des degrés N·a est au plus 2e ; l'isopérimétrie entière 4^e ≤ s^s
et s ≤ 2^L donnent N·a ≤ L·s. -/
theorem pas_entier (N a s L e : Nat) (hdeg : N * a ≤ 2 * e) (hiso : 4 ^ e ≤ s ^ s)
    (hL : s ≤ 2 ^ L) : N * a ≤ L * s := by
  have h1 : 2 ^ (N * a) ≤ 2 ^ (2 * e) := Nat.pow_le_pow_right (by decide) hdeg
  have h2 : 2 ^ (2 * e) = 4 ^ e := by rw [Nat.pow_mul]
  have h3 : s ^ s ≤ (2 ^ L) ^ s := Nat.pow_le_pow_left hL s
  have h4 : (2 ^ L) ^ s = 2 ^ (L * s) := (Nat.pow_mul 2 L s).symm
  have h5 : 2 ^ (N * a) ≤ 2 ^ (L * s) := by
    rw [h4] at h3; rw [h2] at h1
    exact Nat.le_trans h1 (Nat.le_trans hiso h3)
  exact (Nat.pow_le_pow_iff_right (by decide)).mp h5

/-- Itération des pas : q pas de n portes. -/
theorem iteration (N L n M : Nat) (f : Nat → Nat)
    (pas : ∀ j, n ≤ j → j ≤ M → N * f (j - n) ≤ L * f j) :
    ∀ q m, q * n ≤ m → m ≤ M → N ^ q * f (m - q * n) ≤ L ^ q * f m := by
  intro q
  induction q with
  | zero => intro m _ _; simp
  | succ q ih =>
    intro m h1 h2
    rw [Nat.succ_mul] at h1
    have hn : n ≤ m := by omega
    have e : m - (q + 1) * n = (m - n) - q * n := by rw [Nat.succ_mul]; omega
    have h := ih (m - n) (by omega) (by omega)
    have hp := pas m hn h2
    calc N ^ (q + 1) * f (m - (q + 1) * n)
        = N ^ q * f ((m - n) - q * n) * N := by
          rw [e, Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm N, ← Nat.mul_assoc]
      _ ≤ L ^ q * f (m - n) * N := Nat.mul_le_mul_right _ h
      _ = L ^ q * (N * f (m - n)) := by rw [Nat.mul_assoc, Nat.mul_comm (f _) N]
      _ ≤ L ^ q * (L * f m) := Nat.mul_le_mul_left _ hp
      _ = L ^ (q + 1) * f m := by
          rw [Nat.pow_succ, Nat.mul_assoc]

/-- Théorème 1 sous forme multiplicative, pour toute suite f qui vérifie le pas de
la proposition 3 (forme entière) jusqu'à m. Avec f j = |E_j| et L ≥ log₂|E_m|, c'est
N^p·|E_{m−d}| ≤ L^p·|E_m|, soit θ ≤ (L/N)^p. -/
theorem theoreme1_reduit (n m L : Nat) (f : Nat → Nat) (hd : d n ≤ m)
    (pas : ∀ j, n ≤ j → j ≤ m → 2 ^ n * f (j - n) ≤ L * f j) :
    (2 ^ n) ^ p n * f (m - d n) ≤ L ^ p n * f m := by
  rw [d_eq] at hd ⊢
  exact iteration (2 ^ n) L n m f pas (p n) m hd (Nat.le_refl m)

/-! ### Cas témoin (c, β) = (1, 1/4), n = 103 : partie arithmétique seulement -/

/-- a = ⌊2^(103/4)/103⌋ = 547 879 : (a·103)^4 ≤ 2^103 < ((a+1)·103)^4. -/
theorem a_103 : (547879 * 103) ^ 4 ≤ 2 ^ 103 ∧ 2 ^ 103 < (547880 * 103) ^ 4 := by decide

theorem p_103 : p 103 = 5253 := by
  have h := binom_two 103
  unfold p; omega

theorem d_103 : d 103 = 541059 := by
  rw [d_eq, p_103]

/-- ⌈log₂(a + 1)⌉ = 20 : 2^19 < a + 1 ≤ 2^20. -/
theorem log_103 : 2 ^ 19 < 547879 + 1 ∧ 547879 + 1 ≤ 2 ^ 20 := by decide

/-- L = 4m + (2m + 1)·20 = 24 102 120, avec m = a − n − 1 = 547 775. -/
theorem L_103 : 4 * 547775 + (2 * 547775 + 1) * 20 = 24102120 ∧ 547879 - 103 - 1 = 547775 := by
  decide

set_option exponentiation.threshold 600000 in
/-- L^p · 2^412241 ≤ N^p à n = 103 (vérifié par le noyau, sans `native_decide`). -/
theorem certificat_103 : 24102120 ^ 5253 * 2 ^ 412241 ≤ (2 ^ 103) ^ 5253 := by decide

set_option exponentiation.threshold 600000 in
/-- L'exposant 412 241 est le plus grand possible avec ce L entier. -/
theorem certificat_103_serre : ¬ (24102120 ^ 5253 * 2 ^ 412242 ≤ (2 ^ 103) ^ 5253) := by
  decide

set_option exponentiation.threshold 600000 in
/-- Corollaire conditionnel : si f (= |E_j|) vérifie le pas de la proposition 3 avec
L = 24 102 120 jusqu'à m = 547 775, alors 2^412241 · f(m − d) ≤ f(m), soit θ₁₀₃ ≤ 2^(−412 241). -/
theorem corollaire_103 (f : Nat → Nat)
    (pas : ∀ j, 103 ≤ j → j ≤ 547775 → 2 ^ 103 * f (j - 103) ≤ 24102120 * f j) :
    2 ^ 412241 * f (547775 - 541059) ≤ f 547775 := by
  have h := theoreme1_reduit 103 547775 24102120 f (by rw [d_103]; decide) pas
  rw [p_103, d_103] at h
  have hpos : 0 < 24102120 ^ 5253 := Nat.pow_pos (by decide)
  apply Nat.le_of_mul_le_mul_left _ hpos
  rw [← Nat.mul_assoc]
  exact Nat.le_trans (Nat.mul_le_mul_right _ certificat_103) h

end Cyc84

#print axioms Cyc84.identite
#print axioms Cyc84.d_eq
#print axioms Cyc84.pas_entier
#print axioms Cyc84.iteration
#print axioms Cyc84.theoreme1_reduit
#print axioms Cyc84.a_103
#print axioms Cyc84.d_103
#print axioms Cyc84.certificat_103
#print axioms Cyc84.certificat_103_serre
#print axioms Cyc84.corollaire_103
