/-
CYC-0087 · Formalisation du majorant d_NS^{F₂}(G_{k,r}) ≤ 3.

Bibliothèque standard seule (préambule `Init`, aucune importation).

Plan de la preuve (rapport C, §2 à §5, orientation « montante » de la cible) :
* `InI3 n r f` : f est, en tout point entier, la somme d'une liste de termes valides
  « coefficient × monôme × axiome » de degré ≤ 3 ; stable par somme, opposé, différence,
  sommes finies, et par égalité point par point.
* `E1` (arête) : t(u→v) + t(v→u) − 1 ∈ I₃ ; `E2` (2-chemin u–v–w) :
  t(u→v) + t(v→w) − Ψ(u,w) ∈ I₃, où Ψ ne dépend que des extrémités.
* `deform` : deux marches fermées de longueur 2n qui ne diffèrent qu'aux positions
  d'une parité p ont des T qui diffèrent d'un élément de I₃.
* Chaîne 2C₀ = W₀ → W₁ → … → W_r → Z (étoile autour de z), puis T(Z) − n ∈ I₃ par E1.
Ici t(u→w) = Σ_a x_{u,a}·x_{w,a+1} (pas montant), comme dans la cible.
-/

namespace Cyc87

/-- Un terme : (coefficient, monôme, (étiquette, u, v, a, b)), comme dans la cible. -/
abbrev Terme := Int × List (Nat × Fin 3) × (Nat × Nat × Nat × Fin 3 × Fin 3)

/-- Valeur d'un terme en x : le corps de la fonction de la cible, mot pour mot. -/
def ev (x : Nat → Fin 3 → Int) (t : Terme) : Int :=
  t.1 * (t.2.1.foldl (fun acc y => acc * x y.1 y.2) 1) *
    (if t.2.2.1 = 0 then x t.2.2.2.1 0 + x t.2.2.2.1 1 + x t.2.2.2.1 2 - 1
     else if t.2.2.1 = 1 then x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.2.1 t.2.2.2.2.2.1
     else if t.2.2.1 = 2 then x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.1 t.2.2.2.2.2.2
     else x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.1 t.2.2.2.2.2.1 - x t.2.2.2.1 t.2.2.2.2.2.1)

def sumL (x : Nat → Fin 3 → Int) (L : List Terme) : Int := (L.map (ev x)).foldl (· + ·) 0

/-- Adjacence codée de la cible, avec n à la place de 2k + 1. -/
def Adj (n r u v : Nat) : Prop :=
  (u < (r + 1) * n ∧ v < (r + 1) * n ∧
      (v % n = (u % n + 1) % n ∨ u % n = (v % n + 1) % n) ∧
      ((u / n = 0 ∧ v / n = 0) ∨ u / n + 1 = v / n ∨ v / n + 1 = u / n)) ∨
  (u = (r + 1) * n ∧ v < (r + 1) * n ∧ v / n = r) ∨
  (v = (r + 1) * n ∧ u < (r + 1) * n ∧ u / n = r)

/-- Validité d'un terme : la condition de la cible, avec n à la place de 2k + 1. -/
def Valid (n r : Nat) (t : Terme) : Prop :=
  t.2.2.1 ≤ 3 ∧
  t.2.1.length + (if t.2.2.1 = 0 then 1 else 2) ≤ 3 ∧
  t.2.2.2.1 < (r + 1) * n + 1 ∧
  (t.2.2.1 = 1 → t.2.2.2.2.1 < (r + 1) * n + 1 ∧ Adj n r t.2.2.2.1 t.2.2.2.2.1) ∧
  (t.2.2.1 = 2 → t.2.2.2.2.2.1 ≠ t.2.2.2.2.2.2)

def Edge (n r u v : Nat) : Prop := u < (r + 1) * n + 1 ∧ v < (r + 1) * n + 1 ∧ Adj n r u v

/-- f appartient à I₃ (au sens « égalité en tout point de ℤ^m »). -/
def InI3 (n r : Nat) (f : (Nat → Fin 3 → Int) → Int) : Prop :=
  ∃ L : List Terme, (∀ t ∈ L, Valid n r t) ∧ ∀ x, sumL x L = f x

/-! ### Sommes de listes -/

theorem foldl_add_init (l : List Int) (a : Int) :
    l.foldl (· + ·) a = a + l.foldl (· + ·) 0 := by
  induction l generalizing a with
  | nil => simp
  | cons b l ih =>
    simp only [List.foldl]
    rw [ih (a + b), ih (0 + b)]
    omega

theorem sumL_nil (x : Nat → Fin 3 → Int) : sumL x [] = 0 := rfl

theorem sumL_cons (x : Nat → Fin 3 → Int) (t : Terme) (L : List Terme) :
    sumL x (t :: L) = ev x t + sumL x L := by
  unfold sumL
  simp only [List.map, List.foldl]
  rw [foldl_add_init _ (0 + ev x t)]
  omega

