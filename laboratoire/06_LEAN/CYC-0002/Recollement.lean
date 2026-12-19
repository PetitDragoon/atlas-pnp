import Std

/-! Recollement de formes linéaires sur des sous-espaces binaires. -/

namespace Recollement

abbrev Vecteur (d : Nat) := Fin d → Bool

variable {d : Nat}

def nul : Vecteur d := fun _ => false

def plus (x y : Vecteur d) : Vecteur d := fun i => Bool.xor (x i) (y i)

private theorem xor_rectangle : ∀ a b c e : Bool,
    Bool.xor a b = Bool.xor c e → Bool.xor a c = Bool.xor b e := by decide

private theorem xor_medial : ∀ a b c e : Bool,
    Bool.xor (Bool.xor a b) (Bool.xor c e) = Bool.xor (Bool.xor a c) (Bool.xor b e) := by decide

private theorem plus_nul (x : Vecteur d) : plus x nul = x := by
  funext i
  simp [plus, nul]

private theorem nul_plus (x : Vecteur d) : plus nul x = x := by
  funext i
  simp [plus, nul]

private theorem rectangle {a b c e : Vecteur d} (h : plus a b = plus c e) :
    plus a c = plus b e := by
  funext i
  exact xor_rectangle _ _ _ _ (congrFun h i)

private theorem medial (a b c e : Vecteur d) :
    plus (plus a b) (plus c e) = plus (plus a c) (plus b e) := by
  funext i
  exact xor_medial _ _ _ _

structure Espace (d : Nat) where
  mem : Vecteur d → Prop
  mem_nul : mem nul
  mem_plus {x y : Vecteur d} : mem x → mem y → mem (plus x y)

def Inclus (A B : Espace d) := ∀ {x}, A.mem x → B.mem x

def inter (A B : Espace d) : Espace d where
  mem x := A.mem x ∧ B.mem x
  mem_nul := ⟨A.mem_nul, B.mem_nul⟩
  mem_plus hx hy := ⟨A.mem_plus hx.1 hy.1, B.mem_plus hx.2 hy.2⟩

structure Decomposition (A B : Espace d) (x : Vecteur d) where
  a : Vecteur d
  b : Vecteur d
  ha : A.mem a
  hb : B.mem b
  eq : plus a b = x

def somme (A B : Espace d) : Espace d where
  mem x := Nonempty (Decomposition A B x)
  mem_nul := ⟨⟨nul, nul, A.mem_nul, B.mem_nul, plus_nul nul⟩⟩
  mem_plus := by
    intro x y ⟨u⟩ ⟨v⟩
    exact ⟨⟨plus u.a v.a, plus u.b v.b, A.mem_plus u.ha v.ha,
      B.mem_plus u.hb v.hb, (medial u.a v.a u.b v.b).trans (by rw [u.eq, v.eq])⟩⟩

theorem gaucheIncluse (A B : Espace d) : Inclus A (somme A B) :=
  fun h => ⟨⟨_, nul, h, B.mem_nul, plus_nul _⟩⟩

theorem droiteIncluse (A B : Espace d) : Inclus B (somme A B) :=
  fun h => ⟨⟨nul, _, A.mem_nul, h, nul_plus _⟩⟩

structure Forme (A : Espace d) where
  val : (x : Vecteur d) → A.mem x → Bool
  additive {x y : Vecteur d} (hx : A.mem x) (hy : A.mem y) :
    val (plus x y) (A.mem_plus hx hy) = Bool.xor (val x hx) (val y hy)

@[ext] theorem Forme.ext {A : Espace d} {f g : Forme A}
    (h : ∀ x hx, f.val x hx = g.val x hx) : f = g := by
  cases f with
  | mk fv fa =>
    cases g with
    | mk gv ga =>
      have hval : fv = gv := funext (fun x => funext (h x))
      cases hval
      rfl

