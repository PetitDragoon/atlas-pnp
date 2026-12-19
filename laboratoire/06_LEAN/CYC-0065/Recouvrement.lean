import Std

namespace Cyc65

inductive Mode where
  | cover
  | partition

/-- Valeur du parent pour une affectation, avant le remplacement du cœur. -/
def parentValue (g h : Bool) (petals : List Bool) : Bool :=
  g && petals.all (fun p => h || p)

def rightValue (mode : Mode) (g h p : Bool) : Bool :=
  match mode with
  | .cover => g && p
  | .partition => g && p && !h

theorem guard_units (literals : List Bool) :
    (!literals.any id) = literals.all (fun b => !b) := by
  induction literals with
  | nil => rfl
  | cons b bs ih => cases b <;> simp [id, ih]

theorem children_union (mode : Mode) (g h : Bool) (petals : List Bool) :
    parentValue g h petals =
      ((g && h) || rightValue mode g h (petals.all id)) := by
  cases mode <;> cases g <;> cases h <;> simp [parentValue, rightValue] <;> rfl

theorem cover_overlap (g h p : Bool) :
    ((g && h) && rightValue .cover g h p) = (g && h && p) := by
  cases g <;> cases h <;> cases p <;> rfl

theorem partition_disjoint (g h p : Bool) :
    ((g && h) && rightValue .partition g h p) = false := by
  cases g <;> cases h <;> cases p <;> rfl

theorem cover_excess (g h : Bool) (petals : List Bool) :
    (g && h).toNat + (rightValue .cover g h (petals.all id)).toNat =
      (parentValue g h petals).toNat + (g && h && petals.all id).toNat := by
  rw [children_union .cover]
  cases g <;> cases h <;> cases petals.all id <;> decide

/-- Chaque indice est le prédicat de la formule courante sur les mêmes affectations. -/
inductive SplitTree {α : Type} (mode : Mode) : (α → Bool) → Type 1 where
  | leaf (f : α → Bool) : SplitTree mode f
  | branch {f : α → Bool} (g h : α → Bool) (petals : List (α → Bool))
      (origin : ∀ x, f x = parentValue (g x) (h x) (petals.map (fun p => p x)))
      (left : SplitTree mode (fun x => g x && h x))
      (right : SplitTree mode (fun x =>
        rightValue mode (g x) (h x) ((petals.map (fun p => p x)).all id))) :
      SplitTree mode f

def SplitTree.leaves {α mode f} : @SplitTree α mode f → List (α → Bool)
  | .leaf label => [label]
  | .branch _ _ _ _ left right => left.leaves ++ right.leaves

theorem accepted_at_leaf {α mode f} (tree : @SplitTree α mode f) (x : α) :
    tree.leaves.any (fun label => label x) = f x := by
  induction tree with
  | leaf label => simp [SplitTree.leaves]
  | branch g h petals origin left right ihL ihR =>
    rw [SplitTree.leaves, List.any_append, ihL, ihR, origin x, children_union mode]

theorem partition_leaf_multiplicity {α f} (tree : @SplitTree α .partition f) (x : α) :
    tree.leaves.countP (fun label => label x) = (f x).toNat := by
  induction tree with
  | leaf label => cases e : label x <;> simp [SplitTree.leaves, e]
  | branch g h petals origin left right ihL ihR =>
    rw [SplitTree.leaves, List.countP_append, ihL, ihR, origin x, children_union .partition]
    dsimp only
    cases g x <;> cases h x <;> cases (petals.map (fun p => p x)).all id <;> decide

/-- Le nombre porté par une composante est le nombre de choix individuels encore ouverts. -/
def potential : List Nat → Nat
  | [] => 1
  | q :: qs => (q + 1) * potential qs

theorem potential_append (xs ys : List Nat) :
    potential (xs ++ ys) = potential xs * potential ys := by
  induction xs with
  | nil => simp [potential]
  | cons q qs ih => simp [potential, ih, Nat.mul_assoc]

