import Std

namespace SupportPositif

variable {α : Type}

/-- Chaque entrée de la liste est une occurrence de clause positive. -/
def satisfait (f : List (List α)) (x : α → Bool) : Prop :=
  ∀ c ∈ f, ∃ i ∈ c, x i = true

def visibles (bord : α → Bool) (f : List (List α)) : List (List α) :=
  f.filter fun c => c.all bord

def prolonge (bord x y : α → Bool) : Prop :=
  ∀ i, bord i = true → y i = x i

def completer (bord x : α → Bool) (i : α) : Bool :=
  if bord i then x i else true

theorem complet_sur_bord (bord x : α → Bool) : prolonge bord x (completer bord x) :=
  fun i hi => by simp [completer, hi]

/-- Hors du bord, une seule affectation commune satisfait toutes les clauses écartées. -/
theorem complet_satisfait (bord x : α → Bool) (f : List (List α))
    (h : satisfait (visibles bord f) x) : satisfait f (completer bord x) := by
  intro c hc
  cases hbord : c.all bord with
  | true =>
    obtain ⟨i, hi, hv⟩ := h c (List.mem_filter.mpr ⟨hc, hbord⟩)
    exact ⟨i, hi, (complet_sur_bord bord x i (List.all_eq_true.mp hbord i hi)).trans hv⟩
  | false =>
    obtain ⟨i, hi, hv⟩ := List.all_eq_false.mp hbord
    exact ⟨i, hi, by simp [completer, hv]⟩

theorem support_exact (bord x : α → Bool) (f : List (List α)) :
    (∃ y, prolonge bord x y ∧ satisfait f y) ↔ satisfait (visibles bord f) x := by
  constructor
  · rintro ⟨y, hxy, hy⟩ c hc
    obtain ⟨hcf, hb⟩ := List.mem_filter.mp hc
    obtain ⟨i, hi, hv⟩ := hy c hcf
    exact ⟨i, hi, (hxy i (List.all_eq_true.mp hb i hi)).symm.trans hv⟩
  · exact fun h => ⟨completer bord x, complet_sur_bord bord x, complet_satisfait bord x f h⟩

/-- Le tout-à-un et le tout-à-zéro distinguent tout descripteur positif contenant
    au moins une clause et aucune clause vide. -/
theorem deux_temoins (g : List (List α)) (hne : g ≠ []) (hvide : [] ∉ g) :
    satisfait g (fun _ => true) ∧ ¬ satisfait g (fun _ => false) := by
  constructor
  · intro c hc
    cases c with
    | nil => exact False.elim (hvide hc)
    | cons i t => exact ⟨i, List.mem_cons_self, rfl⟩
  · intro h
    cases g with
    | nil => exact hne rfl
    | cons c t =>
      obtain ⟨_, _, hbit⟩ := h c List.mem_cons_self
      contradiction

end SupportPositif

namespace ObstructionParite

variable {α : Type} [DecidableEq α]

abbrev Clause (α : Type) := List (α × Bool)

def vraie (c : Clause α) (x : α → Bool) : Prop :=
  ∃ l ∈ c, x l.1 = l.2

def basculer (x : α → Bool) (i j : α) : Bool :=
  if j = i then !(x j) else x j

def parite (x : α → Bool) : List α → Bool
  | [] => false
  | i :: t => Bool.xor (x i) (parite x t)

omit [DecidableEq α] in
private theorem parite_congr {x y : α → Bool} (s : List α)
    (h : ∀ j ∈ s, x j = y j) : parite x s = parite y s := by
  induction s with
  | nil => rfl
  | cons a t ih =>
    rw [parite, parite, h a List.mem_cons_self, ih (fun j hj => h j (List.mem_cons_of_mem a hj))]

theorem parite_bascule (x : α → Bool) (i : α) (s : List α)
    (hd : s.Nodup) (hi : i ∈ s) :
    parite (basculer x i) s = !(parite x s) := by
  induction s with
  | nil => simp at hi
  | cons a t ih =>
    obtain ⟨ha, ht⟩ := List.nodup_cons.mp hd
    rcases List.mem_cons.mp hi with rfl | hi
    · have he : parite (basculer x i) t = parite x t :=
        parite_congr t fun j hj => by
          have hji : j ≠ i := fun h => ha (h ▸ hj)
          simp [basculer, hji]
      simp only [parite, he, basculer]
      cases x i <;> cases parite x t <;> rfl
    · have hai : a ≠ i := fun h => ha (h ▸ hi)
      simp only [parite, ih ht hi, basculer, if_neg hai]
      cases x a <;> cases parite x t <;> rfl

