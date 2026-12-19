# CYC-0094 · Degré formel au-delà de n : la borne d'étirement de VP ≠ VNP (OpenAI) tient-elle pour les circuits justes sur le cube de degré formel D > n, sur un corps de caractéristique fixe ?

## Question

La preuve d'OpenAI de VP ≠ VNP (manuscrit *VP and VNP are different*) contient un **théorème d'étirement** (théorème « stretch », l. 282–286 de la copie locale). Si un raccourcissement strict existe dans la caractéristique considérée, tout circuit dont la composante de degré n approche f_n a plus de 2^(n^σ) portes, pour n assez grand.

Le cycle 88 du carnet a établi le point suivant (niveau 3). Pour un circuit C qui coïncide avec f_n seulement sur le cube booléen, la preuve d'étirement reste applicable si le polynôme [C] est de degré au plus n. Elle cesse de l'être, telle qu'écrite, dès le degré n + 1.

**Question.** Soit p un premier fixé : p = 2 d'abord, puis p quelconque. Supposons qu'un raccourcissement strict existe en caractéristique p, c'est-à-dire que l'hypothèse du théorème d'étirement est satisfaite. Pour quelles fonctions D(n) peut-on démontrer qu'il existe σ′ > 0 tel que, pour tout n assez grand, aucun circuit arithmétique C ne vérifie les trois conditions suivantes ?

- C est à constantes dans F_p ;
- deg [C] ≤ D(n) ;
- C a au plus 2^(n^σ′) portes, et C(a) = f_n(a) pour tout a ∈ {0,1}^(2n).

On peut admettre les énoncés du texte dont l'énoncé et la preuve ne dépendent pas du circuit supposé. Tout énoncé du texte dont l'énoncé ou la preuve utilise le degré n du circuit, la forme de son application d'analyse ou le coût d'une requête doit être réénoncé pour le cas étudié et redémontré.

- **Cible :** D(n) = 2n.
- **Cible haute :** D(n) = n^(1+ε), pour un ε > 0 explicite en fonction des constantes du texte.
- **Réponse attendue :** la plus grande fonction D(n) atteinte, avec sa preuve. Si la réponse est négative au-delà d'un seuil, désigner l'énoncé du texte qui ne se transporte pas, avec la raison.

## Modèle et conventions

- **Source fixée.** Le texte TeX du 23 novembre 2026, copie locale `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex` (dépôt public openai/math, révision 3344da59). Les renvois (section, lemme, équation, ligne de la copie locale) portent sur ce texte. La formalisation Lean d'OpenAI suit une autre rédaction : on peut en lire les énoncés, mais on ne la compile pas.
- **Famille** (l. 61–68) : f_n(Z) = Σ_(x ∈ {0,1}ⁿ) c_x Z_(1,x₁) ⋯ Z_(n,xₙ), avec 2n variables et le degré n. Ici c_x compte les chemins acceptants d'une machine universelle, avec au plus n^1000 pas par chemin. Sur F_p, on lit c_x modulo p.
- **Constantes du théorème** (l. 305–306, relues sur la source le 9 décembre 2026). Pour un ρ > 0 fixé assez petit, qui dépend des données du raccourcissement :
  - σ = ρ/2 ;
  - M = 2^⌈n^σ⌉ ;
  - r = 2^⌈n^ρ⌉ ;
  - L = r².
- **Autres constantes du texte** (§ « Choice of scales », l. 828–840, relues le 9 décembre 2026) :
  - T = ⌊τ·log n⌋, R = K₀^T, ξ = τ/3, X₀ = r·n^(1−ξ) ;
  - τ > 0 est assez petit pour que R, C_*^T et 2^T soient tous ≤ n^(10^(−7)) ;
  - ρ est pris petit ensuite ;
  - K₀ ≥ 2 et C_* ≥ 2 sont des constantes fixes du § « Packing ».

  On garde ces définitions. Une modification doit être déclarée et justifiée.
