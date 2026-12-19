/-
CYC-0094 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Formaliseur : Opus-formaliseur-cyc94 (claude-opus-5-5), 11 décembre 2026, contexte neuf.

Lemmes algébriques de la démonstration `05_PROOFS/DRAFTS/CYC-0094.md` :
* lemme P1 (action du pliage Φ_i, défini par spécialisations, sur un monôme), linéarité,
  commutation des Φ_i, fidélité des spécialisations (ce sont des substitutions) ;
* système triangulaire (★) : résoluble et de solution unique sur tout anneau commutatif ;
  poids explicites contrôlés pour n ≤ 4, k ≤ 2 sur ℤ, 𝔽₂, 𝔽₃ ;
* lemme P2 (pliage tronqué Q_k) sur tout anneau commutatif, pour tous n et k, avec sa forme
  renforcée et le cas deg P ≤ n + k ; théorème 0, partie algébrique (avec le lemme B) ;
* lemme B sans hypothèse de degré (repris du cycle 88) et lemme 4, partie algébrique
  (identification au format des sommes de support, pour tout D) ;
* témoins : D = n + 1 (témoin T2 du cycle 88), f_n(Z²) en D = 2n, témoin à k + 1 blocs.

Ce fichier ne formalise ni les circuits, ni les tailles, ni la palette, ni le rejeu, ni le budget.

