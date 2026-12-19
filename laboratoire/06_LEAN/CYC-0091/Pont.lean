/-
CYC-0091 · Formalisation (phase 7), sans Mathlib (préambule `Init` seul).

Pièces de la démonstration `05_PROOFS/DRAFTS/CYC-0091.md` contrôlées ici. Les identités de
polynômes sont prouvées en tout point entier (variables x_{v,a} ∈ ℤ) ; les faits finis sur
G_{k,r} sont prouvés par `decide` sur une liste de couples (k, r) ; les arguments généraux
sont prouvés sous des hypothèses nommées, puis ces hypothèses sont vérifiées par `decide`
sur les mêmes couples. Jamais d'évaluation native.

I.   Identités de polynômes : Φ(a, c) + Φ(c, a) = 2X_aX_c, f_Q = Σ_{∂Q} σ − 2 (§ 5.4).
II.  Substitution σ_e du théorème 6.2, sur une face : σ ∈ {0, 1} et σ² = σ sur toute
     coloration de deux sommets ; sur toute coloration propre du 4-cycle et pour les 16 choix
     de sens de référence, Σ_{∂Q} σ_e ≡ c_Q (mod 2) et π_Q(σ) = 0.
III. G_{k,r} (théorème 5.1, lemme 6.1), pour k ≤ 3, r ≤ 3 et (k, r) = (4, 3) : comptes,
     faces 4-cycles, deux faces par arête, liens en cycles, n(2r − 1) arêtes cohérentes,
     Σ c_Q = n(2r − 1).
IV.  Lemme 6.3 : preuve abstraite de (L1) et (L2) à partir des deux familles de chemins du
     dual ; hypothèses vérifiées sur les mêmes couples.
V.   Théorème 6.4, cœur combinatoire (BGIP, lemme 12 et fin du théorème 10) : bord d'une
     différence symétrique, additivité des charges, transitivité de la relation sur les
     monômes signés sous l'hypothèse de coupe, 1 ≢ −1 par connexité, classe d'un axiome.
VI.  Q1-d (proposition 5.3) : ∂₂λ = 0 ⇒ λ = 0 dès que a = −a ⇒ a = 0 ; Q1-c
     (proposition 5.2) : identité en tout point entier, puis parité.

NON formalisé : l'idéal I_d et le degré d'une réfutation, le lemme 0.4 (complétude locale)
qui transforme « nul sur les colorations propres » en appartenance à I_d, le passage
« égalité en tout point entier ⇒ égalité dans ℤ[x] », l'opérateur de réduction R de BGIP et
la conclusion « pas de réfutation PC de degré d », la structure de G_{k,r} pour k, r
quelconques.
-/

namespace Cyc91

/-! # I. Identités polynomiales sur ℤ (§ 0.1, (F1), § 5.4) -/

/-- Un point : valeurs entières des variables x_{v,a}. -/
abbrev Pt := Nat → Fin 3 → Int

/-- Pas montant s(u, v) = σ_{u→v} = Σ_a x_{u,a} x_{v,a+1}. -/
def s (x : Pt) (u v : Nat) : Int := x u 0 * x v 1 + x u 1 * x v 2 + x u 2 * x v 0
/-- X_u = Σ_a x_{u,a}. -/
def X (x : Pt) (u : Nat) : Int := x u 0 + x u 1 + x u 2
/-- E1(u, v) = s(u, v) + s(v, u) − 1. -/
def E1 (x : Pt) (u v : Nat) : Int := s x u v + s x v u - 1
/-- Φ(u, w) = Σ_a x_{u,a} x_{w,a} + 2 Σ_a x_{u,a} x_{w,a+2}. -/
def Phi (x : Pt) (u w : Nat) : Int :=
  (x u 0 * x w 0 + x u 1 * x w 1 + x u 2 * x w 2) + 2 * (x u 0 * x w 2 + x u 1 * x w 0 + x u 2 * x w 1)
/-- E2(u, v, w) = s(u, v) + s(v, w) − Φ(u, w). -/
def E2 (x : Pt) (u v w : Nat) : Int := s x u v + s x v w - Phi x u w
/-- f_Q = E2(a, b, c) + E2(c, d, a) + 2(X_a X_c − 1) pour la face Q = (a, b, c, d). -/
def fQ (x : Pt) (a b c d : Nat) : Int := E2 x a b c + E2 x c d a + 2 * (X x a * X x c - 1)

/-- Φ(a, c) + Φ(c, a) = 2 X_a X_c, identité de polynômes (en tout point entier). -/
theorem phi_symetrise (x : Pt) (a c : Nat) : Phi x a c + Phi x c a = 2 * (X x a * X x c) := by
  unfold Phi X; grind

/-- § 5.4 : f_Q = σ_{a→b} + σ_{b→c} + σ_{c→d} + σ_{d→a} − 2, identité de polynômes. -/
theorem face_identite (x : Pt) (a b c d : Nat) :
    fQ x a b c d = s x a b + s x b c + s x c d + s x d a - 2 := by
  have h := phi_symetrise x a c
  unfold fQ E2
  omega

/-- Le certificat de X_a X_c − 1 : X_a (X_c − 1) + (X_a − 1). -/
theorem XX_certificat (x : Pt) (a c : Nat) :
    X x a * X x c - 1 = X x a * (X x c - 1) + (X x a - 1) := by
  grind

/-! # II. Substitution σ_e du théorème 6.2, sur une face -/

/-- Point indicateur d'une coloration : x_{v,a} = 1 si v reçoit a, 0 sinon. -/
def ind (col : Nat → Fin 3) : Pt := fun v a => if col v = a then 1 else 0

/-- Coloration des quatre sommets 0, 1, 2, 3 d'une face. -/
def col4 (c0 c1 c2 c3 : Fin 3) : Nat → Fin 3
  | 0 => c0
  | 1 => c1
  | 2 => c2
  | _ => c3

/-- Sur deux sommets quelconques (coloration propre ou non), σ ∈ {0, 1} et σ² − σ = 0. -/
theorem sigma_booleen : ∀ c0 c1 : Fin 3,
    (s (ind (col4 c0 c1 0 0)) 0 1 = 0 ∨ s (ind (col4 c0 c1 0 0)) 0 1 = 1) ∧
    s (ind (col4 c0 c1 0 0)) 0 1 * s (ind (col4 c0 c1 0 0)) 0 1 - s (ind (col4 c0 c1 0 0)) 0 1 = 0 := by
  decide

/-- (F1), contrôle : E1 s'annule sur toute arête proprement coloriée. -/
theorem E1_propre : ∀ c0 c1 : Fin 3, c0 ≠ c1 → E1 (ind (col4 c0 c1 0 0)) 0 1 = 0 := by decide

/-- (F1), contrôle : E2 s'annule sur tout chemin u–v–w proprement colorié. -/
theorem E2_propre : ∀ c0 c1 c2 : Fin 3, c0 ≠ c1 → c1 ≠ c2 → E2 (ind (col4 c0 c1 c2 0)) 0 1 2 = 0 := by
  decide

/-- Un 4-cycle proprement colorié a exactement deux pas montants (§ 5.4). -/
theorem deux_pas_montants : ∀ c0 c1 c2 c3 : Fin 3, c0 ≠ c1 → c1 ≠ c2 → c2 ≠ c3 → c3 ≠ c0 →
    s (ind (col4 c0 c1 c2 c3)) 0 1 + s (ind (col4 c0 c1 c2 c3)) 1 2 +
      s (ind (col4 c0 c1 c2 c3)) 2 3 + s (ind (col4 c0 c1 c2 c3)) 3 0 = 2 := by
  decide

/-- Variable t_e substituée : pas montant dans le sens de référence. `rev = true` si la face
parcourt l'arête u → v contre la référence (la référence est alors v → u). -/
def tRef (x : Pt) (u v : Nat) (rev : Bool) : Int := if rev then s x v u else s x u v

/-- c_Q : nombre d'arêtes de ∂Q parcourues contre la référence. -/
def nbRev (r0 r1 r2 r3 : Bool) : Nat := r0.toNat + r1.toNat + r2.toNat + r3.toNat

/-- 2·π_Q(σ) = 1 − (−1)^{c_Q} Π_{e ∈ ∂Q} (1 − 2σ_e), pour la face (0, 1, 2, 3). -/
def pi2 (x : Pt) (r0 r1 r2 r3 : Bool) : Int :=
  1 - (-1) ^ nbRev r0 r1 r2 r3 * ((1 - 2 * tRef x 0 1 r0) * (1 - 2 * tRef x 1 2 r1) *
     (1 - 2 * tRef x 2 3 r2) * (1 - 2 * tRef x 3 0 r3))

