/-
CYC-0098 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Fichier 2 sur 4 : le théorème 2.3 (Cayley–Hamilton) pour n = 2 et n = 3.

(a) L'identité du théorème, dans ℤ[X, Y, s] : pour tous a, b < n,
      n s^{n−1} W_{a,b} − (n + 1) s^n δ_{a,b} = Σ_{i,j} G^{a,b}_{i,j} · (Z_{i,j} − s δ_{i,j}),
    avec W = YX, Z = XY, N = n + 1. Le membre de gauche et les générateurs Z_{i,j} − s δ_{i,j}
    sont construits à partir des définitions. Les multiplicateurs G^{a,b} sont des données,
    calculées hors de Lean par la preuve du texte (Cayley–Hamilton pour W, écrit avec e_k(Z) et
    Y Z^{j−1} X, puis Z = sI + F) ; Lean vérifie l'égalité des deux polynômes, coefficient par
    coefficient, pour tout monôme. C'est l'énoncé « n s^{n−1} W = (n + 1) s^n I_n dans R(n, n + 1) »,
    sur ℤ.
(b) Les certificats du corollaire « p | n ⇒ D_p(n) ≤ 2n » calculés par l'explorateur B
    (`B/sorties/I3_ch_F2_D4.cert.json`, `I4_ch_F3_D6.cert.json`) : certificats de l'énoncé sur
    𝔽₂ (n = 2, degré 4) et 𝔽₃ (n = 3, degré 6).

NON prouvé ici : le théorème 2.3 pour n quelconque ; le passage de (a) à (b) (réduction modulo p
et déshomogénéisation s = 1), qui n'est contrôlé que par ses deux résultats ; le passage de ℤ à
un anneau quelconque (image par ℤ → A).
-/
namespace Cyc98

abbrev Mono := List Nat
abbrev Poly (α : Type) := List (α × Mono)

def mmul : Mono → Mono → Mono
  | [], b => b
  | a, [] => a
  | x :: a, y :: b => (x + y) :: mmul a b

def deg (m : Mono) : Nat := m.foldr (· + ·) 0

def un (nv : Nat) : Mono := List.replicate nv 0

section Generique
set_option linter.unusedSectionVars false
variable {α : Type} [Add α] [Mul α] [OfNat α 0] [OfNat α 1] [DecidableEq α]
variable {κ : Type} [DecidableEq κ]

/-- Coefficient de `m` dans une somme formelle de termes (c, m'). -/
def coeff : List (α × κ) → κ → α
  | [], _ => 0
  | (c, m') :: p, m => (if m' = m then c else 0) + coeff p m

def pmul (p q : Poly α) : Poly α :=
  p.flatMap (fun t => q.map (fun u => (t.1 * u.1, mmul t.2 u.2)))

def somme (gs fs : List (Poly α)) : Poly α := (List.zipWith pmul gs fs).flatten

def delta (nv : Nat) (m : Mono) : α := if m = un nv then 1 else 0

theorem coeff_hors (hz : ∀ x : α, 0 + x = x) :
    ∀ (p : List (α × κ)) (m : κ), (∀ t ∈ p, t.2 ≠ m) → coeff p m = 0 := by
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

theorem support (hz : ∀ x : α, 0 + x = x) (p : List (α × κ)) (m : κ) (h : coeff p m ≠ 0) :
    ∃ t ∈ p, t.2 = m := by
  apply Classical.byContradiction
  intro hn
  apply h
  apply coeff_hors hz
  intro t ht he
  exact hn ⟨t, ht, he⟩

/-- Un certificat du Nullstellensatz de degré exactement `D` (définition du cycle 96). -/
structure Certificat (nv D : Nat) (fs gs : List (Poly α)) : Prop where
  longueur : gs.length = fs.length
  somme_un : ∀ m, coeff (somme gs fs) m = delta nv m
  degre : ∀ k, k < fs.length → ∀ m, coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0 → deg m ≤ D
  atteint : ∃ k, k < fs.length ∧ ∃ m, deg m = D ∧ coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0

/-! ### Normalisation par fusion (clés quelconques) -/

variable (lt : κ → κ → Bool)

def fusion : Nat → List (α × κ) → List (α × κ) → List (α × κ)
  | 0, p, q => p ++ q
  | _ + 1, [], q => q
  | _ + 1, t :: p, [] => t :: p
  | f + 1, (c, m) :: p, (d, m') :: q =>
    if m = m' then (c + d, m) :: fusion f p q
    else if lt m m' then (c, m) :: fusion f p ((d, m') :: q)
    else (d, m') :: fusion f ((c, m) :: p) q

def paires (f : Nat) : List (List (α × κ)) → List (List (α × κ))
  | a :: b :: r => fusion lt f a b :: paires f r
  | l => l

def trier (f : Nat) : Nat → List (List (α × κ)) → List (α × κ)
  | _, [] => []
  | _, [a] => a
  | 0, l => l.flatten
  | k + 1, l => trier f k (paires lt f l)

/-- Forme normale : tri par fusion, termes semblables regroupés, termes nuls retirés. -/
def normal (p : List (α × κ)) : List (α × κ) :=
  (trier lt p.length 64 (p.map (fun t => [t]))).filter (fun t => !decide (t.1 = 0))

section Lois
variable (hz : ∀ x : α, 0 + x = x) (ha : ∀ x y z : α, x + y + z = x + (y + z))
  (hc : ∀ x y : α, x + y = y + x)
include hz ha hc

theorem coeff_app (p q : List (α × κ)) (m : κ) : coeff (p ++ q) m = coeff p m + coeff q m := by
  induction p with
  | nil => simp [coeff, hz]
  | cons t p ih => obtain ⟨c, m'⟩ := t; simp only [List.cons_append, coeff, ih, ha]

theorem coeff_fusion : ∀ (f : Nat) (p q : List (α × κ)) (m : κ),
    coeff (fusion lt f p q) m = coeff p m + coeff q m := by
  intro f
  induction f with
  | zero => intro p q m; simp only [fusion]; exact coeff_app hz ha hc p q m
  | succ f ih =>
    intro p q m
    match p, q with
    | [], q => simp [fusion, coeff, hz]
    | t :: p, [] =>
      simp only [fusion]
      show coeff (t :: p) m = coeff (t :: p) m + 0
      rw [hc]; exact (hz _).symm
    | (c, m1) :: p, (d, m2) :: q =>
      simp only [fusion]
      by_cases h1 : m1 = m2
      · subst h1
        rw [if_pos rfl]
        simp only [coeff, ih]
        by_cases h3 : m1 = m
        · simp only [h3, if_true]
          rw [ha, ha, ← ha (coeff p m) d, hc (coeff p m) d, ha]
        · simp only [h3, if_false, hz]
      · rw [if_neg h1]
        by_cases h2 : lt m1 m2 = true
        · rw [if_pos h2]
          simp only [coeff, ih, ha]
        · rw [if_neg h2]
          simp only [coeff, ih]
          generalize (if m1 = m then c else 0) = A
          generalize (if m2 = m then d else 0) = B
          generalize coeff p m = P
          generalize coeff q m = Q
          rw [← ha B, hc B, ha, ha]

theorem coeff_flat_paires (f : Nat) : ∀ (l : List (List (α × κ))) (m : κ),
    coeff (paires lt f l).flatten m = coeff l.flatten m
  | [], _ => rfl
  | [_], _ => rfl
  | a :: b :: r, m => by
    simp only [paires, List.flatten_cons, coeff_app hz ha hc, coeff_fusion lt hz ha hc,
      coeff_flat_paires f r m, ha]

theorem coeff_trier (f : Nat) : ∀ (k : Nat) (l : List (List (α × κ))) (m : κ),
    coeff (trier lt f k l) m = coeff l.flatten m := by
  intro k
  induction k with
  | zero => intro l m; match l with
    | [] => rfl
    | [a] => simp [trier]
    | a :: b :: r => rfl
  | succ k ih => intro l m; match l with
    | [] => rfl
    | [a] => simp [trier]
    | a :: b :: r => simp only [trier]; rw [ih, coeff_flat_paires lt hz ha hc]

theorem coeff_normal (p : List (α × κ)) (m : κ) : coeff (normal lt p) m = coeff p m := by
  unfold normal
  have hf : ∀ q : List (α × κ), coeff (q.filter (fun t => !decide (t.1 = 0))) m = coeff q m := by
    intro q
    induction q with
    | nil => rfl
    | cons t q ih =>
      obtain ⟨c, m'⟩ := t
      by_cases h : c = 0
      · subst h; simp [List.filter, coeff, ih, hz]
      · simp [List.filter, h, coeff, ih]
  rw [hf, coeff_trier lt hz ha hc]
  induction p with
  | nil => rfl
  | cons t p ih =>
    obtain ⟨c, m'⟩ := t
    simp only [List.map_cons, List.flatten_cons, List.cons_append, List.nil_append, coeff, ih]

end Lois
end Generique

/-! ### Codage des monômes par des entiers -/

/-- Codage d'un vecteur d'exposants en base B : (e₀, e₁, …) ↦ e₀ + B e₁ + B² e₂ + ⋯ -/
def enc (B : Nat) : Mono → Nat
  | [] => 0
  | e :: m => e + B * enc B m

theorem enc_mmul (B : Nat) : ∀ a b : Mono, enc B (mmul a b) = enc B a + enc B b
  | [], b => by simp [mmul, enc]
  | x :: a, [] => by simp [mmul, enc]
  | x :: a, y :: b => by
    simp only [mmul, enc, enc_mmul B a b, Nat.mul_add]; omega

theorem deg_mmul : ∀ a b : Mono, deg (mmul a b) = deg a + deg b
  | [], b => by simp [mmul, deg]
  | x :: a, [] => by simp [mmul, deg]
  | x :: a, y :: b => by
    have := deg_mmul a b
    simp only [deg, List.foldr] at this ⊢
    simp only [mmul, List.foldr, this]; omega

theorem length_mmul : ∀ a b : Mono, a.length = b.length → (mmul a b).length = a.length
  | [], [], _ => rfl
  | x :: a, y :: b, h => by
    simp only [mmul, List.length_cons]
    rw [length_mmul a b (by simpa using h)]

theorem le_deg : ∀ m : Mono, ∀ e ∈ m, e ≤ deg m
  | [], e, h => by simp at h
  | x :: m, e, h => by
    have := le_deg m
    simp only [deg, List.foldr] at this ⊢
    rcases List.mem_cons.mp h with h | h
    · omega
    · have := this e h; omega

theorem enc_inj (B : Nat) : ∀ a b : Mono, a.length = b.length → (∀ e ∈ a, e < B) →
    (∀ e ∈ b, e < B) → enc B a = enc B b → a = b
  | [], [], _, _, _, _ => rfl
  | x :: a, y :: b, hl, ha, hb, he => by
    simp only [enc] at he
    have hx : x < B := ha x (by simp)
    have hy : y < B := hb y (by simp)
    have h1 : (x + B * enc B a) % B = (y + B * enc B b) % B := by rw [he]
    rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hx,
      Nat.mod_eq_of_lt hy] at h1
    subst h1
    have h2 : B * enc B a = B * enc B b := by omega
    have hB : 0 < B := by omega
    have h3 : enc B a = enc B b := Nat.eq_of_mul_eq_mul_left hB h2
    rw [enc_inj B a b (by simpa using hl) (fun e h => ha e (by simp [h]))
      (fun e h => hb e (by simp [h])) h3]

theorem enc_un (B nv : Nat) : enc B (un nv) = 0 := by
  induction nv with
  | zero => rfl
  | succ n ih => simp only [un, List.replicate, enc] at ih ⊢; rw [ih]; rfl

section Code
set_option linter.unusedSectionVars false
variable {α : Type} [Add α] [Mul α] [OfNat α 0] [OfNat α 1] [DecidableEq α]

def encP (B : Nat) (p : Poly α) : List (α × Nat) := p.map (fun t => (t.1, enc B t.2))

/-- Produit sur les codes : les codes s'additionnent. -/
def pmulN (p q : List (α × Nat)) : List (α × Nat) :=
  p.flatMap (fun t => q.map (fun u => (t.1 * u.1, t.2 + u.2)))

def sommeN (gs fs : List (List (α × Nat))) : List (α × Nat) := (List.zipWith pmulN gs fs).flatten

theorem encP_pmul (B : Nat) (p q : Poly α) : encP B (pmul p q) = pmulN (encP B p) (encP B q) := by
  simp only [encP, pmul, pmulN, List.map_flatMap, List.flatMap_map, List.map_map]
  congr 1; funext a; congr 1; funext u
  simp [enc_mmul]

theorem encP_somme (B : Nat) : ∀ gs fs : List (Poly α),
    encP B (somme gs fs) = sommeN (gs.map (encP B)) (fs.map (encP B))
  | [], _ => by simp [somme, sommeN, encP]
  | _ :: _, [] => by simp [somme, sommeN, encP]
  | g :: gs, f :: fs => by
    have := encP_somme B gs fs
    simp only [somme, sommeN, encP] at this ⊢
    simp only [List.zipWith_cons_cons, List.flatten_cons, List.map_append, List.map_cons, this]
    rw [← encP_pmul]; rfl

theorem coeff_enc (B : Nat) (m : Mono) (hm : ∀ e ∈ m, e < B) : ∀ p : Poly α,
    (∀ t ∈ p, t.2.length = m.length ∧ ∀ e ∈ t.2, e < B) →
    coeff (encP B p) (enc B m) = coeff p m
  | [], _ => rfl
  | (c, m') :: p, h => by
    have hp := coeff_enc B m hm p (fun t ht => h t (by simp [ht]))
    simp only [encP, List.map_cons] at hp ⊢
    simp only [coeff, hp]
    have h1 := h (c, m') (by simp)
    by_cases he : m' = m
    · subst he; simp
    · have : enc B m' ≠ enc B m := fun e => he (enc_inj B m' m h1.1 h1.2 hm e)
      simp [he, this]

theorem mem_somme : ∀ (gs fs : List (Poly α)) (t : α × Mono), t ∈ somme gs fs →
    ∃ k, k < fs.length ∧ t ∈ pmul (gs.getD k []) (fs.getD k [])
  | [], _, t, h => by simp [somme] at h
  | _ :: _, [], t, h => by simp [somme] at h
  | g :: gs, f :: fs, t, h => by
    simp only [somme, List.zipWith_cons_cons, List.flatten_cons, List.mem_append] at h
    rcases h with h | h
    · exact ⟨0, by simp, by simpa using h⟩
    · obtain ⟨k, hk, hm⟩ := mem_somme gs fs t h
      exact ⟨k + 1, by simp; omega, by simpa using hm⟩

theorem mem_pmul (p q : Poly α) (t : α × Mono) (h : t ∈ pmul p q) :
    ∃ a ∈ p, ∃ b ∈ q, t.2 = mmul a.2 b.2 := by
  simp only [pmul, List.mem_flatMap, List.mem_map] at h
  obtain ⟨a, ha, b, hb, rfl⟩ := h
  exact ⟨a, ha, b, hb, rfl⟩

/-- Contrôle rapide : longueurs, degrés des multiplicateurs et des équations, puis
forme normale de Σ g_J f_J calculée sur les codes, égale au terme constant 1. -/
def verifCert (nv D df : Nat) (fs gs : List (Poly α)) : Bool :=
  (gs.length == fs.length) &&
  (List.range fs.length).all (fun k =>
    (gs.getD k []).all (fun t => t.2.length == nv && decide (deg t.2 + df ≤ D)) &&
    (fs.getD k []).all (fun t => t.2.length == nv && decide (deg t.2 ≤ df))) &&
  decide (normal Nat.blt (sommeN (gs.map (encP (D + 1))) (fs.map (encP (D + 1)))) = [(1, 0)])

theorem certificat_de (hz : ∀ x : α, 0 + x = x) (ha : ∀ x y z : α, x + y + z = x + (y + z))
    (hc : ∀ x y : α, x + y = y + x) (nv D df : Nat) (fs gs : List (Poly α))
    (h : verifCert nv D df fs gs = true)
    (hat : ∃ k, k < fs.length ∧ ∃ m, deg m = D ∧ coeff (pmul (gs.getD k []) (fs.getD k [])) m ≠ 0) :
    Certificat nv D fs gs := by
  simp only [verifCert, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at h
  obtain ⟨⟨hl, hgf⟩, hn⟩ := h
  -- tout terme d'un produit g_k f_k est de longueur nv et de degré ≤ D
  have hprod : ∀ k, k < fs.length → ∀ t ∈ pmul (gs.getD k []) (fs.getD k []),
      t.2.length = nv ∧ deg t.2 ≤ D := by
    intro k hk t ht
    obtain ⟨a, ha', b, hb, he⟩ := mem_pmul _ _ t ht
    obtain ⟨hga, hfb⟩ := hgf k hk
    have h1 := hga a ha'
    have h2 := hfb b hb
    rw [he, length_mmul _ _ (by rw [h1.1, h2.1]), deg_mmul]
    exact ⟨h1.1, by omega⟩
  refine ⟨hl, ?_, ?_, hat⟩
  · intro m
    have hS : ∀ t ∈ somme gs fs, t.2.length = nv ∧ deg t.2 ≤ D := by
      intro t ht
      obtain ⟨k, hk, hm⟩ := mem_somme gs fs t ht
      exact hprod k hk t hm
    by_cases hb : m.length = nv ∧ ∀ e ∈ m, e < D + 1
    · rw [← coeff_enc (D + 1) m hb.2 _ (fun t ht => ⟨by rw [(hS t ht).1, hb.1],
          fun e he => Nat.lt_succ_of_le (Nat.le_trans (le_deg _ e he) (hS t ht).2)⟩),
        encP_somme, ← coeff_normal Nat.blt hz ha hc, hn]
      simp only [coeff, delta]
      by_cases h0 : m = un nv
      · subst h0; simp only [enc_un, if_true]; rw [hc]; exact hz 1
      · have : ¬ (0 = enc (D + 1) m) := by
          intro e
          apply h0
          apply enc_inj (D + 1) m (un nv) (by simp [un, hb.1]) hb.2
            (fun e he => by simp [un] at he; omega)
          rw [enc_un]; exact e.symm
        simp only [this, h0, if_false, hz]
    · have h0 : coeff (somme gs fs) m = 0 := by
        apply coeff_hors hz
        intro t ht he
        apply hb
        subst he
        exact ⟨(hS t ht).1, fun e he' => Nat.lt_succ_of_le (Nat.le_trans (le_deg _ e he') (hS t ht).2)⟩
      have h1 : ¬ m = un nv := by
        intro e; apply hb; subst e
        exact ⟨by simp [un], fun e he => by simp [un] at he; omega⟩
      simp [h0, delta, h1]
  · intro k hk m hm
    obtain ⟨t, ht, rfl⟩ := support hz _ m hm
    exact (hprod k hk t ht).2

end Code
end Cyc98

namespace Cyc98