La première partie (jusqu'à `motif`) recopie, sous l'espace de noms `Cyc94`, le code du fichier
`06_LEAN/CYC-0088/Motif.lean` (représentation, lemme A, lemme B, témoins T1, C0, T2, T3) sans
ses théorèmes de calcul. Représentation : monôme = liste d'exposants `List Nat` ; polynôme =
somme formelle non normalisée `List (Mono × R)` ; énoncés portant sur `coef` et `evalP`.
Variables : Z_(i,b) à la position 2i + b (bloc i compté à partir de 0).
-/

namespace Cyc94

variable {R : Type} [Lean.Grind.CommRing R]

abbrev Mono := List Nat

def addE : Mono → Mono → Mono
  | [], l => l
  | a :: l, [] => a :: l
  | a :: l, b :: l' => (a + b) :: addE l l'

def degM : Mono → Nat
  | [] => 0
  | a :: l => a + degM l

def unitE : Nat → Nat → Mono
  | 0, _ => []
  | N + 1, 0 => 1 :: List.replicate N 0
  | N + 1, k + 1 => 0 :: unitE N k

def zeroE (N : Nat) : Mono := List.replicate N 0

theorem degM_addE (e e' : Mono) : degM (addE e e') = degM e + degM e' := by
  induction e generalizing e' with
  | nil => simp [addE, degM]
  | cons a l ih =>
    cases e' with
    | nil => simp [addE, degM]
    | cons b l' => simp [addE, degM, ih]; omega

theorem degM_replicate_zero (N : Nat) : degM (List.replicate N 0) = 0 := by
  induction N with
  | zero => rfl
  | succ N ih => simp [List.replicate, degM, ih]

theorem degM_unitE (N k : Nat) (hk : k < N) : degM (unitE N k) = 1 := by
  induction N generalizing k with
  | zero => omega
  | succ N ih =>
    cases k with
    | zero => simp [unitE, degM, degM_replicate_zero]
    | succ k => simp [unitE, degM, ih k (by omega)]

theorem length_addE (e e' : Mono) (h : e.length = e'.length) : (addE e e').length = e.length := by
  induction e generalizing e' with
  | nil => cases e' <;> simp_all [addE]
  | cons a l ih =>
    cases e' with
    | nil => simp at h
    | cons b l' => simp_all [addE]

theorem length_unitE (N k : Nat) : (unitE N k).length = N := by
  induction N generalizing k with
  | zero => rfl
  | succ N ih => cases k <;> simp [unitE, ih]

abbrev Poly (R : Type) := List (Mono × R)

def sumR {α : Type} : List α → (α → R) → R
  | [], _ => 0
  | a :: l, f => f a + sumR l f

def coef (P : Poly R) (e : Mono) : R := sumR P (fun t => if t.1 = e then t.2 else 0)

def evalMono : Mono → List R → R
  | [], _ => 1
  | _ :: _, [] => 1
  | k :: e, x :: a => x ^ k * evalMono e a

def evalP (P : Poly R) (a : List R) : R := sumR P (fun t => t.2 * evalMono t.1 a)

def mulP : Poly R → Poly R → Poly R
  | [], _ => []
  | t :: P, Q => Q.map (fun s => (addE t.1 s.1, t.2 * s.2)) ++ mulP P Q

def scaleP (c : R) (P : Poly R) : Poly R := P.map (fun t => (t.1, c * t.2))

def monoP (e : Mono) : Poly R := [(e, 1)]

/-- Le générateur Z_k² − Z_k de l'idéal du cube, à N variables. -/
def gen (N k : Nat) : Poly R := [(addE (unitE N k) (unitE N k), 1), (unitE N k, -1)]

def sumE (N : Nat) : List Nat → Mono
  | [] => zeroE N
  | k :: ks => addE (unitE N k) (sumE N ks)

def genProd (N : Nat) : List Nat → Poly R
  | [] => [(zeroE N, 1)]
  | k :: ks => mulP (gen N k) (genProd N ks)

def hom (d : Nat) (P : Poly R) : Poly R := P.filter (fun t => decide (degM t.1 = d))

/-! sommes -/
theorem sumR_append {α : Type} (l l' : List α) (f : α → R) :
    sumR (l ++ l') f = sumR l f + sumR l' f := by
  induction l with
  | nil => simp [sumR]; grind
  | cons a l ih => simp [sumR, ih]; grind

theorem sumR_congr {α : Type} (l : List α) (f g : α → R) (h : ∀ x ∈ l, f x = g x) :
    sumR l f = sumR l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [sumR]
    rw [h a (by simp), ih (fun x hx => h x (by simp [hx]))]

theorem sumR_zero {α : Type} (l : List α) : sumR l (fun _ => (0 : R)) = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [sumR, ih]; grind

theorem sumR_add {α : Type} (l : List α) (f g : α → R) :
    sumR l (fun x => f x + g x) = sumR l f + sumR l g := by
  induction l with
  | nil => simp [sumR]; grind
  | cons a l ih => simp only [sumR, ih]; grind

theorem sumR_mul {α : Type} (l : List α) (c : R) (f : α → R) :
    sumR l (fun x => c * f x) = c * sumR l f := by
  induction l with
  | nil => simp [sumR]; grind
  | cons a l ih => simp only [sumR, ih]; grind

theorem sumR_map {α β : Type} (l : List α) (g : α → β) (f : β → R) :
    sumR (l.map g) f = sumR l (fun x => f (g x)) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp [sumR, ih]

theorem coef_append (P Q : Poly R) (e : Mono) : coef (P ++ Q) e = coef P e + coef Q e := by
  simp [coef, sumR_append]

theorem coef_eq_zero (P : Poly R) (e : Mono) (h : ∀ t ∈ P, t.1 ≠ e) : coef P e = 0 := by
  unfold coef
  rw [sumR_congr P _ (fun _ => 0) (fun t ht => by simp [h t ht])]
  exact sumR_zero P

theorem evalP_append (P Q : Poly R) (a : List R) : evalP (P ++ Q) a = evalP P a + evalP Q a := by
  simp [evalP, sumR_append]

theorem evalMono_addE (e e' : Mono) (a : List R) :
    evalMono (addE e e') a = evalMono e a * evalMono e' a := by
  induction e generalizing e' a with
  | nil => simp [addE, evalMono]; grind
  | cons k l ih =>
    cases e' with
    | nil => cases a <;> simp [addE, evalMono] <;> grind
    | cons k' l' =>
      cases a with
      | nil => simp [addE, evalMono]; grind
      | cons x a =>
        simp only [addE, evalMono, ih, Lean.Grind.Semiring.pow_add]; grind

theorem evalP_mulP (P Q : Poly R) (a : List R) : evalP (mulP P Q) a = evalP P a * evalP Q a := by
  induction P with
  | nil => simp [mulP, evalP, sumR]; grind
  | cons t P ih =>
    simp only [mulP, evalP_append, ih]
    simp only [evalP, sumR, sumR_map, evalMono_addE]
    have : sumR Q (fun s => t.2 * s.2 * (evalMono t.1 a * evalMono s.1 a))
        = (t.2 * evalMono t.1 a) * sumR Q (fun s => s.2 * evalMono s.1 a) := by
      rw [← sumR_mul]; apply sumR_congr; intro x _; grind
    rw [this]; grind

theorem evalP_scaleP (c : R) (P : Poly R) (a : List R) : evalP (scaleP c P) a = c * evalP P a := by
  simp only [evalP, scaleP, sumR_map]
  rw [← sumR_mul]; apply sumR_congr; intro x _; grind


/-! ## Lemme A -/

/-- Tous les termes (de la somme formelle) sont de degré ≥ d. -/
def DegGe (d : Nat) (P : Poly R) : Prop := ∀ t ∈ P, d ≤ degM t.1

omit [Lean.Grind.CommRing R] in
theorem degGe_append {d : Nat} {P Q : Poly R} (hP : DegGe d P) (hQ : DegGe d Q) :
    DegGe d (P ++ Q) := by
  intro t ht; simp at ht; rcases ht with h | h; exact hP t h; exact hQ t h

theorem degGe_mulP {a b : Nat} {P Q : Poly R} (hP : DegGe a P) (hQ : DegGe b Q) :
    DegGe (a + b) (mulP P Q) := by
  induction P with
  | nil => intro t ht; simp [mulP] at ht
  | cons u P ih =>
    intro t ht
    simp only [mulP, List.mem_append, List.mem_map] at ht
    rcases ht with ⟨s, hs, rfl⟩ | h
    · simp only [degM_addE]
      have := hP u (by simp); have := hQ s hs; omega
    · exact ih (fun t ht => hP t (by simp [ht])) t h

omit [Lean.Grind.CommRing R] in
theorem degGe_zero (P : Poly R) : DegGe 0 P := fun _ _ => Nat.zero_le _

theorem degGe_scaleP {d : Nat} (c : R) {P : Poly R} (hP : DegGe d P) : DegGe d (scaleP c P) := by
  intro t ht; simp only [scaleP, List.mem_map] at ht
  obtain ⟨u, hu, rfl⟩ := ht; exact hP u hu

theorem degGe_gen (N k : Nat) (hk : k < N) : DegGe 1 (gen N k : Poly R) := by
  intro t ht; simp [gen] at ht
  rcases ht with rfl | rfl <;> simp [degM_addE, degM_unitE N k hk]

theorem degGe_genProd (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) :
    DegGe ks.length (genProd N ks : Poly R) := by
  induction ks with
  | nil => exact degGe_zero _
  | cons k ks ih =>
    have := degGe_mulP (degGe_gen (R := R) N k (hk k (by simp)))
      (ih (fun j hj => hk j (by simp [hj])))
    simp only [genProd, List.length_cons]
    rw [Nat.add_comm]; exact this

theorem coef_of_degGe {d : Nat} {P : Poly R} (hP : DegGe d P) (e : Mono) (he : degM e < d) :
    coef P e = 0 := by
  apply coef_eq_zero; intro t ht h; have := hP t ht; rw [h] at this; omega

/-- (A3) Seuil : un produit de m générateurs Z_k² − Z_k par un polynôme Q quelconque n'a aucun
monôme de degré < m. Avec m = n + 1 : aucun monôme de degré ≤ n. Les sommes de tels produits
(donc tout I^(n+1)) héritent de la propriété par `degGe_append` et `coef_of_degGe`. -/
theorem seuil (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) (Q : Poly R) (e : Mono)
    (he : degM e < ks.length) : coef (mulP (genProd N ks) Q) e = 0 := by
  have := degGe_mulP (degGe_genProd (R := R) N ks hk) (degGe_zero Q)
  exact coef_of_degGe this e (by omega)

theorem mulP_monoP (P : Poly R) (q : Mono) :
    mulP P (monoP q) = P.map (fun t => (addE t.1 q, t.2 * 1)) := by
  induction P with
  | nil => rfl
  | cons t P ih => rw [mulP, ih]; simp [monoP]

theorem neg_one_pow_sq (k : Nat) : ((-1 : R) ^ k) * ((-1) ^ k) = 1 := by
  induction k with
  | zero => simp [Lean.Grind.Semiring.pow_zero]; grind
  | succ k ih => simp only [Lean.Grind.Semiring.pow_succ]; grind

/-- hom_m(Π_j (Z_(k_j)² − Z_(k_j))) = (−1)^m · Z_(k_1)⋯Z_(k_m), au niveau des listes. -/
theorem hom_genProd (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) :
    hom ks.length (genProd N ks : Poly R) = [(sumE N ks, (-1 : R) ^ ks.length)] := by
  induction ks with
  | nil =>
    simp [hom, genProd, sumE, zeroE, degM_replicate_zero]
    exact (Lean.Grind.Semiring.pow_zero _).symm
  | cons k ks ih =>
    have hkN : k < N := hk k (by simp)
    have ih' := ih (fun j hj => hk j (by simp [hj]))
    have hG := degGe_genProd (R := R) N ks (fun j hj => hk j (by simp [hj]))
    simp only [genProd, gen, mulP, List.append_nil, hom, List.filter_append, List.filter_map,
      List.length_cons]
    have h1 : List.filter ((fun t : Mono × R => decide (degM t.1 = ks.length + 1)) ∘
        (fun s : Mono × R => (addE (addE (unitE N k) (unitE N k)) s.1, 1 * s.2)))
        (genProd N ks) = [] := by
      rw [List.filter_eq_nil_iff]; intro s hs
      have := hG s hs
      simp [degM_addE, degM_unitE N k hkN]; omega
    have h2 : List.filter ((fun t : Mono × R => decide (degM t.1 = ks.length + 1)) ∘
        (fun s : Mono × R => (addE (unitE N k) s.1, -1 * s.2))) (genProd N ks)
        = List.filter (fun t => decide (degM t.1 = ks.length)) (genProd N ks) := by
      apply List.filter_congr; intro s _
      simp [degM_addE, degM_unitE N k hkN]; omega
    rw [h1, h2]
    simp only [hom] at ih'
    rw [ih']
    simp [sumE]
    rw [Lean.Grind.Semiring.pow_succ]; grind

/-- L'élément de I^m de la démonstration (A2) : (−1)^m · Π_j (Z_(k_j)² − Z_(k_j)) · q. -/
def elemA (N : Nat) (ks : List Nat) (q : Mono) : Poly R :=
  scaleP ((-1 : R) ^ ks.length) (mulP (genProd N ks) (monoP q))

theorem degM_sumE (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) :
    degM (sumE N ks) = ks.length := by
  induction ks with
  | nil => simp [sumE, zeroE, degM_replicate_zero]
  | cons k ks ih =>
    simp [sumE, degM_addE, degM_unitE N k (hk k (by simp)), ih (fun j hj => hk j (by simp [hj]))]
    omega

/-- (A1), (A2), (A4) pour un monôme, au niveau des listes. Si α = Z_(k_1)⋯Z_(k_m) · q (indices
pris dans le support de α, avec multiplicité), l'élément elemA — produit de m générateurs de I
par un monôme, multiplié par (−1)^m — a pour composante de degré deg α la liste [(α, 1)]. -/
theorem lemmeA_hom (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) (q : Mono) :
    hom (degM (addE (sumE N ks) q)) (elemA N ks q : Poly R) = [(addE (sumE N ks) q, 1)] := by
  have hlen := degM_sumE N ks hk
  simp only [elemA, scaleP, mulP_monoP, hom, List.filter_map, List.map_map]
  have hf : List.filter ((fun t : Mono × R => decide (degM t.1 = degM (addE (sumE N ks) q))) ∘
        ((fun t : Mono × R => (t.1, (-1 : R) ^ ks.length * t.2)) ∘
          (fun t : Mono × R => (addE t.1 q, t.2 * 1)))) (genProd N ks)
      = List.filter (fun t => decide (degM t.1 = ks.length)) (genProd N ks) := by
    apply List.filter_congr; intro s _
    simp [degM_addE, hlen]
  rw [hf]
  have h := hom_genProd (R := R) N ks hk
  simp only [hom] at h
  rw [h]; simp
  have := neg_one_pow_sq (R := R) ks.length
  grind

/-- (A2), suite : tous les termes de elemA sont de degré ≥ deg α. -/
theorem lemmeA_degGe (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) (q : Mono) :
    DegGe (degM (addE (sumE N ks) q)) (elemA N ks q : Poly R) := by
  rw [degM_addE, degM_sumE N ks hk]
  apply degGe_scaleP
  apply degGe_mulP (degGe_genProd N ks hk)
  intro t ht; simp [monoP] at ht; rw [ht]; exact Nat.le_refl _

/-- Coefficients de la composante homogène : [e] hom_d(P) = [e]P si deg e = d, 0 sinon. -/
theorem coef_hom (d : Nat) (P : Poly R) (e : Mono) :
    coef (hom d P) e = if degM e = d then coef P e else 0 := by
  induction P with
  | nil => simp [hom, coef, sumR]
  | cons t P ih =>
    by_cases h : degM t.1 = d
    · have hf : hom d (t :: P) = t :: hom d P := by simp [hom, h]
      rw [hf]
      have hc : coef (t :: hom d P) e = (if t.1 = e then t.2 else 0) + coef (hom d P) e := rfl
      have hc' : coef (t :: P) e = (if t.1 = e then t.2 else 0) + coef P e := rfl
      rw [hc, hc', ih]
      by_cases he : t.1 = e
      · subst he; simp [h]
      · by_cases hd : degM e = d <;> simp [he, hd] <;> grind
    · have hf : hom d (t :: P) = hom d P := by simp [hom, h]
      rw [hf, ih]
      have hc' : coef (t :: P) e = (if t.1 = e then t.2 else 0) + coef P e := rfl
      rw [hc']
      by_cases he : t.1 = e
      · subst he; simp [h]
      · by_cases hd : degM e = d <;> simp [he, hd] <;> grind

/-- (A1)–(A2) en coefficients : pour tout monôme e, le coefficient de e dans la composante de
degré deg α de elemA vaut 1 si e = α et 0 sinon. -/
theorem lemmeA_coef (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) (q : Mono) (e : Mono) :
    coef (hom (degM (addE (sumE N ks) q)) (elemA N ks q : Poly R)) e
      = if e = addE (sumE N ks) q then 1 else 0 := by
  rw [lemmeA_hom N ks hk q]
  by_cases h : e = addE (sumE N ks) q
  · subst h; simp [coef, sumR]; grind
  · have : ¬ addE (sumE N ks) q = e := fun h' => h h'.symm
    simp [coef, sumR, h, this]; grind

/-! ### Points du cube et annulation des éléments de I -/

/-- Un point du cube : toutes ses coordonnées valent 0 ou 1. -/
def Cube (a : List R) : Prop := ∀ x ∈ a, x = 0 ∨ x = 1

theorem evalMono_replicate_zero (N : Nat) (a : List R) : evalMono (List.replicate N 0) a = 1 := by
  induction N generalizing a with
  | zero => simp [evalMono]
  | succ N ih =>
    cases a with
    | nil => simp [List.replicate, evalMono]
    | cons x a => simp [List.replicate, evalMono, ih, Lean.Grind.Semiring.pow_zero]; grind

theorem evalMono_unitE (N k : Nat) (hk : k < N) (a : List R) (ha : a.length = N) :
    ∃ x ∈ a, evalMono (unitE N k) a = x := by
  induction N generalizing k a with
  | zero => omega
  | succ N ih =>
    cases a with
    | nil => simp at ha
    | cons x a =>
      cases k with
      | zero =>
        refine ⟨x, by simp, ?_⟩
        simp [unitE, evalMono, evalMono_replicate_zero]
        rw [Lean.Grind.Semiring.pow_succ, Lean.Grind.Semiring.pow_zero]; grind
      | succ k =>
        obtain ⟨y, hy, hy'⟩ := ih k (by omega) a (by simpa using ha)
        refine ⟨y, by simp [hy], ?_⟩
        simp [unitE, evalMono, hy', Lean.Grind.Semiring.pow_zero]; grind

/-- Le générateur Z_k² − Z_k s'annule sur le cube. -/
theorem evalP_gen (N k : Nat) (hk : k < N) (a : List R) (ha : a.length = N) (hc : Cube a) :
    evalP (gen N k) a = 0 := by
  obtain ⟨x, hx, hx'⟩ := evalMono_unitE N k hk a ha
  have h01 := hc x hx
  simp only [evalP, gen, sumR, evalMono_addE, hx']
  grind

/-- Tout multiple d'un générateur s'annule sur le cube : c'est l'appartenance à I lue sur les
valeurs. -/
theorem evalP_mul_gen (N k : Nat) (hk : k < N) (Q : Poly R) (a : List R) (ha : a.length = N)
    (hc : Cube a) : evalP (mulP (gen N k) Q) a = 0 := by
  rw [evalP_mulP, evalP_gen N k hk a ha hc]; grind

theorem evalP_elemA (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) (hm : ks ≠ []) (q : Mono)
    (a : List R) (ha : a.length = N) (hc : Cube a) : evalP (elemA N ks q : Poly R) a = 0 := by
  cases ks with
  | nil => exact absurd rfl hm
  | cons k ks =>
    simp only [elemA, evalP_scaleP, evalP_mulP, genProd]
    rw [evalP_gen N k (hk k (by simp)) a ha hc]; grind

/-- (A5), sens réciproque : pour un monôme q, l'élément (Z_k² − Z_k)·q ∈ I est de degré
deg q + 2 et sa composante de degré deg q + 2 est le monôme non multilinéaire Z_k²·q. -/
theorem lemmeA5_hom (N k : Nat) (hk : k < N) (q : Mono) :
    hom (degM q + 2) (mulP (gen N k) (monoP q) : Poly R)
      = [(addE (addE (unitE N k) (unitE N k)) q, 1)] := by
  have h1 : degM (addE (addE (unitE N k) (unitE N k)) q) = degM q + 2 := by
    simp [degM_addE, degM_unitE N k hk]; omega
  have h2 : degM (addE (unitE N k) q) = degM q + 1 := by
    simp [degM_addE, degM_unitE N k hk]; omega
  simp [mulP, gen, monoP, hom, List.filter, h1, h2]
  grind

theorem lemmeA5_degLe (N k : Nat) (hk : k < N) (q : Mono) :
    ∀ t ∈ (mulP (gen N k) (monoP q) : Poly R), degM t.1 ≤ degM q + 2 := by
  intro t ht
  simp [mulP, gen, monoP] at ht
  rcases ht with rfl | rfl <;> simp [degM_addE, degM_unitE N k hk] <;> omega


/-! ## Lemme B -/

/-- Support d'un monôme, comme liste de booléens de même longueur. -/
def supp (e : Mono) : List Bool := e.map (fun k => k != 0)

/-- Monôme multilinéaire de support S. -/
def mlE (S : List Bool) : Mono := S.map (fun b => if b then 1 else 0)

/-- Somme des coefficients de P sur les monômes de support exactement S (membre gauche de B1). -/
def suppSum (P : Poly R) (S : List Bool) : R :=
  sumR P (fun t => if supp t.1 = S then t.2 else 0)

/-- Défaut de repliement δ_S(P) : somme des coefficients des monômes de support S autres que le
monôme multilinéaire. -/
def defect (P : Poly R) (S : List Bool) : R :=
  sumR P (fun t => if supp t.1 = S ∧ t.1 ≠ mlE S then t.2 else 0)

/-- Tous les exposants ont la longueur N (polynôme à N variables). -/
def WF (N : Nat) (P : Poly R) : Prop := ∀ t ∈ P, t.1.length = N

/-- Polynôme multilinéaire : tous les exposants valent 0 ou 1. -/
def Multilin (P : Poly R) : Prop := ∀ t ∈ P, ∀ k ∈ t.1, k ≤ 1

/-- Somme alternée d'inclusion-exclusion sur la face de S : les positions hors de S sont mises
à 0, les positions de S parcourent {0, 1}, avec le signe (−1)^(|S| − |T|). -/
def alt : List Bool → (List R → R) → R
  | [], F => F []
  | false :: S, F => alt S (fun a => F (0 :: a))
  | true :: S, F => alt S (fun a => F (1 :: a)) - alt S (fun a => F (0 :: a))

theorem alt_add (S : List Bool) (F G : List R → R) :
    alt S (fun a => F a + G a) = alt S F + alt S G := by
  induction S generalizing F G with
  | nil => rfl
  | cons s S ih =>
    cases s with
    | false => simp only [alt]; exact ih _ _
    | true => simp only [alt]; rw [ih, ih]; grind

theorem alt_mul (S : List Bool) (c : R) (F : List R → R) :
    alt S (fun a => c * F a) = c * alt S F := by
  induction S generalizing F with
  | nil => rfl
  | cons s S ih =>
    cases s with
    | false => simp only [alt]; exact ih _
    | true => simp only [alt]; rw [ih, ih]; grind

theorem alt_zero (S : List Bool) : alt S (fun _ => (0 : R)) = 0 := by
  have h := alt_mul S (0 : R) (fun _ => 0)
  have h2 : (fun _ : List R => (0 : R) * 0) = (fun _ => 0) := by funext a; grind
  rw [h2] at h; rw [h]; grind

theorem alt_sum {α : Type} (S : List Bool) (l : List α) (g : α → List R → R) :
    alt S (fun a => sumR l (fun t => g t a)) = sumR l (fun t => alt S (g t)) := by
  induction l with
  | nil => simp only [sumR]; exact alt_zero S
  | cons t l ih =>
    simp only [sumR]
    rw [alt_add S (g t) (fun a => sumR l (fun t => g t a)), ih]

theorem one_pow (k : Nat) : (1 : R) ^ k = 1 := by
  induction k with
  | zero => exact Lean.Grind.Semiring.pow_zero _
  | succ k ih => rw [Lean.Grind.Semiring.pow_succ, ih]; grind

/-- Cœur combinatoire : la somme alternée d'un monôme vaut 1 si son support est exactement S,
0 sinon. -/
theorem alt_mono (S : List Bool) (e : Mono) (hl : e.length = S.length) :
    alt S (evalMono (R := R) e) = if supp e = S then 1 else 0 := by
  induction S generalizing e with
  | nil =>
    cases e with
    | nil => simp [alt, evalMono, supp]
    | cons k e => simp at hl
  | cons s S ih =>
    cases e with
    | nil => simp at hl
    | cons k e =>
      have hl' : e.length = S.length := by simpa using hl
      have ih' := ih e hl'
      cases s with
      | false =>
        simp only [alt, evalMono]
        rw [alt_mul S ((0 : R) ^ k) (evalMono e), ih']
        cases k with
        | zero =>
          rw [Lean.Grind.Semiring.pow_zero]
          simp [supp]; grind
        | succ j =>
          rw [Lean.Grind.Semiring.pow_succ]
          simp [supp]; grind
      | true =>
        simp only [alt, evalMono]
        rw [alt_mul S ((1 : R) ^ k) (evalMono e), alt_mul S ((0 : R) ^ k) (evalMono e), ih']
        cases k with
        | zero =>
          rw [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.pow_zero]
          simp [supp]; grind
        | succ j =>
          rw [one_pow, Lean.Grind.Semiring.pow_succ]
          simp [supp]; grind

/-- (B4) sous forme générale : pour tout polynôme P à N variables (sans hypothèse de degré), la
somme alternée de ses valeurs sur la face de S est la somme de ses coefficients de support S. -/
theorem alt_eval (P : Poly R) (S : List Bool) (hP : WF S.length P) :
    alt S (evalP P) = suppSum P S := by
  unfold evalP suppSum
  rw [alt_sum S P (fun t a => t.2 * evalMono t.1 a)]
  apply sumR_congr; intro t ht
  rw [alt_mul, alt_mono S t.1 (hP t ht)]
  by_cases h : supp t.1 = S <;> simp [h] <;> grind

/-- La somme alternée ne lit que des points du cube, de longueur |S|. -/
theorem alt_cube (S : List Bool) (F G : List R → R)
    (h : ∀ a : List R, a.length = S.length → Cube a → F a = G a) : alt S F = alt S G := by
  induction S generalizing F G with
  | nil => exact h [] rfl (by intro x hx; simp at hx)
  | cons s S ih =>
    have h0 : alt S (fun a => F (0 :: a)) = alt S (fun a => G (0 :: a)) := by
      apply ih; intro a ha hc; apply h (0 :: a) (by simp [ha])
      intro x hx; simp at hx; rcases hx with rfl | hx; exact Or.inl rfl; exact hc x hx
    have h1 : alt S (fun a => F (1 :: a)) = alt S (fun a => G (1 :: a)) := by
      apply ih; intro a ha hc; apply h (1 :: a) (by simp [ha])
      intro x hx; simp at hx; rcases hx with rfl | hx; exact Or.inr rfl; exact hc x hx
    cases s with
    | false => simp only [alt]; exact h0
    | true => simp only [alt]; rw [h0, h1]

theorem supp_eq_iff_ml (e : Mono) (S : List Bool) (he : ∀ k ∈ e, k ≤ 1) :
    supp e = S ↔ e = mlE S := by
  induction e generalizing S with
  | nil => cases S <;> simp [supp, mlE]
  | cons k e ih =>
    cases S with
    | nil => simp [supp, mlE]
    | cons s S =>
      have hk : k ≤ 1 := he k (by simp)
      have ih' := ih S (fun j hj => he j (by simp [hj]))
      simp only [supp, mlE, List.map_cons, List.cons.injEq] at ih' ⊢
      constructor
      · rintro ⟨h1, h2⟩; refine ⟨?_, ih'.1 h2⟩
        cases s <;> simp at h1 ⊢ <;> omega
      · rintro ⟨h1, h2⟩; refine ⟨?_, ih'.2 h2⟩
        cases s <;> simp at h1 ⊢ <;> omega

theorem supp_mlE (S : List Bool) : supp (mlE S) = S := by
  induction S with
  | nil => rfl
  | cons s S ih =>
    simp only [supp, mlE, List.map_cons] at ih ⊢; rw [ih]; cases s <;> simp

/-- Pour f multilinéaire, la somme des coefficients de support S est le coefficient du monôme
multilinéaire de support S. -/
theorem suppSum_multilin (f : Poly R) (hf : Multilin f) (S : List Bool) :
    suppSum f S = coef f (mlE S) := by
  unfold suppSum coef
  apply sumR_congr; intro t ht
  have := supp_eq_iff_ml t.1 S (hf t ht)
  by_cases h : t.1 = mlE S
  · simp [h, supp_mlE]
  · have : ¬ supp t.1 = S := fun h' => h (this.1 h')
    simp [h, this]

/-- (B1) Si P et f coïncident sur le cube {0,1}^N (aucune hypothèse de degré sur P) et si f est
multilinéaire, alors pour tout support S la somme des coefficients de P sur les monômes de
support exactement S est le coefficient de f sur le monôme multilinéaire de support S. -/
theorem lemmeB1 (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) :
    suppSum P S = coef f (mlE S) := by
  subst hS
  rw [← alt_eval P S hP, ← suppSum_multilin f hml S, ← alt_eval f S hf]
  exact alt_cube S _ _ hcube

/-- Décomposition : somme de support S = coefficient multilinéaire + défaut. -/
theorem suppSum_split (P : Poly R) (S : List Bool) :
    suppSum P S = coef P (mlE S) + defect P S := by
  unfold suppSum coef defect
  rw [← sumR_add]
  apply sumR_congr; intro t _
  by_cases h : t.1 = mlE S
  · simp [h, supp_mlE]; grind
  · by_cases h' : supp t.1 = S <;> simp [h, h'] <;> grind

/-- (B2), partie degré : un monôme de support S autre que le monôme multilinéaire a un degré
≥ |S| + 1. -/
theorem degre_hors_ml (e : Mono) (S : List Bool) (hs : supp e = S) (hne : e ≠ mlE S) :
    degM (mlE S) + 1 ≤ degM e := by
  induction e generalizing S with
  | nil => subst hs; simp [supp, mlE] at hne
  | cons k e ih =>
    cases S with
    | nil => simp [supp] at hs
    | cons s S =>
      simp only [supp, List.map_cons, List.cons.injEq] at hs
      obtain ⟨hk, he⟩ := hs
      by_cases h' : e = mlE S
      · subst h'
        have hne' : k ≠ (if s then 1 else 0) := by
          intro h; apply hne; simp [mlE, h]
        simp only [mlE, List.map_cons, degM] at *
        cases s <;> simp at hk hne' ⊢ <;> omega
      · have := ih S he h'
        simp only [mlE, List.map_cons, degM] at *
        cases s <;> simp at hk ⊢ <;> omega

/-- (B2) [m_S]P = c_S − δ_S(P), avec c_S le coefficient de f. -/
theorem lemmeB2 (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) :
    coef P (mlE S) = coef f (mlE S) - defect P S := by
  have h1 := lemmeB1 N P f hP hf hml hcube S hS
  rw [suppSum_split] at h1
  rw [← h1]; grind

/-- Le défaut ne porte que sur des monômes de degré ≥ |S| + 1 : il est nul si tous les termes
de P sont de degré ≤ |S|. -/
theorem defect_nul (P : Poly R) (S : List Bool) (hdeg : ∀ t ∈ P, degM t.1 ≤ degM (mlE S)) :
    defect P S = 0 := by
  unfold defect
  rw [sumR_congr P _ (fun _ => 0)]
  · exact sumR_zero P
  · intro t ht
    by_cases h : supp t.1 = S ∧ t.1 ≠ mlE S
    · have := degre_hors_ml t.1 S h.1 h.2; have := hdeg t ht; omega
    · simp [h]

/-- (B3) Si deg P ≤ |S| (ou plus généralement si δ_S(P) = 0), la case S de P est juste. -/
theorem lemmeB3 (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) (hdef : defect P S = 0) :
    coef P (mlE S) = coef f (mlE S) := by
  rw [lemmeB2 N P f hP hf hml hcube S hS, hdef]; grind

theorem lemmeB3_deg (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) (hdeg : ∀ t ∈ P, degM t.1 ≤ degM (mlE S)) :
    coef P (mlE S) = coef f (mlE S) :=
  lemmeB3 N P f hP hf hml hcube S hS (defect_nul P S hdeg)

/-- (B4) La somme de B1 se lit sur les seules valeurs de P sur le cube. -/
theorem lemmeB4 (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) :
    alt S (evalP P) = coef f (mlE S) := by
  subst hS; rw [alt_eval P S hP]; exact lemmeB1 S.length P f hP hf hml hcube S rfl

/-- (A5) Un élément g de degré formel ≤ |S| qui s'annule sur le cube a une case S nulle. -/
theorem lemmeA5 (N : Nat) (g : Poly R) (hg : WF N g)
    (hzero : ∀ a : List R, a.length = N → Cube a → evalP g a = 0)
    (S : List Bool) (hS : S.length = N) (hdeg : ∀ t ∈ g, degM t.1 ≤ degM (mlE S)) :
    coef g (mlE S) = 0 := by
  have := lemmeB3_deg N g [] hg (by intro t ht; simp at ht) (by intro t ht; simp at ht)
    (by intro a ha hc; rw [hzero a ha hc]; rfl) S hS hdeg
  rw [this]; rfl


/-! ## Témoins -/

/-- Toutes les listes de n booléens (les indices x ∈ {0,1}ⁿ). -/
def xs : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (xs n).flatMap (fun x => [false :: x, true :: x])

/-- Support S_x de la case x du motif, sur les 2n variables ordonnées
Z_(1,0), Z_(1,1), Z_(2,0), Z_(2,1), … : la position 2(i−1) + b porte Z_(i,b). -/
def Sx (x : List Bool) : List Bool := x.flatMap (fun b => if b then [false, true] else [true, false])

/-- f_n = Σ_x c_x m_x, avec m_x = mlE (Sx x). -/
def fPoly (n : Nat) (c : List Bool → R) : Poly R := (xs n).map (fun x => (mlE (Sx x), c x))

/-- Tous les points de {0,1}^N. -/
def cubePts : Nat → List (List R)
  | 0 => [[]]
  | N + 1 => (cubePts N).flatMap (fun a => [0 :: a, 1 :: a])

/-- Double l'exposant de la variable k : c'est l'effet sur le polynôme du remplacement de la
porte d'entrée Z_k par la porte Z_k · Z_k. -/
def dbl : Nat → Mono → Mono
  | _, [] => []
  | 0, a :: l => (2 * a) :: l
  | k + 1, a :: l => a :: dbl k l

def sqVar (k : Nat) (P : Poly R) : Poly R := P.map (fun t => (dbl k t.1, t.2))

theorem pow_cube (x : R) (h : x = 0 ∨ x = 1) (a : Nat) : x ^ (2 * a) = x ^ a := by
  rcases h with rfl | rfl
  · cases a with
    | zero => rfl
    | succ a =>
      rw [show 2 * (a + 1) = (2 * a + 1) + 1 by omega, Lean.Grind.Semiring.pow_succ,
        Lean.Grind.Semiring.pow_succ]; grind
  · rw [one_pow, one_pow]

theorem evalMono_dbl (k : Nat) (e : Mono) (a : List R) (hc : Cube a) :
    evalMono (dbl k e) a = evalMono e a := by
  induction e generalizing k a with
  | nil => cases k <;> rfl
  | cons m e ih =>
    cases a with
    | nil => cases k <;> rfl
    | cons x a =>
      have hx : x = 0 ∨ x = 1 := hc x (by simp)
      have ha : Cube a := fun y hy => hc y (by simp [hy])
      cases k with
      | zero => simp only [dbl, evalMono]; rw [pow_cube x hx]
      | succ k => simp only [dbl, evalMono]; rw [ih k a ha]

/-- T1 et C0 sont fonctionnels : remplacer une entrée par son carré ne change aucune valeur
sur le cube (pour tout n, toute table c, tout anneau commutatif). -/
theorem sqVar_fonctionnel (k : Nat) (P : Poly R) (a : List R) (hc : Cube a) :
    evalP (sqVar k P) a = evalP P a := by
  unfold evalP sqVar; rw [sumR_map]
  apply sumR_congr; intro t _; simp only; rw [evalMono_dbl k t.1 a hc]

/-- T2, forme générale : pour tout polynôme C à N variables, toute variable Z_k et tout monôme
q, le circuit C + (Z_k² − Z_k)·q coïncide avec C sur le cube, et son coefficient sur le monôme
α = Z_k·q vaut celui de C moins 1. -/
theorem temoinT2_general (N k : Nat) (hk : k < N) (C : Poly R) (q : Mono) :
    (∀ a : List R, a.length = N → Cube a →
        evalP (C ++ mulP (gen N k) (monoP q)) a = evalP C a) ∧
    coef (C ++ mulP (gen N k) (monoP q)) (addE (unitE N k) q)
      = coef C (addE (unitE N k) q) - 1 := by
  constructor
  · intro a ha hc
    rw [evalP_append, evalP_mul_gen N k hk _ a ha hc]; grind
  · rw [coef_append]
    have hd : addE (addE (unitE N k) (unitE N k)) q ≠ addE (unitE N k) q := by
      intro h
      have := congrArg degM h
      simp [degM_addE, degM_unitE N k hk] at this
    simp [coef, mulP, gen, monoP, sumR, hd]
    grind

/-- Sur un anneau non nul, la case ainsi modifiée est fausse. -/
theorem case_fausse (c : R) (h : (1 : R) ≠ 0) : c - 1 ≠ c := by
  intro h'; apply h
  have : (1 : R) = c - (c - 1) := by grind
  rw [this, h']; grind
/-! ### Calculs décidables pour n = 2 et n = 3 -/

/-- Table d'essai sur ℤ : c_x = 1 + (entier codé par x), tous non nuls. -/
def cZ (x : List Bool) : Int := 1 + x.foldr (fun b acc => 2 * acc + if b then 1 else 0) 0

/-- Table d'essai sur 𝔽₂ = Fin 2 : c_x = 1 (impair) partout. -/
def cF2 (_ : List Bool) : Fin 2 := 1

/-- Monôme q = Z_(2,0)⋯Z_(n,0) (T2) : exposants [0,0,1,0,1,0,…]. -/
def qT2 (n : Nat) : Mono := 0 :: 0 :: mlE (Sx (List.replicate (n - 1) false))

/-- Monôme q = Z_(2,0)⋯Z_(n−1,0) (T3) : exposants [0,0,1,0,…,1,0,0,0]. -/
def qT3 (n : Nat) : Mono := 0 :: 0 :: mlE (Sx (List.replicate (n - 2) false)) ++ [0, 0]

def T1 (n : Nat) (c : List Bool → R) : Poly R := sqVar 0 (fPoly n c)
def C0 (n : Nat) (c : List Bool → R) : Poly R := sqVar 1 (sqVar 0 (fPoly n c))
def T2 (n : Nat) (c : List Bool → R) : Poly R := fPoly n c ++ mulP (gen (2 * n) 0) (monoP (qT2 n))
def T3 (n : Nat) (c : List Bool → R) : Poly R := fPoly n c ++ mulP (gen (2 * n) 0) (monoP (qT3 n))

/-- Justesse de P sur tout le cube {0,1}^(2n), par calcul. -/
def juste [DecidableEq R] (n : Nat) (c : List Bool → R) (P : Poly R) : Bool :=
  (cubePts (2 * n)).all (fun a => decide (evalP P a = evalP (fPoly n c) a))

/-- Les cases du motif de P sont celles que donne g. -/
def motif [DecidableEq R] (n : Nat) (P : Poly R) (g : List Bool → R) : Bool :=
  (xs n).all (fun x => decide (coef P (mlE (Sx x)) = g x))


/-! # Partie nouvelle du cycle 94 -/

/-! ## Sommes indexées, binomiaux, entiers dans R -/

/-- sumN m f = f 0 + ⋯ + f (m − 1). -/
def sumN : Nat → (Nat → R) → R
  | 0, _ => 0
  | m + 1, f => sumN m f + f m

theorem sumN_congr (m : Nat) (f g : Nat → R) (h : ∀ l, l < m → f l = g l) :
    sumN m f = sumN m g := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [sumN]
    rw [ih (fun l hl => h l (by omega)), h m (by omega)]

theorem sumN_zero (m : Nat) (f : Nat → R) (h : ∀ l, l < m → f l = 0) : sumN m f = 0 := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [sumN]; rw [ih (fun l hl => h l (by omega)), h m (by omega)]; grind

theorem sumN_add (m : Nat) (f g : Nat → R) :
    sumN m (fun l => f l + g l) = sumN m f + sumN m g := by
  induction m with
  | zero => simp only [sumN]; grind
  | succ m ih => simp only [sumN, ih]; grind

theorem sumN_succ' (m : Nat) (f : Nat → R) :
    sumN (m + 1) f = f 0 + sumN m (fun l => f (l + 1)) := by
  induction m with
  | zero => simp only [sumN]; grind
  | succ m ih =>
    rw [sumN, ih]; simp only [sumN]; grind

theorem sumN_trunc (M M' : Nat) (f : Nat → R) (h : ∀ l, M ≤ l → f l = 0) (hM : M ≤ M') :
    sumN M' f = sumN M f := by
  obtain ⟨d, rfl⟩ : ∃ d, M' = M + d := ⟨M' - M, by omega⟩
  clear hM
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [show M + (d + 1) = (M + d) + 1 by omega, sumN, ih, h (M + d) (by omega)]; grind

/-- Coefficients binomiaux, par la règle de Pascal. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

theorem binom_eq_zero : ∀ n k : Nat, n < k → binom n k = 0
  | _, 0, h => absurd h (Nat.not_lt_zero _)
  | 0, _ + 1, _ => rfl
  | n + 1, k + 1, h => by
    rw [binom, binom_eq_zero n k (by omega), binom_eq_zero n (k + 1) (by omega)]

/-- L'image d'un entier naturel dans l'anneau R. -/
def natR : Nat → R
  | 0 => 0
  | m + 1 => natR m + 1

theorem natR_add (a b : Nat) : natR (R := R) (a + b) = natR a + natR b := by
  induction b with
  | zero => simp only [Nat.add_zero, natR]; grind
  | succ b ih => rw [← Nat.add_assoc, natR, ih, natR]; grind

/-- Pascal pour les sommes pondérées. -/
theorem pascal_sum (N : Nat) (h : Nat → R) :
    sumN (N + 2) (fun l => natR (binom (N + 1) l) * h l)
      = sumN (N + 1) (fun l => natR (binom N l) * h l)
        + sumN (N + 1) (fun l => natR (binom N l) * h (l + 1)) := by
  rw [sumN_succ' (N + 1)]
  have e1 : sumN (N + 1) (fun l => natR (R := R) (binom (N + 1) (l + 1)) * h (l + 1))
      = sumN (N + 1) (fun l => natR (binom N l) * h (l + 1))
        + sumN (N + 1) (fun l => natR (binom N (l + 1)) * h (l + 1)) := by
    rw [← sumN_add]; apply sumN_congr; intro l _; simp only [binom, natR_add]; grind
  have e2 : sumN (N + 1) (fun l => natR (R := R) (binom N (l + 1)) * h (l + 1))
      = sumN N (fun l => natR (binom N (l + 1)) * h (l + 1)) := by
    rw [sumN, binom_eq_zero N (N + 1) (by omega)]; simp only [natR]; grind
  have e3 := sumN_succ' N (fun l => natR (R := R) (binom N l) * h l)
  rw [e1, e2, e3]; simp only [binom, natR]; grind

/-! ## Blocs d'un monôme

Le monôme à 2n variables est la liste [a₁, b₁, a₂, b₂, …] : le bloc i (compté à partir de 0)
porte les exposants (a, b) de Z_(i,0) et Z_(i,1). -/

def getBlk : Nat → Mono → Nat × Nat
  | 0, a :: b :: _ => (a, b)
  | i + 1, _ :: _ :: r => getBlk i r
  | _, _ => (0, 0)

/-- Remplace les exposants du bloc i par (u, v). -/
def setBlk : Nat → Nat → Nat → Mono → Mono
  | 0, u, v, _ :: _ :: r => u :: v :: r
  | i + 1, u, v, a :: b :: r => a :: b :: setBlk i u v r
  | _, _, _, e => e

/-- Ajoute (u, v) aux exposants du bloc i (produit par Z_(i,0)^u Z_(i,1)^v). -/
def addBlk : Nat → Nat → Nat → Mono → Mono
  | 0, u, v, a :: b :: r => (a + u) :: (b + v) :: r
  | i + 1, u, v, a :: b :: r => a :: b :: addBlk i u v r
  | _, _, _, e => e

theorem addBlk_setBlk (i u v : Nat) (e : Mono) : addBlk i u v (setBlk i 0 0 e) = setBlk i u v e := by
  induction i generalizing e with
  | zero => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk, addBlk]
  | succ i ih => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk, addBlk, ih]

/-! ## L'opérateur de pliage Φ_i, défini par spécialisations -/

/-- Spécialisation P|_(i←(u,v)) : Z_(i,0) ↦ u, Z_(i,1) ↦ v, terme à terme
(le monôme perd son bloc i, le coefficient est multiplié par u^a · v^b). -/
def spec (i : Nat) (u v : R) (P : Poly R) : Poly R :=
  P.map (fun t => (setBlk i 0 0 t.1, t.2 * (u ^ (getBlk i t.1).1 * v ^ (getBlk i t.1).2)))

/-- Produit par la variable Z_(i,0) (b = false) ou Z_(i,1) (b = true). -/
def mulZ (i : Nat) (b : Bool) (P : Poly R) : Poly R :=
  P.map (fun t => (addBlk i (if b then 0 else 1) (if b then 1 else 0) t.1, t.2))

/-- Φ_i(P) = Z_(i,0)·(P|_(i←(1,0)) − P|_(i←(0,0))) + Z_(i,1)·(P|_(i←(0,1)) − P|_(i←(0,0))). -/
def phi (i : Nat) (P : Poly R) : Poly R :=
  mulZ i false (spec i 1 0 P ++ scaleP (-1) (spec i 0 0 P)) ++
  mulZ i true (spec i 0 1 P ++ scaleP (-1) (spec i 0 0 P))

def optF (F : Mono → R) : Option Mono → R
  | none => 0
  | some e => F e

/-- Un opérateur Op est « représenté » par g : Mono → Option Mono s'il envoie chaque monôme
Z^e sur Z^(g e) (ou sur 0 si g e = none), linéairement. La forme avec une fonctionnelle F
quelconque contient la linéarité et se compose. -/
def Rep (Op : Poly R → Poly R) (g : Mono → Option Mono) : Prop :=
  ∀ (P : Poly R) (F : Mono → R),
    sumR (Op P) (fun t => t.2 * F t.1) = sumR P (fun t => t.2 * optF F (g t.1))

theorem rep_comp {A B : Poly R → Poly R} {ga gb : Mono → Option Mono} (hA : Rep A ga)
    (hB : Rep B gb) : Rep (fun P => A (B P)) (fun e => (gb e).bind ga) := by
  intro P F
  show sumR (A (B P)) _ = _
  rw [hA (B P) F, hB P (fun e => optF F (ga e))]
  apply sumR_congr; intro t _
  cases h : gb t.1 with
  | none => simp [optF, h]
  | some e => simp [optF, h]

/-- Le résultat du pliage d'un bloc, sur un monôme. -/
def foldOne (i : Nat) (e : Mono) : Option Mono :=
  if 1 ≤ (getBlk i e).1 ∧ (getBlk i e).2 = 0 then some (setBlk i 1 0 e)
  else if (getBlk i e).1 = 0 ∧ 1 ≤ (getBlk i e).2 then some (setBlk i 0 1 e) else none

theorem zero_pow' (k : Nat) : (0 : R) ^ k = if k = 0 then 1 else 0 := by
  cases k with
  | zero => rw [if_pos rfl]; exact Lean.Grind.Semiring.pow_zero _
  | succ k => rw [Lean.Grind.Semiring.pow_succ]; simp only [Nat.succ_ne_zero, if_false]; grind

theorem rep_phi (i : Nat) : Rep (phi (R := R) i) (foldOne i) := by
  intro P F
  simp only [phi, mulZ, spec, scaleP, List.map_append, List.map_map, sumR_append, sumR_map,
    Function.comp_def]
  rw [← sumR_add, ← sumR_add, ← sumR_add]
  apply sumR_congr; intro t _
  simp only [addBlk_setBlk, foldOne]
  rcases t with ⟨e, c⟩
  simp only
  rcases getBlk i e with ⟨a, b⟩
  simp only
  rw [one_pow, one_pow, zero_pow' a, zero_pow' b]
  by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> simp [ha, hb, optF] <;> grind

/-- Indicatrice d'un monôme. -/
def ind (e0 : Mono) : Mono → R := fun e => if e = e0 then 1 else 0

theorem coef_eq_ind (P : Poly R) (e0 : Mono) : coef P e0 = sumR P (fun t => t.2 * ind e0 t.1) := by
  unfold coef; apply sumR_congr; intro t _
  by_cases h : t.1 = e0 <;> simp [ind, h] <;> grind

theorem coef_rep {Op : Poly R → Poly R} {g : Mono → Option Mono} (h : Rep Op g) (P : Poly R)
    (e0 : Mono) : coef (Op P) e0 = sumR P (fun t => t.2 * optF (ind e0) (g t.1)) := by
  rw [coef_eq_ind, h]

/-- Linéarité d'un opérateur représenté (somme et produit par un scalaire). -/
theorem rep_lineaire {Op : Poly R → Poly R} {g : Mono → Option Mono} (h : Rep Op g)
    (P Q : Poly R) (c : R) (e0 : Mono) :
    coef (Op (P ++ Q)) e0 = coef (Op P) e0 + coef (Op Q) e0 ∧
    coef (Op (scaleP c P)) e0 = c * coef (Op P) e0 := by
  constructor
  · rw [coef_rep h, coef_rep h, coef_rep h, sumR_append]
  · rw [coef_rep h, coef_rep h, scaleP, sumR_map, ← sumR_mul]
    apply sumR_congr; intro t _; grind

/-- **Lemme P1** (action d'un pliage de bloc sur un monôme c·Z^e). Avec (a, b) les exposants
du bloc i de e : si a ≥ 1 et b = 0, le résultat est c·Z^e avec le bloc remplacé par (1, 0) ;
si a = 0 et b ≥ 1, par (0, 1) ; sinon (bloc vide ou mixte) le résultat est nul. -/
theorem lemmeP1 (i : Nat) (e e' : Mono) (c : R) :
    coef (phi i [(e, c)]) e' =
      if 1 ≤ (getBlk i e).1 ∧ (getBlk i e).2 = 0 then (if setBlk i 1 0 e = e' then c else 0)
      else if (getBlk i e).1 = 0 ∧ 1 ≤ (getBlk i e).2 then (if setBlk i 0 1 e = e' then c else 0)
      else 0 := by
  rw [coef_rep (rep_phi i)]
  simp only [sumR, foldOne]
  by_cases h1 : (1 ≤ (getBlk i e).1 ∧ (getBlk i e).2 = 0)
  · rw [if_pos h1, if_pos h1]
    by_cases h3 : setBlk i 1 0 e = e' <;> simp [optF, ind, h3] <;> grind
  · rw [if_neg h1, if_neg h1]
    by_cases h2 : ((getBlk i e).1 = 0 ∧ 1 ≤ (getBlk i e).2)
    · rw [if_pos h2, if_pos h2]
      by_cases h3 : setBlk i 0 1 e = e' <;> simp [optF, ind, h3] <;> grind
    · rw [if_neg h2, if_neg h2]; simp [optF]; grind

/-! ### Commutation des pliages -/

theorem getBlk_setBlk_ne (i j u v : Nat) (e : Mono) (h : i ≠ j) :
    getBlk i (setBlk j u v e) = getBlk i e := by
  induction i generalizing j e with
  | zero =>
    cases j with
    | zero => exact absurd rfl h
    | succ j => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk, getBlk]
  | succ i ih =>
    cases j with
    | zero => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk, getBlk]
    | succ j =>
      rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩
      · simp [setBlk, getBlk]
      · simp [setBlk, getBlk]
      · simp [setBlk, getBlk, ih j r (by omega)]

theorem setBlk_comm (i j u v u' v' : Nat) (e : Mono) (h : i ≠ j) :
    setBlk i u v (setBlk j u' v' e) = setBlk j u' v' (setBlk i u v e) := by
  induction i generalizing j e with
  | zero =>
    cases j with
    | zero => exact absurd rfl h
    | succ j => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk]
  | succ i ih =>
    cases j with
    | zero => rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩ <;> simp [setBlk]
    | succ j =>
      rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩
      · simp [setBlk]
      · simp [setBlk]
      · simp [setBlk, ih j r (by omega)]

theorem foldOne_setBlk (i j u v : Nat) (e : Mono) (h : i ≠ j) :
    foldOne i (setBlk j u v e) = (foldOne i e).map (setBlk j u v) := by
  unfold foldOne; rw [getBlk_setBlk_ne i j u v e h]
  (repeat' split) <;> simp [setBlk_comm i j _ _ u v e h]

theorem foldOne_form (i : Nat) (e : Mono) :
    foldOne i e = none ∨ ∃ u v, foldOne i e = some (setBlk i u v e) := by
  unfold foldOne; (repeat' split) <;> simp <;> exact ⟨_, _, rfl⟩

theorem foldOne_comm (i j : Nat) (e : Mono) (h : i ≠ j) :
    (foldOne j e).bind (foldOne i) = (foldOne i e).bind (foldOne j) := by
  have h' : j ≠ i := fun hh => h hh.symm
  rcases foldOne_form j e with hj | ⟨u, v, hj⟩ <;> rcases foldOne_form i e with hi | ⟨u', v', hi⟩ <;>
    simp [hj, hi, foldOne_setBlk i j _ _ e h, foldOne_setBlk j i _ _ e h', setBlk_comm i j _ _ _ _ e h]

/-- Les Φ_i commutent deux à deux (égalité de tous les coefficients). -/
theorem phi_comm (i j : Nat) (h : i ≠ j) (P : Poly R) (e0 : Mono) :
    coef (phi i (phi j P)) e0 = coef (phi j (phi i P)) e0 := by
  rw [coef_rep (rep_comp (rep_phi i) (rep_phi j)), coef_rep (rep_comp (rep_phi j) (rep_phi i))]
  apply sumR_congr; intro t _
  rw [foldOne_comm i j t.1 h]

/-! ## Φ_J = Π_{i ∈ J} Φ_i et sa description bloc par bloc -/

def goPhi : Nat → List Bool → Poly R → Poly R
  | _, [], P => P
  | i, j :: J, P => goPhi (i + 1) J (if j then phi i P else P)

/-- Φ_J, pour J ⊆ {0, …, n − 1} donné par sa liste indicatrice de longueur n. -/
def phiJ (J : List Bool) (P : Poly R) : Poly R := goPhi 0 J P

def foldGo : Nat → List Bool → Mono → Option Mono
  | _, [], e => some e
  | i, j :: J, e => (if j then foldOne i e else some e).bind (foldGo (i + 1) J)

theorem rep_goPhi (i : Nat) (J : List Bool) : Rep (goPhi (R := R) i J) (foldGo i J) := by
  induction J generalizing i with
  | nil => intro P F; simp [goPhi, foldGo, optF]
  | cons j J ih =>
    cases j with
    | false =>
      intro P F; simp only [goPhi, foldGo, if_false, Bool.false_eq_true]
      rw [ih (i + 1) P F]; simp [Option.bind]
    | true =>
      intro P F
      have := rep_comp (ih (i + 1)) (rep_phi (R := R) i) P F
      simpa [goPhi, foldGo] using this

/-- Pas d'un bloc : j = false laisse le bloc ; j = true le plie. -/
def stepB : Bool → Nat → Nat → Option (Nat × Nat)
  | false, a, b => some (a, b)
  | true, a, b => if 1 ≤ a ∧ b = 0 then some (1, 0) else if a = 0 ∧ 1 ≤ b then some (0, 1) else none

def foldJ : List Bool → Mono → Option Mono
  | [], e => some e
  | j :: J, a :: b :: r => (stepB j a b).bind (fun ab => (foldJ J r).map (fun r' => ab.1 :: ab.2 :: r'))
  | _ :: _, _ => none

theorem foldOne_succ (i a b : Nat) (r : Mono) :
    foldOne (i + 1) (a :: b :: r) = (foldOne i r).map (fun r' => a :: b :: r') := by
  unfold foldOne; simp only [getBlk, setBlk]; (repeat' split) <;> simp_all

theorem foldOne_zero (a b : Nat) (r : Mono) :
    foldOne 0 (a :: b :: r) = (stepB true a b).map (fun ab => ab.1 :: ab.2 :: r) := by
  unfold foldOne; simp only [getBlk, setBlk, stepB]; (repeat' split) <;> simp_all

theorem foldGo_succ (J : List Bool) (i a b : Nat) (r : Mono) :
    foldGo (i + 1) J (a :: b :: r) = (foldGo i J r).map (fun r' => a :: b :: r') := by
  induction J generalizing i r with
  | nil => simp [foldGo]
  | cons j J ih =>
    cases j with
    | false => simp [foldGo, ih (i + 1) r]
    | true =>
      simp only [foldGo, if_true, foldOne_succ]
      cases foldOne i r with
      | none => simp
      | some r' => simp [ih (i + 1) r']

theorem foldGo_foldJ (J : List Bool) (e : Mono) (he : e.length = 2 * J.length) :
    foldGo 0 J e = foldJ J e := by
  induction J generalizing e with
  | nil => simp [foldGo, foldJ]
  | cons j J ih =>
    rcases e with _ | ⟨a, _ | ⟨b, r⟩⟩
    · simp at he <;> omega
    · simp at he; omega
    · have hr : r.length = 2 * J.length := by simp at he; omega
      cases j with
      | false => simp [foldGo, foldJ, stepB, foldGo_succ, ih r hr]
      | true =>
        simp only [foldGo, if_true, foldOne_zero, foldJ]
        cases stepB true a b with
        | none => simp
        | some ab => simp [foldGo_succ, ih r hr]

theorem coef_phiJ (n : Nat) (J : List Bool) (hJ : J.length = n) (P : Poly R) (hP : WF (2 * n) P)
    (e0 : Mono) : coef (phiJ J P) e0 = sumR P (fun t => t.2 * optF (ind e0) (foldJ J t.1)) := by
  rw [phiJ, coef_rep (rep_goPhi 0 J)]
  apply sumR_congr; intro t ht
  rw [foldGo_foldJ J t.1 (by rw [hP t ht, hJ])]

/-! ## Le pliage tronqué Q_k -/

/-- Toutes les parties de {0, …, n − 1}, comme listes indicatrices. -/
def subs : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (subs n).flatMap (fun J => [false :: J, true :: J])

def cnt : List Bool → Nat
  | [] => 0
  | b :: J => (if b then 1 else 0) + cnt J

theorem length_of_mem_subs (n : Nat) (J : List Bool) (h : J ∈ subs n) : J.length = n := by
  induction n generalizing J with
  | zero => simp [subs] at h; subst h; rfl
  | succ n ih =>
    simp only [subs, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false] at h
    obtain ⟨J', hJ', rfl | rfl⟩ := h <;> simp [ih J' hJ']

theorem sumR_flatMap {α β : Type} (L : List α) (g : α → List β) (f : β → R) :
    sumR (L.flatMap g) f = sumR L (fun x => sumR (g x) f) := by
  induction L with
  | nil => rfl
  | cons a L ih => rw [List.flatMap_cons, sumR_append, ih]; rfl

theorem sumR_subs_succ (n : Nat) (f : List Bool → R) :
    sumR (subs (n + 1)) f = sumR (subs n) (fun J => f (false :: J) + f (true :: J)) := by
  rw [subs, sumR_flatMap]; apply sumR_congr; intro J _; simp only [sumR]; grind

theorem sumR_comm {α β : Type} (L : List α) (P : List β) (F : α → β → R) :
    sumR L (fun J => sumR P (fun t => F J t)) = sumR P (fun t => sumR L (fun J => F J t)) := by
  induction L with
  | nil => simp only [sumR]; exact (sumR_zero P).symm
  | cons a L ih => simp only [sumR]; rw [ih, ← sumR_add]

theorem coef_flatMap {α : Type} (L : List α) (g : α → Poly R) (e : Mono) :
    coef (L.flatMap g) e = sumR L (fun x => coef (g x) e) := by
  unfold coef; rw [sumR_flatMap]

theorem coef_scaleP (c : R) (P : Poly R) (e : Mono) : coef (scaleP c P) e = c * coef P e := by
  unfold coef scaleP; rw [sumR_map, ← sumR_mul]; apply sumR_congr; intro t _
  by_cases h : t.1 = e <;> simp [h]; grind

/-- Q_k(P) = Σ_{J ⊆ [n], |J| ≤ k} w_{|J|} · Φ_J(P). -/
def Qk (n k : Nat) (w : Nat → R) (P : Poly R) : Poly R :=
  (subs n).flatMap (fun J => if cnt J ≤ k then scaleP (w (cnt J)) (phiJ J P) else [])

/-- Le système triangulaire (★) : Σ_{m=j}^{k} C(n − j, m − j) · w_m = 1 pour j = 0, …, k
(écrit avec m = j + l). -/
def Star (n k : Nat) (w : Nat → R) : Prop :=
  ∀ j, j ≤ k → sumN (k + 1 - j) (fun l => natR (binom (n - j) l) * w (j + l)) = 1

/-- Blocs en excès : J₀(β) marque les blocs d'exposant total ≥ 2 ; exc β = |J₀(β)|. -/
def J0 : Mono → List Bool
  | a :: b :: r => decide (2 ≤ a + b) :: J0 r
  | _ => []

def exc (e : Mono) : Nat := cnt (J0 e)

theorem exc_le (n : Nat) (r : Mono) (hr : r.length = 2 * n) : exc r ≤ n := by
  induction n generalizing r with
  | zero => cases r with
    | nil => simp [exc, J0, cnt]
    | cons a r => simp at hr
  | succ n ih =>
    rcases r with _ | ⟨a, _ | ⟨b, r⟩⟩
    · simp at hr <;> omega
    · simp at hr; omega
    · have := ih r (by simp at hr; omega)
      simp only [exc, J0, cnt] at this ⊢
      split <;> omega

/-! ### Le comptage combinatoire -/

theorem Sx_cons (xb : Bool) (x : List Bool) :
    Sx (xb :: x) = (if xb then [false, true] else [true, false]) ++ Sx x := by
  simp [Sx]

theorem mlE_Sx_cons (xb : Bool) (x : List Bool) :
    mlE (Sx (xb :: x)) = (if xb then 0 else 1) :: (if xb then 1 else 0) :: mlE (Sx x) := by
  cases xb <;> simp [Sx, mlE]

theorem supp_Sx_cons (p q : Nat) (r : Mono) (xb : Bool) (x : List Bool) :
    supp (p :: q :: r) = Sx (xb :: x) ↔ ((p != 0) = !xb ∧ (q != 0) = xb ∧ supp r = Sx x) := by
  rw [Sx_cons]; cases xb <;> simp [supp]

theorem optF_cons (b0 b1 : Nat) (m' : Mono) (j : Bool) (p q : Nat) (J : List Bool) (r : Mono) :
    optF (R := R) (ind (b0 :: b1 :: m'))
        ((stepB j p q).bind (fun ab => (foldJ J r).map (fun r' => ab.1 :: ab.2 :: r')))
      = (if stepB j p q = some (b0, b1) then 1 else 0) * optF (ind m') (foldJ J r) := by
  cases stepB j p q with
  | none => simp [optF]; grind
  | some ab =>
    rcases ab with ⟨a', b'⟩
    cases foldJ J r with
    | none => simp [optF]; grind
    | some r' =>
      simp only [Option.bind_some, Option.map_some, optF, ind, List.cons.injEq, Option.some.injEq,
        Prod.mk.injEq]
      by_cases h1 : a' = b0 <;> by_cases h2 : b' = b1 <;> by_cases h3 : r' = m' <;> simp [h1, h2, h3] <;> grind

/-- Classification d'un bloc (p, q) face à la case x_i = xb : bloc unité (exactement la
variable de m_x), bloc en excès (bonne variable, exposant ≥ 2), ou mauvais bloc. -/
theorem blk_class (p q : Nat) (xb : Bool) :
    (stepB false p q = some (if xb then 0 else 1, if xb then 1 else 0) ∧
      stepB true p q = some (if xb then 0 else 1, if xb then 1 else 0) ∧
      ((p != 0) = !xb ∧ (q != 0) = xb) ∧ decide (2 ≤ p + q) = false) ∨
    (stepB false p q ≠ some (if xb then 0 else 1, if xb then 1 else 0) ∧
      stepB true p q = some (if xb then 0 else 1, if xb then 1 else 0) ∧
      ((p != 0) = !xb ∧ (q != 0) = xb) ∧ decide (2 ≤ p + q) = true) ∨
    (stepB false p q ≠ some (if xb then 0 else 1, if xb then 1 else 0) ∧
      stepB true p q ≠ some (if xb then 0 else 1, if xb then 1 else 0) ∧
      ¬((p != 0) = !xb ∧ (q != 0) = xb)) := by
  cases xb <;> simp only [stepB, Bool.false_eq_true, if_true, if_false, Bool.not_false, Bool.not_true] <;>
    (repeat' split) <;> simp <;> omega

/-- **Comptage.** Pour un monôme β à 2n variables et une case x :
Σ_{J ⊆ [n]} g(|J|) · [Φ_J(Z^β) = m_x] vaut, si supp β = S_x, Σ_l C(n − a, l) g(a + l) avec
a = |J₀(β)| (les J qui conviennent sont exactement les J ⊇ J₀(β)), et 0 sinon. -/
theorem comptage (n : Nat) (β : Mono) (x : List Bool) (hβ : β.length = 2 * n) (hx : x.length = n)
    (g : Nat → R) :
    sumR (subs n) (fun J => g (cnt J) * optF (ind (mlE (Sx x))) (foldJ J β))
      = if supp β = Sx x then
          sumN (n - exc β + 1) (fun l => natR (binom (n - exc β) l) * g (exc β + l))
        else 0 := by
  induction n generalizing β x g with
  | zero =>
    have hb : β = [] := List.eq_nil_of_length_eq_zero hβ
    have hx' : x = [] := List.eq_nil_of_length_eq_zero hx
    subst hb hx'
    simp [subs, sumR, foldJ, optF, ind, Sx, mlE, supp, exc, J0, cnt, sumN, binom, natR]
    grind
  | succ n ih =>
    rcases β with _ | ⟨p, _ | ⟨q, r⟩⟩
    · simp at hβ <;> omega
    · simp at hβ; omega
    rcases x with _ | ⟨xb, x'⟩
    · simp at hx
    have hr : r.length = 2 * n := by simp at hβ; omega
    have hx' : x'.length = n := by simpa using hx
    have ha' := exc_le n r hr
    rw [sumR_subs_succ, mlE_Sx_cons]
    simp only [foldJ, optF_cons, cnt, if_false, if_true, Bool.false_eq_true, Nat.zero_add]
    have hsplit : ∀ (u v : R), sumR (subs n) (fun J =>
          g (cnt J) * (u * optF (ind (mlE (Sx x'))) (foldJ J r))
          + g (1 + cnt J) * (v * optF (ind (mlE (Sx x'))) (foldJ J r)))
        = u * sumR (subs n) (fun J => g (cnt J) * optF (ind (mlE (Sx x'))) (foldJ J r))
          + v * sumR (subs n) (fun J => (fun m => g (1 + m)) (cnt J)
              * optF (ind (mlE (Sx x'))) (foldJ J r)) := by
      intro u v
      rw [← sumR_mul, ← sumR_mul, ← sumR_add]; apply sumR_congr; intro J _; grind
    rw [hsplit, ih r x' hr hx' g, ih r x' hr hx' (fun m => g (1 + m))]
    have hexc : exc (p :: q :: r) = (if decide (2 ≤ p + q) then 1 else 0) + exc r := rfl
    rw [hexc]
    rcases blk_class p q xb with ⟨h1, h2, h3, h4⟩ | ⟨h1, h2, h3, h4⟩ | ⟨h1, h2, h3⟩
    · have hiff : (supp (p :: q :: r) = Sx (xb :: x')) ↔ supp r = Sx x' := by
        rw [supp_Sx_cons]; exact ⟨fun h => h.2.2, fun h => ⟨h3.1, h3.2, h⟩⟩
      simp only [if_pos h1, if_pos h2, h4, hiff, Bool.false_eq_true, if_false, Nat.zero_add]
      by_cases hs : supp r = Sx x'
      · simp only [if_pos hs]
        obtain ⟨N, hN⟩ : ∃ N, n - exc r = N := ⟨_, rfl⟩
        have hN' : n + 1 - exc r = N + 1 := by omega
        rw [hN, hN', pascal_sum N (fun l => g (exc r + l))]
        have : sumN (N + 1) (fun l => natR (binom N l) * g (1 + (exc r + l)))
            = sumN (N + 1) (fun l => natR (binom N l) * g (exc r + (l + 1))) := by
          apply sumN_congr; intro l _; rw [show 1 + (exc r + l) = exc r + (l + 1) by omega]
        rw [this]; grind
      · simp only [if_neg hs]; grind
    · have hiff : (supp (p :: q :: r) = Sx (xb :: x')) ↔ supp r = Sx x' := by
        rw [supp_Sx_cons]; exact ⟨fun h => h.2.2, fun h => ⟨h3.1, h3.2, h⟩⟩
      simp only [if_neg h1, if_pos h2, h4, hiff, if_true]
      by_cases hs : supp r = Sx x'
      · simp only [if_pos hs]
        rw [show n + 1 - (1 + exc r) = n - exc r by omega]
        have : sumN (n - exc r + 1) (fun l => natR (binom (n - exc r) l) * g (1 + exc r + l))
            = sumN (n - exc r + 1) (fun l => natR (binom (n - exc r) l) * g (1 + (exc r + l))) := by
          apply sumN_congr; intro l _; rw [Nat.add_assoc]
        rw [this]; grind
      · simp only [if_neg hs]; grind
    · have hiff : (supp (p :: q :: r) = Sx (xb :: x')) ↔ False := by
        rw [supp_Sx_cons]; exact ⟨fun h => h3 ⟨h.1, h.2.1⟩, fun h => h.elim⟩
      simp only [if_neg h1, if_neg h2, hiff, if_false]; grind

/-- Évaluation de la somme pondérée grâce à (★). -/
theorem star_eval (n k : Nat) (w : Nat → R) (hw : Star n k w) (a : Nat) :
    sumN (n - a + 1) (fun l => natR (binom (n - a) l) * (if a + l ≤ k then w (a + l) else 0))
      = if a ≤ k then 1 else 0 := by
  by_cases hak : a ≤ k
  · rw [if_pos hak]
    have hs := hw a hak
    have hvan1 : ∀ l, n - a + 1 ≤ l →
        natR (R := R) (binom (n - a) l) * (if a + l ≤ k then w (a + l) else 0) = 0 := by
      intro l hl; rw [binom_eq_zero _ _ (by omega)]; simp only [natR]; grind
    have hvan2 : ∀ l, k + 1 - a ≤ l →
        natR (R := R) (binom (n - a) l) * (if a + l ≤ k then w (a + l) else 0) = 0 := by
      intro l hl; rw [if_neg (by omega)]; grind
    have heq : sumN (n - a + 1) (fun l => natR (R := R) (binom (n - a) l) * (if a + l ≤ k then w (a + l) else 0))
        = sumN (k + 1 - a) (fun l => natR (binom (n - a) l) * (if a + l ≤ k then w (a + l) else 0)) := by
      by_cases hle : n - a + 1 ≤ k + 1 - a
      · exact (sumN_trunc _ _ _ hvan1 hle).symm
      · exact sumN_trunc _ _ _ hvan2 (by omega)
    rw [heq, ← hs]
    apply sumN_congr; intro l hl; rw [if_pos (by omega)]
  · rw [if_neg hak]
    apply sumN_zero; intro l _; rw [if_neg (by omega)]; grind

/-- **Lemme P2** (pliage tronqué), sur tout anneau commutatif. Si w résout (★), alors pour tout
polynôme P à 2n variables et toute case x, [m_x] Q_k(P) est la somme des coefficients de P sur
les monômes de support S_x ayant au plus k blocs en excès. -/
theorem lemmeP2 (n k : Nat) (w : Nat → R) (hw : Star n k w) (P : Poly R) (hP : WF (2 * n) P)
    (x : List Bool) (hx : x.length = n) :
    coef (Qk n k w P) (mlE (Sx x))
      = sumR P (fun t => if supp t.1 = Sx x ∧ exc t.1 ≤ k then t.2 else 0) := by
  rw [Qk, coef_flatMap]
  have h1 : ∀ J ∈ subs n,
      coef (if cnt J ≤ k then scaleP (w (cnt J)) (phiJ J P) else []) (mlE (Sx x))
        = sumR P (fun t => (if cnt J ≤ k then w (cnt J) else 0)
            * (t.2 * optF (ind (mlE (Sx x))) (foldJ J t.1))) := by
    intro J hJ
    rw [sumR_mul]
    by_cases hc : cnt J ≤ k
    · rw [if_pos hc, if_pos hc, coef_scaleP, coef_phiJ n J (length_of_mem_subs n J hJ) P hP]
    · rw [if_neg hc, if_neg hc]; simp [coef, sumR]; grind
  rw [sumR_congr _ _ _ h1, sumR_comm]
  apply sumR_congr; intro t ht
  have h2 : sumR (subs n) (fun J => (if cnt J ≤ k then w (cnt J) else 0)
        * (t.2 * optF (ind (mlE (Sx x))) (foldJ J t.1)))
      = t.2 * sumR (subs n) (fun J => (fun m => if m ≤ k then w m else 0) (cnt J)
        * optF (ind (mlE (Sx x))) (foldJ J t.1)) := by
    rw [← sumR_mul]; apply sumR_congr; intro J _; grind
  rw [h2, comptage n t.1 x (hP t ht) hx (fun m => if m ≤ k then w m else 0)]
  by_cases hs : supp t.1 = Sx x
  · rw [if_pos hs, star_eval n k w hw (exc t.1)]
    by_cases he : exc t.1 ≤ k
    · rw [if_pos he, if_pos ⟨hs, he⟩]; grind
    · rw [if_neg he, if_neg (fun h => he h.2)]; grind
  · rw [if_neg hs, if_neg (fun h => hs h.1)]; grind

/-- Forme renforcée : si tout monôme de P de support S_x a au plus k blocs en excès (quel que
soit le degré de P), [m_x] Q_k(P) est la somme de support Σ_x(P). -/
theorem lemmeP2_renforce (n k : Nat) (w : Nat → R) (hw : Star n k w) (P : Poly R)
    (hP : WF (2 * n) P) (x : List Bool) (hx : x.length = n)
    (hexc : ∀ t ∈ P, supp t.1 = Sx x → exc t.1 ≤ k) :
    coef (Qk n k w P) (mlE (Sx x)) = suppSum P (Sx x) := by
  rw [lemmeP2 n k w hw P hP x hx, suppSum]
  apply sumR_congr; intro t ht
  by_cases hs : supp t.1 = Sx x
  · simp [hs, hexc t ht hs]
  · simp [hs]

/-- Un monôme de support S_x a un degré ≥ n + (nombre de blocs en excès). -/
theorem degre_exc (x : List Bool) (e : Mono) (he : e.length = 2 * x.length) (hs : supp e = Sx x) :
    x.length + exc e ≤ degM e := by
  induction x generalizing e with
  | nil =>
    have : e = [] := List.eq_nil_of_length_eq_zero (by simpa using he)
    subst this; simp [exc, J0, cnt]
  | cons xb x ih =>
    rcases e with _ | ⟨p, _ | ⟨q, r⟩⟩
    · simp at he <;> omega
    · simp at he; omega
    · rw [supp_Sx_cons] at hs
      have := ih r (by simp at he; omega) hs.2.2
      have hexc : exc (p :: q :: r) = (if decide (2 ≤ p + q) then 1 else 0) + exc r := rfl
      rw [hexc]; simp only [degM, List.length_cons]
      obtain ⟨hp, hq, _⟩ := hs
      cases xb <;> simp at hp hq <;> split <;> simp_all <;> omega

/-- P2, cas du degré : si deg P ≤ n + k, [m_x] Q_k(P) = Σ_x(P). -/
theorem lemmeP2_degre (n k : Nat) (w : Nat → R) (hw : Star n k w) (P : Poly R)
    (hP : WF (2 * n) P) (hdeg : ∀ t ∈ P, degM t.1 ≤ n + k) (x : List Bool) (hx : x.length = n) :
    coef (Qk n k w P) (mlE (Sx x)) = suppSum P (Sx x) := by
  apply lemmeP2_renforce n k w hw P hP x hx
  intro t ht hs
  have := degre_exc x t.1 (by rw [hP t ht, hx]) hs
  have := hdeg t ht; omega

/-! ### Résolubilité de (★) sur tout anneau commutatif -/

/-- (★) a une solution sur tout anneau commutatif (système triangulaire de diagonale 1,
résolu de j = k jusqu'à j = 0). -/
theorem star_exists (n k : Nat) : ∃ w : Nat → R, Star n k w := by
  have key : ∀ d, ∃ w : Nat → R, ∀ j, k - d ≤ j → j ≤ k →
      sumN (k + 1 - j) (fun l => natR (binom (n - j) l) * w (j + l)) = 1 := by
    intro d
    induction d with
    | zero =>
      refine ⟨fun _ => 1, fun j h1 h2 => ?_⟩
      rw [show k + 1 - j = 0 + 1 by omega]
      simp only [sumN, binom, natR]; grind
    | succ d ih =>
      obtain ⟨w, hw⟩ := ih
      by_cases hd : k ≤ d
      · exact ⟨w, fun j h1 h2 => hw j (by omega) h2⟩
      · let j0 := k - (d + 1)
        let v : R := 1 - sumN (k - j0) (fun l => natR (binom (n - j0) (l + 1)) * w (j0 + (l + 1)))
        refine ⟨fun m => if m = j0 then v else w m, fun j h1 h2 => ?_⟩
        by_cases hj : j = j0
        · rw [hj, show k + 1 - j0 = (k - j0) + 1 by omega, sumN_succ']
          simp only [Nat.add_zero, binom, natR]
          have : sumN (k - j0) (fun l => natR (R := R) (binom (n - j0) (l + 1))
                * (if j0 + (l + 1) = j0 then v else w (j0 + (l + 1))))
              = sumN (k - j0) (fun l => natR (binom (n - j0) (l + 1)) * w (j0 + (l + 1))) := by
            apply sumN_congr; intro l _; rw [if_neg (by omega)]
          rw [this]; grind
        · rw [← hw j (by omega) h2]
          apply sumN_congr; intro l _; simp only []; rw [if_neg (by omega)]
  obtain ⟨w, hw⟩ := key k
  exact ⟨w, fun j hj => hw j (by omega) hj⟩

/-- La solution de (★) est unique sur {0, …, k}. -/
theorem star_unique (n k : Nat) (w w' : Nat → R) (hw : Star n k w) (hw' : Star n k w') :
    ∀ m, m ≤ k → w m = w' m := by
  have key : ∀ d m, k - d ≤ m → m ≤ k → w m = w' m := by
    intro d
    induction d with
    | zero =>
      intro m h1 h2
      have e := hw m h2; have e' := hw' m h2
      rw [show k + 1 - m = 0 + 1 by omega] at e e'
      simp only [sumN, binom, natR, Nat.add_zero] at e e'
      grind
    | succ d ih =>
      intro m h1 h2
      by_cases hm : k - d ≤ m
      · exact ih m hm h2
      · have e := hw m h2; have e' := hw' m h2
        rw [show k + 1 - m = (k - m) + 1 by omega, sumN_succ'] at e e'
        have hs : sumN (k - m) (fun l => natR (R := R) (binom (n - m) (l + 1)) * w (m + (l + 1)))
            = sumN (k - m) (fun l => natR (binom (n - m) (l + 1)) * w' (m + (l + 1))) := by
          apply sumN_congr; intro l hl; rw [ih (m + (l + 1)) (by omega) (by omega)]
        simp only [binom, natR, Nat.add_zero] at e e'
        rw [hs] at e
        grind
  intro m hm; exact key k m (by omega) hm

/-- Poids explicites w_m = Σ_{i=0}^{k−m} (−1)^i C(n − m, i). -/
def wExp (n k : Nat) (m : Nat) : R :=
  sumN (k - m + 1) (fun i => (-1 : R) ^ i * natR (binom (n - m) i))

/-- Contrôle décidable de (★). -/
def starB (n k : Nat) (w : Nat → R) [DecidableEq R] : Bool :=
  (List.range (k + 1)).all
    (fun j => decide (sumN (k + 1 - j) (fun l => natR (binom (n - j) l) * w (j + l)) = 1))

theorem star_of_starB [DecidableEq R] (n k : Nat) (w : Nat → R) (h : starB n k w = true) :
    Star n k w := by
  intro j hj
  have := List.all_eq_true.mp h j (List.mem_range.mpr (by omega))
  simpa using this

/-! ## Les spécialisations sont bien des substitutions (contrôle de fidélité) -/

/-- Point a dont les coordonnées du bloc i sont remplacées par (u, v). -/
def setPt : Nat → R → R → List R → List R
  | 0, u, v, _ :: _ :: r => u :: v :: r
  | i + 1, u, v, x :: y :: r => x :: y :: setPt i u v r
  | _, _, _, a => a

/-- Coordonnées du bloc i d'un point. -/
def getPt : Nat → List R → R × R
  | 0, x :: y :: _ => (x, y)
  | i + 1, _ :: _ :: r => getPt i r
  | _, _ => (1, 1)

theorem evalMono_spec (i : Nat) (u v : R) (e : Mono) (a : List R) (h : e.length = a.length) :
    evalMono (setBlk i 0 0 e) a * (u ^ (getBlk i e).1 * v ^ (getBlk i e).2)
      = evalMono e (setPt i u v a) := by
  induction i generalizing e a with
  | zero =>
    rcases e with _ | ⟨p, _ | ⟨q, r⟩⟩ <;> rcases a with _ | ⟨x, _ | ⟨y, s⟩⟩ <;>
      simp at h <;> simp [setBlk, getBlk, setPt, evalMono, Lean.Grind.Semiring.pow_zero] <;> grind
  | succ i ih =>
    rcases e with _ | ⟨p, _ | ⟨q, r⟩⟩ <;> rcases a with _ | ⟨x, _ | ⟨y, s⟩⟩ <;> simp at h
    · simp [setBlk, getBlk, evalMono, Lean.Grind.Semiring.pow_zero]; grind
    · simp [setBlk, getBlk, setPt, evalMono, Lean.Grind.Semiring.pow_zero]; grind
    · simp only [setBlk, getBlk, setPt, evalMono]
      rw [← ih r s (by omega)]; grind

/-- La spécialisation `spec i u v` est la substitution Z_(i,0) ↦ u, Z_(i,1) ↦ v. -/
theorem spec_eval (i : Nat) (u v : R) (P : Poly R) (a : List R) (hP : WF a.length P) :
    evalP (spec i u v P) a = evalP P (setPt i u v a) := by
  unfold evalP spec; rw [sumR_map]; apply sumR_congr; intro t ht
  rw [← evalMono_spec i u v t.1 a (hP t ht)]; grind

theorem evalMono_addBlk (i du dv : Nat) (e : Mono) (a : List R) (h : e.length = a.length)
    (hi : 2 * i + 2 ≤ e.length) :
    evalMono (addBlk i du dv e) a = (getPt i a).1 ^ du * (getPt i a).2 ^ dv * evalMono e a := by
  induction i generalizing e a with
  | zero =>
    rcases e with _ | ⟨p, _ | ⟨q, r⟩⟩ <;> rcases a with _ | ⟨x, _ | ⟨y, s⟩⟩ <;> simp at h hi
    simp only [addBlk, getPt, evalMono, Lean.Grind.Semiring.pow_add]; grind
  | succ i ih =>
    rcases e with _ | ⟨p, _ | ⟨q, r⟩⟩ <;> rcases a with _ | ⟨x, _ | ⟨y, s⟩⟩ <;> simp at h hi
    simp only [addBlk, getPt, evalMono]
    rw [ih r s (by omega) (by omega)]; grind

/-- `mulZ i b` est le produit par la variable Z_(i,b). -/
theorem mulZ_eval (i : Nat) (b : Bool) (P : Poly R) (a : List R) (hP : WF a.length P)
    (hi : 2 * i + 2 ≤ a.length) :
    evalP (mulZ i b P) a = (if b then (getPt i a).2 else (getPt i a).1) * evalP P a := by
  unfold evalP mulZ; rw [sumR_map, ← sumR_mul]; apply sumR_congr; intro t ht
  simp only
  rw [evalMono_addBlk i _ _ t.1 a (hP t ht) (by rw [hP t ht]; exact hi)]
  cases b <;> simp [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.pow_one] <;> grind

/-! ## Théorème 0 (partie algébrique) et identification au format des sommes de support -/

theorem length_Sx (x : List Bool) : (Sx x).length = 2 * x.length := by
  induction x with
  | nil => rfl
  | cons xb x ih => rw [Sx_cons]; cases xb <;> simp [ih] <;> omega

theorem degM_mlE_Sx (x : List Bool) : degM (mlE (Sx x)) = x.length := by
  induction x with
  | nil => rfl
  | cons xb x ih => rw [mlE_Sx_cons]; cases xb <;> simp [degM, ih] <;> omega

/-- **Théorème 0, partie algébrique.** Si P est juste sur le cube pour une cible multilinéaire f
(sur tout anneau commutatif), si deg P ≤ n + k et si w résout (★), alors la composante de
degré n de Q_k(P) a la case x juste : [m_x] hom_n(Q_k(P)) = [m_x] f. -/
theorem theoreme0_algebrique (n k : Nat) (w : Nat → R) (hw : Star n k w) (P f : Poly R)
    (hP : WF (2 * n) P) (hf : WF (2 * n) f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = 2 * n → Cube a → evalP P a = evalP f a)
    (hdeg : ∀ t ∈ P, degM t.1 ≤ n + k) (x : List Bool) (hx : x.length = n) :
    coef (hom n (Qk n k w P)) (mlE (Sx x)) = coef f (mlE (Sx x)) := by
  rw [coef_hom, if_pos (by rw [degM_mlE_Sx, hx]), lemmeP2_degre n k w hw P hP hdeg x hx]
  exact lemmeB1 (2 * n) P f hP hf hml hcube (Sx x) (by rw [length_Sx, hx])

theorem suppSum_hom (d : Nat) (P : Poly R) (S : List Bool) :
    suppSum (hom d P) S
      = sumR P (fun t => if degM t.1 = d then (if supp t.1 = S then t.2 else 0) else 0) := by
  induction P with
  | nil => rfl
  | cons t P ih =>
    by_cases h : degM t.1 = d
    · have hf : hom d (t :: P) = t :: hom d P := by simp [hom, h]
      rw [hf]; simp only [suppSum, sumR] at ih ⊢; rw [ih, if_pos h]
    · have hf : hom d (t :: P) = hom d P := by simp [hom, h]
      rw [hf]; simp only [suppSum, sumR] at ih ⊢; rw [ih, if_neg h]; grind

theorem sumN_sumR {α : Type} (M : Nat) (L : List α) (F : Nat → α → R) :
    sumN M (fun l => sumR L (F l)) = sumR L (fun t => sumN M (fun l => F l t)) := by
  induction M with
  | zero => simp only [sumN]; exact (sumR_zero L).symm
  | succ M ih => simp only [sumN]; rw [ih, ← sumR_add]

theorem sumN_ind (M n d : Nat) (c : R) :
    sumN M (fun l => if d = n + l then c else 0) = if n ≤ d ∧ d < n + M then c else 0 := by
  induction M with
  | zero => rw [if_neg (by omega)]; rfl
  | succ M ih =>
    rw [sumN, ih]
    by_cases h1 : d = n + M
    · rw [if_pos h1, if_neg (by omega), if_pos (by omega)]; grind
    · rw [if_neg h1]
      by_cases h2 : n ≤ d ∧ d < n + M
      · rw [if_pos h2, if_pos (by omega)]; grind
      · rw [if_neg h2, if_neg (by omega)]; grind

/-- **Lemme 4, partie algébrique** (identification au format des sommes de support). Si
deg P ≤ D, la somme sur k = n, …, D des sommes de support de hom_k(P) est la somme de support
de P : Σ_{k=n}^{D} Σ_{supp β = S_x, |β| = k} [Z^β] hom_k(P) = Σ_x(P). -/
theorem identification (n D : Nat) (P : Poly R) (hP : WF (2 * n) P)
    (hdeg : ∀ t ∈ P, degM t.1 ≤ D) (x : List Bool) (hx : x.length = n) :
    sumN (D + 1 - n) (fun l => suppSum (hom (n + l) P) (Sx x)) = suppSum P (Sx x) := by
  simp only [suppSum_hom]
  rw [sumN_sumR]
  unfold suppSum
  apply sumR_congr; intro t ht
  by_cases hs : supp t.1 = Sx x
  · have h1 := degre_exc x t.1 (by rw [hP t ht, hx]) hs
    have h2 := hdeg t ht
    have : sumN (D + 1 - n) (fun l => if degM t.1 = n + l then (if supp t.1 = Sx x then t.2 else 0) else 0)
        = sumN (D + 1 - n) (fun l => if degM t.1 = n + l then t.2 else 0) := by
      apply sumN_congr; intro l _; rw [if_pos hs]
    rw [this, sumN_ind, if_pos (by omega), if_pos hs]
  · rw [if_neg hs]
    apply sumN_zero; intro l _; split <;> rfl

/-- Lemme 4 avec le lemme B : pour P juste sur le cube et deg P ≤ D, la coordonnée Y^Σ_x vaut
le coefficient de m_x dans la cible (aucune hypothèse D ≤ n). -/
theorem identification_juste (n D : Nat) (P f : Poly R) (hP : WF (2 * n) P) (hf : WF (2 * n) f)
    (hml : Multilin f) (hcube : ∀ a : List R, a.length = 2 * n → Cube a → evalP P a = evalP f a)
    (hdeg : ∀ t ∈ P, degM t.1 ≤ D) (x : List Bool) (hx : x.length = n) :
    sumN (D + 1 - n) (fun l => suppSum (hom (n + l) P) (Sx x)) = coef f (mlE (Sx x)) := by
  rw [identification n D P hP hdeg x hx]
  exact lemmeB1 (2 * n) P f hP hf hml hcube (Sx x) (by rw [length_Sx, hx])

/-! ## Témoins -/

/-- f_n(Z²) : chaque exposant est doublé ; degré 2n. -/
def dblAll (P : Poly R) : Poly R := P.map (fun t => (t.1.map (fun a => 2 * a), t.2))

def fSq (n : Nat) (c : List Bool → R) : Poly R := dblAll (fPoly n c)

theorem evalMono_dblAll (e : Mono) (a : List R) (hc : Cube a) :
    evalMono (e.map (fun a => 2 * a)) a = evalMono e a := by
  induction e generalizing a with
  | nil => rfl
  | cons m e ih =>
    cases a with
    | nil => rfl
    | cons y a =>
      simp only [List.map_cons, evalMono]
      rw [pow_cube y (hc y (by simp)) m, ih a (fun z hz => hc z (by simp [hz]))]

/-- f_n(Z²) est juste sur le cube (toute table, tout n, tout anneau commutatif). -/
theorem dblAll_fonctionnel (P : Poly R) (a : List R) (hc : Cube a) :
    evalP (dblAll P) a = evalP P a := by
  unfold evalP dblAll; rw [sumR_map]; apply sumR_congr; intro t _
  simp only; rw [evalMono_dblAll t.1 a hc]

/-- Positions de Z_(1,0), …, Z_(k+1,0). -/
def idxW (k : Nat) : List Nat := (List.range (k + 1)).map (fun i => 2 * i)

/-- q = Z_(k+2,0) ⋯ Z_(n,0). -/
def qW (n k : Nat) : Mono := (List.range n).flatMap (fun i => if i ≤ k then [0, 0] else [1, 0])

/-- Témoin à k + 1 blocs en excès : W = f_n + Π_{i ≤ k+1} (Z_(i,0)² − Z_(i,0)) · Π_{i > k+1} Z_(i,0). -/
def Wk (n k : Nat) (c : List Bool → R) : Poly R :=
  fPoly n c ++ mulP (genProd (2 * n) (idxW k)) (monoP (qW n k))

theorem evalP_genProd_nul (N : Nat) (ks : List Nat) (hne : ks ≠ []) (hk : ∀ k ∈ ks, k < N)
    (a : List R) (ha : a.length = N) (hc : Cube a) : evalP (genProd N ks : Poly R) a = 0 := by
  cases ks with
  | nil => exact absurd rfl hne
  | cons k ks =>
    simp only [genProd]; rw [evalP_mulP, evalP_gen N k (hk k (by simp)) a ha hc]; grind

/-- W est juste sur le cube dès que k < n (toute table, tout anneau commutatif). -/
theorem Wk_juste (n k : Nat) (hk : k < n) (c : List Bool → R) (a : List R) (ha : a.length = 2 * n)
    (hc : Cube a) : evalP (Wk n k c) a = evalP (fPoly n c) a := by
  have hidx : ∀ j ∈ idxW k, j < 2 * n := by
    intro j hj; simp only [idxW, List.mem_map, List.mem_range] at hj
    obtain ⟨i, hi, rfl⟩ := hj; omega
  unfold Wk
  rw [evalP_append, evalP_mulP, evalP_genProd_nul (2 * n) (idxW k) (by simp [idxW]) hidx a ha hc]
  grind

/-! ### Contrôles décidables -/

def zeros (n : Nat) : List Bool := List.replicate n false

/-- Cases de la composante de degré n. -/
def caseN [DecidableEq R] (n : Nat) (P : Poly R) (g : List Bool → R) : Bool :=
  (xs n).all (fun x => decide (coef (hom n P) (mlE (Sx x)) = g x))

/-- Sommes de support. -/
def sommes [DecidableEq R] (n : Nat) (P : Poly R) (g : List Bool → R) : Bool :=
  (xs n).all (fun x => decide (suppSum P (Sx x) = g x))

/-- Membre droit du lemme P2 : sommes de support restreintes aux monômes à ≤ k blocs en excès. -/
def pliage [DecidableEq R] (n k : Nat) (P : Poly R) (g : List Bool → R) : Bool :=
  (xs n).all (fun x => decide
    (sumR P (fun t => if supp t.1 = Sx x ∧ exc t.1 ≤ k then t.2 else 0) = g x))

def wfB (N : Nat) (P : Poly R) : Bool := P.all (fun t => decide (t.1.length = N))
def degLe (D : Nat) (P : Poly R) : Bool := P.all (fun t => decide (degM t.1 ≤ D))
def degAtteint (D : Nat) (P : Poly R) : Bool := P.any (fun t => decide (degM t.1 = D))

omit [Lean.Grind.CommRing R] in
theorem wf_of_wfB (N : Nat) (P : Poly R) (h : wfB N P = true) : WF N P := by
  intro t ht; have := List.all_eq_true.mp h t ht; simpa using this

theorem length_of_mem_xs (n : Nat) (x : List Bool) (h : x ∈ xs n) : x.length = n := by
  induction n generalizing x with
  | zero => simp [xs] at h; subst h; rfl
  | succ n ih =>
    simp only [xs, List.mem_flatMap, List.mem_cons, List.not_mem_nil, or_false] at h
    obtain ⟨x', hx', rfl | rfl⟩ := h <;> simp [ih x' hx']

/-- Lecture de Q_k par le calcul du membre droit de P2. -/
theorem lecture_Qk [DecidableEq R] (n k : Nat) (w : Nat → R) (hw : Star n k w) (P : Poly R)
    (hP : wfB (2 * n) P = true) (g : List Bool → R) (h : pliage n k P g = true) :
    ∀ x ∈ xs n, coef (Qk n k w P) (mlE (Sx x)) = g x := by
  intro x hx
  rw [lemmeP2 n k w hw P (wf_of_wfB _ P hP) x (length_of_mem_xs n x hx)]
  have := List.all_eq_true.mp h x hx; simpa using this

/-- Table d'essai sur 𝔽₃ = Fin 3, non nulle partout. -/
def cF3 (x : List Bool) : Fin 3 := if x.head? = some true then 2 else 1

/-- (★) est résolu par les poids explicites, pour n ≤ 4 et k ≤ 2, sur ℤ, 𝔽₂ et 𝔽₃. -/
def allStar (R : Type) [Lean.Grind.CommRing R] [DecidableEq R] : Bool :=
  [1, 2, 3, 4].all (fun n => [0, 1, 2].all (fun k => starB n k (wExp (R := R) n k)))

theorem poids_explicites : allStar Int = true ∧ allStar (Fin 2) = true ∧ allStar (Fin 3) = true := by
  decide

theorem star_wExp (n k : Nat) (hn : n ∈ [1, 2, 3, 4]) (hk : k ∈ [0, 1, 2]) :
    Star n k (wExp (R := Int) n k) ∧ Star n k (wExp (R := Fin 2) n k) ∧
      Star n k (wExp (R := Fin 3) n k) := by
  have h := poids_explicites
  refine ⟨star_of_starB _ _ _ ?_, star_of_starB _ _ _ ?_, star_of_starB _ _ _ ?_⟩
  · exact List.all_eq_true.mp (List.all_eq_true.mp h.1 n hn) k hk
  · exact List.all_eq_true.mp (List.all_eq_true.mp h.2.1 n hn) k hk
  · exact List.all_eq_true.mp (List.all_eq_true.mp h.2.2 n hn) k hk

/-- Contrôle du témoin à k + 1 blocs : W est à 2n variables, de degré n + k + 1 (atteint) ;
le pliage Q_k lit c − 1 sur la case (0…0) et c ailleurs ; Q_(k+1) et les sommes de support
lisent c partout. -/
def checkW [DecidableEq R] (c : List Bool → R) (n k : Nat) : Bool :=
  wfB (2 * n) (Wk n k c) && degLe (n + k + 1) (Wk n k c) && degAtteint (n + k + 1) (Wk n k c) &&
  pliage n k (Wk n k c) (fun x => if x = zeros n then c x - 1 else c x) &&
  pliage n (k + 1) (Wk n k c) c && sommes n (Wk n k c) c

def pairesW : List (Nat × Nat) := [(1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2), (4, 0), (4, 1), (4, 2)]

theorem temoin_Wk :
    pairesW.all (fun nk => checkW cZ nk.1 nk.2) = true ∧
    pairesW.all (fun nk => checkW cF2 nk.1 nk.2) = true ∧
    pairesW.all (fun nk => checkW cF3 nk.1 nk.2) = true := by
  decide

/-- Témoin du cycle 88 (D = n + 1) : la composante de degré n est fausse en (0…0), les sommes
de support sont justes, Q_1 est juste, Q_0 (= la case) est faux. -/
def checkT2 [DecidableEq R] (c : List Bool → R) (n : Nat) : Bool :=
  wfB (2 * n) (T2 n c) && degLe (n + 1) (T2 n c) && degAtteint (n + 1) (T2 n c) &&
  caseN n (T2 n c) (fun x => if x = zeros n then c x - 1 else c x) &&
  sommes n (T2 n c) c && pliage n 1 (T2 n c) c &&
  pliage n 0 (T2 n c) (fun x => if x = zeros n then c x - 1 else c x)

/-- f_n(Z²) (D = 2n) : composante de degré n nulle, sommes de support justes, Q_n juste,
Q_(n−1) nul sur toutes les cases. -/
def checkSq [DecidableEq R] (c : List Bool → R) (n : Nat) : Bool :=
  wfB (2 * n) (fSq n c) && degLe (2 * n) (fSq n c) && degAtteint (2 * n) (fSq n c) &&
  caseN n (fSq n c) (fun _ => 0) && sommes n (fSq n c) c &&
  pliage n n (fSq n c) c && pliage n (n - 1) (fSq n c) (fun _ => 0)

theorem temoins_enonce :
    checkT2 cZ 2 = true ∧ checkT2 cZ 3 = true ∧ checkT2 cF2 2 = true ∧ checkT2 cF2 3 = true ∧
    checkSq cZ 2 = true ∧ checkSq cZ 3 = true ∧ checkSq cF2 2 = true ∧ checkSq cF2 3 = true := by
  decide

/-- Les tables d'essai n'ont aucune case nulle : les cases « 0 » et « c − 1 » sont fausses. -/
theorem tables_non_nulles :
    (xs 4).all (fun x => decide (cZ x ≠ 0)) = true ∧ (xs 4).all (fun x => decide (cF2 x ≠ 0)) = true ∧
    (xs 4).all (fun x => decide (cF3 x ≠ 0)) = true := by
  decide

/-- Calcul direct de Q_k avec l'opérateur défini par spécialisations (sans passer par P2). -/
def direct1 [DecidableEq R] (c : List Bool → R) : Bool :=
  (xs 2).all (fun x => decide (coef (Qk 2 1 (wExp 2 1) (T2 2 c)) (mlE (Sx x)) = c x))
def direct2 [DecidableEq R] (c : List Bool → R) : Bool :=
  (xs 2).all (fun x => decide (coef (Qk 2 0 (wExp 2 0) (T2 2 c)) (mlE (Sx x))
      = if x = zeros 2 then c x - 1 else c x))
def direct3 [DecidableEq R] (c : List Bool → R) : Bool :=
  (xs 2).all (fun x => decide (coef (Qk 2 2 (wExp 2 2) (fSq 2 c)) (mlE (Sx x)) = c x))
def direct4 [DecidableEq R] (c : List Bool → R) : Bool :=
  (xs 2).all (fun x => decide (coef (Qk 2 1 (wExp 2 1) (fSq 2 c)) (mlE (Sx x)) = 0))
def direct5 [DecidableEq R] (c : List Bool → R) : Bool :=
  (xs 3).all (fun x => decide (coef (Qk 3 1 (wExp 3 1) (Wk 3 1 c)) (mlE (Sx x))
      = if x = zeros 3 then c x - 1 else c x))

theorem calcul_direct_Z :
    direct1 cZ = true ∧ direct2 cZ = true ∧ direct3 cZ = true ∧ direct4 cZ = true ∧
    direct5 cZ = true := by decide +kernel

theorem calcul_direct_F2 :
    direct1 cF2 = true ∧ direct2 cF2 = true ∧ direct3 cF2 = true ∧ direct4 cF2 = true ∧
    direct5 cF2 = true := by decide +kernel

theorem calcul_direct_F3 :
    direct1 cF3 = true ∧ direct2 cF3 = true ∧ direct3 cF3 = true ∧ direct4 cF3 = true ∧
    direct5 cF3 = true := by decide +kernel

/-! ## Théorème principal -/

theorem principal :
    -- Lemme P1 : action de Φ_i sur un monôme
    (∀ (i : Nat) (e e' : Mono) (c : R), coef (phi i [(e, c)]) e' =
      if 1 ≤ (getBlk i e).1 ∧ (getBlk i e).2 = 0 then (if setBlk i 1 0 e = e' then c else 0)
      else if (getBlk i e).1 = 0 ∧ 1 ≤ (getBlk i e).2 then (if setBlk i 0 1 e = e' then c else 0)
      else 0) ∧
    -- Φ_i est linéaire, représenté monôme par monôme ; les Φ_i commutent
    (∀ i : Nat, Rep (phi (R := R) i) (foldOne i)) ∧
    (∀ i j : Nat, i ≠ j → ∀ (P : Poly R) (e0 : Mono),
      coef (phi i (phi j P)) e0 = coef (phi j (phi i P)) e0) ∧
    -- les spécialisations sont des substitutions
    (∀ (i : Nat) (u v : R) (P : Poly R) (a : List R), WF a.length P →
      evalP (spec i u v P) a = evalP P (setPt i u v a)) ∧
    -- (★) est résoluble sur tout anneau commutatif, de solution unique sur {0, …, k}
    (∀ n k : Nat, ∃ w : Nat → R, Star n k w) ∧
    (∀ (n k : Nat) (w w' : Nat → R), Star n k w → Star n k w' → ∀ m, m ≤ k → w m = w' m) ∧
    -- Lemme P2 (forme générale)
    (∀ (n k : Nat) (w : Nat → R), Star n k w → ∀ P : Poly R, WF (2 * n) P →
      ∀ x : List Bool, x.length = n →
        coef (Qk n k w P) (mlE (Sx x))
          = sumR P (fun t => if supp t.1 = Sx x ∧ exc t.1 ≤ k then t.2 else 0)) ∧
    -- Lemme P2, cas du degré ≤ n + k
    (∀ (n k : Nat) (w : Nat → R), Star n k w → ∀ P : Poly R, WF (2 * n) P →
      (∀ t ∈ P, degM t.1 ≤ n + k) → ∀ x : List Bool, x.length = n →
        coef (Qk n k w P) (mlE (Sx x)) = suppSum P (Sx x)) ∧
    -- Théorème 0, partie algébrique
    (∀ (n k : Nat) (w : Nat → R), Star n k w → ∀ P f : Poly R, WF (2 * n) P → WF (2 * n) f →
      Multilin f → (∀ a : List R, a.length = 2 * n → Cube a → evalP P a = evalP f a) →
      (∀ t ∈ P, degM t.1 ≤ n + k) → ∀ x : List Bool, x.length = n →
        coef (hom n (Qk n k w P)) (mlE (Sx x)) = coef f (mlE (Sx x))) ∧
    -- Lemme B, sans hypothèse de degré (vaut pour tout D)
    (∀ (N : Nat) (P f : Poly R), WF N P → WF N f → Multilin f →
      (∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a) →
      ∀ S : List Bool, S.length = N → suppSum P S = coef f (mlE S)) ∧
    -- Lemme 4 : la coordonnée Y^Σ_x (somme sur les degrés n..D) est juste
    (∀ (n D : Nat) (P f : Poly R), WF (2 * n) P → WF (2 * n) f → Multilin f →
      (∀ a : List R, a.length = 2 * n → Cube a → evalP P a = evalP f a) →
      (∀ t ∈ P, degM t.1 ≤ D) → ∀ x : List Bool, x.length = n →
        sumN (D + 1 - n) (fun l => suppSum (hom (n + l) P) (Sx x)) = coef f (mlE (Sx x))) ∧
    -- les témoins sont justes sur le cube (tout n, toute table)
    (∀ (n : Nat) (c : List Bool → R), 1 ≤ n → ∀ a : List R, a.length = 2 * n → Cube a →
      evalP (T2 n c) a = evalP (fPoly n c) a) ∧
    (∀ (n : Nat) (c : List Bool → R) (a : List R), Cube a → evalP (fSq n c) a = evalP (fPoly n c) a) ∧
    (∀ n k : Nat, k < n → ∀ (c : List Bool → R) (a : List R), a.length = 2 * n → Cube a →
      evalP (Wk n k c) a = evalP (fPoly n c) a) ∧
    -- contrôles finis
    (allStar Int = true ∧ allStar (Fin 2) = true ∧ allStar (Fin 3) = true) ∧
    (pairesW.all (fun nk => checkW cZ nk.1 nk.2) = true ∧
      pairesW.all (fun nk => checkW cF2 nk.1 nk.2) = true ∧
      pairesW.all (fun nk => checkW cF3 nk.1 nk.2) = true) ∧
    (checkT2 cZ 2 = true ∧ checkT2 cZ 3 = true ∧ checkT2 cF2 2 = true ∧ checkT2 cF2 3 = true ∧
      checkSq cZ 2 = true ∧ checkSq cZ 3 = true ∧ checkSq cF2 2 = true ∧ checkSq cF2 3 = true) := by
  refine ⟨fun i e e' c => lemmeP1 i e e' c, fun i => rep_phi i,
    fun i j h P e0 => phi_comm i j h P e0, fun i u v P a hP => spec_eval i u v P a hP,
    fun n k => star_exists n k, fun n k w w' hw hw' => star_unique n k w w' hw hw',
    fun n k w hw P hP x hx => lemmeP2 n k w hw P hP x hx,
    fun n k w hw P hP hd x hx => lemmeP2_degre n k w hw P hP hd x hx,
    fun n k w hw P f hP hf hml hc hd x hx => theoreme0_algebrique n k w hw P f hP hf hml hc hd x hx,
    fun N P f hP hf hml hc S hS => lemmeB1 N P f hP hf hml hc S hS,
    fun n D P f hP hf hml hc hd x hx => identification_juste n D P f hP hf hml hc hd x hx,
    fun n c hn a ha hc => (temoinT2_general (2 * n) 0 (by omega) (fPoly n c) (qT2 n)).1 a ha hc,
    fun n c a hc => dblAll_fonctionnel (fPoly n c) a hc,
    fun n k hk c a ha hc => Wk_juste n k hk c a ha hc,
    poids_explicites, temoin_Wk, temoins_enonce⟩

end Cyc94

#print axioms Cyc94.principal
#print axioms Cyc94.lemmeP1
#print axioms Cyc94.rep_phi
#print axioms Cyc94.phi_comm
#print axioms Cyc94.spec_eval
#print axioms Cyc94.mulZ_eval
#print axioms Cyc94.star_exists
#print axioms Cyc94.star_unique
#print axioms Cyc94.comptage
#print axioms Cyc94.lemmeP2
#print axioms Cyc94.lemmeP2_renforce
#print axioms Cyc94.lemmeP2_degre
#print axioms Cyc94.theoreme0_algebrique
#print axioms Cyc94.lemmeB1
#print axioms Cyc94.identification
#print axioms Cyc94.identification_juste
#print axioms Cyc94.dblAll_fonctionnel
#print axioms Cyc94.Wk_juste
#print axioms Cyc94.temoinT2_general
#print axioms Cyc94.poids_explicites
#print axioms Cyc94.temoin_Wk
#print axioms Cyc94.temoins_enonce
#print axioms Cyc94.tables_non_nulles
#print axioms Cyc94.calcul_direct_Z
#print axioms Cyc94.calcul_direct_F2
#print axioms Cyc94.calcul_direct_F3