/-- Théorème 6.2, étape 3 : sur toute coloration propre de la face et pour chacun des
16 choix de sens de référence, Σ_{∂Q} σ_e ≡ c_Q (mod 2). -/
theorem parite_face : ∀ c0 c1 c2 c3 : Fin 3, c0 ≠ c1 → c1 ≠ c2 → c2 ≠ c3 → c3 ≠ c0 →
    ∀ r0 r1 r2 r3 : Bool,
      (tRef (ind (col4 c0 c1 c2 c3)) 0 1 r0 + tRef (ind (col4 c0 c1 c2 c3)) 1 2 r1 +
        tRef (ind (col4 c0 c1 c2 c3)) 2 3 r2 + tRef (ind (col4 c0 c1 c2 c3)) 3 0 r3) % 2 =
      (nbRev r0 r1 r2 r3 : Int) % 2 := by
  decide

/-- Théorème 6.2, étape 3 : π_Q(σ) s'annule sur toute coloration propre de la face,
pour chacun des 16 choix de sens de référence. -/
theorem pi_nul : ∀ c0 c1 c2 c3 : Fin 3, c0 ≠ c1 → c1 ≠ c2 → c2 ≠ c3 → c3 ≠ c0 →
    ∀ r0 r1 r2 r3 : Bool, pi2 (ind (col4 c0 c1 c2 c3)) r0 r1 r2 r3 = 0 := by
  decide

/-- Non-vacuité : le 4-cycle a 18 colorations propres (codées en base 3). -/
theorem colorations_face :
    ((List.finRange 81).filter fun m =>
      let c0 : Fin 3 := ⟨m.val % 3, Nat.mod_lt _ (by decide)⟩
      let c1 : Fin 3 := ⟨m.val / 3 % 3, Nat.mod_lt _ (by decide)⟩
      let c2 : Fin 3 := ⟨m.val / 9 % 3, Nat.mod_lt _ (by decide)⟩
      let c3 : Fin 3 := ⟨m.val / 27 % 3, Nat.mod_lt _ (by decide)⟩
      c0 != c1 && c1 != c2 && c2 != c3 && c3 != c0).length = 18 := by
  decide

end Cyc91

namespace Cyc91

/-! # III. Le graphe G_{k,r} et ses faces (§ 0.1, § 5.1, théorème 5.1, lemme 6.1)

On écrit n = 2k + 1. Le sommet (j, i) (colonne j, niveau i) porte le numéro i·n + j ;
z porte le numéro (r + 1)·n. La face F_{i,j} porte le numéro i·n + j. -/

section Structure
set_option maxRecDepth 100000
set_option maxHeartbeats 0

def vid (n j i : Nat) : Nat := i * n + j
def zz (n r : Nat) : Nat := (r + 1) * n

/-- Arêtes de G_{k,r} : base, croisées, puis celles de z. -/
def aretes (n r : Nat) : List (Nat × Nat) :=
  ((List.range n).map fun j => (vid n j 0, vid n ((j + 1) % n) 0)) ++
  ((List.range r).flatMap fun i => (List.range n).flatMap fun a =>
     [(vid n a i, vid n ((a + 1) % n) (i + 1)), (vid n a i, vid n ((a + n - 1) % n) (i + 1))]) ++
  ((List.range n).map fun a => (zz n r, vid n a r))

/-- Faces du § 5.1, dans leur sens : B_j, puis D_{i,j} (1 ≤ i ≤ r − 1), puis T_j. -/
def faces (n r : Nat) : List (List Nat) :=
  ((List.range n).map fun j =>
     [vid n ((j + n - 1) % n) 0, vid n j 1, vid n ((j + 1) % n) 0, vid n j 0]) ++
  (((List.range (r - 1)).map (· + 1)).flatMap fun i => (List.range n).map fun j =>
     [vid n j (i - 1), vid n ((j + n - 1) % n) i, vid n j (i + 1), vid n ((j + 1) % n) i]) ++
  ((List.range n).map fun j =>
     [zz n r, vid n ((j + n - 1) % n) r, vid n j (r - 1), vid n ((j + 1) % n) r])

/-- Les quatre côtés orientés d'une face (a, b, c, d). -/
def cotes : List Nat → List (Nat × Nat)
  | [a, b, c, d] => [(a, b), (b, c), (c, d), (d, a)]
  | _ => []

/-- Tous les côtés orientés, face par face. -/
def tousCotes (n r : Nat) : List (Nat × Nat) := (faces n r).flatMap cotes

def memeArete (e g : Nat × Nat) : Bool :=
  (e.1 == g.1 && e.2 == g.2) || (e.1 == g.2 && e.2 == g.1)

/-- Une arête est cohérente si ses deux faces la parcourent en sens opposés. -/
def coherente (n r : Nat) (e : Nat × Nat) : Bool :=
  (tousCotes n r).count e == 1 && (tousCotes n r).count (e.2, e.1) == 1

def nbCoherentes (n r : Nat) : Nat := (aretes n r).countP (coherente n r)

/-- Numéros des faces qui contiennent l'arête e. -/
def facesDe (n r : Nat) (e : Nat × Nat) : List Nat :=
  (List.range (faces n r).length).filter fun q => (cotes ((faces n r).getD q [])).any (memeArete e)

/-- Charge c_Q du lemme 6.1 : nombre de côtés de Q parcourus contre le sens de référence,
qui est celui de la première face (de plus petit numéro) contenant l'arête. -/
def charge (n r q : Nat) : Nat :=
  (cotes ((faces n r).getD q [])).countP fun e =>
    !((cotes ((faces n r).getD ((facesDe n r e).headD 0) [])).contains e)

def chargeTotale (n r : Nat) : Nat :=
  ((List.range (faces n r).length).map (charge n r)).sum

/-- Coins du sommet v : (face, voisin précédent, voisin suivant). -/
def coins (n r v : Nat) : List (Nat × Nat × Nat) :=
  (List.range (faces n r).length).filterMap fun q =>
    match (faces n r).getD q [] with
    | [a, b, c, d] =>
      if a == v then some (q, d, b) else if b == v then some (q, a, c)
      else if c == v then some (q, b, d) else if d == v then some (q, c, a) else none
    | _ => none

