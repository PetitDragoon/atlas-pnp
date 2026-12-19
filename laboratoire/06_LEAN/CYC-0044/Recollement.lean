namespace Recollement44

/-- Décalage cumulé des transitions d'un segment, après fixation du mot public. -/
def parite : List Bool → Bool
  | [] => false
  | d :: suite => d ^^ parite suite

/-- Les états intérieurs du segment sont choisis sous ses équations XOR. -/
def segment : List Bool → Bool → Bool → Prop
  | [], a, b => b = a
  | d :: suite, a, b => ∃ h, h = (a ^^ d) ∧ segment suite h b

theorem projection_segment (ds : List Bool) (a b : Bool) :
    segment ds a b ↔ b = (a ^^ parite ds) := by
  induction ds generalizing a with
  | nil => rw [segment, parite, Bool.xor_false]
  | cons d ds ih =>
    change (∃ h, h = (a ^^ d) ∧ segment ds h b) ↔ b = (a ^^ (d ^^ parite ds))
    rw [← Bool.xor_assoc]
    constructor
    · rintro ⟨h, rfl, hs⟩
      exact (ih _).mp hs
    · intro hs
      exact ⟨a ^^ d, rfl, (ih _).mpr hs⟩

/-- Un couple (gauche, droite) donne les deux états exposés d'un bloc.
    L'égalité de liaison identifie sa gauche à la droite du bloc précédent.
    Les deux listes doivent avoir même longueur. -/
def compatible : List (List Bool) → Bool → List (Bool × Bool) → Bool → Prop
  | [], precedent, [], arrivee => arrivee = precedent
  | ds :: suite, precedent, (g, t) :: etats, arrivee =>
      g = precedent ∧ segment ds g t ∧ compatible suite t etats arrivee
  | _, _, _, _ => False

theorem recollement_ouvert (blocs : List (List Bool)) (a b : Bool) :
    (∃ etats, compatible blocs a etats b) ↔ b = (a ^^ parite (blocs.map parite)) := by
  induction blocs generalizing a with
  | nil =>
    rw [List.map_nil, parite, Bool.xor_false]
    constructor
    · rintro ⟨etats, hab⟩
      cases etats with
      | nil => exact hab
      | cons _ _ => exact False.elim hab
    · intro hab
      exact ⟨[], hab⟩
  | cons ds suite ih =>
    change (∃ etats, compatible (ds :: suite) a etats b) ↔
      b = (a ^^ (parite ds ^^ parite (suite.map parite)))
    rw [← Bool.xor_assoc]
    constructor
    · rintro ⟨etats, hc⟩
      cases etats with
      | nil => exact False.elim hc
      | cons paire etats =>
        obtain ⟨g, t⟩ := paire
        obtain ⟨rfl, hs, reste⟩ := hc
        obtain rfl := (projection_segment ds _ t).mp hs
        exact (ih _).mp ⟨etats, reste⟩
    · intro hab
      obtain ⟨etats, reste⟩ := (ih _).mpr hab
      exact ⟨(a, a ^^ parite ds) :: etats, rfl, (projection_segment ds _ _).mpr rfl, reste⟩

/-- La même valeur ferme le tour. Tous les états d'interface sont quantifiés. -/
def cercle (blocs : List (List Bool)) : Prop :=
  ∃ a etats, compatible blocs a etats a

theorem recollement_cercle (blocs : List (List Bool)) :
    cercle blocs ↔ parite (blocs.map parite) = false := by
  constructor
  · rintro ⟨a, etats, hc⟩
    have ha := (recollement_ouvert blocs a a).mp ⟨etats, hc⟩
    have annule (x d : Bool) (hx : x = (x ^^ d)) : d = false := by
      cases x <;> cases d <;> cases hx <;> rfl
    exact annule _ _ ha
  · intro h
    refine ⟨false, (recollement_ouvert blocs false false).mpr ?_⟩
    rw [h]
    rfl

/-- Répéter dans le même ordre le motif des chemins portant les mêmes ports. -/
def repeter {α : Type} (motif : List α) : Nat → List α
  | 0 => []
  | n + 1 => motif ++ repeter motif n

theorem parite_append (xs ys : List Bool) :
    parite (xs ++ ys) = (parite xs ^^ parite ys) := by
  induction xs with
  | nil => rw [List.nil_append, parite, Bool.false_xor]
  | cons x xs ih =>
    change (x ^^ parite (xs ++ ys)) = ((x ^^ parite xs) ^^ parite ys)
    rw [ih, Bool.xor_assoc]

theorem parite_deux_copies {α : Type} (motif : List α) (f : α → Bool) (n : Nat) :
    parite ((repeter motif (n + 2)).map f) = parite ((repeter motif n).map f) := by
  change parite ((motif ++ (motif ++ repeter motif n)).map f) = _
  rw [List.map_append, List.map_append, parite_append, parite_append]
  cases parite (motif.map f) <;> cases parite ((repeter motif n).map f) <;> rfl

theorem parite_impaire {α : Type} (motif : List α) (f : α → Bool) (q : Nat) :
    parite ((repeter motif (2 * q + 1)).map f) = parite (motif.map f) := by
  induction q with
  | zero => rw [show 2 * 0 + 1 = 1 by rfl, repeter, repeter, List.append_nil]
  | succ q ih =>
    exact (parite_deux_copies motif f (2 * q + 1)).trans ih

def deux_transitions (ports : Bool × Bool) : List Bool := [ports.1, ports.2]

theorem parite_des_paires (ports : List (Bool × Bool)) :
    parite ((ports.map deux_transitions).map parite) =
      parite (ports.map (fun uv => uv.1 ^^ uv.2)) := by
  induction ports with
  | nil => rfl
  | cons uv suite ih =>
    change ((uv.1 ^^ (uv.2 ^^ false)) ^^ parite ((suite.map deux_transitions).map parite)) =
      ((uv.1 ^^ uv.2) ^^ parite (suite.map (fun p => p.1 ^^ p.2)))
    rw [Bool.xor_false, ih]

/-- Famille de l'énoncé : chaque paire de ports sert au même chemin à chaque
    tour du motif. Les milieux restent existentiels dans `segment`. -/
theorem cercle_repetition_impaire (ports : List (Bool × Bool)) (q : Nat) :
    cercle (repeter (ports.map deux_transitions) (2 * q + 1)) ↔
      parite (ports.map (fun uv => uv.1 ^^ uv.2)) = false := by
  rw [recollement_cercle, parite_impaire, parite_des_paires]

theorem cercle_repetition_paire (motif : List (List Bool)) (q : Nat) :
    cercle (repeter motif (2 * q)) := by
  apply (recollement_cercle _).mpr
  induction q with
  | zero => rfl
  | succ q ih => exact (parite_deux_copies motif parite (2 * q)).trans ih

end Recollement44

#print axioms Recollement44.recollement_cercle
#print axioms Recollement44.cercle_repetition_impaire
#print axioms Recollement44.cercle_repetition_paire