/-! ## Les équations de l'énoncé : f_{i,j} = Σ_k x_{i,k} y_{k,j} − δ_{i,j} -/

/-- Le monôme produit des variables de la liste `vs` (avec répétitions), en `nv` variables. -/
def mono (nv : Nat) (vs : List Nat) : Mono := (List.range nv).map (fun v => vs.count v)

/-- Nombre de variables : x_{i,k} et y_{k,j}, pour i, j ∈ [N] et k ∈ [n]. -/
def nvars (n N : Nat) : Nat := 2 * n * N
/-- Numéro de la variable x_{i,k} (indices comptés depuis 0). -/
def vx (n i k : Nat) : Nat := i * n + k
/-- Numéro de la variable y_{k,j} (indices comptés depuis 0). -/
def vy (n N k j : Nat) : Nat := N * n + k * N + j

section Eq
set_option linter.unusedSectionVars false
variable {α : Type} [Add α] [Mul α] [OfNat α 0] [OfNat α 1] [DecidableEq α]

/-- f_{i,j} = Σ_{k<n} x_{i,k} y_{k,j} − δ_{i,j} ; la constante −1 du corps est `moins1`. -/
def eqn (moins1 : α) (n N i j : Nat) : Poly α :=
  (List.range n).map (fun k => ((1 : α), mono (nvars n N) [vx n i k, vy n N k j])) ++
  (if i = j then [(moins1, un (nvars n N))] else [])

/-- Les N² équations, rangées selon (i, j) dans l'ordre lexicographique. -/
def eqns (moins1 : α) (n N : Nat) : List (Poly α) :=
  (List.range N).flatMap (fun i => (List.range N).map (fun j => eqn moins1 n N i j))

/-- Multiplicateurs donnés par leurs termes (i, j, coefficient entier, variables), rangés dans
l'ordre des équations ; `ι` envoie les entiers dans le corps. -/
def mults (ι : Int → α) (n N : Nat) (l : List (Nat × Nat × Int × List Nat)) : List (Poly α) :=
  (List.range N).flatMap (fun i => (List.range N).map (fun j =>
    (l.filter (fun t => t.1 = i ∧ t.2.1 = j)).map (fun t => (ι t.2.2.1, mono (nvars n N) t.2.2.2))))

end Eq

/-- Réduction modulo p : ℤ → 𝔽_p = Fin p. -/
def red (p : Nat) [NeZero p] (c : Int) : Fin p := Fin.ofNat p (c % (p : Int)).toNat

theorem hzI : ∀ x : Int, 0 + x = x := Int.zero_add
theorem haI : ∀ x y z : Int, x + y + z = x + (y + z) := Int.add_assoc
theorem hcI : ∀ x y : Int, x + y = y + x := Int.add_comm
theorem hz2 : ∀ x : Fin 2, 0 + x = x := by decide
theorem ha2 : ∀ x y z : Fin 2, x + y + z = x + (y + z) := by decide
theorem hc2 : ∀ x y : Fin 2, x + y = y + x := by decide
theorem hz3 : ∀ x : Fin 3, 0 + x = x := by decide
theorem ha3 : ∀ x y z : Fin 3, x + y + z = x + (y + z) := by decide
theorem hc3 : ∀ x y : Fin 3, x + y = y + x := by decide

end Cyc98

namespace Cyc98

/-! ## Égalité formelle de deux polynômes à coefficients entiers -/

def negP (p : List (Int × Nat)) : List (Int × Nat) := p.map (fun t => (-t.1, t.2))

theorem coeff_negP : ∀ (p : List (Int × Nat)) (k : Nat), coeff (negP p) k = - coeff p k
  | [], _ => rfl
  | (c, k') :: p, k => by
    have ih := coeff_negP p k
    simp only [negP, List.map_cons, coeff] at ih ⊢
    rw [ih]
    by_cases h : k' = k <;> simp [h] <;> omega

/-- Contrôle de l'égalité p = Σ g_J f_J : longueurs, bornes de degré, puis forme normale de
p − Σ g_J f_J, calculée sur les codes, vide. -/
def verifEgal (nv D df : Nat) (p : Poly Int) (fs gs : List (Poly Int)) : Bool :=
  (gs.length == fs.length) &&
  p.all (fun t => t.2.length == nv && decide (deg t.2 ≤ D)) &&
  (List.range fs.length).all (fun k =>
    (gs.getD k []).all (fun t => t.2.length == nv && decide (deg t.2 + df ≤ D)) &&
    (fs.getD k []).all (fun t => t.2.length == nv && decide (deg t.2 ≤ df))) &&
  decide (normal Nat.blt (encP (D + 1) p ++ negP (sommeN (gs.map (encP (D + 1))) (fs.map (encP (D + 1))))) = [])

theorem egal_de (nv D df : Nat) (p : Poly Int) (fs gs : List (Poly Int))
    (h : verifEgal nv D df p fs gs = true) : ∀ m, coeff p m = coeff (somme gs fs) m := by
  simp only [verifEgal, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
    List.mem_range] at h
  obtain ⟨⟨⟨hl, hp⟩, hgf⟩, hn⟩ := h
  have hS : ∀ t ∈ somme gs fs, t.2.length = nv ∧ deg t.2 ≤ D := by
    intro t ht
    obtain ⟨k, hk, hm⟩ := mem_somme gs fs t ht
    obtain ⟨a, ha', b, hb, he⟩ := mem_pmul _ _ t hm
    obtain ⟨hga, hfb⟩ := hgf k hk
    have h1 := hga a ha'
    have h2 := hfb b hb
    rw [he, length_mmul _ _ (by rw [h1.1, h2.1]), deg_mmul]
    exact ⟨h1.1, by omega⟩
  intro m
  by_cases hb : m.length = nv ∧ ∀ e ∈ m, e < D + 1
  · have hbd : ∀ (q : Poly Int), (∀ t ∈ q, t.2.length = nv ∧ deg t.2 ≤ D) →
        ∀ t ∈ q, t.2.length = m.length ∧ ∀ e ∈ t.2, e < D + 1 := by
      intro q hq t ht
      exact ⟨by rw [(hq t ht).1, hb.1],
        fun e he => Nat.lt_succ_of_le (Nat.le_trans (le_deg _ e he) (hq t ht).2)⟩
    have e1 := coeff_enc (D + 1) m hb.2 p (hbd p (fun t ht => by
      have := hp t ht; simpa using this))
    have e2 := coeff_enc (D + 1) m hb.2 (somme gs fs) (hbd _ hS)
    rw [encP_somme] at e2
    have e3 := coeff_normal Nat.blt Int.zero_add Int.add_assoc Int.add_comm
      (encP (D + 1) p ++ negP (sommeN (gs.map (encP (D + 1))) (fs.map (encP (D + 1))))) (enc (D + 1) m)
    rw [hn, coeff_app Int.zero_add Int.add_assoc Int.add_comm, coeff_negP] at e3
    simp only [coeff] at e3
    rw [← e1, ← e2]; omega
  · have hz : ∀ q : Poly Int, (∀ t ∈ q, t.2.length = nv ∧ deg t.2 ≤ D) → coeff q m = 0 := by
      intro q hq
      apply coeff_hors Int.zero_add
      intro t ht he
      apply hb; subst he
      exact ⟨(hq t ht).1, fun e he' => Nat.lt_succ_of_le (Nat.le_trans (le_deg _ e he') (hq t ht).2)⟩
    rw [hz p (fun t ht => by
      have := hp t ht; simpa using this),
      hz _ hS]

/-! ## Le théorème 2.3 (Cayley–Hamilton) comme identité de ℤ[X, Y, s]

Variables : celles de l'énoncé, puis s, de numéro 2nN. -/

def nvH (n N : Nat) : Nat := nvars n N + 1
def vs (n N : Nat) : Nat := nvars n N

/-- Z_{i,j} − s δ_{i,j}, avec Z = XY : les générateurs de l'idéal I. -/
def eqnH (n N i j : Nat) : Poly Int :=
  (List.range n).map (fun k => ((1 : Int), mono (nvH n N) [vx n i k, vy n N k j])) ++
  (if i = j then [(-1, mono (nvH n N) [vs n N])] else [])

def eqnsH (n N : Nat) : List (Poly Int) :=
  (List.range N).flatMap (fun i => (List.range N).map (fun j => eqnH n N i j))

/-- n s^{n−1} W_{a,b} − (n + 1) s^n δ_{a,b}, avec W = YX, W_{a,b} = Σ_{i<N} y_{a,i} x_{i,b}. -/
def cibleCH (n N a b : Nat) : Poly Int :=
  (List.range N).map (fun i => ((n : Int),
    mono (nvH n N) (List.replicate (n - 1) (vs n N) ++ [vy n N a i, vx n i b]))) ++
  (if a = b then [(-((n : Int) + 1), mono (nvH n N) (List.replicate n (vs n N)))] else [])

/-- Les multiplicateurs G^{a,b}, rangés comme les équations. -/
def multsH (n N : Nat) (l : List (Nat × Nat × Int × List Nat)) : List (Poly Int) :=
  (List.range N).flatMap (fun i => (List.range N).map (fun j =>
    (l.filter (fun t => t.1 = i ∧ t.2.1 = j)).map (fun t => (t.2.2.1, mono (nvH n N) t.2.2.2))))

