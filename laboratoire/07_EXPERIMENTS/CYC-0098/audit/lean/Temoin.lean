/-
CYC-0098 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Fichier 4 sur 4 : le témoin multilinéaire du théorème 1.2 pour n = 2, sur ℤ (donc sur ℚ).

`Lw n N` est n!·L, où L est le témoin du théorème 1.2 : sur un monôme admissible de support S,
s = |S|, n!·L vaut (n − s)!·Π_{k∈S} δ(a_k, b_k) ; il vaut 0 ailleurs. Ses valeurs sont entières.
`verifTemoin 2 3 3 k` contrôle (une équation par théorème, k < 9), pour chacun des 455 monômes μ de degré ≤ 3 en les 12 variables et
pour chacune des 9 équations, que n!·L(μ f_{i,j}) = 0. `monos_complet` prouve que la liste
contient tous ces monômes.

`pas_de_combinaison` en tire, pour tout témoin de ce type : aucune famille g_{i,j} ∈ ℤ[x, y],
de degré ≤ d, ne donne Σ g_{i,j} f_{i,j} = d₀ avec d₀ ≠ 0. La preuve passe par
`Lext_coeff` : le prolongement linéaire ne dépend que des coefficients.

`minorant_Q_n2` est le cas n = 2, d = 3 : c'est D_ℚ(2) ≥ 6 sous forme entière (un certificat
rationnel de degré ≤ 5, multiplié par un dénominateur commun d₀, en donnerait un).
NON prouvé ici : le théorème 1.2 pour n ≥ 3 ; la réduction modulo p > n (D_p(2) ≥ 6) ; le lien
deg(g f) = deg g + 2, admis pour lire « deg g ≤ 3 » comme « deg(g f) ≤ 5 ».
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

/-! ## Le témoin multilinéaire du théorème 1.2, multiplié par n! (valeurs entières) -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Exposants des variables x_{0,k}, …, x_{N−1,k} dans le monôme m. -/
def colx (n N : Nat) (m : Mono) (k : Nat) : List Nat := (List.range N).map (fun i => m.getD (vx n i k) 0)
/-- Exposants des variables y_{k,0}, …, y_{k,N−1} dans le monôme m. -/
def rowy (n N : Nat) (m : Mono) (k : Nat) : List Nat := (List.range N).map (fun j => m.getD (vy n N k j) 0)

/-- État du terme k, lu sur les exposants (e_i) des x_{i,k} et (f_j) des y_{k,j} :
0 si le monôme ne contient aucune de ces variables ; 1 s'il contient exactement x_{a,k} et
y_{k,a}, chacune à l'exposant 1, avec le même a ; 2 sinon. -/
def etat : List Nat → List Nat → Nat
  | [], [] => 0
  | a :: as, b :: bs =>
    if a == 0 && b == 0 then etat as bs
    else if a == 1 && b == 1 && as.all (· == 0) && bs.all (· == 0) then 1 else 2
  | _, _ => 2

/-- Nombre de termes utilisés (états 1), ou rien si un état vaut 2. -/
def compte : List Nat → Option Nat
  | [] => some 0
  | e :: es => if e == 0 then compte es else if e == 1 then (compte es).map (· + 1) else none

/-- n!·L(m). Le monôme m est admissible si, pour chaque terme k, il contient soit aucune
variable x_{·,k} ni y_{k,·}, soit exactement une x_{a_k,k} et une y_{k,b_k}. Alors
n!·L(m) = (n − s)!·Π_{k∈S} δ(a_k, b_k), s = |S| ; sinon 0. Le produit des δ vaut 1 si tous les
termes utilisés sont diagonaux (a_k = b_k), 0 sinon : n!·L(m) est donc (n − s)! si chaque terme
est dans l'état 0 ou 1, et 0 dès qu'un terme est dans l'état 2. -/
def Lw (n N : Nat) (m : Mono) : Int :=
  match compte ((List.range n).map (fun k => etat (colx n N m k) (rowy n N m k))) with
  | some s => (fact (n - s) : Int)
  | none => 0

