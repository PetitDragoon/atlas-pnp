import Std

namespace Cyc79

private abbrev Point (n : Nat) := Fin n → Bool

/-- Les cinq lignes de la table, dans l'ordre de la cible. -/
def R (r : Fin 5) (c : Fin 4) : Bool :=
  decide (r.val = c.val) || (decide (r.val = 4) && (decide (c.val = 2) || decide (c.val = 3)))

def Poly (n : Nat) (f : (Fin n → Bool) → Bool) : Prop :=
  ∀ M : Fin n → Fin 5, ¬ (f (fun i => R (M i) 0) = f (fun i => R (M i) 1) ∧
    f (fun i => R (M i) 1) = f (fun i => R (M i) 2) ∧
    f (fun i => R (M i) 2) = f (fun i => R (M i) 3))

private abbrev Ligne (p q r s : Bool) : Prop :=
  ∃ t : Fin 5, R t 0 = p ∧ R t 1 = q ∧ R t 2 = r ∧ R t 3 = s

/-- Chaque coordonnée fournit une ligne. Leurs quatre colonnes ne peuvent
    toutes avoir la même image par le polymorphisme. -/
private theorem colonnes {f : Point n → Bool} (hp : Poly n f) {p q r s : Point n}
    (hl : ∀ i, Ligne (p i) (q i) (r i) (s i)) {v : Bool}
    (ep : f p = v) (eq : f q = v) (er : f r = v) (es : f s = v) : False := by
  let M := fun i => Classical.choose (hl i)
  have h i := Classical.choose_spec (hl i)
  have h0 : (fun i => R (M i) 0) = p := funext fun i => (h i).1
  have h1 : (fun i => R (M i) 1) = q := funext fun i => (h i).2.1
  have h2 : (fun i => R (M i) 2) = r := funext fun i => (h i).2.2.1
  have h3 : (fun i => R (M i) 3) = s := funext fun i => (h i).2.2.2
  apply hp M
  rw [h0, h1, h2, h3, ep, eq, er, es]
  exact ⟨rfl, rfl, rfl⟩

private theorem recouvrement {f : Point n → Bool} (hp : Poly n f)
    (h0 : f (fun _ => false) = false) {z x : Point n} (hz : f z = false)
    (hc : ∀ i, z i = true ∨ x i = true) : f x = true := by
  rw [← Bool.not_eq_false]
  intro hx
  have table : ∀ u v : Bool, (u = true ∨ v = true) → Ligne false false u v := by decide
  exact colonnes hp (fun i => table _ _ (hc i)) h0 h0 hz hx

private def Inclus (a b : Point n) : Prop := ∀ i, a i = true → b i = true

private def poids (a : Point n) : Nat := (List.finRange n).countP a

/-- On coupe la liste des indices à la coordonnée où l'inclusion est stricte. -/
private theorem poids_strict {a b : Point n} (hab : Inclus a b) {i : Fin n}
    (ha : a i = false) (hb : b i = true) : poids a < poids b := by
  have hi : i ∈ List.finRange n := by
    apply List.mem_iff_getElem.mpr
    exact ⟨i.val, by simp, by simp [List.getElem_finRange]⟩
  obtain ⟨g, d, hd⟩ := List.append_of_mem hi
  have mono (l : List (Fin n)) : l.countP a ≤ l.countP b :=
    List.countP_mono_left fun j _ => hab j
  have hg := mono g
  have ht := mono d
  simp [poids, hd, ha, hb]
  omega

private theorem minimum {α : Type} (m : α → Nat) (P : α → Prop) (hex : ∃ x, P x) :
    ∃ a, P a ∧ ∀ x, P x → ¬ m x < m a := by
  classical
  obtain ⟨a, ha⟩ := hex
  induction a using (measure m).wf.induction with
  | h a ih =>
    by_cases h : ∃ b, P b ∧ m b < m a
    · obtain ⟨b, hb, hlt⟩ := h
      exact ih b hlt hb
    · exact ⟨a, ha, fun b hb hlt => h ⟨b, hb, hlt⟩⟩

