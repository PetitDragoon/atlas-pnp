import Std

namespace SubstitutionPrivee

/-- Le bord b reste fixé et le témoin privé p est conservé dans les deux sens.
    x peut être une seule valeur ou le tuple des valeurs à remplacer. -/
theorem projection_fibre {B P X : Type} (F : B → P → X → Prop) (r : B → P → X)
    (certificat : ∀ b p x, F b p x → x = r b p) (b : B) :
    (∃ p x, F b p x) ↔ ∃ p, F b p (r b p) := by
  constructor
  · rintro ⟨p, x, hx⟩
    exact ⟨p, certificat b p x hx ▸ hx⟩
  · rintro ⟨p, hp⟩
    exact ⟨p, r b p, hp⟩

/-- Une certification par coordonnée suffit pour la substitution simultanée. -/
theorem projection_copies {B P I : Type} (F : B → P → (I → Bool) → Prop)
    (r : B → P → I → Bool) (certificat : ∀ b p x, F b p x → ∀ i, x i = r b p i)
    (b : B) :
    (∃ p x, F b p x) ↔ ∃ p, F b p (r b p) :=
  projection_fibre F r (fun b p x hx => funext (certificat b p x hx)) b

/-- Deux formes affines de même partie linéaire q diffèrent du XOR des constantes. -/
theorem signe_copie (q c d : Bool) :
    (q ^^ c) = ((q ^^ d) ^^ (c ^^ d)) := by
  cases q <;> cases c <;> cases d <;> decide

theorem recuperer_clause (C h : Prop) : ((C ∨ h) ∧ (C ∨ ¬h)) ↔ C := by
  constructor
  · rintro ⟨hc | hp, hd | hn⟩
    · exact hc
    · exact hc
    · exact hd
    · exact False.elim (hn hp)
  · exact fun hc => ⟨Or.inl hc, Or.inl hc⟩

theorem xor_ou_et (u v : Bool) : (u ^^ v) = ((u || v) && !(u && v)) := by
  cases u <;> cases v <;> decide

end SubstitutionPrivee

#print axioms SubstitutionPrivee.projection_fibre
#print axioms SubstitutionPrivee.projection_copies
#print axioms SubstitutionPrivee.signe_copie
#print axioms SubstitutionPrivee.recuperer_clause
#print axioms SubstitutionPrivee.xor_ou_et
