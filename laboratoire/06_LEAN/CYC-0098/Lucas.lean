/-
CYC-0098 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Fichier 3 sur 4 : le cœur arithmétique de la retenue de Lucas (preuve du théorème 2.2).

Énoncé : si N = m·p^T + c avec T ≥ 1, 1 ≤ m ≤ p − 1 et 1 ≤ c < p^T, alors C(N, c) ≡ 1 et
C(N − s, c) ≡ 0 (mod p) pour 1 ≤ s ≤ c.

Le cœur de Lean ne contient ni les coefficients binomiaux ni le théorème de Lucas, et la recette
interdit Mathlib. L'énoncé est donc prouvé sur une plage finie, par `decide` :
p ∈ {2, 3, 5, 7} et N ≤ 127. `choose` est la définition par la règle de Pascal (la même que
`binom` au cycle 94). Le calcul passe par une table des lignes du triangle de Pascal, et
`table_choose` prouve, pour tout n ≤ B et tout k, que la table donne `choose n k`.

NON prouvé ici : l'énoncé pour N > 127 ou pour p ≥ 11 ; le théorème de Lucas lui-même.
-/
namespace Cyc98

/-- Coefficient binomial, par la règle de Pascal. -/
def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => choose n k + choose n (k + 1)

/-- Ligne n du triangle de Pascal, calculée ligne après ligne. -/
def ligne : Nat → List Nat
  | 0 => [1]
  | n + 1 => List.zipWith (· + ·) (ligne n ++ [0]) (0 :: ligne n)

theorem ligne_length : ∀ n, (ligne n).length = n + 1
  | 0 => rfl
  | n + 1 => by simp [ligne, ligne_length n]

theorem choose_grand : ∀ n k, n < k → choose n k = 0
  | 0, k + 1, _ => rfl
  | n + 1, k + 1, h => by
    simp only [choose]
    rw [choose_grand n k (by omega), choose_grand n (k + 1) (by omega)]

theorem ligne_getD : ∀ n k, (ligne n).getD k 0 = choose n k
  | 0, 0 => rfl
  | 0, k + 1 => by simp [ligne, choose]
  | n + 1, k => by
    have hl := ligne_length n
    simp only [ligne, List.getD_eq_getElem?_getD, List.getElem?_zipWith]
    cases k with
    | zero =>
      have h0 : (ligne n)[0]? = some 1 := by
        rw [List.getElem?_eq_getElem (by omega)]
        have := ligne_getD n 0
        simp only [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem (show 0 < (ligne n).length by omega),
          Option.getD_some, choose] at this
        rw [this]
      rw [List.getElem?_append_left (show 0 < (ligne n).length by omega), h0]
      simp [choose]
    | succ k =>
      have e1 := ligne_getD n k
      have e2 := ligne_getD n (k + 1)
      simp only [List.getD_eq_getElem?_getD] at e1 e2
      simp only [choose, List.getElem?_cons_succ]
      by_cases hk : k + 1 < (ligne n).length
      · rw [List.getElem?_append_left hk, List.getElem?_eq_getElem hk,
            List.getElem?_eq_getElem (show k < (ligne n).length by omega)]
        rw [List.getElem?_eq_getElem hk] at e2
        rw [List.getElem?_eq_getElem (show k < (ligne n).length by omega)] at e1
        simp only [Option.getD_some] at e1 e2 ⊢
        omega
      · have hk' : k + 1 = (ligne n).length ∨ k + 1 > (ligne n).length := by omega
        rcases hk' with he | hg
        · rw [List.getElem?_append_right (by omega), List.getElem?_eq_getElem (show k < (ligne n).length by omega)]
          rw [List.getElem?_eq_getElem (show k < (ligne n).length by omega)] at e1
          simp only [Option.getD_some] at e1
          rw [choose_grand n (k + 1) (by omega)]
          simp [he, e1]
        · rw [choose_grand n k (by omega), choose_grand n (k + 1) (by omega)]
          rw [List.getElem?_eq_none (show (ligne n ++ [0]).length ≤ k + 1 by simp; omega)]
          simp

/-- Les lignes 0 à B, chacune calculée à partir de la précédente. -/
def lignesDe : Nat → List Nat → List (List Nat)
  | 0, r => [r]
  | k + 1, r => r :: lignesDe k (List.zipWith (· + ·) (r ++ [0]) (0 :: r))

theorem lignesDe_get : ∀ k j i, i ≤ k → (lignesDe k (ligne j)).getD i [] = ligne (j + i)
  | 0, j, 0, _ => rfl
  | k + 1, j, 0, _ => rfl
  | k + 1, j, i + 1, h => by
    simp only [lignesDe, List.getD_cons_succ]
    have := lignesDe_get k (j + 1) i (by omega)
    simp only [ligne] at this
    rw [this]; congr 1; omega

def table (B : Nat) : List (List Nat) := lignesDe B [1]

theorem table_choose (B n k : Nat) (h : n ≤ B) : ((table B).getD n []).getD k 0 = choose n k := by
  have := lignesDe_get B 0 n h
  simp only [ligne, Nat.zero_add] at this
  simp only [table]
  rw [this, ligne_getD]

end Cyc98

namespace Cyc98

def ch (tab : List (List Nat)) (n k : Nat) : Nat := (tab.getD n []).getD k 0