theorem sumL_append (x : Nat → Fin 3 → Int) (L1 L2 : List Terme) :
    sumL x (L1 ++ L2) = sumL x L1 + sumL x L2 := by
  induction L1 with
  | nil => rw [List.nil_append, sumL_nil]; omega
  | cons t L ih => rw [List.cons_append, sumL_cons, sumL_cons, ih]; omega

def negT (t : Terme) : Terme := (-t.1, t.2)

theorem ev_negT (x : Nat → Fin 3 → Int) (t : Terme) : ev x (negT t) = - ev x t := by
  simp only [ev, negT, Int.neg_mul]

theorem sumL_neg (x : Nat → Fin 3 → Int) (L : List Terme) :
    sumL x (L.map negT) = - sumL x L := by
  induction L with
  | nil => rw [List.map_nil, sumL_nil]; omega
  | cons t L ih => rw [List.map_cons, sumL_cons, sumL_cons, ih, ev_negT]; omega

/-! ### Clôtures de I₃ -/

theorem InI3.congr {n r : Nat} {f g : (Nat → Fin 3 → Int) → Int} (h : InI3 n r f)
    (e : ∀ x, f x = g x) : InI3 n r g := by
  obtain ⟨L, hv, he⟩ := h
  exact ⟨L, hv, fun x => (he x).trans (e x)⟩

theorem InI3.zero (n r : Nat) : InI3 n r (fun _ => 0) :=
  ⟨[], fun t ht => by simp at ht, fun _ => rfl⟩

theorem InI3.add {n r : Nat} {f g : (Nat → Fin 3 → Int) → Int} (hf : InI3 n r f)
    (hg : InI3 n r g) : InI3 n r (fun x => f x + g x) := by
  obtain ⟨L1, hv1, he1⟩ := hf
  obtain ⟨L2, hv2, he2⟩ := hg
  refine ⟨L1 ++ L2, ?_, fun x => by rw [sumL_append, he1, he2]⟩
  intro t ht
  rcases List.mem_append.1 ht with h | h
  · exact hv1 t h
  · exact hv2 t h

theorem InI3.neg {n r : Nat} {f : (Nat → Fin 3 → Int) → Int} (hf : InI3 n r f) :
    InI3 n r (fun x => - f x) := by
  obtain ⟨L, hv, he⟩ := hf
  refine ⟨L.map negT, ?_, fun x => by rw [sumL_neg, he]⟩
  intro t ht
  obtain ⟨t', ht', rfl⟩ := List.mem_map.1 ht
  exact hv t' ht'

theorem InI3.sub {n r : Nat} {f g : (Nat → Fin 3 → Int) → Int} (hf : InI3 n r f)
    (hg : InI3 n r g) : InI3 n r (fun x => f x - g x) :=
  (hf.add hg.neg).congr (fun x => by omega)

/-! ### Sommes finies indexées -/

def fs : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | m + 1, g => fs m g + g m

theorem InI3.somme {n r : Nat} : ∀ (M : Nat) (D : Nat → (Nat → Fin 3 → Int) → Int),
    (∀ m, m < M → InI3 n r (D m)) → InI3 n r (fun x => fs M (fun m => D m x))
  | 0, _, _ => (InI3.zero n r).congr (fun _ => rfl)
  | M + 1, D, h =>
    ((InI3.somme M D (fun m hm => h m (by omega))).add (h M (by omega))).congr (fun _ => rfl)

theorem fs_congr : ∀ (m : Nat) (f g : Nat → Int), (∀ i, i < m → f i = g i) → fs m f = fs m g
  | 0, _, _, _ => rfl
  | m + 1, f, g, h => by
    simp only [fs]
    rw [fs_congr m f g (fun i hi => h i (by omega)), h m (by omega)]

theorem fs_sub (m : Nat) (f g : Nat → Int) : fs m (fun i => f i - g i) = fs m f - fs m g := by
  induction m with
  | zero => simp [fs]
  | succ m ih => simp only [fs]; rw [ih]; omega

theorem fs_one (m : Nat) : fs m (fun _ => (1 : Int)) = (m : Int) := by
  induction m with
  | zero => simp [fs]
  | succ m ih => simp only [fs]; rw [ih]; omega

theorem fs_shift (g : Nat → Int) : ∀ m : Nat, fs (m + 1) g = g 0 + fs m (fun i => g (i + 1))
  | 0 => by simp [fs]
  | m + 1 => by
    show fs (m + 1) g + g (m + 1) = g 0 + (fs m (fun i => g (i + 1)) + g (m + 1))
    rw [fs_shift g m]
    omega

theorem fs_append (g : Nat → Int) (a : Nat) : ∀ b : Nat,
    fs (a + b) g = fs a g + fs b (fun i => g (a + i))
  | 0 => by simp [fs]
  | b + 1 => by
    show fs (a + b) g + g (a + b) = fs a g + (fs b (fun i => g (a + i)) + g (a + b))
    rw [fs_append g a b]
    omega