/-- Un pas du lien de v : on quitte la face q par l'arête v–w ; on entre dans l'autre face q′
qui contient v–w et l'on en sort par son autre arête en v. -/
def pasLien (cs : List (Nat × Nat × Nat)) (q w : Nat) : Option (Nat × Nat) :=
  match cs.find? (fun c => c.1 != q && (c.2.1 == w || c.2.2 == w)) with
  | some (q', p', s') => some (q', if p' == w then s' else p')
  | none => none

def marcheLien (cs : List (Nat × Nat × Nat)) : Nat → Nat → Nat → List Nat
  | 0, _, _ => []
  | f + 1, q, w =>
    match pasLien cs q w with
    | some (q', w') => q' :: marcheLien cs f q' w'
    | none => []

def degre (n r v : Nat) : Nat := (aretes n r).countP fun e => e.1 == v || e.2 == v

/-- Le lien de v est un seul cycle : la marche autour de v visite des faces deux à deux
distinctes, en nombre égal au degré de v, et revient à la face de départ. -/
def lienCycle (n r v : Nat) : Bool :=
  match coins n r v with
  | [] => false
  | (q0, _, s0) :: _ =>
    let cs := coins n r v
    let w := marcheLien cs cs.length q0 s0
    w.length == cs.length && w.getLast? == some q0 && (w.eraseDups.length == w.length) &&
      cs.length == degre n r v

/-- Couples (n, r) contrôlés : k ∈ {1, 2, 3} (n = 3, 5, 7) et r ∈ {1, 2, 3}, plus le témoin
G_{4,3} (n = 9, r = 3). -/
def couples : List (Nat × Nat) :=
  [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (9, 3)]

/-- Comptes de l'énoncé : n(2r + 2) arêtes, n(r + 1) faces, n(r + 1) + 1 sommets, χ = 1. -/
theorem comptes : ∀ p ∈ couples,
    (aretes p.1 p.2).length = p.1 * (2 * p.2 + 2) ∧ (faces p.1 p.2).length = p.1 * (p.2 + 1) ∧
    (p.1 * (p.2 + 1) + 1) + p.1 * (p.2 + 1) = (aretes p.1 p.2).length + 1 := by
  decide

/-- Chaque face est un 4-cycle de G_{k,r} : quatre sommets distincts, côtés qui sont des arêtes. -/
theorem faces_cycles : ∀ p ∈ couples, (faces p.1 p.2).all (fun f =>
    f.eraseDups.length == 4 && (cotes f).all (fun e => (aretes p.1 p.2).any (memeArete e))) = true := by
  decide

/-- Théorème 5.1, premier point : chaque arête (comptée une fois dans la liste) est dans exactement
deux faces distinctes, et apparaît exactement deux fois parmi les côtés orientés. -/
theorem deux_faces : ∀ p ∈ couples, (aretes p.1 p.2).all (fun e =>
    (aretes p.1 p.2).countP (memeArete e) == 1 && (facesDe p.1 p.2 e).length == 2 &&
    (tousCotes p.1 p.2).countP (memeArete e) == 2) = true := by
  decide

/-- Théorème 5.1, second point : le lien de chaque sommet est un seul cycle. -/
theorem liens_cycles : ∀ p ∈ couples,
    (List.range (p.1 * (p.2 + 1) + 1)).all (lienCycle p.1 p.2) = true := by
  decide

/-- Théorème 5.1, cohérence : exactement n(2r − 1) arêtes cohérentes. -/
theorem nb_coherentes : ∀ p ∈ couples, nbCoherentes p.1 p.2 = p.1 * (2 * p.2 - 1) := by
  decide

/-- Lemme 6.1 : Σ_Q c_Q = n(2r − 1), impair. -/
theorem charge_totale : ∀ p ∈ couples,
    chargeTotale p.1 p.2 = p.1 * (2 * p.2 - 1) ∧ chargeTotale p.1 p.2 % 2 = 1 := by
  decide

end Structure

end Cyc91

namespace Cyc91

/-! # IV. Lemme de coupe 6.3 : preuve abstraite, puis hypothèses vérifiées sur les petits cas

Un graphe est une liste d'arêtes `E` sur les sommets 0, …, N − 1 ; une partie est une fonction
`S : Nat → Bool`. -/

section Coupe

/-- Somme d'une fonction à valeurs naturelles sur une liste. -/
def sumN {α : Type} : List α → (α → Nat) → Nat
  | [], _ => 0
  | a :: l, f => f a + sumN l f

theorem sumN_zero {α : Type} (L : List α) : sumN L (fun _ => 0) = 0 := by
  induction L with
  | nil => rfl
  | cons a l ih => simp [sumN, ih]

theorem sumN_add {α : Type} (L : List α) (f g : α → Nat) :
    sumN L (fun a => f a + g a) = sumN L f + sumN L g := by
  induction L with
  | nil => rfl
  | cons a l ih => simp only [sumN, ih]; omega

theorem sumN_mul {α : Type} (L : List α) (f : α → Nat) (c : Nat) :
    sumN L (fun a => f a * c) = sumN L f * c := by
  induction L with
  | nil => simp [sumN]
  | cons a l ih => simp only [sumN, ih, Nat.add_mul]

theorem sumN_le {α : Type} (L : List α) (f g : α → Nat) (h : ∀ a ∈ L, f a ≤ g a) :
    sumN L f ≤ sumN L g := by
  induction L with
  | nil => exact Nat.le_refl _
  | cons a l ih =>
    simp only [sumN]
    have h1 := h a (List.mem_cons_self ..)
    have h2 := ih (fun b hb => h b (List.mem_cons_of_mem _ hb))
    omega

theorem sumN_comm {α β : Type} (L1 : List α) (L2 : List β) (f : α → β → Nat) :
    sumN L1 (fun a => sumN L2 (f a)) = sumN L2 (fun b => sumN L1 (fun a => f a b)) := by
  induction L1 with
  | nil => simp only [sumN]; rw [sumN_zero]
  | cons a l ih => simp only [sumN]; rw [ih, sumN_add]

theorem countP_sumN {α : Type} (L : List α) (p : α → Bool) :
    L.countP p = sumN L (fun a => if p a then 1 else 0) := by
  induction L with
  | nil => rfl
  | cons a l ih => simp only [List.countP_cons, sumN, ih]; omega

theorem countP_flatMap {α β : Type} (L : List α) (g : α → List β) (p : β → Bool) :
    (L.flatMap g).countP p = sumN L (fun a => (g a).countP p) := by
  induction L with
  | nil => rfl
  | cons a l ih => simp only [List.flatMap_cons, List.countP_append, sumN, ih]

/-- Pigeons : si la somme est plus petite que la longueur, un terme est nul. -/
theorem existe_nul {α : Type} (L : List α) (f : α → Nat) (h : sumN L f < L.length) :
    ∃ a ∈ L, f a = 0 := by
  induction L with
  | nil => simp at h
  | cons a l ih =>
    simp only [sumN, List.length_cons] at h
    by_cases ha : f a = 0
    · exact ⟨a, List.mem_cons_self .., ha⟩
    · obtain ⟨b, hb, hb0⟩ := ih (by omega)
      exact ⟨b, List.mem_cons_of_mem _ hb, hb0⟩

/-- L'arête e est coupée par S. -/
def coupe (S : Nat → Bool) (e : Nat × Nat) : Bool := S e.1 != S e.2
/-- b = |E(S)|. -/
def nbCoupe (E : List (Nat × Nat)) (S : Nat → Bool) : Nat := E.countP (coupe S)
/-- |S| parmi les sommets 0, …, N − 1. -/
def card (N : Nat) (S : Nat → Bool) : Nat := (List.range N).countP S
/-- Arête non orientée, écrite (min, max). -/
def norm (e : Nat × Nat) : Nat × Nat := if e.1 ≤ e.2 then e else (e.2, e.1)
/-- Arêtes consécutives d'un chemin (ou d'un cycle fermé) donné par ses sommets. -/
def paires (P : List Nat) : List (Nat × Nat) := P.zip P.tail

theorem coupe_norm (S : Nat → Bool) (e : Nat × Nat) : coupe S (norm e) = coupe S e := by
  unfold coupe norm
  split
  · rfl
  · cases S e.1 <;> cases S e.2 <;> rfl

theorem nbCoupe_norm (E : List (Nat × Nat)) (S : Nat → Bool) :
    nbCoupe (E.map norm) S = nbCoupe E S := by
  unfold nbCoupe
  rw [List.countP_map]
  apply List.countP_congr
  intro e _
  simp [coupe_norm]

/-- Si deux listes d'arêtes ont le même multiensemble d'arêtes non orientées, elles ont le même
nombre d'arêtes coupées. -/
theorem nbCoupe_perm (E F : List (Nat × Nat)) (h : (E.map norm).Perm (F.map norm))
    (S : Nat → Bool) : nbCoupe E S = nbCoupe F S := by
  rw [← nbCoupe_norm E, ← nbCoupe_norm F]
  exact List.Perm.countP_eq _ h

/-- Un chemin dont aucune arête n'est coupée est tout entier d'un côté. -/
theorem chemin_constant (S : Nat → Bool) :
    ∀ P : List Nat, nbCoupe (paires P) S = 0 → ∀ v ∈ P, S v = S (P.headD 0)
  | [], _, v, hv => absurd hv List.not_mem_nil
  | [a], _, v, hv => by
    simp only [List.mem_singleton] at hv
    simp [hv]
  | a :: b :: Q, h, v, hv => by
    have hp : paires (a :: b :: Q) = (a, b) :: paires (b :: Q) := rfl
    rw [hp] at h
    unfold nbCoupe at h
    rw [List.countP_cons] at h
    have h1 : List.countP (coupe S) (paires (b :: Q)) = 0 := by omega
    have h2 : coupe S (a, b) = false := by
      cases hc : coupe S (a, b)
      · rfl
      · rw [hc] at h; simp at h
    have hab : S a = S b := by
      unfold coupe at h2; simp at h2; exact h2
    have ih := chemin_constant S (b :: Q) h1
    simp only [List.headD_cons] at ih ⊢
    rcases List.mem_cons.mp hv with hv | hv
    · rw [hv]
    · rw [ih v hv, hab]

