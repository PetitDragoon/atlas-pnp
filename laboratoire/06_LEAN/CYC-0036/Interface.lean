namespace Interface36

/-- Un contexte peut utiliser tous les noms extérieurs, dont il lit l'interface. -/
theorem substitution_contextuelle {Exterieur Ports Prive : Type}
    (lecture : Exterieur → Ports) (contexte : Exterieur → Prop)
    (bloc : Ports → Prive → Prop) (relation : Ports → Prop)
    (projection : ∀ p, (∃ temoin, bloc p temoin) ↔ relation p)
    (e : Exterieur) :
    (∃ temoin, contexte e ∧ bloc (lecture e) temoin) ↔
      contexte e ∧ relation (lecture e) := by
  constructor
  · rintro ⟨temoin, hc, hb⟩
    exact ⟨hc, (projection (lecture e)).mp ⟨temoin, hb⟩⟩
  · rintro ⟨hc, hr⟩
    obtain ⟨temoin, hb⟩ := (projection (lecture e)).mpr hr
    exact ⟨temoin, hc, hb⟩

/-- Valeur d'une occurrence g ∨ ¬u ∨ v. -/
def garde (g u v : Bool) : Prop := g = true ∨ u = false ∨ v = true

/-- Les arêtes du chemin de départ à arrivée, via les sommets intermédiaires. -/
def chemin (g depart : Bool) (milieu : List Bool) (arrivee : Bool) : Prop :=
  match milieu with
  | [] => garde g depart arrivee
  | x :: xs => garde g depart x ∧ chemin g x xs arrivee

private theorem garde_trans (g u v w : Bool) :
    garde g u v → garde g v w → garde g u w := by
  unfold garde
  cases g <;> cases u <;> cases v <;> cases w <;> decide

private theorem raccourcir (g u v : Bool) (milieu : List Bool) :
    chemin g u milieu v → garde g u v := by
  induction milieu generalizing u with
  | nil => exact fun h => h
  | cons x xs ih =>
    intro h
    exact garde_trans g u x v h.1 (ih x h.2)

private theorem allonger (g u v : Bool) (m : Nat) (h : garde g u v) :
    chemin g u (List.replicate m u) v := by
  induction m with
  | zero => exact h
  | succ m ih =>
    have boucle : garde g u u := by
      unfold garde
      cases g <;> cases u <;> decide
    exact ⟨boucle, ih⟩

private theorem longueur_temoin (m : Nat) (v : Bool) :
    (List.replicate m v).length = m := by
  induction m with
  | zero => rfl
  | succ m ih => exact congrArg Nat.succ ih

/-- Les deux listes donnent les valeurs privées a et b dans l'ordre du cycle.
    Leurs deux premiers sites sont attachés à u et v. Le cycle a m+2 sites. -/
def blocAnneau (m : Nat) (g u v : Bool) (a b : List Bool) : Prop :=
  b = a ∧ ∃ suite : List Bool, a = u :: v :: suite ∧ suite.length = m ∧
    garde g u v ∧ chemin g v suite u

/-- Les deux clauses gardées codent l'égalité des ports lorsque g est faux. -/
theorem deux_clauses_iff (g u v : Bool) :
    (garde g u v ∧ garde g v u) ↔ (g = true ∨ u = v) := by
  unfold garde
  cases g <;> cases u <;> cases v <;> decide

/-- Projection existentielle de l'anneau pour toute longueur m+2. -/
theorem projection_anneau (m : Nat) (g u v : Bool) :
    (∃ a b, blocAnneau m g u v a b) ↔ (g = true ∨ u = v) := by
  constructor
  · rintro ⟨a, b, _, suite, _, _, aller, retour⟩
    exact (deux_clauses_iff g u v).mp ⟨aller, raccourcir g v u suite retour⟩
  · intro h
    obtain ⟨aller, retour⟩ := (deux_clauses_iff g u v).mpr h
    let suite := List.replicate m v
    let valeurs := u :: v :: suite
    exact ⟨valeurs, valeurs, rfl, suite, rfl, longueur_temoin m v,
      aller, allonger g v u m retour⟩

/-- L'anneau peut être remplacé dans tout contexte sur les variables extérieures,
    en gardant fixée chacune de leurs affectations. -/
theorem substitution_anneau {Exterieur : Type} (m : Nat)
    (g u v : Exterieur → Bool) (contexte : Exterieur → Prop) (e : Exterieur) :
    (∃ a b, contexte e ∧ blocAnneau m (g e) (u e) (v e) a b) ↔
      contexte e ∧ (g e = true ∨ u e = v e) := by
  calc
    _ ↔ (∃ a, contexte e ∧ ∃ b, blocAnneau m (g e) (u e) (v e) a b) := by
      constructor
      · rintro ⟨a, b, hc, hb⟩
        exact ⟨a, hc, b, hb⟩
      · rintro ⟨a, hc, b, hb⟩
        exact ⟨a, b, hc, hb⟩
    _ ↔ _ := substitution_contextuelle (fun x => (g x, u x, v x)) contexte
      (fun (g, u, v) a => ∃ b, blocAnneau m g u v a b)
      (fun (g, u, v) => g = true ∨ u = v)
      (fun (g, u, v) => projection_anneau m g u v) e

end Interface36

#print axioms Interface36.substitution_contextuelle
#print axioms Interface36.deux_clauses_iff
#print axioms Interface36.projection_anneau
#print axioms Interface36.substitution_anneau