theorem fs_pair (g : Nat → Int) : ∀ m : Nat,
    fs (2 * m) g = fs m (fun i => g (2 * i) + g (2 * i + 1))
  | 0 => rfl
  | m + 1 => by
    rw [show 2 * (m + 1) = 2 * m + 1 + 1 by omega]
    simp only [fs]
    rw [fs_pair g m]
    omega

theorem fs_cyc (g : Nat → Int) (L : Nat) (hL : 0 < L) :
    fs L (fun j => g ((j + L - 1) % L)) = fs L g := by
  obtain ⟨M, rfl⟩ : ∃ M, L = M + 1 := ⟨L - 1, by omega⟩
  rw [fs_shift]
  have h0 : (0 + (M + 1) - 1) % (M + 1) = M := by
    rw [show 0 + (M + 1) - 1 = M by omega]
    exact Nat.mod_eq_of_lt (by omega)
  rw [h0, fs_congr M _ g (fun i hi => by
      show g ((i + 1 + (M + 1) - 1) % (M + 1)) = g i
      rw [show i + 1 + (M + 1) - 1 = i + (M + 1) by omega, Nat.add_mod_right,
        Nat.mod_eq_of_lt (by omega)])]
  simp only [fs]
  omega

/-! ### Marches fermées de longueur 2n -/

/-- Pas montant : t(u→w) = Σ_a x_{u,a}·x_{w,a+1}. -/
def tp (x : Nat → Fin 3 → Int) (u w : Nat) : Int :=
  x u 0 * x w 1 + x u 1 * x w 2 + x u 2 * x w 0

def prv (n j : Nat) : Nat := (j + 2 * n - 1) % (2 * n)
def nxt (n j : Nat) : Nat := (j + 1) % (2 * n)

/-- T(W) : nombre de pas montants de la marche fermée W (positions 0, …, 2n − 1). -/
def T (x : Nat → Fin 3 → Int) (n : Nat) (W : Nat → Nat) : Int :=
  fs (2 * n) (fun j => tp x (W j) (W (nxt n j)))

/-- Les deux pas autour de la position c. -/
def Pc (x : Nat → Fin 3 → Int) (n : Nat) (W : Nat → Nat) (c : Nat) : Int :=
  tp x (W (prv n c)) (W c) + tp x (W c) (W (nxt n c))

theorem two_dvd (n : Nat) : 2 ∣ 2 * n := ⟨n, rfl⟩
theorem n_dvd (n : Nat) : n ∣ 2 * n := ⟨2, Nat.mul_comm 2 n⟩

theorem nxt_prv (n j : Nat) (hj : j < 2 * n) : nxt n (prv n j) = j := by
  unfold nxt prv
  rcases Nat.eq_zero_or_pos j with rfl | hj0
  · rw [Nat.mod_eq_of_lt (by omega : 0 + 2 * n - 1 < 2 * n),
      show 0 + 2 * n - 1 + 1 = 2 * n by omega, Nat.mod_self]
  · rw [show j + 2 * n - 1 = (j - 1) + 2 * n by omega, Nat.add_mod_right,
      Nat.mod_eq_of_lt (by omega : j - 1 < 2 * n), show j - 1 + 1 = j by omega,
      Nat.mod_eq_of_lt hj]

theorem prv_odd (n i : Nat) (hi : i < n) : prv n (2 * i + 1) = 2 * i := by
  unfold prv
  rw [show 2 * i + 1 + 2 * n - 1 = 2 * i + 2 * n by omega, Nat.add_mod_right,
    Nat.mod_eq_of_lt (by omega)]

theorem nxt_even (n i : Nat) (hi : i < n) : nxt n (2 * i) = 2 * i + 1 := by
  unfold nxt
  exact Nat.mod_eq_of_lt (by omega)

theorem prv_lt (n j : Nat) (hn : 0 < n) : prv n j < 2 * n := Nat.mod_lt _ (by omega)
theorem nxt_lt (n j : Nat) (hn : 0 < n) : nxt n j < 2 * n := Nat.mod_lt _ (by omega)

theorem prv_mod2 (n j : Nat) (hn : 0 < n) : prv n j % 2 = (j + 1) % 2 := by
  unfold prv
  rw [Nat.mod_mod_of_dvd _ (two_dvd n)]
  omega

theorem nxt_mod2 (n j : Nat) : nxt n j % 2 = (j + 1) % 2 := by
  unfold nxt
  rw [Nat.mod_mod_of_dvd _ (two_dvd n)]

theorem prv_modn (n j : Nat) (hn : 0 < n) : j % n = (prv n j % n + 1) % n := by
  unfold prv
  rw [Nat.mod_mod_of_dvd _ (n_dvd n), Nat.mod_add_mod,
    show j + 2 * n - 1 + 1 = j + n * 2 by omega, Nat.add_mul_mod_self_left]

