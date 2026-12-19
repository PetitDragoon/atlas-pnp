/-
CYC-0088 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).
Formaliseur : Opus-formaliseur-cyc88 (claude-opus-5-5), 7 décembre 2026, contexte neuf.

Lemmes algébriques élémentaires de la démonstration `05_PROOFS/DRAFTS/CYC-0088.md`.
Ce fichier ne formalise pas la preuve d'OpenAI ; il contrôle les lemmes A et B, le seuil et les
témoins T1, C0, T2, T3.

Représentation.
* Anneau : tout anneau commutatif `R` muni de `Lean.Grind.CommRing` (classe du cœur de Lean 4.24) ;
  cela couvre tout corps, de toute caractéristique. Les calculs décidables portent sur ℤ et
  sur 𝔽₂ = `Fin 2`.
* Monôme : liste d'exposants `List Nat` ; à N variables, de longueur N. La variable Z_(i,b)
  est à la position 2(i − 1) + b.
* Polynôme : somme formelle `List (Mono × R)`, non normalisée. Le coefficient `coef P e` est la
  somme des coefficients des termes d'exposant e ; la valeur `evalP P a` est la somme des
  c · Π a_i^(e_i). Les énoncés portent sur `coef` et `evalP`, donc ne dépendent pas de l'écriture.
  `hom d P` garde les termes de degré d ; `coef_hom` montre que c'est la composante homogène.
* Idéal du cube : le générateur Z_k² − Z_k est `gen N k`. « P ≡ f modulo I » est pris sous la
  forme de l'énoncé du cycle : P et f coïncident en tout point de {0,1}^N (`Cube`).
  `InIdealPow N m G` : G est une somme de termes c · Π_{j ≤ m} (Z_(k_j)² − Z_(k_j)) · q.
* Circuits : non modélisés. Le polynôme formel [C] est un polynôme quelconque ; le remplacement
  d'une porte d'entrée Z_k par la porte Z_k · Z_k est `sqVar k` (exposant de Z_k doublé).
  Les tailles de circuits ne sont pas formalisées.
-/

namespace Cyc88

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

theorem witnesses_Z_n2 :
    juste 2 cZ (T1 2 cZ) = true ∧ motif 2 (T1 2 cZ) (fun x => if x.head? = some true then cZ x else 0) = true ∧
    juste 2 cZ (C0 2 cZ) = true ∧ motif 2 (C0 2 cZ) (fun _ => 0) = true ∧
    juste 2 cZ (T2 2 cZ) = true ∧
      motif 2 (T2 2 cZ) (fun x => if x = [false, false] then cZ x - 1 else cZ x) = true ∧
    juste 2 cZ (T3 2 cZ) = true ∧ motif 2 (T3 2 cZ) cZ = true := by decide


theorem witnesses_Z_n3 :
    juste 3 cZ (T1 3 cZ) = true ∧ motif 3 (T1 3 cZ) (fun x => if x.head? = some true then cZ x else 0) = true ∧
    juste 3 cZ (C0 3 cZ) = true ∧ motif 3 (C0 3 cZ) (fun _ => 0) = true ∧
    juste 3 cZ (T2 3 cZ) = true ∧
      motif 3 (T2 3 cZ) (fun x => if x = [false, false, false] then cZ x - 1 else cZ x) = true ∧
    juste 3 cZ (T3 3 cZ) = true ∧ motif 3 (T3 3 cZ) cZ = true := by decide