/-- Prolongement linéaire d'une fonction des monômes à une somme formelle de termes. -/
def Lext (φ : Mono → Int) (p : Poly Int) : Int := (p.map (fun t => t.1 * φ t.2)).foldr (· + ·) 0

/-- Tous les vecteurs d'exposants de longueur v et de degré ≤ d. -/
def monos : Nat → Nat → List Mono
  | 0, _ => [[]]
  | v + 1, d => (List.range (d + 1)).flatMap (fun e => (monos v (d - e)).map (fun r => e :: r))

theorem monos_complet : ∀ (v d : Nat) (m : Mono), m.length = v → deg m ≤ d → m ∈ monos v d
  | 0, d, [], _, _ => by simp [monos]
  | v + 1, d, e :: r, hl, hd => by
    simp only [deg, List.foldr] at hd
    have hr : r ∈ monos v (d - e) := monos_complet v (d - e) r (by simpa using hl)
      (by simp only [deg]; omega)
    simp only [monos, List.mem_flatMap, List.mem_range, List.mem_map]
    exact ⟨e, by omega, r, hr, rfl⟩

/-! ### Outils : le prolongement linéaire ne dépend que des coefficients -/

theorem Lext_app (φ : Mono → Int) (p q : Poly Int) : Lext φ (p ++ q) = Lext φ p + Lext φ q := by
  induction p with
  | nil => simp [Lext]
  | cons t p ih => simp only [Lext, List.cons_append, List.map_cons, List.foldr_cons] at ih ⊢; rw [ih]; omega

/-- Suppression des répétitions. -/
def ded : List Mono → List Mono
  | [] => []
  | a :: l => if a ∈ ded l then ded l else a :: ded l