theorem nxt_modn (n j : Nat) : nxt n j % n = (j % n + 1) % n := by
  unfold nxt
  rw [Nat.mod_mod_of_dvd _ (n_dvd n), Nat.mod_add_mod]

/-- Regroupement des 2n pas en n paires centrées sur les positions de parité p. -/
theorem T_pair (x : Nat → Fin 3 → Int) (n : Nat) (W : Nat → Nat) (hn : 0 < n) (p : Nat)
    (hp : p < 2) : T x n W = fs n (fun m => Pc x n W (2 * m + p)) := by
  unfold T
  rcases (by omega : p = 0 ∨ p = 1) with rfl | rfl
  · rw [← fs_cyc (fun j => tp x (W j) (W (nxt n j))) (2 * n) (by omega), fs_pair]
    apply fs_congr
    intro i hi
    change tp x (W (prv n (2 * i))) (W (nxt n (prv n (2 * i)))) +
        tp x (W (prv n (2 * i + 1))) (W (nxt n (prv n (2 * i + 1)))) = Pc x n W (2 * i + 0)
    rw [nxt_prv n _ (by omega), prv_odd n i hi, Nat.add_zero]
    rfl
  · rw [fs_pair]
    apply fs_congr
    intro i hi
    unfold Pc
    rw [prv_odd n i hi, nxt_even n i hi]

/-! ### Termes de base -/

def prod (x : Nat → Fin 3 → Int) (m : List (Nat × Fin 3)) : Int :=
  m.foldl (fun acc y => acc * x y.1 y.2) 1

def S (x : Nat → Fin 3 → Int) (u : Nat) : Int := x u 0 + x u 1 + x u 2 - 1

theorem prod0 (x : Nat → Fin 3 → Int) : prod x [] = 1 := rfl
theorem prod1 (x : Nat → Fin 3 → Int) (u : Nat) (a : Fin 3) : prod x [(u, a)] = x u a := by
  simp [prod]
theorem prod2 (x : Nat → Fin 3 → Int) (u v : Nat) (a b : Fin 3) :
    prod x [(u, a), (v, b)] = x u a * x v b := by
  simp [prod]

def tS (c : Int) (m : List (Nat × Fin 3)) (u : Nat) : Terme := (c, m, (0, u, 0, 0, 0))
def tA (c : Int) (m : List (Nat × Fin 3)) (u v : Nat) (a : Fin 3) : Terme := (c, m, (1, u, v, a, 0))

theorem single {n r : Nat} {t : Terme} (h : Valid n r t) : InI3 n r (fun x => ev x t) :=
  ⟨[t], fun t' ht' => by rw [List.mem_singleton] at ht'; subst ht'; exact h,
    fun x => by rw [sumL_cons, sumL_nil]; exact Int.add_zero _⟩

theorem iS {n r : Nat} (c : Int) (m : List (Nat × Fin 3)) (u : Nat) (hm : m.length ≤ 2)
    (hu : u < (r + 1) * n + 1) : InI3 n r (fun x => c * prod x m * S x u) :=
  (single (t := tS c m u)
    ⟨show (0 : Nat) ≤ 3 by decide,
     show m.length + (if (0 : Nat) = 0 then 1 else 2) ≤ 3 by rw [if_pos rfl]; omega,
     hu,
     fun h => absurd (show (0 : Nat) = 1 from h) (by decide),
     fun h => absurd (show (0 : Nat) = 2 from h) (by decide)⟩).congr (fun _ => rfl)

theorem iA {n r : Nat} (c : Int) (m : List (Nat × Fin 3)) (u v : Nat) (a : Fin 3)
    (hm : m.length ≤ 1) (he : Edge n r u v) :
    InI3 n r (fun x => c * prod x m * (x u a * x v a)) :=
  (single (t := tA c m u v a)
    ⟨show (1 : Nat) ≤ 3 by decide,
     show m.length + (if (1 : Nat) = 0 then 1 else 2) ≤ 3 by rw [if_neg (by decide)]; omega,
     he.1,
     fun _ => ⟨he.2.1, he.2.2⟩,
     fun h => absurd (show (1 : Nat) = 2 from h) (by decide)⟩).congr (fun _ => rfl)

/-! ### Identités locales E1 et E2 (sur ℤ, degré ≤ 3, axiomes S et A seulement) -/

/-- (E1) t(u→v) + t(v→u) − 1 = X_u·S_v + S_u − Σ_a A_{uv,a}. -/
theorem E1 {n r u v : Nat} (h : Edge n r u v) :
    InI3 n r (fun x => tp x u v + tp x v u - 1) := by
  refine (((((((iS 1 [(u, 0)] v (by simp) h.2.1).add (iS 1 [(u, 1)] v (by simp) h.2.1)).add
     (iS 1 [(u, 2)] v (by simp) h.2.1)).add (iS 1 [] u (by simp) h.1)).add
     (iA (-1) [] u v 0 (by simp) h)).add (iA (-1) [] u v 1 (by simp) h)).add
     (iA (-1) [] u v 2 (by simp) h)).congr (fun x => ?_)
  simp only [prod0, prod1, S, tp]
  grind

