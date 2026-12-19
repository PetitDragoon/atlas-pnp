/-
CYC-0096 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul). Second fichier.

Certificats des témoins W complété, S, ⟨3⟩ et W₄, sur ℤ et sur 𝔽₂ (corollaire 2 de la
démonstration). Les multiplicateurs ont été produits hors de Lean par la construction du
lemme 3.1 à partir des certificats de base ; Lean vérifie seulement que chaque famille est un
certificat formel, de degré exactement 3d sur ℤ et 2d sur 𝔽₂.

Les sections 1 à 3 (polynômes formels, équations, tenseurs W et I₃) sont la copie exacte de
celles de `Degre.lean` : le fichier n'importe rien d'autre que `Init`.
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

/-! ## 8. Les autres témoins : certificats transportés (§3, §9)

Ces certificats ont été produits hors de Lean par la construction du lemme 3.1, à partir
des certificats de base (programme de travail du formaliseur, hors dépôt). Lean ne
contrôle pas la construction : il vérifie seulement que chaque famille obtenue est un
certificat, au sens formel de `Certificat`, pour les équations du témoin. Notation :
`V t a i` est V^{(t)}_{a,i}, indices depuis 1. -/

def Vf (ns : List Nat) (t a i : Nat) : Nat := var ns (t - 1) (a - 1) (i - 1)

/-- W complété et S : format 2 × 2 × 3. W complété utilise `TW` (zéro sur la tranche a₃ = 3). -/
def fmtWc : List Nat := [2, 2, 3]
/-- S = e₁⊗e₁⊗e₁ + e₂⊗e₂⊗e₂ + (e₁+e₂)⊗(e₁+e₂)⊗e₃, indices depuis 0. -/
def TS (J : List Nat) : Int :=
  (if J = [0, 0, 0] then 1 else 0) + (if J = [1, 1, 1] then 1 else 0) + (if J.getD 2 0 = 2 then 1 else 0)
/-- ⟨3⟩ = Σ e_i⊗e_i⊗e_i, format 3 × 3 × 3. -/
def fmtU3 : List Nat := [3, 3, 3]
def TU3 (J : List Nat) : Int := if J = [0, 0, 0] ∨ J = [1, 1, 1] ∨ J = [2, 2, 2] then 1 else 0
/-- W₄, format 2⁴. -/
def fmtW4 : List Nat := [2, 2, 2, 2]
def TW4 (J : List Nat) : Int :=
  if J = [1, 0, 0, 0] ∨ J = [0, 1, 0, 0] ∨ J = [0, 0, 1, 0] ∨ J = [0, 0, 0, 1] then 1 else 0

set_option maxRecDepth 100000
set_option maxHeartbeats 0

def gWc_Z : List (List (Int × List Nat)) :=
  let V := Vf fmtWc
  [
    -- g[1, 1, 1]
    [(-1, [V 1 1 2, V 2 2 2, V 3 2 2]), (1, [V 1 2 2, V 2 1 2, V 3 2 2]), (-1, [V 1 2 2, V 2 2 2, V 3 1 2]), (2, [V 1 1 2, V 1 1 2, V 2 1 2, V 2 2 2, V 3 2 2, V 3 2 2]), (-2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 2 2, V 3 2 2]), (2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 2 2, V 3 1 2, V 3 2 2])],
    -- g[1, 1, 2]
    [(-1, [V 1 1 2, V 2 2 2, V 3 1 2]), (-1, [V 1 2 2, V 2 1 2, V 3 1 2]), (-2, [V 1 1 2, V 1 1 2, V 2 1 2, V 2 2 2, V 3 1 2, V 3 2 2]), (2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 1 2, V 3 2 2])],
    -- g[1, 1, 3]
    [],
    -- g[1, 2, 1]
    [(-1, []), (-1, [V 1 1 1, V 2 1 1, V 3 2 1]), (1, [V 1 2 2, V 2 1 2, V 3 1 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 2 1, V 3 2 2]), (-2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 1 2, V 3 2 2])],
    -- g[1, 2, 2]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 2 2])],
    -- g[1, 2, 3]
    [],
    -- g[2, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1]), (-1, [V 1 1 1, V 2 2 1, V 3 1 1]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 2 1, V 3 2 2]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 2 2, V 3 1 2, V 3 2 1])],
    -- g[2, 1, 2]
    [(-1, [V 1 1 1, V 2 1 1, V 3 1 1]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 2 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 2 2, V 3 1 1, V 3 1 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 2, V 2 2 1, V 3 1 1, V 3 1 2])],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 2, V 3 2 1])],
    -- g[2, 2, 2]
    [(-4, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 1 2])],
    -- g[2, 2, 3]
    []]