theorem mem_ded : ∀ (l : List Mono) (a : Mono), a ∈ ded l ↔ a ∈ l
  | [], a => by simp [ded]
  | b :: l, a => by
    have ih := mem_ded l
    simp only [ded]
    by_cases h : b ∈ ded l
    · simp only [h, if_true, ih, List.mem_cons]
      constructor
      · intro h'; exact Or.inr h'
      · rintro (rfl | h'); exact (ih _).mp h; exact h'
    · simp only [h, if_false, List.mem_cons, ih]

/-- Σ_{m ∈ K} c(m)·φ(m), sur une liste K. -/
def sK (K : List Mono) (f : Mono → Int) : Int := (K.map f).foldr (· + ·) 0

theorem sK_add (K : List Mono) (f g : Mono → Int) : sK K (fun m => f m + g m) = sK K f + sK K g := by
  induction K with
  | nil => rfl
  | cons a K ih => simp only [sK, List.map_cons, List.foldr_cons] at ih ⊢; rw [ih]; omega

theorem sK_zero (K : List Mono) : sK K (fun _ => 0) = 0 := by
  induction K with
  | nil => rfl
  | cons a K ih => simp only [sK, List.map_cons, List.foldr_cons] at ih ⊢; rw [ih]; rfl

theorem sK_nul (K : List Mono) (f : Mono → Int) (h : ∀ m ∈ K, f m = 0) : sK K f = 0 := by
  induction K with
  | nil => rfl
  | cons a K ih =>
    simp only [sK, List.map_cons, List.foldr_cons] at ih ⊢
    rw [h a (by simp), ih (fun m hm => h m (by simp [hm]))]; rfl

/-- Dans une liste sans répétition qui contient m₀, Σ_m [m₀ = m]·c·φ(m) = c·φ(m₀). -/
theorem sK_un (c : Int) (φ : Mono → Int) : ∀ (K : List Mono) (m0 : Mono), K.Nodup → m0 ∈ K →
    sK K (fun m => (if m0 = m then c else 0) * φ m) = c * φ m0
  | [], _, _, h => by simp at h
  | a :: K, m0, hn, hm => by
    simp only [sK, List.map_cons, List.foldr_cons]
    have hn' := List.nodup_cons.mp hn
    by_cases he : m0 = a
    · subst he
      have : sK K (fun m => (if m0 = m then c else 0) * φ m) = 0 :=
        sK_nul K _ (fun m hmK => by
          have : ¬ m0 = m := fun e => hn'.1 (e ▸ hmK)
          simp [this])
      simp only [sK] at this
      simp only [if_true, this]; omega
    · have hm' : m0 ∈ K := by
        rcases List.mem_cons.mp hm with h | h
        · exact absurd h he
        · exact h
      have := sK_un c φ K m0 hn'.2 hm'
      simp only [sK] at this
      simp only [he, if_false, this]; omega

theorem nodup_ded : ∀ l : List Mono, (ded l).Nodup
  | [] => List.nodup_nil
  | a :: l => by
    simp only [ded]
    by_cases h : a ∈ ded l
    · simp only [h, if_true]; exact nodup_ded l
    · simp only [h, if_false]; exact List.nodup_cons.mpr ⟨h, nodup_ded l⟩

/-- Le prolongement linéaire se calcule par les coefficients, sur toute liste K sans
répétition qui contient les monômes de p. -/
theorem Lext_coeff (φ : Mono → Int) (K : List Mono) (hK : K.Nodup) : ∀ p : Poly Int,
    (∀ t ∈ p, t.2 ∈ K) → Lext φ p = sK K (fun m => coeff p m * φ m)
  | [], _ => by
    simp only [Lext, List.map_nil, List.foldr_nil, coeff]
    rw [show (fun m : Mono => (0 : Int) * φ m) = (fun _ => 0) from funext (fun m => Int.zero_mul _),
      sK_zero]
  | (c, m0) :: p, h => by
    have ih := Lext_coeff φ K hK p (fun t ht => h t (by simp [ht]))
    simp only [Lext, List.map_cons, List.foldr_cons] at ih ⊢
    rw [ih]
    simp only [coeff]
    rw [show (fun m => ((if m0 = m then c else 0) + coeff p m) * φ m) =
        (fun m => (if m0 = m then c else 0) * φ m + coeff p m * φ m) from
        funext (fun m => Int.add_mul _ _ _), sK_add, sK_un c φ K m0 hK (h (c, m0) (by simp))]

theorem Lext_pmul (φ : Mono → Int) (g f : Poly Int) :
    Lext φ (pmul g f) = Lext (fun μ => Lext φ (pmul [(1, μ)] f)) g := by
  induction g with
  | nil => rfl
  | cons t g ih =>
    obtain ⟨c, μ⟩ := t
    have e : pmul ((c, μ) :: g) f = f.map (fun u => (c * u.1, mmul μ u.2)) ++ pmul g f := by
      simp [pmul]
    rw [e, Lext_app, ih]
    simp only [Lext, List.map_cons, List.foldr_cons]
    congr 1
    simp only [pmul, List.flatMap_cons, List.flatMap_nil, List.append_nil, List.map_map]
    clear ih e
    induction f with
    | nil => simp
    | cons u f ihf =>
      simp only [List.map_cons, List.foldr_cons, Function.comp, ihf, Int.one_mul, Int.mul_add]
      rw [Int.mul_assoc]

def sumI (l : List Int) : Int := l.foldr (· + ·) 0

theorem Lext_somme (φ : Mono → Int) : ∀ gs fs : List (Poly Int),
    Lext φ (somme gs fs) = sumI (List.zipWith (fun g f => Lext φ (pmul g f)) gs fs)
  | [], _ => rfl
  | _ :: _, [] => rfl
  | g :: gs, f :: fs => by
    have := Lext_somme φ gs fs
    simp only [somme, List.zipWith_cons_cons, List.flatten_cons] at this ⊢
    rw [Lext_app, this]; rfl

end Cyc98

namespace Cyc98

theorem eqns_length (moins1 : Int) (n N : Nat) : (eqns moins1 n N).length = N * N := by
  have : ∀ l : List Nat, (l.flatMap (fun i => (List.range N).map (fun j => eqn moins1 n N i j))).length
      = l.length * N := by
    intro l
    induction l with
    | nil => simp
    | cons a l ih => simp only [List.flatMap_cons, List.length_append, List.length_map,
        List.length_range, ih, List.length_cons, Nat.succ_mul]; omega
  simp only [eqns]; rw [this, List.length_range]

theorem sumI_zip_nul (F : Poly Int → Poly Int → Int) : ∀ gs fs : List (Poly Int),
    (∀ k, k < fs.length → F (gs.getD k []) (fs.getD k []) = 0) → sumI (List.zipWith F gs fs) = 0
  | [], _, _ => rfl
  | _ :: _, [], _ => rfl
  | g :: gs, f :: fs, h => by
    simp only [List.zipWith_cons_cons, sumI, List.foldr_cons] at *
    have h0 := h 0 (by simp)
    have := sumI_zip_nul F gs fs (fun k hk => by
      have := h (k + 1) (by simp; omega); simpa using this)
    simp only [sumI] at this
    simp only [List.getD_cons_zero] at h0
    rw [h0, this]; rfl

/-- Le contrôle fini du témoin pour l'équation numéro k (dans l'ordre de `eqns`) : pour tout
monôme μ de degré ≤ d en les 2nN variables, n!·L(μ f_k) = 0. -/
def verifTemoin (n N d k : Nat) : Bool :=
  (monos (nvars n N) d).all (fun μ =>
    Lext (Lw n N) (pmul [(1, μ)] ((eqns (-1 : Int) n N).getD k [])) == 0)