theorem Forme.zero {A : Espace d} (f : Forme A) : f.val nul A.mem_nul = false := by
  have h := f.additive A.mem_nul A.mem_nul
  have e : ∀ x : Bool, x = Bool.xor x x → x = false := by decide
  exact e _ (by simpa only [plus_nul] using h)

def restreindre {A B : Espace d} (h : Inclus A B) (f : Forme B) : Forme A where
  val x hx := f.val x (h hx)
  additive hx hy := f.additive (h hx) (h hy)

def Compatibles {A B : Espace d} (f : Forme A) (g : Forme B) :=
  ∀ x (ha : A.mem x) (hb : B.mem x), f.val x ha = g.val x hb

structure Paire (A B : Espace d) where
  gauche : Forme A
  droite : Forme B
  accord : Compatibles gauche droite

@[ext] theorem Paire.ext {A B : Espace d} {p q : Paire A B} (hl : p.gauche = q.gauche)
    (hr : p.droite = q.droite) : p = q := by
  cases p
  cases q
  cases hl
  cases hr
  rfl

def separer {A B : Espace d} (f : Forme (somme A B)) : Paire A B where
  gauche := restreindre (gaucheIncluse A B) f
  droite := restreindre (droiteIncluse A B) f
  accord _ _ _ := rfl

private def valeur {A B : Espace d} {x : Vecteur d} (p : Paire A B)
    (u : Decomposition A B x) := Bool.xor (p.gauche.val u.a u.ha) (p.droite.val u.b u.hb)

private theorem valeur_unique {A B : Espace d} {x : Vecteur d} (p : Paire A B)
    (u v : Decomposition A B x) : valeur p u = valeur p v := by
  have h := rectangle (u.eq.trans v.eq.symm)
  have ha := A.mem_plus u.ha v.ha
  have hb := B.mem_plus u.hb v.hb
  have eqInter := p.accord _ ha (h ▸ hb)
  have evalB : p.droite.val (plus u.a v.a) (h ▸ hb) =
      p.droite.val (plus u.b v.b) hb := by
    have q : (⟨plus u.a v.a, h ▸ hb⟩ : Subtype B.mem) = ⟨plus u.b v.b, hb⟩ := Subtype.ext h
    exact congrArg (fun t : Subtype B.mem => p.droite.val t.val t.property) q
  exact xor_rectangle _ _ _ _ (((p.gauche.additive u.ha v.ha).symm.trans eqInter).trans
    (evalB.trans (p.droite.additive u.hb v.hb)))

private noncomputable def valRecollee {A B : Espace d} (p : Paire A B)
    (x : Vecteur d) (hx : (somme A B).mem x) : Bool := valeur p (Classical.choice hx)

private theorem valRecollee_eq {A B : Espace d} (p : Paire A B) {x : Vecteur d}
    (u : Decomposition A B x) : valRecollee p x ⟨u⟩ = valeur p u :=
  valeur_unique p _ u

noncomputable def recoller {A B : Espace d} (p : Paire A B) : Forme (somme A B) where
  val := valRecollee p
  additive := by
    intro x y ⟨u⟩ ⟨v⟩
    let t : Decomposition A B (plus x y) :=
      ⟨plus u.a v.a, plus u.b v.b, A.mem_plus u.ha v.ha, B.mem_plus u.hb v.hb,
       (medial u.a v.a u.b v.b).trans (by rw [u.eq, v.eq])⟩
    rw [valRecollee_eq p t, valRecollee_eq p u, valRecollee_eq p v]
    change Bool.xor (p.gauche.val _ _) (p.droite.val _ _) = _
    rw [p.gauche.additive u.ha v.ha, p.droite.additive u.hb v.hb]
    exact xor_medial _ _ _ _

theorem recoller_separer {A B : Espace d} (f : Forme (somme A B)) :
    recoller (separer f) = f := by
  apply Forme.ext
  intro x ⟨u⟩
  obtain ⟨a, b, ha, hb, rfl⟩ := u
  exact (valRecollee_eq (separer f) ⟨a, b, ha, hb, rfl⟩).trans
    (f.additive (gaucheIncluse A B ha) (droiteIncluse A B hb)).symm

