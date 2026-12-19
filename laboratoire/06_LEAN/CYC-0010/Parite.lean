import Std

namespace DetectionParite

def clause (u v w : Bool) : Prop := (u || v || w) = true

/-- La clause signée est fausse exactement sur le mot (a, b, c). -/
def interdire (a b c u v w : Bool) : Prop :=
  clause (u != a) (v != b) (w != c)

/-- Les quatre mots exclus ont la parité opposée à k. -/
theorem codage_xor (u v w k : Bool) :
    (interdire false false (!k) u v w ∧ interdire false true k u v w ∧
     interdire true false k u v w ∧ interdire true true (!k) u v w) ↔
    Bool.xor (Bool.xor u v) w = k := by
  unfold interdire clause
  cases u <;> cases v <;> cases w <;> cases k <;> decide

def gadget (u v w t s : Bool) : Prop :=
  clause u t s ∧ clause v t (!s) ∧ clause w (!t) s ∧ clause w (!t) (!s)

private theorem clause_du_gadget (u v w t s : Bool) :
    gadget u v w t s → clause u v w := by
  unfold gadget clause
  cases u <;> cases v <;> cases w <;> cases t <;> cases s <;> decide

private theorem prolonger_clause (u v w : Bool) :
    clause u v w → gadget u v w w (!u) := by
  unfold gadget clause
  cases u <;> cases v <;> cases w <;> decide

theorem projection_gadget (u v w : Bool) :
    (∃ t s, gadget u v w t s) ↔ clause u v w := by
  constructor
  · rintro ⟨t, s, h⟩
    exact clause_du_gadget u v w t s h
  · exact fun h => ⟨w, !u, prolonger_clause u v w h⟩

/-- Chaque occurrence a sa paire privée. Les valeurs des littéraux d'origine
    peuvent être corrélées entre les occurrences. -/
theorem projection_famille_gadgets {ι : Type} (u v w : ι → Bool) :
    (∃ t s : ι → Bool, ∀ i, gadget (u i) (v i) (w i) (t i) (s i)) ↔
    ∀ i, clause (u i) (v i) (w i) := by
  constructor
  · rintro ⟨t, s, h⟩ i
    exact clause_du_gadget _ _ _ _ _ (h i)
  · intro h
    exact ⟨w, fun i => !(u i), fun i => prolonger_clause _ _ _ (h i)⟩

/-- À bord fixé, la conjonction visible K se factorise, et les trois branches
    de la clause résiduelle peuvent avoir des prolongements distincts. -/
theorem projection_une_clause {α : Type} (K : Prop) (E L₁ L₂ L₃ : α → Prop) :
    (∃ z, K ∧ E z ∧ (L₁ z ∨ L₂ z ∨ L₃ z)) ↔
    K ∧ ((∃ z, E z ∧ L₁ z) ∨ (∃ z, E z ∧ L₂ z) ∨ (∃ z, E z ∧ L₃ z)) := by
  constructor
  · rintro ⟨z, hk, he, hl⟩
    refine ⟨hk, ?_⟩
    rcases hl with h | h | h
    · exact Or.inl ⟨z, he, h⟩
    · exact Or.inr (Or.inl ⟨z, he, h⟩)
    · exact Or.inr (Or.inr ⟨z, he, h⟩)
  · rintro ⟨hk, h⟩
    rcases h with ⟨z, he, h⟩ | ⟨z, he, h⟩ | ⟨z, he, h⟩
    · exact ⟨z, hk, he, Or.inl h⟩
    · exact ⟨z, hk, he, Or.inr (Or.inl h)⟩
    · exact ⟨z, hk, he, Or.inr (Or.inr h)⟩

end DetectionParite

#print axioms DetectionParite.codage_xor
#print axioms DetectionParite.projection_gadget
#print axioms DetectionParite.projection_famille_gadgets
#print axioms DetectionParite.projection_une_clause