theorem Wc_Z_degre9 :
    Certificat (nvars fmtWc) 9 (eqns id fmtWc TW : List (Poly Int)) (gWc_Z.map (poly id (nvars fmtWc))) :=
  certificat_de hzI _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtWc) [Vf fmtWc 1 1 1, Vf fmtWc 1 1 2, Vf fmtWc 1 1 2, Vf fmtWc 2 1 1, Vf fmtWc 2 1 2, Vf fmtWc 2 2 2, Vf fmtWc 3 1 1, Vf fmtWc 3 2 2, Vf fmtWc 3 2 2], by decide, by decide⟩

def gWc_F2 : List (List (Int × List Nat)) :=
  let V := Vf fmtWc
  [
    -- g[1, 1, 1]
    [(1, [V 1 1 2, V 2 2 2, V 3 2 2]), (1, [V 1 2 2, V 2 1 2, V 3 2 2]), (1, [V 1 2 2, V 2 2 2, V 3 1 2])],
    -- g[1, 1, 2]
    [(1, [V 1 1 2, V 2 2 2, V 3 1 2]), (1, [V 1 2 2, V 2 1 2, V 3 1 2])],
    -- g[1, 1, 3]
    [],
    -- g[1, 2, 1]
    [(1, []), (1, [V 1 1 1, V 2 1 1, V 3 2 1]), (1, [V 1 2 2, V 2 1 2, V 3 1 2])],
    -- g[1, 2, 2]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1])],
    -- g[1, 2, 3]
    [],
    -- g[2, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1]), (1, [V 1 1 1, V 2 2 1, V 3 1 1])],
    -- g[2, 1, 2]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1])],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1])],
    -- g[2, 2, 2]
    [],
    -- g[2, 2, 3]
    []]

theorem Wc_F2_degre6 :
    Certificat (nvars fmtWc) 6 (eqns red2 fmtWc TW : List (Poly (Fin 2))) (gWc_F2.map (poly red2 (nvars fmtWc))) :=
  certificat_de hz2 _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtWc) [Vf fmtWc 1 1 1, Vf fmtWc 1 1 2, Vf fmtWc 2 1 1, Vf fmtWc 2 2 2, Vf fmtWc 3 1 1, Vf fmtWc 3 2 2], by decide, by decide⟩

def gS_Z : List (List (Int × List Nat)) :=
  let V := Vf fmtWc
  [
    -- g[1, 1, 1]
    [(1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 2 1, V 3 3 2]), (-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 2 2, V 3 3 1]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 2 1, V 3 3 2]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 2 2, V 3 3 1])],
    -- g[1, 1, 2]
    [(-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 1, V 3 3 2]), (1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 2, V 3 3 1]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 1, V 3 3 2]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 2, V 3 3 1])],
    -- g[1, 1, 3]
    [(1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 1, V 3 2 2]), (-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 2, V 3 2 1]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 1, V 3 2 2]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 2, V 3 2 1])],
    -- g[1, 2, 1]
    [(-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 2 1, V 3 3 2]), (1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 2 2, V 3 3 1]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 2 1, V 3 3 2]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 2 2, V 3 3 1])],
    -- g[1, 2, 2]
    [(1, [V 1 1 1, V 2 2 1, V 3 3 1]), (1, [V 1 1 2, V 2 2 2, V 3 3 2]), (1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 1, V 3 3 2]), (-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 2, V 3 3 1]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 1, V 3 3 2]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 2, V 3 3 1])],
    -- g[1, 2, 3]
    [(-1, []), (-1, [V 1 1 1, V 2 2 1, V 3 2 1]), (-1, [V 1 1 2, V 2 2 2, V 3 2 2]), (-1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 1, V 3 2 2]), (1, [V 1 1 1, V 1 2 2, V 2 2 1, V 2 2 2, V 3 1 2, V 3 2 1]), (1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 1, V 3 2 2]), (-1, [V 1 1 2, V 1 2 1, V 2 2 1, V 2 2 2, V 3 1 2, V 3 2 1])],
    -- g[2, 1, 1]
    [],
    -- g[2, 1, 2]
    [],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [],
    -- g[2, 2, 2]
    [(-1, [V 1 1 1, V 2 2 1, V 3 3 1]), (-1, [V 1 1 2, V 2 2 2, V 3 3 2])],
    -- g[2, 2, 3]
    [(1, [V 1 1 1, V 2 2 1, V 3 2 1]), (1, [V 1 1 2, V 2 2 2, V 3 2 2])]]

