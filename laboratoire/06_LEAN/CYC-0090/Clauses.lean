/-
CYC-0090 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0090.md` contrôlées ici.
Les fonctions sont à valeurs entières, d'arguments booléens (un point de 𝔽₂ⁿ est
une suite de n booléens, `true` = 1). Les coefficients rationnels de la démonstration
sont chassés en multipliant par 2 ou par 4. Tous les énoncés finis sont prouvés par
`decide` (jamais l'évaluation native, qui ajouterait un axiome).

I.   Majorations (section 2) : (M1) identité de paire, écriture 𝒦₂, (M2) en largeur
     trois, (M3) et sa variante, (M4) en largeur trois.
II.  Contractions de la seconde preuve (théorème 4.1, propositions 5.2 et 6.1).
III. Phase cubique (lemme 1.6, k = 3) : δ₀ n'est égale à aucun polynôme de degré ≤ 2
     sur 𝔽₂³ ; (−1)^{δ₀} n'est ± (−1)^q pour aucun tel q, ni κ·(−1)^q pour κ entier.
IV.  Argument des rôles (théorème 3.3, étapes 2 à 4), sous la forme d'un énoncé
     abstrait : si, sur chacun des sept plans linéaires W de 𝔽₂³, les trois fonctions
     T_j restreintes à X × W forment 𝒦₁ ou 𝒦₂ (dans un ordre quelconque), alors l'une
     d'elles a pour tranche x = 0 la fonction ±½ (−1)^{δ₀(y)} ; combiné à III, cette
     tranche n'est pas une phase quadratique réelle.
V.   Faits finis de la proposition 3.1 : (F1) et le cas 1 (forme bilinéaire, puis
     phase quadratique sur 𝔽₂⁴ nulle sur Z et non nulle sur P).

NON formalisé : la définition du rang, l'ensemble des termes élémentaires, les lemmes
généraux de restriction et de contraction (1.2 à 1.5), la classification
(proposition 3.2), les certificats exhaustifs, la preuve par les supports.
-/

namespace Cyc90

/-! ## Objets de base -/

/-- Indicatrice du point 0 sur deux bits. -/
def d2 (a b : Bool) : Int := if a || b then 0 else 1
/-- Clause binaire C₂ = 1 − δ₀. -/
def C2 (a b : Bool) : Int := if a || b then 1 else 0
/-- v = 1 − 2d = (−1)^{δ₀} sur deux bits. -/
def v2 (a b : Bool) : Int := 1 - 2 * d2 a b

/-- Indicatrice du point 0 sur trois bits. -/
def d3 (a b c : Bool) : Int := if a || b || c then 0 else 1
/-- Clause ternaire C₃ = 1 − δ₀. -/
def C3 (a b c : Bool) : Int := if a || b || c then 1 else 0
/-- (−1)^{δ₀} sur trois bits. -/
def v3 (a b c : Bool) : Int := 1 - 2 * d3 a b c

/-- Phase (−1)^b d'un booléen. -/
def ph (b : Bool) : Int := if b then -1 else 1

/-- Somme sur une variable booléenne. -/
def sb (f : Bool → Int) : Int := f false + f true

/-! ## I. Majorations (section 2) -/

/-- (M1) multipliée par 2 : 2·C₂(x)C₂(y) = 1 − 2·d(x)d(y) + v(x)v(y) (16 points). -/
theorem paire : ∀ x1 x2 y1 y2 : Bool,
    2 * (C2 x1 x2 * C2 y1 y2) = 1 - 2 * (d2 x1 x2 * d2 y1 y2) + v2 x1 x2 * v2 y1 y2 := by
  decide

/-- Écriture 𝒦₂ multipliée par 2 : 2·C₂(x)C₂(y) = 2·d(x)d(y) + v(x) + v(y) (16 points). -/
theorem paire_K2 : ∀ x1 x2 y1 y2 : Bool,
    2 * (C2 x1 x2 * C2 y1 y2) = 2 * (d2 x1 x2 * d2 y1 y2) + v2 x1 x2 + v2 y1 y2 := by
  decide

/-- (M2) pour (j, k) = (3, 3), en entiers : C₃(x)C₃(y) = 1 − δ(x) − δ(y) + δ(x)δ(y)
(64 points). -/
theorem quatre_termes : ∀ x1 x2 x3 y1 y2 y3 : Bool,
    C3 x1 x2 x3 * C3 y1 y2 y3
      = 1 - d3 x1 x2 x3 - d3 y1 y2 y3 + d3 x1 x2 x3 * d3 y1 y2 y3 := by
  decide

/-- (M2) pour (j, k) = (2, 3) (32 points). -/
theorem quatre_termes_23 : ∀ x1 x2 y1 y2 y3 : Bool,
    C2 x1 x2 * C3 y1 y2 y3
      = 1 - d2 x1 x2 - d3 y1 y2 y3 + d2 x1 x2 * d3 y1 y2 y3 := by
  decide

/-- (M3) multipliée par 4 : 4·C₂(x)C₂(y)C₂(z)
= 1 + v(y)v(z) + v(x)v(z) + v(x)v(y) − 4·d(x)d(y)d(z) (64 points). -/
theorem cinq_termes : ∀ x1 x2 y1 y2 z1 z2 : Bool,
    4 * (C2 x1 x2 * C2 y1 y2 * C2 z1 z2)
      = 1 + v2 y1 y2 * v2 z1 z2 + v2 x1 x2 * v2 z1 z2 + v2 x1 x2 * v2 y1 y2
          - 4 * (d2 x1 x2 * d2 y1 y2 * d2 z1 z2) := by
  decide

/-- Variante de (M3), multipliée par 4 : 4·C₂^{⊗3} = 4·d⊗d⊗d
+ 1⊗1⊗v + 1⊗v⊗1 + v⊗1⊗1 + v⊗v⊗v (64 points). -/
theorem cinq_termes_variante : ∀ x1 x2 y1 y2 z1 z2 : Bool,
    4 * (C2 x1 x2 * C2 y1 y2 * C2 z1 z2)
      = 4 * (d2 x1 x2 * d2 y1 y2 * d2 z1 z2)
          + v2 z1 z2 + v2 y1 y2 + v2 x1 x2 + v2 x1 x2 * v2 y1 y2 * v2 z1 z2 := by
  decide

/-- (M4) : C₃^{⊗3} = Σ_S (−1)^{|S|} δ^{⊗S}, inclusion-exclusion à huit termes
(512 points). -/
theorem huit_termes : ∀ x1 x2 x3 y1 y2 y3 z1 z2 z3 : Bool,
    C3 x1 x2 x3 * C3 y1 y2 y3 * C3 z1 z2 z3
      = (1 - d3 x1 x2 x3) * (1 - d3 y1 y2 y3) * (1 - d3 z1 z2 z3) := by
  decide

/-! ## II. Contractions (théorème 4.1, propositions 5.2 et 6.1) -/

/-- Restriction de C₃ au plan x₃ = 0 : c'est C₂ (lemme 1.2 (c), instance). -/
theorem restriction_C3 : ∀ x1 x2 : Bool, C3 x1 x2 false = C2 x1 x2 := by decide

/-- Contraction sur deux variables (théorème 4.1, étape 1, voie de A) :
Σ_{y₂,y₃} C₃(x₁, x₂, 0)·C₃(y₁, y₂, y₃) = C₂(x₁, x₂)·(3 si y₁ = 0, 4 sinon). -/
theorem contraction_deux : ∀ x1 x2 y1 : Bool,
    sb (fun y2 => sb (fun y3 => C3 x1 x2 false * C3 y1 y2 y3))
      = C2 x1 x2 * (if y1 then 4 else 3) := by
  decide

/-- La même contraction à partir de C₂ ⊗ C₃ (théorème 4.1, étape 1). -/
theorem contraction_deux_C2 : ∀ x1 x2 y1 : Bool,
    sb (fun y2 => sb (fun y3 => C2 x1 x2 * C3 y1 y2 y3))
      = C2 x1 x2 * (if y1 then 4 else 3) := by
  decide

/-- Contraction sur une variable :
Σ_{y₃} C₃(x₁, x₂, 0)·C₃(y₁, y₂, y₃) = (1 − d(x₁, x₂))·(2 − d(y₁, y₂)). -/
theorem contraction_une : ∀ x1 x2 y1 y2 : Bool,
    sb (fun y3 => C3 x1 x2 false * C3 y1 y2 y3)
      = (1 - d2 x1 x2) * (2 - d2 y1 y2) := by
  decide

/-- Les huit points de 𝔽₂³ dans l'ordre a + 2b + 4c. -/
def points3 : List (Bool × Bool × Bool) :=
  [(false, false, false), (true, false, false), (false, true, false), (true, true, false),
   (false, false, true), (true, false, true), (false, true, true), (true, true, true)]

/-- Le vecteur Ψ = (0, 3, 3, 3, 0, 4, 4, 4) dans l'ordre x₁ + 2x₂ + 4y₁. -/
theorem psi_vecteur :
    points3.map (fun p => sb (fun y2 => sb (fun y3 => C2 p.1 p.2.1 * C3 p.2.2 y2 y3)))
      = [0, 3, 3, 3, 0, 4, 4, 4] := by
  decide

/-- Proposition 5.2 : sommer C₂^{⊗3} sur la seconde variable de chaque clause donne
φ^{⊗3} = (1, 2, 2, 4, 2, 4, 4, 8), dans l'ordre x₁ + 2y₁ + 4z₁. -/
theorem phi_cube :
    points3.map (fun p => sb (fun x2 => sb (fun y2 => sb (fun z2 =>
        C2 p.1 x2 * C2 p.2.1 y2 * C2 p.2.2 z2))))
      = [1, 2, 2, 4, 2, 4, 4, 8] := by
  decide

set_option maxRecDepth 100000 in
/-- Proposition 6.1 : restreindre C₃^{⊗3} à x₃ = y₃ = 0 puis sommer sur x₂, y₂, w₂,
w₃ donne Ψ₃ = (3, 6, 6, 12, 4, 8, 8, 16), dans l'ordre x₁ + 2y₁ + 4w₁. -/
theorem psi3_vecteur :
    points3.map (fun p => sb (fun x2 => sb (fun y2 => sb (fun w2 => sb (fun w3 =>
        C3 p.1 x2 false * C3 p.2.1 y2 false * C3 p.2.2 w2 w3)))))
      = [3, 6, 6, 12, 4, 8, 8, 16] := by
  decide

/-! ## III. Phase cubique (lemme 1.6, k = 3) -/

/-- Polynôme de degré ≤ 2 sur 𝔽₂³, de coefficients
(constante, x₁, x₂, x₃, x₁x₂, x₁x₃, x₂x₃) : 2⁷ = 128 polynômes. -/
def q3 (c0 c1 c2 c3 c12 c13 c23 x1 x2 x3 : Bool) : Bool :=
  xor c0 (xor (c1 && x1) (xor (c2 && x2) (xor (c3 && x3)
    (xor (c12 && x1 && x2) (xor (c13 && x1 && x3) (c23 && x2 && x3))))))

/-- δ₀ sur 𝔽₂³, à valeurs dans 𝔽₂. -/
def db3 (x1 x2 x3 : Bool) : Bool := !(x1 || x2 || x3)

/-- Aucun des 128 polynômes de degré ≤ 2 ne coïncide avec δ₀ sur les 8 points. -/
theorem delta_non_quadratique : ∀ c0 c1 c2 c3 c12 c13 c23 : Bool,
    ¬ (∀ x1 x2 x3 : Bool, q3 c0 c1 c2 c3 c12 c13 c23 x1 x2 x3 = db3 x1 x2 x3) := by
  decide

/-- Forme « phase » : (−1)^{δ₀} n'est ± (−1)^q pour aucun q de degré ≤ 2. -/
theorem phase_non_quadratique : ∀ s c0 c1 c2 c3 c12 c13 c23 : Bool,
    ¬ (∀ x1 x2 x3 : Bool, ph s * ph (q3 c0 c1 c2 c3 c12 c13 c23 x1 x2 x3) = v3 x1 x2 x3) := by
  decide

/-- Forme avec un scalaire entier quelconque : (−1)^{δ₀} ≠ κ·(−1)^q. -/
theorem phase_non_quadratique_scalaire (κ : Int) (c0 c1 c2 c3 c12 c13 c23 : Bool) :
    ¬ (∀ x1 x2 x3 : Bool, κ * ph (q3 c0 c1 c2 c3 c12 c13 c23 x1 x2 x3) = v3 x1 x2 x3) := by
  intro h
  have h0 := h false false false
  have hk : κ = 1 ∨ κ = -1 := by
    cases c0 <;> simp [q3, ph, v3, d3] at h0 <;> omega
  rcases hk with rfl | rfl
  · exact phase_non_quadratique false c0 c1 c2 c3 c12 c13 c23 h
  · exact phase_non_quadratique true c0 c1 c2 c3 c12 c13 c23 h

/-- Contraste en largeur deux : (−1)^{δ₀} = (−1)^{(1+a)(1+b)} est une phase quadratique. -/
theorem phase_quadratique_deux : ∀ a b : Bool,
    v2 a b = ph (xor true (xor a (xor b (a && b)))) := by
  decide

/-! ## IV. Argument des rôles (théorème 3.3, étapes 2 à 4) -/

/-- Un point de 𝔽₂³. -/
abbrev B3 := Bool × Bool × Bool

/-- Les six termes de 𝒦₁ (t = false) et 𝒦₂ (t = true), multipliés par 2, sur
V₂ × V₂ de variables (x₁, x₂; u₁, u₂). Rôles : 0 = ∓δ⊗δ, 1 = ½·1⊗1 ou ½·v⊗1,
2 = ½·v⊗v ou ½·1⊗v. -/
def terme (t : Bool) (r : Nat) (x1 x2 u1 u2 : Bool) : Int :=
  match t, r with
  | false, 0 => -2 * (d2 x1 x2 * d2 u1 u2)
  | false, 1 => 1
  | false, _ => v2 x1 x2 * v2 u1 u2
  | true, 0 => 2 * (d2 x1 x2 * d2 u1 u2)
  | true, 1 => v2 x1 x2
  | true, _ => v2 u1 u2

/-- Les six permutations de {0, 1, 2}. -/
def perm (p : Fin 6) (j : Fin 3) : Nat :=
  match p.val, j.val with
  | 0, k => k
  | 1, 0 => 0 | 1, 1 => 2 | 1, _ => 1
  | 2, 0 => 1 | 2, 1 => 0 | 2, _ => 2
  | 3, 0 => 1 | 3, 1 => 2 | 3, _ => 0
  | 4, 0 => 2 | 4, 1 => 0 | 4, _ => 1
  | _, 0 => 2 | _, 1 => 1 | _, _ => 0

/-- Configuration (type t, ordre p) : le terme d'indice j est le terme de rôle perm p j. -/
def role (t : Bool) (p : Fin 6) (j : Fin 3) (x1 x2 u1 u2 : Bool) : Int :=
  terme t (perm p j) x1 x2 u1 u2

/-- Contrôle de la table : chacune des 12 configurations est une écriture de 2·F. -/
theorem role_ecriture : ∀ (t : Bool) (p : Fin 6) (x1 x2 u1 u2 : Bool),
    role t p 0 x1 x2 u1 u2 + role t p 1 x1 x2 u1 u2 + role t p 2 x1 x2 u1 u2
      = 2 * (C2 x1 x2 * C2 u1 u2) := by
  decide

/-- Contrôle : `perm p` est injective (ce sont bien des permutations). -/
theorem perm_injective : ∀ (p : Fin 6) (i j : Fin 3), perm p i = perm p j → i = j := by
  decide

/-- Étapes 2 et 3, sous forme finie : les valeurs d'un terme aux deux points (0, 0)
et (x₀, 0), x₀ = (1, 0), déterminent ce terme parmi les six. Donc deux configurations
qui coïncident, indice par indice, en ces deux points coïncident partout. -/
theorem deux_points_determinent : ∀ (t t' : Bool) (p p' : Fin 6) (j : Fin 3),
    role t p j false false false false = role t' p' j false false false false →
    role t p j true false false false = role t' p' j true false false false →
    ∀ x1 x2 u1 u2 : Bool, role t p j x1 x2 u1 u2 = role t' p' j x1 x2 u1 u2 := by
  decide

/-- Étape 4, sous forme finie : dans toute configuration, un indice j a pour tranche
x = 0 la fonction ± (−1)^{δ₀(u)} (multipliée par 2). -/
theorem tranche_phase : ∀ (t : Bool) (p : Fin 6),
    ∃ j : Fin 3, ∃ s : Bool, ∀ u1 u2 : Bool,
      role t p j false false u1 u2 = ph s * v2 u1 u2 := by
  decide

/-- Une base de chacun des sept plans linéaires de 𝔽₂³ (noyaux de y₁, y₂, y₃, y₁+y₂,
y₁+y₃, y₂+y₃, y₁+y₂+y₃). -/
def base (w : Fin 7) : B3 × B3 :=
  match w.val with
  | 0 => ((false, true, false), (false, false, true))
  | 1 => ((true, false, false), (false, false, true))
  | 2 => ((true, false, false), (false, true, false))
  | 3 => ((true, true, false), (false, false, true))
  | 4 => ((true, false, true), (false, true, false))
  | 5 => ((false, true, true), (true, false, false))
  | _ => ((true, true, false), (false, true, true))

/-- L'identification φ_W : V₂ → W, u ↦ u₁·a ⊕ u₂·b. -/
def phi (w : Fin 7) (u1 u2 : Bool) : B3 :=
  let a := (base w).1
  let b := (base w).2
  (xor (u1 && a.1) (u2 && b.1),
   xor (u1 && a.2.1) (u2 && b.2.1),
   xor (u1 && a.2.2) (u2 && b.2.2))

/-- φ_W est linéaire : elle envoie 0 sur 0. -/
theorem phi_zero : ∀ w : Fin 7, phi w false false = (false, false, false) := by decide

/-- Les sept plans couvrent 𝔽₂³. -/
theorem couverture : ∀ y1 y2 y3 : Bool, ∃ w : Fin 7, ∃ u1 u2 : Bool,
    phi w u1 u2 = (y1, y2, y3) := by
  decide

/-- φ_W est injective, donc φ_W(u) = 0 si et seulement si u = 0 : (−1)^{δ₀} sur 𝔽₂³
lu par φ_W est (−1)^{δ₀} sur V₂. -/
theorem v3_phi : ∀ (w : Fin 7) (u1 u2 : Bool),
    v3 (phi w u1 u2).1 (phi w u1 u2).2.1 (phi w u1 u2).2.2 = v2 u1 u2 := by
  decide

/-- Contrôle : chaque φ_W est injective (W est bien un plan). -/
theorem phi_injective : ∀ (w : Fin 7) (u1 u2 u1' u2' : Bool),
    phi w u1 u2 = phi w u1' u2' → u1 = u1' ∧ u2 = u2' := by
  decide

/-- Hypothèse « chaque copie est 𝒦₁ ou 𝒦₂ » (étape 1, conséquence de la
proposition 3.2) pour trois fonctions T₀, T₁, T₂ sur V₂ × 𝔽₂³ (valeurs multipliées
par 2) : sur chaque plan W, lu par φ_W, la famille (T_j) est une configuration. -/
def ChaqueCopie (T : Fin 3 → Bool → Bool → B3 → Int) : Prop :=
  ∀ w : Fin 7, ∃ t : Bool, ∃ p : Fin 6,
    ∀ (j : Fin 3) (x1 x2 u1 u2 : Bool), T j x1 x2 (phi w u1 u2) = role t p j x1 x2 u1 u2

/-- Théorème 3.3, étapes 2 à 4 (k = 3), sous l'hypothèse de l'étape 1 : l'un des T_j a
pour tranche y ↦ T_j(0, y) la fonction ± (−1)^{δ₀(y)} (multipliée par 2) sur tout 𝔽₂³. -/
theorem roles (T : Fin 3 → Bool → Bool → B3 → Int) (H : ChaqueCopie T) :
    ∃ j : Fin 3, ∃ s : Bool, ∀ y1 y2 y3 : Bool,
      T j false false (y1, y2, y3) = ph s * v3 y1 y2 y3 := by
  obtain ⟨t, p, h0⟩ := H 0
  obtain ⟨j, s, hs⟩ := tranche_phase t p
  refine ⟨j, s, ?_⟩
  intro y1 y2 y3
  obtain ⟨w, u1, u2, hw⟩ := couverture y1 y2 y3
  obtain ⟨t', p', hw'⟩ := H w
  have e0 : role t' p' j false false false false = role t p j false false false false := by
    rw [← hw' j false false false false, ← h0 j false false false false,
      phi_zero w, phi_zero 0]
  have e1 : role t' p' j true false false false = role t p j true false false false := by
    rw [← hw' j true false false false, ← h0 j true false false false,
      phi_zero w, phi_zero 0]
  have e := deux_points_determinent t' t p' p j e0 e1 false false u1 u2
  have hv := v3_phi w u1 u2
  rw [hw] at hv
  rw [← hw, hw' j false false u1 u2, e, hs u1 u2]
  simp only at hv
  rw [hv]

/-- Théorème 3.3, conclusion réelle (k = 3) : sous l'hypothèse de l'étape 1, l'une des
tranches y ↦ T_j(0, y) n'est κ·(−1)^{q(y)} pour aucun entier κ et aucun q de degré ≤ 2.
(Les valeurs étant multipliées par 2, un scalaire réel κ/2 se ramène à κ entier par
évaluation en un point ; les scalaires complexes et la phase i^ℓ ne sont pas traités.) -/
theorem roles_cubique (T : Fin 3 → Bool → Bool → B3 → Int) (H : ChaqueCopie T) :
    ∃ j : Fin 3, ∀ (κ : Int) (c0 c1 c2 c3 c12 c13 c23 : Bool),
      ¬ (∀ y1 y2 y3 : Bool,
        T j false false (y1, y2, y3) = κ * ph (q3 c0 c1 c2 c3 c12 c13 c23 y1 y2 y3)) := by
  obtain ⟨j, s, hs⟩ := roles T H
  refine ⟨j, ?_⟩
  intro κ c0 c1 c2 c3 c12 c13 c23 h
  -- ph s · v3 = κ · ph q, donc v3 = (ph s · κ) · ph q, puisque ph s · ph s = 1.
  apply phase_non_quadratique_scalaire (ph s * κ) c0 c1 c2 c3 c12 c13 c23
  intro y1 y2 y3
  have h1 := h y1 y2 y3
  rw [hs y1 y2 y3] at h1
  have hss : ph s * ph s = 1 := by cases s <;> decide
  calc ph s * κ * ph (q3 c0 c1 c2 c3 c12 c13 c23 y1 y2 y3)
      = ph s * (κ * ph (q3 c0 c1 c2 c3 c12 c13 c23 y1 y2 y3)) := by rw [Int.mul_assoc]
    _ = ph s * (ph s * v3 y1 y2 y3) := by rw [h1]
    _ = (ph s * ph s) * v3 y1 y2 y3 := by rw [Int.mul_assoc]
    _ = v3 y1 y2 y3 := by rw [hss, Int.one_mul]

/-- Exemple : les trois fonctions de l'identité (M1) prolongée à V₂ × 𝔽₂³, soit
−2·d(x)δ₀(y), 1 et v(x)(−1)^{δ₀(y)}, multipliées par 2. -/
def Tex (j : Fin 3) (x1 x2 : Bool) (y : B3) : Int :=
  match j.val with
  | 0 => -2 * (d2 x1 x2 * d3 y.1 y.2.1 y.2.2)
  | 1 => 1
  | _ => v2 x1 x2 * v3 y.1 y.2.1 y.2.2

/-- Non-vacuité : l'hypothèse `ChaqueCopie` est satisfaite par `Tex`. Elle n'est donc pas
contradictoire à elle seule ; la contradiction du théorème 3.3 vient de l'élémentarité
de la tranche (lemme 1.6, partie III). -/
theorem exemple_non_vide : ChaqueCopie Tex := by
  unfold ChaqueCopie
  decide

/-! ## V. Faits finis de la proposition 3.1 (R(2, 2) ≥ 3) -/

/-- Z = (V₂ × 0) ∪ (0 × V₂) sur V₂ × V₂ : les points où F = 0. -/
def dansZ (x1 x2 y1 y2 : Bool) : Bool := !(x1 || x2) || !(y1 || y2)

/-- Produit scalaire sur 𝔽₂⁴. -/
def scal (a1 a2 b1 b2 x1 x2 y1 y2 : Bool) : Bool :=
  xor (a1 && x1) (xor (a2 && x2) (xor (b1 && y1) (b2 && y2)))

/-- Nombre de points de Z sur l'hyperplan affine {α·x + β·y = c}. -/
def compteZH (a1 a2 b1 b2 c : Bool) : Nat :=
  [false, true].foldl (fun n x1 => [false, true].foldl (fun n x2 =>
    [false, true].foldl (fun n y1 => [false, true].foldl (fun n y2 =>
      n + (if dansZ x1 x2 y1 y2 && (scal a1 a2 b1 b2 x1 x2 y1 y2 == c) then 1 else 0))
      n) n) n) 0

/-- (F1) : tout hyperplan affine de V₂ × V₂ rencontre Z en au plus 5 points
(30 hyperplans). -/
theorem F1 : ∀ a1 a2 b1 b2 c : Bool, (a1 || a2 || b1 || b2) = true →
    compteZH a1 a2 b1 b2 c ≤ 5 := by
  decide

/-- Contrôle : Z a 7 points (hyperplan nul, c = 0). -/
theorem Z_sept : compteZH false false false false false = 7 := by decide

/-- Proposition 3.1, cas 1, fin : aucune matrice B de 𝔽₂^{2×2} ne vérifie xᵀBy = 1
pour tous x, y non nuls. -/
theorem bilineaire : ∀ b11 b12 b21 b22 : Bool,
    ¬ (∀ x1 x2 y1 y2 : Bool, (x1 || x2) = true → (y1 || y2) = true →
      xor (b11 && x1 && y1) (xor (b12 && x1 && y2) (xor (b21 && x2 && y1) (b22 && x2 && y2)))
        = true) := by
  decide

/-- Polynôme de degré ≤ 2 sur 𝔽₂⁴ (11 coefficients : constante, 4 linéaires,
6 produits). -/
def q4 (c0 a1 a2 a3 a4 b12 b13 b14 b23 b24 b34 x1 x2 x3 x4 : Bool) : Bool :=
  xor c0 (xor (a1 && x1) (xor (a2 && x2) (xor (a3 && x3) (xor (a4 && x4)
    (xor (b12 && x1 && x2) (xor (b13 && x1 && x3) (xor (b14 && x1 && x4)
      (xor (b23 && x2 && x3) (xor (b24 && x2 && x4) (b34 && x3 && x4))))))))))

set_option maxRecDepth 100000 in
/-- Proposition 3.1, cas 1, sous forme exhaustive : aucun des 2¹¹ polynômes de degré
≤ 2 sur 𝔽₂⁴ ne s'annule sur Z en valant 1 sur P (variables (x₁, x₂, y₁, y₂)). -/
theorem cas1_exhaustif : ∀ c0 a1 a2 a3 a4 b12 b13 b14 b23 b24 b34 : Bool,
    ¬ (∀ x1 x2 y1 y2 : Bool,
      q4 c0 a1 a2 a3 a4 b12 b13 b14 b23 b24 b34 x1 x2 y1 y2 = !(dansZ x1 x2 y1 y2)) := by
  decide

end Cyc90

#print axioms Cyc90.paire
#print axioms Cyc90.paire_K2
#print axioms Cyc90.quatre_termes
#print axioms Cyc90.quatre_termes_23
#print axioms Cyc90.cinq_termes
#print axioms Cyc90.cinq_termes_variante
#print axioms Cyc90.huit_termes
#print axioms Cyc90.restriction_C3
#print axioms Cyc90.contraction_deux
#print axioms Cyc90.contraction_deux_C2
#print axioms Cyc90.contraction_une
#print axioms Cyc90.psi_vecteur
#print axioms Cyc90.phi_cube
#print axioms Cyc90.psi3_vecteur
#print axioms Cyc90.delta_non_quadratique
#print axioms Cyc90.phase_non_quadratique
#print axioms Cyc90.phase_non_quadratique_scalaire
#print axioms Cyc90.phase_quadratique_deux
#print axioms Cyc90.role_ecriture
#print axioms Cyc90.perm_injective
#print axioms Cyc90.deux_points_determinent
#print axioms Cyc90.tranche_phase
#print axioms Cyc90.phi_zero
#print axioms Cyc90.couverture
#print axioms Cyc90.v3_phi
#print axioms Cyc90.phi_injective
#print axioms Cyc90.roles
#print axioms Cyc90.roles_cubique
#print axioms Cyc90.exemple_non_vide
#print axioms Cyc90.F1
#print axioms Cyc90.Z_sept
#print axioms Cyc90.bilineaire
#print axioms Cyc90.cas1_exhaustif
