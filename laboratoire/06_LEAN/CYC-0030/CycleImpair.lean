namespace ToreCroissant

/-- Une coordonnée auxiliaire tourne sur un cycle fermé de longueur impaire.
    Si l'ancre vaut vrai, chaque arête inverse cette coordonnée. -/
theorem ancre_nulle (k : Nat) (v : Nat → Bool) (b : Bool)
    (pas : ∀ i, i < 2*k+1 → v (i+1) = (if b then !(v i) else v i))
    (ferme : v (2*k+1) = v 0) : b = false := by
  cases b with
  | false => rfl
  | true =>
    have pair : ∀ j, j ≤ k → v (2*j) = v 0 := by
      intro j
      induction j with
      | zero => intro _; rfl
      | succ j ih =>
        intro borne
        have un := pas (2*j) (by omega)
        have deux := pas (2*j+1) (by omega)
        simp only [ite_true] at un deux
        rw [show 2*(j+1) = (2*j+1)+1 by omega, deux, un, Bool.not_not]
        exact ih (by omega)
    have dernier := pas (2*k) (by omega)
    rw [ferme, pair k (Nat.le_refl k)] at dernier
    cases val : v 0 <;> simp [val] at dernier

end ToreCroissant
#print axioms ToreCroissant.ancre_nulle
