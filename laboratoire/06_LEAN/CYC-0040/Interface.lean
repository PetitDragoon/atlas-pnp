namespace Interface40

/-- Chaque bit est le décalage signé d'une arête, après fixation des ports. -/
def parite : List Bool → Bool
  | [] => false
  | d :: suite => d ^^ parite suite

/-- Les extrémités sont fixées. Après chaque arête, choisir un état qui satisfait
    sa transition. Au bout de la liste, cet état doit être l'arrivée prescrite. -/
def chaine : List Bool → Bool → Bool → Prop
  | [], a, b => b = a
  | d :: suite, a, b => ∃ z, z = (a ^^ d) ∧ chaine suite z b

theorem projection_segment (decalages : List Bool) (a b : Bool) :
    chaine decalages a b ↔ b = (a ^^ parite decalages) := by
  induction decalages generalizing a with
  | nil => rw [chaine, parite, Bool.xor_false]
  | cons d suite ih =>
    change (∃ z, z = (a ^^ d) ∧ chaine suite z b) ↔ b = (a ^^ (d ^^ parite suite))
    rw [← Bool.xor_assoc]
    constructor
    · rintro ⟨z, rfl, h⟩
      exact (ih _).mp h
    · intro h
      exact ⟨a ^^ d, rfl, (ih _).mpr h⟩

/-- Le tour revient au site fixé exactement quand la parité du tour est nulle. -/
theorem projection_tour (decalages : List Bool) (a : Bool) :
    chaine decalages a a ↔ parite decalages = false := by
  apply (projection_segment decalages a a).trans
  cases a <;> cases parite decalages <;> decide

/-- Chaque paire apporte les décalages du prochain segment et la valeur imposée
    à son extrémité. Le site commun à deux segments reçoit la même valeur. -/
def segments (relation : List Bool → Bool → Bool → Prop) :
    Bool → List (List Bool × Bool) → Prop
  | _, [] => True
  | a, (ds, b) :: suite => relation ds a b ∧ segments relation b suite

theorem projection_sites_successifs (a : Bool) (suite : List (List Bool × Bool)) :
    segments chaine a suite ↔
      segments (fun ds u v => v = (u ^^ parite ds)) a suite := by
  induction suite generalizing a with
  | nil => exact Iff.rfl
  | cons prochain suite ih =>
    obtain ⟨ds, b⟩ := prochain
    exact and_congr (projection_segment ds a b) (ih b)

/-- Une affectation des ports et une affectation de tous les états partagés
    restent fixées dans chaque membre. Seuls les intérieurs sont quantifiés. -/
theorem remplacement_conditionnel {Ports Sites Interieur Exterieur : Type}
    (bloc : Ports → Sites → Interieur → Prop)
    (contexte : Ports → Sites → Exterieur → Prop)
    (relation : Ports → Sites → Prop)
    (projette : ∀ p s, (∃ i, bloc p s i) ↔ relation p s)
    (p : Ports) (s : Sites) :
    (∃ e i, contexte p s e ∧ bloc p s i) ↔
      (∃ e, contexte p s e ∧ relation p s) := by
  constructor
  · rintro ⟨e, i, hc, hb⟩
    exact ⟨e, hc, (projette p s).mp ⟨i, hb⟩⟩
  · rintro ⟨e, hc, hr⟩
    obtain ⟨i, hb⟩ := (projette p s).mpr hr
    exact ⟨e, i, hc, hb⟩

/-- Application au bloc du banc : intérieur t, port u, liste des états liés. -/
theorem remplacement_liaisons {Ports Exterieur : Type}
    (u : Ports → Bool) (contexte : Ports → List Bool → Exterieur → Prop)
    (p : Ports) (s : List Bool) :
    (∃ e t, contexte p s e ∧ (t = u p ∧ ∀ y ∈ s, y = t)) ↔
      (∃ e, contexte p s e ∧ ∀ y ∈ s, y = u p) := by
  apply remplacement_conditionnel
    (fun p s t => t = u p ∧ ∀ y ∈ s, y = t) contexte
  intro p' s'
  constructor
  · rintro ⟨t, rfl, h⟩
    exact h
  · intro h
    exact ⟨u p', rfl, h⟩

end Interface40

#print axioms Interface40.projection_segment
#print axioms Interface40.projection_tour
#print axioms Interface40.projection_sites_successifs
#print axioms Interface40.remplacement_conditionnel
#print axioms Interface40.remplacement_liaisons