/-- Un témoin entier au degré d rend impossible toute combinaison Σ g_{i,j} f_{i,j} égale à une
constante d₀ ≠ 0 avec deg g_{i,j} ≤ d, dès que n!·L(1) ≠ 0. -/
theorem pas_de_combinaison (n N d : Nat) (hv : ∀ k, k < N * N → verifTemoin n N d k = true)
    (h1 : Lw n N (un (nvars n N)) ≠ 0)
    (d0 : Int) (hd0 : d0 ≠ 0) (gs : List (Poly Int))
    (hlen : ∀ k t, t ∈ gs.getD k [] → t.2.length = nvars n N)
    (hdeg : ∀ k m, coeff (gs.getD k []) m ≠ 0 → deg m ≤ d)
    (hsum : ∀ m, coeff (somme gs (eqns (-1 : Int) n N)) m = if m = un (nvars n N) then d0 else 0) :
    False := by
  let fs := eqns (-1 : Int) n N
  let φ := Lw n N
  simp only [verifTemoin, List.all_eq_true, beq_iff_eq] at hv
  -- (A) le prolongement de n!·L à Σ g f vaut d₀ · n!·L(1)
  let P := somme gs fs
  let K := ded (un (nvars n N) :: P.map Prod.snd)
  have hA : Lext φ P = d0 * φ (un (nvars n N)) := by
    rw [Lext_coeff φ K (nodup_ded _) P (fun t ht => (mem_ded _ _).mpr
      (List.mem_cons_of_mem _ (List.mem_map.mpr ⟨t, ht, rfl⟩)))]
    rw [show (fun m => coeff P m * φ m) =
        (fun m => (if un (nvars n N) = m then d0 else 0) * φ m) from funext (fun m => by
          rw [hsum m]; by_cases hm : m = un (nvars n N)
          · subst hm; simp
          · have : ¬ un (nvars n N) = m := fun e => hm e.symm
            simp [hm, this])]
    exact sK_un d0 φ K _ (nodup_ded _) ((mem_ded _ _).mpr (List.mem_cons_self))
  -- (B) il vaut aussi 0, terme à terme
  have hB : Lext φ P = 0 := by
    show Lext φ (somme gs fs) = 0
    rw [Lext_somme]
    apply sumI_zip_nul
    intro k hk
    rw [Lext_pmul]
    let g := gs.getD k []
    let Kg := ded (g.map Prod.snd)
    rw [Lext_coeff _ Kg (nodup_ded _) g (fun t ht => (mem_ded _ _).mpr (List.mem_map.mpr ⟨t, ht, rfl⟩))]
    apply sK_nul
    intro μ hμ
    by_cases hc : coeff g μ = 0
    · rw [hc, Int.zero_mul]
    · have hμg : ∃ t ∈ g, t.2 = μ := support Int.zero_add g μ hc
      obtain ⟨t, ht, rfl⟩ := hμg
      have hm : t.2 ∈ monos (nvars n N) d :=
        monos_complet _ _ _ (hlen k t ht) (hdeg k t.2 hc)
      have hkN : k < N * N := by
        have : fs.length = N * N := eqns_length _ n N
        omega
      rw [hv k hkN t.2 hm, Int.mul_zero]
  have : d0 * φ (un (nvars n N)) = 0 := hA.symm.trans hB
  rcases Int.mul_eq_zero.mp this with h | h
  · exact hd0 h
  · exact h1 h

