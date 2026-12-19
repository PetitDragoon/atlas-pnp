/-
CYC-0096 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0096.md` contrôlées ici. Les polynômes sont
des objets formels : un monôme est un vecteur d'exposants, un polynôme une liste de termes,
le coefficient d'un monôme est la somme des coefficients des termes qui le portent, le
produit est le développement terme à terme. L'identité Σ g_J f_J = 1 est prouvée coefficient
par coefficient, pour tout monôme, et jamais par évaluation : sur 𝔽₂ (= Fin 2), x² et x
sont deux monômes distincts. Les contrôles finis passent par `decide` ; jamais d'évaluation
native.

I.   Polynômes formels, équations f_J = Q_{1,J} + Q_{2,J} − T_J tirées de la définition de
     l'énoncé, structure `Certificat` (somme = 1, degré des produits ≤ D, degré D atteint).
II.  Certificats de base (§4) : W en degré 9 sur ℤ (bloc du §4.2) ; W en degré 6 sur 𝔽₂
     (bloc du §4.4) ; le bloc de degré 9 réduit modulo 2, de degré 6 ; I₃ en degré 4 sur 𝔽₂
     (bloc du §4.4) ; I₃ en degré 6 sur ℤ par le développement de det(I + F) (§4.1).
III. Obstruction de niveau 1 (proposition 2.1, première preuve), sur tout anneau commutatif
     où 2 ≠ 0 ; instances ℤ, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ ; solution explicite en caractéristique 2.
IV.  Lemme 6.1 (d) : rang [[X, Y], [Z, 0]] ≥ rang Y + rang Z, sur tout anneau commutatif,
     le rang « ≥ k » étant écrit « il existe P, Q avec P M Q = I_k ».
Les certificats des autres témoins (W complété, S, ⟨3⟩, W₄) sont dans `Temoins.lean`, qui
reprend à l'identique les sections 1 à 3 de ce fichier.

NON formalisé : la graduation (lemme 1.2) et l'identification des coefficients qui mènent
d'un certificat de degré ≤ 3d − 1 aux hypothèses de III ; le témoin dual « moitié-moitié » ;
le lemme de transport 3.1 en général ; le lemme de la quadrique 4.3 ; le cas A (§5) ; les
faisceaux 2 × 2 × 2 (lemme 6.2) et le lemme de contraction (§7) ; la fin de la preuve (§8) ;
l'équivalence entre « P M Q = I_k » et « rang ≥ k » sur un corps ; le passage d'un
certificat sur ℤ à un certificat sur un corps quelconque (image par ℤ → F).
-/
namespace Cyc96

/-! ## 1. Polynômes formels

Un monôme est un vecteur d'exposants (`List Nat`), un polynôme une liste de termes
(coefficient, monôme). Le coefficient d'un monôme `m` dans `p` est la somme des
coefficients des termes de `p` dont le monôme est égal à `m`. Le produit est le
développement terme à terme (produit de Cauchy de l'algèbre du monoïde). Aucune
évaluation en un point n'intervient. -/

abbrev Mono := List Nat
abbrev Poly (α : Type) := List (α × Mono)

/-- Produit de deux monômes : somme des vecteurs d'exposants. -/
def mmul : Mono → Mono → Mono
  | [], b => b
  | a, [] => a
  | x :: a, y :: b => (x + y) :: mmul a b

/-- Degré total d'un monôme. -/
def deg (m : Mono) : Nat := m.foldr (· + ·) 0

/-- Le monôme 1 en `nv` variables. -/
def un (nv : Nat) : Mono := List.replicate nv 0

section Generique
set_option linter.unusedSectionVars false
variable {α : Type} [Add α] [Mul α] [OfNat α 0] [OfNat α 1] [DecidableEq α]

/-- Coefficient du monôme `m` dans le polynôme formel `p`. -/
def coeff : Poly α → Mono → α
  | [], _ => 0
  | (c, m') :: p, m => (if m' = m then c else 0) + coeff p m

/-- Produit formel : développement de tous les produits de termes. -/
def pmul (p q : Poly α) : Poly α :=
  p.flatMap (fun t => q.map (fun u => (t.1 * u.1, mmul t.2 u.2)))

/-- Σ_J g_J · f_J, développée. -/
def somme (gs fs : List (Poly α)) : Poly α := (List.zipWith pmul gs fs).flatten

/-- Le polynôme constant 1, comme fonction des coefficients : δ_{m, 1}. -/
def delta (nv : Nat) (m : Mono) : α := if m = un nv then 1 else 0

theorem coeff_hors (hz : ∀ x : α, 0 + x = x) :
    ∀ (p : Poly α) (m : Mono), (∀ t ∈ p, t.2 ≠ m) → coeff p m = 0 := by
  intro p m
  induction p with
  | nil => intro _; rfl
  | cons t p ih =>
    intro h
    obtain ⟨c, m'⟩ := t
    have h1 : m' ≠ m := h (c, m') (by simp)
    have h2 : coeff p m = 0 := ih (fun u hu => h u (by simp [hu]))
    simp only [coeff, h1, if_false, h2]
    exact hz 0

theorem support (hz : ∀ x : α, 0 + x = x) (p : Poly α) (m : Mono) (h : coeff p m ≠ 0) :
    ∃ t ∈ p, t.2 = m := by
  apply Classical.byContradiction
  intro hn
  apply h
  apply coeff_hors hz
  intro t ht he
  exact hn ⟨t, ht, he⟩

/-- Contrôle booléen de l'identité « P = 1 » coefficient par coefficient. -/
def verifUn (nv : Nat) (P : Poly α) : Bool :=
  P.all (fun t => decide (coeff P t.2 = delta nv t.2)) && decide (coeff P (un nv) = 1)

theorem egal_un (hz : ∀ x : α, 0 + x = x) (nv : Nat) (P : Poly α)
    (h : verifUn nv P = true) : ∀ m, coeff P m = delta nv m := by
  intro m
  simp only [verifUn, Bool.and_eq_true, List.all_eq_true, decide_eq_true_eq] at h
  obtain ⟨hall, hun⟩ := h
  by_cases hm : ∃ t ∈ P, t.2 = m
  · obtain ⟨t, ht, rfl⟩ := hm
    exact hall t ht
  · have h0 : coeff P m = 0 := coeff_hors hz P m (fun t ht he => hm ⟨t, ht, he⟩)
    by_cases hu : m = un nv
    · subst hu; simp only [delta, if_true]; exact hun
    · rw [h0]; simp [delta, hu]

/-- Contrôle booléen : tout monôme de coefficient non nul est de degré ≤ D. -/
def verifDeg (D : Nat) (p : Poly α) : Bool :=
  p.all (fun t => decide (deg t.2 ≤ D) || decide (coeff p t.2 = 0))

theorem deg_borne (hz : ∀ x : α, 0 + x = x) (D : Nat) (p : Poly α)
    (h : verifDeg D p = true) : ∀ m, coeff p m ≠ 0 → deg m ≤ D := by
  intro m hm
  obtain ⟨t, ht, rfl⟩ := support hz p m hm
  simp only [verifDeg, List.all_eq_true, Bool.or_eq_true, decide_eq_true_eq] at h
  rcases h t ht with h1 | h1
  · exact h1
  · exact absurd h1 hm

/-- Un certificat du Nullstellensatz de degré exactement `D`, au sens de l'énoncé :
`gs` et `fs` sont rangés selon les multi-indices J ; Σ g_J f_J = 1 formellement ;
tout produit g_J f_J est de degré ≤ D ; l'un d'eux a un monôme de degré D. -/
structure Certificat (nv D : Nat) (fs gs : List (Poly α)) : Prop where
  longueur : gs.length = fs.length
  somme_un : ∀ m, coeff (somme gs fs) m = delta nv m
  degre : ∀ k, k < fs.length → ∀ m, coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0 → deg m ≤ D
  atteint : ∃ k, k < fs.length ∧ ∃ m, deg m = D ∧ coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0

def verifCert (nv D : Nat) (fs gs : List (Poly α)) : Bool :=
  (gs.length == fs.length) && verifUn nv (somme gs fs) &&
  (List.range fs.length).all (fun k => verifDeg D (pmul (gs.getD k []) (fs.getD k [])))

theorem certificat_de (hz : ∀ x : α, 0 + x = x) (nv D : Nat) (fs gs : List (Poly α))
    (h : verifCert nv D fs gs = true)
    (hat : ∃ k, k < fs.length ∧ ∃ m, deg m = D ∧ coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0) :
    Certificat nv D fs gs := by
  simp only [verifCert, Bool.and_eq_true, beq_iff_eq, List.all_eq_true, List.mem_range] at h
  obtain ⟨⟨hl, hu⟩, hd⟩ := h
  exact ⟨hl, egal_un hz nv _ hu, fun k hk => deg_borne hz D _ (hd k hk), hat⟩

/-- Contrôle booléen de l'égalité formelle de deux polynômes, coefficient par coefficient. -/
def verifEgal (p q : Poly α) : Bool :=
  (p ++ q).all (fun t => decide (coeff p t.2 = coeff q t.2))

theorem egal_formel (hz : ∀ x : α, 0 + x = x) (p q : Poly α)
    (h : verifEgal p q = true) : ∀ m, coeff p m = coeff q m := by
  intro m
  simp only [verifEgal, List.all_eq_true, decide_eq_true_eq] at h
  by_cases hm : ∃ t ∈ p ++ q, t.2 = m
  · obtain ⟨t, ht, rfl⟩ := hm
    exact h t ht
  · rw [coeff_hors hz p m (fun t ht he => hm ⟨t, List.mem_append_left q ht, he⟩),
        coeff_hors hz q m (fun t ht he => hm ⟨t, List.mem_append_right p ht, he⟩)]

end Generique

/-! ## 2. Les équations de décomposition en deux termes

Variables V^{(t)}_{a,i} (t, a comptés depuis 0, i ∈ {0, 1} pour les étiquettes 1, 2),
numérotées 2·(n₁ + ⋯ + n_t) + i·n_{t+1} + a. -/

def offset : List Nat → Nat → Nat
  | _, 0 => 0
  | [], _ + 1 => 0
  | n :: ns, t + 1 => 2 * n + offset ns t

def var (ns : List Nat) (t a i : Nat) : Nat := offset ns t + i * ns.getD t 0 + a

def nvars (ns : List Nat) : Nat := 2 * ns.foldr (· + ·) 0

/-- Le monôme produit des variables de la liste `vs` (avec répétitions). -/
def mono (nv : Nat) (vs : List Nat) : Mono := (List.range nv).map (fun k => vs.count k)

/-- Tous les monômes construits ont exactement `nv` exposants, comme le monôme 1. -/
theorem mono_length (nv : Nat) (vs : List Nat) : (mono nv vs).length = nv := by
  simp [mono]

theorem un_length (nv : Nat) : (un nv).length = nv := by simp [un]

/-- Les multi-indices J, dans l'ordre lexicographique. -/
def multi : List Nat → List (List Nat)
  | [] => [[]]
  | n :: ns => (List.range n).flatMap (fun a => (multi ns).map (a :: ·))

/-- Q_{i,J} = Π_t V^{(t)}_{J_t, i}. -/
def Qm (ns : List Nat) (i : Nat) (J : List Nat) : Mono :=
  mono (nvars ns) ((List.range J.length).map (fun t => var ns t (J.getD t 0) i))

section Equations
set_option linter.unusedSectionVars false
variable {α : Type} [Add α] [Mul α] [OfNat α 0] [OfNat α 1] [DecidableEq α]

/-- f_J = Q_{1,J} + Q_{2,J} − T_J, la constante étant portée par `ι`. -/
def eqn (ι : Int → α) (ns : List Nat) (T : List Nat → Int) (J : List Nat) : Poly α :=
  [(ι 1, Qm ns 0 J), (ι 1, Qm ns 1 J), (ι (-(T J)), un (nvars ns))]

def eqns (ι : Int → α) (ns : List Nat) (T : List Nat → Int) : List (Poly α) :=
  (multi ns).map (eqn ι ns T)

/-- Un multiplicateur écrit comme liste de (coefficient entier, variables). -/
def poly (ι : Int → α) (nv : Nat) (l : List (Int × List Nat)) : Poly α :=
  l.map (fun t => (ι t.1, mono nv t.2))

end Equations

/-- Réduction modulo 2 : ℤ → 𝔽₂ = Fin 2. -/
def red2 (c : Int) : Fin 2 := if c % 2 = 0 then 0 else 1

theorem hzI : ∀ x : Int, 0 + x = x := Int.zero_add
theorem hz2 : ∀ x : Fin 2, 0 + x = x := by decide

/-! ## 3. Les tenseurs témoins -/

/-- I₃ (format 3 × 3), indices depuis 0. -/
def fmtI : List Nat := [3, 3]
def TI (J : List Nat) : Int := if J = [0, 0] ∨ J = [1, 1] ∨ J = [2, 2] then 1 else 0

/-- W = e₁⊗e₁⊗e₂ + e₁⊗e₂⊗e₁ + e₂⊗e₁⊗e₁ (format 2 × 2 × 2), indices depuis 0. -/
def fmtW : List Nat := [2, 2, 2]
def TW (J : List Nat) : Int := if J = [0, 0, 1] ∨ J = [0, 1, 0] ∨ J = [1, 0, 0] then 1 else 0

namespace NomsW
-- Notation du §4.2 : x_a = V^{(1)}_{a,1}, X_a = V^{(1)}_{a,2}, etc., indices depuis 1.
def x (a : Nat) : Nat := var fmtW 0 (a - 1) 0
def X (a : Nat) : Nat := var fmtW 0 (a - 1) 1
def y (a : Nat) : Nat := var fmtW 1 (a - 1) 0
def Y (a : Nat) : Nat := var fmtW 1 (a - 1) 1
def z (a : Nat) : Nat := var fmtW 2 (a - 1) 0
def Z (a : Nat) : Nat := var fmtW 2 (a - 1) 1
end NomsW

namespace NomsI
def x (a : Nat) : Nat := var fmtI 0 (a - 1) 0
def X (a : Nat) : Nat := var fmtI 0 (a - 1) 1
def y (a : Nat) : Nat := var fmtI 1 (a - 1) 0
def Y (a : Nat) : Nat := var fmtI 1 (a - 1) 1
end NomsI

end Cyc96


namespace Cyc96

/-! ## 4. Les certificats de base (§4 de la démonstration) -/

section Certificats
open NomsW in
/-- Bloc « CERTIFICAT W Z 9 » du §4.2, recopié terme à terme. -/
def gW9 : List (List (Int × List Nat)) := [
  -- g[1,1,1] = - X1*Y2*Z2 + X2*Y1*Z2 - X2*Y2*Z1 + 2*X1*X1*Y1*Y2*Z2*Z2 - 2*X1*X2*Y1*Y1*Z2*Z2 + 2*X1*X2*Y1*Y2*Z1*Z2
  [(-1, [X 1, Y 2, Z 2]), (1, [X 2, Y 1, Z 2]), (-1, [X 2, Y 2, Z 1]), (2, [X 1, X 1, Y 1, Y 2, Z 2, Z 2]), (-2, [X 1, X 2, Y 1, Y 1, Z 2, Z 2]), (2, [X 1, X 2, Y 1, Y 2, Z 1, Z 2])],
  -- g[1,1,2] = - X1*Y2*Z1 - X2*Y1*Z1 - 2*X1*X1*Y1*Y2*Z1*Z2 + 2*X1*X2*Y1*Y1*Z1*Z2
  [(-1, [X 1, Y 2, Z 1]), (-1, [X 2, Y 1, Z 1]), (-2, [X 1, X 1, Y 1, Y 2, Z 1, Z 2]), (2, [X 1, X 2, Y 1, Y 1, Z 1, Z 2])],
  -- g[1,2,1] = - 1 + X2*Y1*Z1 - x1*y1*z2 - 2*X1*X2*Y1*Y1*Z1*Z2 + 2*x1*y1*z2*X1*Y1*Z2
  [(-1, []), (1, [X 2, Y 1, Z 1]), (-1, [x 1, y 1, z 2]), (-2, [X 1, X 2, Y 1, Y 1, Z 1, Z 2]), (2, [x 1, y 1, z 2, X 1, Y 1, Z 2])],
  -- g[1,2,2] = x1*y1*z1 - 2*x1*y1*z1*X1*Y1*Z2
  [(1, [x 1, y 1, z 1]), (-2, [x 1, y 1, z 1, X 1, Y 1, Z 2])],
  -- g[2,1,1] = x1*y1*z2 - x1*y2*z1 - 2*x1*y1*z2*X1*Y1*Z2 - 2*x1*y1*z2*X1*Y2*Z1
  [(1, [x 1, y 1, z 2]), (-1, [x 1, y 2, z 1]), (-2, [x 1, y 1, z 2, X 1, Y 1, Z 2]), (-2, [x 1, y 1, z 2, X 1, Y 2, Z 1])],
  -- g[2,1,2] = - x1*y1*z1 + 2*x1*y1*z1*X1*Y1*Z2 + 2*x1*y1*z1*X1*Y2*Z1 + 2*x1*y2*z1*X1*Y1*Z1
  [(-1, [x 1, y 1, z 1]), (2, [x 1, y 1, z 1, X 1, Y 1, Z 2]), (2, [x 1, y 1, z 1, X 1, Y 2, Z 1]), (2, [x 1, y 2, z 1, X 1, Y 1, Z 1])],
  -- g[2,2,1] = x1*y1*z1 + 2*x1*y1*z2*X1*Y1*Z1
  [(1, [x 1, y 1, z 1]), (2, [x 1, y 1, z 2, X 1, Y 1, Z 1])],
  -- g[2,2,2] = - 4*x1*y1*z1*X1*Y1*Z1
  [(-4, [x 1, y 1, z 1, X 1, Y 1, Z 1])]]

open NomsW in
/-- Bloc « CERTIFICAT W F2 6 » du §4.4 (g[2,2,2] = 0). -/
def gW6 : List (List (Int × List Nat)) := [
  -- g[1,1,1] = X1*Y2*Z2 + X2*Y1*Z2 + X2*Y2*Z1
  [(1, [X 1, Y 2, Z 2]), (1, [X 2, Y 1, Z 2]), (1, [X 2, Y 2, Z 1])],
  -- g[1,1,2] = X1*Y2*Z1 + X2*Y1*Z1
  [(1, [X 1, Y 2, Z 1]), (1, [X 2, Y 1, Z 1])],
  -- g[1,2,1] = 1 + X2*Y1*Z1 + x1*y1*z2
  [(1, []), (1, [X 2, Y 1, Z 1]), (1, [x 1, y 1, z 2])],
  -- g[1,2,2] = x1*y1*z1
  [(1, [x 1, y 1, z 1])],
  -- g[2,1,1] = x1*y1*z2 + x1*y2*z1
  [(1, [x 1, y 1, z 2]), (1, [x 1, y 2, z 1])],
  -- g[2,1,2] = x1*y1*z1
  [(1, [x 1, y 1, z 1])],
  -- g[2,2,1] = x1*y1*z1
  [(1, [x 1, y 1, z 1])],
  -- g[2,2,2] = 0
  []]

open NomsI in
/-- Bloc « CERTIFICAT I3 F2 4 » du §4.4. -/
def gI4 : List (List (Int × List Nat)) := [
  -- g[1,1] = X2*Y2 + X3*Y3
  [(1, [X 2, Y 2]), (1, [X 3, Y 3])],
  -- g[1,2] = X2*Y1
  [(1, [X 2, Y 1])],
  -- g[1,3] = X3*Y1
  [(1, [X 3, Y 1])],
  -- g[2,1] = x1*y2
  [(1, [x 1, y 2])],
  -- g[2,2] = 1 + X3*Y3 + x1*y1
  [(1, []), (1, [X 3, Y 3]), (1, [x 1, y 1])],
  -- g[2,3] = X3*Y2
  [(1, [X 3, Y 2])],
  -- g[3,1] = x1*y3
  [(1, [x 1, y 3])],
  -- g[3,2] = x2*y3
  [(1, [x 2, y 3])],
  -- g[3,3] = x1*y1 + x2*y2
  [(1, [x 1, y 1]), (1, [x 2, y 2])]]
end Certificats

set_option maxRecDepth 100000

/-! ### Équations et multiplicateurs, sur ℤ et sur 𝔽₂ = Fin 2 -/

def fW_Z : List (Poly Int) := eqns id fmtW TW
def fW_F2 : List (Poly (Fin 2)) := eqns red2 fmtW TW
def fI_Z : List (Poly Int) := eqns id fmtI TI
def fI_F2 : List (Poly (Fin 2)) := eqns red2 fmtI TI

def nvW : Nat := nvars fmtW   -- 12 variables
def nvI : Nat := nvars fmtI   -- 12 variables

/-! ### (a) W en degré 9 sur ℤ -/

def cW9 : List (Poly Int) := gW9.map (poly id nvW)

theorem W_Z_degre9 : Certificat nvW 9 fW_Z cW9 :=
  certificat_de hzI nvW 9 fW_Z cW9 (by decide)
    ⟨0, by decide, mono nvW [NomsW.x 1, NomsW.y 1, NomsW.z 1, NomsW.X 1, NomsW.X 1, NomsW.Y 1, NomsW.Y 2, NomsW.Z 2, NomsW.Z 2], by decide, by decide⟩

/-! ### (b) W en degré 6 sur 𝔽₂ -/

def cW6 : List (Poly (Fin 2)) := gW6.map (poly red2 nvW)

theorem W_F2_degre6 : Certificat nvW 6 fW_F2 cW6 :=
  certificat_de hz2 nvW 6 fW_F2 cW6 (by decide)
    ⟨0, by decide, mono nvW [NomsW.x 1, NomsW.y 1, NomsW.z 1, NomsW.X 1, NomsW.Y 2, NomsW.Z 2], by decide, by decide⟩

/-- Remarque du §4.2 : le bloc de degré 9, réduit modulo 2, est un certificat de degré 6 sur 𝔽₂. -/
def cW9mod2 : List (Poly (Fin 2)) := gW9.map (poly red2 nvW)

theorem W9_reduit_F2_degre6 : Certificat nvW 6 fW_F2 cW9mod2 :=
  certificat_de hz2 nvW 6 fW_F2 cW9mod2 (by decide)
    ⟨0, by decide, mono nvW [NomsW.x 1, NomsW.y 1, NomsW.z 1, NomsW.X 1, NomsW.Y 2, NomsW.Z 2], by decide, by decide⟩

/-! ### (c) I₃ en degré 4 sur 𝔽₂ -/

def cI4 : List (Poly (Fin 2)) := gI4.map (poly red2 nvI)

theorem I3_F2_degre4 : Certificat nvI 4 fI_F2 cI4 :=
  certificat_de hz2 nvI 4 fI_F2 cI4 (by decide)
    ⟨0, by decide, mono nvI [NomsI.x 1, NomsI.y 1, NomsI.X 2, NomsI.Y 2], by decide, by decide⟩

/-! ### (c) I₃ en degré 6 sur ℤ, par le développement de det(I + F) (§4.1)

1 = −Σ_a f_aa − Σ_{a<b} (f_aa f_bb − f_ab f_ba) − det F, chaque produit étant écrit
(premier facteur) × (le reste). Indices depuis 0. -/

def pneg (p : Poly Int) : Poly Int := p.map (fun t => (-t.1, t.2))
def fI (a b : Nat) : Poly Int := eqn id fmtI TI [a, b]
def cst (c : Int) : Poly Int := [(c, un nvI)]

/-- Multiplicateurs g_{ab}, dans l'ordre 00, 01, 02, 10, 11, 12, 20, 21, 22. -/
def cI6 : List (Poly Int) :=
  [ -- g00 = −1 − f11 − f22 − (f11 f22 − f12 f21)
    cst (-1) ++ pneg (fI 1 1) ++ pneg (fI 2 2) ++ pneg (pmul (fI 1 1) (fI 2 2)) ++ pmul (fI 1 2) (fI 2 1),
    -- g01 = f10 + f10 f22 − f12 f20
    fI 1 0 ++ pmul (fI 1 0) (fI 2 2) ++ pneg (pmul (fI 1 2) (fI 2 0)),
    -- g02 = f20 + f11 f20 − f10 f21
    fI 2 0 ++ pmul (fI 1 1) (fI 2 0) ++ pneg (pmul (fI 1 0) (fI 2 1)),
    [],
    -- g11 = −1 − f22
    cst (-1) ++ pneg (fI 2 2),
    -- g12 = f21
    fI 2 1,
    [], [],
    -- g22 = −1
    cst (-1) ]

open NomsI in
/-- Les mêmes multiplicateurs, simplifiés (termes semblables regroupés, termes nuls retirés).
Calculés hors de Lean ; `I3_det_egal` prouve dans Lean qu'ils sont, coefficient par
coefficient, les polynômes g_J du développement de det(I + F). -/
def gI6n : List (List (Int × List Nat)) := [
  -- g11
  [(-1, [x 2, X 3, y 2, Y 3]), (1, [x 2, X 3, Y 2, y 3]), (1, [X 2, x 3, y 2, Y 3]), (-1, [X 2, x 3, Y 2, y 3])],
  -- g12
  [(1, [x 2, X 3, y 1, Y 3]), (-1, [x 2, X 3, Y 1, y 3]), (-1, [X 2, x 3, y 1, Y 3]), (1, [X 2, x 3, Y 1, y 3])],
  -- g13
  [(-1, [x 2, X 3, y 1, Y 2]), (1, [x 2, X 3, Y 1, y 2]), (1, [X 2, x 3, y 1, Y 2]), (-1, [X 2, x 3, Y 1, y 2])],
  -- g21
  [],
  -- g22
  [(-1, [x 3, y 3]), (-1, [X 3, Y 3])],
  -- g23
  [(1, [x 3, y 2]), (1, [X 3, Y 2])],
  -- g31
  [],
  -- g32
  [],
  -- g33
  [(-1, [])]]

def cI6n : List (Poly Int) := gI6n.map (poly id nvI)

set_option maxHeartbeats 0 in
/-- Pour chaque J, le multiplicateur du déterminant (`cI6`) et le multiplicateur simplifié
(`cI6n`) ont les mêmes coefficients : ce sont les mêmes polynômes de ℤ[V]. -/
theorem I3_det_egal : ∀ k, k < 9 → ∀ m, coeff (cI6.getD k []) m = coeff (cI6n.getD k []) m := by
  have h : (List.range 9).all (fun k => verifEgal (cI6.getD k []) (cI6n.getD k [])) = true := by
    decide
  intro k hk
  simp only [List.all_eq_true, List.mem_range] at h
  exact egal_formel hzI _ _ (h k hk)

theorem I3_Z_degre6 : Certificat nvI 6 fI_Z cI6n :=
  certificat_de hzI nvI 6 fI_Z cI6n (by decide)
    ⟨0, by decide, mono nvI [NomsI.x 2, NomsI.y 2, NomsI.X 3, NomsI.Y 3, NomsI.x 1, NomsI.y 1], by decide, by decide⟩

end Cyc96

namespace Cyc96

/-! ## 5. Sommes finies dans un anneau commutatif -/

section Anneau
variable {R : Type} [Lean.Grind.CommRing R]

/-- Σ_{i<n} f i. -/
def sumF (f : Nat → R) : Nat → R
  | 0 => 0
  | n + 1 => sumF f n + f n

theorem sumF_zero (f : Nat → R) : sumF f 0 = 0 := rfl
theorem sumF_succ (f : Nat → R) (n : Nat) : sumF f (n + 1) = sumF f n + f n := rfl

theorem sumF_congr (f g : Nat → R) (n : Nat) (h : ∀ i, i < n → f i = g i) :
    sumF f n = sumF g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sumF_succ, sumF_succ, ih (fun i hi => h i (by omega)), h n (by omega)]

theorem sumF_nul (f : Nat → R) (n : Nat) (h : ∀ i, i < n → f i = 0) : sumF f n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [sumF_succ, ih (fun i hi => h i (by omega)), h n (by omega)]; grind

theorem sumF_add (f g : Nat → R) (n : Nat) :
    sumF (fun i => f i + g i) n = sumF f n + sumF g n := by
  induction n with
  | zero => simp only [sumF_zero]; grind
  | succ n ih => simp only [sumF_succ, ih]; grind

theorem sumF_mul_left (c : R) (f : Nat → R) (n : Nat) :
    sumF (fun i => c * f i) n = c * sumF f n := by
  induction n with
  | zero => simp only [sumF_zero]; grind
  | succ n ih => simp only [sumF_succ, ih]; grind

theorem sumF_mul_right (c : R) (f : Nat → R) (n : Nat) :
    sumF (fun i => f i * c) n = sumF f n * c := by
  induction n with
  | zero => simp only [sumF_zero]; grind
  | succ n ih => simp only [sumF_succ, ih]; grind

theorem sumF_neg (f : Nat → R) (n : Nat) :
    sumF (fun i => - f i) n = - sumF f n := by
  induction n with
  | zero => simp only [sumF_zero]; grind
  | succ n ih => simp only [sumF_succ, ih]; grind

theorem sumF_comm (f : Nat → Nat → R) (n m : Nat) :
    sumF (fun i => sumF (fun j => f i j) m) n = sumF (fun j => sumF (fun i => f i j) n) m := by
  induction n with
  | zero => simp only [sumF_zero]; exact (sumF_nul _ m (fun _ _ => rfl)).symm
  | succ n ih =>
    rw [sumF_succ, ih, ← sumF_add]
    rfl

theorem sumF_split (f : Nat → R) (a b : Nat) :
    sumF f (a + b) = sumF f a + sumF (fun k => f (a + k)) b := by
  induction b with
  | zero => simp only [Nat.add_zero, sumF_zero]; grind
  | succ b ih => rw [← Nat.add_assoc, sumF_succ, ih, sumF_succ]; grind

/-- Σ_{v<n} a v · δ_{v j} = a j pour j < n. -/
theorem sumF_delta (a : Nat → R) (n j : Nat) (hj : j < n) :
    sumF (fun v => a v * (if v = j then 1 else 0)) n = a j := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [sumF_succ]
    by_cases h : j = n
    · subst h
      rw [sumF_nul _ j (fun i hi => by simp only [Nat.ne_of_lt hi, if_false]; grind)]
      simp only [if_true]; grind
    · rw [ih (by omega)]
      simp only [show n ≠ j from fun e => h e.symm, if_false]; grind

/-! ## 6. L'obstruction de niveau 1 (proposition 2.1, première preuve)

Un certificat équilibré de degré ≤ 3d − 1 a des multiplicateurs
g_J = c_J + Σ_K C[J,K] Q_{1,K} + Σ_K C′[J,K] Q_{2,K}. L'identification des coefficients
des monômes Q_{1,K}Q_{2,J}, Q_{1,K}, Q_{2,K} et 1 donne les quatre hypothèses
ci-dessous (indices J, K < N). Elles sont contradictoires dès que 2 ≠ 0. -/

/-- Les quatre familles d'équations tirées d'un certificat de degré ≤ 3d − 1. -/
def HypNiveau1 (N : Nat) (T c : Nat → R) (C C' : Nat → Nat → R) : Prop :=
  (∀ K J, K < N → J < N → C' K J = - C J K) ∧            -- monômes Q_{1,K} Q_{2,J}
  (∀ K, K < N → c K = sumF (fun J => C J K * T J) N) ∧    -- monômes Q_{1,K}
  (∀ K, K < N → c K = sumF (fun J => C' J K * T J) N) ∧   -- monômes Q_{2,K}
  - sumF (fun J => c J * T J) N = 1                       -- terme constant

theorem obstruction_niveau1 (h2 : (2 : R) ≠ 0) (N : Nat) (T c : Nat → R) (C C' : Nat → Nat → R)
    (h : HypNiveau1 N T c C C') : False := by
  obtain ⟨hC', hc1, hc2, h1⟩ := h
  -- A = Σ_K Σ_J C[J,K] T_J T_K = TᵀCT
  have hA : sumF (fun K => c K * T K) N =
      sumF (fun K => sumF (fun J => C J K * T J * T K) N) N := by
    apply sumF_congr; intro K hK
    rw [hc1 K hK, ← sumF_mul_right]
  have hB : sumF (fun K => c K * T K) N =
      - sumF (fun K => sumF (fun J => C J K * T J * T K) N) N := by
    rw [sumF_comm, ← sumF_neg]
    apply sumF_congr; intro K hK
    rw [hc2 K hK, ← sumF_mul_right, ← sumF_neg]
    apply sumF_congr; intro J hJ
    rw [hC' J K hJ hK]; grind
  -- 2·A = 0 et A = −1
  have hA1 : sumF (fun K => sumF (fun J => C J K * T J * T K) N) N = -1 := by
    rw [← hA]; grind
  have : (2 : R) * (-1) = 0 := by rw [← hA1]; grind
  apply h2; grind

/-- Si 2 est inversible dans R, l'hypothèse 2 ≠ 0 est remplie (anneau non nul). -/
theorem deux_ne_zero_de_inverse (h10 : (1 : R) ≠ 0) (u : R) (hu : 2 * u = 1) : (2 : R) ≠ 0 := by
  intro h; apply h10; rw [← hu, h]; grind

end Anneau

/-! ### Instances : ℤ, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ ; et la chute en caractéristique 2 -/

theorem obstruction_Z (N : Nat) (T c : Nat → Int) (C C' : Nat → Nat → Int)
    (h : HypNiveau1 N T c C C') : False := obstruction_niveau1 (by decide) N T c C C' h
theorem obstruction_F3 (N : Nat) (T c : Nat → Fin 3) (C C' : Nat → Nat → Fin 3)
    (h : HypNiveau1 N T c C C') : False := obstruction_niveau1 (by decide) N T c C C' h
theorem obstruction_F5 (N : Nat) (T c : Nat → Fin 5) (C C' : Nat → Nat → Fin 5)
    (h : HypNiveau1 N T c C C') : False := obstruction_niveau1 (by decide) N T c C C' h
theorem obstruction_F7 (N : Nat) (T c : Nat → Fin 7) (C C' : Nat → Nat → Fin 7)
    (h : HypNiveau1 N T c C C') : False := obstruction_niveau1 (by decide) N T c C C' h
theorem obstruction_F1000003 (N : Nat) (T c : Nat → Fin 1000003) (C C' : Nat → Nat → Fin 1000003)
    (h : HypNiveau1 N T c C C') : False := obstruction_niveau1 (by decide) N T c C C' h

/-- En caractéristique 2, les quatre équations ont une solution (N = 1, T = C = C′ = c = 1) :
l'obstruction disparaît, comme le certificat de degré 2d du §4.4 l'exige. -/
theorem obstruction_tombe_F2 :
    HypNiveau1 (R := Fin 2) 1 (fun _ => 1) (fun _ => 1) (fun _ _ => 1) (fun _ _ => 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro K J _ _; show (1 : Fin 2) = -1; decide
  · intro K _; show (1 : Fin 2) = sumF (fun _ => (1 : Fin 2) * 1) 1; decide
  · intro K _; show (1 : Fin 2) = sumF (fun _ => (1 : Fin 2) * 1) 1; decide
  · decide

end Cyc96

namespace Cyc96

/-! ## 7. L'inégalité de rang par blocs (lemme 6.1 (d))

Une matrice m × n est une fonction `Nat → Nat → R` lue sur [0, m) × [0, n).
« rang M ≥ k » est écrit sous la forme : il existe P (k × m) et Q (n × k) avec
P M Q = I_k. Sur un corps, cette condition équivaut à rang M ≥ k (si rang M ≥ k, un
mineur k × k inversible M₀ = M_{R,C} donne P = M₀⁻¹ S_R et Q = S_Cᵀ ; réciproquement
k = rang I_k ≤ rang M). Cette équivalence est classique et reste hors de Lean. -/

section Rang
variable {R : Type} [Lean.Grind.CommRing R]

/-- (P M Q)_{ij} = Σ_{k<m} Σ_{l<n} P_{ik} M_{kl} Q_{lj}. -/
def tri (m n : Nat) (P M Q : Nat → Nat → R) (i j : Nat) : R :=
  sumF (fun k => sumF (fun l => P i k * M k l * Q l j) n) m

def idm (i j : Nat) : R := if i = j then 1 else 0

def RangAuMoins (m n : Nat) (M : Nat → Nat → R) (k : Nat) : Prop :=
  ∃ P Q : Nat → Nat → R, ∀ i j, i < k → j < k → tri m n P M Q i j = idm i j

/-- La matrice par blocs [[X, Y], [Z, 0]], X de taille m₁ × n₁. -/
def blk (m₁ n₁ : Nat) (X Y Z : Nat → Nat → R) (i j : Nat) : R :=
  if i < m₁ then (if j < n₁ then X i j else Y i (j - n₁))
  else (if j < n₁ then Z (i - m₁) j else 0)

theorem tri_blk (m₁ m₂ n₁ n₂ : Nat) (X Y Z P Q : Nat → Nat → R) (i j : Nat) :
    tri (m₁ + m₂) (n₁ + n₂) P (blk m₁ n₁ X Y Z) Q i j =
      tri m₁ n₁ P X Q i j
      + tri m₁ n₂ P Y (fun l j => Q (n₁ + l) j) i j
      + tri m₂ n₁ (fun i k => P i (m₁ + k)) Z Q i j := by
  unfold tri
  rw [sumF_split]
  have e1 : sumF (fun k => sumF (fun l => P i k * blk m₁ n₁ X Y Z k l * Q l j) (n₁ + n₂)) m₁
      = sumF (fun k => sumF (fun l => P i k * X k l * Q l j) n₁) m₁
        + sumF (fun k => sumF (fun l => P i k * Y k l * Q (n₁ + l) j) n₂) m₁ := by
    rw [← sumF_add]
    apply sumF_congr; intro k hk
    rw [sumF_split]
    congr 1
    · apply sumF_congr; intro l hl; simp [blk, hk, hl]
    · apply sumF_congr; intro l _
      simp only [blk, hk, if_true, show ¬ (n₁ + l < n₁) by omega, if_false,
        show n₁ + l - n₁ = l by omega]
  have e2 : sumF (fun k => sumF (fun l => P i (m₁ + k) * blk m₁ n₁ X Y Z (m₁ + k) l * Q l j)
        (n₁ + n₂)) m₂
      = sumF (fun k => sumF (fun l => P i (m₁ + k) * Z k l * Q l j) n₁) m₂ := by
    apply sumF_congr; intro k _
    rw [sumF_split]
    have : sumF (fun l => P i (m₁ + k) * blk m₁ n₁ X Y Z (m₁ + k) (n₁ + l) * Q (n₁ + l) j) n₂ = 0 := by
      apply sumF_nul; intro l _
      simp only [blk, show ¬ (m₁ + k < m₁) by omega, show ¬ (n₁ + l < n₁) by omega, if_false]
      grind
    rw [this]
    have h2 : sumF (fun l => P i (m₁ + k) * blk m₁ n₁ X Y Z (m₁ + k) l * Q l j) n₁
        = sumF (fun l => P i (m₁ + k) * Z k l * Q l j) n₁ := by
      apply sumF_congr; intro l hl
      simp only [blk, show ¬ (m₁ + k < m₁) by omega, hl, if_false, if_true,
        show m₁ + k - m₁ = k by omega]
    rw [h2]; grind
  rw [e1, e2]

theorem tri_nul_gauche (m n : Nat) (P M Q : Nat → Nat → R) (i j : Nat)
    (h : ∀ k, k < m → P i k = 0) : tri m n P M Q i j = 0 := by
  apply sumF_nul; intro k hk; apply sumF_nul; intro l _; rw [h k hk]; grind

theorem tri_nul_droite (m n : Nat) (P M Q : Nat → Nat → R) (i j : Nat)
    (h : ∀ l, l < n → Q l j = 0) : tri m n P M Q i j = 0 := by
  apply sumF_nul; intro k _; apply sumF_nul; intro l hl; rw [h l hl]; grind

theorem tri_congr (m n : Nat) (P P' M Q Q' : Nat → Nat → R) (i j i' j' : Nat)
    (hP : ∀ k, k < m → P i k = P' i' k) (hQ : ∀ l, l < n → Q l j = Q' l j') :
    tri m n P M Q i j = tri m n P' M Q' i' j' := by
  apply sumF_congr; intro k hk; apply sumF_congr; intro l hl; rw [hP k hk, hQ l hl]

/-- Linéarité à gauche : si la ligne i de P est Σ_v a_v (ligne v de P′), alors
(P M Q)_{ij} = Σ_v a_v (P′ M Q)_{vj}. -/
theorem tri_comb (m n s : Nat) (P' M Q : Nat → Nat → R) (a : Nat → R) (j : Nat) :
    tri m n (fun _ k => sumF (fun v => a v * P' v k) s) M Q 0 j
      = sumF (fun v => a v * tri m n P' M Q v j) s := by
  unfold tri
  have : ∀ k, sumF (fun l => sumF (fun v => a v * P' v k) s * M k l * Q l j) n
      = sumF (fun v => a v * sumF (fun l => P' v k * M k l * Q l j) n) s := by
    intro k
    have h1 : ∀ l, sumF (fun v => a v * P' v k) s * M k l * Q l j
        = sumF (fun v => a v * (P' v k * M k l * Q l j)) s := by
      intro l; rw [← sumF_mul_right, ← sumF_mul_right]
      apply sumF_congr; intro v _; grind
    simp only [h1]
    rw [sumF_comm]
    apply sumF_congr; intro v _; rw [sumF_mul_left]
  simp only [this]
  rw [sumF_comm]
  apply sumF_congr; intro v _
  rw [sumF_mul_left]

/-- **Lemme 6.1 (d).** rang [[X, Y], [Z, 0]] ≥ rang Y + rang Z, sur tout anneau commutatif,
pour la forme « P M Q = I » du rang. Y est m₁ × n₂, Z est m₂ × n₁. -/
theorem rang_blocs (m₁ m₂ n₁ n₂ r s : Nat) (X Y Z : Nat → Nat → R)
    (hY : RangAuMoins m₁ n₂ Y r) (hZ : RangAuMoins m₂ n₁ Z s) :
    RangAuMoins (m₁ + m₂) (n₁ + n₂) (blk m₁ n₁ X Y Z) (s + r) := by
  obtain ⟨P₁, Q₁, h₁⟩ := hY
  obtain ⟨P₂, Q₂, h₂⟩ := hZ
  -- X″ = P₁ X Q₂ (r × s)
  let Xpp : Nat → Nat → R := fun u v => tri m₁ n₁ P₁ X Q₂ u v
  -- P = [[0, P₂], [P₁, −X″ P₂]], Q = [[Q₂, 0], [0, Q₁]] ; ordre des indices : s puis r
  let P : Nat → Nat → R := fun i k =>
    if i < s then (if k < m₁ then 0 else P₂ i (k - m₁))
    else (if k < m₁ then P₁ (i - s) k
          else sumF (fun v => (- Xpp (i - s) v) * P₂ v (k - m₁)) s)
  let Q : Nat → Nat → R := fun l j =>
    if l < n₁ then (if j < s then Q₂ l j else 0)
    else (if j < s then 0 else Q₁ (l - n₁) (j - s))
  refine ⟨P, Q, ?_⟩
  intro i j hi hj
  rw [tri_blk]
  by_cases his : i < s
  · rw [tri_nul_gauche m₁ n₁ P X Q i j (fun k hk => by simp [P, his, hk]),
        tri_nul_gauche m₁ n₂ P Y _ i j (fun k hk => by simp [P, his, hk])]
    by_cases hjs : j < s
    · rw [tri_congr m₂ n₁ _ P₂ Z Q Q₂ i j i j
          (fun k _ => by simp only [P, his, if_true, show ¬ (m₁ + k < m₁) by omega, if_false,
             show m₁ + k - m₁ = k by omega])
          (fun l hl => by simp [Q, hl, hjs]),
        h₂ i j his hjs]
      grind
    · rw [tri_nul_droite m₂ n₁ _ Z Q i j (fun l hl => by simp [Q, hl, hjs])]
      simp only [idm, show i ≠ j by omega, if_false]; grind
  · have hu : i - s < r := by omega
    by_cases hjs : j < s
    · rw [tri_nul_droite m₁ n₂ P Y _ i j (fun l _ => by
            simp only [Q, show ¬ (n₁ + l < n₁) by omega, hjs, if_false, if_true])]
      rw [tri_congr m₁ n₁ P P₁ X Q Q₂ i j (i - s) j
            (fun k hk => by simp [P, his, hk]) (fun l hl => by simp [Q, hl, hjs])]
      have e3 : tri m₂ n₁ (fun i k => P i (m₁ + k)) Z Q i j
          = tri m₂ n₁ (fun _ k => sumF (fun v => (- Xpp (i - s) v) * P₂ v k) s) Z Q₂ 0 j := by
        apply tri_congr
        · intro k _
          simp only [P, his, if_false, show ¬ (m₁ + k < m₁) by omega, show m₁ + k - m₁ = k by omega]
        · intro l hl; simp [Q, hl, hjs]
      rw [e3, tri_comb]
      rw [sumF_congr _ (fun v => (- Xpp (i - s) v) * idm v j) s (fun v hv => by rw [h₂ v j hv hjs])]
      simp only [idm]
      rw [sumF_delta _ s j hjs]
      simp only [show i ≠ j by omega, if_false]
      show tri m₁ n₁ P₁ X Q₂ (i - s) j + 0 + -tri m₁ n₁ P₁ X Q₂ (i - s) j = 0
      grind
    · rw [tri_nul_droite m₁ n₁ P X Q i j (fun l hl => by simp [Q, hl, hjs]),
          tri_nul_droite m₂ n₁ _ Z Q i j (fun l hl => by simp [Q, hl, hjs])]
      have hv : j - s < r := by omega
      rw [tri_congr m₁ n₂ P P₁ Y _ Q₁ i j (i - s) (j - s)
            (fun k hk => by simp [P, his, hk])
            (fun l _ => by
              simp only [Q, show ¬ (n₁ + l < n₁) by omega, hjs, if_false,
                show n₁ + l - n₁ = l by omega]),
          h₁ (i - s) (j - s) hu hv]
      have : (i - s = j - s) ↔ (i = j) := by omega
      simp only [idm, this]; grind

end Rang
end Cyc96


#print axioms Cyc96.coeff_hors
#print axioms Cyc96.support
#print axioms Cyc96.egal_un
#print axioms Cyc96.deg_borne
#print axioms Cyc96.certificat_de
#print axioms Cyc96.egal_formel
#print axioms Cyc96.mono_length
#print axioms Cyc96.un_length
#print axioms Cyc96.hzI
#print axioms Cyc96.hz2
#print axioms Cyc96.W_Z_degre9
#print axioms Cyc96.W_F2_degre6
#print axioms Cyc96.W9_reduit_F2_degre6
#print axioms Cyc96.I3_F2_degre4
#print axioms Cyc96.I3_det_egal
#print axioms Cyc96.I3_Z_degre6
#print axioms Cyc96.sumF_zero
#print axioms Cyc96.sumF_succ
#print axioms Cyc96.sumF_congr
#print axioms Cyc96.sumF_nul
#print axioms Cyc96.sumF_add
#print axioms Cyc96.sumF_mul_left
#print axioms Cyc96.sumF_mul_right
#print axioms Cyc96.sumF_neg
#print axioms Cyc96.sumF_comm
#print axioms Cyc96.sumF_split
#print axioms Cyc96.sumF_delta
#print axioms Cyc96.obstruction_niveau1
#print axioms Cyc96.deux_ne_zero_de_inverse
#print axioms Cyc96.obstruction_Z
#print axioms Cyc96.obstruction_F3
#print axioms Cyc96.obstruction_F5
#print axioms Cyc96.obstruction_F7
#print axioms Cyc96.obstruction_F1000003
#print axioms Cyc96.obstruction_tombe_F2
#print axioms Cyc96.tri_blk
#print axioms Cyc96.tri_nul_gauche
#print axioms Cyc96.tri_nul_droite
#print axioms Cyc96.tri_congr
#print axioms Cyc96.tri_comb
#print axioms Cyc96.rang_blocs