/-- Une clause fausse qui devient vraie sur un voisin mentionne la coordonnée changée. -/
theorem coordonnee_necessaire (c : Clause α) (x : α → Bool) (i : α)
    (hx : ¬ vraie c x) (hy : vraie c (basculer x i)) : i ∈ c.map Prod.fst := by
  obtain ⟨⟨j, signe⟩, hj, hv⟩ := hy
  by_cases he : j = i
  · exact List.mem_map.mpr ⟨(j, signe), hj, he⟩
  · exact False.elim (hx ⟨(j, signe), hj, by simpa [basculer, he] using hv⟩)

private theorem longueur_coordonnees {s t : List α} (hd : s.Nodup) (h : s ⊆ t) :
    s.length ≤ t.length := by
  induction s generalizing t with
  | nil => simp
  | cons a s ih =>
    obtain ⟨ha, hs⟩ := List.nodup_cons.mp hd
    have hat := h List.mem_cons_self
    have hst : s ⊆ t.erase a := by
      intro j hj
      have hja : j ≠ a := fun e => ha (e ▸ hj)
      exact (List.mem_erase_of_ne hja).mpr (h (List.mem_cons_of_mem a hj))
    have hle := ih hs hst
    rw [List.length_erase_of_mem hat] at hle
    have hpos := List.length_pos_of_mem hat
    simp only [List.length_cons]
    omega

/-- Applicable aussi quand des gardes sont fixées : chaque voisin admis impose une
    coordonnée à toute clause valide qui rejette le point de départ. -/
theorem largeur_voisins (admis : (α → Bool) → Prop) (c : Clause α)
    (x : α → Bool) (s : List α) (hd : s.Nodup) (hx : ¬ vraie c x)
    (hv : ∀ y, admis y → vraie c y) (hvoisins : ∀ i ∈ s, admis (basculer x i)) :
    s.length ≤ c.length := by
  have hsub : s ⊆ c.map Prod.fst :=
    fun i hi => coordonnee_necessaire c x i hx (hv _ (hvoisins i hi))
  simpa using longueur_coordonnees hd hsub

theorem largeur_parite (c : Clause α) (x : α → Bool) (s : List α) (b : Bool)
    (hd : s.Nodup) (hx : ¬ vraie c x) (hpar : parite x s ≠ b)
    (hv : ∀ y, parite y s = b → vraie c y) : s.length ≤ c.length := by
  apply largeur_voisins (fun y => parite y s = b) c x s hd hx hv
  intro i hi
  rw [parite_bascule x i s hd hi]
  cases b <;> cases hb : parite x s <;> simp_all

def pariteGardee (a : α) (s : List α) (x : α → Bool) : Prop :=
  x a = true ∨ parite x s = false

/-- Si le garde est nul et la parité impaire, chaque voisin sur le garde ou sur
    une des données est admis par la relation du bloc adverse. -/
theorem voisins_gardes (a : α) (s : List α) (x : α → Bool) (hd : s.Nodup)
    (ha : x a = false) (hp : parite x s = true) :
    ∀ i ∈ a :: s, pariteGardee a s (basculer x i) := by
  intro i hi
  rcases List.mem_cons.mp hi with rfl | hi
  · exact Or.inl (by simp [basculer, ha])
  · exact Or.inr (by rw [parite_bascule x i s hd hi, hp]; rfl)

theorem largeur_cnf_gardee (g : List (Clause α)) (a : α) (s : List α)
    (x : α → Bool) (hd : s.Nodup) (hfrais : a ∉ s)
    (ha : x a = false) (hp : parite x s = true)
    (hex : ∀ y, (∀ c ∈ g, vraie c y) ↔ pariteGardee a s y) :
    ∃ c ∈ g, (¬ vraie c x) ∧ s.length + 1 ≤ c.length := by
  have hrej : ¬ (∀ c ∈ g, vraie c x) := by
    intro h
    rcases (hex x).mp h with h | h <;> simp_all
  have hexcl : ∃ c ∈ g, ¬ vraie c x := by
    classical
    exact Classical.byContradiction fun h =>
      hrej fun c hc => Classical.byContradiction fun hn => h ⟨c, hc, hn⟩
  obtain ⟨c, hc, hx⟩ := hexcl
  exact ⟨c, hc, hx, largeur_voisins (pariteGardee a s) c x (a :: s)
    (List.nodup_cons.mpr ⟨hfrais, hd⟩) hx (fun y hy => (hex y).mpr hy c hc)
    (voisins_gardes a s x hd ha hp)⟩

end ObstructionParite

#print axioms SupportPositif.complet_sur_bord
#print axioms SupportPositif.complet_satisfait
#print axioms SupportPositif.support_exact
#print axioms SupportPositif.deux_temoins
#print axioms ObstructionParite.parite_bascule
#print axioms ObstructionParite.coordonnee_necessaire
#print axioms ObstructionParite.largeur_voisins
#print axioms ObstructionParite.largeur_parite
#print axioms ObstructionParite.voisins_gardes
#print axioms ObstructionParite.largeur_cnf_gardee