theorem S_Z_degre9 :
    Certificat (nvars fmtWc) 9 (eqns id fmtWc TS : List (Poly Int)) (gS_Z.map (poly id (nvars fmtWc))) :=
  certificat_de hzI _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtWc) [Vf fmtWc 1 1 1, Vf fmtWc 1 1 1, Vf fmtWc 1 2 2, Vf fmtWc 2 1 1, Vf fmtWc 2 2 1, Vf fmtWc 2 2 2, Vf fmtWc 3 1 1, Vf fmtWc 3 2 1, Vf fmtWc 3 3 2], by decide, by decide⟩

def gS_F2 : List (List (Int × List Nat)) :=
  let V := Vf fmtWc
  [
    -- g[1, 1, 1]
    [(1, [V 1 1 2, V 2 2 2, V 3 2 2]), (1, [V 1 1 2, V 2 2 2, V 3 3 2]), (1, [V 1 2 2, V 2 2 2, V 3 2 2])],
    -- g[1, 1, 2]
    [(1, [V 1 1 2, V 2 2 2, V 3 1 2]), (1, [V 1 2 2, V 2 2 2, V 3 1 2])],
    -- g[1, 1, 3]
    [(1, [V 1 1 2, V 2 2 2, V 3 1 2])],
    -- g[1, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1]), (1, [V 1 1 1, V 2 1 1, V 3 3 1]), (1, [V 1 1 1, V 2 2 1, V 3 2 1]), (1, [V 1 1 1, V 2 2 1, V 3 3 1]), (1, [V 1 1 2, V 2 2 2, V 3 2 2]), (1, [V 1 1 2, V 2 2 2, V 3 3 2]), (1, [V 1 2 2, V 2 2 2, V 3 2 2])],
    -- g[1, 2, 2]
    [(1, []), (1, [V 1 1 1, V 2 1 1, V 3 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 3 1]), (1, [V 1 1 2, V 2 2 2, V 3 1 2]), (1, [V 1 1 2, V 2 2 2, V 3 3 2]), (1, [V 1 2 1, V 2 2 1, V 3 3 1]), (1, [V 1 2 2, V 2 2 2, V 3 1 2])],
    -- g[1, 2, 3]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 2 1]), (1, [V 1 1 2, V 2 2 2, V 3 1 2]), (1, [V 1 1 2, V 2 2 2, V 3 2 2]), (1, [V 1 2 1, V 2 2 1, V 3 2 1])],
    -- g[2, 1, 1]
    [],
    -- g[2, 1, 2]
    [],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1]), (1, [V 1 1 1, V 2 2 1, V 3 2 1])],
    -- g[2, 2, 2]
    [(1, []), (1, [V 1 1 1, V 2 1 1, V 3 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 1 1]), (1, [V 1 1 2, V 2 2 2, V 3 3 2])],
    -- g[2, 2, 3]
    [(1, [V 1 1 2, V 2 2 2, V 3 2 2])]]

theorem S_F2_degre6 :
    Certificat (nvars fmtWc) 6 (eqns red2 fmtWc TS : List (Poly (Fin 2))) (gS_F2.map (poly red2 (nvars fmtWc))) :=
  certificat_de hz2 _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtWc) [Vf fmtWc 1 1 1, Vf fmtWc 1 1 2, Vf fmtWc 2 1 1, Vf fmtWc 2 2 2, Vf fmtWc 3 1 1, Vf fmtWc 3 2 2], by decide, by decide⟩

