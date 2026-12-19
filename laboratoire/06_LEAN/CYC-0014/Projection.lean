namespace TroisPorts

abbrev Ports := Bool × Bool × Bool

/-- Le bord b est fixé. Les valeurs s restent disponibles dans le résidu R,
    tandis que les valeurs privées i interviennent uniquement dans le groupe G. -/
theorem substitution {B S I : Type} (ports : B → S → Ports) (R : B → S → Prop)
    (G : Ports → I → Prop) (Q : Ports → Prop)
    (table : ∀ t, (∃ i, G t i) ↔ Q t) (b : B) :
    (∃ s i, R b s ∧ G (ports b s) i) ↔ ∃ s, R b s ∧ Q (ports b s) := by
  constructor
  · rintro ⟨s, i, hr, hg⟩
    exact ⟨s, hr, (table _).mp ⟨i, hg⟩⟩
  · rintro ⟨s, hr, hq⟩
    obtain ⟨i, hg⟩ := (table _).mpr hq
    exact ⟨s, i, hr, hg⟩

/-- Les deux interfaces peuvent lire des coordonnées communes de (b,s). -/
theorem deux_groupes {B S I J : Type} (t u : B → S → Ports) (R : B → S → Prop)
    (G : Ports → I → Prop) (H : Ports → J → Prop) (Q U : Ports → Prop)
    (tg : ∀ p, (∃ i, G p i) ↔ Q p) (th : ∀ p, (∃ j, H p j) ↔ U p) (b : B) :
    (∃ s i j, R b s ∧ G (t b s) i ∧ H (u b s) j) ↔
      ∃ s, R b s ∧ Q (t b s) ∧ U (u b s) := by
  constructor
  · rintro ⟨s, i, j, hr, hg, hh⟩
    exact ⟨s, hr, (tg _).mp ⟨i, hg⟩, (th _).mp ⟨j, hh⟩⟩
  · rintro ⟨s, hr, hq, hu⟩
    obtain ⟨i, hg⟩ := (tg _).mpr hq
    obtain ⟨j, hh⟩ := (th _).mpr hu
    exact ⟨s, i, j, hr, hg, hh⟩

/-- Évaluation de la clause à trois littéraux qui exclut le mot (i,j,k). -/
def exclure (a b c i j k : Bool) : Bool := (a != i) || (b != j) || (c != k)

theorem quatre_clauses (q a b c : Bool) :
    (exclure a b c false false (!q) && exclure a b c false true q &&
     exclure a b c true false q && exclure a b c true true (!q)) = true ↔
      (a ^^ b ^^ c) = q := by
  cases q <;> cases a <;> cases b <;> cases c <;> decide

/-- Évaluation des neuf clauses du montage OU, ET puis OU ET NON ET. -/
def etage (a b c ou et : Bool) : Bool :=
  (!a || ou) && (!b || ou) && (a || b || !ou) &&
  (a || !et) && (b || !et) && (!a || !b || et) &&
  (ou || !c) && (!et || !c) && (!ou || et || c)

theorem projection_ou_et (a b c : Bool) :
    (∃ ou et, etage a b c ou et = true) ↔ (a ^^ b ^^ c) = false := by
  cases a <;> cases b <;> cases c <;> decide

def garde (h k l : Bool) : Bool := (h || k || l) && (!h || !k || l)

theorem bits_opposes (h l : Bool) : garde h (!h) l = true := by
  cases h <;> cases l <;> decide

/-- Une seule paire convient à tous les littéraux d'une même affectation. -/
theorem projection_garde {A : Type} (R : Prop) (l : A → Bool) :
    (∃ h k, R ∧ ∀ a, garde h k (l a) = true) ↔ R := by
  constructor
  · rintro ⟨_, _, hr, _⟩
    exact hr
  · exact fun hr => ⟨false, true, hr, fun a => bits_opposes false (l a)⟩

end TroisPorts

#print axioms TroisPorts.substitution
#print axioms TroisPorts.deux_groupes
#print axioms TroisPorts.quatre_clauses
#print axioms TroisPorts.projection_ou_et
#print axioms TroisPorts.bits_opposes
#print axioms TroisPorts.projection_garde