/-- Ψ(u, w) = Σ_a x_{u,a}x_{w,a} + 2·t(w→u) : valeur de t(u→v) + t(v→w) sur un 2-chemin propre. -/
def Psi (x : Nat → Fin 3 → Int) (u w : Nat) : Int :=
  x u 0 * x w 0 + x u 1 * x w 1 + x u 2 * x w 2 + 2 * tp x w u

/-- (E2) t(u→v) + t(v→w) − Ψ(u,w) = −t(u→v)·S_w − t(v→w)·S_u + Ψ·S_v + R,
R combinaison des A_{uv,a}·x_{w,c} et x_{u,a}·A_{vw,b}. -/
theorem E2 {n r u v w : Nat} (huv : Edge n r u v) (hvw : Edge n r v w) :
    InI3 n r (fun x => tp x u v + tp x v w - Psi x u w) := by
  have hu := huv.1
  have hv := huv.2.1
  have hw := hvw.2.1
  refine ((((((((((((((((((((((((((((iS (-1) [(u,0),(v,1)] w (by simp) hw).add
      (iS (-1) [(u,1),(v,2)] w (by simp) hw)).add
      (iS (-1) [(u,2),(v,0)] w (by simp) hw)).add
      (iS (-1) [(v,0),(w,1)] u (by simp) hu)).add
      (iS (-1) [(v,1),(w,2)] u (by simp) hu)).add
      (iS (-1) [(v,2),(w,0)] u (by simp) hu)).add
      (iS 1 [(u,0),(w,0)] v (by simp) hv)).add
      (iS 1 [(u,1),(w,1)] v (by simp) hv)).add
      (iS 1 [(u,2),(w,2)] v (by simp) hv)).add
      (iS 2 [(w,0),(u,1)] v (by simp) hv)).add
      (iS 2 [(w,1),(u,2)] v (by simp) hv)).add
      (iS 2 [(w,2),(u,0)] v (by simp) hv)).add
      (iA 1 [(w,1)] u v 0 (by simp) huv)).add
      (iA (-1) [(w,0)] u v 0 (by simp) huv)).add
      (iA (-2) [(w,2)] u v 0 (by simp) huv)).add
      (iA 1 [(w,2)] u v 1 (by simp) huv)).add
      (iA (-1) [(w,1)] u v 1 (by simp) huv)).add
      (iA (-2) [(w,0)] u v 1 (by simp) huv)).add
      (iA 1 [(w,0)] u v 2 (by simp) huv)).add
      (iA (-1) [(w,2)] u v 2 (by simp) huv)).add
      (iA (-2) [(w,1)] u v 2 (by simp) huv)).add
      (iA 1 [(u,0)] v w 1 (by simp) hvw)).add
      (iA 1 [(u,1)] v w 2 (by simp) hvw)).add
      (iA 1 [(u,2)] v w 0 (by simp) hvw)).add
      (iA (-2) [(u,1)] v w 0 (by simp) hvw)).add
      (iA (-2) [(u,2)] v w 1 (by simp) hvw)).add
      (iA (-2) [(u,0)] v w 2 (by simp) hvw))).congr (fun x => ?_)
  simp only [prod1, prod2, S, tp, Psi]
  grind

/-! ### Lemme de déformation -/

