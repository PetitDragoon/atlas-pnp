namespace Separation38

variable {V I P : Type}

/-- Une occurrence est représentée par sa liste de noms privés, dans l'ordre.
    Le premier est relié dans les deux sens à chaque autre nom distinct. -/
def Etoile (noms : List V) (x y : V) : Prop :=
  x ≠ y ∧ ∃ r suite, noms = r :: suite ∧
    ((x = r ∧ y ∈ suite) ∨ (y = r ∧ x ∈ suite))

private theorem extremites {noms : List V} {x y : V} (h : Etoile noms x y) :
    x ∈ noms ∧ y ∈ noms := by
  obtain ⟨_, r, suite, rfl, sens⟩ := h
  rcases sens with ⟨rfl, hy⟩ | ⟨rfl, hx⟩
  · exact ⟨.head _, .tail _ hy⟩
  · exact ⟨.tail _ hx, .head _⟩

def Arete (noms : I → List V) (x y : V) : Prop :=
  ∃ i, Etoile (noms i) x y

def AreteBloc (noms : I → List V) (choisi : I → Prop) (x y : V) : Prop :=
  ∃ i, choisi i ∧ Etoile (noms i) x y

inductive Chemin (R : V → V → Prop) (a : V) : V → Prop where
  | nul : Chemin R a a
  | pas {u v : V} : Chemin R a u → R u v → Chemin R a v

/-- Aucune occurrence du contexte ne touche un privé du bloc.
    Tous les noms privés d'une occurrence choisie sont dans le bloc. -/
def Separe (noms : I → List V) (choisi : I → Prop) (interne : V → Prop) : Prop :=
  ∀ i x, x ∈ noms i → (choisi i ↔ interne x)

/-- Chaque pas d'un chemin parti dans le bloc provient d'une occurrence choisie. -/
theorem chemin_dans_bloc {noms : I → List V} {choisi : I → Prop} {interne : V → Prop}
    (separation : Separe noms choisi interne) {a b : V} (depart : interne a)
    (trajet : Chemin (Arete noms) a b) :
    Chemin (AreteBloc noms choisi) a b ∧ interne b := by
  induction trajet with
  | nul => exact ⟨.nul, depart⟩
  | pas _ arete precedent =>
    obtain ⟨i, etoile⟩ := arete
    obtain ⟨hx, hy⟩ := extremites etoile
    have hi := (separation i _ hx).mpr precedent.2
    exact ⟨.pas precedent.1 ⟨i, hi, etoile⟩, (separation i _ hy).mp hi⟩

/-- Ajouter les occurrences extérieures préserve tous les sommets accessibles
    depuis un privé du bloc, même si le bloc lui-même a plusieurs composantes. -/
theorem composante_preservee {noms : I → List V} {choisi : I → Prop} {interne : V → Prop}
    (separation : Separe noms choisi interne) {a b : V} (depart : interne a) :
    Chemin (Arete noms) a b ↔ Chemin (AreteBloc noms choisi) a b := by
  constructor
  · exact fun h => (chemin_dans_bloc separation depart h).1
  · intro h
    induction h with
    | nul => exact .nul
    | pas _ arete precedent =>
      obtain ⟨i, _, etoile⟩ := arete
      exact .pas precedent ⟨i, etoile⟩

def Incident (noms : I → List V) (sommets : V → Prop) (i : I) : Prop :=
  ∃ x, x ∈ noms i ∧ sommets x

def Bord (indices : I → Prop) (publicDans : I → P → Prop) (p : P) : Prop :=
  ∃ i, indices i ∧ publicDans i p

/-- Une composante privée connexe, séparée, dont chaque occurrence touche un
    privé, restitue exactement le domaine, les indices d'occurrence et le bord. -/
theorem recuperation_bloc {noms : I → List V} {choisi : I → Prop} {interne : V → Prop}
    (separation : Separe noms choisi interne) {a : V} (depart : interne a)
    (connexe : ∀ x, interne x → Chemin (AreteBloc noms choisi) a x)
    (temoin : ∀ i, choisi i → ∃ x, x ∈ noms i) (publicDans : I → P → Prop) :
    let composante := Chemin (Arete noms) a
    (∀ x, composante x ↔ interne x) ∧
    (∀ i, Incident noms composante i ↔ choisi i) ∧
    (∀ p, Bord (Incident noms composante) publicDans p ↔ Bord choisi publicDans p) := by
  intro composante
  have domaine (x : V) : composante x ↔ interne x :=
    ⟨fun h => (chemin_dans_bloc separation depart h).2,
     fun h => (composante_preservee separation depart).mpr (connexe x h)⟩
  have indices (i : I) : Incident noms composante i ↔ choisi i := by
    constructor
    · rintro ⟨x, hx, atteint⟩
      exact (separation i x hx).mpr ((domaine x).mp atteint)
    · intro hi
      obtain ⟨x, hx⟩ := temoin i hi
      exact ⟨x, hx, (domaine x).mpr ((separation i x hx).mp hi)⟩
  refine ⟨domaine, indices, fun p => ?_⟩
  constructor
  · rintro ⟨i, hi, hp⟩
    exact ⟨i, (indices i).mp hi, hp⟩
  · rintro ⟨i, hi, hp⟩
    exact ⟨i, (indices i).mpr hi, hp⟩

end Separation38

#print axioms Separation38.chemin_dans_bloc
#print axioms Separation38.composante_preservee
#print axioms Separation38.recuperation_bloc
