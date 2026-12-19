# CYC-0079 · Formaliser en Lean le lemme de forçage de (R, NAE₄)

## Question

CYC-0078 a démontré, au niveau 3, que tout polymorphisme normalisé du couple à promesse (R, NAE₄) possède une ou deux coordonnées dont la mise à 1 force la sortie à 1. Ce lemme porte toute la preuve de NP-dureté du couple. Ce cycle demande : ce lemme, tel qu’énoncé ci-dessous, est-il accepté par le noyau de Lean 4 sous une proposition figée avant la démonstration ? Niveau visé : 4, pour ce lemme seul.

## Énoncé du cycle

Soit R = {1000, 0100, 0010, 0001, 0011} ⊆ {0,1}⁴. Pour tout entier n ≥ 0 et toute fonction f : {0,1}ⁿ → {0,1}, on suppose :

- **(P) polymorphisme.** Pour tout choix d’un mot de R par coordonnée, c’est-à-dire toute matrice n × 4 dont les lignes sont dans R, les valeurs de f sur les quatre colonnes ne sont pas toutes égales.
- **(N) normalisation.** f(0, …, 0) = 0.

Alors il existe deux coordonnées i et j, éventuellement égales, telles que tout point x avec x_i = x_j = 1 vérifie f(x) = 1.

Pour n = 0, l’hypothèse (P) est fausse (les quatre colonnes sont le même point vide) et l’énoncé est vrai par vacuité.

## Proposition Lean figée

La cible est déposée avant la phase de démonstration. Elle n’utilise que la bibliothèque standard de Lean 4.24.0. Elle code un point par une fonction `Fin n → Bool`, un choix de lignes par `M : Fin n → Fin 5`, et R par la table `R r c` qui vaut vrai quand r = c, ou quand r = 4 et c ∈ {2, 3}. Contrôle exécuté par la direction : la cible s’élabore, et `#eval` de la table donne les lignes 1000, 0100, 0010, 0001, 0011.

```lean
(
let R : Fin 5 → Fin 4 → Bool := fun r c => decide (r.val = c.val) || (decide (r.val = 4) && (decide (c.val = 2) || decide (c.val = 3)))
let Poly : (n : Nat) → ((Fin n → Bool) → Bool) → Prop := fun n f => ∀ M : Fin n → Fin 5, ¬ (f (fun i => R (M i) 0) = f (fun i => R (M i) 1) ∧ f (fun i => R (M i) 1) = f (fun i => R (M i) 2) ∧ f (fun i => R (M i) 2) = f (fun i => R (M i) 3))
∀ (n : Nat) (f : (Fin n → Bool) → Bool), Poly n f → f (fun _ => false) = false → ∃ i j : Fin n, ∀ x : Fin n → Bool, x i = true → x j = true → f x = true
)
```

## Résultats attendus

- **R1 · Preuve Lean.** Un source autonome, sans `sorry`, dont une déclaration a exactement le type de la cible ; axiomes admis : `propext`, `Classical.choice`, `Quot.sound`.
- **R2 · Preuve mathématique adaptée.** La démonstration de CYC-0078 réécrite pour ce codage : choix d’un point vrai de poids minimal plutôt que d’un support minimal pour l’inclusion, cas n = 0, coordonnées i = j.
- **R3 · Correspondance.** Pour chaque élément de l’énoncé en français (quantificateurs, R, colonnes, « pas toutes égales », normalisation, conclusion), l’élément de la cible qui l’exprime, et les écarts éventuels.
- **R4 · Contrôles de non-vacuité.** Une fonction qui satisfait (P) et (N) ; un exemple montrant que la conclusion tombe si l’on retire un mot de R.
- **R5 · Portée.** Ce que la formalisation couvre et ce qu’elle ne couvre pas dans la preuve de NP-dureté de CYC-0078 : la borne sur les ensembles forçants disjoints, le choix compatible avec les mineurs et la réduction restent au niveau 3.

## Hors périmètre

La NP-dureté elle-même, les théorèmes externes, l’antériorité. Toute conclusion sur P contre NP.

## Réussite

Niveau 4 si le contrôle Lean du laboratoire accepte la preuve contre la cible figée et si l’audit atteste la correspondance avec l’énoncé ci-dessus. Sinon, niveau 3 conservé pour le lemme, avec l’obstacle de formalisation nommé.
