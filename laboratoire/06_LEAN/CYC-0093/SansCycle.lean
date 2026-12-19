/-
CYC-0093 · Formalisation, sans Mathlib (préambule `Init` seul, Lean 4.24.0).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0093.md` contrôlées ici.

I.   Lemme 1 (ensemble sans cycle élargi), cadre abstrait : étiquettes de type E,
     horaires de type H, a d : E → H, une relation « proche » sur H, une clé ψ : H → β
     et un ordre strict `lt` sur β (transitif, irréflexif).
     * `arc_croit`, `atteint_croit`, `sans_cycle` : ψ ∘ a croît strictement le long
       des arcs, donc la clôture transitive des arcs internes à U est irréflexive.
     * `diagonale_exclue` : la condition d'ordre seule exclut l'arc u → u.
II.  Corollaire 2 (potentiel) : `potentiel_dans_U`.
III. Du sans-cycle au rang, sous forme d'indépendance des colonnes, sur tout anneau
     commutatif (classe `Lean.Grind.CommRing` du cœur ; ℤ et ℚ en sont des instances) :
     `colonnes_independantes`, puis `colonnes_U`, `colonnes_potentiel`,
     `colonnes_produit` (ensemble S × T sans arc), `admissible_restreinte`.
IV.  Lemme 13 (ii), cœur déterministe : `protection`, avec `rattache_unique`,
     `diametre_morceau`, `separation`, et l'enchaînement du théorème 14
     (`protection_donne_U`, `plage_theoreme14`).
-/

namespace Cyc93

/-! ## I. Lemme 1 : l'ensemble sans cycle élargi -/

section Cadre

variable {E H β : Type}

/-- Arc u → w : a_w est proche de d_u. -/
def Arc (a d : E → H) (proche : H → H → Prop) (u w : E) : Prop :=
  proche (d u) (a w)

/-- U(ψ), forme de la démonstration : a_u n'est pas proche de d_u, et ψ(a_u) < ψ(a_w)
pour toute étiquette w dont l'horaire de départ a_w est proche de d_u
(c'est la restriction de la boule B(d_u, R − 1) à A(X)). -/
def DansU (a d : E → H) (proche : H → H → Prop) (lt : β → β → Prop) (ψ : H → β)
    (u : E) : Prop :=
  ¬ proche (a u) (d u) ∧ ∀ w : E, proche (d u) (a w) → lt (ψ (a u)) (ψ (a w))

/-- Forme forte (énoncé de l'explorateur C) : la condition porte sur tout horaire y. -/
def DansUFort (a d : E → H) (proche : H → H → Prop) (lt : β → β → Prop) (ψ : H → β)
    (u : E) : Prop :=
  ¬ proche (a u) (d u) ∧ ∀ y : H, proche (d u) y → lt (ψ (a u)) (ψ y)

theorem fort_dans_U {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop}
    {ψ : H → β} {u : E} (h : DansUFort a d proche lt ψ u) : DansU a d proche lt ψ u :=
  ⟨h.1, fun w hw => h.2 (a w) hw⟩

/-- ψ ∘ a croît strictement le long d'un arc qui part de U (w quelconque). -/
theorem arc_croit {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop}
    {ψ : H → β} {u w : E} (hu : DansU a d proche lt ψ u) (h : Arc a d proche u w) :
    lt (ψ (a u)) (ψ (a w)) :=
  hu.2 w h

/-- Arcs du graphe induit sur U. -/
def ArcU (a d : E → H) (proche : H → H → Prop) (lt : β → β → Prop) (ψ : H → β)
    (u w : E) : Prop :=
  DansU a d proche lt ψ u ∧ DansU a d proche lt ψ w ∧ Arc a d proche u w

/-- Clôture transitive d'une relation (chemins d'au moins un arc). -/
inductive Atteint (r : E → E → Prop) : E → E → Prop
  | un {u w : E} : r u w → Atteint r u w
  | pas {u v w : E} : r u v → Atteint r v w → Atteint r u w

theorem atteint_croit {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop}
    {ψ : H → β} (trans : ∀ x y z, lt x y → lt y z → lt x z) {u w : E}
    (h : Atteint (ArcU a d proche lt ψ) u w) : lt (ψ (a u)) (ψ (a w)) := by
  induction h with
  | un h => exact arc_croit h.1 h.2.2
  | pas h _ ih => exact trans _ _ _ (arc_croit h.1 h.2.2) ih

/-- Lemme 1, partie graphe : aucun cycle orienté dans U(ψ). -/
theorem sans_cycle {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop}
    {ψ : H → β} (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (u : E) : ¬ Atteint (ArcU a d proche lt ψ) u u :=
  fun h => irrefl _ (atteint_croit trans h)

/-- La condition d'ordre seule exclut l'arc u → u (prendre w = u). -/
theorem diagonale_exclue {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop}
    {ψ : H → β} (irrefl : ∀ x, ¬ lt x x) {u : E}
    (h : ∀ w : E, proche (d u) (a w) → lt (ψ (a u)) (ψ (a w))) :
    ¬ proche (d u) (a u) :=
  fun hp => irrefl _ (h u hp)

end Cadre

/-! ## II. Corollaire 2 : le potentiel -/

section Potentiel

variable {E H : Type}

/-- « proche » pour le seuil R : dist(x, y) ≤ R − 1, écrit dist(x, y) + 1 ≤ R. -/
def ProcheR (dist : H → H → Nat) (R : Nat) (x y : H) : Prop :=
  dist x y + 1 ≤ R

/-- φ est 1-lipschitzienne sur la partie S des horaires (forme |φ(x) − φ(y)| ≤ dist(x, y)). -/
def Lip (S : H → Prop) (dist : H → H → Nat) (φ : H → Int) : Prop :=
  ∀ x y, S x → S y → φ x - φ y ≤ (dist x y : Int) ∧ φ y - φ x ≤ (dist x y : Int)

/-- Corollaire 2 : si φ est 1-lipschitzienne sur les horaires de X et
φ(d_u) − φ(a_u) ≥ R, alors u ∈ U(φ) pour « proche » = dist ≤ R − 1. -/
theorem potentiel_dans_U {a d : E → H} {S : H → Prop} {dist : H → H → Nat}
    {φ : H → Int} {R : Nat} (hS : ∀ u, S (a u) ∧ S (d u)) (hφ : Lip S dist φ)
    {u : E} (hu : φ (a u) + R ≤ φ (d u)) :
    DansU a d (ProcheR dist R) (· < ·) φ u := by
  constructor
  · intro hp
    have h1 := (hφ (a u) (d u) (hS u).1 (hS u).2).2
    unfold ProcheR at hp
    omega
  · intro w hp
    have h1 := (hφ (d u) (a w) (hS u).2 (hS w).1).1
    unfold ProcheR at hp
    omega

end Potentiel

/-! ## III. Du sans-cycle au rang : indépendance des colonnes de I − M -/

section Rang

variable {E β K : Type}

/-- Somme finie le long d'une liste. -/
def somme [Lean.Grind.CommRing K] (l : List E) (f : E → K) : K :=
  match l with
  | [] => 0
  | x :: t => f x + somme t f

/-- Coefficient (x, w) de I − M. -/
def IdMoins [DecidableEq E] [Lean.Grind.CommRing K] (M : E → E → K) (x w : E) : K :=
  (if x = w then 1 else 0) - M x w

/-- M est admissible : M[u, w] ≠ 0 entraîne un arc u → w (diagonale comprise). -/
def Admissible [Lean.Grind.CommRing K] (arc : E → E → Prop) (M : E → E → K) : Prop :=
  ∀ u w, M u w ≠ 0 → arc u w

theorem somme_nulle [Lean.Grind.CommRing K] (l : List E) (f : E → K)
    (h : ∀ w ∈ l, f w = 0) : somme l f = 0 := by
  induction l with
  | nil => rfl
  | cons x t ih =>
    simp only [somme]
    rw [h x (List.mem_cons_self), ih (fun w hw => h w (List.mem_cons_of_mem _ hw))]
    grind

theorem somme_seul [DecidableEq E] [Lean.Grind.CommRing K] (l : List E) (f : E → K)
    (m : E) (hnd : l.Nodup) (hm : m ∈ l) (h : ∀ w ∈ l, w ≠ m → f w = 0) :
    somme l f = f m := by
  induction l with
  | nil => cases hm
  | cons x t ih =>
    rw [List.nodup_cons] at hnd
    simp only [somme]
    by_cases hx : x = m
    · subst hx
      have : somme t f = 0 :=
        somme_nulle t f (fun w hw => h w (List.mem_cons_of_mem _ hw)
          (fun e => hnd.1 (e ▸ hw)))
      rw [this]; grind
    · have hmt : m ∈ t := by
        cases hm with
        | head => exact absurd rfl hx
        | tail _ h' => exact h'
      rw [h x List.mem_cons_self hx,
        ih hnd.2 hmt (fun w hw hne => h w (List.mem_cons_of_mem _ hw) hne)]
      grind

theorem somme_erase [DecidableEq E] [Lean.Grind.CommRing K] (l : List E) (f : E → K)
    (m : E) (hm : f m = 0) : somme l f = somme (l.erase m) f := by
  induction l with
  | nil => rfl
  | cons x t ih =>
    by_cases hx : x = m
    · subst hx
      rw [List.erase_cons_head]
      simp only [somme]
      rw [hm]; grind
    · have hb : ¬ (x == m) = true := by simpa using hx
      rw [List.erase_cons_tail hb]
      simp only [somme]
      rw [ih]

/-- Dans une liste non vide, un élément de clé maximale pour un ordre strict. -/
theorem existe_maximal (lt : β → β → Prop) (trans : ∀ x y z, lt x y → lt y z → lt x z)
    (irrefl : ∀ x, ¬ lt x x) (cle : E → β) :
    ∀ l : List E, l ≠ [] → ∃ m ∈ l, ∀ x ∈ l, ¬ lt (cle m) (cle x) := by
  intro l
  induction l with
  | nil => intro h; exact absurd rfl h
  | cons h t ih =>
    intro _
    by_cases ht : t = []
    · subst ht
      refine ⟨h, List.mem_cons_self, ?_⟩
      intro x hx
      simp at hx
      subst hx
      exact irrefl _
    · obtain ⟨m, hm, hmax⟩ := ih ht
      by_cases hlt : lt (cle m) (cle h)
      · refine ⟨h, List.mem_cons_self, ?_⟩
        intro x hx
        cases hx with
        | head => exact irrefl _
        | tail _ hx' =>
          intro hhx
          exact hmax x hx' (trans _ _ _ hlt hhx)
      · refine ⟨m, List.mem_cons_of_mem _ hm, ?_⟩
        intro x hx
        cases hx with
        | head => exact hlt
        | tail _ hx' => exact hmax x hx'

/-- Cœur du passage au rang. Soit l une liste d'étiquettes distinctes et une clé
à valeurs dans un ordre strict qui croît strictement le long de tout arc entre deux
éléments de l (arc u → u compris). Pour toute M admissible, les colonnes de I − M
indexées par l sont linéairement indépendantes, et même : la sous-matrice principale
de I − M sur l a un noyau nul. Sur tout anneau commutatif K. -/
theorem colonnes_independantes [DecidableEq E] [Lean.Grind.CommRing K]
    (arc : E → E → Prop) (lt : β → β → Prop)
    (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (cle : E → β) (M : E → E → K) (hM : Admissible arc M) :
    ∀ (n : Nat) (l : List E), l.length = n → l.Nodup →
      (∀ u ∈ l, ∀ w ∈ l, arc u w → lt (cle u) (cle w)) →
      ∀ c : E → K, (∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) →
        ∀ w ∈ l, c w = 0 := by
  intro n
  induction n with
  | zero =>
    intro l hl _ _ c _ w hw
    rw [List.length_eq_zero_iff] at hl
    subst hl; cases hw
  | succ n ih =>
    intro l hl hnd hmono c hc
    have hne : l ≠ [] := by
      intro e; subst e; simp at hl
    obtain ⟨m, hm, hmax⟩ := existe_maximal lt trans irrefl cle l hne
    -- M[m, w] = 0 pour tout w de l (diagonale comprise)
    have hMz : ∀ w ∈ l, M m w = 0 := by
      intro w hw
      apply Classical.byContradiction
      intro hnz
      exact hmax w hw (hmono m hm w hw (hM m w hnz))
    -- la ligne m de la combinaison vaut c m
    have hrow := hc m hm
    rw [somme_seul l _ m hnd hm] at hrow
    · have hcm : c m = 0 := by
        unfold IdMoins at hrow
        rw [hMz m hm, if_pos rfl] at hrow
        grind
      -- on retire m et l'on recommence
      have hlen : (l.erase m).length = n := by
        rw [List.length_erase_of_mem hm]; omega
      have hnd' : (l.erase m).Nodup := hnd.erase m
      have hsub : ∀ x ∈ l.erase m, x ∈ l := fun x hx => List.mem_of_mem_erase hx
      have hrec := ih (l.erase m) hlen hnd'
        (fun u hu w hw => hmono u (hsub u hu) w (hsub w hw)) c
        (by
          intro x hx
          rw [← somme_erase l (fun w => IdMoins M x w * c w) m
            (by show IdMoins M x m * c m = 0; rw [hcm]; grind)]
          exact hc x (hsub x hx))
      intro w hw
      by_cases hwm : w = m
      · subst hwm; exact hcm
      · exact hrec w ((List.mem_erase_of_ne hwm).mpr hw)
    · intro w hw hwm
      unfold IdMoins
      have hmw : ¬ m = w := fun e => hwm e.symm
      rw [if_neg hmw, hMz w hw]
      grind

/-- Forme « colonnes » : si une combinaison des colonnes de I − M indexées par l
s'annule sur toutes les lignes, ses coefficients sont nuls. -/
theorem colonnes_libres [DecidableEq E] [Lean.Grind.CommRing K]
    (arc : E → E → Prop) (lt : β → β → Prop)
    (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (cle : E → β) (M : E → E → K) (hM : Admissible arc M) (l : List E) (hnd : l.Nodup)
    (hmono : ∀ u ∈ l, ∀ w ∈ l, arc u w → lt (cle u) (cle w)) (c : E → K)
    (hc : ∀ x : E, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_independantes arc lt trans irrefl cle M hM l.length l rfl hnd hmono c
    (fun x _ => hc x)

/-- Lemme 1, partie rang : pour toute liste d'étiquettes distinctes de U(ψ)
et toute M admissible, la sous-matrice principale de I − M a un noyau nul. -/
theorem colonnes_U {H : Type} [DecidableEq E] [Lean.Grind.CommRing K]
    {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop} {ψ : H → β}
    (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (M : E → E → K) (hM : Admissible (Arc a d proche) M) (l : List E) (hnd : l.Nodup)
    (hU : ∀ u ∈ l, DansU a d proche lt ψ u) (c : E → K)
    (hc : ∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_independantes (Arc a d proche) lt trans irrefl (fun u => ψ (a u)) M hM
    l.length l rfl hnd (fun u hu _ _ h => arc_croit (hU u hu) h) c hc

/-- Corollaire 2, partie rang : même conclusion pour U_φ. -/
theorem colonnes_potentiel {H : Type} [DecidableEq E] [Lean.Grind.CommRing K]
    {a d : E → H} {S : H → Prop} {dist : H → H → Nat} {φ : H → Int} {R : Nat}
    (hS : ∀ u, S (a u) ∧ S (d u)) (hφ : Lip S dist φ)
    (M : E → E → K) (hM : Admissible (Arc a d (ProcheR dist R)) M) (l : List E)
    (hnd : l.Nodup) (hU : ∀ u ∈ l, φ (a u) + R ≤ φ (d u)) (c : E → K)
    (hc : ∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_U (lt := (· < ·)) (ψ := φ) (fun _ _ _ h1 h2 => Int.lt_trans h1 h2)
    (fun x => Int.lt_irrefl x) M hM l hnd
    (fun u hu => potentiel_dans_U hS hφ (hU u hu)) c hc

/-- Ensemble S × T : si aucun horaire de T n'est proche d'un horaire de S
(dist(t, s) ≥ R), les étiquettes de l, toutes dans S × T, ne portent aucun arc
entre elles (ni boucle), et la sous-matrice principale de I − M a un noyau nul. -/
theorem colonnes_produit {H : Type} [DecidableEq E] [Lean.Grind.CommRing K]
    {a d : E → H} {proche : H → H → Prop} (S T : H → Prop)
    (hST : ∀ s t, S s → T t → ¬ proche t s)
    (M : E → E → K) (hM : Admissible (Arc a d proche) M) (l : List E) (hnd : l.Nodup)
    (hl : ∀ u ∈ l, S (a u) ∧ T (d u)) (c : E → K)
    (hc : ∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_independantes (Arc a d proche) (fun (_ _ : Unit) => False)
    (fun _ _ _ h _ => h) (fun _ h => h) (fun _ => ()) M hM l.length l rfl hnd
    (fun u hu w hw harc => hST (a w) (d u) (hl w hw).1 (hl u hu).2 harc) c hc

/-- Pas d'arc dans S × T. -/
theorem produit_sans_arc {E H : Type} {a d : E → H} {proche : H → H → Prop}
    (S T : H → Prop) (hST : ∀ s t, S s → T t → ¬ proche t s) {u w : E}
    (hu : S (a u) ∧ T (d u)) (hw : S (a w) ∧ T (d w)) : ¬ Arc a d proche u w :=
  hST (a w) (d u) hw.1 hu.2

/-- Restriction d'une matrice à une partie Y des étiquettes. -/
def restreinte [Lean.Grind.CommRing K] (Y : E → Prop) [DecidablePred Y]
    (M : E → E → K) (u w : E) : K :=
  if Y u ∧ Y w then M u w else 0

/-- La restriction d'une matrice admissible est admissible (pour le même arc). -/
theorem admissible_restreinte [Lean.Grind.CommRing K] (arc : E → E → Prop)
    (Y : E → Prop) [DecidablePred Y] (M : E → E → K) (hM : Admissible arc M) :
    Admissible arc (restreinte Y M) := by
  intro u w h
  unfold restreinte at h
  by_cases hy : Y u ∧ Y w
  · rw [if_pos hy] at h; exact hM u w h
  · rw [if_neg hy] at h; exact absurd rfl h

/-- Sur Y × Y, I − (restriction de M) coïncide avec I − M. -/
theorem idMoins_restreinte [DecidableEq E] [Lean.Grind.CommRing K] (Y : E → Prop)
    [DecidablePred Y] (M : E → E → K) {x w : E} (hx : Y x) (hw : Y w) :
    IdMoins (restreinte Y M) x w = IdMoins M x w := by
  unfold IdMoins restreinte
  rw [if_pos (show Y x ∧ Y w from ⟨hx, hw⟩)]

/-- Instances : les rationnels (le corps de l'énoncé) et les entiers. -/
theorem colonnes_U_rat {H : Type} [DecidableEq E]
    {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop} {ψ : H → β}
    (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (M : E → E → Rat) (hM : Admissible (Arc a d proche) M) (l : List E) (hnd : l.Nodup)
    (hU : ∀ u ∈ l, DansU a d proche lt ψ u) (c : E → Rat)
    (hc : ∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_U trans irrefl M hM l hnd hU c hc

theorem colonnes_U_int {H : Type} [DecidableEq E]
    {a d : E → H} {proche : H → H → Prop} {lt : β → β → Prop} {ψ : H → β}
    (trans : ∀ x y z, lt x y → lt y z → lt x z) (irrefl : ∀ x, ¬ lt x x)
    (M : E → E → Int) (hM : Admissible (Arc a d proche) M) (l : List E) (hnd : l.Nodup)
    (hU : ∀ u ∈ l, DansU a d proche lt ψ u) (c : E → Int)
    (hc : ∀ x ∈ l, somme l (fun w => IdMoins M x w * c w) = 0) : ∀ w ∈ l, c w = 0 :=
  colonnes_U trans irrefl M hM l hnd hU c hc

end Rang

/-! ## IV. Lemme 13 (ii) : cœur déterministe de la protection -/

section Protection

variable {P : Type}

/-- y est rattaché à w : w est à distance ≤ β de y, et w vient en premier
(rang π minimal) parmi les points à distance ≤ β de y. -/
def Rattache (dist : P → P → Int) (π : P → Nat) (β : Int) (y w : P) : Prop :=
  dist y w ≤ β ∧ ∀ w', dist y w' ≤ β → π w ≤ π w'

/-- Lemme 13 (ii), partie déterministe : si w₀ est le premier point de B(x, β + ρ)
et si dist(x, w₀) ≤ β − ρ, tout y de B(x, ρ) est rattaché à w₀. -/
theorem protection (dist : P → P → Int) (symm : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z) (π : P → Nat) (β ρ : Int)
    (x w₀ : P) (hpremier : ∀ w', dist x w' ≤ β + ρ → π w₀ ≤ π w')
    (hproche : dist x w₀ ≤ β - ρ) :
    ∀ y, dist x y ≤ ρ → Rattache dist π β y w₀ := by
  intro y hy
  constructor
  · have h1 := tri y x w₀
    have h2 := symm y x
    omega
  · intro w' hw'
    apply hpremier
    have h1 := tri x y w'
    omega

/-- Le rattachement est unique quand l'ordre π est injectif. -/
theorem rattache_unique (dist : P → P → Int) (π : P → Nat)
    (hπ : ∀ w w', π w = π w' → w = w') (β : Int) {y w w' : P}
    (h : Rattache dist π β y w) (h' : Rattache dist π β y w') : w = w' :=
  hπ w w' (Nat.le_antisymm (h.2 w' h'.1) (h'.2 w h.1))

/-- Lemme 13 (i) : deux points rattachés au même centre sont à distance ≤ 2β. -/
theorem diametre_morceau (dist : P → P → Int) (symm : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z) (π : P → Nat) (β : Int)
    {y z w : P} (hy : Rattache dist π β y w) (hz : Rattache dist π β z w) :
    dist y z ≤ 2 * β := by
  have h1 := tri y w z
  have h2 := symm w z
  have := hy.1
  have := hz.1
  omega

/-- Théorème 14 : si dist(a, d) > 2β, a et d sont dans deux morceaux distincts. -/
theorem separation (dist : P → P → Int) (symm : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z) (π : P → Nat) (β : Int)
    {a d w w' : P} (hfar : 2 * β < dist a d) (ha : Rattache dist π β a w)
    (hd : Rattache dist π β d w') : w ≠ w' := by
  intro e
  subst e
  have := diametre_morceau dist symm tri π β ha hd
  omega

/-- Enchaînement du théorème 14, partie déterministe. Les horaires forment l'espace P ;
`cen y` est le centre de rattachement de y, `κ` le rang des morceaux. Si w₀ est le
premier point de B(d_u, β + ρ), si dist(d_u, w₀) ≤ β − ρ, si le morceau de a_u précède
celui de w₀ et si dist(a_u, d_u) > ρ, alors u ∈ U(ψ) (forme forte) pour ψ = κ ∘ cen
et « proche » = dist ≤ ρ, avec ρ = R − 1. -/
theorem protection_donne_U {E : Type} (dist : P → P → Int)
    (symm : ∀ x y, dist x y = dist y x) (tri : ∀ x y z, dist x z ≤ dist x y + dist y z)
    (π : P → Nat) (hπ : ∀ w w', π w = π w' → w = w') (β ρ : Int)
    (cen : P → P) (hcen : ∀ y, Rattache dist π β y (cen y)) (κ : P → Nat)
    (a d : E → P) (u : E) (w₀ : P)
    (hpremier : ∀ w', dist (d u) w' ≤ β + ρ → π w₀ ≤ π w')
    (hproche : dist (d u) w₀ ≤ β - ρ) (hordre : κ (cen (a u)) < κ w₀)
    (hloin : ρ < dist (a u) (d u)) :
    DansUFort a d (fun x y => dist x y ≤ ρ) (· < ·) (fun y => κ (cen y)) u := by
  constructor
  · intro h
    have h' : dist (a u) (d u) ≤ ρ := h
    omega
  · intro y hy
    have hr := protection dist symm tri π β ρ (d u) w₀ hpremier hproche y hy
    have : cen y = w₀ := rattache_unique dist π hπ β (hcen y) hr
    simp only
    rw [this]; exact hordre

/-- Plage du théorème 14 : 1 ≤ R, 4(R − 1) ≤ m et m ≥ 1 donnent R ≤ m, donc
dist(a, d) ≥ m ≥ R ; et ρ = R − 1 ≤ Δ/4 ≤ β donne β − ρ ≥ 0. -/
theorem plage_theoreme14 (R m : Nat) (hR : 1 ≤ R) (hm : 1 ≤ m) (h : 4 * (R - 1) ≤ m) :
    R ≤ m := by
  omega

end Protection

end Cyc93

#print axioms Cyc93.fort_dans_U
#print axioms Cyc93.arc_croit
#print axioms Cyc93.atteint_croit
#print axioms Cyc93.sans_cycle
#print axioms Cyc93.diagonale_exclue
#print axioms Cyc93.potentiel_dans_U
#print axioms Cyc93.somme_nulle
#print axioms Cyc93.somme_seul
#print axioms Cyc93.somme_erase
#print axioms Cyc93.existe_maximal
#print axioms Cyc93.colonnes_independantes
#print axioms Cyc93.colonnes_libres
#print axioms Cyc93.colonnes_U
#print axioms Cyc93.colonnes_potentiel
#print axioms Cyc93.colonnes_produit
#print axioms Cyc93.produit_sans_arc
#print axioms Cyc93.admissible_restreinte
#print axioms Cyc93.idMoins_restreinte
#print axioms Cyc93.colonnes_U_rat
#print axioms Cyc93.colonnes_U_int
#print axioms Cyc93.protection
#print axioms Cyc93.rattache_unique
#print axioms Cyc93.diametre_morceau
#print axioms Cyc93.separation
#print axioms Cyc93.protection_donne_U
#print axioms Cyc93.plage_theoreme14