def gU3_Z : List (List (Int × List Nat)) :=
  let V := Vf fmtU3
  [
    -- g[1, 1, 1]
    [(-1, [V 1 2 1, V 1 3 2, V 2 2 1, V 2 3 2, V 3 2 1, V 3 3 2]), (1, [V 1 2 1, V 1 3 2, V 2 2 2, V 2 3 1, V 3 2 2, V 3 3 1]), (1, [V 1 2 2, V 1 3 1, V 2 2 1, V 2 3 2, V 3 2 1, V 3 3 2]), (-1, [V 1 2 2, V 1 3 1, V 2 2 2, V 2 3 1, V 3 2 2, V 3 3 1])],
    -- g[1, 1, 2]
    [],
    -- g[1, 1, 3]
    [],
    -- g[1, 2, 1]
    [],
    -- g[1, 2, 2]
    [(1, [V 1 2 1, V 1 3 2, V 2 1 1, V 2 3 2, V 3 1 1, V 3 3 2]), (-1, [V 1 2 1, V 1 3 2, V 2 1 2, V 2 3 1, V 3 1 2, V 3 3 1]), (-1, [V 1 2 2, V 1 3 1, V 2 1 1, V 2 3 2, V 3 1 1, V 3 3 2]), (1, [V 1 2 2, V 1 3 1, V 2 1 2, V 2 3 1, V 3 1 2, V 3 3 1])],
    -- g[1, 2, 3]
    [],
    -- g[1, 3, 1]
    [],
    -- g[1, 3, 2]
    [],
    -- g[1, 3, 3]
    [(-1, [V 1 2 1, V 1 3 2, V 2 1 1, V 2 2 2, V 3 1 1, V 3 2 2]), (1, [V 1 2 1, V 1 3 2, V 2 1 2, V 2 2 1, V 3 1 2, V 3 2 1]), (1, [V 1 2 2, V 1 3 1, V 2 1 1, V 2 2 2, V 3 1 1, V 3 2 2]), (-1, [V 1 2 2, V 1 3 1, V 2 1 2, V 2 2 1, V 3 1 2, V 3 2 1])],
    -- g[2, 1, 1]
    [],
    -- g[2, 1, 2]
    [],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [],
    -- g[2, 2, 2]
    [(-1, [V 1 3 1, V 2 3 1, V 3 3 1]), (-1, [V 1 3 2, V 2 3 2, V 3 3 2])],
    -- g[2, 2, 3]
    [],
    -- g[2, 3, 1]
    [],
    -- g[2, 3, 2]
    [],
    -- g[2, 3, 3]
    [(1, [V 1 3 1, V 2 2 1, V 3 2 1]), (1, [V 1 3 2, V 2 2 2, V 3 2 2])],
    -- g[3, 1, 1]
    [],
    -- g[3, 1, 2]
    [],
    -- g[3, 1, 3]
    [],
    -- g[3, 2, 1]
    [],
    -- g[3, 2, 2]
    [],
    -- g[3, 2, 3]
    [],
    -- g[3, 3, 1]
    [],
    -- g[3, 3, 2]
    [],
    -- g[3, 3, 3]
    [(-1, [])]]

theorem U3_Z_degre9 :
    Certificat (nvars fmtU3) 9 (eqns id fmtU3 TU3 : List (Poly Int)) (gU3_Z.map (poly id (nvars fmtU3))) :=
  certificat_de hzI _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtU3) [Vf fmtU3 1 1 1, Vf fmtU3 1 2 1, Vf fmtU3 1 3 2, Vf fmtU3 2 1 1, Vf fmtU3 2 2 1, Vf fmtU3 2 3 2, Vf fmtU3 3 1 1, Vf fmtU3 3 2 1, Vf fmtU3 3 3 2], by decide, by decide⟩