/-- Sur 𝔽₂ avec c_x = 1 (impair) : T1 et C0 ont des cases fausses, T2 a sa case (0…0) fausse
(1 − 1 = 0 ≠ 1), T3 garde le motif juste. -/
theorem witnesses_F2 :
    juste 2 cF2 (T1 2 cF2) = true ∧ motif 2 (T1 2 cF2) (fun x => if x.head? = some true then 1 else 0) = true ∧
    juste 2 cF2 (C0 2 cF2) = true ∧ motif 2 (C0 2 cF2) (fun _ => 0) = true ∧
    juste 2 cF2 (T2 2 cF2) = true ∧ motif 2 (T2 2 cF2) (fun x => if x = [false, false] then 0 else 1) = true ∧
    juste 2 cF2 (T3 2 cF2) = true ∧ motif 2 (T3 2 cF2) cF2 = true ∧
    juste 3 cF2 (T1 3 cF2) = true ∧ motif 3 (T1 3 cF2) (fun x => if x.head? = some true then 1 else 0) = true ∧
    juste 3 cF2 (C0 3 cF2) = true ∧ motif 3 (C0 3 cF2) (fun _ => 0) = true ∧
    juste 3 cF2 (T2 3 cF2) = true ∧
      motif 3 (T2 3 cF2) (fun x => if x = [false, false, false] then 0 else 1) = true ∧
    juste 3 cF2 (T3 3 cF2) = true ∧ motif 3 (T3 3 cF2) cF2 = true := by decide

/-- T3 n'est pas syntaxique : sa composante de degré n contient le monôme non multilinéaire
Z_(1,0)²·Z_(2,0)⋯Z_(n−1,0) (coefficient 1, contre 0 dans f_n). T2 est de degré formel n + 1. -/
theorem T3_hors_motif :
    coef (T3 3 cZ) (addE (addE (unitE 6 0) (unitE 6 0)) (qT3 3)) = 1 ∧
    coef (fPoly 3 cZ) (addE (addE (unitE 6 0) (unitE 6 0)) (qT3 3)) = 0 ∧
    degM (addE (addE (unitE 6 0) (unitE 6 0)) (qT3 3)) = 3 ∧
    (T3 3 cZ).all (fun t => decide (degM t.1 ≤ 3)) = true ∧
    (T2 3 cZ).all (fun t => decide (degM t.1 ≤ 4)) = true ∧
    (T2 3 cZ).any (fun t => decide (degM t.1 = 4)) = true := by decide

/-- Contrôle de cohérence : les tables d'essai ne sont pas nulles, donc les cases annoncées
« 0 » ou « c − 1 » sont bien fausses. -/
theorem tables_non_nulles :
    (xs 3).all (fun x => decide (cZ x ≠ 0)) = true ∧ motif 3 (T1 3 cZ) cZ = false ∧
    motif 3 (C0 3 cZ) cZ = false ∧ motif 3 (T2 3 cZ) cZ = false ∧
    motif 3 (T1 3 cF2) cF2 = false ∧ motif 3 (T2 3 cF2) cF2 = false := by decide


/-! ### (A1)–(A2) pour un polynôme homogène quelconque -/

theorem addE_replicate_zero (l : Mono) (n : Nat) (h : l.length = n) :
    addE (List.replicate n 0) l = l := by
  induction l generalizing n with
  | nil => subst h; rfl
  | cons a l ih =>
    subst h; simp only [List.length_cons, List.replicate, addE, Nat.zero_add]
    rw [ih l.length rfl]

theorem addE_assoc (a b c : Mono) : addE a (addE b c) = addE (addE a b) c := by
  induction a generalizing b c with
  | nil => rfl
  | cons x a ih =>
    cases b with
    | nil => cases c <;> rfl
    | cons y b =>
      cases c with
      | nil => rfl
      | cons z c => simp only [addE, ih]; rw [Nat.add_assoc]

theorem length_sumE (N : Nat) (ks : List Nat) (hk : ∀ k ∈ ks, k < N) : (sumE N ks).length = N := by
  induction ks with
  | nil => simp [sumE, zeroE]
  | cons k ks ih =>
    simp only [sumE]
    rw [length_addE _ _ (by rw [length_unitE, ih (fun j hj => hk j (by simp [hj]))]), length_unitE]

/-- On détache une variable d'un monôme de degré ≥ 1. -/
theorem peel (α : Mono) (h : 1 ≤ degM α) :
    ∃ k α', k < α.length ∧ α'.length = α.length ∧ α = addE (unitE α.length k) α' ∧
      degM α = degM α' + 1 := by
  induction α with
  | nil => simp [degM] at h
  | cons a l ih =>
    by_cases ha : 1 ≤ a
    · refine ⟨0, (a - 1) :: l, by simp, by simp, ?_, ?_⟩
      · simp only [List.length_cons, unitE, addE]
        rw [addE_replicate_zero l l.length rfl]; congr 1; omega
      · simp [degM]; omega
    · have hl : 1 ≤ degM l := by simp [degM] at h; omega
      obtain ⟨k, l', hk, hl', he, hd⟩ := ih hl
      refine ⟨k + 1, 0 :: l', by simp; omega, by simp [hl'], ?_, ?_⟩
      · simp only [List.length_cons, unitE, addE]; rw [← he]; congr 1; omega
      · simp [degM, hd]; omega

