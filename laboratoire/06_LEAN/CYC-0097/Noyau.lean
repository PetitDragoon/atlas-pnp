/-
CYC-0097 · Formalisation du noyau, sans Mathlib (préambule `Init` seul, Lean 4.24.0).

Développement autonome. Aucune cible n'est figée pour ce cycle : ce fichier ne
prétend à aucune correspondance formelle avec l'énoncé entier du cycle.

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0097.md` contrôlées ici, sous
forme abstraite (famille finie indexée par une liste, élément H quelconque) :

I.    Structure : semi-anneau commutatif à addition idempotente (`SAI`), ordre
      naturel x ≼ y :⇔ x ⊞ y = y ; L0.1 (ordre), L0.2 (`monotonie`),
      L0.3 (`scission`, `scission_somme`), L0.4 (`distingue_iff`).
II.   Lemme 1.1 (`irredondance`, `irredondance_famille`) et ses conséquences
      (`distincts_de`, `non_nul_de`).
III.  Lemme 1.2 : injectivité des sous-sommes d'une famille irrédondante
      (`sous_sommes_injectives`) et borne 2^m ≤ |S| (`borne_cardinal`) ;
      admissible ⇒ irrédondante (`admissible_irredondante`).
IV.   Lemme 2.1 (`localisation`, `localisation_f`) et lemme 2.2, carré d'une
      somme de préfixe (`carre_somme`, `prefixe_vivant_iff`).
V.    Instanciation aux objets de l'énoncé : u_a produit des rails,
      H somme sur les couples ordonnés distincts (`H`, `croise_le_H`,
      `irredondance_objets`, `localisation_objets`).
-/

namespace Cyc97

universe u

/-! ## I. Structure et ordre -/

/-- Semi-anneau commutatif à addition idempotente. -/
class SAI (S : Type u) where
  add : S → S → S
  mul : S → S → S
  zero : S
  one : S
  add_assoc : ∀ x y z : S, add (add x y) z = add x (add y z)
  add_comm : ∀ x y : S, add x y = add y x
  add_zero : ∀ x : S, add x zero = x
  add_idem : ∀ x : S, add x x = x
  mul_assoc : ∀ x y z : S, mul (mul x y) z = mul x (mul y z)
  mul_comm : ∀ x y : S, mul x y = mul y x
  mul_one : ∀ x : S, mul x one = x
  mul_add : ∀ x y z : S, mul x (add y z) = add (mul x y) (mul x z)
  mul_zero : ∀ x : S, mul x zero = zero
  zero_ne_one : zero ≠ one

namespace SAI

variable {S : Type u} [SAI S]

local infixl:65 " ⊞ " => SAI.add
local infixl:70 " ⊠ " => SAI.mul

/-- Ordre naturel : x ≼ y quand x ⊞ y = y. -/
def le (x y : S) : Prop := x ⊞ y = y

local infix:50 " ≼ " => SAI.le

theorem add_left_comm (x y z : S) : x ⊞ (y ⊞ z) = y ⊞ (x ⊞ z) := by
  rw [← add_assoc, add_comm x y, add_assoc]

theorem zero_add (x : S) : zero ⊞ x = x := by rw [add_comm, add_zero]

theorem add_mul (x y z : S) : (x ⊞ y) ⊠ z = (x ⊠ z) ⊞ (y ⊠ z) := by
  rw [mul_comm, mul_add, mul_comm z x, mul_comm z y]

-- L0.1
theorem le_refl (x : S) : x ≼ x := add_idem x

theorem le_antisymm {x y : S} (h1 : x ≼ y) (h2 : y ≼ x) : x = y := by
  unfold le at h1 h2; rw [← h2, add_comm, h1]

theorem le_trans {x y w : S} (h1 : x ≼ y) (h2 : y ≼ w) : x ≼ w := by
  unfold le at *; rw [← h2, ← add_assoc, h1]

theorem zero_le (x : S) : zero ≼ x := zero_add x

/-- x ≼ h ↔ h ⊞ x = h (absorption). -/
theorem le_iff_absorbe (x h : S) : x ≼ h ↔ h ⊞ x = h := by
  unfold le; rw [add_comm]

-- L0.2
/-- Monotonie du produit. -/
theorem monotonie {x y : S} (w : S) (h : x ≼ y) : w ⊠ x ≼ w ⊠ y := by
  unfold le at *; rw [← mul_add, h]

theorem monotonie_droite {x y : S} (w : S) (h : x ≼ y) : x ⊠ w ≼ y ⊠ w := by
  rw [mul_comm x w, mul_comm y w]; exact monotonie w h

-- L0.3
/-- Scission : une somme est sous h si et seulement si chaque terme l'est. -/
theorem scission (x y h : S) : x ⊞ y ≼ h ↔ (x ≼ h ∧ y ≼ h) := by
  unfold le
  constructor
  · intro e
    constructor
    · rw [← e, ← add_assoc, ← add_assoc, add_idem]
    · have e' : y ⊞ x ⊞ h = h := by rw [add_comm y x]; exact e
      rw [← e', ← add_assoc, ← add_assoc, add_idem]
  · intro ⟨hx, hy⟩
    rw [add_assoc, hy, hx]

theorem le_add_gauche (x y : S) : x ≼ x ⊞ y := ((scission x y _).1 (le_refl _)).1

theorem le_add_droite (x y : S) : y ≼ x ⊞ y := ((scission x y _).1 (le_refl _)).2

/-- Somme finie indexée par une liste. -/
def somme {α : Type} (l : List α) (f : α → S) : S :=
  l.foldr (fun a acc => f a ⊞ acc) zero

@[simp] theorem somme_nil {α : Type} (f : α → S) : somme [] f = zero := rfl

@[simp] theorem somme_cons {α : Type} (a : α) (l : List α) (f : α → S) :
    somme (a :: l) f = f a ⊞ somme l f := rfl

/-- Scission pour une somme finie. -/
theorem scission_somme {α : Type} (l : List α) (f : α → S) (h : S) :
    somme l f ≼ h ↔ ∀ a ∈ l, f a ≼ h := by
  induction l with
  | nil => simp [zero_le]
  | cons b l ih =>
    rw [somme_cons, scission, ih]
    simp

theorem le_somme {α : Type} {l : List α} {a : α} (f : α → S) (ha : a ∈ l) :
    f a ≼ somme l f :=
  (scission_somme l f _).1 (le_refl _) a ha

theorem mul_somme {α : Type} (w : S) (l : List α) (f : α → S) :
    w ⊠ somme l f = somme l (fun a => w ⊠ f a) := by
  induction l with
  | nil => exact mul_zero w
  | cons b l ih => rw [somme_cons, somme_cons, mul_add, ih]

theorem somme_add {α : Type} (l : List α) (f g : α → S) :
    somme l (fun a => f a ⊞ g a) = somme l f ⊞ somme l g := by
  induction l with
  | nil => exact (add_idem _).symm
  | cons b l ih =>
    rw [somme_cons, somme_cons, somme_cons, ih, add_assoc, add_assoc,
      add_left_comm (g b)]

/-- Comparaison de deux sous-sommes : si p ⇒ q sur l, alors Σ_p ≼ Σ_q. -/
theorem somme_filtre_mono {α : Type} (l : List α) (f : α → S) (p q : α → Bool)
    (hpq : ∀ a ∈ l, p a = true → q a = true) :
    somme (l.filter p) f ≼ somme (l.filter q) f := by
  rw [scission_somme]
  intro a ha
  rw [List.mem_filter] at ha
  exact le_somme f (List.mem_filter.2 ⟨ha.1, hpq a ha.1 ha.2⟩)

-- L0.4
/-- G = H ⊞ x diffère de H si et seulement si x n'est pas sous H. -/
theorem distingue_iff (H x : S) : H ⊞ x ≠ H ↔ ¬ (x ≼ H) := by
  rw [le_iff_absorbe]

/-! ## II. Irrédondance (lemme 1.1) -/

/-- Forme abstraite du lemme 1.1. Si les produits croisés u a ⊠ u b (b ≠ a, b ∈ l)
sont sous H et que u a ⊠ u a ne l'est pas, alors u a n'est pas sous la somme des
u b, b ≠ a. -/
theorem irredondance {α : Type} [DecidableEq α] (l : List α) (u : α → S) (H : S) (a : α)
    (hcroise : ∀ b ∈ l, b ≠ a → u a ⊠ u b ≼ H)
    (hcarre : ¬ (u a ⊠ u a ≼ H)) :
    ¬ (u a ≼ somme (l.filter (fun b => b ≠ a)) u) := by
  intro hle
  apply hcarre
  apply le_trans (monotonie (u a) hle)
  rw [mul_somme, scission_somme]
  intro b hb
  rw [List.mem_filter] at hb
  exact hcroise b hb.1 (by simpa using hb.2)

/-- Lemme 1.1 pour toute la famille : hypothèse croisée sur tous les couples
distincts ; chaque indice dont le carré n'est pas sous H est irrédondant. -/
theorem irredondance_famille {α : Type} [DecidableEq α] (l : List α) (u : α → S) (H : S)
    (hcroise : ∀ a ∈ l, ∀ b ∈ l, a ≠ b → u a ⊠ u b ≼ H) :
    ∀ a ∈ l, ¬ (u a ⊠ u a ≼ H) → ¬ (u a ≼ somme (l.filter (fun b => b ≠ a)) u) :=
  fun a ha hc => irredondance l u H a (fun b hb hne => hcroise a ha b hb (Ne.symm hne)) hc

/-- Conséquence de 1.1 : deux indices distincts de carrés non sous H ont des
valeurs distinctes. -/
theorem distincts_de {α : Type} (u : α → S) (H : S) (a b : α)
    (hcroise : u a ⊠ u b ≼ H) (hcarre : ¬ (u a ⊠ u a ≼ H)) : u a ≠ u b := by
  intro e; apply hcarre; rw [← e] at hcroise; exact hcroise

/-- Conséquence de 1.1 : un indice de carré non sous H a une valeur non nulle. -/
theorem non_nul_de (y H : S) (hcarre : ¬ (y ⊠ y ≼ H)) : y ≠ zero := by
  intro e; apply hcarre; rw [e, mul_zero]; exact zero_le H

/-! ## III. Sous-sommes injectives et borne 2^m ≤ |S| (lemme 1.2) -/

/-- Famille irrédondante sur la liste d'indices l. -/
def Irredondante {α : Type} [DecidableEq α] (l : List α) (u : α → S) : Prop :=
  ∀ a ∈ l, ¬ (u a ≼ somme (l.filter (fun b => b ≠ a)) u)

/-- Pour une famille irrédondante, deux sous-familles (données par des prédicats
I et J) de même somme coïncident sur l. -/
theorem sous_sommes_injectives {α : Type} [DecidableEq α] (l : List α) (u : α → S)
    (hirr : Irredondante l u) (I J : α → Bool)
    (heq : somme (l.filter I) u = somme (l.filter J) u) :
    ∀ a ∈ l, I a = J a := by
  -- Un indice dans I hors de J contredit l'irrédondance.
  have cle : ∀ (I J : α → Bool), somme (l.filter I) u = somme (l.filter J) u →
      ∀ a ∈ l, I a = true → J a = true := by
    intro I J heq a ha hI
    cases hJ : J a with
    | true => rfl
    | false =>
      exfalso
      apply hirr a ha
      have h1 : u a ≼ somme (l.filter I) u := le_somme u (List.mem_filter.2 ⟨ha, hI⟩)
      rw [heq] at h1
      apply le_trans h1
      apply somme_filtre_mono
      intro b _ hb
      have : b ≠ a := by intro e; rw [e, hJ] at hb; cases hb
      simpa using this
  intro a ha
  cases hI : I a with
  | true => exact (cle I J heq a ha hI).symm
  | false =>
    cases hJ : J a with
    | false => rfl
    | true =>
      have := cle J I heq.symm a ha hJ
      rw [hI] at this; cases this

/-- Toutes les listes de booléens de longueur k. -/
def masques : Nat → List (List Bool)
  | 0 => [[]]
  | k + 1 => (masques k).map (false :: ·) ++ (masques k).map (true :: ·)

theorem length_masques (k : Nat) : (masques k).length = 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [masques, ih, Nat.pow_succ]; omega

theorem mem_masques_length {k : Nat} {M : List Bool} (h : M ∈ masques k) : M.length = k := by
  induction k generalizing M with
  | zero => simp [masques] at h; simp [h]
  | succ k ih =>
    simp only [masques, List.mem_append, List.mem_map] at h
    rcases h with ⟨M', hM', rfl⟩ | ⟨M', hM', rfl⟩ <;> simp [ih hM']

theorem nodup_masques (k : Nat) : (masques k).Nodup := by
  induction k with
  | zero => simp [masques]
  | succ k ih =>
    simp only [masques]
    rw [List.nodup_append]
    refine ⟨?_, ?_, ?_⟩
    · exact List.Pairwise.map _ (fun a b h e => h (List.cons.inj e).2) ih
    · exact List.Pairwise.map _ (fun a b h e => h (List.cons.inj e).2) ih
    · intro x hx y hy e
      simp only [List.mem_map] at hx hy
      obtain ⟨_, _, rfl⟩ := hx
      obtain ⟨_, _, rfl⟩ := hy
      cases e

/-- Tiroirs : une liste sans répétition incluse dans L n'est pas plus longue que L. -/
theorem tiroirs {β : Type u} [DecidableEq β] (l L : List β) (hl : l.Nodup)
    (hsub : ∀ x ∈ l, x ∈ L) : l.length ≤ L.length := by
  induction l generalizing L with
  | nil => simp
  | cons a l ih =>
    rw [List.nodup_cons] at hl
    have haL : a ∈ L := hsub a (by simp)
    have h := ih (L.erase a) hl.2 (fun x hx => by
      have hxa : x ≠ a := fun e => hl.1 (e ▸ hx)
      exact (List.mem_erase_of_ne hxa).2 (hsub x (by simp [hx])))
    rw [List.length_erase_of_mem haL] at h
    have := List.length_pos_of_mem haL
    simp; omega

/-- Image sans répétition d'une liste sans répétition par une application
injective sur ses membres. -/
theorem nodup_map_inj {β : Type} {γ : Type u} (g : β → γ) (l : List β) (hl : l.Nodup)
    (hinj : ∀ x ∈ l, ∀ y ∈ l, g x = g y → x = y) : (l.map g).Nodup := by
  induction l with
  | nil => simp
  | cons M l ih =>
    rw [List.nodup_cons] at hl
    rw [List.map_cons, List.nodup_cons]
    refine ⟨?_, ih hl.2 (fun x hx y hy => hinj x (by simp [hx]) y (by simp [hy]))⟩
    intro hm
    rw [List.mem_map] at hm
    obtain ⟨N, hN, e⟩ := hm
    exact hl.1 (hinj N (by simp [hN]) M (by simp) e ▸ hN)

/-- Égalité de deux masques de même longueur lus par `getD`. -/
theorem masque_ext {k : Nat} {M N : List Bool} (hM : M.length = k) (hN : N.length = k)
    (h : ∀ i < k, M.getD i false = N.getD i false) : M = N := by
  apply List.ext_getElem?
  intro i
  by_cases hi : i < k
  · have := h i hi
    rw [List.getD_eq_getElem?_getD, List.getD_eq_getElem?_getD] at this
    rw [List.getElem?_eq_getElem (by omega), List.getElem?_eq_getElem (by omega)] at this ⊢
    simpa using this
  · rw [List.getElem?_eq_none (by omega), List.getElem?_eq_none (by omega)]

/-- Borne 2^m ≤ |S| : si S est énuméré par une liste `univ` et si la famille
u 0, …, u (m−1) est irrédondante, alors 2^m ≤ longueur de `univ`. -/
theorem borne_cardinal [DecidableEq S] (u : Nat → S) (m : Nat)
    (hirr : Irredondante (List.range m) u)
    (univ : List S) (huniv : ∀ x : S, x ∈ univ) :
    2 ^ m ≤ univ.length := by
  let g : List Bool → S := fun M => somme ((List.range m).filter (fun i => M.getD i false)) u
  have hinj : ∀ M ∈ masques m, ∀ N ∈ masques m, g M = g N → M = N := by
    intro M hM N hN e
    apply masque_ext (mem_masques_length hM) (mem_masques_length hN)
    intro i hi
    exact sous_sommes_injectives (List.range m) u hirr _ _ e i (List.mem_range.2 hi)
  have hnd : ((masques m).map g).Nodup := nodup_map_inj g _ (nodup_masques m) hinj
  have := tiroirs ((masques m).map g) univ hnd (fun x _ => huniv x)
  rw [List.length_map, length_masques] at this
  exact this

/-- Famille admissible (définition de ν) : chaque carré échappe à la somme des
produits croisés sur les couples ordonnés distincts. -/
def croises {α : Type} [DecidableEq α] (l : List α) (u : α → S) : S :=
  somme l (fun a => somme (l.filter (fun b => b ≠ a)) (fun b => u a ⊠ u b))

theorem croise_le {α : Type} [DecidableEq α] (l : List α) (u : α → S) {a b : α}
    (ha : a ∈ l) (hb : b ∈ l) (hne : a ≠ b) : u a ⊠ u b ≼ croises l u := by
  apply le_trans _ (le_somme _ ha)
  exact le_somme (fun b => u a ⊠ u b) (List.mem_filter.2 ⟨hb, by simpa using Ne.symm hne⟩)

/-- 1.2 : une famille admissible est irrédondante (ν ≤ β). -/
theorem admissible_irredondante {α : Type} [DecidableEq α] (l : List α) (u : α → S)
    (hadm : ∀ a ∈ l, ¬ (u a ⊠ u a ≼ croises l u)) : Irredondante l u :=
  fun a ha => irredondance l u (croises l u) a
    (fun _ hb hne => croise_le l u ha hb (Ne.symm hne)) (hadm a ha)

/-! ## IV. Localisation (lemme 2.1) et préfixes (lemme 2.2) -/

/-- Forme abstraite de 2.1 : les termes hors de D (prédicat p) qui sont sous H
s'absorbent. -/
theorem localisation {α : Type} (l : List α) (g : α → S) (H : S) (p : α → Bool)
    (hors : ∀ b ∈ l, p b = false → g b ≼ H) :
    H ⊞ somme l g = H ⊞ somme (l.filter p) g := by
  induction l with
  | nil => rfl
  | cons b l ih =>
    have ih' := ih (fun c hc => hors c (by simp [hc]))
    cases hp : p b with
    | true =>
      rw [List.filter_cons_of_pos hp, somme_cons, somme_cons, add_left_comm H (g b), ih',
        add_left_comm (g b) H]
    | false =>
      rw [List.filter_cons_of_neg (by simp [hp]), somme_cons, ← add_assoc,
        (le_iff_absorbe _ _).1 (hors b (by simp) hp), ih']

/-- 2.1 avec une fonction f : f̂ = H ⊞ Σ_{f(a)=1} u_a² ne dépend que de f sur D. -/
theorem localisation_f {α : Type} (l : List α) (g : α → S) (H : S) (p f : α → Bool)
    (hors : ∀ b ∈ l, p b = false → g b ≼ H) :
    H ⊞ somme (l.filter f) g = H ⊞ somme (l.filter (fun a => f a && p a)) g := by
  rw [localisation (l.filter f) g H p
    (fun b hb hp => hors b (List.mem_filter.1 hb).1 hp), List.filter_filter]
  congr 2
  apply List.filter_congr
  intro a _; simp [Bool.and_comm]

/-- Deux fonctions qui coïncident sur D donnent la même valeur. -/
theorem localisation_egal {α : Type} (l : List α) (g : α → S) (H : S) (p f f' : α → Bool)
    (hors : ∀ b ∈ l, p b = false → g b ≼ H)
    (hD : ∀ a ∈ l, p a = true → f a = f' a) :
    H ⊞ somme (l.filter f) g = H ⊞ somme (l.filter f') g := by
  rw [localisation_f l g H p f hors, localisation_f l g H p f' hors]
  congr 2
  apply List.filter_congr
  intro a ha
  cases hp : p a <;> simp [hD a ha, hp]

/-- 2.2, forme abstraite : si les produits croisés de E sont sous H, alors
H ⊞ (Σ_E u)² = H ⊞ Σ_E u². -/
theorem carre_somme {α : Type} (E : List α) (u : α → S) (H : S)
    (hcroise : ∀ a ∈ E, ∀ b ∈ E, a ≠ b → u a ⊠ u b ≼ H) :
    H ⊞ (somme E u ⊠ somme E u) = H ⊞ somme E (fun a => u a ⊠ u a) := by
  have hdev : somme E u ⊠ somme E u = somme E (fun a => somme E (fun b => u a ⊠ u b)) := by
    rw [mul_comm, mul_somme]
    congr 1; funext a; rw [mul_comm, mul_somme]
  rw [hdev]
  apply le_antisymm
  · rw [scission]
    refine ⟨le_add_gauche _ _, ?_⟩
    rw [scission_somme]
    intro a ha
    rw [scission_somme]
    intro b hb
    by_cases e : a = b
    · subst e
      exact le_trans (le_somme (fun a => u a ⊠ u a) ha) (le_add_droite _ _)
    · exact le_trans (hcroise a ha b hb e) (le_add_gauche _ _)
  · rw [scission]
    refine ⟨le_add_gauche _ _, ?_⟩
    rw [scission_somme]
    intro a ha
    exact le_trans (le_trans (le_somme (fun b => u a ⊠ u b) ha)
      (le_somme (fun a => somme E (fun b => u a ⊠ u b)) ha)) (le_add_droite _ _)

/-- Test d'un préfixe : H ⊞ (Σ_E u)² ≠ H si et seulement si un a ∈ E a son
carré hors de H. -/
theorem prefixe_vivant_iff {α : Type} (E : List α) (u : α → S) (H : S)
    (hcroise : ∀ a ∈ E, ∀ b ∈ E, a ≠ b → u a ⊠ u b ≼ H) :
    H ⊞ (somme E u ⊠ somme E u) ≠ H ↔ ∃ a ∈ E, ¬ (u a ⊠ u a ≼ H) := by
  rw [carre_somme E u H hcroise, distingue_iff, scission_somme]
  constructor
  · intro h; exact Classical.byContradiction fun hn => h fun a ha =>
      Classical.byContradiction fun hc => hn ⟨a, ha, hc⟩
  · intro ⟨a, ha, hc⟩ h; exact hc (h a ha)

/-! ## V. Objets de l'énoncé -/

/-- Produit des rails : u_a = ⊗_i Z_{i, a_i}, la coordonnée i commençant à `i0`. -/
def uProd (Z : Nat → Bool → S) : Nat → List Bool → S
  | _, [] => one
  | i, c :: a => Z i c ⊠ uProd Z (i + 1) a

/-- u_a pour a ∈ {0,1}ⁿ (liste de longueur n), coordonnées numérotées depuis 0. -/
def uu (Z : Nat → Bool → S) (a : List Bool) : S := uProd Z 0 a

/-- H = ⊕_{a ≠ b} u_a ⊠ u_b sur les couples ordonnés d'indices distincts de {0,1}ⁿ. -/
def H (n : Nat) (Z : Nat → Bool → S) : S := croises (masques n) (uu Z)

/-- G_a = H ⊞ u_a ⊠ u_a. -/
def G (n : Nat) (Z : Nat → Bool → S) (a : List Bool) : S := H n Z ⊞ (uu Z a ⊠ uu Z a)

/-- f̂ = H ⊞ ⊕_{f(a)=1} u_a ⊠ u_a. -/
def fchap (n : Nat) (Z : Nat → Bool → S) (f : List Bool → Bool) : S :=
  H n Z ⊞ somme ((masques n).filter f) (fun a => uu Z a ⊠ uu Z a)

/-- L0.5 : un terme croisé est sous H. -/
theorem croise_le_H (n : Nat) (Z : Nat → Bool → S) {a b : List Bool}
    (ha : a ∈ masques n) (hb : b ∈ masques n) (hne : a ≠ b) :
    uu Z a ⊠ uu Z b ≼ H n Z :=
  croise_le _ _ ha hb hne

/-- L0.4 : a ∈ D(z) ⇔ G_a ≠ H ⇔ u_a² ⋠ H. -/
theorem D_iff (n : Nat) (Z : Nat → Bool → S) (a : List Bool) :
    G n Z a ≠ H n Z ↔ ¬ (uu Z a ⊠ uu Z a ≼ H n Z) :=
  distingue_iff _ _

/-- 1.1 sur les objets : si a ∈ D(z), u_a n'est pas sous ⊕_{b ≠ a} u_b. -/
theorem irredondance_objets (n : Nat) (Z : Nat → Bool → S) (a : List Bool)
    (ha : a ∈ masques n) (hD : G n Z a ≠ H n Z) :
    ¬ (uu Z a ≼ somme ((masques n).filter (fun b => b ≠ a)) (uu Z)) :=
  irredondance _ _ _ a (fun _ hb hne => croise_le_H n Z ha hb (Ne.symm hne))
    ((D_iff n Z a).1 hD)

/-- Les valeurs u_a, a ∈ D(z), forment une famille irrédondante (sur toute liste
E ⊆ D(z)). -/
theorem D_irredondante (n : Nat) (Z : Nat → Bool → S) (E : List (List Bool))
    (hE : ∀ a ∈ E, a ∈ masques n ∧ G n Z a ≠ H n Z) : Irredondante E (uu Z) := by
  intro a ha
  exact irredondance E (uu Z) (H n Z) a
    (fun b hb hne => croise_le_H n Z (hE a ha).1 (hE b hb).1 (Ne.symm hne))
    ((D_iff n Z a).1 (hE a ha).2)

/-- 2.1 sur les objets : f̂(z) ne dépend que de f sur D(z), pour tout prédicat p
qui contient D(z). -/
theorem localisation_objets (n : Nat) (Z : Nat → Bool → S) (p f f' : List Bool → Bool)
    (hp : ∀ a ∈ masques n, p a = false → G n Z a = H n Z)
    (hD : ∀ a ∈ masques n, p a = true → f a = f' a) :
    fchap n Z f = fchap n Z f' := by
  apply localisation_egal _ _ _ p f f' _ hD
  intro b hb hpb
  exact Classical.byContradiction fun h => ((D_iff n Z b).2 h) (hp b hb hpb)

end SAI

end Cyc97


/-! ## Rapport d'axiomes -/

#print axioms Cyc97.SAI.add_left_comm
#print axioms Cyc97.SAI.zero_add
#print axioms Cyc97.SAI.add_mul
#print axioms Cyc97.SAI.le_refl
#print axioms Cyc97.SAI.le_antisymm
#print axioms Cyc97.SAI.le_trans
#print axioms Cyc97.SAI.zero_le
#print axioms Cyc97.SAI.le_iff_absorbe
#print axioms Cyc97.SAI.monotonie
#print axioms Cyc97.SAI.monotonie_droite
#print axioms Cyc97.SAI.scission
#print axioms Cyc97.SAI.le_add_gauche
#print axioms Cyc97.SAI.le_add_droite
#print axioms Cyc97.SAI.scission_somme
#print axioms Cyc97.SAI.le_somme
#print axioms Cyc97.SAI.mul_somme
#print axioms Cyc97.SAI.somme_add
#print axioms Cyc97.SAI.somme_filtre_mono
#print axioms Cyc97.SAI.distingue_iff
#print axioms Cyc97.SAI.irredondance
#print axioms Cyc97.SAI.irredondance_famille
#print axioms Cyc97.SAI.distincts_de
#print axioms Cyc97.SAI.non_nul_de
#print axioms Cyc97.SAI.sous_sommes_injectives
#print axioms Cyc97.SAI.length_masques
#print axioms Cyc97.SAI.mem_masques_length
#print axioms Cyc97.SAI.nodup_masques
#print axioms Cyc97.SAI.tiroirs
#print axioms Cyc97.SAI.nodup_map_inj
#print axioms Cyc97.SAI.masque_ext
#print axioms Cyc97.SAI.borne_cardinal
#print axioms Cyc97.SAI.croise_le
#print axioms Cyc97.SAI.admissible_irredondante
#print axioms Cyc97.SAI.localisation
#print axioms Cyc97.SAI.localisation_f
#print axioms Cyc97.SAI.localisation_egal
#print axioms Cyc97.SAI.carre_somme
#print axioms Cyc97.SAI.prefixe_vivant_iff
#print axioms Cyc97.SAI.croise_le_H
#print axioms Cyc97.SAI.D_iff
#print axioms Cyc97.SAI.irredondance_objets
#print axioms Cyc97.SAI.D_irredondante
#print axioms Cyc97.SAI.localisation_objets
