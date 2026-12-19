import Base51

namespace Circle51

/-- Dérivation dont les étiquettes de largeur quatre sont autorisées par W. -/
inductive Built (F : Clause → Prop) (W : List Clause) : Clause → Prop
  | ax {c} (hF : F c) (can : c = qcanon c) (clean : Clean c)
      (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W) : Built F W c
  | res {a b c x} (ha : Built F W a) (hb : Built F W b) (h : Exact x a b c)
      (width : c.length ≤ 4) (wide : c.length = 4 → c ∈ W) : Built F W c

end Circle51
