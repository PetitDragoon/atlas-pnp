/-
CYC-0089 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0089.md` contrôlées ici.

I. Théorème 3 (potentiel), cœur combinatoire.
   Un horaire est une liste d'éléments d'un type à égalité décidable ; une étiquette
   est un couple (a, d) d'horaires. `hdist` est la distance de Hamming sur des listes
   de même longueur. `compteDans P x` compte les positions de x dont la lettre vérifie P
   (statistique H quand P sélectionne les lettres hautes).
   * `compte_lipschitz` : φ = compteDans P est 1-lipschitzienne pour `hdist`.
   * `S_dans_Bprime` : si φ(d_u) − φ(a_u) ≥ R, alors dist(a_u, d_u) ≥ R (u ∈ B′).
   * `arc_monte` : si de plus dist(d_u, a_w) ≤ R − 1, alors φ(a_w) ≥ φ(a_u) + 1.
   * `chemin_monte`, `pas_de_cycle` : aucun cycle orienté dans S_φ.
   Ces énoncés valent pour toute φ entière 1-lipschitzienne (hypothèse `Lipschitz`).

II. Lemme 2 (bloc triangulaire), sous forme d'injectivité.
   * `noyau_triangulaire` : une matrice k × k à coefficients entiers, triangulaire
     inférieure et de diagonale 1, a un noyau nul.
   * `bloc_triangulaire` : pour M admissible et une suite u₀, …, u_{k−1} d'étiquettes
     distinctes de B′ sans arc u_i → u_j pour i < j, la sous-matrice principale de I − M
     sur cette suite a un noyau nul.
   * `bloc_potentiel` : même conclusion pour une suite de S_φ rangée par φ(a)
     décroissant (au sens large) : c'est la conclusion du théorème 3, sous forme
     d'injectivité.
   NON formalisé : rang(I − M) ≥ rang d'une sous-matrice principale, et l'égalité
   « noyau nul ⟺ rang plein » (algèbre linéaire sur un corps).

III. Faits finis par `decide` : |S_H| = D·ρ sur (2,2,1), (2,3,2), (2,4,3), (3,2,2)
   (`tailles_SH`) ; contrôle exhaustif de `arc_monte` sur (2,3,2) ; les trois
   certificats d'ensembles acycliques du théorème 9 (`cert232_ok`, `cert243_ok`,
   `cert322_ok`), qui donnent, via `certificat_minore`, l'injectivité de la
   sous-matrice de I − M (8, 10 et 8 lignes) pour toute M admissible.

IV. Arithmétique de la chaîne : (P2) 4·r^{4Q} ≤ n (`plancher_P2`), l'hérédité du
   binôme central du théorème 4 (b), et l'inégalité (R + 2)² ≤ 1,1R² + 44 de (P6).
-/

namespace Cyc89

/-! ## I. Distance de Hamming et statistique de comptage -/

section Mots

variable {α : Type} [DecidableEq α]

/-- Distance de Hamming : nombre de positions où deux listes diffèrent
(sur la partie commune ; on ne l'emploie que pour des listes de même longueur). -/
def hdist : List α → List α → Nat
  | a :: l, b :: m => (if a = b then 0 else 1) + hdist l m
  | _, _ => 0

/-- Nombre de positions de x dont la lettre vérifie P. -/
def compteDans (P : α → Bool) : List α → Nat
  | [] => 0
  | a :: l => (if P a then 1 else 0) + compteDans P l

theorem hdist_self : ∀ x : List α, hdist x x = 0
  | [] => rfl
  | a :: l => by simp [hdist, hdist_self l]

theorem hdist_comm : ∀ x y : List α, hdist x y = hdist y x
  | [], [] => rfl
  | [], _ :: _ => rfl
  | _ :: _, [] => rfl
  | a :: l, b :: m => by
    have h := hdist_comm l m
    by_cases hab : a = b
    · subst hab; simp [hdist, h]
    · have hba : b ≠ a := fun e => hab e.symm
      simp [hdist, hab, hba, h]

/-- φ = compteDans P vérifie φ(x) ≤ φ(y) + dist(x, y) pour deux mots de même longueur. -/
theorem compte_le (P : α → Bool) :
    ∀ x y : List α, x.length = y.length → compteDans P x ≤ compteDans P y + hdist x y
  | [], [], _ => Nat.le_refl 0
  | [], _ :: _, h => by simp at h
  | _ :: _, [], h => by simp at h
  | a :: l, b :: m, h => by
    simp only [List.length_cons, Nat.add_right_cancel_iff] at h
    have ih := compte_le P l m h
    by_cases hab : a = b
    · subst hab
      simp only [compteDans, hdist]
      omega
    · simp only [compteDans, hdist, if_neg hab]
      split <;> split <;> omega

/-- Lipschitz au sens entier : |φ(x) − φ(y)| ≤ dist(x, y), sur des mots de longueur Q. -/
def Lipschitz (Q : Nat) (φ : List α → Int) : Prop :=
  ∀ x y : List α, x.length = Q → y.length = Q → φ x - φ y ≤ (hdist x y : Int)

/-- La statistique de comptage est 1-lipschitzienne (cœur du théorème 3 pour φ = H). -/
theorem compte_lipschitz (P : α → Bool) (Q : Nat) :
    Lipschitz Q (fun x => (compteDans P x : Int)) := by
  intro x y hx hy
  have h := compte_le P x y (by rw [hx, hy])
  show (compteDans P x : Int) - compteDans P y ≤ hdist x y
  omega

end Mots

/-! ## Étiquettes, ensemble S_φ, arcs du graphe G_R -/

section Potentiel

variable {α : Type} [DecidableEq α]

/-- Une étiquette u = (a_u, d_u). -/
abbrev Etiquette (α : Type) := List α × List α

/-- u ∈ S_φ : horaires de longueur Q et φ(d_u) − φ(a_u) ≥ R. -/
def dansS (Q R : Nat) (φ : List α → Int) (u : Etiquette α) : Prop :=
  u.1.length = Q ∧ u.2.length = Q ∧ φ u.1 + R ≤ φ u.2

/-- Arc u → w de G_R (sans exiger u ≠ w) : |E(u, w)| = dist(d_u, a_w) ≤ R − 1.
Pour R ≥ 1 (hypothèse de l'énoncé), `hdist + 1 ≤ R` équivaut à `hdist ≤ R − 1`. -/
def arc (R : Nat) (u w : Etiquette α) : Prop := hdist u.2 w.1 + 1 ≤ R

/-- u ∈ B′ : |E(u, u)| = dist(a_u, d_u) ≥ R. -/
def dansBprime (R : Nat) (u : Etiquette α) : Prop := R ≤ hdist u.1 u.2

/-- Théorème 3, premier point : S_φ ⊂ B′. -/
theorem S_dans_Bprime {Q R : Nat} {φ : List α → Int} (hφ : Lipschitz Q φ)
    {u : Etiquette α} (hu : dansS Q R φ u) : dansBprime R u := by
  obtain ⟨ha, hd, hR⟩ := hu
  have h := hφ u.2 u.1 hd ha
  rw [hdist_comm] at h
  show R ≤ hdist u.1 u.2
  omega

/-- Théorème 3, cœur : le long d'un arc partant de S_φ, φ(a) croît strictement.
Seul u doit être dans S_φ ; de w on n'emploie que la longueur de a_w. -/
theorem arc_monte {Q R : Nat} {φ : List α → Int} (hφ : Lipschitz Q φ)
    {u w : Etiquette α} (hu : dansS Q R φ u) (hw : w.1.length = Q) (h : arc R u w) :
    φ u.1 + 1 ≤ φ w.1 := by
  obtain ⟨_, hd, hR⟩ := hu
  have hl := hφ u.2 w.1 hd hw
  unfold arc at h
  omega

/-- Chemin orienté u → w₁ → … → w_m dans G_R. -/
def chemin (R : Nat) : Etiquette α → List (Etiquette α) → Prop
  | _, [] => True
  | u, w :: l => arc R u w ∧ chemin R w l

/-- Dernier sommet d'un chemin. -/
def dernier : Etiquette α → List (Etiquette α) → Etiquette α
  | u, [] => u
  | _, w :: l => dernier w l

/-- Le long d'un chemin de longueur m dans S_φ, φ(a) croît d'au moins m. -/
theorem chemin_monte {Q R : Nat} {φ : List α → Int} (hφ : Lipschitz Q φ) :
    ∀ (l : List (Etiquette α)) (u : Etiquette α), dansS Q R φ u →
      (∀ w ∈ l, dansS Q R φ w) → chemin R u l →
      φ u.1 + l.length ≤ φ (dernier u l).1
  | [], _, _, _, _ => by simp [dernier]
  | w :: l, u, hu, hl, hc => by
    have hw : dansS Q R φ w := hl w (by simp)
    have h1 := arc_monte hφ hu hw.1 hc.1
    have h2 := chemin_monte hφ l w hw (fun x hx => hl x (by simp [hx])) hc.2
    simp only [dernier, List.length_cons]
    omega

/-- Théorème 3, acyclicité : un chemin dans S_φ qui revient à son départ est vide. -/
theorem pas_de_cycle {Q R : Nat} {φ : List α → Int} (hφ : Lipschitz Q φ)
    (u : Etiquette α) (l : List (Etiquette α)) (hu : dansS Q R φ u)
    (hl : ∀ w ∈ l, dansS Q R φ w) (hc : chemin R u l) (hret : dernier u l = u) :
    l = [] := by
  have h := chemin_monte hφ l u hu hl hc
  rw [hret] at h
  cases l with
  | nil => rfl
  | cons w l => simp only [List.length_cons] at h; omega

/-- Le théorème 3 pour φ = H (lettres hautes sélectionnées par P) : les trois conclusions. -/
theorem potentiel_H (P : α → Bool) (Q R : Nat) (u w : Etiquette α)
    (hu : dansS Q R (fun x => (compteDans P x : Int)) u) (hw : w.1.length = Q)
    (h : arc R u w) :
    dansBprime R u ∧ compteDans P u.1 + 1 ≤ compteDans P w.1 := by
  refine ⟨S_dans_Bprime (compte_lipschitz P Q) hu, ?_⟩
  have := arc_monte (compte_lipschitz P Q) hu hw h
  omega

end Potentiel

/-! ## II. Lemme 2 : bloc triangulaire, sous forme d'injectivité -/

section Triangulaire

/-- Σ_{j < k} f(j), à valeurs entières. -/
def sommeF : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | k + 1, f => sommeF k f + f k

theorem sommeF_zero : ∀ (k : Nat) (f : Nat → Int), (∀ j, j < k → f j = 0) → sommeF k f = 0
  | 0, _, _ => rfl
  | k + 1, f, h => by
    simp only [sommeF]
    rw [sommeF_zero k f (fun j hj => h j (by omega)), h k (by omega)]
    rfl

/-- Une somme dont tous les termes sauf le i-ième sont nuls vaut ce terme. -/
theorem sommeF_un : ∀ (k i : Nat) (f : Nat → Int), i < k →
    (∀ j, j < k → j ≠ i → f j = 0) → sommeF k f = f i
  | 0, _, _, hi, _ => absurd hi (Nat.not_lt_zero _)
  | k + 1, i, f, hi, h => by
    simp only [sommeF]
    by_cases hik : i = k
    · subst hik
      rw [sommeF_zero i f (fun j hj => h j (by omega) (by omega))]
      simp
    · rw [sommeF_un k i f (by omega) (fun j hj hji => h j (by omega) hji),
        h k (by omega) (fun e => hik e.symm)]
      simp

/-- Une matrice k × k entière, triangulaire inférieure (A i j = 0 pour i < j) et de
diagonale 1, a un noyau nul : A v = 0 entraîne v = 0. -/
theorem noyau_triangulaire (k : Nat) (A : Nat → Nat → Int)
    (htri : ∀ i j, i < j → j < k → A i j = 0) (hdiag : ∀ i, i < k → A i i = 1)
    (v : Nat → Int) (hv : ∀ i, i < k → sommeF k (fun j => A i j * v j) = 0) :
    ∀ i, i < k → v i = 0 := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    have hs : sommeF k (fun j => A i j * v j) = A i i * v i := by
      apply sommeF_un k i _ hi
      intro j hj hji
      rcases Nat.lt_or_gt_of_ne hji with hlt | hgt
      · rw [ih j hlt hj, Int.mul_zero]
      · rw [htri i j hgt hj, Int.zero_mul]
    have := hv i hi
    rw [hs, hdiag i hi, Int.one_mul] at this
    exact this

variable {α : Type} [DecidableEq α]

/-- M est admissible pour R : M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1. -/
def Admissible (R : Nat) (M : Etiquette α → Etiquette α → Int) : Prop :=
  ∀ u w, M u w ≠ 0 → arc R u w

/-- Coefficient (u, w) de I − M. -/
def IdMoins (M : Etiquette α → Etiquette α → Int) (u w : Etiquette α) : Int :=
  (if u = w then 1 else 0) - M u w

/-- Lemme 2, forme ordonnée : pour M admissible et une suite u₀, …, u_{k−1}
d'étiquettes distinctes de B′ sans arc u_i → u_j pour i < j, la sous-matrice
principale de I − M sur cette suite a un noyau nul. -/
theorem bloc_triangulaire (R : Nat) (M : Etiquette α → Etiquette α → Int)
    (hM : Admissible R M) (k : Nat) (U : Nat → Etiquette α)
    (hB : ∀ i, i < k → dansBprime R (U i))
    (hdist : ∀ i j, i < j → j < k → U i ≠ U j)
    (hsans : ∀ i j, i < j → j < k → ¬ arc R (U i) (U j))
    (v : Nat → Int)
    (hv : ∀ i, i < k → sommeF k (fun j => IdMoins M (U i) (U j) * v j) = 0) :
    ∀ i, i < k → v i = 0 := by
  apply noyau_triangulaire k (fun i j => IdMoins M (U i) (U j)) _ _ v hv
  · intro i j hij hj
    have hM0 : M (U i) (U j) = 0 := by
      apply Classical.byContradiction
      intro hne
      exact hsans i j hij hj (hM _ _ hne)
    simp [IdMoins, hdist i j hij hj, hM0]
  · intro i hi
    have hM0 : M (U i) (U i) = 0 := by
      apply Classical.byContradiction
      intro hne
      have ha := hM _ _ hne
      have hb := hB i hi
      unfold arc at ha
      unfold dansBprime at hb
      rw [hdist_comm] at ha
      omega
    simp [IdMoins, hM0]

/-- Théorème 3, conclusion (forme d'injectivité) : toute suite d'étiquettes distinctes
de S_φ rangée par φ(a) décroissant au sens large porte une sous-matrice principale de
I − M de noyau nul, pour toute M admissible. Avec rang ≥ rang d'une sous-matrice
principale (hors de Lean), cela donne c ≥ k. -/
theorem bloc_potentiel {Q R : Nat} {φ : List α → Int} (hφ : Lipschitz Q φ)
    (M : Etiquette α → Etiquette α → Int) (hM : Admissible R M)
    (k : Nat) (U : Nat → Etiquette α)
    (hS : ∀ i, i < k → dansS Q R φ (U i))
    (hdist : ∀ i j, i < j → j < k → U i ≠ U j)
    (htri : ∀ i j, i < j → j < k → φ (U j).1 ≤ φ (U i).1)
    (v : Nat → Int)
    (hv : ∀ i, i < k → sommeF k (fun j => IdMoins M (U i) (U j) * v j) = 0) :
    ∀ i, i < k → v i = 0 := by
  apply bloc_triangulaire R M hM k U (fun i hi => S_dans_Bprime hφ (hS i hi)) hdist _ v hv
  intro i j hij hj ha
  have h1 := arc_monte hφ (hS i (by omega)) (hS j hj).1 ha
  have h2 := htri i j hij hj
  omega

end Triangulaire

/-! ## III. Faits finis vérifiés par `decide` (lettres codées par des entiers) -/

section Finis

instance (R : Nat) (u : Etiquette Nat) : Decidable (dansBprime R u) :=
  inferInstanceAs (Decidable (R ≤ _))

instance (R : Nat) (u w : Etiquette Nat) : Decidable (arc R u w) :=
  inferInstanceAs (Decidable (_ + 1 ≤ R))

/-- Les mots de longueur Q sur les lettres 0, …, r − 1. -/
def mots (r : Nat) : Nat → List (List Nat)
  | 0 => [[]]
  | Q + 1 => (List.range r).flatMap (fun g => (mots r Q).map (g :: ·))

/-- Toutes les étiquettes de B = [r]^Q × [r]^Q. -/
def etiquettes (r Q : Nat) : List (Etiquette Nat) :=
  (mots r Q).flatMap (fun a => (mots r Q).map (fun d => (a, d)))

/-- Les lettres hautes : les ⌊r/2⌋ plus grandes. -/
def haute (r : Nat) (g : Nat) : Bool := decide (r - r / 2 ≤ g)

/-- |S_H| : nombre d'étiquettes avec H(d) − H(a) ≥ R. -/
def tailleSH (r Q R : Nat) : Nat :=
  ((etiquettes r Q).filter
    (fun u => decide (compteDans (haute r) u.1 + R ≤ compteDans (haute r) u.2))).length

set_option maxRecDepth 100000 in
/-- |S_H| = D·ρ sur quatre petits cas : 5 = 16·5/16 pour (2, 2, 1) ; 7 = 64·7/64 pour
(2, 3, 2) ; 9 = 256·9/256 pour (2, 4, 3) ; 4 = 81·4/81 pour (3, 2, 2). Ce sont les
valeurs « le potentiel seul donne 7, 9 et 4 » du contrôle C6. -/
theorem tailles_SH :
    (etiquettes 2 2).length = 16 ∧ tailleSH 2 2 1 = 5 ∧
    (etiquettes 2 3).length = 64 ∧ tailleSH 2 3 2 = 7 ∧
    (etiquettes 2 4).length = 256 ∧ tailleSH 2 4 3 = 9 ∧
    (etiquettes 3 2).length = 81 ∧ tailleSH 3 2 2 = 4 := by
  decide

/-- Contrôle exhaustif de `arc_monte` pour H sur (2, 3, 2) : pour tous u, w de S_H
avec un arc u → w, H(a_w) ≥ H(a_u) + 1. -/
theorem arc_monte_232 :
    ((etiquettes 2 3).filter (fun u => decide (compteDans (haute 2) u.1 + 2
        ≤ compteDans (haute 2) u.2))).all (fun u =>
      ((etiquettes 2 3).filter (fun w => decide (compteDans (haute 2) w.1 + 2
        ≤ compteDans (haute 2) w.2))).all (fun w =>
        !decide (arc 2 u w) || decide (compteDans (haute 2) u.1 + 1
          ≤ compteDans (haute 2) w.1))) = true := by
  decide

/-- Une suite certifiée : étiquettes de B′, distinctes, sans arc u_i → u_j pour i < j. -/
def Certificat (R : Nat) (L : List (Etiquette Nat)) : Prop :=
  (∀ i ∈ List.range L.length, dansBprime R (L.getD i ([], []))) ∧
  (∀ i ∈ List.range L.length, ∀ j ∈ List.range L.length, i < j →
    L.getD i ([], []) ≠ L.getD j ([], [])) ∧
  (∀ i ∈ List.range L.length, ∀ j ∈ List.range L.length, i < j →
    ¬ arc R (L.getD i ([], [])) (L.getD j ([], [])))

/-- Tout certificat de longueur k minore le rang résiduel (sous forme d'injectivité). -/
theorem certificat_minore (R : Nat) (L : List (Etiquette Nat)) (hL : Certificat R L)
    (M : Etiquette Nat → Etiquette Nat → Int) (hM : Admissible R M) (v : Nat → Int)
    (hv : ∀ i, i < L.length → sommeF L.length
      (fun j => IdMoins M (L.getD i ([], [])) (L.getD j ([], [])) * v j) = 0) :
    ∀ i, i < L.length → v i = 0 :=
  bloc_triangulaire R M hM L.length (fun i => L.getD i ([], []))
    (fun i hi => hL.1 i (List.mem_range.mpr hi))
    (fun i j hij hj => hL.2.1 i (List.mem_range.mpr (by omega)) j (List.mem_range.mpr hj) hij)
    (fun i j hij hj => hL.2.2 i (List.mem_range.mpr (by omega)) j (List.mem_range.mpr hj) hij)
    v hv

/-- Théorème 9 (ii), minoration : la suite de 8 étiquettes pour (r, Q, R) = (2, 3, 2). -/
def cert232 : List (Etiquette Nat) :=
  [([0,0,0],[1,1,0]), ([0,0,1],[1,1,0]), ([0,1,1],[1,1,0]), ([1,0,1],[1,1,0]),
   ([0,0,0],[1,0,1]), ([0,1,1],[1,0,1]), ([0,0,0],[0,1,1]), ([0,0,0],[1,1,1])]

/-- Théorème 9 (iii), minoration : la suite de 10 étiquettes pour (2, 4, 3). -/
def cert243 : List (Etiquette Nat) :=
  [([0,0,0,0],[1,1,1,0]), ([0,0,0,1],[1,1,1,0]), ([0,0,1,1],[1,1,1,0]),
   ([0,1,0,1],[1,1,1,0]), ([1,0,0,1],[1,1,1,0]), ([0,0,0,0],[1,1,0,1]),
   ([0,0,1,1],[1,1,0,1]), ([0,0,0,0],[0,1,1,1]), ([0,0,0,0],[1,0,1,1]),
   ([0,0,0,0],[1,1,1,1])]

/-- Théorème 9 (iv), minoration : les 8 étiquettes pour (3, 2, 2), dans l'ordre
inverse de la démonstration (l'ordre écrit n'est pas un ordre sans arc montant ;
l'ordre inverse l'est). -/
def cert322 : List (Etiquette Nat) :=
  [([1,1],[2,2]), ([1,0],[2,2]), ([0,1],[2,2]), ([0,1],[1,2]),
   ([0,0],[2,2]), ([0,0],[2,1]), ([0,0],[1,2]), ([0,0],[1,1])]

theorem cert232_ok : cert232.length = 8 ∧ Certificat 2 cert232 := by
  unfold Certificat; decide

theorem cert243_ok : cert243.length = 10 ∧ Certificat 3 cert243 := by
  unfold Certificat; decide

theorem cert322_ok : cert322.length = 8 ∧ Certificat 2 cert322 := by
  unfold Certificat; decide

/-- Les mots des certificats sont dans [r]^Q (lettres < r, longueur Q). -/
theorem certificats_dans_B :
    cert232.all (fun u => decide (u ∈ etiquettes 2 3)) = true ∧
    cert243.all (fun u => decide (u ∈ etiquettes 2 4)) = true ∧
    cert322.all (fun u => decide (u ∈ etiquettes 3 2)) = true := by
  decide

end Finis

/-! ## IV. Une inégalité de la chaîne du plancher (P2) -/

/-- (P2) : 12·D² ≤ M ≤ 3n avec D = r^{2Q} donne 4·r^{4Q} ≤ n, soit D² ≤ n/4. -/
theorem plancher_P2 (r Q n M : Nat) (h1 : 12 * (r ^ (2 * Q)) ^ 2 ≤ M) (h2 : M ≤ 3 * n) :
    4 * r ^ (4 * Q) ≤ n := by
  have e : (r ^ (2 * Q)) ^ 2 = r ^ (4 * Q) := by
    rw [← Nat.pow_mul]; congr 1; omega
  rw [e] at h1
  omega

/-- Théorème 4 (b), hérédité de C(2Q, Q) ≥ 4^Q/(2√Q) : (2Q + 1)²(Q + 1) ≥ 4Q(Q + 1)²,
c'est-à-dire 4Q³ + 8Q² + 5Q + 1 ≥ 4Q³ + 8Q² + 4Q. -/
theorem heredite_binome_central (Q : Nat) :
    4 * Q * (Q + 1) * (Q + 1) ≤ (2 * Q + 1) * (2 * Q + 1) * (Q + 1) := by
  have e1 : (2 * Q + 1) * (2 * Q + 1) * (Q + 1) = 4 * (Q * Q * Q) + 8 * (Q * Q) + 5 * Q + 1 := by
    grind
  have e2 : 4 * Q * (Q + 1) * (Q + 1) = 4 * (Q * Q * Q) + 8 * (Q * Q) + 4 * Q := by
    grind
  omega

theorem carre_pos (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h

/-- (P6) : (R + 2)² ≤ 1,1·R² + 44, écrit 10(R + 2)² ≤ 11R² + 440 ; l'écart vaut (R − 20)². -/
theorem plancher_P6 (R : Nat) : 10 * ((R + 2) * (R + 2)) ≤ 11 * (R * R) + 440 := by
  have h := carre_pos ((R : Int) - 20)
  have e : ((R : Int) - 20) * ((R : Int) - 20) = (R : Int) * R - 40 * R + 400 := by grind
  have e2 : 10 * ((R + 2) * (R + 2)) = 10 * (R * R) + 40 * R + 40 := by grind
  have e3 : ((R * R : Nat) : Int) = (R : Int) * R := by simp
  omega

end Cyc89

#print axioms Cyc89.hdist_comm
#print axioms Cyc89.compte_le
#print axioms Cyc89.compte_lipschitz
#print axioms Cyc89.S_dans_Bprime
#print axioms Cyc89.arc_monte
#print axioms Cyc89.chemin_monte
#print axioms Cyc89.pas_de_cycle
#print axioms Cyc89.potentiel_H
#print axioms Cyc89.sommeF_un
#print axioms Cyc89.noyau_triangulaire
#print axioms Cyc89.bloc_triangulaire
#print axioms Cyc89.bloc_potentiel
#print axioms Cyc89.tailles_SH
#print axioms Cyc89.arc_monte_232
#print axioms Cyc89.certificat_minore
#print axioms Cyc89.cert232_ok
#print axioms Cyc89.cert243_ok
#print axioms Cyc89.cert322_ok
#print axioms Cyc89.certificats_dans_B
#print axioms Cyc89.plancher_P2
#print axioms Cyc89.heredite_binome_central
#print axioms Cyc89.plancher_P6
