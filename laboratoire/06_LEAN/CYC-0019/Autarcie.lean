namespace AutarciePrivee

variable {V : Type}

/-- Une valeur satisfait le littéral quand elle est égale au signe demandé. -/
structure Litteral (V : Type) where
  nom : V
  signe : Bool

abbrev Clause (V : Type) := List (Litteral V)
abbrev Formule (V : Type) := List (Clause V)
abbrev Valeurs (V : Type) := V → Bool

def Satisfait (s : Valeurs V) (c : Clause V) : Prop :=
  ∃ l ∈ c, s l.nom = l.signe

def Modele (s : Valeurs V) (f : Formule V) : Prop :=
  ∀ c ∈ f, Satisfait s c

def touche (d : V → Bool) (c : Clause V) : Bool :=
  c.any (fun l => d l.nom)

def residu (d : V → Bool) (f : Formule V) : Formule V :=
  f.filter (fun c => !(touche d c))

/-- Un même témoin fournit un littéral vrai du domaine dans chaque clause touchée. -/
def Certificat (d : V → Bool) (a : Valeurs V) (f : Formule V) : Prop :=
  ∀ c ∈ f, touche d c = true → ∃ l ∈ c, d l.nom = true ∧ a l.nom = l.signe

def ecraser (d : V → Bool) (a s : Valeurs V) : Valeurs V :=
  fun v => if d v then a v else s v

private theorem hors_domaine {d : V → Bool} {c : Clause V} {l : Litteral V}
    (hc : touche d c = false) (hl : l ∈ c) : d l.nom = false := by
  cases hd : d l.nom with
  | false => rfl
  | true =>
    have h : touche d c = true := List.any_eq_true.mpr ⟨l, hl, hd⟩
    exact Bool.noConfusion (hc.symm.trans h)

private theorem mem_residu {d : V → Bool} {c : Clause V} {f : Formule V} :
    c ∈ residu d f ↔ c ∈ f ∧ touche d c = false := by
  simp [residu]

/-- Réappliquer le témoin à un modèle du résidu construit un modèle de la formule. -/
theorem modele_ecrase {d : V → Bool} {a s : Valeurs V} {f : Formule V}
    (ha : Certificat d a f) (hs : Modele s (residu d f)) :
    Modele (ecraser d a s) f := by
  intro c hc
  cases ht : touche d c with
  | false =>
    obtain ⟨l, hl, hv⟩ := hs c (mem_residu.mpr ⟨hc, ht⟩)
    exact ⟨l, hl, by simpa [ecraser, hors_domaine ht hl] using hv⟩
  | true =>
    obtain ⟨l, hl, hd, hv⟩ := ha c hc ht
    exact ⟨l, hl, by simpa [ecraser, hd] using hv⟩

/-- Pour chaque affectation fixée hors de D, l'existence d'un prolongement
    à la formule complète équivaut à la satisfaction du résidu. -/
theorem fibre_privee {d : V → Bool} {a : Valeurs V} {f : Formule V}
    (ha : Certificat d a f) (s : Valeurs V) :
    (∃ u, (∀ v, d v = false → u v = s v) ∧ Modele u f) ↔
      Modele s (residu d f) := by
  constructor
  · rintro ⟨u, accord, hu⟩ c hc
    obtain ⟨hcf, ht⟩ := mem_residu.mp hc
    obtain ⟨l, hl, hv⟩ := hu c hcf
    exact ⟨l, hl, (accord l.nom (hors_domaine ht hl)).symm.trans hv⟩
  · intro hs
    refine ⟨ecraser d a s, ?_, modele_ecrase ha hs⟩
    intro v hv
    simp [ecraser, hv]

/-- Le bord brut B peut comporter des noms devenus inactifs. -/
def Prolonge (bord : V → Prop) (b : Valeurs V) (f : Formule V) : Prop :=
  ∃ s, (∀ v, bord v → s v = b v) ∧ Modele s f

theorem projection_bord {d : V → Bool} {a : Valeurs V} {f : Formule V}
    (ha : Certificat d a f) (bord : V → Prop) (prive : ∀ v, bord v → d v = false)
    (b : Valeurs V) : Prolonge bord b f ↔ Prolonge bord b (residu d f) := by
  constructor
  · rintro ⟨s, hb, hs⟩
    exact ⟨s, hb, (fibre_privee ha s).mp ⟨s, fun _ _ => rfl, hs⟩⟩
  · rintro ⟨s, hb, hs⟩
    obtain ⟨u, accord, hu⟩ := (fibre_privee ha s).mpr hs
    exact ⟨u, fun v hv => (accord v (prive v hv)).trans (hb v hv), hu⟩

end AutarciePrivee

#print axioms AutarciePrivee.modele_ecrase
#print axioms AutarciePrivee.fibre_privee
#print axioms AutarciePrivee.projection_bord
