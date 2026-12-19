namespace MasqueM4

/-- Les valeurs des deux premiers arguments sont celles des littéraux signés. -/
def Gadget (x y s t : Bool) : Prop :=
  (x || y || s) = true ∧
  (x || y || t) = true ∧
  (x || !s || !t) = true ∧
  (y || !s || !t) = true

theorem binaire_du_gadget (x y s t : Bool) :
    Gadget x y s t → (x || y) = true := by
  unfold Gadget
  cases x <;> cases y <;> cases s <;> cases t <;> decide

theorem temoin_commun (x y : Bool) :
    (x || y) = true → Gadget x y false false := by
  unfold Gadget
  cases x <;> cases y <;> decide

/-- À valuation ancienne fixée, une même paire d'auxiliaires frais peut servir
    à toutes les binaires d'un groupe. Les clauses intactes gardent leur valeur. -/
theorem projection {I G : Type} (groupe : I → G) (x y : I → Bool) (intactes : Prop) :
    (∃ s t : G → Bool, intactes ∧ ∀ i, Gadget (x i) (y i) (s (groupe i)) (t (groupe i))) ↔
      intactes ∧ ∀ i, (x i || y i) = true := by
  constructor
  · rintro ⟨s, t, hi, hg⟩
    exact ⟨hi, fun i => binaire_du_gadget _ _ _ _ (hg i)⟩
  · rintro ⟨hi, hb⟩
    exact ⟨fun _ => false, fun _ => false, hi, fun i => temoin_commun _ _ (hb i)⟩

/-- Une ligne de la matrice d'incidence impose une somme nulle sur F₂. -/
def LigneNulle (a b c : Bool) : Prop :=
  Bool.xor (Bool.xor a b) c = false

/-- Dans les équations d'incidence, les arguments sont les coordonnées des
    noms des variables, indépendamment des signes des littéraux. -/
theorem incidence_nulle (x y s t : Bool) :
    (LigneNulle x y s ∧ LigneNulle x y t ∧ LigneNulle x s t ∧ LigneNulle y s t) ↔
      x = false ∧ y = false ∧ s = false ∧ t = false := by
  unfold LigneNulle
  cases x <;> cases y <;> cases s <;> cases t <;> decide

end MasqueM4

#print axioms MasqueM4.projection
#print axioms MasqueM4.incidence_nulle
