# CYC-0086 · Le nombre de circuits minimaux est-il concentré sous ν, et le recâblage des portes de type « ET » brasse-t-il le profil ?

## Question

Avec le modèle ci-dessous, celui de CYC-0085 :

1. **Concentration.** Pour tout couple fixé (c, β), avec c ≥ 1 et β ∈ (0, 1), et en particulier pour (c, β) = (1, 1/4), décider comment se comporte, quand n tend vers l'infini, la distance en variation totale

  Λₙ = TV(ν⁼ₘ, ρₘ)

   entre l'uniforme ν⁼ₘ sur les fonctions de complexité exacte m et la loi ρₘ qui pondère chacune d'elles par son nombre r(F) de circuits minimaux. Donner une borne explicite en fonction de n, c et β, et l'ordre de grandeur de la variance de log r(F) sous ν⁼ₘ.
2. **Brassage.** Décider si le recâblage d'une porte de type « ET » d'un circuit minimal déplace le profil π(F) de la fonction calculée :
   - avec une probabilité minorée par une constante ;
   - dans un sous-espace de dimension proche de p + t quand on recâble toutes les portes une à une.
3. **Transfert.** Décider si l'on peut tirer de ces recâblages une majoration de la distance Δₙ du profil à l'uniforme, définie dans CYC-0085. Sinon, montrer qu'aucun argument de ce type ne suffit.

Les quantités sont définies plus bas.

## Modèle et conventions (ceux de CYC-0011 et CYC-0085)

**Fonctions et classes de complexité**

- n ≥ 2 entier, [n] = {1, …, n}.
- **Eⱼ** contient une fois chaque fonction distincte F : {0,1}ⁿ → {0,1} calculable par un DAG d'au plus j portes de la base B₂ (les seize fonctions binaires).
  - Les sources constantes 0 et 1 sont gratuites.
  - La sortie directement sur un fil est gratuite.
  - Profondeur et partage sont libres.
- **Complexité exacte.** C(F) est le plus petit j tel que F ∈ Eⱼ, et E⁼ⱼ = Eⱼ ∖ Eⱼ₋₁.
- **Paramètres :**
  - a = ⌊2^(βn)/(cn)⌋ ;
  - m = a − n − 1 ;
  - p = binom(n, 2), t = binom(n, 3).
- **Profil.** π(F) = (a_S(F))_{|S|∈{2,3}} ∈ {0,1}^(p+t), où a_S(F) = ⊕_{T⊆S} F(1_T) est le coefficient de la forme normale algébrique sur le corps à deux éléments. L'application F ↦ π(F) est linéaire.
- **Lois.** ν est l'uniforme sur Eₘ, ν⁼ⱼ l'uniforme sur E⁼ⱼ, et U_π l'uniforme sur {0,1}^(p+t). On note Δₙ = TV(ν_π, U_π), où ν_π est l'image de ν par π.

**Circuits**

- **Circuit de taille k.** Une suite de portes g₁, …, g_k. Chaque porte gᵢ a :
  - un type φᵢ ∈ B₂ ;
  - deux fils d'entrée pris parmi x₁, …, xₙ, 0, 1, g₁, …, gᵢ₋₁.

  La sortie est g_k. On identifie deux circuits qui diffèrent :
  - par une renumérotation des portes qui préserve types, fils et sortie ;
  - par l'échange des deux fils d'une porte, accompagné de la transposition de son type, φ(y, z) ↦ φ(z, y).
- **Circuits minimaux.** R(F) est l'ensemble des classes de circuits de taille C(F) qui calculent F, et r(F) = |R(F)|.
- **Autre convention de comptage.** Un résultat peut employer une autre convention (programmes ordonnés, par exemple). Il doit alors l'énoncer et dire si la réponse en dépend.
- **Loi pondérée.** ρⱼ est la loi sur E⁼ⱼ donnée par ρⱼ(F) = r(F) / Σ_{G∈E⁼ⱼ} r(G). C'est la loi de la fonction calculée par un circuit minimal tiré uniformément parmi tous les circuits minimaux des fonctions de complexité j.
- **Types.** Les dix types de B₂ qui dépendent de leurs deux entrées se répartissent en deux familles :
  - huit types « ET », φ(y, z) = (y ⊕ a)(z ⊕ b) ⊕ c ;
  - deux types « XOR », φ(y, z) = y ⊕ z ⊕ c.

**Remarque, élémentaire, à vérifier par qui s'en sert.** Si C(F) ≥ 1 et F ≠ ¬xᵢ, toute porte d'un circuit minimal est de l'un de ces dix types et lit deux fils distincts, non constants. En effet, B₂ est stable par négation d'une entrée : une porte unaire ou constante se supprime ou s'absorbe dans les portes qui la lisent.

## Recâblage

