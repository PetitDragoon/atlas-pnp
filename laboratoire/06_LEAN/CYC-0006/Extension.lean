import Std

namespace ExtensionXor

/-- Les positions sont les deux publiques et leur privée, dans cet ordre.
    Dans chaque position, `true` désigne le littéral positif. -/
abbrev Clause := Bool × Bool × Bool

def clauses : List Clause :=
  [(true, true, false), (true, false, true),
   (false, true, true), (false, false, false)]

def vraie (x z y : Bool) (c : Clause) : Bool :=
  (x == c.1) || (z == c.2.1) || (y == c.2.2)

theorem quatre_clauses (x z y : Bool) :
    (clauses.all (vraie x z y) = true) ↔ y = Bool.xor x z := by
  cases x <;> cases z <;> cases y <;> decide

universe u v
variable {I : Type u} {E : Type v}

/-- Un indice de paire désigne une variable privée distincte de toutes les publiques. -/
def satisfait (bouts : E → I × I) (x : I → Bool) (y : E → Bool) : Prop :=
  ∀ e, clauses.all (vraie (x (bouts e).1) (x (bouts e).2) (y e)) = true

def prolongement (bouts : E → I × I) (x : I → Bool) (e : E) : Bool :=
  Bool.xor (x (bouts e).1) (x (bouts e).2)

theorem prolongement_unique (bouts : E → I × I) (x : I → Bool) :
    ∃ y, satisfait bouts x y ∧ ∀ z, satisfait bouts x z → z = y := by
  refine ⟨prolongement bouts x, fun e => (quatre_clauses _ _ _).mpr rfl, ?_⟩
  intro z hz
  funext e
  exact (quatre_clauses _ _ _).mp (hz e)

/-- Le prédicat choisit séparément les clauses de chaque paire. -/
def sousFormule (garder : E → Clause → Prop) (bouts : E → I × I)
    (x : I → Bool) (y : E → Bool) : Prop :=
  ∀ e c, c ∈ clauses → garder e c → vraie (x (bouts e).1) (x (bouts e).2) (y e) c = true

theorem prolongement_sous_formule (garder : E → Clause → Prop)
    (bouts : E → I × I) (x : I → Bool) :
    sousFormule garder bouts x (prolongement bouts x) := by
  intro e c hc _
  have h := (quatre_clauses (x (bouts e).1) (x (bouts e).2)
    (prolongement bouts x e)).mpr rfl
  exact List.all_eq_true.mp h c hc

/-- `some b` fixe le bit public à `b`, `none` le laisse libre. -/
theorem projection_publique (garder : E → Clause → Prop)
    (bouts : E → I × I) (partielle : I → Option Bool) :
    ∃ x y, (∀ i b, partielle i = some b → x i = b) ∧ sousFormule garder bouts x y := by
  let x := fun i => (partielle i).getD false
  refine ⟨x, prolongement bouts x, ?_, prolongement_sous_formule garder bouts x⟩
  intro i b hb
  change (partielle i).getD false = b
  rw [hb]
  rfl

end ExtensionXor

#print axioms ExtensionXor.quatre_clauses
#print axioms ExtensionXor.prolongement_unique
#print axioms ExtensionXor.prolongement_sous_formule
#print axioms ExtensionXor.projection_publique
