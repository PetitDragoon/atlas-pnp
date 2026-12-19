import Std

/-!
Contre-exemples à la borne écrite dans DominicBreuker/p_versus_np,
révision 72bc8ad402cba212515b1db7c1666595772f685b.
Les définitions de taille, de circuit et de majoration polynomiale sont
reprises du dépôt. Le type de son axiome devient une proposition à examiner.
Le fichier se vérifie avec la bibliothèque standard de Lean 4.24.0.
-/

namespace Audit

def IsPolynomial (p : Nat → Nat) : Prop :=
  ∃ k c : Nat, ∀ n, p n ≤ c * n ^ k + c

inductive Gate where
  | And    : Gate
  | Or     : Gate
  | Not    : Gate
  | Var    : Nat → Gate   -- Input variable index
  | Const  : Bool → Gate
  deriving Repr, DecidableEq

/-- Circuit node: gate with child indices -/
structure CircuitNode where
  gate     : Gate
  children : List Nat   -- Indices into circuit's node list
  deriving Repr

/-- Boolean circuit with n inputs -/
structure BoolCircuit (n : Nat) where
  nodes  : Array CircuitNode
  output : Nat   -- Output node index
  deriving Repr

/-- Circuit size = number of nodes -/
def circuitSize {n : Nat} (c : BoolCircuit n) : Nat := c.nodes.size

def BorneDuDepot : Prop := ∃ (_ : Nat), ∀ (p : Nat → Nat) (_hp : IsPolynomial p),
      ∃ n, ∀ (circuit : BoolCircuit n), circuitSize circuit > p n

theorem refutation : ¬ BorneDuDepot := by
  rintro ⟨_, h⟩
  have hp : IsPolynomial (fun _ => 0) := ⟨0, 0, by simp⟩
  obtain ⟨n, hn⟩ := h (fun _ => 0) hp
  let vide : BoolCircuit n := ⟨#[], 0⟩
  have hzero : circuitSize vide = 0 := rfl
  have impossible := hn vide
  rw [hzero] at impossible
  exact (Nat.lt_irrefl 0) impossible

/-- La même objection subsiste si on choisit un circuit avec une sortie valide. -/
theorem refutation_par_constante : ¬ BorneDuDepot := by
  rintro ⟨_, h⟩
  have hp : IsPolynomial (fun _ => 1) := ⟨0, 1, by simp⟩
  obtain ⟨n, hn⟩ := h (fun _ => 1) hp
  let circuit : BoolCircuit n := ⟨#[⟨Gate.Const false, []⟩], 0⟩
  have htaille : circuitSize circuit = 1 := rfl
  have impossible := hn circuit
  rw [htaille] at impossible
  exact (Nat.lt_irrefl 1) impossible

#print axioms refutation
#print axioms refutation_par_constante

end Audit
