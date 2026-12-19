import Std

namespace Projection

universe u
variable {α : Type u}

/-- Le booléen indique la valeur à laquelle doit être affectée la variable. -/
abbrev Literal (α : Type u) := α × Bool
abbrev Clause (α : Type u) := List (Literal α)
abbrev CNF (α : Type u) := List (Clause α)

def vraie (x : α → Bool) (c : Clause α) : Prop :=
  ∃ l ∈ c, x l.1 = l.2

def satisfait (x : α → Bool) (f : CNF α) : Prop :=
  ∀ c ∈ f, vraie x c

/-- Le nouveau pivot est `none` ; une variable antérieure est de la forme `some a`. -/
def etendre (x : α → Bool) (p : Bool) : Option α → Bool
  | none => p
  | some a => x a

def relever (c : Clause α) : Clause (Option α) :=
  c.map fun l => (some l.1, l.2)

def avecPivot (libres positifs negatifs : CNF α) : CNF (Option α) :=
  libres.map relever ++
  positifs.map (fun c => (none, true) :: relever c) ++
  negatifs.map (fun c => (none, false) :: relever c)

def projeter (libres positifs negatifs : CNF α) : CNF α :=
  libres ++ positifs.flatMap fun a => negatifs.map fun b => a ++ b

def evalClause (x : α → Bool) (c : Clause α) : Bool :=
  c.any fun l => x l.1 == l.2

/-- On force le pivot à vrai dès qu'un résidu positif est faux. -/
def choisirPivot (x : α → Bool) (positifs : CNF α) : Bool :=
  !(positifs.all (evalClause x))

private theorem eval_exacte (x : α → Bool) (c : Clause α) :
    evalClause x c = true ↔ vraie x c := by
  simp only [evalClause, List.any_eq_true, beq_iff_eq, vraie]

private theorem vraie_relever (x : α → Bool) (p : Bool) (c : Clause α) :
    vraie (etendre x p) (relever c) ↔ vraie x c := by
  constructor
  · rintro ⟨l, hl, hv⟩
    obtain ⟨m, hm, rfl⟩ := List.mem_map.mp hl
    exact ⟨m, hm, hv⟩
  · rintro ⟨m, hm, hv⟩
    exact ⟨(some m.1, m.2), List.mem_map.mpr ⟨m, hm, rfl⟩, hv⟩

private theorem vraie_cons (x : α → Bool) (l : Literal α) (c : Clause α) :
    vraie x (l :: c) ↔ x l.1 = l.2 ∨ vraie x c := by
  simp [vraie, List.mem_cons, or_and_right, exists_or]

private theorem vraie_append (x : α → Bool) (a b : Clause α) :
    vraie x (a ++ b) ↔ vraie x a ∨ vraie x b := by
  simp [vraie, List.mem_append, or_and_right, exists_or]

private theorem satisfait_original (x : α → Bool) (p : Bool) (l a b : CNF α) :
    satisfait (etendre x p) (avecPivot l a b) ↔
    satisfait x l ∧ (∀ c ∈ a, p = true ∨ vraie x c) ∧
      (∀ c ∈ b, p = false ∨ vraie x c) := by
  simp [satisfait, avecPivot, List.mem_append, or_imp, forall_and,
    vraie_relever, vraie_cons, etendre]

theorem satisfait_projection (x : α → Bool) (l a b : CNF α) :
    satisfait x (projeter l a b) ↔ satisfait x l ∧
      ∀ c ∈ a, ∀ d ∈ b, vraie x c ∨ vraie x d := by
  constructor
  · intro h
    refine ⟨fun c hc => h c (List.mem_append_left _ hc), fun c hc d hd => ?_⟩
    apply (vraie_append x c d).mp
    exact h (c ++ d) (List.mem_append_right _ (List.mem_flatMap.mpr
      ⟨c, hc, List.mem_map.mpr ⟨d, hd, rfl⟩⟩))
  · rintro ⟨hl, hp⟩ c hc
    rcases List.mem_append.mp hc with hc | hc
    · exact hl c hc
    · obtain ⟨d, hd, hcd⟩ := List.mem_flatMap.mp hc
      obtain ⟨e, he, rfl⟩ := List.mem_map.mp hcd
      exact (vraie_append x d e).mpr (hp d hd e he)

