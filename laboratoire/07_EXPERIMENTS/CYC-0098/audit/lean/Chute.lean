/-
CYC-0098 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Fichier 1 sur 4 : les certificats de chute de petite taille (théorème 2.2, retenue de Lucas).

Équations de l'énoncé : f_{i,j} = Σ_{k<n} x_{i,k} y_{k,j} − δ_{i,j}, i, j < N = n + 1, construites
ici à partir de la définition, sans axiome booléen. Un polynôme est une liste de termes
(coefficient, vecteur d'exposants) ; le coefficient d'un monôme est la somme des coefficients
des termes qui le portent ; le produit est le développement terme à terme. `Certificat` est la
définition du cycle 96 : Σ g_{i,j} f_{i,j} = 1 coefficient par coefficient, pour tout monôme ;
deg(g_{i,j} f_{i,j}) ≤ D pour tout (i, j) ; le degré D est atteint.

Différence avec le cycle 96 : le contrôle n'est plus quadratique. `verifCert` code chaque
vecteur d'exposants par un entier en base D + 1 (`enc`), développe Σ g f sur les codes, trie
par fusion en regroupant les termes semblables (`normal`) et compare au terme constant 1.
`certificat_de` prouve que ce contrôle entraîne `Certificat` : la fusion conserve les
coefficients (`coeff_normal`), le codage est additif (`enc_mmul`) et injectif sur les vecteurs
de même longueur à entrées < D + 1 (`enc_inj`), et les bornes de degré, contrôlées sur les
multiplicateurs et les équations, garantissent ces entrées.

Prouvé : D₂(2) ≤ 4, D₃(3) ≤ 6, D₃(4) ≤ 6, par les certificats calculés de l'explorateur A
(`A/sorties/B_p2_n2.json`, `B_p3_n3.json`, `B_p3_n4.json`), de degré exactement 4, 6 et 6.
NON prouvé ici : les minorants (D₂(2) ≥ 4, D₃(n) ≥ 6), la construction de ces certificats par la
formule du théorème 2.2, le théorème 2.2 en général.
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

namespace N4
/-- x_{i,k} et y_{k,j} pour n = 4, N = 5 (indices depuis 0, comme dans les fichiers JSON). -/
def X (i k : Nat) : Nat := vx 4 i k
def Y (k j : Nat) : Nat := vy 4 5 k j
end N4

set_option maxRecDepth 100000

open N2 in
/-- A/sorties/B_p2_n2.json (théorème 2.2, n = 2, p = 2) : 13 termes. Ce sont les mêmes 13 termes que B/sorties/I3_ch_F2_D4.cert.json (Cayley–Hamilton). -/
def gP2n2 : List (Nat × Nat × Int × List Nat) := [
  (0, 0, 1, [X 1 1, Y 1 1]),
  (0, 0, 1, [X 2 1, Y 1 2]),
  (0, 1, 1, [X 1 1, Y 1 0]),
  (0, 2, 1, [X 2 1, Y 1 0]),
  (1, 0, 1, [X 0 0, Y 0 1]),
  (1, 1, 1, [X 2 1, Y 1 2]),
  (1, 1, 1, []),
  (1, 1, 1, [X 0 0, Y 0 0]),
  (1, 2, 1, [X 2 1, Y 1 1]),
  (2, 0, 1, [X 0 0, Y 0 2]),
  (2, 1, 1, [X 1 0, Y 0 2]),
  (2, 2, 1, [X 0 0, Y 0 0]),
  (2, 2, 1, [X 1 0, Y 0 1])]

def fsP2n2 : List (Poly (Fin 2)) := eqns (red 2 (-1)) 2 3
def gsP2n2 : List (Poly (Fin 2)) := mults (red 2) 2 3 gP2n2

set_option maxHeartbeats 0 in
open N2 in
theorem chute_F2_n2_degre4 : Certificat (nvars 2 3) 4 fsP2n2 gsP2n2 :=
  certificat_de hz2 ha2 hc2 _ 4 2 fsP2n2 gsP2n2 (by decide)
    ⟨0, by decide, mono (nvars 2 3) [X 0 0, X 1 1, Y 0 0, Y 1 1], by decide, by decide⟩

open N3 in
/-- A/sorties/B_p3_n3.json (théorème 2.2, n = 3, p = 3) : 119 termes. -/
def gP3n3 : List (Nat × Nat × Int × List Nat) := [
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
  (0, 1, 1, [X 1 1, X 2 2, Y 1 0, Y 2 2]),
  (0, 1, 1, [X 1 2, X 2 1, Y 1 2, Y 2 0]),
  (0, 1, 2, [X 1 1, X 2 2, Y 1 2, Y 2 0]),
  (0, 1, 2, [X 1 2, X 2 1, Y 1 0, Y 2 2]),
  (0, 1, 1, [X 1 1, X 3 2, Y 1 0, Y 2 3]),
  (0, 1, 1, [X 1 2, X 3 1, Y 1 3, Y 2 0]),
  (0, 1, 2, [X 1 1, X 3 2, Y 1 3, Y 2 0]),
  (0, 1, 2, [X 1 2, X 3 1, Y 1 0, Y 2 3]),
  (0, 2, 2, [X 1 1, X 2 2, Y 1 0, Y 2 1]),
  (0, 2, 2, [X 1 2, X 2 1, Y 1 1, Y 2 0]),
  (0, 2, 1, [X 1 1, X 2 2, Y 1 1, Y 2 0]),
  (0, 2, 1, [X 1 2, X 2 1, Y 1 0, Y 2 1]),
  (0, 2, 1, [X 2 1, X 3 2, Y 1 0, Y 2 3]),
  (0, 2, 1, [X 2 2, X 3 1, Y 1 3, Y 2 0]),
  (0, 2, 2, [X 2 1, X 3 2, Y 1 3, Y 2 0]),
  (0, 2, 2, [X 2 2, X 3 1, Y 1 0, Y 2 3]),
  (0, 3, 2, [X 1 1, X 3 2, Y 1 0, Y 2 1]),
  (0, 3, 2, [X 1 2, X 3 1, Y 1 1, Y 2 0]),
  (0, 3, 1, [X 1 1, X 3 2, Y 1 1, Y 2 0]),
  (0, 3, 1, [X 1 2, X 3 1, Y 1 0, Y 2 1]),
  (0, 3, 2, [X 2 1, X 3 2, Y 1 0, Y 2 2]),
  (0, 3, 2, [X 2 2, X 3 1, Y 1 2, Y 2 0]),
  (0, 3, 1, [X 2 1, X 3 2, Y 1 2, Y 2 0]),
  (0, 3, 1, [X 2 2, X 3 1, Y 1 0, Y 2 2]),
  (1, 0, 2, [X 0 0, X 2 1, Y 0 1, Y 1 2]),
  (1, 0, 2, [X 0 0, X 2 2, Y 0 1, Y 2 2]),
  (1, 0, 1, [X 0 0, X 2 1, Y 0 2, Y 1 1]),
  (1, 0, 1, [X 0 0, X 2 2, Y 0 2, Y 2 1]),
  (1, 0, 2, [X 0 0, X 3 1, Y 0 1, Y 1 3]),
  (1, 0, 2, [X 0 0, X 3 2, Y 0 1, Y 2 3]),
  (1, 0, 1, [X 0 0, X 3 1, Y 0 3, Y 1 1]),
  (1, 0, 1, [X 0 0, X 3 2, Y 0 3, Y 2 1]),
  (1, 1, 2, [X 2 1, Y 1 2]),
  (1, 1, 2, [X 2 2, Y 2 2]),
  (1, 1, 2, [X 3 1, Y 1 3]),
  (1, 1, 2, [X 3 2, Y 2 3]),
  (1, 1, 2, [X 2 1, X 3 2, Y 1 2, Y 2 3]),
  (1, 1, 2, [X 2 2, X 3 1, Y 1 3, Y 2 2]),
  (1, 1, 1, [X 2 1, X 3 2, Y 1 3, Y 2 2]),
  (1, 1, 1, [X 2 2, X 3 1, Y 1 2, Y 2 3]),
  (1, 1, 1, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
  (1, 1, 1, [X 0 0, X 2 2, Y 0 0, Y 2 2]),
  (1, 1, 2, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (1, 1, 2, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
  (1, 1, 1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (1, 1, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (1, 1, 2, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (1, 1, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (1, 2, 1, [X 2 1, Y 1 1]),
  (1, 2, 1, [X 2 2, Y 2 1]),
  (1, 2, 1, [X 2 1, X 3 2, Y 1 1, Y 2 3]),
  (1, 2, 1, [X 2 2, X 3 1, Y 1 3, Y 2 1]),
  (1, 2, 2, [X 2 1, X 3 2, Y 1 3, Y 2 1]),
  (1, 2, 2, [X 2 2, X 3 1, Y 1 1, Y 2 3]),
  (1, 2, 2, [X 0 0, X 2 1, Y 0 0, Y 1 1]),
  (1, 2, 2, [X 0 0, X 2 2, Y 0 0, Y 2 1]),
  (1, 2, 1, [X 0 0, X 2 1, Y 0 1, Y 1 0]),
  (1, 2, 1, [X 0 0, X 2 2, Y 0 1, Y 2 0]),
  (1, 3, 1, [X 3 1, Y 1 1]),
  (1, 3, 1, [X 3 2, Y 2 1]),
  (1, 3, 2, [X 2 1, X 3 2, Y 1 1, Y 2 2]),
  (1, 3, 2, [X 2 2, X 3 1, Y 1 2, Y 2 1]),
  (1, 3, 1, [X 2 1, X 3 2, Y 1 2, Y 2 1]),
  (1, 3, 1, [X 2 2, X 3 1, Y 1 1, Y 2 2]),
  (1, 3, 2, [X 0 0, X 3 1, Y 0 0, Y 1 1]),
  (1, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 1]),
  (1, 3, 1, [X 0 0, X 3 1, Y 0 1, Y 1 0]),
  (1, 3, 1, [X 0 0, X 3 2, Y 0 1, Y 2 0]),
  (2, 0, 2, [X 0 0, Y 0 2]),
  (2, 0, 2, [X 0 0, X 3 1, Y 0 2, Y 1 3]),
  (2, 0, 2, [X 0 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 0, 1, [X 0 0, X 3 1, Y 0 3, Y 1 2]),
  (2, 0, 1, [X 0 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 1, 2, [X 1 0, Y 0 2]),
  (2, 1, 2, [X 1 0, X 3 1, Y 0 2, Y 1 3]),
  (2, 1, 2, [X 1 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 1, 1, [X 1 0, X 3 1, Y 0 3, Y 1 2]),
  (2, 1, 1, [X 1 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 2, 1, [X 3 1, Y 1 3]),
  (2, 2, 1, [X 3 2, Y 2 3]),
  (2, 2, 2, []),
  (2, 2, 1, [X 1 0, Y 0 1]),
  (2, 2, 1, [X 0 0, Y 0 0]),
  (2, 2, 1, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (2, 2, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (2, 2, 2, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (2, 2, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (2, 2, 1, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
  (2, 2, 1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
  (2, 2, 2, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
  (2, 2, 2, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
  (2, 3, 2, [X 3 1, Y 1 2]),
  (2, 3, 2, [X 3 2, Y 2 2]),
  (2, 3, 2, [X 0 0, X 3 1, Y 0 0, Y 1 2]),
  (2, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 2]),
  (2, 3, 1, [X 0 0, X 3 1, Y 0 2, Y 1 0]),
  (2, 3, 1, [X 0 0, X 3 2, Y 0 2, Y 2 0]),
  (2, 3, 2, [X 1 0, X 3 1, Y 0 1, Y 1 2]),
  (2, 3, 2, [X 1 0, X 3 2, Y 0 1, Y 2 2]),
  (2, 3, 1, [X 1 0, X 3 1, Y 0 2, Y 1 1]),
  (2, 3, 1, [X 1 0, X 3 2, Y 0 2, Y 2 1]),
  (3, 0, 1, [X 0 0, Y 0 3]),
  (3, 1, 1, [X 1 0, Y 0 3]),
  (3, 2, 1, [X 2 0, Y 0 3]),
  (3, 3, 2, [X 1 0, Y 0 1]),
  (3, 3, 2, [X 0 0, Y 0 0]),
  (3, 3, 2, [X 2 0, Y 0 2])]

def fsP3n3 : List (Poly (Fin 3)) := eqns (red 3 (-1)) 3 4
def gsP3n3 : List (Poly (Fin 3)) := mults (red 3) 3 4 gP3n3

set_option maxHeartbeats 0 in
open N3 in
theorem chute_F3_n3_degre6 : Certificat (nvars 3 4) 6 fsP3n3 gsP3n3 :=
  certificat_de hz3 ha3 hc3 _ 6 2 fsP3n3 gsP3n3 (by decide)
    ⟨0, by decide, mono (nvars 3 4) [X 0 0, X 1 1, X 2 2, Y 0 0, Y 1 1, Y 2 2], by decide, by decide⟩

open N4 in
/-- A/sorties/B_p3_n4.json (théorème 2.2, n = 4, p = 3) : 521 termes. -/
def gP3n4 : List (Nat × Nat × Int × List Nat) := [
  (0, 0, 2, [X 1 2, X 2 3, Y 2 1, Y 3 2]),
  (0, 0, 2, [X 1 3, X 2 2, Y 2 2, Y 3 1]),
  (0, 0, 1, [X 1 2, X 2 3, Y 2 2, Y 3 1]),
  (0, 0, 1, [X 1 3, X 2 2, Y 2 1, Y 3 2]),
  (0, 0, 2, [X 1 2, X 3 3, Y 2 1, Y 3 3]),
  (0, 0, 2, [X 1 3, X 3 2, Y 2 3, Y 3 1]),
  (0, 0, 1, [X 1 2, X 3 3, Y 2 3, Y 3 1]),
  (0, 0, 1, [X 1 3, X 3 2, Y 2 1, Y 3 3]),
  (0, 0, 2, [X 1 2, X 4 3, Y 2 1, Y 3 4]),
  (0, 0, 2, [X 1 3, X 4 2, Y 2 4, Y 3 1]),
  (0, 0, 1, [X 1 2, X 4 3, Y 2 4, Y 3 1]),
  (0, 0, 1, [X 1 3, X 4 2, Y 2 1, Y 3 4]),
  (0, 0, 2, [X 2 2, X 3 3, Y 2 2, Y 3 3]),
  (0, 0, 2, [X 2 3, X 3 2, Y 2 3, Y 3 2]),
  (0, 0, 1, [X 2 2, X 3 3, Y 2 3, Y 3 2]),
  (0, 0, 1, [X 2 3, X 3 2, Y 2 2, Y 3 3]),
  (0, 0, 2, [X 2 2, X 4 3, Y 2 2, Y 3 4]),
  (0, 0, 2, [X 2 3, X 4 2, Y 2 4, Y 3 2]),
  (0, 0, 1, [X 2 2, X 4 3, Y 2 4, Y 3 2]),
  (0, 0, 1, [X 2 3, X 4 2, Y 2 2, Y 3 4]),
  (0, 0, 2, [X 3 2, X 4 3, Y 2 3, Y 3 4]),
  (0, 0, 2, [X 3 3, X 4 2, Y 2 4, Y 3 3]),
  (0, 0, 1, [X 3 2, X 4 3, Y 2 4, Y 3 3]),
  (0, 0, 1, [X 3 3, X 4 2, Y 2 3, Y 3 4]),
  (0, 1, 1, [X 1 2, X 2 3, Y 2 0, Y 3 2]),
  (0, 1, 1, [X 1 3, X 2 2, Y 2 2, Y 3 0]),
  (0, 1, 2, [X 1 2, X 2 3, Y 2 2, Y 3 0]),
  (0, 1, 2, [X 1 3, X 2 2, Y 2 0, Y 3 2]),
  (0, 1, 1, [X 1 2, X 3 3, Y 2 0, Y 3 3]),
  (0, 1, 1, [X 1 3, X 3 2, Y 2 3, Y 3 0]),
  (0, 1, 2, [X 1 2, X 3 3, Y 2 3, Y 3 0]),
  (0, 1, 2, [X 1 3, X 3 2, Y 2 0, Y 3 3]),
  (0, 1, 1, [X 1 2, X 4 3, Y 2 0, Y 3 4]),
  (0, 1, 1, [X 1 3, X 4 2, Y 2 4, Y 3 0]),
  (0, 1, 2, [X 1 2, X 4 3, Y 2 4, Y 3 0]),
  (0, 1, 2, [X 1 3, X 4 2, Y 2 0, Y 3 4]),
  (0, 2, 2, [X 1 2, X 2 3, Y 2 0, Y 3 1]),
  (0, 2, 2, [X 1 3, X 2 2, Y 2 1, Y 3 0]),
  (0, 2, 1, [X 1 2, X 2 3, Y 2 1, Y 3 0]),
  (0, 2, 1, [X 1 3, X 2 2, Y 2 0, Y 3 1]),
  (0, 2, 1, [X 2 2, X 3 3, Y 2 0, Y 3 3]),
  (0, 2, 1, [X 2 3, X 3 2, Y 2 3, Y 3 0]),
  (0, 2, 2, [X 2 2, X 3 3, Y 2 3, Y 3 0]),
  (0, 2, 2, [X 2 3, X 3 2, Y 2 0, Y 3 3]),
  (0, 2, 1, [X 2 2, X 4 3, Y 2 0, Y 3 4]),
  (0, 2, 1, [X 2 3, X 4 2, Y 2 4, Y 3 0]),
  (0, 2, 2, [X 2 2, X 4 3, Y 2 4, Y 3 0]),
  (0, 2, 2, [X 2 3, X 4 2, Y 2 0, Y 3 4]),
  (0, 3, 2, [X 1 2, X 3 3, Y 2 0, Y 3 1]),
  (0, 3, 2, [X 1 3, X 3 2, Y 2 1, Y 3 0]),
  (0, 3, 1, [X 1 2, X 3 3, Y 2 1, Y 3 0]),
  (0, 3, 1, [X 1 3, X 3 2, Y 2 0, Y 3 1]),
  (0, 3, 2, [X 2 2, X 3 3, Y 2 0, Y 3 2]),
  (0, 3, 2, [X 2 3, X 3 2, Y 2 2, Y 3 0]),
  (0, 3, 1, [X 2 2, X 3 3, Y 2 2, Y 3 0]),
  (0, 3, 1, [X 2 3, X 3 2, Y 2 0, Y 3 2]),
  (0, 3, 1, [X 3 2, X 4 3, Y 2 0, Y 3 4]),
  (0, 3, 1, [X 3 3, X 4 2, Y 2 4, Y 3 0]),
  (0, 3, 2, [X 3 2, X 4 3, Y 2 4, Y 3 0]),
  (0, 3, 2, [X 3 3, X 4 2, Y 2 0, Y 3 4]),
  (0, 4, 2, [X 1 2, X 4 3, Y 2 0, Y 3 1]),
  (0, 4, 2, [X 1 3, X 4 2, Y 2 1, Y 3 0]),
  (0, 4, 1, [X 1 2, X 4 3, Y 2 1, Y 3 0]),
  (0, 4, 1, [X 1 3, X 4 2, Y 2 0, Y 3 1]),
  (0, 4, 2, [X 2 2, X 4 3, Y 2 0, Y 3 2]),
  (0, 4, 2, [X 2 3, X 4 2, Y 2 2, Y 3 0]),
  (0, 4, 1, [X 2 2, X 4 3, Y 2 2, Y 3 0]),
  (0, 4, 1, [X 2 3, X 4 2, Y 2 0, Y 3 2]),
  (0, 4, 2, [X 3 2, X 4 3, Y 2 0, Y 3 3]),
  (0, 4, 2, [X 3 3, X 4 2, Y 2 3, Y 3 0]),
  (0, 4, 1, [X 3 2, X 4 3, Y 2 3, Y 3 0]),
  (0, 4, 1, [X 3 3, X 4 2, Y 2 0, Y 3 3]),
  (1, 0, 2, [X 0 0, X 2 2, Y 0 1, Y 2 2]),
  (1, 0, 2, [X 0 0, X 2 3, Y 0 1, Y 3 2]),
  (1, 0, 1, [X 0 0, X 2 2, Y 0 2, Y 2 1]),
  (1, 0, 1, [X 0 0, X 2 3, Y 0 2, Y 3 1]),
  (1, 0, 2, [X 0 0, X 3 2, Y 0 1, Y 2 3]),
  (1, 0, 2, [X 0 0, X 3 3, Y 0 1, Y 3 3]),
  (1, 0, 1, [X 0 0, X 3 2, Y 0 3, Y 2 1]),
  (1, 0, 1, [X 0 0, X 3 3, Y 0 3, Y 3 1]),
  (1, 0, 2, [X 0 0, X 4 2, Y 0 1, Y 2 4]),
  (1, 0, 2, [X 0 0, X 4 3, Y 0 1, Y 3 4]),
  (1, 0, 1, [X 0 0, X 4 2, Y 0 4, Y 2 1]),
  (1, 0, 1, [X 0 0, X 4 3, Y 0 4, Y 3 1]),
  (1, 0, 2, [X 0 1, X 2 2, Y 1 1, Y 2 2]),
  (1, 0, 2, [X 0 1, X 2 3, Y 1 1, Y 3 2]),
  (1, 0, 1, [X 0 1, X 2 2, Y 1 2, Y 2 1]),
  (1, 0, 1, [X 0 1, X 2 3, Y 1 2, Y 3 1]),
  (1, 0, 2, [X 0 1, X 3 2, Y 1 1, Y 2 3]),
  (1, 0, 2, [X 0 1, X 3 3, Y 1 1, Y 3 3]),
  (1, 0, 1, [X 0 1, X 3 2, Y 1 3, Y 2 1]),
  (1, 0, 1, [X 0 1, X 3 3, Y 1 3, Y 3 1]),
  (1, 0, 2, [X 0 1, X 4 2, Y 1 1, Y 2 4]),
  (1, 0, 2, [X 0 1, X 4 3, Y 1 1, Y 3 4]),
  (1, 0, 1, [X 0 1, X 4 2, Y 1 4, Y 2 1]),
  (1, 0, 1, [X 0 1, X 4 3, Y 1 4, Y 3 1]),
  (1, 1, 2, [X 2 2, X 3 3, Y 2 2, Y 3 3]),
  (1, 1, 2, [X 2 2, Y 2 2]),
  (1, 1, 2, [X 2 3, X 3 2, Y 2 3, Y 3 2]),
  (1, 1, 2, [X 2 3, Y 3 2]),
  (1, 1, 2, [X 3 2, Y 2 3]),
  (1, 1, 2, [X 3 3, Y 3 3]),
  (1, 1, 1, [X 2 2, X 3 3, Y 2 3, Y 3 2]),
  (1, 1, 1, [X 2 3, X 3 2, Y 2 2, Y 3 3]),
  (1, 1, 2, [X 2 2, X 4 3, Y 2 2, Y 3 4]),
  (1, 1, 2, [X 2 3, X 4 2, Y 2 4, Y 3 2]),
  (1, 1, 2, [X 4 2, Y 2 4]),
  (1, 1, 2, [X 4 3, Y 3 4]),
  (1, 1, 1, [X 2 2, X 4 3, Y 2 4, Y 3 2]),
  (1, 1, 1, [X 2 3, X 4 2, Y 2 2, Y 3 4]),
  (1, 1, 2, [X 3 2, X 4 3, Y 2 3, Y 3 4]),
  (1, 1, 2, [X 3 3, X 4 2, Y 2 4, Y 3 3]),
  (1, 1, 1, [X 3 2, X 4 3, Y 2 4, Y 3 3]),
  (1, 1, 1, [X 3 3, X 4 2, Y 2 3, Y 3 4]),
  (1, 1, 1, [X 0 0, X 2 2, Y 0 0, Y 2 2]),
  (1, 1, 1, [X 0 0, X 2 3, Y 0 0, Y 3 2]),
  (1, 1, 2, [X 0 0, X 2 2, Y 0 2, Y 2 0]),
  (1, 1, 2, [X 0 0, X 2 3, Y 0 2, Y 3 0]),
  (1, 1, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (1, 1, 1, [X 0 0, X 3 3, Y 0 0, Y 3 3]),
  (1, 1, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (1, 1, 2, [X 0 0, X 3 3, Y 0 3, Y 3 0]),
  (1, 1, 1, [X 0 0, X 4 2, Y 0 0, Y 2 4]),
  (1, 1, 1, [X 0 0, X 4 3, Y 0 0, Y 3 4]),
  (1, 1, 2, [X 0 0, X 4 2, Y 0 4, Y 2 0]),
  (1, 1, 2, [X 0 0, X 4 3, Y 0 4, Y 3 0]),
  (1, 1, 1, [X 0 1, X 2 2, Y 1 0, Y 2 2]),
  (1, 1, 1, [X 0 1, X 2 3, Y 1 0, Y 3 2]),
  (1, 1, 2, [X 0 1, X 2 2, Y 1 2, Y 2 0]),
  (1, 1, 2, [X 0 1, X 2 3, Y 1 2, Y 3 0]),
  (1, 1, 1, [X 0 1, X 3 2, Y 1 0, Y 2 3]),
  (1, 1, 1, [X 0 1, X 3 3, Y 1 0, Y 3 3]),
  (1, 1, 2, [X 0 1, X 3 2, Y 1 3, Y 2 0]),
  (1, 1, 2, [X 0 1, X 3 3, Y 1 3, Y 3 0]),
  (1, 1, 1, [X 0 1, X 4 2, Y 1 0, Y 2 4]),
  (1, 1, 1, [X 0 1, X 4 3, Y 1 0, Y 3 4]),
  (1, 1, 2, [X 0 1, X 4 2, Y 1 4, Y 2 0]),
  (1, 1, 2, [X 0 1, X 4 3, Y 1 4, Y 3 0]),
  (1, 2, 1, [X 2 2, X 3 3, Y 2 1, Y 3 3]),
  (1, 2, 1, [X 2 2, Y 2 1]),
  (1, 2, 1, [X 2 3, X 3 2, Y 2 3, Y 3 1]),
  (1, 2, 1, [X 2 3, Y 3 1]),
  (1, 2, 2, [X 2 2, X 3 3, Y 2 3, Y 3 1]),
  (1, 2, 2, [X 2 3, X 3 2, Y 2 1, Y 3 3]),
  (1, 2, 1, [X 2 2, X 4 3, Y 2 1, Y 3 4]),
  (1, 2, 1, [X 2 3, X 4 2, Y 2 4, Y 3 1]),
  (1, 2, 2, [X 2 2, X 4 3, Y 2 4, Y 3 1]),
  (1, 2, 2, [X 2 3, X 4 2, Y 2 1, Y 3 4]),
  (1, 2, 2, [X 0 0, X 2 2, Y 0 0, Y 2 1]),
  (1, 2, 2, [X 0 0, X 2 3, Y 0 0, Y 3 1]),
  (1, 2, 1, [X 0 0, X 2 2, Y 0 1, Y 2 0]),
  (1, 2, 1, [X 0 0, X 2 3, Y 0 1, Y 3 0]),
  (1, 2, 2, [X 0 1, X 2 2, Y 1 0, Y 2 1]),
  (1, 2, 2, [X 0 1, X 2 3, Y 1 0, Y 3 1]),
  (1, 2, 1, [X 0 1, X 2 2, Y 1 1, Y 2 0]),
  (1, 2, 1, [X 0 1, X 2 3, Y 1 1, Y 3 0]),
  (1, 3, 2, [X 2 2, X 3 3, Y 2 1, Y 3 2]),
  (1, 3, 2, [X 2 3, X 3 2, Y 2 2, Y 3 1]),
  (1, 3, 1, [X 2 2, X 3 3, Y 2 2, Y 3 1]),
  (1, 3, 1, [X 2 3, X 3 2, Y 2 1, Y 3 2]),
  (1, 3, 1, [X 3 2, Y 2 1]),
  (1, 3, 1, [X 3 3, Y 3 1]),
  (1, 3, 1, [X 3 2, X 4 3, Y 2 1, Y 3 4]),
  (1, 3, 1, [X 3 3, X 4 2, Y 2 4, Y 3 1]),
  (1, 3, 2, [X 3 2, X 4 3, Y 2 4, Y 3 1]),
  (1, 3, 2, [X 3 3, X 4 2, Y 2 1, Y 3 4]),
  (1, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 1]),
  (1, 3, 2, [X 0 0, X 3 3, Y 0 0, Y 3 1]),
  (1, 3, 1, [X 0 0, X 3 2, Y 0 1, Y 2 0]),
  (1, 3, 1, [X 0 0, X 3 3, Y 0 1, Y 3 0]),
  (1, 3, 2, [X 0 1, X 3 2, Y 1 0, Y 2 1]),
  (1, 3, 2, [X 0 1, X 3 3, Y 1 0, Y 3 1]),
  (1, 3, 1, [X 0 1, X 3 2, Y 1 1, Y 2 0]),
  (1, 3, 1, [X 0 1, X 3 3, Y 1 1, Y 3 0]),
  (1, 4, 2, [X 2 2, X 4 3, Y 2 1, Y 3 2]),
  (1, 4, 2, [X 2 3, X 4 2, Y 2 2, Y 3 1]),
  (1, 4, 1, [X 2 2, X 4 3, Y 2 2, Y 3 1]),
  (1, 4, 1, [X 2 3, X 4 2, Y 2 1, Y 3 2]),
  (1, 4, 1, [X 4 2, Y 2 1]),
  (1, 4, 1, [X 4 3, Y 3 1]),
  (1, 4, 2, [X 3 2, X 4 3, Y 2 1, Y 3 3]),
  (1, 4, 2, [X 3 3, X 4 2, Y 2 3, Y 3 1]),
  (1, 4, 1, [X 3 2, X 4 3, Y 2 3, Y 3 1]),
  (1, 4, 1, [X 3 3, X 4 2, Y 2 1, Y 3 3]),
  (1, 4, 2, [X 0 0, X 4 2, Y 0 0, Y 2 1]),
  (1, 4, 2, [X 0 0, X 4 3, Y 0 0, Y 3 1]),
  (1, 4, 1, [X 0 0, X 4 2, Y 0 1, Y 2 0]),
  (1, 4, 1, [X 0 0, X 4 3, Y 0 1, Y 3 0]),
  (1, 4, 2, [X 0 1, X 4 2, Y 1 0, Y 2 1]),
  (1, 4, 2, [X 0 1, X 4 3, Y 1 0, Y 3 1]),
  (1, 4, 1, [X 0 1, X 4 2, Y 1 1, Y 2 0]),
  (1, 4, 1, [X 0 1, X 4 3, Y 1 1, Y 3 0]),
  (2, 0, 2, [X 0 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 0, 2, [X 0 0, X 3 3, Y 0 2, Y 3 3]),
  (2, 0, 2, [X 0 0, Y 0 2]),
  (2, 0, 1, [X 0 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 0, 1, [X 0 0, X 3 3, Y 0 3, Y 3 2]),
  (2, 0, 2, [X 0 0, X 4 2, Y 0 2, Y 2 4]),
  (2, 0, 2, [X 0 0, X 4 3, Y 0 2, Y 3 4]),
  (2, 0, 1, [X 0 0, X 4 2, Y 0 4, Y 2 2]),
  (2, 0, 1, [X 0 0, X 4 3, Y 0 4, Y 3 2]),
  (2, 0, 2, [X 0 1, X 3 2, Y 1 2, Y 2 3]),
  (2, 0, 2, [X 0 1, X 3 3, Y 1 2, Y 3 3]),
  (2, 0, 2, [X 0 1, Y 1 2]),
  (2, 0, 1, [X 0 1, X 3 2, Y 1 3, Y 2 2]),
  (2, 0, 1, [X 0 1, X 3 3, Y 1 3, Y 3 2]),
  (2, 0, 2, [X 0 1, X 4 2, Y 1 2, Y 2 4]),
  (2, 0, 2, [X 0 1, X 4 3, Y 1 2, Y 3 4]),
  (2, 0, 1, [X 0 1, X 4 2, Y 1 4, Y 2 2]),
  (2, 0, 1, [X 0 1, X 4 3, Y 1 4, Y 3 2]),
  (2, 0, 2, [X 0 0, X 1 1, Y 0 1, Y 1 2]),
  (2, 0, 2, [X 0 1, X 1 0, Y 0 2, Y 1 1]),
  (2, 0, 1, [X 0 0, X 1 1, Y 0 2, Y 1 1]),
  (2, 0, 1, [X 0 1, X 1 0, Y 0 1, Y 1 2]),
  (2, 1, 2, [X 1 0, X 3 2, Y 0 2, Y 2 3]),
  (2, 1, 2, [X 1 0, X 3 3, Y 0 2, Y 3 3]),
  (2, 1, 2, [X 1 0, Y 0 2]),
  (2, 1, 1, [X 1 0, X 3 2, Y 0 3, Y 2 2]),
  (2, 1, 1, [X 1 0, X 3 3, Y 0 3, Y 3 2]),
  (2, 1, 2, [X 1 0, X 4 2, Y 0 2, Y 2 4]),
  (2, 1, 2, [X 1 0, X 4 3, Y 0 2, Y 3 4]),
  (2, 1, 1, [X 1 0, X 4 2, Y 0 4, Y 2 2]),
  (2, 1, 1, [X 1 0, X 4 3, Y 0 4, Y 3 2]),
  (2, 1, 2, [X 1 1, X 3 2, Y 1 2, Y 2 3]),
  (2, 1, 2, [X 1 1, X 3 3, Y 1 2, Y 3 3]),
  (2, 1, 2, [X 1 1, Y 1 2]),
  (2, 1, 1, [X 1 1, X 3 2, Y 1 3, Y 2 2]),
  (2, 1, 1, [X 1 1, X 3 3, Y 1 3, Y 3 2]),
  (2, 1, 2, [X 1 1, X 4 2, Y 1 2, Y 2 4]),
  (2, 1, 2, [X 1 1, X 4 3, Y 1 2, Y 3 4]),
  (2, 1, 1, [X 1 1, X 4 2, Y 1 4, Y 2 2]),
  (2, 1, 1, [X 1 1, X 4 3, Y 1 4, Y 3 2]),
  (2, 1, 1, [X 0 0, X 1 1, Y 0 0, Y 1 2]),
  (2, 1, 1, [X 0 1, X 1 0, Y 0 2, Y 1 0]),
  (2, 1, 2, [X 0 0, X 1 1, Y 0 2, Y 1 0]),
  (2, 1, 2, [X 0 1, X 1 0, Y 0 0, Y 1 2]),
  (2, 2, 2, [X 3 2, X 4 3, Y 2 3, Y 3 4]),
  (2, 2, 1, [X 3 2, Y 2 3]),
  (2, 2, 2, [X 3 3, X 4 2, Y 2 4, Y 3 3]),
  (2, 2, 1, [X 3 3, Y 3 3]),
  (2, 2, 1, [X 4 2, Y 2 4]),
  (2, 2, 1, [X 4 3, Y 3 4]),
  (2, 2, 2, []),
  (2, 2, 1, [X 3 2, X 4 3, Y 2 4, Y 3 3]),
  (2, 2, 1, [X 3 3, X 4 2, Y 2 3, Y 3 4]),
  (2, 2, 1, [X 0 0, X 3 2, Y 0 0, Y 2 3]),
  (2, 2, 1, [X 0 0, X 3 3, Y 0 0, Y 3 3]),
  (2, 2, 1, [X 0 0, Y 0 0]),
  (2, 2, 2, [X 0 0, X 3 2, Y 0 3, Y 2 0]),
  (2, 2, 2, [X 0 0, X 3 3, Y 0 3, Y 3 0]),
  (2, 2, 1, [X 0 0, X 4 2, Y 0 0, Y 2 4]),
  (2, 2, 1, [X 0 0, X 4 3, Y 0 0, Y 3 4]),
  (2, 2, 2, [X 0 0, X 4 2, Y 0 4, Y 2 0]),
  (2, 2, 2, [X 0 0, X 4 3, Y 0 4, Y 3 0]),
  (2, 2, 1, [X 1 0, X 3 2, Y 0 1, Y 2 3]),
  (2, 2, 1, [X 1 0, X 3 3, Y 0 1, Y 3 3]),
  (2, 2, 1, [X 1 0, Y 0 1]),
  (2, 2, 2, [X 1 0, X 3 2, Y 0 3, Y 2 1]),
  (2, 2, 2, [X 1 0, X 3 3, Y 0 3, Y 3 1]),
  (2, 2, 1, [X 1 0, X 4 2, Y 0 1, Y 2 4]),
  (2, 2, 1, [X 1 0, X 4 3, Y 0 1, Y 3 4]),
  (2, 2, 2, [X 1 0, X 4 2, Y 0 4, Y 2 1]),
  (2, 2, 2, [X 1 0, X 4 3, Y 0 4, Y 3 1]),
  (2, 2, 1, [X 0 1, X 3 2, Y 1 0, Y 2 3]),
  (2, 2, 1, [X 0 1, X 3 3, Y 1 0, Y 3 3]),
  (2, 2, 1, [X 0 1, Y 1 0]),
  (2, 2, 2, [X 0 1, X 3 2, Y 1 3, Y 2 0]),
  (2, 2, 2, [X 0 1, X 3 3, Y 1 3, Y 3 0]),
  (2, 2, 1, [X 0 1, X 4 2, Y 1 0, Y 2 4]),
  (2, 2, 1, [X 0 1, X 4 3, Y 1 0, Y 3 4]),
  (2, 2, 2, [X 0 1, X 4 2, Y 1 4, Y 2 0]),
  (2, 2, 2, [X 0 1, X 4 3, Y 1 4, Y 3 0]),
  (2, 2, 1, [X 1 1, X 3 2, Y 1 1, Y 2 3]),
  (2, 2, 1, [X 1 1, X 3 3, Y 1 1, Y 3 3]),
  (2, 2, 1, [X 1 1, Y 1 1]),
  (2, 2, 2, [X 1 1, X 3 2, Y 1 3, Y 2 1]),
  (2, 2, 2, [X 1 1, X 3 3, Y 1 3, Y 3 1]),
  (2, 2, 1, [X 1 1, X 4 2, Y 1 1, Y 2 4]),
  (2, 2, 1, [X 1 1, X 4 3, Y 1 1, Y 3 4]),
  (2, 2, 2, [X 1 1, X 4 2, Y 1 4, Y 2 1]),
  (2, 2, 2, [X 1 1, X 4 3, Y 1 4, Y 3 1]),
  (2, 2, 2, [X 0 0, X 1 1, Y 0 0, Y 1 1]),
  (2, 2, 2, [X 0 1, X 1 0, Y 0 1, Y 1 0]),
  (2, 2, 1, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (2, 2, 1, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (2, 3, 1, [X 3 2, X 4 3, Y 2 2, Y 3 4]),
  (2, 3, 2, [X 3 2, Y 2 2]),
  (2, 3, 1, [X 3 3, X 4 2, Y 2 4, Y 3 2]),
  (2, 3, 2, [X 3 3, Y 3 2]),
  (2, 3, 2, [X 3 2, X 4 3, Y 2 4, Y 3 2]),
  (2, 3, 2, [X 3 3, X 4 2, Y 2 2, Y 3 4]),
  (2, 3, 2, [X 0 0, X 3 2, Y 0 0, Y 2 2]),
  (2, 3, 2, [X 0 0, X 3 3, Y 0 0, Y 3 2]),
  (2, 3, 1, [X 0 0, X 3 2, Y 0 2, Y 2 0]),
  (2, 3, 1, [X 0 0, X 3 3, Y 0 2, Y 3 0]),
  (2, 3, 2, [X 1 0, X 3 2, Y 0 1, Y 2 2]),
  (2, 3, 2, [X 1 0, X 3 3, Y 0 1, Y 3 2]),
  (2, 3, 1, [X 1 0, X 3 2, Y 0 2, Y 2 1]),
  (2, 3, 1, [X 1 0, X 3 3, Y 0 2, Y 3 1]),
  (2, 3, 2, [X 0 1, X 3 2, Y 1 0, Y 2 2]),
  (2, 3, 2, [X 0 1, X 3 3, Y 1 0, Y 3 2]),
  (2, 3, 1, [X 0 1, X 3 2, Y 1 2, Y 2 0]),
  (2, 3, 1, [X 0 1, X 3 3, Y 1 2, Y 3 0]),
  (2, 3, 2, [X 1 1, X 3 2, Y 1 1, Y 2 2]),
  (2, 3, 2, [X 1 1, X 3 3, Y 1 1, Y 3 2]),
  (2, 3, 1, [X 1 1, X 3 2, Y 1 2, Y 2 1]),
  (2, 3, 1, [X 1 1, X 3 3, Y 1 2, Y 3 1]),
  (2, 4, 2, [X 3 2, X 4 3, Y 2 2, Y 3 3]),
  (2, 4, 2, [X 3 3, X 4 2, Y 2 3, Y 3 2]),
  (2, 4, 1, [X 3 2, X 4 3, Y 2 3, Y 3 2]),
  (2, 4, 1, [X 3 3, X 4 2, Y 2 2, Y 3 3]),
  (2, 4, 2, [X 4 2, Y 2 2]),
  (2, 4, 2, [X 4 3, Y 3 2]),
  (2, 4, 2, [X 0 0, X 4 2, Y 0 0, Y 2 2]),
  (2, 4, 2, [X 0 0, X 4 3, Y 0 0, Y 3 2]),
  (2, 4, 1, [X 0 0, X 4 2, Y 0 2, Y 2 0]),
  (2, 4, 1, [X 0 0, X 4 3, Y 0 2, Y 3 0]),
  (2, 4, 2, [X 1 0, X 4 2, Y 0 1, Y 2 2]),
  (2, 4, 2, [X 1 0, X 4 3, Y 0 1, Y 3 2]),
  (2, 4, 1, [X 1 0, X 4 2, Y 0 2, Y 2 1]),
  (2, 4, 1, [X 1 0, X 4 3, Y 0 2, Y 3 1]),
  (2, 4, 2, [X 0 1, X 4 2, Y 1 0, Y 2 2]),
  (2, 4, 2, [X 0 1, X 4 3, Y 1 0, Y 3 2]),
  (2, 4, 1, [X 0 1, X 4 2, Y 1 2, Y 2 0]),
  (2, 4, 1, [X 0 1, X 4 3, Y 1 2, Y 3 0]),
  (2, 4, 2, [X 1 1, X 4 2, Y 1 1, Y 2 2]),
  (2, 4, 2, [X 1 1, X 4 3, Y 1 1, Y 3 2]),
  (2, 4, 1, [X 1 1, X 4 2, Y 1 2, Y 2 1]),
  (2, 4, 1, [X 1 1, X 4 3, Y 1 2, Y 3 1]),
  (3, 0, 2, [X 0 0, X 4 2, Y 0 3, Y 2 4]),
  (3, 0, 2, [X 0 0, X 4 3, Y 0 3, Y 3 4]),
  (3, 0, 1, [X 0 0, Y 0 3]),
  (3, 0, 1, [X 0 0, X 4 2, Y 0 4, Y 2 3]),
  (3, 0, 1, [X 0 0, X 4 3, Y 0 4, Y 3 3]),
  (3, 0, 2, [X 0 1, X 4 2, Y 1 3, Y 2 4]),
  (3, 0, 2, [X 0 1, X 4 3, Y 1 3, Y 3 4]),
  (3, 0, 1, [X 0 1, Y 1 3]),
  (3, 0, 1, [X 0 1, X 4 2, Y 1 4, Y 2 3]),
  (3, 0, 1, [X 0 1, X 4 3, Y 1 4, Y 3 3]),
  (3, 0, 2, [X 0 0, X 1 1, Y 0 1, Y 1 3]),
  (3, 0, 2, [X 0 1, X 1 0, Y 0 3, Y 1 1]),
  (3, 0, 1, [X 0 0, X 1 1, Y 0 3, Y 1 1]),
  (3, 0, 1, [X 0 1, X 1 0, Y 0 1, Y 1 3]),
  (3, 0, 2, [X 0 0, X 2 1, Y 0 2, Y 1 3]),
  (3, 0, 2, [X 0 1, X 2 0, Y 0 3, Y 1 2]),
  (3, 0, 1, [X 0 0, X 2 1, Y 0 3, Y 1 2]),
  (3, 0, 1, [X 0 1, X 2 0, Y 0 2, Y 1 3]),
  (3, 1, 2, [X 1 0, X 4 2, Y 0 3, Y 2 4]),
  (3, 1, 2, [X 1 0, X 4 3, Y 0 3, Y 3 4]),
  (3, 1, 1, [X 1 0, Y 0 3]),
  (3, 1, 1, [X 1 0, X 4 2, Y 0 4, Y 2 3]),
  (3, 1, 1, [X 1 0, X 4 3, Y 0 4, Y 3 3]),
  (3, 1, 2, [X 1 1, X 4 2, Y 1 3, Y 2 4]),
  (3, 1, 2, [X 1 1, X 4 3, Y 1 3, Y 3 4]),
  (3, 1, 1, [X 1 1, Y 1 3]),
  (3, 1, 1, [X 1 1, X 4 2, Y 1 4, Y 2 3]),
  (3, 1, 1, [X 1 1, X 4 3, Y 1 4, Y 3 3]),
  (3, 1, 1, [X 0 0, X 1 1, Y 0 0, Y 1 3]),
  (3, 1, 1, [X 0 1, X 1 0, Y 0 3, Y 1 0]),
  (3, 1, 2, [X 0 0, X 1 1, Y 0 3, Y 1 0]),
  (3, 1, 2, [X 0 1, X 1 0, Y 0 0, Y 1 3]),
  (3, 1, 2, [X 1 0, X 2 1, Y 0 2, Y 1 3]),
  (3, 1, 2, [X 1 1, X 2 0, Y 0 3, Y 1 2]),
  (3, 1, 1, [X 1 0, X 2 1, Y 0 3, Y 1 2]),
  (3, 1, 1, [X 1 1, X 2 0, Y 0 2, Y 1 3]),
  (3, 2, 2, [X 2 0, X 4 2, Y 0 3, Y 2 4]),
  (3, 2, 2, [X 2 0, X 4 3, Y 0 3, Y 3 4]),
  (3, 2, 1, [X 2 0, Y 0 3]),
  (3, 2, 1, [X 2 0, X 4 2, Y 0 4, Y 2 3]),
  (3, 2, 1, [X 2 0, X 4 3, Y 0 4, Y 3 3]),
  (3, 2, 2, [X 2 1, X 4 2, Y 1 3, Y 2 4]),
  (3, 2, 2, [X 2 1, X 4 3, Y 1 3, Y 3 4]),
  (3, 2, 1, [X 2 1, Y 1 3]),
  (3, 2, 1, [X 2 1, X 4 2, Y 1 4, Y 2 3]),
  (3, 2, 1, [X 2 1, X 4 3, Y 1 4, Y 3 3]),
  (3, 2, 1, [X 0 0, X 2 1, Y 0 0, Y 1 3]),
  (3, 2, 1, [X 0 1, X 2 0, Y 0 3, Y 1 0]),
  (3, 2, 2, [X 0 0, X 2 1, Y 0 3, Y 1 0]),
  (3, 2, 2, [X 0 1, X 2 0, Y 0 0, Y 1 3]),
  (3, 2, 1, [X 1 0, X 2 1, Y 0 1, Y 1 3]),
  (3, 2, 1, [X 1 1, X 2 0, Y 0 3, Y 1 1]),
  (3, 2, 2, [X 1 0, X 2 1, Y 0 3, Y 1 1]),
  (3, 2, 2, [X 1 1, X 2 0, Y 0 1, Y 1 3]),
  (3, 3, 1, [X 0 0, X 4 2, Y 0 0, Y 2 4]),
  (3, 3, 1, [X 0 0, X 4 3, Y 0 0, Y 3 4]),
  (3, 3, 2, [X 0 0, Y 0 0]),
  (3, 3, 2, [X 0 0, X 4 2, Y 0 4, Y 2 0]),
  (3, 3, 2, [X 0 0, X 4 3, Y 0 4, Y 3 0]),
  (3, 3, 1, [X 1 0, X 4 2, Y 0 1, Y 2 4]),
  (3, 3, 1, [X 1 0, X 4 3, Y 0 1, Y 3 4]),
  (3, 3, 2, [X 1 0, Y 0 1]),
  (3, 3, 2, [X 1 0, X 4 2, Y 0 4, Y 2 1]),
  (3, 3, 2, [X 1 0, X 4 3, Y 0 4, Y 3 1]),
  (3, 3, 1, [X 2 0, X 4 2, Y 0 2, Y 2 4]),
  (3, 3, 1, [X 2 0, X 4 3, Y 0 2, Y 3 4]),
  (3, 3, 2, [X 2 0, Y 0 2]),
  (3, 3, 2, [X 2 0, X 4 2, Y 0 4, Y 2 2]),
  (3, 3, 2, [X 2 0, X 4 3, Y 0 4, Y 3 2]),
  (3, 3, 1, [X 0 1, X 4 2, Y 1 0, Y 2 4]),
  (3, 3, 1, [X 0 1, X 4 3, Y 1 0, Y 3 4]),
  (3, 3, 2, [X 0 1, Y 1 0]),
  (3, 3, 2, [X 0 1, X 4 2, Y 1 4, Y 2 0]),
  (3, 3, 2, [X 0 1, X 4 3, Y 1 4, Y 3 0]),
  (3, 3, 1, [X 1 1, X 4 2, Y 1 1, Y 2 4]),
  (3, 3, 1, [X 1 1, X 4 3, Y 1 1, Y 3 4]),
  (3, 3, 2, [X 1 1, Y 1 1]),
  (3, 3, 2, [X 1 1, X 4 2, Y 1 4, Y 2 1]),
  (3, 3, 2, [X 1 1, X 4 3, Y 1 4, Y 3 1]),
  (3, 3, 1, [X 2 1, X 4 2, Y 1 2, Y 2 4]),
  (3, 3, 1, [X 2 1, X 4 3, Y 1 2, Y 3 4]),
  (3, 3, 2, [X 2 1, Y 1 2]),
  (3, 3, 2, [X 2 1, X 4 2, Y 1 4, Y 2 2]),
  (3, 3, 2, [X 2 1, X 4 3, Y 1 4, Y 3 2]),
  (3, 3, 2, [X 0 0, X 1 1, Y 0 0, Y 1 1]),
  (3, 3, 2, [X 0 1, X 1 0, Y 0 1, Y 1 0]),
  (3, 3, 1, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (3, 3, 1, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (3, 3, 2, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
  (3, 3, 2, [X 0 1, X 2 0, Y 0 2, Y 1 0]),
  (3, 3, 1, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (3, 3, 1, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
  (3, 3, 2, [X 1 0, X 2 1, Y 0 1, Y 1 2]),
  (3, 3, 2, [X 1 1, X 2 0, Y 0 2, Y 1 1]),
  (3, 3, 1, [X 1 0, X 2 1, Y 0 2, Y 1 1]),
  (3, 3, 1, [X 1 1, X 2 0, Y 0 1, Y 1 2]),
  (3, 4, 2, [X 0 0, X 4 2, Y 0 0, Y 2 3]),
  (3, 4, 2, [X 0 0, X 4 3, Y 0 0, Y 3 3]),
  (3, 4, 1, [X 0 0, X 4 2, Y 0 3, Y 2 0]),
  (3, 4, 1, [X 0 0, X 4 3, Y 0 3, Y 3 0]),
  (3, 4, 2, [X 1 0, X 4 2, Y 0 1, Y 2 3]),
  (3, 4, 2, [X 1 0, X 4 3, Y 0 1, Y 3 3]),
  (3, 4, 1, [X 1 0, X 4 2, Y 0 3, Y 2 1]),
  (3, 4, 1, [X 1 0, X 4 3, Y 0 3, Y 3 1]),
  (3, 4, 2, [X 2 0, X 4 2, Y 0 2, Y 2 3]),
  (3, 4, 2, [X 2 0, X 4 3, Y 0 2, Y 3 3]),
  (3, 4, 1, [X 2 0, X 4 2, Y 0 3, Y 2 2]),
  (3, 4, 1, [X 2 0, X 4 3, Y 0 3, Y 3 2]),
  (3, 4, 2, [X 0 1, X 4 2, Y 1 0, Y 2 3]),
  (3, 4, 2, [X 0 1, X 4 3, Y 1 0, Y 3 3]),
  (3, 4, 1, [X 0 1, X 4 2, Y 1 3, Y 2 0]),
  (3, 4, 1, [X 0 1, X 4 3, Y 1 3, Y 3 0]),
  (3, 4, 2, [X 1 1, X 4 2, Y 1 1, Y 2 3]),
  (3, 4, 2, [X 1 1, X 4 3, Y 1 1, Y 3 3]),
  (3, 4, 1, [X 1 1, X 4 2, Y 1 3, Y 2 1]),
  (3, 4, 1, [X 1 1, X 4 3, Y 1 3, Y 3 1]),
  (3, 4, 2, [X 2 1, X 4 2, Y 1 2, Y 2 3]),
  (3, 4, 2, [X 2 1, X 4 3, Y 1 2, Y 3 3]),
  (3, 4, 1, [X 2 1, X 4 2, Y 1 3, Y 2 2]),
  (3, 4, 1, [X 2 1, X 4 3, Y 1 3, Y 3 2]),
  (4, 0, 2, [X 0 0, X 1 1, Y 0 1, Y 1 4]),
  (4, 0, 2, [X 0 1, X 1 0, Y 0 4, Y 1 1]),
  (4, 0, 1, [X 0 0, X 1 1, Y 0 4, Y 1 1]),
  (4, 0, 1, [X 0 1, X 1 0, Y 0 1, Y 1 4]),
  (4, 0, 2, [X 0 0, X 2 1, Y 0 2, Y 1 4]),
  (4, 0, 2, [X 0 1, X 2 0, Y 0 4, Y 1 2]),
  (4, 0, 1, [X 0 0, X 2 1, Y 0 4, Y 1 2]),
  (4, 0, 1, [X 0 1, X 2 0, Y 0 2, Y 1 4]),
  (4, 0, 2, [X 0 0, X 3 1, Y 0 3, Y 1 4]),
  (4, 0, 2, [X 0 1, X 3 0, Y 0 4, Y 1 3]),
  (4, 0, 1, [X 0 0, X 3 1, Y 0 4, Y 1 3]),
  (4, 0, 1, [X 0 1, X 3 0, Y 0 3, Y 1 4]),
  (4, 1, 1, [X 0 0, X 1 1, Y 0 0, Y 1 4]),
  (4, 1, 1, [X 0 1, X 1 0, Y 0 4, Y 1 0]),
  (4, 1, 2, [X 0 0, X 1 1, Y 0 4, Y 1 0]),
  (4, 1, 2, [X 0 1, X 1 0, Y 0 0, Y 1 4]),
  (4, 1, 2, [X 1 0, X 2 1, Y 0 2, Y 1 4]),
  (4, 1, 2, [X 1 1, X 2 0, Y 0 4, Y 1 2]),
  (4, 1, 1, [X 1 0, X 2 1, Y 0 4, Y 1 2]),
  (4, 1, 1, [X 1 1, X 2 0, Y 0 2, Y 1 4]),
  (4, 1, 2, [X 1 0, X 3 1, Y 0 3, Y 1 4]),
  (4, 1, 2, [X 1 1, X 3 0, Y 0 4, Y 1 3]),
  (4, 1, 1, [X 1 0, X 3 1, Y 0 4, Y 1 3]),
  (4, 1, 1, [X 1 1, X 3 0, Y 0 3, Y 1 4]),
  (4, 2, 1, [X 0 0, X 2 1, Y 0 0, Y 1 4]),
  (4, 2, 1, [X 0 1, X 2 0, Y 0 4, Y 1 0]),
  (4, 2, 2, [X 0 0, X 2 1, Y 0 4, Y 1 0]),
  (4, 2, 2, [X 0 1, X 2 0, Y 0 0, Y 1 4]),
  (4, 2, 1, [X 1 0, X 2 1, Y 0 1, Y 1 4]),
  (4, 2, 1, [X 1 1, X 2 0, Y 0 4, Y 1 1]),
  (4, 2, 2, [X 1 0, X 2 1, Y 0 4, Y 1 1]),
  (4, 2, 2, [X 1 1, X 2 0, Y 0 1, Y 1 4]),
  (4, 2, 2, [X 2 0, X 3 1, Y 0 3, Y 1 4]),
  (4, 2, 2, [X 2 1, X 3 0, Y 0 4, Y 1 3]),
  (4, 2, 1, [X 2 0, X 3 1, Y 0 4, Y 1 3]),
  (4, 2, 1, [X 2 1, X 3 0, Y 0 3, Y 1 4]),
  (4, 3, 1, [X 0 0, X 3 1, Y 0 0, Y 1 4]),
  (4, 3, 1, [X 0 1, X 3 0, Y 0 4, Y 1 0]),
  (4, 3, 2, [X 0 0, X 3 1, Y 0 4, Y 1 0]),
  (4, 3, 2, [X 0 1, X 3 0, Y 0 0, Y 1 4]),
  (4, 3, 1, [X 1 0, X 3 1, Y 0 1, Y 1 4]),
  (4, 3, 1, [X 1 1, X 3 0, Y 0 4, Y 1 1]),
  (4, 3, 2, [X 1 0, X 3 1, Y 0 4, Y 1 1]),
  (4, 3, 2, [X 1 1, X 3 0, Y 0 1, Y 1 4]),
  (4, 3, 1, [X 2 0, X 3 1, Y 0 2, Y 1 4]),
  (4, 3, 1, [X 2 1, X 3 0, Y 0 4, Y 1 2]),
  (4, 3, 2, [X 2 0, X 3 1, Y 0 4, Y 1 2]),
  (4, 3, 2, [X 2 1, X 3 0, Y 0 2, Y 1 4]),
  (4, 4, 2, [X 0 0, X 1 1, Y 0 0, Y 1 1]),
  (4, 4, 2, [X 0 1, X 1 0, Y 0 1, Y 1 0]),
  (4, 4, 1, [X 0 0, X 1 1, Y 0 1, Y 1 0]),
  (4, 4, 1, [X 0 1, X 1 0, Y 0 0, Y 1 1]),
  (4, 4, 2, [X 0 0, X 2 1, Y 0 0, Y 1 2]),
  (4, 4, 2, [X 0 1, X 2 0, Y 0 2, Y 1 0]),
  (4, 4, 1, [X 0 0, X 2 1, Y 0 2, Y 1 0]),
  (4, 4, 1, [X 0 1, X 2 0, Y 0 0, Y 1 2]),
  (4, 4, 2, [X 0 0, X 3 1, Y 0 0, Y 1 3]),
  (4, 4, 2, [X 0 1, X 3 0, Y 0 3, Y 1 0]),
  (4, 4, 1, [X 0 0, X 3 1, Y 0 3, Y 1 0]),
  (4, 4, 1, [X 0 1, X 3 0, Y 0 0, Y 1 3]),
  (4, 4, 2, [X 1 0, X 2 1, Y 0 1, Y 1 2]),
  (4, 4, 2, [X 1 1, X 2 0, Y 0 2, Y 1 1]),
  (4, 4, 1, [X 1 0, X 2 1, Y 0 2, Y 1 1]),
  (4, 4, 1, [X 1 1, X 2 0, Y 0 1, Y 1 2]),
  (4, 4, 2, [X 1 0, X 3 1, Y 0 1, Y 1 3]),
  (4, 4, 2, [X 1 1, X 3 0, Y 0 3, Y 1 1]),
  (4, 4, 1, [X 1 0, X 3 1, Y 0 3, Y 1 1]),
  (4, 4, 1, [X 1 1, X 3 0, Y 0 1, Y 1 3]),
  (4, 4, 2, [X 2 0, X 3 1, Y 0 2, Y 1 3]),
  (4, 4, 2, [X 2 1, X 3 0, Y 0 3, Y 1 2]),
  (4, 4, 1, [X 2 0, X 3 1, Y 0 3, Y 1 2]),
  (4, 4, 1, [X 2 1, X 3 0, Y 0 2, Y 1 3])]

def fsP3n4 : List (Poly (Fin 3)) := eqns (red 3 (-1)) 4 5
def gsP3n4 : List (Poly (Fin 3)) := mults (red 3) 4 5 gP3n4

set_option maxHeartbeats 0 in
open N4 in
theorem chute_F3_n4_degre6 : Certificat (nvars 4 5) 6 fsP3n4 gsP3n4 :=
  certificat_de hz3 ha3 hc3 _ 6 2 fsP3n4 gsP3n4 (by decide)
    ⟨0, by decide, mono (nvars 4 5) [X 0 0, X 1 2, X 2 3, Y 0 0, Y 2 1, Y 3 2], by decide, by decide⟩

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
#print axioms Cyc98.chute_F2_n2_degre4
#print axioms Cyc98.chute_F3_n3_degre6
#print axioms Cyc98.chute_F3_n4_degre6