/-- Tout monôme de degré ≥ m s'écrit Z_(k_1)⋯Z_(k_m) · q. -/
theorem decomposition (N m : Nat) (α : Mono) (hl : α.length = N) (hd : m ≤ degM α) :
    ∃ ks q, ks.length = m ∧ (∀ k ∈ ks, k < N) ∧ α = addE (sumE N ks) q := by
  induction m generalizing α with
  | zero => exact ⟨[], α, rfl, by simp, by simp [sumE, zeroE, addE_replicate_zero α N hl]⟩
  | succ m ih =>
    obtain ⟨k, α', hk, hl', he, hdeg⟩ := peel α (by omega)
    obtain ⟨ks, q, hks, hkN, hq⟩ := ih α' (by omega) (by omega)
    refine ⟨k :: ks, q, by simp [hks], ?_, ?_⟩
    · intro j hj; simp at hj; rcases hj with rfl | hj; omega; exact hkN j hj
    · rw [he, hq, hl]; simp only [sumE]; rw [addE_assoc]

/-- Sommes de termes c · (−1)^m · Π_{j ≤ m} (Z_(k_j)² − Z_(k_j)) · q : ce sont exactement les
éléments de I^m, écrits monôme multiplicateur par monôme multiplicateur. -/
inductive InIdealPow (N m : Nat) : Poly R → Prop
  | zero : InIdealPow N m []
  | term (c : R) (ks : List Nat) (q : Mono) (G : Poly R) (hks : ks.length = m)
      (hk : ∀ k ∈ ks, k < N) (hG : InIdealPow N m G) :
      InIdealPow N m (scaleP c (elemA N ks q) ++ G)

theorem InIdealPow.nul_sur_cube {N m : Nat} (hm : 1 ≤ m) {G : Poly R} (h : InIdealPow N m G)
    (a : List R) (ha : a.length = N) (hc : Cube a) : evalP G a = 0 := by
  induction h with
  | zero => rfl
  | term c ks q G hks hk _ ih =>
    rw [evalP_append, evalP_scaleP, ih, evalP_elemA N ks hk (by intro h; subst h; simp at hks; omega)
      q a ha hc]
    grind

theorem coef_scaleP (c : R) (P : Poly R) (e : Mono) : coef (scaleP c P) e = c * coef P e := by
  unfold coef scaleP; rw [sumR_map, ← sumR_mul]
  apply sumR_congr; intro t _; by_cases h : t.1 = e <;> simp [h]; grind

theorem hom_scaleP (d : Nat) (c : R) (P : Poly R) : hom d (scaleP c P) = scaleP c (hom d P) := by
  simp only [hom, scaleP, List.filter_map]; rfl

omit [Lean.Grind.CommRing R] in
theorem hom_append (d : Nat) (P Q : Poly R) : hom d (P ++ Q) = hom d P ++ hom d Q := by
  simp [hom, List.filter_append]