/-- Tous les résolvants étant satisfaits, le pivot calculé prolonge l'affectation. -/
theorem prolonger_projection (x : α → Bool) (l a b : CNF α)
    (h : satisfait x (projeter l a b)) :
    satisfait (etendre x (choisirPivot x a)) (avecPivot l a b) := by
  obtain ⟨hl, hpaires⟩ := (satisfait_projection x l a b).mp h
  apply (satisfait_original x _ l a b).mpr
  cases hval : a.all (evalClause x) with
  | true =>
    have ht := List.all_eq_true.mp hval
    exact ⟨hl, fun c hc => Or.inr ((eval_exacte x c).mp (ht c hc)),
      fun _ _ => Or.inl (by simp [choisirPivot, hval])⟩
  | false =>
    obtain ⟨c, hc, hf⟩ := List.all_eq_false.mp hval
    exact ⟨hl, fun _ _ => Or.inl (by simp [choisirPivot, hval]), fun d hd =>
      Or.inr ((hpaires c hc d hd).resolve_left (fun hv => hf ((eval_exacte x c).mpr hv)))⟩

/-- Chaque résolvant est nécessaire et tous ensemble permettent le même choix du pivot. -/
theorem elimination_pivot (x : α → Bool) (l a b : CNF α) :
    (∃ p : Bool, satisfait (etendre x p) (avecPivot l a b)) ↔
    satisfait x (projeter l a b) := by
  constructor
  · rintro ⟨p, hp⟩
    obtain ⟨hl, ha, hb⟩ := (satisfait_original x p l a b).mp hp
    apply (satisfait_projection x l a b).mpr
    refine ⟨hl, fun c hc d hd => ?_⟩
    cases p with
    | false => exact Or.inl ((ha c hc).resolve_left (by decide))
    | true => exact Or.inr ((hb d hd).resolve_left (by decide))
  · exact fun h => ⟨choisirPivot x a, prolonger_projection x l a b h⟩

/-- Les résidus des clauses binaires incidentes ont au plus un littéral. -/
theorem largeur_deux (l a b : CNF α) (hl : ∀ c ∈ l, c.length ≤ 2)
    (ha : ∀ c ∈ a, c.length ≤ 1) (hb : ∀ c ∈ b, c.length ≤ 1) :
    ∀ c ∈ projeter l a b, c.length ≤ 2 := by
  intro c hc
  rcases List.mem_append.mp hc with hc | hc
  · exact hl c hc
  · obtain ⟨d, hd, hcd⟩ := List.mem_flatMap.mp hc
    obtain ⟨e, he, rfl⟩ := List.mem_map.mp hcd
    have hd' := ha d hd
    have he' := hb e he
    rw [List.length_append]
    omega

/-- Le compteur ajoute une unité pour chaque bit vrai. -/
inductive Compte : List Bool → Nat → Prop where
  | nil : Compte [] 0
  | zero {x k} : Compte x k → Compte (false :: x) k
  | un {x k} : Compte x k → Compte (true :: x) (k + 1)

theorem compteur_exact (x : List Bool) (k : Nat) :
    Compte x k ↔ k = x.count true := by
  constructor
  · intro h
    induction h with
    | nil => rfl
    | zero _ ih => simpa [List.count_cons] using ih
    | un _ ih => simp [ih]
  · rintro rfl
    induction x with
    | nil => exact .nil
    | cons b x ih =>
      cases b with
      | false => simpa [List.count_cons] using Compte.zero ih
      | true => simpa [List.count_cons] using Compte.un ih

/-- Indexation à partir de 1. L'indice zéro et ceux hors du mot donnent faux. -/
def bitUn (x : List Bool) : Nat → Bool
  | 0 => false
  | k + 1 => x[k]?.getD false

def hwb (x : List Bool) : Bool := bitUn x (x.count true)

theorem projection_compteur (x : List Bool) :
    (∃ k, Compte x k ∧ bitUn x k = true) ↔ hwb x = true := by
  constructor
  · rintro ⟨k, hk, hbit⟩
    simpa [(compteur_exact x k).mp hk, hwb] using hbit
  · exact fun h => ⟨x.count true, (compteur_exact x _).mpr rfl, h⟩

end Projection

#print axioms Projection.satisfait_projection
#print axioms Projection.prolonger_projection
#print axioms Projection.elimination_pivot
#print axioms Projection.largeur_deux
#print axioms Projection.compteur_exact
#print axioms Projection.projection_compteur