def gU3_F2 : List (List (Int × List Nat)) :=
  let V := Vf fmtU3
  [
    -- g[1, 1, 1]
    [(1, [V 1 2 2, V 2 2 2, V 3 2 2]), (1, [V 1 3 2, V 2 3 2, V 3 3 2])],
    -- g[1, 1, 2]
    [],
    -- g[1, 1, 3]
    [],
    -- g[1, 2, 1]
    [],
    -- g[1, 2, 2]
    [(1, [V 1 2 2, V 2 1 2, V 3 1 2])],
    -- g[1, 2, 3]
    [],
    -- g[1, 3, 1]
    [],
    -- g[1, 3, 2]
    [],
    -- g[1, 3, 3]
    [(1, [V 1 3 2, V 2 1 2, V 3 1 2])],
    -- g[2, 1, 1]
    [(1, [V 1 1 1, V 2 2 1, V 3 2 1])],
    -- g[2, 1, 2]
    [],
    -- g[2, 1, 3]
    [],
    -- g[2, 2, 1]
    [],
    -- g[2, 2, 2]
    [(1, []), (1, [V 1 1 1, V 2 1 1, V 3 1 1]), (1, [V 1 3 2, V 2 3 2, V 3 3 2])],
    -- g[2, 2, 3]
    [],
    -- g[2, 3, 1]
    [],
    -- g[2, 3, 2]
    [],
    -- g[2, 3, 3]
    [(1, [V 1 3 2, V 2 2 2, V 3 2 2])],
    -- g[3, 1, 1]
    [(1, [V 1 1 1, V 2 3 1, V 3 3 1])],
    -- g[3, 1, 2]
    [],
    -- g[3, 1, 3]
    [],
    -- g[3, 2, 1]
    [],
    -- g[3, 2, 2]
    [(1, [V 1 2 1, V 2 3 1, V 3 3 1])],
    -- g[3, 2, 3]
    [],
    -- g[3, 3, 1]
    [],
    -- g[3, 3, 2]
    [],
    -- g[3, 3, 3]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1]), (1, [V 1 2 1, V 2 2 1, V 3 2 1])]]

theorem U3_F2_degre6 :
    Certificat (nvars fmtU3) 6 (eqns red2 fmtU3 TU3 : List (Poly (Fin 2))) (gU3_F2.map (poly red2 (nvars fmtU3))) :=
  certificat_de hz2 _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtU3) [Vf fmtU3 1 1 1, Vf fmtU3 1 2 2, Vf fmtU3 2 1 1, Vf fmtU3 2 2 2, Vf fmtU3 3 1 1, Vf fmtU3 3 2 2], by decide, by decide⟩

def gW4_Z : List (List (Int × List Nat)) :=
  let V := Vf fmtW4
  [
    -- g[1, 1, 1, 1]
    [(-1, [V 1 1 2, V 2 2 2, V 3 2 2, V 4 1 2]), (1, [V 1 2 2, V 2 1 2, V 3 2 2, V 4 1 2]), (-1, [V 1 2 2, V 2 2 2, V 3 1 2, V 4 1 2]), (2, [V 1 1 2, V 1 1 2, V 2 1 2, V 2 2 2, V 3 2 2, V 3 2 2, V 4 1 2, V 4 1 2]), (-2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 2 2, V 3 2 2, V 4 1 2, V 4 1 2]), (2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 2 2, V 3 1 2, V 3 2 2, V 4 1 2, V 4 1 2])],
    -- g[1, 1, 1, 2]
    [],
    -- g[1, 1, 2, 1]
    [(-1, [V 1 1 2, V 2 2 2, V 3 1 2, V 4 1 2]), (-1, [V 1 2 2, V 2 1 2, V 3 1 2, V 4 1 2]), (-2, [V 1 1 2, V 1 1 2, V 2 1 2, V 2 2 2, V 3 1 2, V 3 2 2, V 4 1 2, V 4 1 2]), (2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 1 2, V 3 2 2, V 4 1 2, V 4 1 2])],
    -- g[1, 1, 2, 2]
    [],
    -- g[1, 2, 1, 1]
    [(-1, []), (-1, [V 1 1 1, V 2 1 1, V 3 2 1, V 4 1 1]), (1, [V 1 2 2, V 2 1 2, V 3 1 2, V 4 1 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 2 1, V 3 2 2, V 4 1 1, V 4 1 2]), (-2, [V 1 1 2, V 1 2 2, V 2 1 2, V 2 1 2, V 3 1 2, V 3 2 2, V 4 1 2, V 4 1 2])],
    -- g[1, 2, 1, 2]
    [],
    -- g[1, 2, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 2 2, V 4 1 1, V 4 1 2])],
    -- g[1, 2, 2, 2]
    [],
    -- g[2, 1, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1, V 4 1 1]), (-1, [V 1 1 1, V 2 2 1, V 3 1 1, V 4 1 1]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 2 1, V 3 2 2, V 4 1 1, V 4 1 2]), (-2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 2 2, V 3 1 2, V 3 2 1, V 4 1 1, V 4 1 2])],
    -- g[2, 1, 1, 2]
    [],
    -- g[2, 1, 2, 1]
    [(-1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 2 2, V 4 1 1, V 4 1 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 2 2, V 3 1 1, V 3 1 2, V 4 1 1, V 4 1 2]), (2, [V 1 1 1, V 1 1 2, V 2 1 2, V 2 2 1, V 3 1 1, V 3 1 2, V 4 1 1, V 4 1 2])],
    -- g[2, 1, 2, 2]
    [],
    -- g[2, 2, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1]), (2, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 2, V 3 2 1, V 4 1 1, V 4 1 2])],
    -- g[2, 2, 1, 2]
    [],
    -- g[2, 2, 2, 1]
    [(-4, [V 1 1 1, V 1 1 2, V 2 1 1, V 2 1 2, V 3 1 1, V 3 1 2, V 4 1 1, V 4 1 2])],
    -- g[2, 2, 2, 2]
    []]