private def Minimal (f : Point n → Bool) (a : Point n) : Prop :=
  f a = true ∧ ∀ t, Inclus t a → ∀ i, t i = false → a i = true → f t = false

private theorem extraire_minimal {f : Point n → Bool} {s : Point n} (hs : f s = true) :
    ∃ a, Inclus a s ∧ Minimal f a := by
  obtain ⟨a, ⟨has, ha⟩, hm⟩ := minimum poids (fun t => Inclus t s ∧ f t = true)
    ⟨s, (fun _ h => h), hs⟩
  refine ⟨a, has, ha, ?_⟩
  intro t hta i ht hi
  rw [← Bool.not_eq_true]
  exact fun h => hm t ⟨fun k hk => has k (hta k hk), h⟩ (poids_strict hta ht hi)

private theorem coordonnee_vraie {f : Point n → Bool} (h0 : f (fun _ => false) = false)
    {a : Point n} (ha : f a = true) : ∃ i, a i = true := by
  classical
  apply Classical.byContradiction
  intro h
  have he : a = fun _ => false := by
    funext i
    rw [← Bool.not_eq_true]
    exact fun hi => h ⟨i, hi⟩
  simp [he, h0] at ha

private def diff (a x : Point n) : Point n := fun k => a k && !(x k)

private theorem difference_fausse {f : Point n → Bool} {a x : Point n} (hm : Minimal f a)
    {i : Fin n} (ha : a i = true) (hx : x i = true) : f (diff a x) = false := by
  refine hm.2 (diff a x) (fun _ h => (Bool.and_eq_true_iff.mp h).1) i ?_ ha
  simp [diff, hx]

private def compl (a : Point n) : Point n := fun i => !(a i)

private abbrev Force (f : Point n → Bool) (i j : Fin n) : Prop :=
  ∀ x : Point n, x i = true → x j = true → f x = true

private theorem complement_faux {f : Point n → Bool} (hp : Poly n f)
    (h0 : f (fun _ => false) = false) {a : Point n} (hm : Minimal f a)
    (hc : f (compl a) = false) {i : Fin n} (hi : a i = true) : Force f i i := by
  let u : Point n := fun k => decide (k = i)
  have hui : u i = true := by simp [u]
  have hu : Inclus u a := fun k h => by
    have e : k = i := of_decide_eq_true h
    exact e ▸ hi
  have hd := difference_fausse hm hi hui
  -- Le partage en singleton et différence impose une image vraie au singleton.
  have hfu : f u = true := by
    rw [← Bool.not_eq_false]
    intro hf
    have table : ∀ p q : Bool, (q = true → p = true) →
        Ligne q (p && !q) (!p) false := by decide
    exact colonnes hp (fun k => table _ _ (hu k)) hf hd hc h0
  have seul (k : Fin n) (hk : a k = true) : k = i := by
    by_cases e : k = i
    · exact e
    · have hf := hm.2 u hu k (by simp [u, e]) hk
      simp [hfu] at hf
  intro x hx _
  apply recouvrement hp h0 hc
  intro k
  cases hk : a k with
  | false => exact Or.inl (by simp [compl, hk])
  | true => exact Or.inr (seul k hk ▸ hx)

private theorem complement_vrai {f : Point n → Bool} (hp : Poly n f)
    (h0 : f (fun _ => false) = false) {a : Point n} (hm : Minimal f a)
    (hc : f (compl a) = true) {i : Fin n} (hi : a i = true) : ∃ j, Force f i j := by
  obtain ⟨b, hba, hmb⟩ := extraire_minimal hc
  obtain ⟨j, hj⟩ := coordonnee_vraie h0 hmb.1
  let w : Point n := fun k => !(a k || b k)
  have hw : f w = false := by
    rw [← Bool.not_eq_true]
    intro hf
    have table : ∀ p q : Bool, (q = true → (!p) = true) →
        Ligne p q (!(p || q)) (!(p || q)) := by decide
    exact colonnes hp (fun k => table _ _ (hba k)) hm.1 hmb.1 hf hf
  refine ⟨j, ?_⟩
  intro x hx hy
  rw [← Bool.not_eq_false]
  intro hf
  have table : ∀ p q t : Bool, (q = true → (!p) = true) →
      Ligne (p && !t) (q && !t) (!(p || q)) t := by decide
  exact colonnes hp (fun k => table _ _ (x k) (hba k))
    (difference_fausse hm hi hx) (difference_fausse hmb hj hy) hw hf