theorem deform (n r : Nat) (hn : 0 < n) (p : Nat) (hp : p < 2) (W W' : Nat → Nat)
    (hsame : ∀ j, j < 2 * n → j % 2 ≠ p → W' j = W j)
    (hedge : ∀ j, j < 2 * n → j % 2 = p →
      Edge n r (W (prv n j)) (W j) ∧ Edge n r (W j) (W (nxt n j)) ∧
      Edge n r (W (prv n j)) (W' j) ∧ Edge n r (W' j) (W (nxt n j))) :
    InI3 n r (fun x => T x n W - T x n W') := by
  refine (InI3.somme n (fun m x => Pc x n W (2 * m + p) - Pc x n W' (2 * m + p)) ?_).congr ?_
  · intro m hm
    have hc : 2 * m + p < 2 * n := by omega
    have hcp : (2 * m + p) % 2 = p := by omega
    obtain ⟨e1, e2, e3, e4⟩ := hedge _ hc hcp
    have s1 : W' (prv n (2 * m + p)) = W (prv n (2 * m + p)) :=
      hsame _ (prv_lt n _ hn) (by rw [prv_mod2 n _ hn]; omega)
    have s2 : W' (nxt n (2 * m + p)) = W (nxt n (2 * m + p)) :=
      hsame _ (nxt_lt n _ hn) (by rw [nxt_mod2]; omega)
    refine ((E2 e1 e2).sub (E2 e3 e4)).congr (fun x => ?_)
    simp only [Pc, s1, s2]
    omega
  · intro x
    rw [T_pair x n W hn p hp, T_pair x n W' hn p hp, fs_sub]

/-! ### Arêtes de G_{k,r} (sommet (v, i) codé n·i + v, z codé (r + 1)·n) -/

theorem lt_top (n r a v : Nat) (ha : a ≤ r) (hv : v < n) : n * a + v < (r + 1) * n := by
  have h1 := Nat.mul_le_mul_left n ha
  have e : (r + 1) * n = n * r + n := by rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm]
  omega

theorem mod_lv (n a v : Nat) (hv : v < n) : (n * a + v) % n = v := by
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hv]

theorem div_lv (n a v : Nat) (hv : v < n) : (n * a + v) / n = a := by
  rw [Nat.mul_add_div (by omega), Nat.div_eq_of_lt hv, Nat.add_zero]

theorem edge_lv (n r a b v v' : Nat) (ha : a ≤ r) (hb : b ≤ r) (hv : v < n)
    (hv' : v' < n) (hadj : v' = (v + 1) % n ∨ v = (v' + 1) % n)
    (hlev : (a = 0 ∧ b = 0) ∨ a + 1 = b ∨ b + 1 = a) :
    Edge n r (n * a + v) (n * b + v') := by
  have l1 := lt_top n r a v ha hv
  have l2 := lt_top n r b v' hb hv'
  unfold Edge Adj
  refine ⟨by omega, by omega, Or.inl ⟨l1, l2, ?_, ?_⟩⟩
  · rw [mod_lv n a v hv, mod_lv n b v' hv']
    exact hadj
  · rw [div_lv n a v hv, div_lv n b v' hv']
    exact hlev

theorem edge_z1 (n r v : Nat) (hv : v < n) : Edge n r ((r + 1) * n) (n * r + v) := by
  have l := lt_top n r r v (Nat.le_refl r) hv
  unfold Edge Adj
  exact ⟨by omega, by omega, Or.inr (Or.inl ⟨rfl, l, div_lv n r v hv⟩)⟩

theorem edge_z2 (n r v : Nat) (hv : v < n) : Edge n r (n * r + v) ((r + 1) * n) := by
  have l := lt_top n r r v (Nat.le_refl r) hv
  unfold Edge Adj
  exact ⟨by omega, by omega, Or.inr (Or.inr ⟨rfl, l, div_lv n r v hv⟩)⟩

/-! ### La chaîne de marches -/

/-- Niveau de la position j à l'étape s (s ≥ 1) ; à l'étape 0 tout est au niveau 0. -/
def lev (s j : Nat) : Nat := if j % 2 = s % 2 then s else s - 1

def Ws (n s j : Nat) : Nat := n * lev s j + j % n

/-- Marche finale : z aux positions de parité r + 1, le niveau r ailleurs. -/
def Zw (n r j : Nat) : Nat := if j % 2 = (r + 1) % 2 then (r + 1) * n else n * r + j % n

theorem step (n r s : Nat) (hn : 0 < n) (hs : s + 1 ≤ r) :
    InI3 n r (fun x => T x n (Ws n s) - T x n (Ws n (s + 1))) := by
  apply deform n r hn ((s + 1) % 2) (Nat.mod_lt _ (by decide))
  · intro j _ hpj
    unfold Ws lev
    rw [if_neg hpj, if_pos (show j % 2 = s % 2 by omega), Nat.add_sub_cancel]
  · intro j _ hpj
    have hq := prv_mod2 n j hn
    have hq' := nxt_mod2 n j
    have lv_q : lev s (prv n j) = s := by unfold lev; rw [if_pos (show _ = s % 2 by omega)]
    have lv_q' : lev s (nxt n j) = s := by unfold lev; rw [if_pos (show _ = s % 2 by omega)]
    have lv_j : lev s j = s - 1 := by unfold lev; rw [if_neg (show ¬ (j % 2 = s % 2) by omega)]
    have lv_j' : lev (s + 1) j = s + 1 := by unfold lev; rw [if_pos hpj]
    have a1 := prv_modn n j hn
    have a2 := nxt_modn n j
    have b1 := Nat.mod_lt (prv n j) hn
    have b2 := Nat.mod_lt j hn
    have b3 := Nat.mod_lt (nxt n j) hn
    unfold Ws
    rw [lv_q, lv_q', lv_j, lv_j']
    exact ⟨edge_lv n r _ _ _ _ (by omega) (by omega) b1 b2 (Or.inl a1) (by omega),
      edge_lv n r _ _ _ _ (by omega) (by omega) b2 b3 (Or.inl a2) (by omega),
      edge_lv n r _ _ _ _ (by omega) (by omega) b1 b2 (Or.inl a1) (by omega),
      edge_lv n r _ _ _ _ (by omega) (by omega) b2 b3 (Or.inl a2) (by omega)⟩

theorem last (n r : Nat) (hn : 0 < n) (hr : 1 ≤ r) :
    InI3 n r (fun x => T x n (Ws n r) - T x n (Zw n r)) := by
  apply deform n r hn ((r + 1) % 2) (Nat.mod_lt _ (by decide))
  · intro j _ hpj
    unfold Zw Ws lev
    rw [if_neg hpj, if_pos (show j % 2 = r % 2 by omega)]
  · intro j _ hpj
    have hq := prv_mod2 n j hn
    have hq' := nxt_mod2 n j
    have lv_q : lev r (prv n j) = r := by unfold lev; rw [if_pos (show _ = r % 2 by omega)]
    have lv_q' : lev r (nxt n j) = r := by unfold lev; rw [if_pos (show _ = r % 2 by omega)]
    have lv_j : lev r j = r - 1 := by unfold lev; rw [if_neg (show ¬ (j % 2 = r % 2) by omega)]
    have z1 : Zw n r j = (r + 1) * n := by unfold Zw; rw [if_pos hpj]
    have a1 := prv_modn n j hn
    have a2 := nxt_modn n j
    have b1 := Nat.mod_lt (prv n j) hn
    have b2 := Nat.mod_lt j hn
    have b3 := Nat.mod_lt (nxt n j) hn
    rw [z1]
    unfold Ws
    rw [lv_q, lv_q', lv_j]
    exact ⟨edge_lv n r _ _ _ _ (by omega) (by omega) b1 b2 (Or.inl a1) (by omega),
      edge_lv n r _ _ _ _ (by omega) (by omega) b2 b3 (Or.inl a2) (by omega),
      edge_z2 n r _ b1, edge_z1 n r _ b3⟩

theorem star (n r : Nat) (hn : 0 < n) : InI3 n r (fun x => T x n (Zw n r) - (n : Int)) := by
  refine (InI3.somme n (fun m x => Pc x n (Zw n r) (2 * m + r % 2) - 1) ?_).congr ?_
  · intro m hm
    have hq := prv_mod2 n (2 * m + r % 2) hn
    have hq' := nxt_mod2 n (2 * m + r % 2)
    have z0 : Zw n r (2 * m + r % 2) = n * r + (2 * m + r % 2) % n := by
      unfold Zw; rw [if_neg (show ¬ ((2 * m + r % 2) % 2 = (r + 1) % 2) by omega)]
    have z1 : Zw n r (prv n (2 * m + r % 2)) = (r + 1) * n := by
      unfold Zw; rw [if_pos (show prv n (2 * m + r % 2) % 2 = (r + 1) % 2 by omega)]
    have z2 : Zw n r (nxt n (2 * m + r % 2)) = (r + 1) * n := by
      unfold Zw; rw [if_pos (show nxt n (2 * m + r % 2) % 2 = (r + 1) % 2 by omega)]
    refine (E1 (edge_z1 n r ((2 * m + r % 2) % n) (Nat.mod_lt _ hn))).congr (fun x => ?_)
    simp only [Pc, z0, z1, z2]
  · intro x
    rw [fs_sub, fs_one, ← T_pair x n (Zw n r) hn (r % 2) (Nat.mod_lt _ (by decide))]

/-! ### Assemblage -/

theorem T_init (x : Nat → Fin 3 → Int) (n : Nat) :
    T x n (Ws n 0) = 2 * fs n (fun v => tp x v ((v + 1) % n)) := by
  have hW : ∀ j, Ws n 0 j = j % n := by
    intro j; unfold Ws lev; split <;> simp
  have hg : ∀ j, tp x (Ws n 0 j) (Ws n 0 (nxt n j)) = tp x (j % n) ((j + 1) % n) := by
    intro j; rw [hW, hW]; unfold nxt; rw [Nat.mod_mod_of_dvd _ (n_dvd n)]
  unfold T
  simp only [hg]
  rw [show 2 * n = n + n by omega, fs_append]
  rw [fs_congr n (fun i => tp x ((n + i) % n) ((n + i + 1) % n))
      (fun i => tp x (i % n) ((i + 1) % n))
      (fun i _ => by
        show tp x ((n + i) % n) ((n + i + 1) % n) = tp x (i % n) ((i + 1) % n)
        rw [Nat.add_mod_left, Nat.add_assoc, Nat.add_mod_left])]
  rw [fs_congr n (fun i => tp x (i % n) ((i + 1) % n)) (fun v => tp x v ((v + 1) % n))
      (fun i hi => by
        show tp x (i % n) ((i + 1) % n) = tp x i ((i + 1) % n)
        rw [Nat.mod_eq_of_lt hi])]
  omega

theorem range_foldl (x : Nat → Fin 3 → Int) (n : Nat) : ∀ m : Nat,
    (List.range m).foldl (fun acc v => acc + x v 0 * x ((v + 1) % n) 1
                                + x v 1 * x ((v + 1) % n) 2
                                + x v 2 * x ((v + 1) % n) 0) 0
      = fs m (fun v => tp x v ((v + 1) % n))
  | 0 => rfl
  | m + 1 => by
    rw [List.range_succ, List.foldl_append, range_foldl x n m]
    simp only [List.foldl, fs, tp]
    omega

theorem main (k r : Nat) (hr : 1 ≤ r) :
    InI3 (2 * k + 1) r (fun x => 2 * ((List.range (2 * k + 1)).foldl
              (fun acc v => acc + x v 0 * x ((v + 1) % (2 * k + 1)) 1
                                + x v 1 * x ((v + 1) % (2 * k + 1)) 2
                                + x v 2 * x ((v + 1) % (2 * k + 1)) 0) 0)
        - (2 * (k : Int) + 1)) := by
  have hn : 0 < 2 * k + 1 := by omega
  have tele : ∀ s, s ≤ r → InI3 (2 * k + 1) r
      (fun x => T x (2 * k + 1) (Ws (2 * k + 1) 0) - T x (2 * k + 1) (Ws (2 * k + 1) s)) := by
    intro s
    induction s with
    | zero => intro _; exact (InI3.zero _ _).congr (fun x => by omega)
    | succ s ih =>
      intro hs
      exact ((ih (by omega)).add (step _ r s hn hs)).congr (fun x => by omega)
  refine (((tele r (Nat.le_refl r)).add (last _ r hn hr)).add (star _ r hn)).congr (fun x => ?_)
  rw [range_foldl, T_init x]
  omega

/-- Le majorant d_NS^{F₂}(G_{k,r}) ≤ 3 : énoncé identique à `cible.lean.txt`. -/
theorem majorant_F2 :
∀ (k r : Nat), 1 ≤ k → 1 ≤ r →
  ∃ (cert : List (Int × List (Nat × Fin 3) × (Nat × Nat × Nat × Fin 3 × Fin 3))),
    (∀ t ∈ cert,
      t.2.2.1 ≤ 3 ∧
      t.2.1.length + (if t.2.2.1 = 0 then 1 else 2) ≤ 3 ∧
      t.2.2.2.1 < (r + 1) * (2 * k + 1) + 1 ∧
      (t.2.2.1 = 1 →
        t.2.2.2.2.1 < (r + 1) * (2 * k + 1) + 1 ∧
        ((t.2.2.2.1 < (r + 1) * (2 * k + 1) ∧ t.2.2.2.2.1 < (r + 1) * (2 * k + 1) ∧
            (t.2.2.2.2.1 % (2 * k + 1) = (t.2.2.2.1 % (2 * k + 1) + 1) % (2 * k + 1) ∨
             t.2.2.2.1 % (2 * k + 1) = (t.2.2.2.2.1 % (2 * k + 1) + 1) % (2 * k + 1)) ∧
            ((t.2.2.2.1 / (2 * k + 1) = 0 ∧ t.2.2.2.2.1 / (2 * k + 1) = 0) ∨
             t.2.2.2.1 / (2 * k + 1) + 1 = t.2.2.2.2.1 / (2 * k + 1) ∨
             t.2.2.2.2.1 / (2 * k + 1) + 1 = t.2.2.2.1 / (2 * k + 1))) ∨
         (t.2.2.2.1 = (r + 1) * (2 * k + 1) ∧ t.2.2.2.2.1 < (r + 1) * (2 * k + 1) ∧
            t.2.2.2.2.1 / (2 * k + 1) = r) ∨
         (t.2.2.2.2.1 = (r + 1) * (2 * k + 1) ∧ t.2.2.2.1 < (r + 1) * (2 * k + 1) ∧
            t.2.2.2.1 / (2 * k + 1) = r))) ∧
      (t.2.2.1 = 2 → t.2.2.2.2.2.1 ≠ t.2.2.2.2.2.2)) ∧
    ∀ x : Nat → Fin 3 → Int,
      (cert.map (fun t =>
          t.1 * (t.2.1.foldl (fun acc y => acc * x y.1 y.2) 1) *
            (if t.2.2.1 = 0 then x t.2.2.2.1 0 + x t.2.2.2.1 1 + x t.2.2.2.1 2 - 1
             else if t.2.2.1 = 1 then x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.2.1 t.2.2.2.2.2.1
             else if t.2.2.1 = 2 then x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.1 t.2.2.2.2.2.2
             else x t.2.2.2.1 t.2.2.2.2.2.1 * x t.2.2.2.1 t.2.2.2.2.2.1 - x t.2.2.2.1 t.2.2.2.2.2.1))).foldl
        (· + ·) 0
      = 2 * ((List.range (2 * k + 1)).foldl
              (fun acc v => acc + x v 0 * x ((v + 1) % (2 * k + 1)) 1
                                + x v 1 * x ((v + 1) % (2 * k + 1)) 2
                                + x v 2 * x ((v + 1) % (2 * k + 1)) 0) 0)
        - (2 * (k : Int) + 1) := by
  intro k r _ hr
  obtain ⟨cert, hv, he⟩ := main k r hr
  exact ⟨cert, hv, he⟩

end Cyc87

#print axioms Cyc87.majorant_F2