theorem W4_Z_degre12 :
    Certificat (nvars fmtW4) 12 (eqns id fmtW4 TW4 : List (Poly Int)) (gW4_Z.map (poly id (nvars fmtW4))) :=
  certificat_de hzI _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtW4) [Vf fmtW4 1 1 1, Vf fmtW4 1 1 2, Vf fmtW4 1 1 2, Vf fmtW4 2 1 1, Vf fmtW4 2 1 2, Vf fmtW4 2 2 2, Vf fmtW4 3 1 1, Vf fmtW4 3 2 2, Vf fmtW4 3 2 2, Vf fmtW4 4 1 1, Vf fmtW4 4 1 2, Vf fmtW4 4 1 2], by decide, by decide⟩

def gW4_F2 : List (List (Int × List Nat)) :=
  let V := Vf fmtW4
  [
    -- g[1, 1, 1, 1]
    [(1, [V 1 1 2, V 2 2 2, V 3 2 2, V 4 1 2]), (1, [V 1 2 2, V 2 1 2, V 3 2 2, V 4 1 2]), (1, [V 1 2 2, V 2 2 2, V 3 1 2, V 4 1 2])],
    -- g[1, 1, 1, 2]
    [],
    -- g[1, 1, 2, 1]
    [(1, [V 1 1 2, V 2 2 2, V 3 1 2, V 4 1 2]), (1, [V 1 2 2, V 2 1 2, V 3 1 2, V 4 1 2])],
    -- g[1, 1, 2, 2]
    [],
    -- g[1, 2, 1, 1]
    [(1, []), (1, [V 1 1 1, V 2 1 1, V 3 2 1, V 4 1 1]), (1, [V 1 2 2, V 2 1 2, V 3 1 2, V 4 1 2])],
    -- g[1, 2, 1, 2]
    [],
    -- g[1, 2, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1])],
    -- g[1, 2, 2, 2]
    [],
    -- g[2, 1, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 2 1, V 4 1 1]), (1, [V 1 1 1, V 2 2 1, V 3 1 1, V 4 1 1])],
    -- g[2, 1, 1, 2]
    [],
    -- g[2, 1, 2, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1])],
    -- g[2, 1, 2, 2]
    [],
    -- g[2, 2, 1, 1]
    [(1, [V 1 1 1, V 2 1 1, V 3 1 1, V 4 1 1])],
    -- g[2, 2, 1, 2]
    [],
    -- g[2, 2, 2, 1]
    [],
    -- g[2, 2, 2, 2]
    []]

theorem W4_F2_degre8 :
    Certificat (nvars fmtW4) 8 (eqns red2 fmtW4 TW4 : List (Poly (Fin 2))) (gW4_F2.map (poly red2 (nvars fmtW4))) :=
  certificat_de hz2 _ _ _ _ (by decide)
    ⟨0, by decide, mono (nvars fmtW4) [Vf fmtW4 1 1 1, Vf fmtW4 1 1 2, Vf fmtW4 2 1 1, Vf fmtW4 2 2 2, Vf fmtW4 3 1 1, Vf fmtW4 3 2 2, Vf fmtW4 4 1 1, Vf fmtW4 4 1 2], by decide, by decide⟩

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
#print axioms Cyc96.Wc_Z_degre9
#print axioms Cyc96.Wc_F2_degre6
#print axioms Cyc96.S_Z_degre9
#print axioms Cyc96.S_F2_degre6
#print axioms Cyc96.U3_Z_degre9
#print axioms Cyc96.U3_F2_degre6
#print axioms Cyc96.W4_Z_degre12
#print axioms Cyc96.W4_F2_degre8