end Cyc79

open Cyc79 in
theorem Cyc79.forcage :
(
let R : Fin 5 → Fin 4 → Bool := fun r c => decide (r.val = c.val) || (decide (r.val = 4) && (decide (c.val = 2) || decide (c.val = 3)))
let Poly : (n : Nat) → ((Fin n → Bool) → Bool) → Prop := fun n f => ∀ M : Fin n → Fin 5, ¬ (f (fun i => R (M i) 0) = f (fun i => R (M i) 1) ∧ f (fun i => R (M i) 1) = f (fun i => R (M i) 2) ∧ f (fun i => R (M i) 2) = f (fun i => R (M i) 3))
∀ (n : Nat) (f : (Fin n → Bool) → Bool), Poly n f → f (fun _ => false) = false → ∃ i j : Fin n, ∀ x : Fin n → Bool, x i = true → x j = true → f x = true
)
:= by
  dsimp only
  intro n f hp h0
  change Poly n f at hp
  have hplein : f (fun _ => true) = true :=
    recouvrement hp h0 h0 (fun _ => Or.inr rfl)
  obtain ⟨a, _, hm⟩ := extraire_minimal hplein
  obtain ⟨i, hi⟩ := coordonnee_vraie h0 hm.1
  cases hc : f (compl a) with
  | false => exact ⟨i, i, complement_faux hp h0 hm hc hi⟩
  | true => exact ⟨i, complement_vrai hp h0 hm hc hi⟩

namespace Cyc79

theorem projection_est_polymorphisme :
    Poly 1 (fun x => x 0) ∧ (fun x : Fin 1 → Bool => x 0) (fun _ => false) = false := by
  refine ⟨?_, rfl⟩
  intro M
  have table : ∀ r : Fin 5, ¬ (R r 0 = R r 1 ∧ R r 1 = R r 2 ∧ R r 2 = R r 3) := by
    decide
  exact table (M 0)

def pariteTrois (x : Fin 3 → Bool) : Bool := (x 0 ^^ x 1) ^^ x 2

/-- Avec les quatre premières lignes, la parité est un polymorphisme normalisé
    pour lequel toute paire admet un contre-exemple. -/
theorem parite_sans_derniere_ligne :
    (∀ M : Fin 3 → Fin 4,
      let v := fun k => pariteTrois (fun i => R (M i).castSucc k)
      ¬ (v 0 = v 1 ∧ v 1 = v 2 ∧ v 2 = v 3)) ∧
    pariteTrois (fun _ => false) = false ∧
    ¬ ∃ i j : Fin 3, ∀ x : Fin 3 → Bool, x i = true → x j = true → pariteTrois x = true := by
  refine ⟨?_, rfl, ?_⟩
  · intro M
    have table : ∀ a b c : Fin 4,
        let v := fun k => (R a.castSucc k ^^ R b.castSucc k) ^^ R c.castSucc k
        ¬ (v 0 = v 1 ∧ v 1 = v 2 ∧ v 2 = v 3) := by decide
    exact table (M 0) (M 1) (M 2)
  · rintro ⟨i, j, h⟩
    -- Éteindre un bit hors de la paire laisse exactement deux bits vrais.
    have libre : ∀ u v : Fin 3, ∃ k : Fin 3, u ≠ k ∧ v ≠ k := by decide
    obtain ⟨k, hi, hj⟩ := libre i j
    have pair : ∀ l : Fin 3, pariteTrois (fun t => decide (t ≠ l)) = false := by decide
    have ht := h (fun t => decide (t ≠ k)) (decide_eq_true hi) (decide_eq_true hj)
    rw [pair k] at ht
    contradiction

end Cyc79
