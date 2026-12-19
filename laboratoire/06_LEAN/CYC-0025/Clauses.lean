namespace ClausesImpliquees

universe u v w

/-- Une clause est vraie si la valuation satisfait l'un de ses littéraux signés. -/
def Satisfait {L : Type u} (vrai : L → Prop) (clause : List L) : Prop :=
  ∃ lit ∈ clause, vrai lit

/-- Chaque occurrence reçoit une famille non vide de sous-clauses. Une occurrence
    intacte reçoit comme unique sous-clause la clause de départ. -/
theorem remplacement_simultane {I : Type u} {L : Type v} {V : Type w}
    (vrai : V → L → Prop) (originale : I → List L) (vue : I → List (List L))
    (couverte : ∀ i, ∃ c, c ∈ vue i)
    (incluse : ∀ i c, c ∈ vue i → ∀ lit ∈ c, lit ∈ originale i)
    (impliquee : ∀ v, (∀ i, Satisfait (vrai v) (originale i)) →
      ∀ i c, c ∈ vue i → Satisfait (vrai v) c)
    (v : V) :
    (∀ i, Satisfait (vrai v) (originale i)) ↔
      (∀ i c, c ∈ vue i → Satisfait (vrai v) c) := by
  constructor
  · exact impliquee v
  · intro h i
    obtain ⟨c, hc⟩ := couverte i
    obtain ⟨lit, hlit, hvrai⟩ := h i c hc
    exact ⟨lit, incluse i c hc lit hlit, hvrai⟩

/-- Les deux premières ternaires gardent l'égalité, les deux autres l'inégalité. -/
def Gardes (p q a b : Bool) : Prop :=
  (p || !a || b) = true ∧
  (p || a || !b) = true ∧
  (q || a || b) = true ∧
  (q || !a || !b) = true

theorem sens_des_gardes (p q a b : Bool) :
    Gardes p q a b ↔ ((p = false → a = b) ∧ (q = false → a ≠ b)) := by
  unfold Gardes
  cases p <;> cases q <;> cases a <;> cases b <;> decide

/-- Pour toute paire admissible, le choix a = 0, b = ¬q satisfait les quatre clauses. -/
theorem projection_des_gardes (p q : Bool) :
    (∃ a b : Bool, Gardes p q a b) ↔ (p || q) = true := by
  constructor
  · rintro ⟨a, b, h⟩
    obtain ⟨egale, distincte⟩ := (sens_des_gardes p q a b).mp h
    cases p <;> cases q <;> first | rfl | exact False.elim (distincte rfl (egale rfl))
  · intro h
    refine ⟨false, !q, ?_⟩
    unfold Gardes
    cases p <;> cases q <;> revert h <;> decide

end ClausesImpliquees

#print axioms ClausesImpliquees.remplacement_simultane
#print axioms ClausesImpliquees.sens_des_gardes
#print axioms ClausesImpliquees.projection_des_gardes
