import Std

namespace CYC0047

/-- Le signe est la valeur qui rend l'occurrence vraie. -/
structure Lit where
  name : Nat
  sign : Bool

abbrev Word := Nat → Bool
abbrev Clause := List Lit

def publicTrue (w : Word) (c : Clause) : Bool :=
  c.any fun l => w l.name == l.sign

theorem publicTrue_spec (w : Word) (c : Clause) :
    publicTrue w c = true ↔ ∃ l ∈ c, w l.name = l.sign := by
  simp [publicTrue, List.any_eq_true]

/-- Un sommet est une clause avec un nombre fini arbitraire de fils. -/
inductive Tree where
  | node (clause : Clause) (arity : Nat) (child : Fin arity → Tree)

/-- Un seul bit par arête. Vrai satisfait le fils, faux satisfait le père. -/
def Orientation : Tree → Type
  | .node _ _ child => (i : _) → Bool × Orientation (child i)

/-- Le paramètre entrant crédite la racine du sous-arbre pour son arête au père. -/
def Covered (w : Word) : (t : Tree) → Bool → Orientation t → Prop
  | .node c _ child, incoming, o =>
    (incoming = true ∨ publicTrue w c = true ∨ ∃ i, (o i).1 = false) ∧
    ∀ i, Covered w (child i) (o i).1 (o i).2

def HasPublic (w : Word) : Tree → Prop
  | .node c _ child => publicTrue w c = true ∨ ∃ i, HasPublic w (child i)

/-- Test calculable de présence d'un appui public dans le sous-arbre. -/
def hasPublicBit (w : Word) : Tree → Bool
  | .node c n child =>
    publicTrue w c || (List.finRange n).any (fun i => hasPublicBit w (child i))

theorem hasPublicBit_spec (w : Word) (t : Tree) :
    hasPublicBit w t = true ↔ HasPublic w t := by
  induction t with
  | node c n child ih =>
    simp [hasPublicBit, HasPublic, List.any_eq_true, List.finRange, List.mem_ofFn, ih]

/-- Chaque fils qui contient un appui peut céder l'arête à son père. -/
def orient (w : Word) : (t : Tree) → Orientation t
  | .node _ _ child =>
    fun i => (!hasPublicBit w (child i), orient w (child i))

theorem covered_implies_support (w : Word) (t : Tree) (incoming : Bool)
    (o : Orientation t) (h : Covered w t incoming o) :
    incoming = true ∨ HasPublic w t := by
  induction t generalizing incoming with
  | node c n child ih =>
    obtain ⟨root, below⟩ := h
    rcases root with hb | hc | ⟨i, hi⟩
    · exact Or.inl hb
    · exact Or.inr (Or.inl hc)
    · rcases ih i (o i).1 (o i).2 (below i) with hb | hp
      · simp [hi] at hb
      · exact Or.inr (Or.inr ⟨i, hp⟩)

theorem orient_covers (w : Word) (t : Tree) (incoming : Bool)
    (h : incoming = true ∨ HasPublic w t) :
    Covered w t incoming (orient w t) := by
  induction t generalizing incoming with
  | node c n child ih =>
    constructor
    · rcases h with hb | hc | ⟨i, hi⟩
      · exact Or.inl hb
      · exact Or.inr (Or.inl hc)
      · exact Or.inr (Or.inr ⟨i, by simp [orient, (hasPublicBit_spec w _).mpr hi]⟩)
    · intro i
      apply ih
      cases hb : hasPublicBit w (child i) with
      | false => exact Or.inl (by simp [orient, hb])
      | true => exact Or.inr ((hasPublicBit_spec w _).mp hb)

/-- La racine de la composante ne reçoit aucune arête de l'extérieur. -/
theorem tree_projection (w : Word) (t : Tree) :
    (∃ o : Orientation t, Covered w t false o) ↔ HasPublic w t := by
  constructor
  · rintro ⟨o, ho⟩
    exact (covered_implies_support w t false o ho).resolve_left (by decide)
  · intro h
    exact ⟨orient w t, orient_covers w t false (Or.inr h)⟩

/-- Cas d'une clause sans occurrence privée, y compris la clause vide. -/
theorem isolated_projection (w : Word) (c : Clause) :
    let t := Tree.node c 0 Fin.elim0
    (∃ o : Orientation t, Covered w t false o) ↔ ∃ l ∈ c, w l.name = l.sign := by
  dsimp only
  rw [tree_projection, ← publicTrue_spec]
  exact ⟨fun h => h.elim id (fun ⟨i, _⟩ => Fin.elim0 i), Or.inl⟩

/-- Les composantes utilisent le même mot, chacune possède ses propres bits privés. -/
theorem forest_projection (w : Word) {r : Nat} (trees : Fin r → Tree) :
    (∃ os : (j : Fin r) → Orientation (trees j),
       ∀ j, Covered w (trees j) false (os j)) ↔ ∀ j, HasPublic w (trees j) := by
  constructor
  · rintro ⟨os, hs⟩ j
    exact (tree_projection w (trees j)).mp ⟨os j, hs j⟩
  · intro hs
    exact ⟨fun j => orient w (trees j), fun j => orient_covers w _ false (Or.inr (hs j))⟩

/-- Résolution d'une feuille dont le pivot a deux occurrences opposées. -/
theorem resolve_leaf (a b : Prop) :
    (∃ edge : Bool, (a ∨ edge = true) ∧ (edge = false ∨ b)) ↔ a ∨ b := by
  constructor
  · rintro ⟨edge, hl, hr⟩
    cases edge <;> simp_all
  · rintro (ha | hb)
    · exact ⟨false, Or.inl ha, Or.inl rfl⟩
    · exact ⟨true, Or.inr rfl, Or.inr hb⟩

#print axioms CYC0047.tree_projection
#print axioms CYC0047.forest_projection
#print axioms CYC0047.resolve_leaf

end CYC0047