theorem potential_step (pre post : List Nat) (q : Nat) :
    potential (pre ++ (q + 1) :: post) =
      potential (pre ++ q :: post) + potential (pre ++ 0 :: post) := by
  simp [potential_append, potential, Nat.succ_mul, Nat.mul_add]

theorem potential_terminal (qs : List Nat) (finished : ∀ q ∈ qs, q = 0) :
    potential qs = 1 := by
  induction qs with
  | nil => rfl
  | cons q qs ih =>
    have hq := finished q (by simp)
    have hqs := ih (fun k hk => finished k (List.mem_cons_of_mem q hk))
    simp [potential, hq, hqs]

/-- Arbres complets. À chaque nœud, le choix de la position est libre. -/
inductive ComponentTree : List Nat → Type where
  | terminal (qs : List Nat) (finished : ∀ q ∈ qs, q = 0) : ComponentTree qs
  | step (pre post : List Nat) (q : Nat)
      (left : ComponentTree (pre ++ q :: post))
      (right : ComponentTree (pre ++ 0 :: post)) :
      ComponentTree (pre ++ (q + 1) :: post)

def ComponentTree.leafCount {qs} : ComponentTree qs → Nat
  | .terminal _ _ => 1
  | .step _ _ _ left right => left.leafCount + right.leafCount

def ComponentTree.nodeCount {qs} : ComponentTree qs → Nat
  | .terminal _ _ => 1
  | .step _ _ _ left right => left.nodeCount + right.nodeCount + 1

theorem component_leaves {qs} (tree : ComponentTree qs) :
    tree.leafCount = potential qs := by
  induction tree with
  | terminal qs finished => exact (potential_terminal qs finished).symm
  | step pre post q left right ihL ihR =>
    rw [ComponentTree.leafCount, ihL, ihR, potential_step]

theorem component_nodes {qs} (tree : ComponentTree qs) :
    tree.nodeCount + 1 = 2 * tree.leafCount := by
  induction tree with
  | terminal => rfl
  | step pre post q left right ihL ihR =>
    simp only [ComponentTree.nodeCount, ComponentTree.leafCount]
    omega

theorem potential_uniform (M t : Nat) :
    potential (List.replicate t M) = (M + 1) ^ t := by
  induction t with
  | zero => rfl
  | succ t ih => simp [List.replicate_succ, potential, ih, Nat.pow_succ, Nat.mul_comm]

theorem uniform_component_leaves (M t : Nat) (tree : ComponentTree (List.replicate t M)) :
    tree.leafCount = (M + 1) ^ t :=
  (component_leaves tree).trans (potential_uniform M t)

/-- Une composante terminée peut rester dans la liste durant tout le calcul. -/
def ComponentTree.prependZero {qs} : ComponentTree qs → ComponentTree (0 :: qs)
  | .terminal state finished =>
    .terminal (0 :: state) (by simpa using finished)
  | .step pre post q left right =>
    .step (0 :: pre) post q left.prependZero right.prependZero

def ComponentTree.prependComponent {qs} (tail : ComponentTree qs) :
    (q : Nat) → ComponentTree (q :: qs)
  | 0 => tail.prependZero
  | q + 1 => .step [] qs q (tail.prependComponent q) tail.prependZero

/-- Témoigne de l’existence d’un arbre complet pour chaque état, y compris la liste vide. -/
def construct : (qs : List Nat) → ComponentTree qs
  | [] => .terminal [] (by simp)
  | q :: qs => (construct qs).prependComponent q

#print axioms guard_units
#print axioms children_union
#print axioms cover_overlap
#print axioms partition_disjoint
#print axioms cover_excess
#print axioms accepted_at_leaf
#print axioms partition_leaf_multiplicity
#print axioms component_leaves
#print axioms component_nodes
#print axioms uniform_component_leaves
#print axioms construct

end Cyc65