end Cyc98
namespace Cyc98
namespace H2
def X (i k : Nat) : Nat := vx 2 i k
def Y (k j : Nat) : Nat := vy 2 3 k j
def S : Nat := vs 2 3
end H2
open H2 in
/-- G^{a,b}, pour a, b < 2, dans l'ordre (a, b) lexicographique. -/
def gCH2 : List (List (Nat × Nat × Int × List Nat)) := [  -- G^{0,0}
  [(0, 0, 1, [X 1 1, Y 1 1]),
   (0, 0, 1, [X 2 1, Y 1 2]),
   (0, 1, -1, [X 1 1, Y 1 0]),
   (0, 2, -1, [X 2 1, Y 1 0]),
   (1, 0, 1, [X 0 0, Y 0 1]),
   (1, 1, 1, [S]),
   (1, 1, -1, [X 0 0, Y 0 0]),
   (1, 1, 1, [X 2 1, Y 1 2]),
   (1, 2, -1, [X 2 1, Y 1 1]),
   (2, 0, 1, [X 0 0, Y 0 2]),
   (2, 1, 1, [X 1 0, Y 0 2]),
   (2, 2, 2, [S]),
   (2, 2, -1, [X 0 0, Y 0 0]),
   (2, 2, -1, [X 1 0, Y 0 1])],
  -- G^{0,1}
  [(0, 0, -1, [X 1 1, Y 0 1]),
   (0, 0, -1, [X 2 1, Y 0 2]),
   (0, 1, 1, [X 1 1, Y 0 0]),
   (0, 2, 1, [X 2 1, Y 0 0]),
   (1, 0, 1, [X 0 1, Y 0 1]),
   (1, 1, -1, [X 0 1, Y 0 0]),
   (1, 1, -1, [X 2 1, Y 0 2]),
   (1, 2, 1, [X 2 1, Y 0 1]),
   (2, 0, 1, [X 0 1, Y 0 2]),
   (2, 1, 1, [X 1 1, Y 0 2]),
   (2, 2, -1, [X 0 1, Y 0 0]),
   (2, 2, -1, [X 1 1, Y 0 1])],
  -- G^{1,0}
  [(0, 0, -1, [X 1 0, Y 1 1]),
   (0, 0, -1, [X 2 0, Y 1 2]),
   (0, 1, 1, [X 1 0, Y 1 0]),
   (0, 2, 1, [X 2 0, Y 1 0]),
   (1, 0, 1, [X 0 0, Y 1 1]),
   (1, 1, -1, [X 0 0, Y 1 0]),
   (1, 1, -1, [X 2 0, Y 1 2]),
   (1, 2, 1, [X 2 0, Y 1 1]),
   (2, 0, 1, [X 0 0, Y 1 2]),
   (2, 1, 1, [X 1 0, Y 1 2]),
   (2, 2, -1, [X 0 0, Y 1 0]),
   (2, 2, -1, [X 1 0, Y 1 1])],
  -- G^{1,1}
  [(0, 0, 1, [X 1 0, Y 0 1]),
   (0, 0, 1, [X 2 0, Y 0 2]),
   (0, 1, -1, [X 1 0, Y 0 0]),
   (0, 2, -1, [X 2 0, Y 0 0]),
   (1, 0, 1, [X 0 1, Y 1 1]),
   (1, 1, 1, [S]),
   (1, 1, -1, [X 0 1, Y 1 0]),
   (1, 1, 1, [X 2 0, Y 0 2]),
   (1, 2, -1, [X 2 0, Y 0 1]),
   (2, 0, 1, [X 0 1, Y 1 2]),
   (2, 1, 1, [X 1 1, Y 1 2]),
   (2, 2, 2, [S]),
   (2, 2, -1, [X 0 1, Y 1 0]),
   (2, 2, -1, [X 1 1, Y 1 1])]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
/-- Théorème 2.3 pour n = 2 : dans ℤ[X, Y, s], pour tous a, b < 2,
2 s^1 W_{a,b} − 3 s^2 δ_{a,b} = Σ_{i,j} G^{a,b}_{i,j} (Z_{i,j} − s δ_{i,j}), égalité de polynômes. -/
theorem cayley_hamilton_2 : ∀ a b, a < 2 → b < 2 → ∀ m,
    coeff (cibleCH 2 3 a b) m = coeff (somme (multsH 2 3 (gCH2.getD (a * 2 + b) [])) (eqnsH 2 3)) m := by
  have h : (List.range 2).all (fun a => (List.range 2).all (fun b =>
      verifEgal (nvH 2 3) 4 2 (cibleCH 2 3 a b) (eqnsH 2 3)
        (multsH 2 3 (gCH2.getD (a * 2 + b) [])))) = true := by decide
  intro a b ha hb
  simp only [List.all_eq_true, List.mem_range] at h
  exact egal_de _ _ _ _ _ _ (h a ha b hb)
end Cyc98

namespace Cyc98
namespace H3
def X (i k : Nat) : Nat := vx 3 i k
def Y (k j : Nat) : Nat := vy 3 4 k j
def S : Nat := vs 3 4
end H3
open H3 in
/-- G^{a,b}, pour a, b < 3, dans l'ordre (a, b) lexicographique. -/
def gCH3 : List (List (Nat × Nat × Int × List Nat)) := [  -- G^{0,0}
  [(0, 0, 1, [X 1 1, X 2 2, Y 1 1, Y 2 2]),
   (0, 0, -1, [X 1 1, X 2 2, Y 1 2, Y 2 1]),
   (0, 0, 1, [X 1 1, X 3 2, Y 1 1, Y 2 3]),
   (0, 0, -1, [X 1 1, X 3 2, Y 1 3, Y 2 1]),
   (0, 0, -1, [X 1 2, X 2 1, Y 1 1, Y 2 2]),
   (0, 0, 1, [X 1 2, X 2 1, Y 1 2, Y 2 1]),
   (0, 0, -1, [X 1 2, X 3 1, Y 1 1, Y 2 3]),
   (0, 0, 1, [X 1 2, X 3 1, Y 1 3, Y 2 1]),
   (0, 0, 1, [X 2 1, X 3 2, Y 1 2, Y 2 3]),
   (0, 0, -1, [X 2 1, X 3 2, Y 1 3, Y 2 2]),
   (0, 0, -1, [X 2 2, X 3 1, Y 1 2, Y 2 3]),
   (0, 0, 1, [X 2 2, X 3 1, Y 1 3, Y 2 2]),
   (0, 1, -1, [X 1 1, X 2 2, Y 1 0, Y 2 2]),
   (0, 1, 1, [X 1 1, X 2 2, Y 1 2, Y 2 0]),
   (0, 1, -1, [X 1 1, X 3 2, Y 1 0, Y 2 3]),
   (0, 1, 1, [X 1 1, X 3 2, Y 1 3, Y 2 0]),
   (0, 1, 1, [X 1 2, X 2 1, Y 1 0, Y 2 2]),
   (0, 1, -1, [X 1 2, X 2 1, Y 1 2, Y 2 0]),
   (0, 1, 1, [X 1 2, X 3 1, Y 1 0, Y 2 3]),
   (0, 1, -1, [X 1 2, X 3 1, Y 1 3, Y 2 0]),
   (0, 2, 1, [X 1 1, X 2 2, Y 1 0, Y 2 1]),
   (0, 2, -1, [X 1 1, X 2 2, Y 1 1, Y 2 0]),
   (0, 2, -1, [X 1 2, X 2 1, Y 1 0, Y 2 1]),
   (0, 2, 1, [X 1 2, X 2 1, Y 1 1, Y 2 0]),
   (0, 2, -1, [X 2 1, X 3 2, Y 1 0, Y 2 3]),
   (0, 2, 1, [X 2 1, X 3 2, Y 1 3, Y 2 0]),
   (0, 2, 1, [X 2 2, X 3 1, Y 1 0, Y 2 3]),
   (0, 2, -1, [X 2 2, X 3 1, Y 1 3, Y 2 0]),
   (0, 3, 1, [X 1 1, X 3 2, Y 1 0, Y 2 1]),
   (0, 3, -1, [X 1 1, X 3 2, Y 1 1, Y 2 0]),
   (0, 3, -1, [X 1 2, X 3 1, Y 1 0, Y 2 1]),
   (0, 3, 1, [X 1 2, X 3 1, Y 1 1, Y 2 0]),
   (0, 3, 1, [X 2 1, X 3 2, Y 1 0, Y 2 2]),
   (0, 3, -1, [X 2 1, X 3 2, Y 1 2, Y 2 0]),
   (0, 3, -1, [X 2 2, X 3 1, Y 1 0, Y 2 2]),
   (0, 3, 1, [X 2 2, X 3 1, Y 1 2, Y 2 0]),
   (1, 0, 1, [X 0 0, X 2 1, Y 0 1, Y 1 2]),
   (1, 0, -1, [X 0 0, X 2 1, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 0, X 2 2, Y 0 1, Y 2 2]),
   (1, 0, -1, [X 0 0, X 2 2, Y 0 2, Y 2 1]),
   (1, 0, 1, [X 0 0, X 3 1, Y 0 1, Y 1 3]),
   (1, 0, -1, [X 0 0, X 3 1, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 0, X 3 2, Y 0 1, Y 2 3]),
   (1, 0, -1, [X 0 0, X 3 2, Y 0 3, Y 2 1]),
   (1, 1, 1, [S, X 2 1, Y 1 2]),
   (1, 1, 1, [S, X 2 2, Y 2 2]),
   (1, 1, 1, [S, X 3 1, Y 1 3]),
   (1, 1, 1, [S, X 3 2, Y 2 3]),
   (1, 1, -1, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
   (1, 1, 1, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 0, X 2 2, Y 0 0, Y 2 2]),
   (1, 1, 1, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
   (1, 1, -1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
   (1, 1, 1, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
   (1, 1, 1, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
   (1, 1, 1, [X 2 1, X 3 2, Y 1 2, Y 2 3]),
   (1, 1, -1, [X 2 1, X 3 2, Y 1 3, Y 2 2]),
   (1, 1, -1, [X 2 2, X 3 1, Y 1 2, Y 2 3]),
   (1, 1, 1, [X 2 2, X 3 1, Y 1 3, Y 2 2]),
   (1, 2, -1, [S, X 2 1, Y 1 1]),
   (1, 2, -1, [S, X 2 2, Y 2 1]),
   (1, 2, 1, [X 0 0, X 2 1, Y 0 0, Y 1 1]),
   (1, 2, -1, [X 0 0, X 2 1, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 0, X 2 2, Y 0 0, Y 2 1]),
   (1, 2, -1, [X 0 0, X 2 2, Y 0 1, Y 2 0]),
   (1, 2, -1, [X 2 1, X 3 2, Y 1 1, Y 2 3]),
   (1, 2, 1, [X 2 1, X 3 2, Y 1 3, Y 2 1]),
   (1, 2, 1, [X 2 2, X 3 1, Y 1 1, Y 2 3]),
   (1, 2, -1, [X 2 2, X 3 1, Y 1 3, Y 2 1]),
   (1, 3, -1, [S, X 3 1, Y 1 1]),
   (1, 3, -1, [S, X 3 2, Y 2 1]),
   (1, 3, 1, [X 0 0, X 3 1, Y 0 0, Y 1 1]),
   (1, 3, -1, [X 0 0, X 3 1, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 0, X 3 2, Y 0 0, Y 2 1]),
   (1, 3, -1, [X 0 0, X 3 2, Y 0 1, Y 2 0]),
   (1, 3, 1, [X 2 1, X 3 2, Y 1 1, Y 2 2]),
   (1, 3, -1, [X 2 1, X 3 2, Y 1 2, Y 2 1]),
   (1, 3, -1, [X 2 2, X 3 1, Y 1 1, Y 2 2]),
   (1, 3, 1, [X 2 2, X 3 1, Y 1 2, Y 2 1]),
   (2, 0, 1, [S, X 0 0, Y 0 2]),
   (2, 0, 1, [X 0 0, X 3 1, Y 0 2, Y 1 3]),
   (2, 0, -1, [X 0 0, X 3 1, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 0, X 3 2, Y 0 2, Y 2 3]),
   (2, 0, -1, [X 0 0, X 3 2, Y 0 3, Y 2 2]),
   (2, 1, 1, [S, X 1 0, Y 0 2]),
   (2, 1, 1, [X 1 0, X 3 1, Y 0 2, Y 1 3]),
   (2, 1, -1, [X 1 0, X 3 1, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 0, X 3 2, Y 0 2, Y 2 3]),
   (2, 1, -1, [X 1 0, X 3 2, Y 0 3, Y 2 2]),
   (2, 2, 1, [S, S]),
   (2, 2, -1, [S, X 0 0, Y 0 0]),
   (2, 2, -1, [S, X 1 0, Y 0 1]),
   (2, 2, 2, [S, X 3 1, Y 1 3]),
   (2, 2, 2, [S, X 3 2, Y 2 3]),
   (2, 2, -1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
   (2, 2, 1, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
   (2, 2, 1, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
   (2, 2, -1, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
   (2, 2, 1, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
   (2, 2, 1, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
   (2, 3, -2, [S, X 3 1, Y 1 2]),
   (2, 3, -2, [S, X 3 2, Y 2 2]),
   (2, 3, 1, [X 0 0, X 3 1, Y 0 0, Y 1 2]),
   (2, 3, -1, [X 0 0, X 3 1, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 0, X 3 2, Y 0 0, Y 2 2]),
   (2, 3, -1, [X 0 0, X 3 2, Y 0 2, Y 2 0]),
   (2, 3, 1, [X 1 0, X 3 1, Y 0 1, Y 1 2]),
   (2, 3, -1, [X 1 0, X 3 1, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 0, X 3 2, Y 0 1, Y 2 2]),
   (2, 3, -1, [X 1 0, X 3 2, Y 0 2, Y 2 1]),
   (3, 0, 2, [S, X 0 0, Y 0 3]),
   (3, 1, 2, [S, X 1 0, Y 0 3]),
   (3, 2, 2, [S, X 2 0, Y 0 3]),
   (3, 3, 3, [S, S]),
   (3, 3, -2, [S, X 0 0, Y 0 0]),
   (3, 3, -2, [S, X 1 0, Y 0 1]),
   (3, 3, -2, [S, X 2 0, Y 0 2])],
  -- G^{0,1}
  [(0, 0, -1, [X 1 1, X 2 2, Y 0 1, Y 2 2]),
   (0, 0, 1, [X 1 1, X 2 2, Y 0 2, Y 2 1]),
   (0, 0, -1, [X 1 1, X 3 2, Y 0 1, Y 2 3]),
   (0, 0, 1, [X 1 1, X 3 2, Y 0 3, Y 2 1]),
   (0, 0, 1, [X 1 2, X 2 1, Y 0 1, Y 2 2]),
   (0, 0, -1, [X 1 2, X 2 1, Y 0 2, Y 2 1]),
   (0, 0, 1, [X 1 2, X 3 1, Y 0 1, Y 2 3]),
   (0, 0, -1, [X 1 2, X 3 1, Y 0 3, Y 2 1]),
   (0, 0, -1, [X 2 1, X 3 2, Y 0 2, Y 2 3]),
   (0, 0, 1, [X 2 1, X 3 2, Y 0 3, Y 2 2]),
   (0, 0, 1, [X 2 2, X 3 1, Y 0 2, Y 2 3]),
   (0, 0, -1, [X 2 2, X 3 1, Y 0 3, Y 2 2]),
   (0, 1, 1, [X 1 1, X 2 2, Y 0 0, Y 2 2]),
   (0, 1, -1, [X 1 1, X 2 2, Y 0 2, Y 2 0]),
   (0, 1, 1, [X 1 1, X 3 2, Y 0 0, Y 2 3]),
   (0, 1, -1, [X 1 1, X 3 2, Y 0 3, Y 2 0]),
   (0, 1, -1, [X 1 2, X 2 1, Y 0 0, Y 2 2]),
   (0, 1, 1, [X 1 2, X 2 1, Y 0 2, Y 2 0]),
   (0, 1, -1, [X 1 2, X 3 1, Y 0 0, Y 2 3]),
   (0, 1, 1, [X 1 2, X 3 1, Y 0 3, Y 2 0]),
   (0, 2, -1, [X 1 1, X 2 2, Y 0 0, Y 2 1]),
   (0, 2, 1, [X 1 1, X 2 2, Y 0 1, Y 2 0]),
   (0, 2, 1, [X 1 2, X 2 1, Y 0 0, Y 2 1]),
   (0, 2, -1, [X 1 2, X 2 1, Y 0 1, Y 2 0]),
   (0, 2, 1, [X 2 1, X 3 2, Y 0 0, Y 2 3]),
   (0, 2, -1, [X 2 1, X 3 2, Y 0 3, Y 2 0]),
   (0, 2, -1, [X 2 2, X 3 1, Y 0 0, Y 2 3]),
   (0, 2, 1, [X 2 2, X 3 1, Y 0 3, Y 2 0]),
   (0, 3, -1, [X 1 1, X 3 2, Y 0 0, Y 2 1]),
   (0, 3, 1, [X 1 1, X 3 2, Y 0 1, Y 2 0]),
   (0, 3, 1, [X 1 2, X 3 1, Y 0 0, Y 2 1]),
   (0, 3, -1, [X 1 2, X 3 1, Y 0 1, Y 2 0]),
   (0, 3, -1, [X 2 1, X 3 2, Y 0 0, Y 2 2]),
   (0, 3, 1, [X 2 1, X 3 2, Y 0 2, Y 2 0]),
   (0, 3, 1, [X 2 2, X 3 1, Y 0 0, Y 2 2]),
   (0, 3, -1, [X 2 2, X 3 1, Y 0 2, Y 2 0]),
   (1, 0, 1, [X 0 1, X 2 1, Y 0 1, Y 1 2]),
   (1, 0, -1, [X 0 1, X 2 1, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 1, X 2 2, Y 0 1, Y 2 2]),
   (1, 0, -1, [X 0 1, X 2 2, Y 0 2, Y 2 1]),
   (1, 0, 1, [X 0 1, X 3 1, Y 0 1, Y 1 3]),
   (1, 0, -1, [X 0 1, X 3 1, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 1, X 3 2, Y 0 1, Y 2 3]),
   (1, 0, -1, [X 0 1, X 3 2, Y 0 3, Y 2 1]),
   (1, 1, -1, [S, X 2 1, Y 0 2]),
   (1, 1, -1, [S, X 3 1, Y 0 3]),
   (1, 1, -1, [X 0 1, X 2 1, Y 0 0, Y 1 2]),
   (1, 1, 1, [X 0 1, X 2 1, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 1, X 2 2, Y 0 0, Y 2 2]),
   (1, 1, 1, [X 0 1, X 2 2, Y 0 2, Y 2 0]),
   (1, 1, -1, [X 0 1, X 3 1, Y 0 0, Y 1 3]),
   (1, 1, 1, [X 0 1, X 3 1, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 1, X 3 2, Y 0 0, Y 2 3]),
   (1, 1, 1, [X 0 1, X 3 2, Y 0 3, Y 2 0]),
   (1, 1, -1, [X 2 1, X 3 2, Y 0 2, Y 2 3]),
   (1, 1, 1, [X 2 1, X 3 2, Y 0 3, Y 2 2]),
   (1, 1, 1, [X 2 2, X 3 1, Y 0 2, Y 2 3]),
   (1, 1, -1, [X 2 2, X 3 1, Y 0 3, Y 2 2]),
   (1, 2, 1, [S, X 2 1, Y 0 1]),
   (1, 2, 1, [X 0 1, X 2 1, Y 0 0, Y 1 1]),
   (1, 2, -1, [X 0 1, X 2 1, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 1, X 2 2, Y 0 0, Y 2 1]),
   (1, 2, -1, [X 0 1, X 2 2, Y 0 1, Y 2 0]),
   (1, 2, 1, [X 2 1, X 3 2, Y 0 1, Y 2 3]),
   (1, 2, -1, [X 2 1, X 3 2, Y 0 3, Y 2 1]),
   (1, 2, -1, [X 2 2, X 3 1, Y 0 1, Y 2 3]),
   (1, 2, 1, [X 2 2, X 3 1, Y 0 3, Y 2 1]),
   (1, 3, 1, [S, X 3 1, Y 0 1]),
   (1, 3, 1, [X 0 1, X 3 1, Y 0 0, Y 1 1]),
   (1, 3, -1, [X 0 1, X 3 1, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 1, X 3 2, Y 0 0, Y 2 1]),
   (1, 3, -1, [X 0 1, X 3 2, Y 0 1, Y 2 0]),
   (1, 3, -1, [X 2 1, X 3 2, Y 0 1, Y 2 2]),
   (1, 3, 1, [X 2 1, X 3 2, Y 0 2, Y 2 1]),
   (1, 3, 1, [X 2 2, X 3 1, Y 0 1, Y 2 2]),
   (1, 3, -1, [X 2 2, X 3 1, Y 0 2, Y 2 1]),
   (2, 0, 1, [S, X 0 1, Y 0 2]),
   (2, 0, 1, [X 0 1, X 3 1, Y 0 2, Y 1 3]),
   (2, 0, -1, [X 0 1, X 3 1, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 1, X 3 2, Y 0 2, Y 2 3]),
   (2, 0, -1, [X 0 1, X 3 2, Y 0 3, Y 2 2]),
   (2, 1, 1, [S, X 1 1, Y 0 2]),
   (2, 1, 1, [X 1 1, X 3 1, Y 0 2, Y 1 3]),
   (2, 1, -1, [X 1 1, X 3 1, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 1, X 3 2, Y 0 2, Y 2 3]),
   (2, 1, -1, [X 1 1, X 3 2, Y 0 3, Y 2 2]),
   (2, 2, -1, [S, X 0 1, Y 0 0]),
   (2, 2, -1, [S, X 1 1, Y 0 1]),
   (2, 2, -2, [S, X 3 1, Y 0 3]),
   (2, 2, -1, [X 0 1, X 3 1, Y 0 0, Y 1 3]),
   (2, 2, 1, [X 0 1, X 3 1, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 1, X 3 2, Y 0 0, Y 2 3]),
   (2, 2, 1, [X 0 1, X 3 2, Y 0 3, Y 2 0]),
   (2, 2, -1, [X 1 1, X 3 1, Y 0 1, Y 1 3]),
   (2, 2, 1, [X 1 1, X 3 1, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 1, X 3 2, Y 0 1, Y 2 3]),
   (2, 2, 1, [X 1 1, X 3 2, Y 0 3, Y 2 1]),
   (2, 3, 2, [S, X 3 1, Y 0 2]),
   (2, 3, 1, [X 0 1, X 3 1, Y 0 0, Y 1 2]),
   (2, 3, -1, [X 0 1, X 3 1, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 1, X 3 2, Y 0 0, Y 2 2]),
   (2, 3, -1, [X 0 1, X 3 2, Y 0 2, Y 2 0]),
   (2, 3, 1, [X 1 1, X 3 1, Y 0 1, Y 1 2]),
   (2, 3, -1, [X 1 1, X 3 1, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 1, X 3 2, Y 0 1, Y 2 2]),
   (2, 3, -1, [X 1 1, X 3 2, Y 0 2, Y 2 1]),
   (3, 0, 2, [S, X 0 1, Y 0 3]),
   (3, 1, 2, [S, X 1 1, Y 0 3]),
   (3, 2, 2, [S, X 2 1, Y 0 3]),
   (3, 3, -2, [S, X 0 1, Y 0 0]),
   (3, 3, -2, [S, X 1 1, Y 0 1]),
   (3, 3, -2, [S, X 2 1, Y 0 2])],
  -- G^{0,2}
  [(0, 0, 1, [X 1 1, X 2 2, Y 0 1, Y 1 2]),
   (0, 0, -1, [X 1 1, X 2 2, Y 0 2, Y 1 1]),
   (0, 0, 1, [X 1 1, X 3 2, Y 0 1, Y 1 3]),
   (0, 0, -1, [X 1 1, X 3 2, Y 0 3, Y 1 1]),
   (0, 0, -1, [X 1 2, X 2 1, Y 0 1, Y 1 2]),
   (0, 0, 1, [X 1 2, X 2 1, Y 0 2, Y 1 1]),
   (0, 0, -1, [X 1 2, X 3 1, Y 0 1, Y 1 3]),
   (0, 0, 1, [X 1 2, X 3 1, Y 0 3, Y 1 1]),
   (0, 0, 1, [X 2 1, X 3 2, Y 0 2, Y 1 3]),
   (0, 0, -1, [X 2 1, X 3 2, Y 0 3, Y 1 2]),
   (0, 0, -1, [X 2 2, X 3 1, Y 0 2, Y 1 3]),
   (0, 0, 1, [X 2 2, X 3 1, Y 0 3, Y 1 2]),
   (0, 1, -1, [X 1 1, X 2 2, Y 0 0, Y 1 2]),
   (0, 1, 1, [X 1 1, X 2 2, Y 0 2, Y 1 0]),
   (0, 1, -1, [X 1 1, X 3 2, Y 0 0, Y 1 3]),
   (0, 1, 1, [X 1 1, X 3 2, Y 0 3, Y 1 0]),
   (0, 1, 1, [X 1 2, X 2 1, Y 0 0, Y 1 2]),
   (0, 1, -1, [X 1 2, X 2 1, Y 0 2, Y 1 0]),
   (0, 1, 1, [X 1 2, X 3 1, Y 0 0, Y 1 3]),
   (0, 1, -1, [X 1 2, X 3 1, Y 0 3, Y 1 0]),
   (0, 2, 1, [X 1 1, X 2 2, Y 0 0, Y 1 1]),
   (0, 2, -1, [X 1 1, X 2 2, Y 0 1, Y 1 0]),
   (0, 2, -1, [X 1 2, X 2 1, Y 0 0, Y 1 1]),
   (0, 2, 1, [X 1 2, X 2 1, Y 0 1, Y 1 0]),
   (0, 2, -1, [X 2 1, X 3 2, Y 0 0, Y 1 3]),
   (0, 2, 1, [X 2 1, X 3 2, Y 0 3, Y 1 0]),
   (0, 2, 1, [X 2 2, X 3 1, Y 0 0, Y 1 3]),
   (0, 2, -1, [X 2 2, X 3 1, Y 0 3, Y 1 0]),
   (0, 3, 1, [X 1 1, X 3 2, Y 0 0, Y 1 1]),
   (0, 3, -1, [X 1 1, X 3 2, Y 0 1, Y 1 0]),
   (0, 3, -1, [X 1 2, X 3 1, Y 0 0, Y 1 1]),
   (0, 3, 1, [X 1 2, X 3 1, Y 0 1, Y 1 0]),
   (0, 3, 1, [X 2 1, X 3 2, Y 0 0, Y 1 2]),
   (0, 3, -1, [X 2 1, X 3 2, Y 0 2, Y 1 0]),
   (0, 3, -1, [X 2 2, X 3 1, Y 0 0, Y 1 2]),
   (0, 3, 1, [X 2 2, X 3 1, Y 0 2, Y 1 0]),
   (1, 0, 1, [X 0 2, X 2 1, Y 0 1, Y 1 2]),
   (1, 0, -1, [X 0 2, X 2 1, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 2, X 2 2, Y 0 1, Y 2 2]),
   (1, 0, -1, [X 0 2, X 2 2, Y 0 2, Y 2 1]),
   (1, 0, 1, [X 0 2, X 3 1, Y 0 1, Y 1 3]),
   (1, 0, -1, [X 0 2, X 3 1, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 2, X 3 2, Y 0 1, Y 2 3]),
   (1, 0, -1, [X 0 2, X 3 2, Y 0 3, Y 2 1]),
   (1, 1, -1, [S, X 2 2, Y 0 2]),
   (1, 1, -1, [S, X 3 2, Y 0 3]),
   (1, 1, -1, [X 0 2, X 2 1, Y 0 0, Y 1 2]),
   (1, 1, 1, [X 0 2, X 2 1, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 2, X 2 2, Y 0 0, Y 2 2]),
   (1, 1, 1, [X 0 2, X 2 2, Y 0 2, Y 2 0]),
   (1, 1, -1, [X 0 2, X 3 1, Y 0 0, Y 1 3]),
   (1, 1, 1, [X 0 2, X 3 1, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 2, X 3 2, Y 0 0, Y 2 3]),
   (1, 1, 1, [X 0 2, X 3 2, Y 0 3, Y 2 0]),
   (1, 1, 1, [X 2 1, X 3 2, Y 0 2, Y 1 3]),
   (1, 1, -1, [X 2 1, X 3 2, Y 0 3, Y 1 2]),
   (1, 1, -1, [X 2 2, X 3 1, Y 0 2, Y 1 3]),
   (1, 1, 1, [X 2 2, X 3 1, Y 0 3, Y 1 2]),
   (1, 2, 1, [S, X 2 2, Y 0 1]),
   (1, 2, 1, [X 0 2, X 2 1, Y 0 0, Y 1 1]),
   (1, 2, -1, [X 0 2, X 2 1, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 2, X 2 2, Y 0 0, Y 2 1]),
   (1, 2, -1, [X 0 2, X 2 2, Y 0 1, Y 2 0]),
   (1, 2, -1, [X 2 1, X 3 2, Y 0 1, Y 1 3]),
   (1, 2, 1, [X 2 1, X 3 2, Y 0 3, Y 1 1]),
   (1, 2, 1, [X 2 2, X 3 1, Y 0 1, Y 1 3]),
   (1, 2, -1, [X 2 2, X 3 1, Y 0 3, Y 1 1]),
   (1, 3, 1, [S, X 3 2, Y 0 1]),
   (1, 3, 1, [X 0 2, X 3 1, Y 0 0, Y 1 1]),
   (1, 3, -1, [X 0 2, X 3 1, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 2, X 3 2, Y 0 0, Y 2 1]),
   (1, 3, -1, [X 0 2, X 3 2, Y 0 1, Y 2 0]),
   (1, 3, 1, [X 2 1, X 3 2, Y 0 1, Y 1 2]),
   (1, 3, -1, [X 2 1, X 3 2, Y 0 2, Y 1 1]),
   (1, 3, -1, [X 2 2, X 3 1, Y 0 1, Y 1 2]),
   (1, 3, 1, [X 2 2, X 3 1, Y 0 2, Y 1 1]),
   (2, 0, 1, [S, X 0 2, Y 0 2]),
   (2, 0, 1, [X 0 2, X 3 1, Y 0 2, Y 1 3]),
   (2, 0, -1, [X 0 2, X 3 1, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 2, X 3 2, Y 0 2, Y 2 3]),
   (2, 0, -1, [X 0 2, X 3 2, Y 0 3, Y 2 2]),
   (2, 1, 1, [S, X 1 2, Y 0 2]),
   (2, 1, 1, [X 1 2, X 3 1, Y 0 2, Y 1 3]),
   (2, 1, -1, [X 1 2, X 3 1, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 2, X 3 2, Y 0 2, Y 2 3]),
   (2, 1, -1, [X 1 2, X 3 2, Y 0 3, Y 2 2]),
   (2, 2, -1, [S, X 0 2, Y 0 0]),
   (2, 2, -1, [S, X 1 2, Y 0 1]),
   (2, 2, -2, [S, X 3 2, Y 0 3]),
   (2, 2, -1, [X 0 2, X 3 1, Y 0 0, Y 1 3]),
   (2, 2, 1, [X 0 2, X 3 1, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 2, X 3 2, Y 0 0, Y 2 3]),
   (2, 2, 1, [X 0 2, X 3 2, Y 0 3, Y 2 0]),
   (2, 2, -1, [X 1 2, X 3 1, Y 0 1, Y 1 3]),
   (2, 2, 1, [X 1 2, X 3 1, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 2, X 3 2, Y 0 1, Y 2 3]),
   (2, 2, 1, [X 1 2, X 3 2, Y 0 3, Y 2 1]),
   (2, 3, 2, [S, X 3 2, Y 0 2]),
   (2, 3, 1, [X 0 2, X 3 1, Y 0 0, Y 1 2]),
   (2, 3, -1, [X 0 2, X 3 1, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 2, X 3 2, Y 0 0, Y 2 2]),
   (2, 3, -1, [X 0 2, X 3 2, Y 0 2, Y 2 0]),
   (2, 3, 1, [X 1 2, X 3 1, Y 0 1, Y 1 2]),
   (2, 3, -1, [X 1 2, X 3 1, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 2, X 3 2, Y 0 1, Y 2 2]),
   (2, 3, -1, [X 1 2, X 3 2, Y 0 2, Y 2 1]),
   (3, 0, 2, [S, X 0 2, Y 0 3]),
   (3, 1, 2, [S, X 1 2, Y 0 3]),
   (3, 2, 2, [S, X 2 2, Y 0 3]),
   (3, 3, -2, [S, X 0 2, Y 0 0]),
   (3, 3, -2, [S, X 1 2, Y 0 1]),
   (3, 3, -2, [S, X 2 2, Y 0 2])],
  -- G^{1,0}
  [(0, 0, -1, [X 1 0, X 2 2, Y 1 1, Y 2 2]),
   (0, 0, 1, [X 1 0, X 2 2, Y 1 2, Y 2 1]),
   (0, 0, -1, [X 1 0, X 3 2, Y 1 1, Y 2 3]),
   (0, 0, 1, [X 1 0, X 3 2, Y 1 3, Y 2 1]),
   (0, 0, 1, [X 1 2, X 2 0, Y 1 1, Y 2 2]),
   (0, 0, -1, [X 1 2, X 2 0, Y 1 2, Y 2 1]),
   (0, 0, 1, [X 1 2, X 3 0, Y 1 1, Y 2 3]),
   (0, 0, -1, [X 1 2, X 3 0, Y 1 3, Y 2 1]),
   (0, 0, -1, [X 2 0, X 3 2, Y 1 2, Y 2 3]),
   (0, 0, 1, [X 2 0, X 3 2, Y 1 3, Y 2 2]),
   (0, 0, 1, [X 2 2, X 3 0, Y 1 2, Y 2 3]),
   (0, 0, -1, [X 2 2, X 3 0, Y 1 3, Y 2 2]),
   (0, 1, 1, [X 1 0, X 2 2, Y 1 0, Y 2 2]),
   (0, 1, -1, [X 1 0, X 2 2, Y 1 2, Y 2 0]),
   (0, 1, 1, [X 1 0, X 3 2, Y 1 0, Y 2 3]),
   (0, 1, -1, [X 1 0, X 3 2, Y 1 3, Y 2 0]),
   (0, 1, -1, [X 1 2, X 2 0, Y 1 0, Y 2 2]),
   (0, 1, 1, [X 1 2, X 2 0, Y 1 2, Y 2 0]),
   (0, 1, -1, [X 1 2, X 3 0, Y 1 0, Y 2 3]),
   (0, 1, 1, [X 1 2, X 3 0, Y 1 3, Y 2 0]),
   (0, 2, -1, [X 1 0, X 2 2, Y 1 0, Y 2 1]),
   (0, 2, 1, [X 1 0, X 2 2, Y 1 1, Y 2 0]),
   (0, 2, 1, [X 1 2, X 2 0, Y 1 0, Y 2 1]),
   (0, 2, -1, [X 1 2, X 2 0, Y 1 1, Y 2 0]),
   (0, 2, 1, [X 2 0, X 3 2, Y 1 0, Y 2 3]),
   (0, 2, -1, [X 2 0, X 3 2, Y 1 3, Y 2 0]),
   (0, 2, -1, [X 2 2, X 3 0, Y 1 0, Y 2 3]),
   (0, 2, 1, [X 2 2, X 3 0, Y 1 3, Y 2 0]),
   (0, 3, -1, [X 1 0, X 3 2, Y 1 0, Y 2 1]),
   (0, 3, 1, [X 1 0, X 3 2, Y 1 1, Y 2 0]),
   (0, 3, 1, [X 1 2, X 3 0, Y 1 0, Y 2 1]),
   (0, 3, -1, [X 1 2, X 3 0, Y 1 1, Y 2 0]),
   (0, 3, -1, [X 2 0, X 3 2, Y 1 0, Y 2 2]),
   (0, 3, 1, [X 2 0, X 3 2, Y 1 2, Y 2 0]),
   (0, 3, 1, [X 2 2, X 3 0, Y 1 0, Y 2 2]),
   (0, 3, -1, [X 2 2, X 3 0, Y 1 2, Y 2 0]),
   (1, 0, -1, [X 0 0, X 2 0, Y 0 1, Y 1 2]),
   (1, 0, 1, [X 0 0, X 2 0, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 0, X 2 2, Y 1 1, Y 2 2]),
   (1, 0, -1, [X 0 0, X 2 2, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 0, X 3 0, Y 0 1, Y 1 3]),
   (1, 0, 1, [X 0 0, X 3 0, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 0, X 3 2, Y 1 1, Y 2 3]),
   (1, 0, -1, [X 0 0, X 3 2, Y 1 3, Y 2 1]),
   (1, 1, -1, [S, X 2 0, Y 1 2]),
   (1, 1, -1, [S, X 3 0, Y 1 3]),
   (1, 1, 1, [X 0 0, X 2 0, Y 0 0, Y 1 2]),
   (1, 1, -1, [X 0 0, X 2 0, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 0, X 2 2, Y 1 0, Y 2 2]),
   (1, 1, 1, [X 0 0, X 2 2, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 0, X 3 0, Y 0 0, Y 1 3]),
   (1, 1, -1, [X 0 0, X 3 0, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 0, X 3 2, Y 1 0, Y 2 3]),
   (1, 1, 1, [X 0 0, X 3 2, Y 1 3, Y 2 0]),
   (1, 1, -1, [X 2 0, X 3 2, Y 1 2, Y 2 3]),
   (1, 1, 1, [X 2 0, X 3 2, Y 1 3, Y 2 2]),
   (1, 1, 1, [X 2 2, X 3 0, Y 1 2, Y 2 3]),
   (1, 1, -1, [X 2 2, X 3 0, Y 1 3, Y 2 2]),
   (1, 2, 1, [S, X 2 0, Y 1 1]),
   (1, 2, -1, [X 0 0, X 2 0, Y 0 0, Y 1 1]),
   (1, 2, 1, [X 0 0, X 2 0, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 0, X 2 2, Y 1 0, Y 2 1]),
   (1, 2, -1, [X 0 0, X 2 2, Y 1 1, Y 2 0]),
   (1, 2, 1, [X 2 0, X 3 2, Y 1 1, Y 2 3]),
   (1, 2, -1, [X 2 0, X 3 2, Y 1 3, Y 2 1]),
   (1, 2, -1, [X 2 2, X 3 0, Y 1 1, Y 2 3]),
   (1, 2, 1, [X 2 2, X 3 0, Y 1 3, Y 2 1]),
   (1, 3, 1, [S, X 3 0, Y 1 1]),
   (1, 3, -1, [X 0 0, X 3 0, Y 0 0, Y 1 1]),
   (1, 3, 1, [X 0 0, X 3 0, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 0, X 3 2, Y 1 0, Y 2 1]),
   (1, 3, -1, [X 0 0, X 3 2, Y 1 1, Y 2 0]),
   (1, 3, -1, [X 2 0, X 3 2, Y 1 1, Y 2 2]),
   (1, 3, 1, [X 2 0, X 3 2, Y 1 2, Y 2 1]),
   (1, 3, 1, [X 2 2, X 3 0, Y 1 1, Y 2 2]),
   (1, 3, -1, [X 2 2, X 3 0, Y 1 2, Y 2 1]),
   (2, 0, 1, [S, X 0 0, Y 1 2]),
   (2, 0, -1, [X 0 0, X 3 0, Y 0 2, Y 1 3]),
   (2, 0, 1, [X 0 0, X 3 0, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 0, X 3 2, Y 1 2, Y 2 3]),
   (2, 0, -1, [X 0 0, X 3 2, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 0, Y 1 2]),
   (2, 1, -1, [X 1 0, X 3 0, Y 0 2, Y 1 3]),
   (2, 1, 1, [X 1 0, X 3 0, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 0, X 3 2, Y 1 2, Y 2 3]),
   (2, 1, -1, [X 1 0, X 3 2, Y 1 3, Y 2 2]),
   (2, 2, -1, [S, X 0 0, Y 1 0]),
   (2, 2, -1, [S, X 1 0, Y 1 1]),
   (2, 2, -2, [S, X 3 0, Y 1 3]),
   (2, 2, 1, [X 0 0, X 3 0, Y 0 0, Y 1 3]),
   (2, 2, -1, [X 0 0, X 3 0, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 0, X 3 2, Y 1 0, Y 2 3]),
   (2, 2, 1, [X 0 0, X 3 2, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 0, X 3 0, Y 0 1, Y 1 3]),
   (2, 2, -1, [X 1 0, X 3 0, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 0, X 3 2, Y 1 1, Y 2 3]),
   (2, 2, 1, [X 1 0, X 3 2, Y 1 3, Y 2 1]),
   (2, 3, 2, [S, X 3 0, Y 1 2]),
   (2, 3, -1, [X 0 0, X 3 0, Y 0 0, Y 1 2]),
   (2, 3, 1, [X 0 0, X 3 0, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 0, X 3 2, Y 1 0, Y 2 2]),
   (2, 3, -1, [X 0 0, X 3 2, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 0, X 3 0, Y 0 1, Y 1 2]),
   (2, 3, 1, [X 1 0, X 3 0, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 0, X 3 2, Y 1 1, Y 2 2]),
   (2, 3, -1, [X 1 0, X 3 2, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 0, Y 1 3]),
   (3, 1, 2, [S, X 1 0, Y 1 3]),
   (3, 2, 2, [S, X 2 0, Y 1 3]),
   (3, 3, -2, [S, X 0 0, Y 1 0]),
   (3, 3, -2, [S, X 1 0, Y 1 1]),
   (3, 3, -2, [S, X 2 0, Y 1 2])],
  -- G^{1,1}
  [(0, 0, 1, [X 1 0, X 2 2, Y 0 1, Y 2 2]),
   (0, 0, -1, [X 1 0, X 2 2, Y 0 2, Y 2 1]),
   (0, 0, 1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
   (0, 0, -1, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
   (0, 0, -1, [X 1 2, X 2 0, Y 0 1, Y 2 2]),
   (0, 0, 1, [X 1 2, X 2 0, Y 0 2, Y 2 1]),
   (0, 0, -1, [X 1 2, X 3 0, Y 0 1, Y 2 3]),
   (0, 0, 1, [X 1 2, X 3 0, Y 0 3, Y 2 1]),
   (0, 0, 1, [X 2 0, X 3 2, Y 0 2, Y 2 3]),
   (0, 0, -1, [X 2 0, X 3 2, Y 0 3, Y 2 2]),
   (0, 0, -1, [X 2 2, X 3 0, Y 0 2, Y 2 3]),
   (0, 0, 1, [X 2 2, X 3 0, Y 0 3, Y 2 2]),
   (0, 1, -1, [X 1 0, X 2 2, Y 0 0, Y 2 2]),
   (0, 1, 1, [X 1 0, X 2 2, Y 0 2, Y 2 0]),
   (0, 1, -1, [X 1 0, X 3 2, Y 0 0, Y 2 3]),
   (0, 1, 1, [X 1 0, X 3 2, Y 0 3, Y 2 0]),
   (0, 1, 1, [X 1 2, X 2 0, Y 0 0, Y 2 2]),
   (0, 1, -1, [X 1 2, X 2 0, Y 0 2, Y 2 0]),
   (0, 1, 1, [X 1 2, X 3 0, Y 0 0, Y 2 3]),
   (0, 1, -1, [X 1 2, X 3 0, Y 0 3, Y 2 0]),
   (0, 2, 1, [X 1 0, X 2 2, Y 0 0, Y 2 1]),
   (0, 2, -1, [X 1 0, X 2 2, Y 0 1, Y 2 0]),
   (0, 2, -1, [X 1 2, X 2 0, Y 0 0, Y 2 1]),
   (0, 2, 1, [X 1 2, X 2 0, Y 0 1, Y 2 0]),
   (0, 2, -1, [X 2 0, X 3 2, Y 0 0, Y 2 3]),
   (0, 2, 1, [X 2 0, X 3 2, Y 0 3, Y 2 0]),
   (0, 2, 1, [X 2 2, X 3 0, Y 0 0, Y 2 3]),
   (0, 2, -1, [X 2 2, X 3 0, Y 0 3, Y 2 0]),
   (0, 3, 1, [X 1 0, X 3 2, Y 0 0, Y 2 1]),
   (0, 3, -1, [X 1 0, X 3 2, Y 0 1, Y 2 0]),
   (0, 3, -1, [X 1 2, X 3 0, Y 0 0, Y 2 1]),
   (0, 3, 1, [X 1 2, X 3 0, Y 0 1, Y 2 0]),
   (0, 3, 1, [X 2 0, X 3 2, Y 0 0, Y 2 2]),
   (0, 3, -1, [X 2 0, X 3 2, Y 0 2, Y 2 0]),
   (0, 3, -1, [X 2 2, X 3 0, Y 0 0, Y 2 2]),
   (0, 3, 1, [X 2 2, X 3 0, Y 0 2, Y 2 0]),
   (1, 0, -1, [X 0 1, X 2 0, Y 0 1, Y 1 2]),
   (1, 0, 1, [X 0 1, X 2 0, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 1, X 2 2, Y 1 1, Y 2 2]),
   (1, 0, -1, [X 0 1, X 2 2, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 1, X 3 0, Y 0 1, Y 1 3]),
   (1, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 1, X 3 2, Y 1 1, Y 2 3]),
   (1, 0, -1, [X 0 1, X 3 2, Y 1 3, Y 2 1]),
   (1, 1, 1, [S, X 2 0, Y 0 2]),
   (1, 1, 1, [S, X 2 2, Y 2 2]),
   (1, 1, 1, [S, X 3 0, Y 0 3]),
   (1, 1, 1, [S, X 3 2, Y 2 3]),
   (1, 1, 1, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
   (1, 1, -1, [X 0 1, X 2 0, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 1, X 2 2, Y 1 0, Y 2 2]),
   (1, 1, 1, [X 0 1, X 2 2, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
   (1, 1, -1, [X 0 1, X 3 0, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 1, X 3 2, Y 1 0, Y 2 3]),
   (1, 1, 1, [X 0 1, X 3 2, Y 1 3, Y 2 0]),
   (1, 1, 1, [X 2 0, X 3 2, Y 0 2, Y 2 3]),
   (1, 1, -1, [X 2 0, X 3 2, Y 0 3, Y 2 2]),
   (1, 1, -1, [X 2 2, X 3 0, Y 0 2, Y 2 3]),
   (1, 1, 1, [X 2 2, X 3 0, Y 0 3, Y 2 2]),
   (1, 2, -1, [S, X 2 0, Y 0 1]),
   (1, 2, -1, [S, X 2 2, Y 2 1]),
   (1, 2, -1, [X 0 1, X 2 0, Y 0 0, Y 1 1]),
   (1, 2, 1, [X 0 1, X 2 0, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 1, X 2 2, Y 1 0, Y 2 1]),
   (1, 2, -1, [X 0 1, X 2 2, Y 1 1, Y 2 0]),
   (1, 2, -1, [X 2 0, X 3 2, Y 0 1, Y 2 3]),
   (1, 2, 1, [X 2 0, X 3 2, Y 0 3, Y 2 1]),
   (1, 2, 1, [X 2 2, X 3 0, Y 0 1, Y 2 3]),
   (1, 2, -1, [X 2 2, X 3 0, Y 0 3, Y 2 1]),
   (1, 3, -1, [S, X 3 0, Y 0 1]),
   (1, 3, -1, [S, X 3 2, Y 2 1]),
   (1, 3, -1, [X 0 1, X 3 0, Y 0 0, Y 1 1]),
   (1, 3, 1, [X 0 1, X 3 0, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 1, X 3 2, Y 1 0, Y 2 1]),
   (1, 3, -1, [X 0 1, X 3 2, Y 1 1, Y 2 0]),
   (1, 3, 1, [X 2 0, X 3 2, Y 0 1, Y 2 2]),
   (1, 3, -1, [X 2 0, X 3 2, Y 0 2, Y 2 1]),
   (1, 3, -1, [X 2 2, X 3 0, Y 0 1, Y 2 2]),
   (1, 3, 1, [X 2 2, X 3 0, Y 0 2, Y 2 1]),
   (2, 0, 1, [S, X 0 1, Y 1 2]),
   (2, 0, -1, [X 0 1, X 3 0, Y 0 2, Y 1 3]),
   (2, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 1, X 3 2, Y 1 2, Y 2 3]),
   (2, 0, -1, [X 0 1, X 3 2, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 1, Y 1 2]),
   (2, 1, -1, [X 1 1, X 3 0, Y 0 2, Y 1 3]),
   (2, 1, 1, [X 1 1, X 3 0, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 1, X 3 2, Y 1 2, Y 2 3]),
   (2, 1, -1, [X 1 1, X 3 2, Y 1 3, Y 2 2]),
   (2, 2, 1, [S, S]),
   (2, 2, -1, [S, X 0 1, Y 1 0]),
   (2, 2, -1, [S, X 1 1, Y 1 1]),
   (2, 2, 2, [S, X 3 0, Y 0 3]),
   (2, 2, 2, [S, X 3 2, Y 2 3]),
   (2, 2, 1, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
   (2, 2, -1, [X 0 1, X 3 0, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 1, X 3 2, Y 1 0, Y 2 3]),
   (2, 2, 1, [X 0 1, X 3 2, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 1, X 3 0, Y 0 1, Y 1 3]),
   (2, 2, -1, [X 1 1, X 3 0, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 1, X 3 2, Y 1 1, Y 2 3]),
   (2, 2, 1, [X 1 1, X 3 2, Y 1 3, Y 2 1]),
   (2, 3, -2, [S, X 3 0, Y 0 2]),
   (2, 3, -2, [S, X 3 2, Y 2 2]),
   (2, 3, -1, [X 0 1, X 3 0, Y 0 0, Y 1 2]),
   (2, 3, 1, [X 0 1, X 3 0, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 1, X 3 2, Y 1 0, Y 2 2]),
   (2, 3, -1, [X 0 1, X 3 2, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 1, X 3 0, Y 0 1, Y 1 2]),
   (2, 3, 1, [X 1 1, X 3 0, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 1, X 3 2, Y 1 1, Y 2 2]),
   (2, 3, -1, [X 1 1, X 3 2, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 1, Y 1 3]),
   (3, 1, 2, [S, X 1 1, Y 1 3]),
   (3, 2, 2, [S, X 2 1, Y 1 3]),
   (3, 3, 3, [S, S]),
   (3, 3, -2, [S, X 0 1, Y 1 0]),
   (3, 3, -2, [S, X 1 1, Y 1 1]),
   (3, 3, -2, [S, X 2 1, Y 1 2])],
  -- G^{1,2}
  [(0, 0, -1, [X 1 0, X 2 2, Y 0 1, Y 1 2]),
   (0, 0, 1, [X 1 0, X 2 2, Y 0 2, Y 1 1]),
   (0, 0, -1, [X 1 0, X 3 2, Y 0 1, Y 1 3]),
   (0, 0, 1, [X 1 0, X 3 2, Y 0 3, Y 1 1]),
   (0, 0, 1, [X 1 2, X 2 0, Y 0 1, Y 1 2]),
   (0, 0, -1, [X 1 2, X 2 0, Y 0 2, Y 1 1]),
   (0, 0, 1, [X 1 2, X 3 0, Y 0 1, Y 1 3]),
   (0, 0, -1, [X 1 2, X 3 0, Y 0 3, Y 1 1]),
   (0, 0, -1, [X 2 0, X 3 2, Y 0 2, Y 1 3]),
   (0, 0, 1, [X 2 0, X 3 2, Y 0 3, Y 1 2]),
   (0, 0, 1, [X 2 2, X 3 0, Y 0 2, Y 1 3]),
   (0, 0, -1, [X 2 2, X 3 0, Y 0 3, Y 1 2]),
   (0, 1, 1, [X 1 0, X 2 2, Y 0 0, Y 1 2]),
   (0, 1, -1, [X 1 0, X 2 2, Y 0 2, Y 1 0]),
   (0, 1, 1, [X 1 0, X 3 2, Y 0 0, Y 1 3]),
   (0, 1, -1, [X 1 0, X 3 2, Y 0 3, Y 1 0]),
   (0, 1, -1, [X 1 2, X 2 0, Y 0 0, Y 1 2]),
   (0, 1, 1, [X 1 2, X 2 0, Y 0 2, Y 1 0]),
   (0, 1, -1, [X 1 2, X 3 0, Y 0 0, Y 1 3]),
   (0, 1, 1, [X 1 2, X 3 0, Y 0 3, Y 1 0]),
   (0, 2, -1, [X 1 0, X 2 2, Y 0 0, Y 1 1]),
   (0, 2, 1, [X 1 0, X 2 2, Y 0 1, Y 1 0]),
   (0, 2, 1, [X 1 2, X 2 0, Y 0 0, Y 1 1]),
   (0, 2, -1, [X 1 2, X 2 0, Y 0 1, Y 1 0]),
   (0, 2, 1, [X 2 0, X 3 2, Y 0 0, Y 1 3]),
   (0, 2, -1, [X 2 0, X 3 2, Y 0 3, Y 1 0]),
   (0, 2, -1, [X 2 2, X 3 0, Y 0 0, Y 1 3]),
   (0, 2, 1, [X 2 2, X 3 0, Y 0 3, Y 1 0]),
   (0, 3, -1, [X 1 0, X 3 2, Y 0 0, Y 1 1]),
   (0, 3, 1, [X 1 0, X 3 2, Y 0 1, Y 1 0]),
   (0, 3, 1, [X 1 2, X 3 0, Y 0 0, Y 1 1]),
   (0, 3, -1, [X 1 2, X 3 0, Y 0 1, Y 1 0]),
   (0, 3, -1, [X 2 0, X 3 2, Y 0 0, Y 1 2]),
   (0, 3, 1, [X 2 0, X 3 2, Y 0 2, Y 1 0]),
   (0, 3, 1, [X 2 2, X 3 0, Y 0 0, Y 1 2]),
   (0, 3, -1, [X 2 2, X 3 0, Y 0 2, Y 1 0]),
   (1, 0, -1, [X 0 2, X 2 0, Y 0 1, Y 1 2]),
   (1, 0, 1, [X 0 2, X 2 0, Y 0 2, Y 1 1]),
   (1, 0, 1, [X 0 2, X 2 2, Y 1 1, Y 2 2]),
   (1, 0, -1, [X 0 2, X 2 2, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 2, X 3 0, Y 0 1, Y 1 3]),
   (1, 0, 1, [X 0 2, X 3 0, Y 0 3, Y 1 1]),
   (1, 0, 1, [X 0 2, X 3 2, Y 1 1, Y 2 3]),
   (1, 0, -1, [X 0 2, X 3 2, Y 1 3, Y 2 1]),
   (1, 1, -1, [S, X 2 2, Y 1 2]),
   (1, 1, -1, [S, X 3 2, Y 1 3]),
   (1, 1, 1, [X 0 2, X 2 0, Y 0 0, Y 1 2]),
   (1, 1, -1, [X 0 2, X 2 0, Y 0 2, Y 1 0]),
   (1, 1, -1, [X 0 2, X 2 2, Y 1 0, Y 2 2]),
   (1, 1, 1, [X 0 2, X 2 2, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 2, X 3 0, Y 0 0, Y 1 3]),
   (1, 1, -1, [X 0 2, X 3 0, Y 0 3, Y 1 0]),
   (1, 1, -1, [X 0 2, X 3 2, Y 1 0, Y 2 3]),
   (1, 1, 1, [X 0 2, X 3 2, Y 1 3, Y 2 0]),
   (1, 1, -1, [X 2 0, X 3 2, Y 0 2, Y 1 3]),
   (1, 1, 1, [X 2 0, X 3 2, Y 0 3, Y 1 2]),
   (1, 1, 1, [X 2 2, X 3 0, Y 0 2, Y 1 3]),
   (1, 1, -1, [X 2 2, X 3 0, Y 0 3, Y 1 2]),
   (1, 2, 1, [S, X 2 2, Y 1 1]),
   (1, 2, -1, [X 0 2, X 2 0, Y 0 0, Y 1 1]),
   (1, 2, 1, [X 0 2, X 2 0, Y 0 1, Y 1 0]),
   (1, 2, 1, [X 0 2, X 2 2, Y 1 0, Y 2 1]),
   (1, 2, -1, [X 0 2, X 2 2, Y 1 1, Y 2 0]),
   (1, 2, 1, [X 2 0, X 3 2, Y 0 1, Y 1 3]),
   (1, 2, -1, [X 2 0, X 3 2, Y 0 3, Y 1 1]),
   (1, 2, -1, [X 2 2, X 3 0, Y 0 1, Y 1 3]),
   (1, 2, 1, [X 2 2, X 3 0, Y 0 3, Y 1 1]),
   (1, 3, 1, [S, X 3 2, Y 1 1]),
   (1, 3, -1, [X 0 2, X 3 0, Y 0 0, Y 1 1]),
   (1, 3, 1, [X 0 2, X 3 0, Y 0 1, Y 1 0]),
   (1, 3, 1, [X 0 2, X 3 2, Y 1 0, Y 2 1]),
   (1, 3, -1, [X 0 2, X 3 2, Y 1 1, Y 2 0]),
   (1, 3, -1, [X 2 0, X 3 2, Y 0 1, Y 1 2]),
   (1, 3, 1, [X 2 0, X 3 2, Y 0 2, Y 1 1]),
   (1, 3, 1, [X 2 2, X 3 0, Y 0 1, Y 1 2]),
   (1, 3, -1, [X 2 2, X 3 0, Y 0 2, Y 1 1]),
   (2, 0, 1, [S, X 0 2, Y 1 2]),
   (2, 0, -1, [X 0 2, X 3 0, Y 0 2, Y 1 3]),
   (2, 0, 1, [X 0 2, X 3 0, Y 0 3, Y 1 2]),
   (2, 0, 1, [X 0 2, X 3 2, Y 1 2, Y 2 3]),
   (2, 0, -1, [X 0 2, X 3 2, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 2, Y 1 2]),
   (2, 1, -1, [X 1 2, X 3 0, Y 0 2, Y 1 3]),
   (2, 1, 1, [X 1 2, X 3 0, Y 0 3, Y 1 2]),
   (2, 1, 1, [X 1 2, X 3 2, Y 1 2, Y 2 3]),
   (2, 1, -1, [X 1 2, X 3 2, Y 1 3, Y 2 2]),
   (2, 2, -1, [S, X 0 2, Y 1 0]),
   (2, 2, -1, [S, X 1 2, Y 1 1]),
   (2, 2, -2, [S, X 3 2, Y 1 3]),
   (2, 2, 1, [X 0 2, X 3 0, Y 0 0, Y 1 3]),
   (2, 2, -1, [X 0 2, X 3 0, Y 0 3, Y 1 0]),
   (2, 2, -1, [X 0 2, X 3 2, Y 1 0, Y 2 3]),
   (2, 2, 1, [X 0 2, X 3 2, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 2, X 3 0, Y 0 1, Y 1 3]),
   (2, 2, -1, [X 1 2, X 3 0, Y 0 3, Y 1 1]),
   (2, 2, -1, [X 1 2, X 3 2, Y 1 1, Y 2 3]),
   (2, 2, 1, [X 1 2, X 3 2, Y 1 3, Y 2 1]),
   (2, 3, 2, [S, X 3 2, Y 1 2]),
   (2, 3, -1, [X 0 2, X 3 0, Y 0 0, Y 1 2]),
   (2, 3, 1, [X 0 2, X 3 0, Y 0 2, Y 1 0]),
   (2, 3, 1, [X 0 2, X 3 2, Y 1 0, Y 2 2]),
   (2, 3, -1, [X 0 2, X 3 2, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 2, X 3 0, Y 0 1, Y 1 2]),
   (2, 3, 1, [X 1 2, X 3 0, Y 0 2, Y 1 1]),
   (2, 3, 1, [X 1 2, X 3 2, Y 1 1, Y 2 2]),
   (2, 3, -1, [X 1 2, X 3 2, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 2, Y 1 3]),
   (3, 1, 2, [S, X 1 2, Y 1 3]),
   (3, 2, 2, [S, X 2 2, Y 1 3]),
   (3, 3, -2, [S, X 0 2, Y 1 0]),
   (3, 3, -2, [S, X 1 2, Y 1 1]),
   (3, 3, -2, [S, X 2 2, Y 1 2])],
  -- G^{2,0}
  [(0, 0, 1, [X 1 0, X 2 1, Y 1 1, Y 2 2]),
   (0, 0, -1, [X 1 0, X 2 1, Y 1 2, Y 2 1]),
   (0, 0, 1, [X 1 0, X 3 1, Y 1 1, Y 2 3]),
   (0, 0, -1, [X 1 0, X 3 1, Y 1 3, Y 2 1]),
   (0, 0, -1, [X 1 1, X 2 0, Y 1 1, Y 2 2]),
   (0, 0, 1, [X 1 1, X 2 0, Y 1 2, Y 2 1]),
   (0, 0, -1, [X 1 1, X 3 0, Y 1 1, Y 2 3]),
   (0, 0, 1, [X 1 1, X 3 0, Y 1 3, Y 2 1]),
   (0, 0, 1, [X 2 0, X 3 1, Y 1 2, Y 2 3]),
   (0, 0, -1, [X 2 0, X 3 1, Y 1 3, Y 2 2]),
   (0, 0, -1, [X 2 1, X 3 0, Y 1 2, Y 2 3]),
   (0, 0, 1, [X 2 1, X 3 0, Y 1 3, Y 2 2]),
   (0, 1, -1, [X 1 0, X 2 1, Y 1 0, Y 2 2]),
   (0, 1, 1, [X 1 0, X 2 1, Y 1 2, Y 2 0]),
   (0, 1, -1, [X 1 0, X 3 1, Y 1 0, Y 2 3]),
   (0, 1, 1, [X 1 0, X 3 1, Y 1 3, Y 2 0]),
   (0, 1, 1, [X 1 1, X 2 0, Y 1 0, Y 2 2]),
   (0, 1, -1, [X 1 1, X 2 0, Y 1 2, Y 2 0]),
   (0, 1, 1, [X 1 1, X 3 0, Y 1 0, Y 2 3]),
   (0, 1, -1, [X 1 1, X 3 0, Y 1 3, Y 2 0]),
   (0, 2, 1, [X 1 0, X 2 1, Y 1 0, Y 2 1]),
   (0, 2, -1, [X 1 0, X 2 1, Y 1 1, Y 2 0]),
   (0, 2, -1, [X 1 1, X 2 0, Y 1 0, Y 2 1]),
   (0, 2, 1, [X 1 1, X 2 0, Y 1 1, Y 2 0]),
   (0, 2, -1, [X 2 0, X 3 1, Y 1 0, Y 2 3]),
   (0, 2, 1, [X 2 0, X 3 1, Y 1 3, Y 2 0]),
   (0, 2, 1, [X 2 1, X 3 0, Y 1 0, Y 2 3]),
   (0, 2, -1, [X 2 1, X 3 0, Y 1 3, Y 2 0]),
   (0, 3, 1, [X 1 0, X 3 1, Y 1 0, Y 2 1]),
   (0, 3, -1, [X 1 0, X 3 1, Y 1 1, Y 2 0]),
   (0, 3, -1, [X 1 1, X 3 0, Y 1 0, Y 2 1]),
   (0, 3, 1, [X 1 1, X 3 0, Y 1 1, Y 2 0]),
   (0, 3, 1, [X 2 0, X 3 1, Y 1 0, Y 2 2]),
   (0, 3, -1, [X 2 0, X 3 1, Y 1 2, Y 2 0]),
   (0, 3, -1, [X 2 1, X 3 0, Y 1 0, Y 2 2]),
   (0, 3, 1, [X 2 1, X 3 0, Y 1 2, Y 2 0]),
   (1, 0, -1, [X 0 0, X 2 0, Y 0 1, Y 2 2]),
   (1, 0, 1, [X 0 0, X 2 0, Y 0 2, Y 2 1]),
   (1, 0, -1, [X 0 0, X 2 1, Y 1 1, Y 2 2]),
   (1, 0, 1, [X 0 0, X 2 1, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 0, X 3 0, Y 0 1, Y 2 3]),
   (1, 0, 1, [X 0 0, X 3 0, Y 0 3, Y 2 1]),
   (1, 0, -1, [X 0 0, X 3 1, Y 1 1, Y 2 3]),
   (1, 0, 1, [X 0 0, X 3 1, Y 1 3, Y 2 1]),
   (1, 1, -1, [S, X 2 0, Y 2 2]),
   (1, 1, -1, [S, X 3 0, Y 2 3]),
   (1, 1, 1, [X 0 0, X 2 0, Y 0 0, Y 2 2]),
   (1, 1, -1, [X 0 0, X 2 0, Y 0 2, Y 2 0]),
   (1, 1, 1, [X 0 0, X 2 1, Y 1 0, Y 2 2]),
   (1, 1, -1, [X 0 0, X 2 1, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 0, X 3 0, Y 0 0, Y 2 3]),
   (1, 1, -1, [X 0 0, X 3 0, Y 0 3, Y 2 0]),
   (1, 1, 1, [X 0 0, X 3 1, Y 1 0, Y 2 3]),
   (1, 1, -1, [X 0 0, X 3 1, Y 1 3, Y 2 0]),
   (1, 1, 1, [X 2 0, X 3 1, Y 1 2, Y 2 3]),
   (1, 1, -1, [X 2 0, X 3 1, Y 1 3, Y 2 2]),
   (1, 1, -1, [X 2 1, X 3 0, Y 1 2, Y 2 3]),
   (1, 1, 1, [X 2 1, X 3 0, Y 1 3, Y 2 2]),
   (1, 2, 1, [S, X 2 0, Y 2 1]),
   (1, 2, -1, [X 0 0, X 2 0, Y 0 0, Y 2 1]),
   (1, 2, 1, [X 0 0, X 2 0, Y 0 1, Y 2 0]),
   (1, 2, -1, [X 0 0, X 2 1, Y 1 0, Y 2 1]),
   (1, 2, 1, [X 0 0, X 2 1, Y 1 1, Y 2 0]),
   (1, 2, -1, [X 2 0, X 3 1, Y 1 1, Y 2 3]),
   (1, 2, 1, [X 2 0, X 3 1, Y 1 3, Y 2 1]),
   (1, 2, 1, [X 2 1, X 3 0, Y 1 1, Y 2 3]),
   (1, 2, -1, [X 2 1, X 3 0, Y 1 3, Y 2 1]),
   (1, 3, 1, [S, X 3 0, Y 2 1]),
   (1, 3, -1, [X 0 0, X 3 0, Y 0 0, Y 2 1]),
   (1, 3, 1, [X 0 0, X 3 0, Y 0 1, Y 2 0]),
   (1, 3, -1, [X 0 0, X 3 1, Y 1 0, Y 2 1]),
   (1, 3, 1, [X 0 0, X 3 1, Y 1 1, Y 2 0]),
   (1, 3, 1, [X 2 0, X 3 1, Y 1 1, Y 2 2]),
   (1, 3, -1, [X 2 0, X 3 1, Y 1 2, Y 2 1]),
   (1, 3, -1, [X 2 1, X 3 0, Y 1 1, Y 2 2]),
   (1, 3, 1, [X 2 1, X 3 0, Y 1 2, Y 2 1]),
   (2, 0, 1, [S, X 0 0, Y 2 2]),
   (2, 0, -1, [X 0 0, X 3 0, Y 0 2, Y 2 3]),
   (2, 0, 1, [X 0 0, X 3 0, Y 0 3, Y 2 2]),
   (2, 0, -1, [X 0 0, X 3 1, Y 1 2, Y 2 3]),
   (2, 0, 1, [X 0 0, X 3 1, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 0, Y 2 2]),
   (2, 1, -1, [X 1 0, X 3 0, Y 0 2, Y 2 3]),
   (2, 1, 1, [X 1 0, X 3 0, Y 0 3, Y 2 2]),
   (2, 1, -1, [X 1 0, X 3 1, Y 1 2, Y 2 3]),
   (2, 1, 1, [X 1 0, X 3 1, Y 1 3, Y 2 2]),
   (2, 2, -1, [S, X 0 0, Y 2 0]),
   (2, 2, -1, [S, X 1 0, Y 2 1]),
   (2, 2, -2, [S, X 3 0, Y 2 3]),
   (2, 2, 1, [X 0 0, X 3 0, Y 0 0, Y 2 3]),
   (2, 2, -1, [X 0 0, X 3 0, Y 0 3, Y 2 0]),
   (2, 2, 1, [X 0 0, X 3 1, Y 1 0, Y 2 3]),
   (2, 2, -1, [X 0 0, X 3 1, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 0, X 3 0, Y 0 1, Y 2 3]),
   (2, 2, -1, [X 1 0, X 3 0, Y 0 3, Y 2 1]),
   (2, 2, 1, [X 1 0, X 3 1, Y 1 1, Y 2 3]),
   (2, 2, -1, [X 1 0, X 3 1, Y 1 3, Y 2 1]),
   (2, 3, 2, [S, X 3 0, Y 2 2]),
   (2, 3, -1, [X 0 0, X 3 0, Y 0 0, Y 2 2]),
   (2, 3, 1, [X 0 0, X 3 0, Y 0 2, Y 2 0]),
   (2, 3, -1, [X 0 0, X 3 1, Y 1 0, Y 2 2]),
   (2, 3, 1, [X 0 0, X 3 1, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 0, X 3 0, Y 0 1, Y 2 2]),
   (2, 3, 1, [X 1 0, X 3 0, Y 0 2, Y 2 1]),
   (2, 3, -1, [X 1 0, X 3 1, Y 1 1, Y 2 2]),
   (2, 3, 1, [X 1 0, X 3 1, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 0, Y 2 3]),
   (3, 1, 2, [S, X 1 0, Y 2 3]),
   (3, 2, 2, [S, X 2 0, Y 2 3]),
   (3, 3, -2, [S, X 0 0, Y 2 0]),
   (3, 3, -2, [S, X 1 0, Y 2 1]),
   (3, 3, -2, [S, X 2 0, Y 2 2])],
  -- G^{2,1}
  [(0, 0, -1, [X 1 0, X 2 1, Y 0 1, Y 2 2]),
   (0, 0, 1, [X 1 0, X 2 1, Y 0 2, Y 2 1]),
   (0, 0, -1, [X 1 0, X 3 1, Y 0 1, Y 2 3]),
   (0, 0, 1, [X 1 0, X 3 1, Y 0 3, Y 2 1]),
   (0, 0, 1, [X 1 1, X 2 0, Y 0 1, Y 2 2]),
   (0, 0, -1, [X 1 1, X 2 0, Y 0 2, Y 2 1]),
   (0, 0, 1, [X 1 1, X 3 0, Y 0 1, Y 2 3]),
   (0, 0, -1, [X 1 1, X 3 0, Y 0 3, Y 2 1]),
   (0, 0, -1, [X 2 0, X 3 1, Y 0 2, Y 2 3]),
   (0, 0, 1, [X 2 0, X 3 1, Y 0 3, Y 2 2]),
   (0, 0, 1, [X 2 1, X 3 0, Y 0 2, Y 2 3]),
   (0, 0, -1, [X 2 1, X 3 0, Y 0 3, Y 2 2]),
   (0, 1, 1, [X 1 0, X 2 1, Y 0 0, Y 2 2]),
   (0, 1, -1, [X 1 0, X 2 1, Y 0 2, Y 2 0]),
   (0, 1, 1, [X 1 0, X 3 1, Y 0 0, Y 2 3]),
   (0, 1, -1, [X 1 0, X 3 1, Y 0 3, Y 2 0]),
   (0, 1, -1, [X 1 1, X 2 0, Y 0 0, Y 2 2]),
   (0, 1, 1, [X 1 1, X 2 0, Y 0 2, Y 2 0]),
   (0, 1, -1, [X 1 1, X 3 0, Y 0 0, Y 2 3]),
   (0, 1, 1, [X 1 1, X 3 0, Y 0 3, Y 2 0]),
   (0, 2, -1, [X 1 0, X 2 1, Y 0 0, Y 2 1]),
   (0, 2, 1, [X 1 0, X 2 1, Y 0 1, Y 2 0]),
   (0, 2, 1, [X 1 1, X 2 0, Y 0 0, Y 2 1]),
   (0, 2, -1, [X 1 1, X 2 0, Y 0 1, Y 2 0]),
   (0, 2, 1, [X 2 0, X 3 1, Y 0 0, Y 2 3]),
   (0, 2, -1, [X 2 0, X 3 1, Y 0 3, Y 2 0]),
   (0, 2, -1, [X 2 1, X 3 0, Y 0 0, Y 2 3]),
   (0, 2, 1, [X 2 1, X 3 0, Y 0 3, Y 2 0]),
   (0, 3, -1, [X 1 0, X 3 1, Y 0 0, Y 2 1]),
   (0, 3, 1, [X 1 0, X 3 1, Y 0 1, Y 2 0]),
   (0, 3, 1, [X 1 1, X 3 0, Y 0 0, Y 2 1]),
   (0, 3, -1, [X 1 1, X 3 0, Y 0 1, Y 2 0]),
   (0, 3, -1, [X 2 0, X 3 1, Y 0 0, Y 2 2]),
   (0, 3, 1, [X 2 0, X 3 1, Y 0 2, Y 2 0]),
   (0, 3, 1, [X 2 1, X 3 0, Y 0 0, Y 2 2]),
   (0, 3, -1, [X 2 1, X 3 0, Y 0 2, Y 2 0]),
   (1, 0, -1, [X 0 1, X 2 0, Y 0 1, Y 2 2]),
   (1, 0, 1, [X 0 1, X 2 0, Y 0 2, Y 2 1]),
   (1, 0, -1, [X 0 1, X 2 1, Y 1 1, Y 2 2]),
   (1, 0, 1, [X 0 1, X 2 1, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 1, X 3 0, Y 0 1, Y 2 3]),
   (1, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 2 1]),
   (1, 0, -1, [X 0 1, X 3 1, Y 1 1, Y 2 3]),
   (1, 0, 1, [X 0 1, X 3 1, Y 1 3, Y 2 1]),
   (1, 1, -1, [S, X 2 1, Y 2 2]),
   (1, 1, -1, [S, X 3 1, Y 2 3]),
   (1, 1, 1, [X 0 1, X 2 0, Y 0 0, Y 2 2]),
   (1, 1, -1, [X 0 1, X 2 0, Y 0 2, Y 2 0]),
   (1, 1, 1, [X 0 1, X 2 1, Y 1 0, Y 2 2]),
   (1, 1, -1, [X 0 1, X 2 1, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 1, X 3 0, Y 0 0, Y 2 3]),
   (1, 1, -1, [X 0 1, X 3 0, Y 0 3, Y 2 0]),
   (1, 1, 1, [X 0 1, X 3 1, Y 1 0, Y 2 3]),
   (1, 1, -1, [X 0 1, X 3 1, Y 1 3, Y 2 0]),
   (1, 1, -1, [X 2 0, X 3 1, Y 0 2, Y 2 3]),
   (1, 1, 1, [X 2 0, X 3 1, Y 0 3, Y 2 2]),
   (1, 1, 1, [X 2 1, X 3 0, Y 0 2, Y 2 3]),
   (1, 1, -1, [X 2 1, X 3 0, Y 0 3, Y 2 2]),
   (1, 2, 1, [S, X 2 1, Y 2 1]),
   (1, 2, -1, [X 0 1, X 2 0, Y 0 0, Y 2 1]),
   (1, 2, 1, [X 0 1, X 2 0, Y 0 1, Y 2 0]),
   (1, 2, -1, [X 0 1, X 2 1, Y 1 0, Y 2 1]),
   (1, 2, 1, [X 0 1, X 2 1, Y 1 1, Y 2 0]),
   (1, 2, 1, [X 2 0, X 3 1, Y 0 1, Y 2 3]),
   (1, 2, -1, [X 2 0, X 3 1, Y 0 3, Y 2 1]),
   (1, 2, -1, [X 2 1, X 3 0, Y 0 1, Y 2 3]),
   (1, 2, 1, [X 2 1, X 3 0, Y 0 3, Y 2 1]),
   (1, 3, 1, [S, X 3 1, Y 2 1]),
   (1, 3, -1, [X 0 1, X 3 0, Y 0 0, Y 2 1]),
   (1, 3, 1, [X 0 1, X 3 0, Y 0 1, Y 2 0]),
   (1, 3, -1, [X 0 1, X 3 1, Y 1 0, Y 2 1]),
   (1, 3, 1, [X 0 1, X 3 1, Y 1 1, Y 2 0]),
   (1, 3, -1, [X 2 0, X 3 1, Y 0 1, Y 2 2]),
   (1, 3, 1, [X 2 0, X 3 1, Y 0 2, Y 2 1]),
   (1, 3, 1, [X 2 1, X 3 0, Y 0 1, Y 2 2]),
   (1, 3, -1, [X 2 1, X 3 0, Y 0 2, Y 2 1]),
   (2, 0, 1, [S, X 0 1, Y 2 2]),
   (2, 0, -1, [X 0 1, X 3 0, Y 0 2, Y 2 3]),
   (2, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 2 2]),
   (2, 0, -1, [X 0 1, X 3 1, Y 1 2, Y 2 3]),
   (2, 0, 1, [X 0 1, X 3 1, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 1, Y 2 2]),
   (2, 1, -1, [X 1 1, X 3 0, Y 0 2, Y 2 3]),
   (2, 1, 1, [X 1 1, X 3 0, Y 0 3, Y 2 2]),
   (2, 1, -1, [X 1 1, X 3 1, Y 1 2, Y 2 3]),
   (2, 1, 1, [X 1 1, X 3 1, Y 1 3, Y 2 2]),
   (2, 2, -1, [S, X 0 1, Y 2 0]),
   (2, 2, -1, [S, X 1 1, Y 2 1]),
   (2, 2, -2, [S, X 3 1, Y 2 3]),
   (2, 2, 1, [X 0 1, X 3 0, Y 0 0, Y 2 3]),
   (2, 2, -1, [X 0 1, X 3 0, Y 0 3, Y 2 0]),
   (2, 2, 1, [X 0 1, X 3 1, Y 1 0, Y 2 3]),
   (2, 2, -1, [X 0 1, X 3 1, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 1, X 3 0, Y 0 1, Y 2 3]),
   (2, 2, -1, [X 1 1, X 3 0, Y 0 3, Y 2 1]),
   (2, 2, 1, [X 1 1, X 3 1, Y 1 1, Y 2 3]),
   (2, 2, -1, [X 1 1, X 3 1, Y 1 3, Y 2 1]),
   (2, 3, 2, [S, X 3 1, Y 2 2]),
   (2, 3, -1, [X 0 1, X 3 0, Y 0 0, Y 2 2]),
   (2, 3, 1, [X 0 1, X 3 0, Y 0 2, Y 2 0]),
   (2, 3, -1, [X 0 1, X 3 1, Y 1 0, Y 2 2]),
   (2, 3, 1, [X 0 1, X 3 1, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 1, X 3 0, Y 0 1, Y 2 2]),
   (2, 3, 1, [X 1 1, X 3 0, Y 0 2, Y 2 1]),
   (2, 3, -1, [X 1 1, X 3 1, Y 1 1, Y 2 2]),
   (2, 3, 1, [X 1 1, X 3 1, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 1, Y 2 3]),
   (3, 1, 2, [S, X 1 1, Y 2 3]),
   (3, 2, 2, [S, X 2 1, Y 2 3]),
   (3, 3, -2, [S, X 0 1, Y 2 0]),
   (3, 3, -2, [S, X 1 1, Y 2 1]),
   (3, 3, -2, [S, X 2 1, Y 2 2])],
  -- G^{2,2}
  [(0, 0, 1, [X 1 0, X 2 1, Y 0 1, Y 1 2]),
   (0, 0, -1, [X 1 0, X 2 1, Y 0 2, Y 1 1]),
   (0, 0, 1, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
   (0, 0, -1, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
   (0, 0, -1, [X 1 1, X 2 0, Y 0 1, Y 1 2]),
   (0, 0, 1, [X 1 1, X 2 0, Y 0 2, Y 1 1]),
   (0, 0, -1, [X 1 1, X 3 0, Y 0 1, Y 1 3]),
   (0, 0, 1, [X 1 1, X 3 0, Y 0 3, Y 1 1]),
   (0, 0, 1, [X 2 0, X 3 1, Y 0 2, Y 1 3]),
   (0, 0, -1, [X 2 0, X 3 1, Y 0 3, Y 1 2]),
   (0, 0, -1, [X 2 1, X 3 0, Y 0 2, Y 1 3]),
   (0, 0, 1, [X 2 1, X 3 0, Y 0 3, Y 1 2]),
   (0, 1, -1, [X 1 0, X 2 1, Y 0 0, Y 1 2]),
   (0, 1, 1, [X 1 0, X 2 1, Y 0 2, Y 1 0]),
   (0, 1, -1, [X 1 0, X 3 1, Y 0 0, Y 1 3]),
   (0, 1, 1, [X 1 0, X 3 1, Y 0 3, Y 1 0]),
   (0, 1, 1, [X 1 1, X 2 0, Y 0 0, Y 1 2]),
   (0, 1, -1, [X 1 1, X 2 0, Y 0 2, Y 1 0]),
   (0, 1, 1, [X 1 1, X 3 0, Y 0 0, Y 1 3]),
   (0, 1, -1, [X 1 1, X 3 0, Y 0 3, Y 1 0]),
   (0, 2, 1, [X 1 0, X 2 1, Y 0 0, Y 1 1]),
   (0, 2, -1, [X 1 0, X 2 1, Y 0 1, Y 1 0]),
   (0, 2, -1, [X 1 1, X 2 0, Y 0 0, Y 1 1]),
   (0, 2, 1, [X 1 1, X 2 0, Y 0 1, Y 1 0]),
   (0, 2, -1, [X 2 0, X 3 1, Y 0 0, Y 1 3]),
   (0, 2, 1, [X 2 0, X 3 1, Y 0 3, Y 1 0]),
   (0, 2, 1, [X 2 1, X 3 0, Y 0 0, Y 1 3]),
   (0, 2, -1, [X 2 1, X 3 0, Y 0 3, Y 1 0]),
   (0, 3, 1, [X 1 0, X 3 1, Y 0 0, Y 1 1]),
   (0, 3, -1, [X 1 0, X 3 1, Y 0 1, Y 1 0]),
   (0, 3, -1, [X 1 1, X 3 0, Y 0 0, Y 1 1]),
   (0, 3, 1, [X 1 1, X 3 0, Y 0 1, Y 1 0]),
   (0, 3, 1, [X 2 0, X 3 1, Y 0 0, Y 1 2]),
   (0, 3, -1, [X 2 0, X 3 1, Y 0 2, Y 1 0]),
   (0, 3, -1, [X 2 1, X 3 0, Y 0 0, Y 1 2]),
   (0, 3, 1, [X 2 1, X 3 0, Y 0 2, Y 1 0]),
   (1, 0, -1, [X 0 2, X 2 0, Y 0 1, Y 2 2]),
   (1, 0, 1, [X 0 2, X 2 0, Y 0 2, Y 2 1]),
   (1, 0, -1, [X 0 2, X 2 1, Y 1 1, Y 2 2]),
   (1, 0, 1, [X 0 2, X 2 1, Y 1 2, Y 2 1]),
   (1, 0, -1, [X 0 2, X 3 0, Y 0 1, Y 2 3]),
   (1, 0, 1, [X 0 2, X 3 0, Y 0 3, Y 2 1]),
   (1, 0, -1, [X 0 2, X 3 1, Y 1 1, Y 2 3]),
   (1, 0, 1, [X 0 2, X 3 1, Y 1 3, Y 2 1]),
   (1, 1, 1, [S, X 2 0, Y 0 2]),
   (1, 1, 1, [S, X 2 1, Y 1 2]),
   (1, 1, 1, [S, X 3 0, Y 0 3]),
   (1, 1, 1, [S, X 3 1, Y 1 3]),
   (1, 1, 1, [X 0 2, X 2 0, Y 0 0, Y 2 2]),
   (1, 1, -1, [X 0 2, X 2 0, Y 0 2, Y 2 0]),
   (1, 1, 1, [X 0 2, X 2 1, Y 1 0, Y 2 2]),
   (1, 1, -1, [X 0 2, X 2 1, Y 1 2, Y 2 0]),
   (1, 1, 1, [X 0 2, X 3 0, Y 0 0, Y 2 3]),
   (1, 1, -1, [X 0 2, X 3 0, Y 0 3, Y 2 0]),
   (1, 1, 1, [X 0 2, X 3 1, Y 1 0, Y 2 3]),
   (1, 1, -1, [X 0 2, X 3 1, Y 1 3, Y 2 0]),
   (1, 1, 1, [X 2 0, X 3 1, Y 0 2, Y 1 3]),
   (1, 1, -1, [X 2 0, X 3 1, Y 0 3, Y 1 2]),
   (1, 1, -1, [X 2 1, X 3 0, Y 0 2, Y 1 3]),
   (1, 1, 1, [X 2 1, X 3 0, Y 0 3, Y 1 2]),
   (1, 2, -1, [S, X 2 0, Y 0 1]),
   (1, 2, -1, [S, X 2 1, Y 1 1]),
   (1, 2, -1, [X 0 2, X 2 0, Y 0 0, Y 2 1]),
   (1, 2, 1, [X 0 2, X 2 0, Y 0 1, Y 2 0]),
   (1, 2, -1, [X 0 2, X 2 1, Y 1 0, Y 2 1]),
   (1, 2, 1, [X 0 2, X 2 1, Y 1 1, Y 2 0]),
   (1, 2, -1, [X 2 0, X 3 1, Y 0 1, Y 1 3]),
   (1, 2, 1, [X 2 0, X 3 1, Y 0 3, Y 1 1]),
   (1, 2, 1, [X 2 1, X 3 0, Y 0 1, Y 1 3]),
   (1, 2, -1, [X 2 1, X 3 0, Y 0 3, Y 1 1]),
   (1, 3, -1, [S, X 3 0, Y 0 1]),
   (1, 3, -1, [S, X 3 1, Y 1 1]),
   (1, 3, -1, [X 0 2, X 3 0, Y 0 0, Y 2 1]),
   (1, 3, 1, [X 0 2, X 3 0, Y 0 1, Y 2 0]),
   (1, 3, -1, [X 0 2, X 3 1, Y 1 0, Y 2 1]),
   (1, 3, 1, [X 0 2, X 3 1, Y 1 1, Y 2 0]),
   (1, 3, 1, [X 2 0, X 3 1, Y 0 1, Y 1 2]),
   (1, 3, -1, [X 2 0, X 3 1, Y 0 2, Y 1 1]),
   (1, 3, -1, [X 2 1, X 3 0, Y 0 1, Y 1 2]),
   (1, 3, 1, [X 2 1, X 3 0, Y 0 2, Y 1 1]),
   (2, 0, 1, [S, X 0 2, Y 2 2]),
   (2, 0, -1, [X 0 2, X 3 0, Y 0 2, Y 2 3]),
   (2, 0, 1, [X 0 2, X 3 0, Y 0 3, Y 2 2]),
   (2, 0, -1, [X 0 2, X 3 1, Y 1 2, Y 2 3]),
   (2, 0, 1, [X 0 2, X 3 1, Y 1 3, Y 2 2]),
   (2, 1, 1, [S, X 1 2, Y 2 2]),
   (2, 1, -1, [X 1 2, X 3 0, Y 0 2, Y 2 3]),
   (2, 1, 1, [X 1 2, X 3 0, Y 0 3, Y 2 2]),
   (2, 1, -1, [X 1 2, X 3 1, Y 1 2, Y 2 3]),
   (2, 1, 1, [X 1 2, X 3 1, Y 1 3, Y 2 2]),
   (2, 2, 1, [S, S]),
   (2, 2, -1, [S, X 0 2, Y 2 0]),
   (2, 2, -1, [S, X 1 2, Y 2 1]),
   (2, 2, 2, [S, X 3 0, Y 0 3]),
   (2, 2, 2, [S, X 3 1, Y 1 3]),
   (2, 2, 1, [X 0 2, X 3 0, Y 0 0, Y 2 3]),
   (2, 2, -1, [X 0 2, X 3 0, Y 0 3, Y 2 0]),
   (2, 2, 1, [X 0 2, X 3 1, Y 1 0, Y 2 3]),
   (2, 2, -1, [X 0 2, X 3 1, Y 1 3, Y 2 0]),
   (2, 2, 1, [X 1 2, X 3 0, Y 0 1, Y 2 3]),
   (2, 2, -1, [X 1 2, X 3 0, Y 0 3, Y 2 1]),
   (2, 2, 1, [X 1 2, X 3 1, Y 1 1, Y 2 3]),
   (2, 2, -1, [X 1 2, X 3 1, Y 1 3, Y 2 1]),
   (2, 3, -2, [S, X 3 0, Y 0 2]),
   (2, 3, -2, [S, X 3 1, Y 1 2]),
   (2, 3, -1, [X 0 2, X 3 0, Y 0 0, Y 2 2]),
   (2, 3, 1, [X 0 2, X 3 0, Y 0 2, Y 2 0]),
   (2, 3, -1, [X 0 2, X 3 1, Y 1 0, Y 2 2]),
   (2, 3, 1, [X 0 2, X 3 1, Y 1 2, Y 2 0]),
   (2, 3, -1, [X 1 2, X 3 0, Y 0 1, Y 2 2]),
   (2, 3, 1, [X 1 2, X 3 0, Y 0 2, Y 2 1]),
   (2, 3, -1, [X 1 2, X 3 1, Y 1 1, Y 2 2]),
   (2, 3, 1, [X 1 2, X 3 1, Y 1 2, Y 2 1]),
   (3, 0, 2, [S, X 0 2, Y 2 3]),
   (3, 1, 2, [S, X 1 2, Y 2 3]),
   (3, 2, 2, [S, X 2 2, Y 2 3]),
   (3, 3, 3, [S, S]),
   (3, 3, -2, [S, X 0 2, Y 2 0]),
   (3, 3, -2, [S, X 1 2, Y 2 1]),
   (3, 3, -2, [S, X 2 2, Y 2 2])]]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
/-- Théorème 2.3 pour n = 3 : dans ℤ[X, Y, s], pour tous a, b < 3,
3 s^2 W_{a,b} − 4 s^3 δ_{a,b} = Σ_{i,j} G^{a,b}_{i,j} (Z_{i,j} − s δ_{i,j}), égalité de polynômes. -/
theorem cayley_hamilton_3 : ∀ a b, a < 3 → b < 3 → ∀ m,
    coeff (cibleCH 3 4 a b) m = coeff (somme (multsH 3 4 (gCH3.getD (a * 3 + b) [])) (eqnsH 3 4)) m := by
  have h : (List.range 3).all (fun a => (List.range 3).all (fun b =>
      verifEgal (nvH 3 4) 6 2 (cibleCH 3 4 a b) (eqnsH 3 4)
        (multsH 3 4 (gCH3.getD (a * 3 + b) [])))) = true := by decide
  intro a b ha hb
  simp only [List.all_eq_true, List.mem_range] at h
  exact egal_de _ _ _ _ _ _ (h a ha b hb)
end Cyc98

namespace Cyc98

namespace N2
/-- x_{i,k} et y_{k,j} pour n = 2, N = 3 (indices depuis 0, comme dans les fichiers JSON). -/
def X (i k : Nat) : Nat := vx 2 i k
def Y (k j : Nat) : Nat := vy 2 3 k j
end N2

namespace N3
/-- x_{i,k} et y_{k,j} pour n = 3, N = 4 (indices depuis 0, comme dans les fichiers JSON). -/
def X (i k : Nat) : Nat := vx 3 i k
def Y (k j : Nat) : Nat := vy 3 4 k j
end N3

set_option maxRecDepth 100000

open N2 in
/-- B/sorties/I3_ch_F2_D4.cert.json (théorème 2.3, n = 2, p = 2) : 13 termes. -/
def gCert2 : List (Nat × Nat × Int × List Nat) := [
  (0, 0, 1, [X 1 1, Y 1 1]),
  (0, 0, 1, [X 2 1, Y 1 2]),
  (0, 1, 1, [X 1 1, Y 1 0]),
  (0, 2, 1, [X 2 1, Y 1 0]),
  (1, 0, 1, [X 0 0, Y 0 1]),
  (1, 1, 1, [X 0 0, Y 0 0]),
  (1, 1, 1, [X 2 1, Y 1 2]),
  (1, 1, 1, []),
  (1, 2, 1, [X 2 1, Y 1 1]),
  (2, 0, 1, [X 0 0, Y 0 2]),
  (2, 1, 1, [X 1 0, Y 0 2]),
  (2, 2, 1, [X 0 0, Y 0 0]),
  (2, 2, 1, [X 1 0, Y 0 1])]

def fsCert2 : List (Poly (Fin 2)) := eqns (red 2 (-1)) 2 3
def gsCert2 : List (Poly (Fin 2)) := mults (red 2) 2 3 gCert2

set_option maxHeartbeats 0 in
open N2 in
theorem ch_F2_n2_degre4 : Certificat (nvars 2 3) 4 fsCert2 gsCert2 :=
  certificat_de hz2 ha2 hc2 _ 4 2 fsCert2 gsCert2 (by decide)
    ⟨0, by decide, mono (nvars 2 3) [X 0 0, X 1 1, Y 0 0, Y 1 1], by decide, by decide⟩

open N3 in
/-- B/sorties/I4_ch_F3_D6.cert.json (théorème 2.3, n = 3, p = 3) : 321 termes. -/
def gCert3 : List (Nat × Nat × Int × List Nat) := [
  (0, 0, 2, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (0, 0, 2, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (0, 0, 2, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (0, 0, 2, [X 0 0, X 1 2, Y 0 1, Y 2 0]),
  (0, 0, 2, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
  (0, 0, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (0, 0, 1, [X 0 0, X 1 1, Y 0 0, Y 1 1]),
  (0, 0, 1, [X 0 0, X 1 2, Y 0 0, Y 2 1]),
  (0, 0, 1, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
  (0, 0, 1, [X 0 0, X 2 2, Y 0 0, Y 2 2]),
  (0, 0, 1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (0, 0, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (0, 0, 2, [X 1 1, X 2 2, Y 1 1, Y 2 2]),
  (0, 0, 2, [X 1 2, X 2 1, Y 1 2, Y 2 1]),
  (0, 0, 1, [X 1 1, X 2 2, Y 1 2, Y 2 1]),
  (0, 0, 1, [X 1 2, X 2 1, Y 1 1, Y 2 2]),
  (0, 0, 2, [X 1 1, X 3 2, Y 1 1, Y 2 3]),
  (0, 0, 2, [X 1 2, X 3 1, Y 1 3, Y 2 1]),
  (0, 0, 1, [X 1 1, X 3 2, Y 1 3, Y 2 1]),
  (0, 0, 1, [X 1 2, X 3 1, Y 1 1, Y 2 3]),
  (0, 0, 2, [X 2 1, X 3 2, Y 1 2, Y 2 3]),
  (0, 0, 2, [X 2 2, X 3 1, Y 1 3, Y 2 2]),
  (0, 0, 1, [X 2 1, X 3 2, Y 1 3, Y 2 2]),
  (0, 0, 1, [X 2 2, X 3 1, Y 1 2, Y 2 3]),
  (0, 1, 1, [X 1 0, X 1 1, Y 0 0, Y 1 1]),
  (0, 1, 1, [X 1 0, X 1 2, Y 0 0, Y 2 1]),
  (0, 1, 2, [X 1 0, X 1 1, Y 0 1, Y 1 0]),
  (0, 1, 2, [X 1 0, X 1 2, Y 0 1, Y 2 0]),
  (0, 1, 1, [X 1 0, X 2 1, Y 0 0, Y 1 2]),
  (0, 1, 1, [X 1 0, X 2 2, Y 0 0, Y 2 2]),
  (0, 1, 1, [X 1 1, X 2 2, Y 1 0, Y 2 2]),
  (0, 1, 1, [X 1 2, X 2 1, Y 1 2, Y 2 0]),
  (0, 1, 2, [X 1 0, X 2 1, Y 0 2, Y 1 0]),
  (0, 1, 2, [X 1 0, X 2 2, Y 0 2, Y 2 0]),
  (0, 1, 2, [X 1 1, X 2 2, Y 1 2, Y 2 0]),
  (0, 1, 2, [X 1 2, X 2 1, Y 1 0, Y 2 2]),
  (0, 1, 1, [X 1 0, X 3 1, Y 0 0, Y 1 3]),
  (0, 1, 1, [X 1 0, X 3 2, Y 0 0, Y 2 3]),
  (0, 1, 1, [X 1 1, X 3 2, Y 1 0, Y 2 3]),
  (0, 1, 1, [X 1 2, X 3 1, Y 1 3, Y 2 0]),
  (0, 1, 2, [X 1 0, X 3 1, Y 0 3, Y 1 0]),
  (0, 1, 2, [X 1 0, X 3 2, Y 0 3, Y 2 0]),
  (0, 1, 2, [X 1 1, X 3 2, Y 1 3, Y 2 0]),
  (0, 1, 2, [X 1 2, X 3 1, Y 1 0, Y 2 3]),
  (0, 2, 1, [X 2 0, X 2 1, Y 0 0, Y 1 2]),
  (0, 2, 1, [X 2 0, X 2 2, Y 0 0, Y 2 2]),
  (0, 2, 2, [X 2 0, X 2 1, Y 0 2, Y 1 0]),
  (0, 2, 2, [X 2 0, X 2 2, Y 0 2, Y 2 0]),
  (0, 2, 2, [X 1 1, X 2 0, Y 0 1, Y 1 0]),
  (0, 2, 2, [X 1 1, X 2 2, Y 1 0, Y 2 1]),
  (0, 2, 2, [X 1 2, X 2 0, Y 0 1, Y 2 0]),
  (0, 2, 2, [X 1 2, X 2 1, Y 1 1, Y 2 0]),
  (0, 2, 1, [X 1 1, X 2 0, Y 0 0, Y 1 1]),
  (0, 2, 1, [X 1 1, X 2 2, Y 1 1, Y 2 0]),
  (0, 2, 1, [X 1 2, X 2 0, Y 0 0, Y 2 1]),
  (0, 2, 1, [X 1 2, X 2 1, Y 1 0, Y 2 1]),
  (0, 2, 1, [X 2 0, X 3 1, Y 0 0, Y 1 3]),
  (0, 2, 1, [X 2 0, X 3 2, Y 0 0, Y 2 3]),
  (0, 2, 1, [X 2 1, X 3 2, Y 1 0, Y 2 3]),
  (0, 2, 1, [X 2 2, X 3 1, Y 1 3, Y 2 0]),
  (0, 2, 2, [X 2 0, X 3 1, Y 0 3, Y 1 0]),
  (0, 2, 2, [X 2 0, X 3 2, Y 0 3, Y 2 0]),
  (0, 2, 2, [X 2 1, X 3 2, Y 1 3, Y 2 0]),
  (0, 2, 2, [X 2 2, X 3 1, Y 1 0, Y 2 3]),
  (0, 3, 1, [X 3 0, X 3 1, Y 0 0, Y 1 3]),
  (0, 3, 1, [X 3 0, X 3 2, Y 0 0, Y 2 3]),
  (0, 3, 2, [X 3 0, X 3 1, Y 0 3, Y 1 0]),
  (0, 3, 2, [X 3 0, X 3 2, Y 0 3, Y 2 0]),
  (0, 3, 2, [X 1 1, X 3 0, Y 0 1, Y 1 0]),
  (0, 3, 2, [X 1 1, X 3 2, Y 1 0, Y 2 1]),
  (0, 3, 2, [X 1 2, X 3 0, Y 0 1, Y 2 0]),
  (0, 3, 2, [X 1 2, X 3 1, Y 1 1, Y 2 0]),
  (0, 3, 1, [X 1 1, X 3 0, Y 0 0, Y 1 1]),
  (0, 3, 1, [X 1 1, X 3 2, Y 1 1, Y 2 0]),
  (0, 3, 1, [X 1 2, X 3 0, Y 0 0, Y 2 1]),
  (0, 3, 1, [X 1 2, X 3 1, Y 1 0, Y 2 1]),
  (0, 3, 2, [X 2 1, X 3 0, Y 0 2, Y 1 0]),
  (0, 3, 2, [X 2 1, X 3 2, Y 1 0, Y 2 2]),
  (0, 3, 2, [X 2 2, X 3 0, Y 0 2, Y 2 0]),
  (0, 3, 2, [X 2 2, X 3 1, Y 1 2, Y 2 0]),
  (0, 3, 1, [X 2 1, X 3 0, Y 0 0, Y 1 2]),
  (0, 3, 1, [X 2 1, X 3 2, Y 1 2, Y 2 0]),
  (0, 3, 1, [X 2 2, X 3 0, Y 0 0, Y 2 2]),
  (0, 3, 1, [X 2 2, X 3 1, Y 1 0, Y 2 2]),
  (1, 0, 1, [X 0 0, X 0 0, Y 0 0, Y 0 1]),
  (1, 0, 1, [X 0 0, X 0 1, Y 0 1, Y 1 0]),
  (1, 0, 1, [X 0 0, X 0 2, Y 0 1, Y 2 0]),
  (1, 0, 1, [X 0 0, X 1 0, Y 0 1, Y 0 1]),
  (1, 0, 1, [X 0 1, X 1 0, Y 0 1, Y 1 1]),
  (1, 0, 1, [X 0 2, X 1 0, Y 0 1, Y 2 1]),
  (1, 0, 1, [X 0 0, X 2 0, Y 0 1, Y 0 2]),
  (1, 0, 1, [X 0 1, X 2 0, Y 0 1, Y 1 2]),
  (1, 0, 1, [X 0 2, X 2 0, Y 0 1, Y 2 2]),
  (1, 0, 1, [X 0 0, X 3 0, Y 0 1, Y 0 3]),
  (1, 0, 1, [X 0 1, X 3 0, Y 0 1, Y 1 3]),
  (1, 0, 1, [X 0 2, X 3 0, Y 0 1, Y 2 3]),
  (1, 1, 2, [X 0 0, X 1 0, Y 0 0, Y 0 1]),
  (1, 1, 2, [X 0 0, X 0 0, Y 0 0, Y 0 0]),
  (1, 1, 2, [X 0 0, X 2 0, Y 0 0, Y 0 2]),
  (1, 1, 2, [X 0 0, X 3 0, Y 0 0, Y 0 3]),
  (1, 1, 2, [X 0 0, X 0 1, Y 0 0, Y 1 0]),
  (1, 1, 2, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (1, 1, 2, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
  (1, 1, 2, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
  (1, 1, 2, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (1, 1, 2, [X 1 0, X 2 1, Y 0 2, Y 1 1]),
  (1, 1, 2, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (1, 1, 2, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
  (1, 1, 2, [X 0 0, X 0 2, Y 0 0, Y 2 0]),
  (1, 1, 2, [X 0 2, X 1 0, Y 0 0, Y 2 1]),
  (1, 1, 2, [X 0 2, X 2 0, Y 0 0, Y 2 2]),
  (1, 1, 2, [X 0 2, X 3 0, Y 0 0, Y 2 3]),
  (1, 1, 2, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
  (1, 1, 2, [X 1 0, X 2 2, Y 0 2, Y 2 1]),
  (1, 1, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (1, 1, 2, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
  (1, 1, 1, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
  (1, 1, 1, [X 1 0, X 2 1, Y 0 1, Y 1 2]),
  (1, 1, 1, [X 0 0, X 2 2, Y 0 0, Y 2 2]),
  (1, 1, 1, [X 1 0, X 2 2, Y 0 1, Y 2 2]),
  (1, 1, 1, [X 0 0, Y 0 0]),
  (1, 1, 1, [X 1 0, Y 0 1]),
  (1, 1, 1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (1, 1, 1, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
  (1, 1, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (1, 1, 1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
  (1, 1, 2, [X 2 1, Y 1 2]),
  (1, 1, 2, [X 2 2, Y 2 2]),
  (1, 1, 2, [X 3 1, Y 1 3]),
  (1, 1, 2, [X 3 2, Y 2 3]),
  (1, 1, 2, [X 2 1, X 3 2, Y 1 2, Y 2 3]),
  (1, 1, 2, [X 2 2, X 3 1, Y 1 3, Y 2 2]),
  (1, 1, 1, [X 2 1, X 3 2, Y 1 3, Y 2 2]),
  (1, 1, 1, [X 2 2, X 3 1, Y 1 2, Y 2 3]),
  (1, 2, 1, [X 0 0, X 2 1, Y 0 1, Y 1 0]),
  (1, 2, 1, [X 0 0, X 2 2, Y 0 1, Y 2 0]),
  (1, 2, 1, [X 2 0, X 2 1, Y 0 1, Y 1 2]),
  (1, 2, 1, [X 2 0, X 2 2, Y 0 1, Y 2 2]),
  (1, 2, 2, [X 0 0, X 2 1, Y 0 0, Y 1 1]),
  (1, 2, 2, [X 2 0, X 2 1, Y 0 2, Y 1 1]),
  (1, 2, 2, [X 0 0, X 2 2, Y 0 0, Y 2 1]),
  (1, 2, 2, [X 2 0, X 2 2, Y 0 2, Y 2 1]),
  (1, 2, 1, [X 2 0, Y 0 1]),
  (1, 2, 1, [X 2 1, Y 1 1]),
  (1, 2, 1, [X 2 2, Y 2 1]),
  (1, 2, 1, [X 2 0, X 3 1, Y 0 1, Y 1 3]),
  (1, 2, 1, [X 2 0, X 3 2, Y 0 1, Y 2 3]),
  (1, 2, 1, [X 2 1, X 3 2, Y 1 1, Y 2 3]),
  (1, 2, 1, [X 2 2, X 3 1, Y 1 3, Y 2 1]),
  (1, 2, 2, [X 2 0, X 3 1, Y 0 3, Y 1 1]),
  (1, 2, 2, [X 2 0, X 3 2, Y 0 3, Y 2 1]),
  (1, 2, 2, [X 2 1, X 3 2, Y 1 3, Y 2 1]),
  (1, 2, 2, [X 2 2, X 3 1, Y 1 1, Y 2 3]),
  (1, 3, 1, [X 0 0, X 3 1, Y 0 1, Y 1 0]),
  (1, 3, 1, [X 0 0, X 3 2, Y 0 1, Y 2 0]),
  (1, 3, 1, [X 3 0, X 3 1, Y 0 1, Y 1 3]),
  (1, 3, 1, [X 3 0, X 3 2, Y 0 1, Y 2 3]),
  (1, 3, 2, [X 0 0, X 3 1, Y 0 0, Y 1 1]),
  (1, 3, 2, [X 3 0, X 3 1, Y 0 3, Y 1 1]),
  (1, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 1]),
  (1, 3, 2, [X 3 0, X 3 2, Y 0 3, Y 2 1]),
  (1, 3, 1, [X 3 0, Y 0 1]),
  (1, 3, 1, [X 3 1, Y 1 1]),
  (1, 3, 1, [X 3 2, Y 2 1]),
  (1, 3, 2, [X 2 1, X 3 0, Y 0 2, Y 1 1]),
  (1, 3, 2, [X 2 1, X 3 2, Y 1 1, Y 2 2]),
  (1, 3, 2, [X 2 2, X 3 0, Y 0 2, Y 2 1]),
  (1, 3, 2, [X 2 2, X 3 1, Y 1 2, Y 2 1]),
  (1, 3, 1, [X 2 1, X 3 0, Y 0 1, Y 1 2]),
  (1, 3, 1, [X 2 1, X 3 2, Y 1 2, Y 2 1]),
  (1, 3, 1, [X 2 2, X 3 0, Y 0 1, Y 2 2]),
  (1, 3, 1, [X 2 2, X 3 1, Y 1 1, Y 2 2]),
  (2, 0, 1, [X 0 0, X 0 0, Y 0 0, Y 0 2]),
  (2, 0, 1, [X 0 0, X 0 1, Y 0 2, Y 1 0]),
  (2, 0, 1, [X 0 0, X 0 2, Y 0 2, Y 2 0]),
  (2, 0, 1, [X 0 0, X 1 0, Y 0 1, Y 0 2]),
  (2, 0, 1, [X 0 1, X 1 0, Y 0 2, Y 1 1]),
  (2, 0, 1, [X 0 2, X 1 0, Y 0 2, Y 2 1]),
  (2, 0, 1, [X 0 0, X 2 0, Y 0 2, Y 0 2]),
  (2, 0, 1, [X 0 1, X 2 0, Y 0 2, Y 1 2]),
  (2, 0, 1, [X 0 2, X 2 0, Y 0 2, Y 2 2]),
  (2, 0, 1, [X 0 0, X 3 0, Y 0 2, Y 0 3]),
  (2, 0, 1, [X 0 1, X 3 0, Y 0 2, Y 1 3]),
  (2, 0, 1, [X 0 2, X 3 0, Y 0 2, Y 2 3]),
  (2, 1, 1, [X 0 0, X 1 0, Y 0 0, Y 0 2]),
  (2, 1, 1, [X 0 0, X 1 1, Y 0 2, Y 1 0]),
  (2, 1, 1, [X 0 0, X 1 2, Y 0 2, Y 2 0]),
  (2, 1, 1, [X 1 0, X 1 0, Y 0 1, Y 0 2]),
  (2, 1, 1, [X 1 0, X 1 1, Y 0 2, Y 1 1]),
  (2, 1, 1, [X 1 0, X 1 2, Y 0 2, Y 2 1]),
  (2, 1, 1, [X 1 0, X 2 0, Y 0 2, Y 0 2]),
  (2, 1, 1, [X 1 1, X 2 0, Y 0 2, Y 1 2]),
  (2, 1, 1, [X 1 2, X 2 0, Y 0 2, Y 2 2]),
  (2, 1, 1, [X 1 0, X 3 0, Y 0 2, Y 0 3]),
  (2, 1, 1, [X 1 1, X 3 0, Y 0 2, Y 1 3]),
  (2, 1, 1, [X 1 2, X 3 0, Y 0 2, Y 2 3]),
  (2, 2, 2, [X 0 0, X 2 0, Y 0 0, Y 0 2]),
  (2, 2, 2, [X 1 0, X 2 0, Y 0 1, Y 0 2]),
  (2, 2, 2, [X 0 0, X 0 0, Y 0 0, Y 0 0]),
  (2, 2, 1, [X 0 0, X 1 0, Y 0 0, Y 0 1]),
  (2, 2, 2, [X 0 0, X 3 0, Y 0 0, Y 0 3]),
  (2, 2, 2, [X 1 0, X 1 0, Y 0 1, Y 0 1]),
  (2, 2, 2, [X 1 0, X 3 0, Y 0 1, Y 0 3]),
  (2, 2, 2, [X 0 0, X 0 1, Y 0 0, Y 1 0]),
  (2, 2, 2, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (2, 2, 2, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
  (2, 2, 2, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
  (2, 2, 2, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (2, 2, 2, [X 1 0, X 1 1, Y 0 1, Y 1 1]),
  (2, 2, 2, [X 1 1, X 2 0, Y 0 1, Y 1 2]),
  (2, 2, 2, [X 1 1, X 3 0, Y 0 1, Y 1 3]),
  (2, 2, 2, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (2, 2, 2, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
  (2, 2, 2, [X 2 0, X 3 1, Y 0 3, Y 1 2]),
  (2, 2, 2, [X 0 0, X 0 2, Y 0 0, Y 2 0]),
  (2, 2, 2, [X 0 2, X 1 0, Y 0 0, Y 2 1]),
  (2, 2, 2, [X 0 2, X 2 0, Y 0 0, Y 2 2]),
  (2, 2, 2, [X 0 2, X 3 0, Y 0 0, Y 2 3]),
  (2, 2, 2, [X 0 0, X 1 2, Y 0 1, Y 2 0]),
  (2, 2, 2, [X 1 0, X 1 2, Y 0 1, Y 2 1]),
  (2, 2, 2, [X 1 2, X 2 0, Y 0 1, Y 2 2]),
  (2, 2, 2, [X 1 2, X 3 0, Y 0 1, Y 2 3]),
  (2, 2, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (2, 2, 2, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
  (2, 2, 2, [X 2 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 2, 1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (2, 2, 1, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
  (2, 2, 1, [X 2 0, X 3 1, Y 0 2, Y 1 3]),
  (2, 2, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (2, 2, 1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
  (2, 2, 1, [X 2 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 2, 2, [X 0 0, Y 0 0]),
  (2, 2, 2, [X 1 0, Y 0 1]),
  (2, 2, 2, [X 2 0, Y 0 2]),
  (2, 2, 1, [X 3 1, Y 1 3]),
  (2, 2, 1, [X 3 2, Y 2 3]),
  (2, 2, 2, []),
  (2, 3, 1, [X 0 0, X 3 1, Y 0 2, Y 1 0]),
  (2, 3, 1, [X 0 0, X 3 2, Y 0 2, Y 2 0]),
  (2, 3, 1, [X 1 0, X 3 1, Y 0 2, Y 1 1]),
  (2, 3, 1, [X 1 0, X 3 2, Y 0 2, Y 2 1]),
  (2, 3, 1, [X 3 0, X 3 1, Y 0 2, Y 1 3]),
  (2, 3, 1, [X 3 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 3, 2, [X 0 0, X 3 1, Y 0 0, Y 1 2]),
  (2, 3, 2, [X 1 0, X 3 1, Y 0 1, Y 1 2]),
  (2, 3, 2, [X 3 0, X 3 1, Y 0 3, Y 1 2]),
  (2, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 2]),
  (2, 3, 2, [X 1 0, X 3 2, Y 0 1, Y 2 2]),
  (2, 3, 2, [X 3 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 3, 2, [X 3 0, Y 0 2]),
  (2, 3, 2, [X 3 1, Y 1 2]),
  (2, 3, 2, [X 3 2, Y 2 2]),
  (3, 0, 1, [X 0 0, X 0 0, Y 0 0, Y 0 3]),
  (3, 0, 1, [X 0 0, X 0 1, Y 0 3, Y 1 0]),
  (3, 0, 1, [X 0 0, X 0 2, Y 0 3, Y 2 0]),
  (3, 0, 1, [X 0 0, X 1 0, Y 0 1, Y 0 3]),
  (3, 0, 1, [X 0 1, X 1 0, Y 0 3, Y 1 1]),
  (3, 0, 1, [X 0 2, X 1 0, Y 0 3, Y 2 1]),
  (3, 0, 1, [X 0 0, X 2 0, Y 0 2, Y 0 3]),
  (3, 0, 1, [X 0 1, X 2 0, Y 0 3, Y 1 2]),
  (3, 0, 1, [X 0 2, X 2 0, Y 0 3, Y 2 2]),
  (3, 0, 1, [X 0 0, X 3 0, Y 0 3, Y 0 3]),
  (3, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 1 3]),
  (3, 0, 1, [X 0 2, X 3 0, Y 0 3, Y 2 3]),
  (3, 1, 1, [X 0 0, X 1 0, Y 0 0, Y 0 3]),
  (3, 1, 1, [X 0 0, X 1 1, Y 0 3, Y 1 0]),
  (3, 1, 1, [X 0 0, X 1 2, Y 0 3, Y 2 0]),
  (3, 1, 1, [X 1 0, X 1 0, Y 0 1, Y 0 3]),
  (3, 1, 1, [X 1 0, X 1 1, Y 0 3, Y 1 1]),
  (3, 1, 1, [X 1 0, X 1 2, Y 0 3, Y 2 1]),
  (3, 1, 1, [X 1 0, X 2 0, Y 0 2, Y 0 3]),
  (3, 1, 1, [X 1 1, X 2 0, Y 0 3, Y 1 2]),
  (3, 1, 1, [X 1 2, X 2 0, Y 0 3, Y 2 2]),
  (3, 1, 1, [X 1 0, X 3 0, Y 0 3, Y 0 3]),
  (3, 1, 1, [X 1 1, X 3 0, Y 0 3, Y 1 3]),
  (3, 1, 1, [X 1 2, X 3 0, Y 0 3, Y 2 3]),
  (3, 2, 1, [X 0 0, X 2 0, Y 0 0, Y 0 3]),
  (3, 2, 1, [X 0 0, X 2 1, Y 0 3, Y 1 0]),
  (3, 2, 1, [X 0 0, X 2 2, Y 0 3, Y 2 0]),
  (3, 2, 1, [X 1 0, X 2 0, Y 0 1, Y 0 3]),
  (3, 2, 1, [X 1 0, X 2 1, Y 0 3, Y 1 1]),
  (3, 2, 1, [X 1 0, X 2 2, Y 0 3, Y 2 1]),
  (3, 2, 1, [X 2 0, X 2 0, Y 0 2, Y 0 3]),
  (3, 2, 1, [X 2 0, X 2 1, Y 0 3, Y 1 2]),
  (3, 2, 1, [X 2 0, X 2 2, Y 0 3, Y 2 2]),
  (3, 2, 1, [X 2 0, X 3 0, Y 0 3, Y 0 3]),
  (3, 2, 1, [X 2 1, X 3 0, Y 0 3, Y 1 3]),
  (3, 2, 1, [X 2 2, X 3 0, Y 0 3, Y 2 3]),
  (3, 3, 2, [X 0 0, X 3 0, Y 0 0, Y 0 3]),
  (3, 3, 2, [X 1 0, X 3 0, Y 0 1, Y 0 3]),
  (3, 3, 2, [X 2 0, X 3 0, Y 0 2, Y 0 3]),
  (3, 3, 2, [X 0 0, X 0 0, Y 0 0, Y 0 0]),
  (3, 3, 1, [X 0 0, X 1 0, Y 0 0, Y 0 1]),
  (3, 3, 1, [X 0 0, X 2 0, Y 0 0, Y 0 2]),
  (3, 3, 2, [X 1 0, X 1 0, Y 0 1, Y 0 1]),
  (3, 3, 1, [X 1 0, X 2 0, Y 0 1, Y 0 2]),
  (3, 3, 2, [X 2 0, X 2 0, Y 0 2, Y 0 2]),
  (3, 3, 2, [X 0 0, X 0 1, Y 0 0, Y 1 0]),
  (3, 3, 2, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (3, 3, 2, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
  (3, 3, 2, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
  (3, 3, 2, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (3, 3, 2, [X 1 0, X 1 1, Y 0 1, Y 1 1]),
  (3, 3, 2, [X 1 1, X 2 0, Y 0 1, Y 1 2]),
  (3, 3, 2, [X 1 1, X 3 0, Y 0 1, Y 1 3]),
  (3, 3, 2, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (3, 3, 2, [X 1 0, X 2 1, Y 0 2, Y 1 1]),
  (3, 3, 2, [X 2 0, X 2 1, Y 0 2, Y 1 2]),
  (3, 3, 2, [X 2 1, X 3 0, Y 0 2, Y 1 3]),
  (3, 3, 2, [X 0 0, X 0 2, Y 0 0, Y 2 0]),
  (3, 3, 2, [X 0 2, X 1 0, Y 0 0, Y 2 1]),
  (3, 3, 2, [X 0 2, X 2 0, Y 0 0, Y 2 2]),
  (3, 3, 2, [X 0 2, X 3 0, Y 0 0, Y 2 3]),
  (3, 3, 2, [X 0 0, X 1 2, Y 0 1, Y 2 0]),
  (3, 3, 2, [X 1 0, X 1 2, Y 0 1, Y 2 1]),
  (3, 3, 2, [X 1 2, X 2 0, Y 0 1, Y 2 2]),
  (3, 3, 2, [X 1 2, X 3 0, Y 0 1, Y 2 3]),
  (3, 3, 2, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
  (3, 3, 2, [X 1 0, X 2 2, Y 0 2, Y 2 1]),
  (3, 3, 2, [X 2 0, X 2 2, Y 0 2, Y 2 2]),
  (3, 3, 2, [X 2 2, X 3 0, Y 0 2, Y 2 3])]

def fsCert3 : List (Poly (Fin 3)) := eqns (red 3 (-1)) 3 4
def gsCert3 : List (Poly (Fin 3)) := mults (red 3) 3 4 gCert3

set_option maxHeartbeats 0 in
open N3 in
theorem ch_F3_n3_degre6 : Certificat (nvars 3 4) 6 fsCert3 gsCert3 :=
  certificat_de hz3 ha3 hc3 _ 6 2 fsCert3 gsCert3 (by decide)
    ⟨0, by decide, mono (nvars 3 4) [X 0 0, X 0 0, X 1 1, Y 0 0, Y 0 1, Y 1 0], by decide, by decide⟩

end Cyc98

#print axioms Cyc98.coeff_hors
#print axioms Cyc98.support
#print axioms Cyc98.coeff_app
#print axioms Cyc98.coeff_fusion
#print axioms Cyc98.coeff_flat_paires
#print axioms Cyc98.coeff_trier
#print axioms Cyc98.coeff_normal
#print axioms Cyc98.enc_mmul
#print axioms Cyc98.deg_mmul
#print axioms Cyc98.length_mmul
#print axioms Cyc98.le_deg
#print axioms Cyc98.enc_inj
#print axioms Cyc98.enc_un
#print axioms Cyc98.encP_pmul
#print axioms Cyc98.encP_somme
#print axioms Cyc98.coeff_enc
#print axioms Cyc98.mem_somme
#print axioms Cyc98.mem_pmul
#print axioms Cyc98.certificat_de
#print axioms Cyc98.hzI
#print axioms Cyc98.haI
#print axioms Cyc98.hcI
#print axioms Cyc98.hz2
#print axioms Cyc98.ha2
#print axioms Cyc98.hc2
#print axioms Cyc98.hz3
#print axioms Cyc98.ha3
#print axioms Cyc98.hc3
#print axioms Cyc98.coeff_negP
#print axioms Cyc98.egal_de
#print axioms Cyc98.cayley_hamilton_2
#print axioms Cyc98.cayley_hamilton_3
#print axioms Cyc98.ch_F2_n2_degre4
#print axioms Cyc98.ch_F3_n3_degre6