/-- Lemme 6.3 (L1), forme abstraite. Hypothèses : une famille de chemins `Ds` (diagonales) dont
les arêtes, complétées par un reste `R`, sont exactement celles de E ; une famille de chemins
fermés `Zs` (famille 𝒵) dont les arêtes sont exactement celles de E ; |Zs| = r + 2 ; chaque
diagonale a au plus r + 1 sommets parmi 0, …, N − 1 ; chaque sommet est sur exactement deux
diagonales ; chaque diagonale rencontre chaque membre de 𝒵. Conclusion : si b ≤ r + 1, alors
2·min(|S|, N − |S|) ≤ b(r + 1). -/
theorem coupe_L1 (N r : Nat) (E : List (Nat × Nat)) (Ds Zs : List (List Nat))
    (R : List (Nat × Nat)) (hD : (E.map norm).Perm ((Ds.flatMap paires ++ R).map norm))
    (hZ : (E.map norm).Perm ((Zs.flatMap paires).map norm))
    (hZlen : Zs.length = r + 2)
    (hDtaille : ∀ D ∈ Ds, (List.range N).countP (fun v => decide (v ∈ D)) ≤ r + 1)
    (hdeux : ∀ v < N, Ds.countP (fun D => decide (v ∈ D)) = 2)
    (hrenc : ∀ D ∈ Ds, ∀ Z ∈ Zs, ∃ w ∈ D, w ∈ Z)
    (S : Nat → Bool) (hb : nbCoupe E S ≤ r + 1) :
    2 * min (card N S) (N - card N S) ≤ nbCoupe E S * (r + 1) := by
  -- b se lit sur chaque famille
  have hbZ : nbCoupe E S = sumN Zs (fun Z => nbCoupe (paires Z) S) := by
    rw [nbCoupe_perm E _ hZ]; exact countP_flatMap _ _ _
  have hbD : sumN Ds (fun D => nbCoupe (paires D) S) ≤ nbCoupe E S := by
    rw [nbCoupe_perm E _ hD, nbCoupe, List.countP_append, countP_flatMap]
    exact Nat.le_add_right _ _
  -- un membre Z de 𝒵 n'est pas coupé
  obtain ⟨Z, hZm, hZ0⟩ := existe_nul Zs (fun Z => nbCoupe (paires Z) S) (by omega)
  have hZc := chemin_constant S Z hZ0
  -- T : le côté de Z ; « autre v » : v n'est pas du côté de Z
  let T := S (Z.headD 0)
  let autre : Nat → Bool := fun v => S v != T
  -- une diagonale qui contient un sommet de l'autre côté est coupée
  have hcoupee : ∀ v, autre v = true → ∀ D ∈ Ds, v ∈ D → nbCoupe (paires D) S ≠ 0 := by
    intro v hv D hD hvD h0
    have hDc := chemin_constant S D h0
    obtain ⟨w, hwD, hwZ⟩ := hrenc D hD Z hZm
    have e1 := hDc v hvD
    have e2 := hDc w hwD
    have e3 := hZc w hwZ
    simp only [autre, T, bne_iff_ne, ne_eq] at hv
    exact hv (by rw [e1, ← e2, e3])
  let cD : List Nat → Bool := fun D => nbCoupe (paires D) S != 0
  -- double comptage
  have step1 : 2 * (List.range N).countP autre ≤
      sumN (List.range N) (fun v => Ds.countP (fun D => autre v && decide (v ∈ D) && cD D)) := by
    rw [countP_sumN, Nat.mul_comm, ← sumN_mul]
    apply sumN_le
    intro v hv
    by_cases ha : autre v = true
    · simp only [ha, if_true, Nat.one_mul]
      have hv' := List.mem_range.mp hv
      rw [← hdeux v hv']
      apply Nat.le_of_eq
      apply List.countP_congr
      intro D hD
      constructor
      · intro hvD
        have hvD' : v ∈ D := of_decide_eq_true hvD
        have := hcoupee v ha D hD hvD'
        simp [cD, hvD', this]
      · intro h
        simp only [Bool.and_eq_true, decide_eq_true_eq] at h
        exact decide_eq_true h.1.2
    · simp [ha]
  have step2 : sumN (List.range N) (fun v => Ds.countP (fun D => autre v && decide (v ∈ D) && cD D))
      = sumN Ds (fun D => sumN (List.range N)
          (fun v => if (autre v && decide (v ∈ D) && cD D) then 1 else 0)) := by
    have : ∀ v, Ds.countP (fun D => autre v && decide (v ∈ D) && cD D)
        = sumN Ds (fun D => if (autre v && decide (v ∈ D) && cD D) then 1 else 0) :=
      fun v => countP_sumN _ _
    simp only [this]
    exact sumN_comm _ _ _
  have step3 : sumN Ds (fun D => sumN (List.range N)
          (fun v => if (autre v && decide (v ∈ D) && cD D) then 1 else 0))
      ≤ sumN Ds (fun D => nbCoupe (paires D) S * (r + 1)) := by
    apply sumN_le
    intro D hD
    by_cases hc : cD D = true
    · have h1 : sumN (List.range N) (fun v => if (autre v && decide (v ∈ D) && cD D) then 1 else 0)
          ≤ sumN (List.range N) (fun v => if decide (v ∈ D) then 1 else 0) := by
        apply sumN_le
        intro v _
        cases autre v <;> cases decide (v ∈ D) <;> simp [hc]
      have h2 := hDtaille D hD
      rw [countP_sumN] at h2
      have h3 : 1 ≤ nbCoupe (paires D) S := by
        simp only [cD, bne_iff_ne, ne_eq] at hc; omega
      have h4 : r + 1 ≤ nbCoupe (paires D) S * (r + 1) := by
        have := Nat.mul_le_mul_right (r + 1) h3; omega
      omega
    · have hc' : cD D = false := by simpa using hc
      have hz : ∀ v, (if (autre v && decide (v ∈ D) && cD D) = true then 1 else 0) = 0 := by
        intro v; simp [hc']
      simp only [hz, sumN_zero]
      exact Nat.zero_le _
  have step4 : sumN Ds (fun D => nbCoupe (paires D) S * (r + 1)) ≤ nbCoupe E S * (r + 1) := by
    rw [sumN_mul]; exact Nat.mul_le_mul_right _ hbD
  -- min(|S|, N − |S|) ≤ |autre|
  have hmin : min (card N S) (N - card N S) ≤ (List.range N).countP autre := by
    have hlen := List.length_eq_countP_add_countP S (l := List.range N)
    rw [List.length_range] at hlen
    cases hT : T with
    | true =>
      have : (List.range N).countP autre = (List.range N).countP (fun a => decide ¬S a = true) := by
        apply List.countP_congr; intro v _; simp [autre, hT]
      unfold card; omega
    | false =>
      have : (List.range N).countP autre = (List.range N).countP S := by
        apply List.countP_congr; intro v _; simp [autre, hT]
      unfold card; omega
  omega

/-- Lemme 6.3 (L2), avec l'inégalité stricte 4·min(|S|, N − |S|) < N : elle découle de (L1)
sans l'argument de parité de b. -/
theorem coupe_L2 (N k r : Nat) (E : List (Nat × Nat)) (Ds Zs : List (List Nat))
    (hN : N = (2 * k + 1) * (r + 1))
    (R : List (Nat × Nat)) (hD : (E.map norm).Perm ((Ds.flatMap paires ++ R).map norm))
    (hZ : (E.map norm).Perm ((Zs.flatMap paires).map norm))
    (hZlen : Zs.length = r + 2)
    (hDtaille : ∀ D ∈ Ds, (List.range N).countP (fun v => decide (v ∈ D)) ≤ r + 1)
    (hdeux : ∀ v < N, Ds.countP (fun D => decide (v ∈ D)) = 2)
    (hrenc : ∀ D ∈ Ds, ∀ Z ∈ Zs, ∃ w ∈ D, w ∈ Z)
    (S : Nat → Bool) (hb : nbCoupe E S ≤ min k r) :
    4 * min (card N S) (N - card N S) < N := by
  have hb1 : nbCoupe E S ≤ r + 1 := by
    have := Nat.min_le_right k r; omega
  have h1 := coupe_L1 N r E Ds Zs R hD hZ hZlen hDtaille hdeux hrenc S hb1
  have hbk : nbCoupe E S ≤ k := Nat.le_trans hb (Nat.min_le_left k r)
  have h2 : nbCoupe E S * (r + 1) ≤ k * (r + 1) := Nat.mul_le_mul_right _ hbk
  have h3 : (2 * k + 1) * (r + 1) = 2 * (k * (r + 1)) + (r + 1) := by
    rw [Nat.add_mul, Nat.mul_assoc, Nat.one_mul]
  omega

end Coupe

end Cyc91

namespace Cyc91

/-! ## IV bis. Le dual G*_{k,r} et ses deux familles (§ 5.3), sur les petits cas -/

section Dual
set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- Arêtes de G* : pour chaque arête de G, les numéros de ses deux faces. -/
def dual (n r : Nat) : List (Nat × Nat) :=
  (aretes n r).map fun e => ((facesDe n r e).getD 0 0, (facesDe n r e).getD 1 0)

/-- Numéro de la face F_{i,j}. -/
def F (n i j : Nat) : Nat := i * n + j

/-- Les 2n diagonales P^±_j = (F_{0,j}, F_{1,j±1}, …, F_{r,j±r}). -/
def diagonales (n r : Nat) : List (List Nat) :=
  (List.range n).flatMap fun j =>
    [(List.range (r + 1)).map (fun i => F n i ((j + i) % n)),
     (List.range (r + 1)).map (fun i => F n i ((j + n * r - i) % n))]

/-- La famille 𝒵 : H₀ (niveau 0, pas 1), H_r (niveau r, pas 2) et les zigzags Z_i
(0 ≤ i < r), tous écrits comme cycles fermés. -/
def familleZ (n r : Nat) : List (List Nat) :=
  [(List.range (n + 1)).map (fun t => F n 0 (t % n)),
   (List.range (n + 1)).map (fun t => F n r ((2 * t) % n))] ++
  (List.range r).map fun i =>
    (List.range (2 * n + 1)).map fun t => if t % 2 == 0 then F n i (t % n) else F n (i + 1) (t % n)

/-- Les arêtes que les diagonales ne couvrent pas : celles des niveaux 0 et r (H₀ et H_r). -/
def resteDiag (n r : Nat) : List (Nat × Nat) := ((familleZ n r).take 2).flatMap paires

/-- Les hypothèses du lemme abstrait `coupe_L1`, sous forme calculable. -/
def hypCoupe (n r : Nat) : Bool :=
  let N := n * (r + 1)
  ((dual n r).map norm).isPerm (((diagonales n r).flatMap paires ++ resteDiag n r).map norm) &&
  ((dual n r).map norm).isPerm (((familleZ n r).flatMap paires).map norm) &&
  (familleZ n r).length == r + 2 &&
  (diagonales n r).all (fun D => decide ((List.range N).countP (fun v => decide (v ∈ D)) ≤ r + 1)) &&
  (List.range N).all (fun v => (diagonales n r).countP (fun D => decide (v ∈ D)) == 2) &&
  (diagonales n r).all (fun D => (familleZ n r).all (fun Z => D.any (fun w => decide (w ∈ Z))))

theorem hyp_coupe : ∀ p ∈ couples, hypCoupe p.1 p.2 = true := by decide

theorem couples_impairs : ∀ p ∈ couples, p.1 = 2 * ((p.1 - 1) / 2) + 1 := by decide

/-- Lecture des hypothèses calculées. -/
theorem hypCoupe_spec (n r : Nat) (h : hypCoupe n r = true) :
    ((dual n r).map norm).Perm (((diagonales n r).flatMap paires ++ resteDiag n r).map norm) ∧
    ((dual n r).map norm).Perm (((familleZ n r).flatMap paires).map norm) ∧
    (familleZ n r).length = r + 2 ∧
    (∀ D ∈ diagonales n r, (List.range (n * (r + 1))).countP (fun v => decide (v ∈ D)) ≤ r + 1) ∧
    (∀ v < n * (r + 1), (diagonales n r).countP (fun D => decide (v ∈ D)) = 2) ∧
    (∀ D ∈ diagonales n r, ∀ Z ∈ familleZ n r, ∃ w ∈ D, w ∈ Z) := by
  unfold hypCoupe at h
  simp only [Bool.and_eq_true, List.isPerm_iff, beq_iff_eq, List.all_eq_true,
    decide_eq_true_eq, List.any_eq_true, List.mem_range] at h
  obtain ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩ := h
  exact ⟨h1, h2, h3, h4, h5, h6⟩

/-- Lemme 6.3 (L1) sur G*_{k,r}, pour les couples contrôlés. -/
theorem coupe_L1_petits : ∀ p ∈ couples, ∀ S : Nat → Bool, nbCoupe (dual p.1 p.2) S ≤ p.2 + 1 →
    2 * min (card (p.1 * (p.2 + 1)) S) (p.1 * (p.2 + 1) - card (p.1 * (p.2 + 1)) S)
      ≤ nbCoupe (dual p.1 p.2) S * (p.2 + 1) := by
  intro p hp S hb
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := hypCoupe_spec p.1 p.2 (hyp_coupe p hp)
  exact coupe_L1 _ _ _ _ _ _ h1 h2 h3 h4 h5 h6 S hb

/-- Lemme 6.3 (L2) sur G*_{k,r} (n = 2k + 1), pour les couples contrôlés : si
|E(S)| ≤ min(k, r), le petit côté a strictement moins de N/4 sommets. -/
theorem coupe_L2_petits : ∀ p ∈ couples, ∀ S : Nat → Bool,
    nbCoupe (dual p.1 p.2) S ≤ min ((p.1 - 1) / 2) p.2 →
    4 * min (card (p.1 * (p.2 + 1)) S) (p.1 * (p.2 + 1) - card (p.1 * (p.2 + 1)) S)
      < p.1 * (p.2 + 1) := by
  intro p hp S hb
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := hypCoupe_spec p.1 p.2 (hyp_coupe p hp)
  have hn := couples_impairs p hp
  exact coupe_L2 (p.1 * (p.2 + 1)) ((p.1 - 1) / 2) p.2 _ _ _ (by rw [← hn]) _ h1 h2 h3 h4 h5 h6 S hb

end Dual

end Cyc91

namespace Cyc91

/-! # V. Cœur combinatoire du théorème 6.4 : la relation de BGIP sur les monômes

Forme ±1 : un monôme signé (−1)^b·m est une partie m des arêtes (fonction `Nat × Nat → Bool`,
lue sur la liste E) et un bit b. On pose (−1)^{b₁}m₁ ≡ (−1)^{b₂}m₂ s'il existe une partie S des
sommets avec m₁ Δ m₂ = E(S) sur E, |S| < N/2 et c(S) ≡ b₁ + b₂ (mod 2). -/

section Relation

/-- Parité d'une liste de bits. -/
def parite : List Bool → Bool
  | [] => false
  | b :: l => b ^^ parite l

/-- Charge c(S) = Σ_{Q ∈ S} c_Q (mod 2), sur les sommets 0, …, N − 1. -/
def chargeS (N : Nat) (c : Nat → Bool) (S : Nat → Bool) : Bool :=
  parite ((List.range N).map fun v => S v && c v)

/-- Différence symétrique de deux parties. -/
def dsym (S T : Nat → Bool) : Nat → Bool := fun v => S v ^^ T v

/-- Le bord d'une différence symétrique est la différence symétrique des bords. -/
theorem bord_dsym (S T : Nat → Bool) (e : Nat × Nat) :
    coupe (dsym S T) e = (coupe S e ^^ coupe T e) := by
  unfold coupe dsym
  cases S e.1 <;> cases S e.2 <;> cases T e.1 <;> cases T e.2 <;> rfl

theorem parite_xor (L : List Nat) (f g : Nat → Bool) :
    parite (L.map fun v => f v ^^ g v) = (parite (L.map f) ^^ parite (L.map g)) := by
  induction L with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons, parite]
    rw [ih]
    cases f a <;> cases g a <;> cases parite (l.map f) <;> cases parite (l.map g) <;> rfl

/-- La charge est additive modulo 2 : c(S Δ T) = c(S) + c(T). -/
theorem charge_dsym (N : Nat) (c S T : Nat → Bool) :
    chargeS N c (dsym S T) = (chargeS N c S ^^ chargeS N c T) := by
  unfold chargeS
  rw [← parite_xor]
  congr 1
  apply List.map_congr_left
  intro v _
  unfold dsym
  cases S v <;> cases T v <;> cases c v <;> rfl

theorem countP_xor_le {α : Type} (l : List α) (p q : α → Bool) :
    l.countP (fun e => p e ^^ q e) ≤ l.countP p + l.countP q := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.countP_cons]
    cases p a <;> cases q a <;> simp <;> omega

/-- |S Δ T| ≤ |S| + |T|. -/
theorem card_dsym (N : Nat) (S T : Nat → Bool) : card N (dsym S T) ≤ card N S + card N T :=
  countP_xor_le _ S T

theorem parite_faux (L : List Nat) (f : Nat → Bool) (hf : ∀ v ∈ L, f v = false) :
    parite (L.map f) = false := by
  induction L with
  | nil => rfl
  | cons a l ih =>
    simp only [List.map_cons, parite]
    rw [hf a (List.mem_cons_self ..), ih (fun v hv => hf v (List.mem_cons_of_mem _ hv))]
    rfl

/-- La relation, au degré d, sur la liste d'arêtes E (N sommets, charges c). -/
def Rel (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d : Nat)
    (m1 : Nat × Nat → Bool) (b1 : Bool) (m2 : Nat × Nat → Bool) (b2 : Bool) : Prop :=
  E.countP m1 ≤ d ∧ E.countP m2 ≤ d ∧
  ∃ S : Nat → Bool, (∀ e ∈ E, (m1 e ^^ m2 e) = coupe S e) ∧ 2 * card N S < N ∧
    chargeS N c S = (b1 ^^ b2)

theorem rel_refl (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d : Nat) (hN : 0 < N)
    (m : Nat × Nat → Bool) (b : Bool) (hm : E.countP m ≤ d) : Rel N E c d m b m b := by
  refine ⟨hm, hm, fun _ => false, ?_, ?_, ?_⟩
  · intro e _; cases m e <;> rfl
  · simp [card]; exact hN
  · unfold chargeS
    rw [parite_faux (List.range N) (fun v => (fun _ => false) v && c v) (fun v _ => rfl)]
    cases b <;> rfl

theorem rel_symm (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d : Nat)
    (m1 m2 : Nat × Nat → Bool) (b1 b2 : Bool) :
    Rel N E c d m1 b1 m2 b2 → Rel N E c d m2 b2 m1 b1 := by
  rintro ⟨h1, h2, S, hS, hc, hch⟩
  refine ⟨h2, h1, S, ?_, hc, ?_⟩
  · intro e he; rw [← hS e he]; cases m1 e <;> cases m2 e <;> rfl
  · rw [hch]; cases b1 <;> cases b2 <;> rfl

/-- Transitivité (lemme 12 de BGIP, via la proposition 11), sous l'hypothèse de coupe :
toute partie dont le bord a au plus 2d arêtes a un petit côté de taille < N/4. C'est
exactement là que le lemme 6.3 (L2) remplace l'expansion. -/
theorem rel_trans (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d : Nat)
    (Hcoupe : ∀ S : Nat → Bool, nbCoupe E S ≤ 2 * d → 4 * min (card N S) (N - card N S) < N)
    (m1 m2 m3 : Nat × Nat → Bool) (b1 b2 b3 : Bool) :
    Rel N E c d m1 b1 m2 b2 → Rel N E c d m2 b2 m3 b3 → Rel N E c d m1 b1 m3 b3 := by
  rintro ⟨h1, h2, S, hS, hSN, hSc⟩ ⟨_, h3, T, hT, hTN, hTc⟩
  -- |E(S)| ≤ deg m₁ + deg m₂ ≤ 2d, d'où |S| < N/4 ; de même pour T
  have hbord : ∀ (U : Nat → Bool) (ma mb : Nat × Nat → Bool), (∀ e ∈ E, (ma e ^^ mb e) = coupe U e) →
      nbCoupe E U ≤ E.countP ma + E.countP mb := by
    intro U ma mb hU
    have : E.countP (coupe U) = E.countP (fun e => ma e ^^ mb e) :=
      List.countP_congr (fun e he => by
        show coupe U e = true ↔ (ma e ^^ mb e) = true
        rw [hU e he])
    unfold nbCoupe
    rw [this]
    exact countP_xor_le E ma mb
  have hS4 := Hcoupe S (by have := hbord S m1 m2 hS; omega)
  have hT4 := Hcoupe T (by have := hbord T m2 m3 hT; omega)
  have hS4' : 4 * card N S < N := by
    rw [Nat.min_eq_left (by omega)] at hS4; exact hS4
  have hT4' : 4 * card N T < N := by
    rw [Nat.min_eq_left (by omega)] at hT4; exact hT4
  refine ⟨h1, h3, dsym S T, ?_, ?_, ?_⟩
  · intro e he
    rw [bord_dsym, ← hS e he, ← hT e he]
    cases m1 e <;> cases m2 e <;> cases m3 e <;> rfl
  · have := card_dsym N S T; omega
  · rw [charge_dsym, hSc, hTc]; cases b1 <;> cases b2 <;> cases b3 <;> rfl

/-- Dernière étape du théorème 10 de BGIP : 1 ≢ −1, par connexité seule. -/
theorem un_pas_moins_un (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d : Nat) (hN : 0 < N)
    (Hconn : ∀ S : Nat → Bool, nbCoupe E S = 0 → ∀ v < N, S v = S 0) :
    ¬ Rel N E c d (fun _ => false) false (fun _ => false) true := by
  rintro ⟨_, _, S, hS, hSN, hSc⟩
  have h0 : nbCoupe E S = 0 := by
    unfold nbCoupe
    rw [List.countP_eq_zero]
    intro e he h
    rw [← hS e he] at h
    simp at h
  have hconst := Hconn S h0
  cases hS0 : S 0 with
  | true =>
    have : card N S = N := by
      unfold card
      rw [List.countP_eq_length.mpr, List.length_range]
      intro v hv; rw [hconst v (List.mem_range.mp hv), hS0]
    omega
  | false =>
    have : chargeS N c S = false := by
      unfold chargeS
      exact parite_faux _ _ (fun v hv => by rw [hconst v (List.mem_range.mp hv), hS0]; rfl)
    rw [this] at hSc
    simp at hSc

/-- Connexité, sous une forme calculable : tout sommet v, 0 < v < N, a un voisin u < v. -/
theorem connexe_de_parents (N : Nat) (E : List (Nat × Nat))
    (hpar : ∀ v, 0 < v → v < N → ∃ e ∈ E, (e.1 = v ∧ e.2 < v) ∨ (e.2 = v ∧ e.1 < v))
    (S : Nat → Bool) (h0 : nbCoupe E S = 0) : ∀ v < N, S v = S 0 := by
  have hnc : ∀ e ∈ E, S e.1 = S e.2 := by
    intro e he
    unfold nbCoupe at h0
    have := (List.countP_eq_zero.mp h0) e he
    unfold coupe at this; simpa using this
  have key : ∀ M, ∀ v < M, v < N → S v = S 0 := by
    intro M
    induction M with
    | zero => intro v hv; omega
    | succ M ih =>
      intro v hv hvN
      by_cases hvM : v < M
      · exact ih v hvM hvN
      · have hve : v = M := by omega
        cases v with
        | zero => rfl
        | succ w =>
          obtain ⟨e, he, h⟩ := hpar (w + 1) (Nat.succ_pos w) hvN
          rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
          · rw [← h1, hnc e he]; exact ih _ (by omega) (by omega)
          · rw [← h1, ← hnc e he]; exact ih _ (by omega) (by omega)
  intro v hv
  exact key (v + 1) v (by omega) hv

/-- Lemme 14 de BGIP, cas d'un axiome : avec S = {Q}, le monôme ∂Q (les arêtes incidentes à Q)
de signe c_Q est équivalent à 1, dès que deg ∂Q ≤ d et N > 2. -/
theorem axiome_equiv (N : Nat) (E : List (Nat × Nat)) (c : Nat → Bool) (d q : Nat) (hq : q < N)
    (hN : 2 < N) (hdeg : E.countP (coupe (fun v => v == q)) ≤ d) :
    Rel N E c d (coupe (fun v => v == q)) (c q) (fun _ => false) false := by
  refine ⟨hdeg, by simp, fun v => v == q, ?_, ?_, ?_⟩
  · intro e _; cases coupe (fun v => v == q) e <;> rfl
  · have : card N (fun v => v == q) = 1 := by
      unfold card
      have : ∀ M, q < M → (List.range M).countP (fun v => v == q) = 1 := by
        intro M
        induction M with
        | zero => intro h; omega
        | succ M ih =>
          intro h
          rw [List.range_succ, List.countP_append]
          by_cases hqM : q < M
          · rw [ih hqM]; simp; omega
          · have hqe : q = M := by omega
            subst hqe
            have hz : (List.range q).countP (fun v => v == q) = 0 := by
              rw [List.countP_eq_zero]; intro v hv; simp at hv ⊢; omega
            rw [hz]; simp
      exact this N hq
    omega
  · have : ∀ M, chargeS M c (fun v => v == q) = (decide (q < M) && c q) := by
      intro M
      unfold chargeS
      induction M with
      | zero => simp [parite]
      | succ M ih =>
        rw [List.range_succ, List.map_append]
        have hpa : ∀ l1 l2 : List Bool, parite (l1 ++ l2) = (parite l1 ^^ parite l2) := by
          intro l1 l2
          induction l1 with
          | nil => simp [parite]
          | cons b l ih2 => simp only [List.cons_append, parite, ih2, Bool.xor_assoc]
        rw [hpa, ih]
        simp only [List.map_cons, List.map_nil, parite]
        by_cases hqM : q < M
        · have : (M == q) = false := by simp; omega
          simp [this, hqM]; omega
        · by_cases hqe : q = M
          · subst hqe; simp
          · have : (M == q) = false := by simp; omega
            simp [this, hqM]; omega
    rw [this N]; simp [hq]

end Relation

end Cyc91

namespace Cyc91

/-! ## V bis. La relation sur G*_{k,r}, pour les couples contrôlés -/

section RelationDual
set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- Tout sommet v > 0 de G* a un voisin de plus petit numéro (forme calculable de la connexité). -/
def parentsOK (n r : Nat) : Bool :=
  (List.range (n * (r + 1))).all fun v =>
    v == 0 || (dual n r).any fun e => (e.1 == v && decide (e.2 < v)) || (e.2 == v && decide (e.1 < v))

theorem parents_ok : ∀ p ∈ couples, parentsOK p.1 p.2 = true := by decide

theorem parentsOK_spec (n r : Nat) (h : parentsOK n r = true) :
    ∀ v, 0 < v → v < n * (r + 1) → ∃ e ∈ dual n r, (e.1 = v ∧ e.2 < v) ∨ (e.2 = v ∧ e.1 < v) := by
  intro v hv0 hv
  unfold parentsOK at h
  simp only [List.all_eq_true, List.mem_range, Bool.or_eq_true, beq_iff_eq, List.any_eq_true,
    Bool.and_eq_true, decide_eq_true_eq] at h
  rcases h v hv with h | h
  · omega
  · exact h

/-- Théorème 6.4, cœur combinatoire, sur G*_{k,r} : si 2d ≤ min(k, r), la relation de degré d
est transitive, pour toute charge c. -/
theorem relation_transitive_petits : ∀ p ∈ couples, ∀ d, 2 * d ≤ min ((p.1 - 1) / 2) p.2 →
    ∀ (c : Nat → Bool) (m1 m2 m3 : Nat × Nat → Bool) (b1 b2 b3 : Bool),
      Rel (p.1 * (p.2 + 1)) (dual p.1 p.2) c d m1 b1 m2 b2 →
      Rel (p.1 * (p.2 + 1)) (dual p.1 p.2) c d m2 b2 m3 b3 →
      Rel (p.1 * (p.2 + 1)) (dual p.1 p.2) c d m1 b1 m3 b3 := by
  intro p hp d hd c m1 m2 m3 b1 b2 b3
  apply rel_trans
  intro S hS
  exact coupe_L2_petits p hp S (Nat.le_trans hS hd)

/-- Théorème 6.4, dernière étape, sur G*_{k,r} : 1 ≢ −1, à tout degré et pour toute charge. -/
theorem un_pas_moins_un_petits : ∀ p ∈ couples, ∀ (d : Nat) (c : Nat → Bool),
    ¬ Rel (p.1 * (p.2 + 1)) (dual p.1 p.2) c d (fun _ => false) false (fun _ => false) true := by
  intro p hp d c
  have hN : 0 < p.1 * (p.2 + 1) := by
    have := couples_impairs p hp
    exact Nat.mul_pos (by omega) (by omega)
  exact un_pas_moins_un _ _ c d hN
    (fun S h0 => connexe_de_parents _ _ (parentsOK_spec _ _ (parents_ok p hp)) S h0)

end RelationDual

end Cyc91

namespace Cyc91

/-! # VI. Q1-d et Q1-c (§ 5.4, § 5.5) -/

section Q1

/-- Équations ∂₂λ = 0 sur une liste d'arêtes du dual marquées (q, q′, incohérente) :
arête cohérente λ_{q′} = λ_q, arête incohérente λ_{q′} = −λ_q. -/
def EqBord {α : Type} [Neg α] (lam : Nat → α) (A : List (Nat × Nat × Bool)) : Prop :=
  ∀ a ∈ A, lam a.2.1 = if a.2.2 then -lam a.1 else lam a.1

/-- Proposition 5.3, forme abstraite, sur tout anneau où 2 est simplifiable
(a = −a ⇒ a = 0, ce qui vaut en caractéristique ≠ 2). Hypothèses : les faces 0, …, n − 1 forment
un cycle de G* d'arêtes incohérentes (le niveau 0), n est impair, et tout sommet v > 0 a un
voisin plus petit. Conclusion : λ = 0. -/
theorem noyau_nul {α : Type} [Neg α] [Zero α] (hnn : ∀ a : α, - -a = a)
    (h2 : ∀ a : α, a = -a → a = 0) (hn0 : -(0 : α) = 0)
    (N n : Nat) (hn : n % 2 = 1) (A : List (Nat × Nat × Bool)) (lam : Nat → α)
    (hEq : EqBord lam A)
    (hcyc : ∀ j < n, (j, (j + 1) % n, true) ∈ A ∨ ((j + 1) % n, j, true) ∈ A)
    (hpar : ∀ v, 0 < v → v < N → ∃ a ∈ A, (a.2.1 = v ∧ a.1 < v) ∨ (a.1 = v ∧ a.2.1 < v)) :
    ∀ v < N, lam v = 0 := by
  -- pas incohérent : λ_{j+1} = −λ_j le long du niveau 0
  have hpas : ∀ j < n, lam ((j + 1) % n) = -lam j := by
    intro j hj
    rcases hcyc j hj with h | h
    · have := hEq _ h; simpa using this
    · have := hEq _ h
      simp only [if_true] at this
      rw [this, hnn]
  have halt : ∀ j < n, lam j = if j % 2 = 0 then lam 0 else -lam 0 := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro hj
      have h1 := hpas j (by omega)
      rw [Nat.mod_eq_of_lt hj] at h1
      rw [h1, ih (by omega)]
      by_cases hp : j % 2 = 0
      · have : ¬ (j + 1) % 2 = 0 := by omega
        simp [hp, this]
      · have : (j + 1) % 2 = 0 := by omega
        simp [hp, this, hnn]
  have h0 : lam 0 = 0 := by
    have hn1 : 1 ≤ n := by omega
    have e1 := hpas (n - 1) (by omega)
    rw [Nat.sub_add_cancel hn1, Nat.mod_self] at e1
    rw [halt (n - 1) (by omega)] at e1
    have : (n - 1) % 2 = 0 := by omega
    simp only [this, if_true] at e1
    exact h2 _ e1
  have key : ∀ M, ∀ v < M, v < N → lam v = 0 := by
    intro M
    induction M with
    | zero => intro v hv; omega
    | succ M ih =>
      intro v hv hvN
      by_cases hvM : v < M
      · exact ih v hvM hvN
      · cases v with
        | zero => exact h0
        | succ w =>
          obtain ⟨a, ha, h⟩ := hpar (w + 1) (Nat.succ_pos w) hvN
          have he := hEq a ha
          rcases h with ⟨h1, h2'⟩ | ⟨h1, h2'⟩
          · rw [h1, ih a.1 (by omega) (by omega)] at he
            rw [he]; split <;> simp [hn0]
          · rw [h1, ih a.2.1 (by omega) (by omega)] at he
            split at he
            · have := congrArg Neg.neg he
              rw [hnn, hn0] at this; exact this.symm
            · exact he.symm
  intro v hv
  exact key (v + 1) v (by omega) hv

/-- Caractéristique 0 : ℤ vérifie les hypothèses algébriques. -/
theorem hyp_Int : (∀ a : Int, - -a = a) ∧ (∀ a : Int, a = -a → a = 0) ∧ -(0 : Int) = 0 :=
  ⟨Int.neg_neg, fun a h => by omega, rfl⟩

/-- 𝔽₃ (codé par `Fin 3`) vérifie les hypothèses algébriques. -/
theorem hyp_F3 : (∀ a : Fin 3, - -a = a) ∧ (∀ a : Fin 3, a = -a → a = 0) ∧ -(0 : Fin 3) = 0 := by
  decide

/-- 𝔽₂ ne les vérifie pas : 1 = −1. C'est la réfutation de degré 3 de Q1-c (λ = 1). -/
theorem F2_echoue : ¬ (∀ a : Fin 2, a = -a → a = 0) := by decide

/-- Somme entière sur une liste. -/
def sumI {α : Type} : List α → (α → Int) → Int
  | [], _ => 0
  | a :: l, f => f a + sumI l f

theorem sumI_perm {α : Type} {l1 l2 : List α} (h : l1.Perm l2) (f : α → Int) :
    sumI l1 f = sumI l2 f := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp only [sumI, ih]
  | swap x y l => simp only [sumI]; omega
  | trans _ _ ih1 ih2 => rw [ih1, ih2]

theorem sumI_append {α : Type} (l1 l2 : List α) (f : α → Int) :
    sumI (l1 ++ l2) f = sumI l1 f + sumI l2 f := by
  induction l1 with
  | nil => simp [sumI]
  | cons a l ih => simp only [List.cons_append, sumI, ih]; omega

theorem sumI_flatMap {α β : Type} (L : List α) (g : α → List β) (f : β → Int) :
    sumI (L.flatMap g) f = sumI L (fun a => sumI (g a) f) := by
  induction L with
  | nil => rfl
  | cons a l ih => simp only [List.flatMap_cons, sumI_append, sumI, ih]

theorem sumI_add {α : Type} (L : List α) (f g : α → Int) :
    sumI L (fun a => f a + g a) = sumI L f + sumI L g := by
  induction L with
  | nil => rfl
  | cons a l ih => simp only [sumI, ih]; omega

theorem sumI_sub_const {α : Type} (L : List α) (f : α → Int) (k : Int) :
    sumI L (fun a => f a - k) = sumI L f - k * L.length := by
  induction L with
  | nil => simp [sumI]
  | cons a l ih =>
    simp only [sumI, ih, List.length_cons]
    rw [Int.natCast_add, Int.mul_add]; omega

theorem sumI_congr {α : Type} (L : List α) (f g : α → Int) (h : ∀ a ∈ L, f a = g a) :
    sumI L f = sumI L g := by
  induction L with
  | nil => rfl
  | cons a l ih =>
    simp only [sumI]
    rw [h a (List.mem_cons_self ..), ih (fun b hb => h b (List.mem_cons_of_mem _ hb))]

/-- Arêtes cohérentes, dans le sens de la liste. -/
def cohs (n r : Nat) : List (Nat × Nat) := (aretes n r).filter (coherente n r)
/-- Arêtes incohérentes, dans le sens commun de leurs deux faces. -/
def incs (n r : Nat) : List (Nat × Nat) :=
  ((aretes n r).filter fun e => !coherente n r e).map fun e =>
    if (tousCotes n r).count e == 2 then e else (e.2, e.1)

/-- Hypothèses calculables de Q1-c : les côtés orientés sont, comme multiensemble, chaque arête
cohérente dans ses deux sens et chaque arête incohérente deux fois dans son sens commun ; il y a
n(2r − 1) arêtes cohérentes et n(r + 1) faces, toutes à quatre sommets. -/
def hypQ1c (n r : Nat) : Bool :=
  (tousCotes n r).isPerm ((cohs n r).flatMap (fun e => [e, (e.2, e.1)]) ++
    (incs n r).flatMap (fun e => [e, e])) &&
  (cohs n r).length == n * (2 * r - 1) && (faces n r).length == n * (r + 1) &&
  (faces n r).all (fun Q => Q.length == 4)

/-- Valeur de f_Q en x pour une face donnée par la liste de ses sommets. -/
def fFace (x : Pt) : List Nat → Int
  | [a, b, c, d] => fQ x a b c d
  | _ => 0

/-- Proposition 5.2 (Q1-c), identité linéaire en les σ, abstraite : sous les hypothèses
calculables, Σ_Q (Σ_{∂Q} σ − 2) − Σ_{e coh.} (σ_{u→v} + σ_{v→u} − 1)
= n(2r − 1) + 2(Σ_{e incoh.} σ_e − n(r + 1)), pour toute fonction σ. -/
theorem q1c_lineaire (n r : Nat) (h : hypQ1c n r = true) (σ : Nat → Nat → Int) :
    sumI (faces n r) (fun Q => sumI (cotes Q) (fun d => σ d.1 d.2) - 2) -
      sumI (cohs n r) (fun e => σ e.1 e.2 + σ e.2 e.1 - 1) =
    (n * (2 * r - 1) : Nat) + 2 * (sumI (incs n r) (fun e => σ e.1 e.2) - (n * (r + 1) : Nat)) := by
  unfold hypQ1c at h
  simp only [Bool.and_eq_true, List.isPerm_iff, beq_iff_eq] at h
  obtain ⟨⟨⟨hp, hc⟩, hf⟩, _⟩ := h
  rw [sumI_sub_const, sumI_sub_const, ← sumI_flatMap]
  unfold tousCotes at hp
  rw [sumI_perm hp, sumI_append, sumI_flatMap, sumI_flatMap, hc, hf]
  have e1 : sumI (cohs n r) (fun a => sumI [a, (a.2, a.1)] (fun d => σ d.1 d.2)) =
      sumI (cohs n r) (fun e => σ e.1 e.2 + σ e.2 e.1) := by
    apply sumI_congr; intro a _; simp [sumI]
  have e2 : sumI (incs n r) (fun a => sumI [a, a] (fun d => σ d.1 d.2)) =
      2 * sumI (incs n r) (fun e => σ e.1 e.2) := by
    have : sumI (incs n r) (fun a => sumI [a, a] (fun d => σ d.1 d.2)) =
        sumI (incs n r) (fun e => σ e.1 e.2 + σ e.1 e.2) := by
      apply sumI_congr; intro a _; simp [sumI]
    rw [this, sumI_add]; omega
  rw [e1, e2]
  omega

/-- Proposition 5.2 (Q1-c) en tout point entier x, sur G_{k,r} : avec σ = s(x) et l'identité de
face, Σ_Q f_Q − Σ_{e coh.} E1(e) = n(2r − 1) + 2(Σ_{e incoh.} σ_e − n(r + 1)). -/
theorem q1c (n r : Nat) (h : hypQ1c n r = true) (x : Pt) :
    sumI (faces n r) (fFace x) - sumI (cohs n r) (fun e => E1 x e.1 e.2) =
    (n * (2 * r - 1) : Nat) + 2 * (sumI (incs n r) (fun e => s x e.1 e.2) - (n * (r + 1) : Nat)) := by
  have h4 : ∀ Q ∈ faces n r, Q.length = 4 := by
    unfold hypQ1c at h
    simp only [Bool.and_eq_true, List.all_eq_true, beq_iff_eq] at h
    exact h.2
  have hF : sumI (faces n r) (fFace x) =
      sumI (faces n r) (fun Q => sumI (cotes Q) (fun d => s x d.1 d.2) - 2) := by
    apply sumI_congr
    intro Q hQ
    match Q, h4 Q hQ with
    | [a, b, c, d], _ => simp only [fFace, cotes, sumI, face_identite]; omega
  rw [hF, ← q1c_lineaire n r h (s x)]
  rfl

end Q1

section Q1petits
set_option maxRecDepth 100000
set_option maxHeartbeats 0

theorem hyp_q1c : ∀ p ∈ couples, hypQ1c p.1 p.2 = true := by decide

/-- Q1-c sur 𝔽₂ : pour les couples contrôlés, Σ_Q f_Q − Σ_{coh.} E1 − 1 est pair en tout point
entier ; réduite modulo 2, la combinaison vaut 1 (réfutation de degré 3). -/
theorem q1c_F2 : ∀ p ∈ couples, ∀ x : Pt,
    (sumI (faces p.1 p.2) (fFace x) - sumI (cohs p.1 p.2) (fun e => E1 x e.1 e.2) - 1) % 2 = 0 := by
  intro p hp x
  rw [q1c p.1 p.2 (hyp_q1c p hp) x]
  have hodd : (p.1 * (2 * p.2 - 1)) % 2 = 1 := by
    have := charge_totale p hp
    rw [← this.1]; exact this.2
  omega

/-- Arêtes du dual marquées : (face, face, incohérente). -/
def dualS (n r : Nat) : List (Nat × Nat × Bool) :=
  (aretes n r).map fun e => ((facesDe n r e).getD 0 0, (facesDe n r e).getD 1 0, !coherente n r e)

def hypQ1d (n r : Nat) : Bool :=
  (List.range n).all (fun j => (dualS n r).contains (j, (j + 1) % n, true) ||
    (dualS n r).contains ((j + 1) % n, j, true)) &&
  (List.range (n * (r + 1))).all fun v =>
    v == 0 || (dualS n r).any fun a => (a.2.1 == v && decide (a.1 < v)) || (a.1 == v && decide (a.2.1 < v))

theorem hyp_q1d : ∀ p ∈ couples, hypQ1d p.1 p.2 = true := by decide

/-- Proposition 5.3 sur G_{k,r}, pour les couples contrôlés, sur tout anneau où a = −a ⇒ a = 0
(en particulier ℤ et 𝔽₃) : ∂₂λ = 0 force λ = 0. -/
theorem q1d_petits {α : Type} [Neg α] [Zero α] (hnn : ∀ a : α, - -a = a)
    (h2 : ∀ a : α, a = -a → a = 0) (hn0 : -(0 : α) = 0) :
    ∀ p ∈ couples, ∀ lam : Nat → α, EqBord lam (dualS p.1 p.2) →
      ∀ v < p.1 * (p.2 + 1), lam v = 0 := by
  intro p hp lam hEq
  have h := hyp_q1d p hp
  unfold hypQ1d at h
  simp only [Bool.and_eq_true, List.all_eq_true, List.mem_range, Bool.or_eq_true,
    List.contains_iff_mem, beq_iff_eq, List.any_eq_true, decide_eq_true_eq] at h
  obtain ⟨hc, hpar⟩ := h
  have hn : p.1 % 2 = 1 := by have := couples_impairs p hp; omega
  apply noyau_nul hnn h2 hn0 _ p.1 hn (dualS p.1 p.2) lam hEq hc
  intro v hv0 hv
  rcases hpar v hv with h | h
  · omega
  · exact h

end Q1petits

end Cyc91

#print axioms Cyc91.phi_symetrise
#print axioms Cyc91.face_identite
#print axioms Cyc91.XX_certificat
#print axioms Cyc91.sigma_booleen
#print axioms Cyc91.E1_propre
#print axioms Cyc91.E2_propre
#print axioms Cyc91.deux_pas_montants
#print axioms Cyc91.parite_face
#print axioms Cyc91.pi_nul
#print axioms Cyc91.colorations_face
#print axioms Cyc91.comptes
#print axioms Cyc91.faces_cycles
#print axioms Cyc91.deux_faces
#print axioms Cyc91.liens_cycles
#print axioms Cyc91.nb_coherentes
#print axioms Cyc91.charge_totale
#print axioms Cyc91.sumN_zero
#print axioms Cyc91.sumN_add
#print axioms Cyc91.sumN_mul
#print axioms Cyc91.sumN_le
#print axioms Cyc91.sumN_comm
#print axioms Cyc91.countP_sumN
#print axioms Cyc91.countP_flatMap
#print axioms Cyc91.existe_nul
#print axioms Cyc91.coupe_norm
#print axioms Cyc91.nbCoupe_norm
#print axioms Cyc91.nbCoupe_perm
#print axioms Cyc91.chemin_constant
#print axioms Cyc91.coupe_L1
#print axioms Cyc91.coupe_L2
#print axioms Cyc91.hyp_coupe
#print axioms Cyc91.couples_impairs
#print axioms Cyc91.hypCoupe_spec
#print axioms Cyc91.coupe_L1_petits
#print axioms Cyc91.coupe_L2_petits
#print axioms Cyc91.bord_dsym
#print axioms Cyc91.parite_xor
#print axioms Cyc91.charge_dsym
#print axioms Cyc91.countP_xor_le
#print axioms Cyc91.card_dsym
#print axioms Cyc91.parite_faux
#print axioms Cyc91.rel_refl
#print axioms Cyc91.rel_symm
#print axioms Cyc91.rel_trans
#print axioms Cyc91.un_pas_moins_un
#print axioms Cyc91.connexe_de_parents
#print axioms Cyc91.axiome_equiv
#print axioms Cyc91.parents_ok
#print axioms Cyc91.parentsOK_spec
#print axioms Cyc91.relation_transitive_petits
#print axioms Cyc91.un_pas_moins_un_petits
#print axioms Cyc91.noyau_nul
#print axioms Cyc91.hyp_Int
#print axioms Cyc91.hyp_F3
#print axioms Cyc91.F2_echoue
#print axioms Cyc91.sumI_perm
#print axioms Cyc91.sumI_append
#print axioms Cyc91.sumI_flatMap
#print axioms Cyc91.sumI_add
#print axioms Cyc91.sumI_sub_const
#print axioms Cyc91.sumI_congr
#print axioms Cyc91.q1c_lineaire
#print axioms Cyc91.q1c
#print axioms Cyc91.hyp_q1c
#print axioms Cyc91.q1c_F2
#print axioms Cyc91.hyp_q1d
#print axioms Cyc91.q1d_petits