- **Porte recâblée.** Soient Γ un circuit de taille k qui calcule F, et v une porte de Γ de type « ET », de paramètres (a, b, c). Pour θ = (α, β′, γ) ∈ {0,1}³, Γ_{v,θ} est le circuit où v reçoit les paramètres (a ⊕ α, b ⊕ β′, c ⊕ γ), le reste étant inchangé.
- **Ce que calcule le circuit recâblé.** Γ_{v,θ} a la même taille k et calcule une fonction F_{v,θ} ∈ E_k, pas nécessairement de complexité exacte k. Si Y_v et Z_v sont les fonctions portées par les deux fils de v, la fonction portée par v change de α·Z_v ⊕ β′·Y_v ⊕ (constante). Si v est la sortie, F_{v,θ} = F ⊕ α·Z_v ⊕ β′·Y_v ⊕ (constante).
- **Déplacement du profil.** δ_{v,θ}(Γ) = π(F) ⊕ π(F_{v,θ}).
- **Ensemble des déplacements.** D(Γ) est le sous-espace de {0,1}^(p+t) engendré par les δ_{v,θ}(Γ), pour toutes les portes v de type « ET » de Γ et tous les θ.
- **Tirage de référence.** F suit ν⁼ⱼ, puis Γ est uniforme dans R(F), v est uniforme parmi les portes de type « ET » de Γ, et θ est uniforme dans {0,1}³ ∖ {0}.

## Ce qui est acquis (registre du laboratoire)

- **C-490 (cycle 85, niveau 3).** Δₙ ≤ TV(ν, η₂₃) = 1 − η₂₃(Eₘ). Ici η₂₃ est la loi de F ⊕ G, avec F ~ ν et G une forme de degrés deux et trois uniforme et indépendante, et η₂₃(Eₘ) est la masse qu'elle laisse dans Eₘ. Le test optimal est « F ∈ Eₘ ». Le cardinal de Eₘ, l'isopérimétrie et les symétries gratuites (translation des entrées, permutation des variables, négation de la sortie) ne décident pas Δₙ → 0, même ensemble.
- **Cycle 85, propositions de la confrontation.** Une loi de circuits tirés au hasard avec les seize types est à distance au moins 1/8 de ν, parce que la porte de sortie est constante avec probabilité 1/8.
- **C-488 (cycle 84).** θₙ = |Eₘ₋d|/|Eₘ| ≤ 2^(−Ω(n³)) pour β < 1, avec d = 2p + 3t.
- **Valeurs exactes du cycle 85.** Les tables de ν_π sont calculées à n = 4 pour tout j et à n = 5 pour j ≤ 6. Par exemple, à n = 5, j = 6 : |E₆| = 9 548 688 et Δ = 0,773.

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié sur le nombre de circuits, formules ou programmes minimaux d'une fonction, ou sur sa loi sous l'uniforme des fonctions de complexité donnée, ou sur une quantité qui le commande. Donner sa source exacte, ses hypothèses et leur traduction dans ce modèle. Sinon, les références examinées et pourquoi elles ne s'appliquent pas.
- **R2 · Énoncés.** Au moins l'une des issues suivantes, démontrée avec constantes explicites :
  - (a) Λₙ → 0, avec une borne explicite : r est concentré sous ν⁼ₘ ;
  - (b) Λₙ ≥ δ > 0 sur une suite infinie de longueurs, ou Λₙ → 1, avec un événement de F qui le réalise et l'ordre de Var log r(F) ;
  - (c) le brassage : une minoration, par une constante, de la probabilité que δ_{v,θ}(Γ) ≠ 0 sous le tirage de référence ; ou bien dim D(Γ) = p + t avec probabilité 1 − o(1) ; ou un contre-exemple à l'une de ces deux affirmations ;
  - (d) le transfert : soit une majoration de Δₙ par des quantités liées aux recâblages (Λₙ, une distance de mélange, une masse explicite), avec la chaîne complète ; soit une famille ou un modèle jouet qui montre que les recâblages des portes de type « ET », même joints à la concentration de r, ne suffisent pas à décider Δₙ → 0.

  Un résultat partiel est recevable s'il est énoncé comme tel, par exemple pour la seule porte de sortie ou pour un régime de k plus petit que m.
- **R3 · Expérience.** Un programme exécutable, en Python avec la bibliothèque standard, qui calcule exactement :
  - à n = 4 pour tout k, et à n = 5 pour k ≤ 5 au moins (k = 6 si c'est faisable), la loi de r(F) sous ν⁼ₖ : minimum, maximum, moyenne, coefficient de variation, Λ, variance de log r ;
  - la part des triplets (Γ, v, θ) avec δ ≠ 0, en distinguant la porte de sortie des portes internes ;
  - la loi de dim D(Γ).

  Contrôler sur ces cas finis toute identité finie sur laquelle repose R2. Distinguer ce qui est calculé de ce qui est extrapolé.
- **R4 · Portée.** Ce que le résultat change pour la question de CYC-0085 (Δₙ, η₂₃(Eₘ)) et pour C-490. Dire si le recâblage par types de portes est retenu, corrigé ou fermé comme voie vers Δₙ → 0.

## Exemples limites à traiter

- k petit devant n, par exemple k ≤ n − 1 : les fonctions ne lisent pas toutes les variables.
- La seule porte de sortie recâblée, et les seules portes internes.
- Une base restreinte aux huit types « ET », sans XOR : la réponse change-t-elle ?

## Hors périmètre

Toute conclusion sur P contre NP, sur Gap-MCSP en général ou sur la valeur de Bₙ + Rₙ. Le résultat visé porte sur la multiplicité des circuits minimaux, sur une opération de recâblage et sur la loi d'un profil de coefficients sous l'uniforme des fonctions de complexité bornée.

## Réussite

Niveau 3 visé : un énoncé démontré avec ses constantes, critiqué et audité, et une expérience exécutable qui contrôle les cas finis. Si seul un résultat partiel est obtenu, le cycle donne :
- l'énoncé démontré ;
- ce qui reste ouvert au même critère ;
- l'ingrédient qui manque.