/-- Le contrôle, pour un quadruplet (p, T, m, c) : C(N, c) ≡ 1 et C(N − s, c) ≡ 0 pour 1 ≤ s ≤ c. -/
def lucasOK (tab : List (List Nat)) (p T m c : Nat) : Bool :=
  (ch tab (m * p ^ T + c) c % p == 1) &&
  (List.range c).all (fun s => ch tab (m * p ^ T + c - (s + 1)) c % p == 0)

/-- Tous les quadruplets avec T ≤ B, 1 ≤ m ≤ p − 1, 1 ≤ c < p^T et N ≤ B. -/
def lucasTout (B p : Nat) : Bool :=
  let tab := table B
  (List.range (B + 1)).all (fun T => !(decide (p ^ T ≤ B)) || (List.range p).all (fun m =>
    (List.range (p ^ T)).all (fun c =>
      !(decide (1 ≤ T) && decide (1 ≤ m) && decide (1 ≤ c) && decide (m * p ^ T + c ≤ B)) ||
        lucasOK tab p T m c)))

end Cyc98

namespace Cyc98

theorem lucas_de (B p : Nat) (hp : 2 ≤ p) (h : lucasTout B p = true) (T m c : Nat)
    (hT : 1 ≤ T) (hm1 : 1 ≤ m) (hm2 : m ≤ p - 1) (hc1 : 1 ≤ c) (hc2 : c < p ^ T)
    (hB : m * p ^ T + c ≤ B) :
    choose (m * p ^ T + c) c % p = 1 ∧
      ∀ s, 1 ≤ s → s ≤ c → choose (m * p ^ T + c - s) c % p = 0 := by
  have hpT : p ^ T ≤ B := by
    have : p ^ T ≤ m * p ^ T := Nat.le_mul_of_pos_left _ (by omega)
    omega
  have hTB : T < B + 1 := by
    have h2 : 2 ^ T ≤ p ^ T := Nat.pow_le_pow_left hp T
    have h3 : T < 2 ^ T := Nat.lt_two_pow_self
    omega
  simp only [lucasTout, List.all_eq_true, List.mem_range, Bool.or_eq_true, Bool.not_eq_true',
    decide_eq_false_iff_not] at h
  rcases h T hTB with h | h
  · exact absurd hpT h
  have hl := h m (by omega) c hc2
  have hx : (decide (1 ≤ T) && decide (1 ≤ m) && decide (1 ≤ c) && decide (m * p ^ T + c ≤ B)) = true := by
    simp [hT, hm1, hc1, hB]
  rcases hl with hl | hl
  · rw [hx] at hl; exact absurd hl (by decide)
  simp only [lucasOK, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, List.mem_range] at hl
  obtain ⟨h1, h2⟩ := hl
  refine ⟨?_, ?_⟩
  · rw [← table_choose B _ _ hB]; exact h1
  · intro s hs1 hs2
    have := h2 (s - 1) (by omega)
    rw [show m * p ^ T + c - (s - 1 + 1) = m * p ^ T + c - s by omega] at this
    rw [← table_choose B _ _ (by omega)]; exact this

set_option maxRecDepth 100000 in
/-- Le contrôle fini, pour p ∈ {2, 3, 5, 7} et N ≤ 127. -/
theorem lucas_controle_127 :
    lucasTout 127 2 = true ∧ lucasTout 127 3 = true ∧ lucasTout 127 5 = true ∧ lucasTout 127 7 = true := by
  decide

/-- Cœur arithmétique de la retenue de Lucas (théorème 2.2), sur une plage finie : pour
p ∈ {2, 3, 5, 7}, T ≥ 1, 1 ≤ m ≤ p − 1, 1 ≤ c < p^T et N = m·p^T + c ≤ 127,
C(N, c) ≡ 1 et C(N − s, c) ≡ 0 (mod p) pour 1 ≤ s ≤ c. -/
theorem retenue_lucas (p : Nat) (hp : p = 2 ∨ p = 3 ∨ p = 5 ∨ p = 7) (T m c : Nat)
    (hT : 1 ≤ T) (hm1 : 1 ≤ m) (hm2 : m ≤ p - 1) (hc1 : 1 ≤ c) (hc2 : c < p ^ T)
    (hB : m * p ^ T + c ≤ 127) :
    choose (m * p ^ T + c) c % p = 1 ∧
      ∀ s, 1 ≤ s → s ≤ c → choose (m * p ^ T + c - s) c % p = 0 := by
  obtain ⟨h2, h3, h5, h7⟩ := lucas_controle_127
  rcases hp with rfl | rfl | rfl | rfl
  · exact lucas_de 127 2 (by decide) h2 T m c hT hm1 hm2 hc1 hc2 hB
  · exact lucas_de 127 3 (by decide) h3 T m c hT hm1 hm2 hc1 hc2 hB
  · exact lucas_de 127 5 (by decide) h5 T m c hT hm1 hm2 hc1 hc2 hB
  · exact lucas_de 127 7 (by decide) h7 T m c hT hm1 hm2 hc1 hc2 hB

end Cyc98

#print axioms Cyc98.ligne_length
#print axioms Cyc98.choose_grand
#print axioms Cyc98.ligne_getD
#print axioms Cyc98.lignesDe_get
#print axioms Cyc98.table_choose
#print axioms Cyc98.lucas_de
#print axioms Cyc98.lucas_controle_127
#print axioms Cyc98.retenue_lucas