/-- (A1) pour m = 1 et (A2) : pour 1 ≤ m ≤ n, tout polynôme H homogène de degré n (à N
variables) est la composante de degré n d'un élément G de I^m dont tous les termes sont de
degré ≥ n. -/
theorem lemmeA2 (N n m : Nat) (hm : m ≤ n) (H : Poly R) (hH : WF N H)
    (hdeg : ∀ t ∈ H, degM t.1 = n) :
    ∃ G : Poly R, InIdealPow N m G ∧ DegGe n G ∧ ∀ e, coef (hom n G) e = coef H e := by
  induction H with
  | nil => exact ⟨[], InIdealPow.zero, fun _ h => by simp at h, fun e => rfl⟩
  | cons t H ih =>
    obtain ⟨G, hG, hGd, hGc⟩ := ih (fun u hu => hH u (by simp [hu]))
      (fun u hu => hdeg u (by simp [hu]))
    have htn : degM t.1 = n := hdeg t (by simp)
    obtain ⟨ks, q, hks, hk, hα⟩ := decomposition N m t.1 (hH t (by simp)) (by omega)
    refine ⟨scaleP t.2 (elemA N ks q) ++ G, InIdealPow.term t.2 ks q G hks hk hG, ?_, ?_⟩
    · apply degGe_append _ hGd
      apply degGe_scaleP
      have := lemmeA_degGe (R := R) N ks hk q
      rw [← hα, htn] at this; exact this
    · intro e
      rw [hom_append, coef_append, hom_scaleP, coef_scaleP, hGc e]
      have h1 := lemmeA_coef (R := R) N ks hk q e
      rw [← hα, htn] at h1
      rw [h1]
      show _ = (if t.1 = e then t.2 else 0) + coef H e
      by_cases h : e = t.1
      · subst h; simp; grind
      · have : ¬ t.1 = e := fun h' => h h'.symm
        simp [h, this]; grind


/-! ## Corollaire et théorème principal -/

/-- Corollaire, point 1 : la case S d'un P fonctionnel est juste si et seulement si δ_S(P) = 0. -/
theorem corollaire_iff (N : Nat) (P f : Poly R) (hP : WF N P) (hf : WF N f) (hml : Multilin f)
    (hcube : ∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a)
    (S : List Bool) (hS : S.length = N) :
    coef P (mlE S) = coef f (mlE S) ↔ defect P S = 0 := by
  rw [lemmeB2 N P f hP hf hml hcube S hS]
  constructor
  · intro h
    have : defect P S = coef f (mlE S) - (coef f (mlE S) - defect P S) := by grind
    rw [this, h]; grind
  · intro h; rw [h]; grind