theorem separer_recoller {A B : Espace d} (p : Paire A B) : separer (recoller p) = p := by
  obtain ⟨f, g, hagree⟩ := p
  apply Paire.ext
  · apply Forme.ext
    intro x hx
    exact (valRecollee_eq ⟨f, g, hagree⟩ ⟨x, nul, hx, B.mem_nul, plus_nul x⟩).trans
      (by simp [valeur, g.zero])
  · apply Forme.ext
    intro x hx
    exact (valRecollee_eq ⟨f, g, hagree⟩ ⟨nul, x, A.mem_nul, hx, nul_plus x⟩).trans
      (by simp [valeur, f.zero])

theorem bijection_recollement (A B : Espace d) :
    Function.LeftInverse (@recoller d A B) separer ∧
    Function.RightInverse (@recoller d A B) separer :=
  ⟨recoller_separer, separer_recoller⟩

/-- Le bord parent est contenu dans la somme des deux bords enfants. -/
theorem bord_parent (A B O : Espace d) :
    Inclus (inter (somme A B) O) (somme (inter A (somme B O)) (inter B (somme A O))) := by
  intro x ⟨⟨⟨a, b, ha, hb, eq⟩⟩, ho⟩
  have invL : plus b x = a := by
    rw [← eq]
    funext i
    have h : ∀ u v, Bool.xor v (Bool.xor u v) = u := by decide
    exact h _ _
  have invR : plus a x = b := by
    rw [← eq]
    funext i
    have h : ∀ u v, Bool.xor u (Bool.xor u v) = v := by decide
    exact h _ _
  exact ⟨⟨a, b, ⟨ha, ⟨⟨b, x, hb, ho, invL⟩⟩⟩, ⟨hb, ⟨⟨a, x, ha, ho, invR⟩⟩⟩, eq⟩⟩

section Fusion

variable (A B O : Espace d)

abbrev BordG := inter A (somme B O)
abbrev BordD := inter B (somme A O)
abbrev BordP := inter (somme A B) O
abbrev Joint := somme (BordG A B O) (BordD A B O)

theorem jointInclus : Inclus (Joint A B O) (somme A B) := by
  intro x ⟨⟨a, b, ha, hb, eq⟩⟩
  exact ⟨⟨a, b, ha.1, hb.1, eq⟩⟩

variable (bonG : Forme A → Prop) (bonD : Forme B → Prop) (θ : Forme (BordP A B O))

/-- Évaluations du parent satisfaisant les deux prédicats et l'indice imposé. -/
def FibreParent := {f : Forme (somme A B) //
  (bonG (separer f).gauche ∧ bonD (separer f).droite) ∧
  restreindre (fun hx => hx.1 : Inclus (BordP A B O) (somme A B)) f = θ}