/-! ### Le contrôle fini pour n = 2 (N = 3, 12 variables), monômes de degré ≤ 3 = 2n − 1,
une équation par théorème -/

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq0 : verifTemoin 2 3 3 0 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq1 : verifTemoin 2 3 3 1 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq2 : verifTemoin 2 3 3 2 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq3 : verifTemoin 2 3 3 3 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq4 : verifTemoin 2 3 3 4 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq5 : verifTemoin 2 3 3 5 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq6 : verifTemoin 2 3 3 6 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq7 : verifTemoin 2 3 3 7 = true := by decide

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem temoin_n2_eq8 : verifTemoin 2 3 3 8 = true := by decide

theorem temoin_n2 : ∀ k, k < 3 * 3 → verifTemoin 2 3 3 k = true
  | 0, _ => temoin_n2_eq0
  | 1, _ => temoin_n2_eq1
  | 2, _ => temoin_n2_eq2
  | 3, _ => temoin_n2_eq3
  | 4, _ => temoin_n2_eq4
  | 5, _ => temoin_n2_eq5
  | 6, _ => temoin_n2_eq6
  | 7, _ => temoin_n2_eq7
  | 8, _ => temoin_n2_eq8
  | _ + 9, h => absurd h (by omega)

/-- 2!·L(1) = 2. -/
theorem temoin_n2_un : Lw 2 3 (un (nvars 2 3)) = 2 := by decide

/-- D_ℚ(2) ≥ 6, sous forme entière : aucune famille g_{i,j} ∈ ℤ[x, y] de degré ≤ 3
ne donne Σ g_{i,j} f_{i,j} = d₀ avec d₀ ≠ 0. -/
theorem minorant_Q_n2 (d0 : Int) (hd0 : d0 ≠ 0) (gs : List (Poly Int))
    (hlen : ∀ k t, t ∈ gs.getD k [] → t.2.length = nvars 2 3)
    (hdeg : ∀ k m, coeff (gs.getD k []) m ≠ 0 → deg m ≤ 3)
    (hsum : ∀ m, coeff (somme gs (eqns (-1 : Int) 2 3)) m = if m = un (nvars 2 3) then d0 else 0) :
    False :=
  pas_de_combinaison 2 3 3 temoin_n2 (by rw [temoin_n2_un]; decide) d0 hd0 gs hlen hdeg hsum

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
#print axioms Cyc98.monos_complet
#print axioms Cyc98.Lext_app
#print axioms Cyc98.mem_ded
#print axioms Cyc98.sK_add
#print axioms Cyc98.sK_zero
#print axioms Cyc98.sK_nul
#print axioms Cyc98.sK_un
#print axioms Cyc98.nodup_ded
#print axioms Cyc98.Lext_coeff
#print axioms Cyc98.Lext_pmul
#print axioms Cyc98.Lext_somme
#print axioms Cyc98.eqns_length
#print axioms Cyc98.sumI_zip_nul
#print axioms Cyc98.pas_de_combinaison
#print axioms Cyc98.temoin_n2_eq0
#print axioms Cyc98.temoin_n2_eq1
#print axioms Cyc98.temoin_n2_eq2
#print axioms Cyc98.temoin_n2_eq3
#print axioms Cyc98.temoin_n2_eq4
#print axioms Cyc98.temoin_n2_eq5
#print axioms Cyc98.temoin_n2_eq6
#print axioms Cyc98.temoin_n2_eq7
#print axioms Cyc98.temoin_n2_eq8
#print axioms Cyc98.temoin_n2
#print axioms Cyc98.temoin_n2_un
#print axioms Cyc98.minorant_Q_n2