- **Circuit.** Circuit arithmétique non uniforme : portes +, −, ×, constantes dans F_p. Son polynôme formel est noté [C]. Le **degré formel** est deg [C], le degré du polynôme calculé. Borner le degré syntaxique du circuit en est un cas particulier.
- **Calcul fonctionnel.** [C] ≡ f_n modulo l'idéal I engendré par les Z² − Z. Aucune autre hypothèse sur [C] que deg [C] ≤ D(n).
- **Acquis du carnet, à utiliser sans le redémontrer** (cycle 88, niveau 3 ; fiche `fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md`, démonstration `laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md`) :
  - **Lecture du circuit.** Dans la branche d'étirement, le circuit supposé n'est lu qu'à l'étape d'identification, par les cases du motif de la composante de degré n de [C] (l. 294–296, 329–330 et 743).
  - **Lemme B.** Si P ≡ f modulo I, avec f multilinéaire, alors pour tout support S, la somme des coefficients de P sur les monômes de support S est égale au coefficient de m_S dans f.
  - **Proposition C′.** Le lemme de rejeu (l. 310–326) et la lecture au motif excluent tout circuit exact de taille ≤ 2^(n^σ), à constantes dans un petit corps, dont les cases du motif sont justes. Avec des poids scalaires, le lemme de rejeu équivaut à π(Y(a)) ≠ π(c) (lemme R).
- **État initial, à vérifier (R1).** On annonce que la borne fonctionnelle est déjà obtenue pour D(n) = n + o(n^σ / log n), sous les mêmes hypothèses. Le cycle doit confirmer ou réfuter cette annonce. Un résultat ne compte comme progrès que s'il la dépasse.

## Résultats attendus

- **R1 · Antériorité, carnet, état initial.** Rédiger la section « Ce que le carnet savait déjà ». Donner le résultat publié le plus général qui donne tout ou partie de la réponse, avec sa source, ses hypothèses et leur traduction ici. Confirmer ou réfuter l'état initial, avec une preuve.
- **R2 · Inventaire.** Recenser chaque énoncé ou passage des §§ 3 à 9 dont l'énoncé ou la preuve fait intervenir le degré n du circuit supposé, la forme de son application d'analyse ou le coût d'une requête. Donner le renvoi au texte et la contrainte que chacun impose à D(n).
- **R3 · Énoncés modifiés et preuves.** Pour chaque ligne de R2, donner l'un des trois verdicts suivants :
  - « inchangé » ;
  - « tient après modification », avec l'énoncé modifié et sa preuve ;
  - « casse », avec la raison et, si possible, un témoin.

  Assembler ces verdicts en un énoncé final pour la plus grande D(n) atteinte.
- **R4 · Portée.** Dire ce que l'énoncé final devient sur F₂ pour des circuits booléens, et quelle classe de circuits booléens il couvre. Dire aussi ce qu'il ne couvre pas.
- **R5 · Expérience.** Écrire un programme exécutable (bibliothèque standard seulement) qui contrôle, sur de petits n et en caractéristiques 2 et 3, les identités algébriques employées pour D > n. Il recalcule tout depuis les définitions et prend en paramètres les constantes du texte qui ne sont pas explicites.

## Exemples limites à traiter

- D(n) = n : on doit retrouver le cycle 88.
- D(n) = n + 1, avec le témoin du cycle 88 : C₀ + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0).
- D(n) = 2n, et un circuit dont tous les monômes de support S ont des exposants ≥ 2.
- La cible haute D(n) = n^(1+ε) : vérifier toutes les contraintes, et pas seulement la première trouvée.

## Hors périmètre

- La validité de la preuve d'OpenAI : on la prend comme annoncée, et l'on signale toute étape qui paraît fausse dès le cas syntaxique.
- La branche sans raccourcissement (§ 2.1).
- Les circuits de degré formel non borné, sauf pour dire où la réponse s'arrête.
- La caractéristique 0 avec des constantes non entières, et les circuits de bord : on peut les mentionner, mais pas les traiter.
- Toute conclusion sur P contre NP au-delà de R4.

## Réussite

Niveau 3 visé :
- un énoncé final démontré pour une D(n) qui dépasse l'état initial, critiqué et audité ;
- l'inventaire R2 complet ;
- l'expérience exécutable ;
- une formalisation Lean des lemmes algébriques sur de petits cas, ou la lacune documentée.

Si aucune D(n) au-delà de l'état initial n'est atteinte, le cycle réussit aussi en désignant, avec sa preuve, l'énoncé du texte qui ne se transporte pas.