/-- Pour chaque indice joint donnant θ, produit des deux fibres enfants. -/
def Contributions := (l : {j : Forme (Joint A B O) // restreindre (bord_parent A B O) j = θ}) ×
  ({f : Forme A // bonG f ∧
    restreindre (fun hx => hx.1 : Inclus (BordG A B O) A) f =
    restreindre (gaucheIncluse _ _) l.val} ×
   {g : Forme B // bonD g ∧
    restreindre (fun hx => hx.1 : Inclus (BordD A B O) B) g =
    restreindre (droiteIncluse _ _) l.val})

def ventiler (f : FibreParent A B O bonG bonD θ) : Contributions A B O bonG bonD θ :=
  ⟨⟨restreindre (jointInclus A B O) f.val, f.property.2⟩,
   ⟨(separer f.val).gauche, f.property.1.1, rfl⟩,
   ⟨(separer f.val).droite, f.property.1.2, rfl⟩⟩

private def paireContribution (c : Contributions A B O bonG bonD θ) : Paire A B where
  gauche := c.2.1.val
  droite := c.2.2.val
  accord := by
    intro x ha hb
    have hp : (BordG A B O).mem x := ⟨ha, gaucheIncluse B O hb⟩
    have hq : (BordD A B O).mem x := ⟨hb, gaucheIncluse A O ha⟩
    have p := congrArg (fun f : Forme (BordG A B O) => f.val x hp) c.2.1.property.2
    have q := congrArg (fun g : Forme (BordD A B O) => g.val x hq) c.2.2.property.2
    exact p.trans q.symm

private theorem indice_recolle (c : Contributions A B O bonG bonD θ) :
    restreindre (jointInclus A B O) (recoller (paireContribution A B O bonG bonD θ c)) = c.1.val := by
  let p := paireContribution A B O bonG bonD θ c
  have hse := separer_recoller p
  let j := restreindre (jointInclus A B O) (recoller p)
  have h : separer j = separer c.1.val := by
    apply Paire.ext
    · have hG := congrArg (fun q : Paire A B =>
          restreindre (fun hx => hx.1 : Inclus (BordG A B O) A) q.gauche) hse
      exact hG.trans c.2.1.property.2
    · have hD := congrArg (fun q : Paire A B =>
          restreindre (fun hx => hx.1 : Inclus (BordD A B O) B) q.droite) hse
      exact hD.trans c.2.2.property.2
  exact (recoller_separer j).symm.trans ((congrArg recoller h).trans (recoller_separer _))

noncomputable def rassembler (c : Contributions A B O bonG bonD θ) :
    FibreParent A B O bonG bonD θ := by
  let p := paireContribution A B O bonG bonD θ c
  refine ⟨recoller p, ⟨?_, ?_⟩, ?_⟩
  · rw [separer_recoller]
    exact c.2.1.property.1
  · rw [separer_recoller]
    exact c.2.2.property.1
  · have h := congrArg (restreindre (bord_parent A B O)) (indice_recolle A B O bonG bonD θ c)
    exact h.trans c.1.property

theorem rassembler_ventiler (f : FibreParent A B O bonG bonD θ) :
    rassembler A B O bonG bonD θ (ventiler A B O bonG bonD θ f) = f := by
  apply Subtype.ext
  exact recoller_separer f.val

theorem ventiler_rassembler (c : Contributions A B O bonG bonD θ) :
    ventiler A B O bonG bonD θ (rassembler A B O bonG bonD θ c) = c := by
  let p := paireContribution A B O bonG bonD θ c
  let c' := ventiler A B O bonG bonD θ (rassembler A B O bonG bonD θ c)
  have hlabel : c'.1 = c.1 := Subtype.ext (indice_recolle A B O bonG bonD θ c)
  have hse := separer_recoller p
  have hG : c'.2.1.val = c.2.1.val := congrArg Paire.gauche hse
  have hD : c'.2.2.val = c.2.2.val := congrArg Paire.droite hse
  change c' = c
  generalize c' = u at hlabel hG hD ⊢
  obtain ⟨l, g, h⟩ := c
  obtain ⟨l', g', h'⟩ := u
  cases hlabel
  have eg : g' = g := Subtype.ext hG
  have eh : h' = h := Subtype.ext hD
  cases eg
  cases eh
  rfl

/-- La fibre parent est en bijection avec une somme dépendante de produits de fibres. -/
theorem decomposition_fibre :
    Function.LeftInverse (rassembler A B O bonG bonD θ) (ventiler A B O bonG bonD θ) ∧
    Function.RightInverse (rassembler A B O bonG bonD θ) (ventiler A B O bonG bonD θ) :=
  ⟨rassembler_ventiler A B O bonG bonD θ, ventiler_rassembler A B O bonG bonD θ⟩

end Fusion

#print axioms bijection_recollement
#print axioms bord_parent
#print axioms decomposition_fibre

end Recollement