/-- Théorème principal : conjonction des énoncés contrôlés (voir `formalisation.md`). -/
theorem principal (R : Type) [Lean.Grind.CommRing R] :
    -- (A1)–(A2) : tout H homogène de degré n est la composante de degré n d'un élément de I^m,
    -- 1 ≤ m ≤ n, dont tous les termes sont de degré ≥ n ; cet élément s'annule sur le cube.
    (∀ (N n m : Nat), m ≤ n → ∀ H : Poly R, WF N H → (∀ t ∈ H, degM t.1 = n) →
      ∃ G : Poly R, InIdealPow N m G ∧ DegGe n G ∧ ∀ e, coef (hom n G) e = coef H e) ∧
    (∀ (N m : Nat), 1 ≤ m → ∀ G : Poly R, InIdealPow N m G →
      ∀ a : List R, a.length = N → Cube a → evalP G a = 0) ∧
    -- (A3) seuil
    (∀ (N : Nat) (ks : List Nat), (∀ k ∈ ks, k < N) → ∀ (Q : Poly R) (e : Mono),
      degM e < ks.length → coef (mulP (genProd N ks) Q) e = 0) ∧
    -- (A4)/(A1) pour un monôme : −(Z_k² − Z_k)·q a pour composante de degré deg(Z_k q) le
    -- seul monôme Z_k·q, et tous ses termes sont de degré ≥ deg(Z_k q)
    (∀ (N k : Nat), k < N → ∀ q : Mono,
      hom (degM (addE (sumE N [k]) q)) (elemA N [k] q : Poly R) = [(addE (sumE N [k]) q, 1)] ∧
      DegGe (degM (addE (sumE N [k]) q)) (elemA N [k] q : Poly R)) ∧
    -- (A5) les éléments de I de degré ≤ |S| ne touchent pas la case S
    (∀ (N : Nat) (g : Poly R), WF N g → (∀ a : List R, a.length = N → Cube a → evalP g a = 0) →
      ∀ S : List Bool, S.length = N → (∀ t ∈ g, degM t.1 ≤ degM (mlE S)) → coef g (mlE S) = 0) ∧
    -- (B1)
    (∀ (N : Nat) (P f : Poly R), WF N P → WF N f → Multilin f →
      (∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a) →
      ∀ S : List Bool, S.length = N → suppSum P S = coef f (mlE S)) ∧
    -- (B2)
    (∀ (N : Nat) (P f : Poly R), WF N P → WF N f → Multilin f →
      (∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a) →
      ∀ S : List Bool, S.length = N → coef P (mlE S) = coef f (mlE S) - defect P S) ∧
    (∀ (e : Mono) (S : List Bool), supp e = S → e ≠ mlE S → degM (mlE S) + 1 ≤ degM e) ∧
    -- (B4)
    (∀ (N : Nat) (P f : Poly R), WF N P → WF N f → Multilin f →
      (∀ a : List R, a.length = N → Cube a → evalP P a = evalP f a) →
      ∀ S : List Bool, S.length = N → alt S (evalP P) = coef f (mlE S)) ∧
    -- T1, C0 fonctionnels (toute table, tout n)
    (∀ (k : Nat) (P : Poly R) (a : List R), Cube a → evalP (sqVar k P) a = evalP P a) ∧
    -- T2 général
    (∀ (N k : Nat), k < N → ∀ (C : Poly R) (q : Mono),
      (∀ a : List R, a.length = N → Cube a →
        evalP (C ++ mulP (gen N k) (monoP q)) a = evalP C a) ∧
      coef (C ++ mulP (gen N k) (monoP q)) (addE (unitE N k) q)
        = coef C (addE (unitE N k) q) - 1) ∧
    -- témoins calculés, n = 2 et 3, sur ℤ et 𝔽₂
    (juste 3 cZ (T1 3 cZ) = true ∧ motif 3 (T1 3 cZ) (fun x => if x.head? = some true then cZ x else 0) = true ∧
     juste 3 cZ (C0 3 cZ) = true ∧ motif 3 (C0 3 cZ) (fun _ => 0) = true ∧
     juste 3 cZ (T2 3 cZ) = true ∧
       motif 3 (T2 3 cZ) (fun x => if x = [false, false, false] then cZ x - 1 else cZ x) = true ∧
     juste 3 cZ (T3 3 cZ) = true ∧ motif 3 (T3 3 cZ) cZ = true) := by
  refine ⟨fun N n m hm H hH hd => lemmeA2 N n m hm H hH hd,
    fun N m hm G hG a ha hc => InIdealPow.nul_sur_cube hm hG a ha hc,
    fun N ks hk Q e he => seuil N ks hk Q e he,
    fun N k hk q => ⟨lemmeA_hom N [k] (by simpa using hk) q, lemmeA_degGe N [k] (by simpa using hk) q⟩,
    fun N g hg hz S hS hd => lemmeA5 N g hg hz S hS hd,
    fun N P f hP hf hml hc S hS => lemmeB1 N P f hP hf hml hc S hS,
    fun N P f hP hf hml hc S hS => lemmeB2 N P f hP hf hml hc S hS,
    fun e S hs hne => degre_hors_ml e S hs hne,
    fun N P f hP hf hml hc S hS => lemmeB4 N P f hP hf hml hc S hS,
    fun k P a hc => sqVar_fonctionnel k P a hc,
    fun N k hk C q => temoinT2_general N k hk C q,
    witnesses_Z_n3⟩

end Cyc88

#print axioms Cyc88.principal
#print axioms Cyc88.lemmeA2
#print axioms Cyc88.seuil
#print axioms Cyc88.lemmeA_hom
#print axioms Cyc88.lemmeA5
#print axioms Cyc88.lemmeA5_hom
#print axioms Cyc88.lemmeB1
#print axioms Cyc88.lemmeB2
#print axioms Cyc88.degre_hors_ml
#print axioms Cyc88.lemmeB3_deg
#print axioms Cyc88.lemmeB4
#print axioms Cyc88.corollaire_iff
#print axioms Cyc88.sqVar_fonctionnel
#print axioms Cyc88.temoinT2_general
#print axioms Cyc88.case_fausse
#print axioms Cyc88.witnesses_Z_n2
#print axioms Cyc88.witnesses_Z_n3
#print axioms Cyc88.witnesses_F2
#print axioms Cyc88.T3_hors_motif
#print axioms Cyc88.tables_non_nulles
