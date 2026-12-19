/-
CYC-0085 · Théorème 4 de la démonstration, partie combinatoire, sans Mathlib
(préambule `Init` seul).

Cadre. G est un groupe abélien fini (structure `Groupe` : loi, opposé, neutre, quatre axiomes,
et une liste `univ` sans doublon qui contient chaque élément). E et H sont des listes sans
doublon d'éléments de G. On travaille à l'échelle entière |E|·|H| :

* ν(g)·|E|·|H| = `nu H E g` = |H| si g ∈ E, 0 sinon (ν uniforme sur E) ;
* η(g)·|E|·|H| = `eta G H E g` = #{(F, h) ∈ E × H : F + h = g}
  (η : loi de F + h, F uniforme sur E, h uniforme sur H, indépendants) ;
* 2·TV(ν, η)·|E|·|H| = Σ_g |nu g − eta g|  (`dist` est la distance |a − b| dans ℕ).

Énoncés prouvés (numérotation du théorème 4 de la démonstration v1) :

* `eta_le`        : η ≤ ν sur E (à l'échelle entière, eta g ≤ |H| pour tout g) ;
* `tv_formule`    : point 2, Σ_g |nu − eta| = 2·(|E|·|H| − Σ_{g∈E} eta g), c.-à-d.
                    TV(ν, η) = 1 − η(E) ;
* `paires`        : Σ_{g∈E} eta g = #{(F, h) ∈ E × H : F + h ∈ E} = Pr[F + h ∈ E]·|E|·|H| ;
* `paires_classes`: Σ_{g∈E} eta g = Σ_{g∈E} #{F ∈ E : g − F ∈ H} = Σ_c |S_c|² ;
* `paires_le`, `stable_iff` : Σ_c |S_c|² ≤ |E|·|H|, avec égalité si et seulement si
                    E + H ⊆ E (E réunion de classes quand H est un sous-groupe) ;
* `projection_eta`: point 1, pour un morphisme π : G → P bijectif de H sur P,
                    π₊η est uniforme : chaque fibre reçoit exactement |E| (= |E||H|/|P|) ;
* `card_H`        : |H| = |P| sous ces hypothèses ;
* `theoreme4`     : point 3, Σ_y | |H|·#{F ∈ E : π F = y} − |E| | ≤ 2·(|E||H| − Σ_{g∈E} eta g),
                    c.-à-d. TV(π₊ν, U_P) ≤ 1 − η(E) ;
* `test_le`       : point 6 (forme générale), pour tout test D, |ν(D) − η(D)| ≤ TV(ν, η) ;
* `un_monome`     : point 5, si π : G → Z/2 vaut 0 en 0 et 1 en x, et H = {0, x} :
                    |2·#{F ∈ E : π F = 1} − |E|| ≤ #{F ∈ E : F + x ∉ E}.

Ce qui n'est PAS prouvé ici : le modèle de circuits, Eₘ, le point 4 (Eₘ₋d + H ⊆ Eₘ),
le passage de (F₂)^N à ses fonctions booléennes, et l'application Φ des syndromes de C-090.
-/

namespace Cyc85

/-! ## Sommes finies sur une liste -/

/-- Somme d'entiers naturels sur une liste. -/
def somme {α : Type} : List α → (α → Nat) → Nat
  | [], _ => 0
  | a :: l, f => f a + somme l f

/-- Distance |a − b| entre deux entiers naturels. -/
def dist (a b : Nat) : Nat := (a - b) + (b - a)

section Sommes

variable {α : Type}

theorem somme_nil (f : α → Nat) : somme [] f = 0 := rfl

theorem somme_cons (a : α) (l : List α) (f : α → Nat) :
    somme (a :: l) f = f a + somme l f := rfl

theorem somme_congr (l : List α) (f g : α → Nat) (h : ∀ x ∈ l, f x = g x) :
    somme l f = somme l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [somme_cons, somme_cons, h a (by simp), ih (fun x hx => h x (by simp [hx]))]

theorem somme_zero (l : List α) : somme l (fun _ => 0) = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [somme_cons, ih]

theorem somme_add (l : List α) (f g : α → Nat) :
    somme l (fun x => f x + g x) = somme l f + somme l g := by
  induction l with
  | nil => rfl
  | cons a l ih => rw [somme_cons, somme_cons, somme_cons, ih]; omega

theorem somme_const (l : List α) (c : Nat) : somme l (fun _ => c) = l.length * c := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih =>
    rw [somme_cons, ih, List.length_cons, Nat.add_mul, Nat.one_mul]; omega

theorem somme_mul (l : List α) (c : Nat) (f : α → Nat) :
    somme l (fun x => c * f x) = c * somme l f := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih => rw [somme_cons, somme_cons, ih, Nat.mul_add]

theorem somme_le (l : List α) (f g : α → Nat) (h : ∀ x ∈ l, f x ≤ g x) :
    somme l f ≤ somme l g := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons a l ih =>
    rw [somme_cons, somme_cons]
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

/-- Fubini pour deux listes. -/
theorem somme_swap {β : Type} (l : List α) (k : List β) (F : α → β → Nat) :
    somme l (fun x => somme k (fun y => F x y)) = somme k (fun y => somme l (fun x => F x y)) := by
  induction l with
  | nil => rw [somme_nil]; exact (somme_zero k).symm
  | cons a l ih =>
    rw [somme_cons, ih]
    exact (somme_add k (fun y => F a y) (fun y => somme l (fun x => F x y))).symm

theorem somme_eq_iff (l : List α) (f : α → Nat) (c : Nat) (h : ∀ x ∈ l, f x ≤ c) :
    somme l f = l.length * c ↔ ∀ x ∈ l, f x = c := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih =>
    have ha := h a (by simp)
    have hl : ∀ x ∈ l, f x ≤ c := fun x hx => h x (by simp [hx])
    have hle : somme l f ≤ l.length * c := by
      rw [← somme_const]; exact somme_le l f _ hl
    rw [somme_cons, List.length_cons, Nat.add_mul, Nat.one_mul, List.forall_mem_cons, ← ih hl]
    constructor
    · intro e; constructor <;> omega
    · intro ⟨e1, e2⟩; omega

theorem dist_somme_le (l : List α) (a b : α → Nat) :
    dist (somme l a) (somme l b) ≤ somme l (fun x => dist (a x) (b x)) := by
  induction l with
  | nil => simp [somme_nil, dist]
  | cons x l ih =>
    rw [somme_cons, somme_cons, somme_cons]
    unfold dist at *
    omega

variable [DecidableEq α]

theorem somme_ite_eq (l : List α) (c : α) (f : α → Nat) (h : l.Nodup) :
    somme l (fun x => if x = c then f x else 0) = if c ∈ l then f c else 0 := by
  induction l with
  | nil => simp [somme_nil]
  | cons a l ih =>
    rw [List.nodup_cons] at h
    rw [somme_cons, ih h.2]
    by_cases hac : a = c
    · subst hac
      simp [h.1]
    · have hca : c ≠ a := fun e => hac e.symm
      simp [hac, hca]

theorem somme_ite_eq' (l : List α) (c : α) (f : α → Nat) (h : l.Nodup) :
    somme l (fun x => if c = x then f x else 0) = if c ∈ l then f c else 0 := by
  rw [← somme_ite_eq l c f h]
  apply somme_congr
  intro x _
  by_cases hx : x = c
  · subst hx; simp
  · have hx' : ¬ c = x := fun e => hx e.symm
    simp [hx, hx']

/-- Restreindre une somme sur `univ` à une liste E sans doublon. -/
theorem somme_restreinte (univ E : List α) (f : α → Nat) (hu : univ.Nodup)
    (hc : ∀ a, a ∈ univ) (hE : E.Nodup) :
    somme univ (fun g => if g ∈ E then f g else 0) = somme E f := by
  induction E with
  | nil =>
    show _ = 0
    exact (somme_congr univ _ (fun _ => 0) (by intro x _; simp)).trans (somme_zero univ)
  | cons a E ih =>
    rw [List.nodup_cons] at hE
    have hpt : ∀ g ∈ univ, (if g ∈ a :: E then f g else 0)
        = (if g = a then f g else 0) + (if g ∈ E then f g else 0) := by
      intro g _
      by_cases hga : g = a
      · subst hga; simp [hE.1]
      · simp [hga]
    rw [somme_congr _ _ _ hpt, somme_add, somme_ite_eq univ a f hu, ih hE.2, somme_cons]
    simp [hc a]

end Sommes

/-! ## Groupe abélien fini -/

/-- Groupe abélien fini : loi, opposé, neutre, axiomes, et liste exhaustive sans doublon. -/
structure Groupe (α : Type) where
  add : α → α → α
  neg : α → α
  zero : α
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  zero_add : ∀ a, add zero a = a
  neg_add : ∀ a, add (neg a) a = zero
  univ : List α
  univ_nodup : univ.Nodup
  mem_univ : ∀ a, a ∈ univ

namespace Groupe

variable {α : Type} (G : Groupe α)

theorem add_zero (a : α) : G.add a G.zero = a := by rw [G.add_comm, G.zero_add]

theorem add_neg_cancel (a b : α) : G.add (G.add a b) (G.neg b) = a := by
  rw [G.add_assoc, G.add_comm b, G.neg_add, G.add_zero]

/-- a + b = c ⟺ a = c − b. -/
theorem eq_iff_right (a b c : α) : G.add a b = c ↔ a = G.add c (G.neg b) := by
  constructor
  · intro h; rw [← h, G.add_neg_cancel]
  · intro h; rw [h, G.add_assoc, G.neg_add, G.add_zero]

/-- a + b = c ⟺ b = c − a. -/
theorem eq_iff_left (a b c : α) : G.add a b = c ↔ b = G.add c (G.neg a) := by
  rw [G.add_comm]; exact G.eq_iff_right b a c

end Groupe

/-! ## Les deux lois à l'échelle entière |E|·|H| -/

section Lois

variable {α : Type} [DecidableEq α]

/-- η(g)·|E|·|H| : nombre de couples (F, h) ∈ E × H avec F + h = g. -/
def eta (G : Groupe α) (H E : List α) (g : α) : Nat :=
  somme E (fun f => somme H (fun h => if G.add f h = g then 1 else 0))

/-- ν(g)·|E|·|H| pour ν uniforme sur E. -/
def nu (H E : List α) (g : α) : Nat := if g ∈ E then H.length else 0

variable (G : Groupe α) (H E : List α)

/-- Lemme maître : intégrer une fonction φ contre η revient à moyenner φ(F + h). -/
theorem masse (φ : α → Nat) :
    somme G.univ (fun g => φ g * eta G H E g)
      = somme E (fun f => somme H (fun h => φ (G.add f h))) := by
  have h1 : ∀ g ∈ G.univ, φ g * eta G H E g
      = somme E (fun f => somme H (fun h => if G.add f h = g then φ g else 0)) := by
    intro g _
    unfold eta
    rw [← somme_mul]
    apply somme_congr; intro f _
    rw [← somme_mul]
    apply somme_congr; intro h _
    by_cases e : G.add f h = g <;> simp [e]
  rw [somme_congr _ _ _ h1, somme_swap]
  apply somme_congr; intro f _
  rw [somme_swap]
  apply somme_congr; intro h _
  rw [somme_ite_eq' G.univ (G.add f h) φ G.univ_nodup]
  simp [G.mem_univ]

/-- Masse totale de η : |E|·|H|. -/
theorem eta_total : somme G.univ (eta G H E) = E.length * H.length := by
  have h := masse G H E (fun _ => 1)
  simp only [Nat.one_mul] at h
  rw [h, somme_congr E _ (fun _ => H.length) (fun f _ => by rw [somme_const, Nat.mul_one]),
    somme_const]

/-- Masse totale de ν : |E|·|H|. -/
theorem nu_total (hE : E.Nodup) : somme G.univ (nu H E) = E.length * H.length := by
  unfold nu
  rw [somme_restreinte G.univ E (fun _ => H.length) G.univ_nodup G.mem_univ hE, somme_const]

/-- η ≤ ν sur E : à l'échelle entière, eta g ≤ |H| pour tout g. -/
theorem eta_le (hE : E.Nodup) (g : α) : eta G H E g ≤ H.length := by
  unfold eta
  rw [somme_swap, ← Nat.mul_one H.length, ← somme_const]
  apply somme_le; intro h _
  have e : somme E (fun f => if G.add f h = g then 1 else 0)
      = somme E (fun f => if f = G.add g (G.neg h) then 1 else 0) := by
    apply somme_congr; intro f _
    by_cases e1 : G.add f h = g
    · have e2 := (G.eq_iff_right f h g).mp e1; rw [if_pos e1, if_pos e2]
    · have e2 : ¬ f = G.add g (G.neg h) := fun e2 => e1 ((G.eq_iff_right f h g).mpr e2)
      rw [if_neg e1, if_neg e2]
  rw [e, somme_ite_eq E _ (fun _ => 1) hE]
  split <;> simp

/-- Identité ponctuelle : |ν − η| + 2·min(ν, η) = ν + η, avec min = η sur E et 0 ailleurs. -/
theorem ponctuel (hE : E.Nodup) (g : α) :
    dist (nu H E g) (eta G H E g) + (if g ∈ E then eta G H E g else 0)
      + (if g ∈ E then eta G H E g else 0) = nu H E g + eta G H E g := by
  have hle := eta_le G H E hE g
  unfold nu dist
  by_cases hg : g ∈ E
  · simp only [hg, if_true]; omega
  · simp only [hg, if_false]; omega

/-- Point 2 du théorème 4, forme additive : 2·TV·|E||H| + 2·η(E)·|E||H| = 2·|E||H|. -/
theorem tv_egalite (hE : E.Nodup) :
    somme G.univ (fun g => dist (nu H E g) (eta G H E g)) + 2 * somme E (eta G H E)
      = 2 * (E.length * H.length) := by
  have h := somme_congr G.univ _ _ (fun g _ => ponctuel G H E hE g)
  rw [somme_add, somme_add, somme_add,
    somme_restreinte G.univ E (eta G H E) G.univ_nodup G.mem_univ hE,
    nu_total G H E hE, eta_total G H E] at h
  omega

/-- Σ_{g∈E} η(g)·|E||H| ≤ |E||H|, c.-à-d. η(E) ≤ 1. -/
theorem paires_le (hE : E.Nodup) : somme E (eta G H E) ≤ E.length * H.length := by
  rw [← somme_const]
  exact somme_le E _ _ (fun g _ => eta_le G H E hE g)

/-- **Point 2 du théorème 4.** 2·TV(ν, η)·|E||H| = 2·(|E||H| − η(E)·|E||H|),
c.-à-d. TV(ν, η) = 1 − η(E). -/
theorem tv_formule (hE : E.Nodup) :
    somme G.univ (fun g => dist (nu H E g) (eta G H E g))
      = 2 * (E.length * H.length - somme E (eta G H E)) := by
  have h1 := tv_egalite G H E hE
  have h2 := paires_le G H E hE
  omega

/-- Le test « g ∈ E » atteint la distance : (ν(E) − η(E))·|E||H| = |E||H| − η(E)·|E||H|. -/
theorem test_E_atteint (hE : E.Nodup) :
    somme E (fun g => nu H E g - eta G H E g) = E.length * H.length - somme E (eta G H E) := by
  have h : ∀ g ∈ E, nu H E g - eta G H E g + eta G H E g = H.length := by
    intro g hg
    have := eta_le G H E hE g
    unfold nu; simp only [hg, if_true]; omega
  have h2 := somme_congr E _ _ h
  rw [somme_add, somme_const] at h2
  omega

/-- η(E)·|E||H| compte les couples (F, h) ∈ E × H avec F + h ∈ E. -/
theorem paires (hE : E.Nodup) :
    somme E (eta G H E) = somme E (fun f => somme H (fun h => if G.add f h ∈ E then 1 else 0)) := by
  have h := masse G H E (fun g => if g ∈ E then 1 else 0)
  have h1 : ∀ g ∈ G.univ, (if g ∈ E then 1 else 0) * eta G H E g
      = (if g ∈ E then eta G H E g else 0) := by
    intro g _; by_cases hg : g ∈ E <;> simp [hg]
  rw [somme_congr _ _ _ h1, somme_restreinte G.univ E _ G.univ_nodup G.mem_univ hE] at h
  exact h

/-- Forme par classes : Σ_{g∈E} #{F ∈ E : g − F ∈ H}. Quand H est un sous-groupe,
#{F ∈ E : g − F ∈ H} = |S_c| pour la classe c = g + H, d'où Σ_c |S_c|². -/
theorem paires_classes (hH : H.Nodup) :
    somme E (eta G H E)
      = somme E (fun g => somme E (fun f => if G.add g (G.neg f) ∈ H then 1 else 0)) := by
  apply somme_congr; intro g _
  unfold eta
  apply somme_congr; intro f _
  have e : somme H (fun h => if G.add f h = g then 1 else 0)
      = somme H (fun h => if h = G.add g (G.neg f) then 1 else 0) := by
    apply somme_congr; intro h _
    by_cases e1 : G.add f h = g
    · have e2 := (G.eq_iff_left f h g).mp e1; rw [if_pos e1, if_pos e2]
    · have e2 : ¬ h = G.add g (G.neg f) := fun e2 => e1 ((G.eq_iff_left f h g).mpr e2)
      rw [if_neg e1, if_neg e2]
  rw [e, somme_ite_eq H _ (fun _ => 1) hH]

/-- **Égalité si et seulement si E est stable par H** : Σ_c |S_c|² = |E||H| ⟺ E + H ⊆ E,
c.-à-d. η(E) = 1 ⟺ TV(ν, η) = 0. -/
theorem stable_iff (hE : E.Nodup) :
    somme E (eta G H E) = E.length * H.length ↔ ∀ f ∈ E, ∀ h ∈ H, G.add f h ∈ E := by
  rw [paires G H E hE]
  have hle : ∀ f ∈ E, somme H (fun h => if G.add f h ∈ E then 1 else 0) ≤ H.length := by
    intro f _
    rw [← Nat.mul_one H.length, ← somme_const]
    apply somme_le; intro h _; split <;> simp
  rw [somme_eq_iff E _ _ hle]
  apply forall_congr'; intro f
  apply imp_congr_right; intro _
  have hle1 : ∀ h ∈ H, (if G.add f h ∈ E then 1 else 0) ≤ 1 := by
    intro h _; split <;> simp
  rw [← Nat.mul_one H.length, somme_eq_iff H _ 1 hle1]
  apply forall_congr'; intro h
  apply imp_congr_right; intro _
  by_cases hm : G.add f h ∈ E <;> simp [hm]

/-- **Point 6 (forme générale).** Pour tout test D : 2·|ν(D) − η(D)|·|E||H| ≤ Σ_g |ν − η|,
c.-à-d. |ν(D) − η(D)| ≤ TV(ν, η). -/
theorem test_le (hE : E.Nodup) (D : α → Bool) :
    2 * dist (somme G.univ (fun g => if D g then nu H E g else 0))
             (somme G.univ (fun g => if D g then eta G H E g else 0))
      ≤ somme G.univ (fun g => dist (nu H E g) (eta G H E g)) := by
  have hn := nu_total G H E hE
  have he := eta_total G H E
  have split : ∀ (a : α → Nat), somme G.univ a
      = somme G.univ (fun g => if D g then a g else 0)
        + somme G.univ (fun g => if D g then 0 else a g) := by
    intro a
    rw [← somme_add]
    apply somme_congr; intro g _
    cases D g <;> simp
  have d1 := dist_somme_le G.univ (fun g => if D g then nu H E g else 0)
    (fun g => if D g then eta G H E g else 0)
  have d2 := dist_somme_le G.univ (fun g => if D g then 0 else nu H E g)
    (fun g => if D g then 0 else eta G H E g)
  have hs : somme G.univ (fun g => dist (nu H E g) (eta G H E g))
      = somme G.univ (fun g => dist (if D g then nu H E g else 0) (if D g then eta G H E g else 0))
        + somme G.univ (fun g => dist (if D g then 0 else nu H E g)
            (if D g then 0 else eta G H E g)) := by
    rw [← somme_add]
    apply somme_congr; intro g _
    cases D g <;> simp [dist]
  have sn := split (nu H E)
  have se := split (eta G H E)
  rw [hs]
  unfold dist at d1 d2 ⊢
  omega

end Lois

/-! ## Projection par un morphisme bijectif sur H -/

section Projection

variable {α β : Type} [DecidableEq α] [DecidableEq β]
variable (G : Groupe α) (P : Groupe β) (H E : List α) (π : α → β)

/-- **Point 1 du théorème 4.** Si π est un morphisme et si chaque z ∈ P a exactement un
antécédent dans H, alors chaque fibre de π reçoit |E| à l'échelle |E||H| : π₊η est uniforme. -/
theorem projection_eta (hom : ∀ a b, π (G.add a b) = P.add (π a) (π b))
    (bij : ∀ z, somme H (fun h => if π h = z then 1 else 0) = 1) (y : β) :
    somme G.univ (fun g => if π g = y then eta G H E g else 0) = E.length := by
  have h1 : ∀ g ∈ G.univ, (if π g = y then eta G H E g else 0)
      = (if π g = y then 1 else 0) * eta G H E g := by
    intro g _; by_cases e : π g = y <;> simp [e]
  rw [somme_congr _ _ _ h1, masse G H E (fun g => if π g = y then 1 else 0),
    ← Nat.mul_one E.length, ← somme_const]
  apply somme_congr; intro f _
  refine Eq.trans ?_ (bij (P.add y (P.neg (π f))))
  apply somme_congr; intro h _
  rw [hom]
  by_cases e1 : P.add (π f) (π h) = y
  · have e2 := (P.eq_iff_left (π f) (π h) y).mp e1; rw [if_pos e1, if_pos e2]
  · have e2 : ¬ π h = P.add y (P.neg (π f)) :=
      fun e2 => e1 ((P.eq_iff_left (π f) (π h) y).mpr e2)
    rw [if_neg e1, if_neg e2]

omit [DecidableEq α] in
/-- Sous les mêmes hypothèses, |H| = |P|, donc la masse |E| de chaque fibre vaut
|E||H|/|P| : c'est exactement l'uniforme. -/
theorem card_H (bij : ∀ z, somme H (fun h => if π h = z then 1 else 0) = 1) :
    H.length = P.univ.length := by
  have h1 : somme P.univ (fun z => somme H (fun h => if π h = z then 1 else 0))
      = P.univ.length := by
    rw [← Nat.mul_one P.univ.length, ← somme_const]
    apply somme_congr; intro z _; exact bij z
  rw [somme_swap] at h1
  rw [← h1, ← Nat.mul_one H.length, ← somme_const]
  apply somme_congr; intro h _
  rw [somme_ite_eq' P.univ (π h) (fun _ => 1) P.univ_nodup]
  simp [P.mem_univ]

omit [DecidableEq α] in
/-- Traitement des données : projeter par π ne fait pas croître la distance. -/
theorem projection_contracte (a b : α → Nat) :
    somme P.univ (fun y => dist (somme G.univ (fun g => if π g = y then a g else 0))
                                (somme G.univ (fun g => if π g = y then b g else 0)))
      ≤ somme G.univ (fun g => dist (a g) (b g)) := by
  have h1 : ∀ y ∈ P.univ,
      dist (somme G.univ (fun g => if π g = y then a g else 0))
           (somme G.univ (fun g => if π g = y then b g else 0))
        ≤ somme G.univ (fun g => if π g = y then dist (a g) (b g) else 0) := by
    intro y _
    refine Nat.le_trans (dist_somme_le G.univ _ _) (Nat.le_of_eq ?_)
    apply somme_congr; intro g _
    by_cases e : π g = y <;> simp [e, dist]
  refine Nat.le_trans (somme_le _ _ _ h1) (Nat.le_of_eq ?_)
  rw [somme_swap]
  apply somme_congr; intro g _
  rw [somme_ite_eq' P.univ (π g) (fun _ => dist (a g) (b g)) P.univ_nodup]
  simp [P.mem_univ]

/-- La loi image de ν, à l'échelle |E||H| : |H|·#{F ∈ E : π F = y}. -/
theorem projection_nu (hE : E.Nodup) (y : β) :
    somme G.univ (fun g => if π g = y then nu H E g else 0)
      = H.length * somme E (fun f => if π f = y then 1 else 0) := by
  rw [← somme_mul]
  have h1 : ∀ g ∈ G.univ, (if π g = y then nu H E g else 0)
      = if g ∈ E then H.length * (if π g = y then 1 else 0) else 0 := by
    intro g _
    unfold nu
    by_cases e : π g = y <;> by_cases hg : g ∈ E <;> simp [e, hg]
  rw [somme_congr _ _ _ h1]
  exact somme_restreinte G.univ E _ G.univ_nodup G.mem_univ hE

/-- **Points 1 à 3 du théorème 4.** Pour E, H sans doublon, π morphisme bijectif de H sur P :
Σ_y | |H|·#{F ∈ E : π F = y} − |E| | ≤ 2·(|E||H| − Σ_{g∈E} η(g)·|E||H|).
Comme |H| = |P| (`card_H`), en divisant par 2|E||H| : TV(π₊ν, U_P) ≤ 1 − η(E). -/
theorem theoreme4 (hE : E.Nodup) (hom : ∀ a b, π (G.add a b) = P.add (π a) (π b))
    (bij : ∀ z, somme H (fun h => if π h = z then 1 else 0) = 1) :
    somme P.univ (fun y => dist (H.length * somme E (fun f => if π f = y then 1 else 0))
                                E.length)
      ≤ 2 * (E.length * H.length - somme E (eta G H E)) := by
  have h := projection_contracte G P π (nu H E) (eta G H E)
  rw [tv_formule G H E hE] at h
  refine Nat.le_trans (Nat.le_of_eq ?_) h
  apply somme_congr; intro y _
  rw [projection_nu G H E π hE y, projection_eta G P H E π hom bij y]

end Projection

/-! ## Le groupe à deux éléments et le point 5 (un monôme) -/

/-- Z/2 = (Bool, xor). -/
def Z2 : Groupe Bool where
  add := xor
  neg := id
  zero := false
  add_assoc := by decide
  add_comm := by decide
  zero_add := by decide
  neg_add := by decide
  univ := [false, true]
  univ_nodup := by decide
  mem_univ := by decide

section Monome

variable {α : Type} [DecidableEq α] (G : Groupe α) (E : List α) (x : α) (π : α → Bool)

/-- **Point 5 du théorème 4.** Si π : G → Z/2 est un morphisme avec π 0 = 0 et π x = 1
(ainsi a_S, avec x = x_S), alors |2·#{F ∈ E : π F = 1} − |E|| ≤ #{F ∈ E : F + x ∉ E},
c.-à-d. |ν(a_S = 1) − ½| ≤ ½·ν(F + x_S ∉ E). -/
theorem un_monome (hE : E.Nodup) (hom : ∀ a b, π (G.add a b) = Z2.add (π a) (π b))
    (h0 : π G.zero = false) (hx : π x = true) :
    dist (2 * somme E (fun f => if π f = true then 1 else 0)) E.length
      ≤ somme E (fun f => if G.add f x ∈ E then 0 else 1) := by
  have bij : ∀ z, somme [G.zero, x] (fun h => if π h = z then 1 else 0) = 1 := by
    intro z; cases z <;> simp [somme, h0, hx]
  have hT := theoreme4 G Z2 [G.zero, x] E π hE hom bij
  have hp := paires G [G.zero, x] E hE
  -- la somme sur Z/2 a deux termes, et #{π = 0} + #{π = 1} = |E|
  have hpart : somme E (fun f => if π f = false then 1 else 0)
      + somme E (fun f => if π f = true then 1 else 0) = E.length := by
    rw [← somme_add, ← Nat.mul_one E.length, ← somme_const]
    apply somme_congr; intro f _; cases π f <;> simp
  have hpaires : somme E (fun f => somme [G.zero, x] (fun h => if G.add f h ∈ E then 1 else 0))
      + somme E (fun f => if G.add f x ∈ E then 0 else 1) = 2 * E.length := by
    rw [← somme_add, Nat.mul_comm, ← somme_const]
    apply somme_congr; intro f hf
    simp only [somme, G.add_zero, hf, if_true]
    by_cases hm : G.add f x ∈ E <;> simp [hm]
  simp only [Z2, somme, List.length_cons, List.length_nil] at hT
  unfold dist at hT ⊢
  omega

end Monome

/-! ## Contrôle sur un exemple : G = (Z/2)², H = {0, (1,1)}, E = {00, 01, 10}, π = 1ʳᵉ coordonnée -/

def V2 : Groupe (Bool × Bool) where
  add := fun a b => (xor a.1 b.1, xor a.2 b.2)
  neg := id
  zero := (false, false)
  add_assoc := by
    intro ⟨a1, a2⟩ ⟨b1, b2⟩ ⟨c1, c2⟩
    cases a1 <;> cases a2 <;> cases b1 <;> cases b2 <;> cases c1 <;> cases c2 <;> rfl
  add_comm := by
    intro ⟨a1, a2⟩ ⟨b1, b2⟩
    cases a1 <;> cases a2 <;> cases b1 <;> cases b2 <;> rfl
  zero_add := by intro ⟨a1, a2⟩; cases a1 <;> cases a2 <;> rfl
  neg_add := by intro ⟨a1, a2⟩; cases a1 <;> cases a2 <;> rfl
  univ := [(false, false), (false, true), (true, false), (true, true)]
  univ_nodup := by decide
  mem_univ := by intro ⟨a1, a2⟩; cases a1 <;> cases a2 <;> decide

def H0 : List (Bool × Bool) := [(false, false), (true, true)]
def E0 : List (Bool × Bool) := [(false, false), (false, true), (true, false)]

/-- η = (1, 2, 2, 1)/6, ν = (2, 2, 2, 0)/6 : 2·TV·6 = 2, soit TV = 1/6 = 1 − 5/6. -/
example : (V2.univ.map (eta V2 H0 E0)) = [1, 2, 2, 1] := by decide
example : somme V2.univ (fun g => dist (nu H0 E0 g) (eta V2 H0 E0 g)) = 2 := by decide
example : somme E0 (eta V2 H0 E0) = 5 := by decide
/-- Δ = TV(π₊ν, U) = 1/6 : la borne du théorème 4 est atteinte ici. -/
example : somme Z2.univ (fun y => dist (H0.length * somme E0 (fun f => if f.1 = y then 1 else 0))
    E0.length) = 2 := by decide

/-- Les hypothèses de `theoreme4` sont satisfaites par cet exemple (pas de vacuité). -/
example : somme Z2.univ (fun y => dist (H0.length * somme E0 (fun f => if f.1 = y then 1 else 0))
    E0.length) ≤ 2 * (E0.length * H0.length - somme E0 (eta V2 H0 E0)) :=
  theoreme4 V2 Z2 H0 E0 Prod.fst (by decide) (fun _ _ => rfl) (by intro z; cases z <;> rfl)

end Cyc85

#print axioms Cyc85.tv_formule
#print axioms Cyc85.test_E_atteint
#print axioms Cyc85.paires_classes
#print axioms Cyc85.stable_iff
#print axioms Cyc85.test_le
#print axioms Cyc85.projection_eta
#print axioms Cyc85.card_H
#print axioms Cyc85.theoreme4
#print axioms Cyc85.un_monome
