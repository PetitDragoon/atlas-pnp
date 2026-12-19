<!-- CYC-0086, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 6 décembre 2026, contexte neuf, distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0086/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0086.md, en entier), recette 06_LEAN/README.md, modèle de forme 06_LEAN/CYC-0085/formalisation.md et Translation.lean. Non lus : explorations, confrontation, carte, notes de direction, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. -->

# Formalisation du cycle CYC-0086 : identités de Λ, modèle jouet et valeur Λ₂ = 96/475

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Trois pièces autonomes de la démonstration, dans un seul fichier, [Concentration.lean](Concentration.lean). D'abord les points 1 à 3 du lemme 0 : Λ = E_ν[(1 − r/r̄)₊] = 1 − E_ν[min(1, r/r̄)], l'événement {r < r̄} réalise la distance, Λ ≤ ½·√Var(r)/r̄, l'encadrement par ν(r ≥ ε·r̄), et le transfert ν(A) ≤ ν(r < t·r̄) + ρ(A)/t. Ensuite le théorème 15, le modèle jouet : noyau symétrique, un seul δ par voisin, multiplicité constante, et TV = 1 − |A|/2^q. Enfin, à n = 3, le décompte des fonctions de lecture unique (114) et de leurs coupures de tête (96 avec s = 1, 18 avec s = 3), puis Λ = 96/475. Le fichier compile avec le code 0, sans `sorry` ni `native_decide`.

**Le théorème 8 (Λ₂ = 96/475) est-il donc démontré formellement ?** Non, seulement son calcul final. Lean vérifie la valeur 96/475 pour la pondération, par s ou par r = 2s, d'un ensemble défini sans circuits : les fonctions φ(ψ(xᵢ, xⱼ), x_k), dont s compte les coupures de tête. Trois pas de la démonstration restent hors de Lean : cet ensemble est E⁼₂ (proposition 3), s est le nombre de classes normalisées de circuits minimaux (lemme 4), et r = 2^(k−1)·s (théorème 2). Ils demandent tous le modèle de circuits.

**Quels axiomes ?** `propext` et `Quot.sound`. Seul `noyau_un` ajoute `Classical.choice`, qui vient du lemme `List.nodup_range` de la bibliothèque standard de Lean. Les décomptes par `decide` n'emploient que `propext`. Tout reste dans le sous-ensemble admis par la recette.

## Ce que le carnet savait déjà

- **Recherche par les mots** dans `laboratoire/06_LEAN/` (« Cauchy », « Markov », « variation totale », « lecture unique », « testBit »). Elle rend les formalisations des cycles 2, 51, 82, 83 et 85. Seul [Translation.lean](../CYC-0085/Translation.lean) (CYC-0085) traite une distance en variation totale. J'en reprends la méthode : une échelle entière pour éviter les réels, et les sommes sur listes `somme`, `dist`, `somme_restreinte`, copiées puis complétées. Aucune formalisation antérieure ne porte sur une pondération par un poids r, sur une formule de lecture unique ou sur un noyau de recâblage.
- **Recherche par le sens** (`mots_sens.py`, index `~/.cache/second-cerveau/pnp`, k = 10). Question posée : « Quelle formalisation Lean d'une distance en variation totale entre lois pondérées existe déjà ? » Elle rend des veilles OpenAI (familles 089, 094, 113 à 139, 238), la fiche 52 (collisions du profil cubique) et la fiche 12 (VP ≠ VNP). Aucun de ces résultats n'est une formalisation réutilisable ici.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Concentration.lean](Concentration.lean), 587 lignes, SHA-256 `e438076394a66aed70abbdb92ca27dbf8ef9609f159066ae4bacd9259bc5ac6f` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'aux cycles 83 à 85 |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0086/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Concentration.lean` |
| Résultat | code de sortie 0 sur trois compilations. La sortie ne contient que les lignes de `#print axioms`. Temps réel : 3,88 s à froid, puis 2,48 s et 2,28 s. |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `decide +kernel`, ni `axiom` (contrôle par `grep`, aucune occurrence) |
| Options | `set_option maxRecDepth 100000` sur deux décomptes (`evenement`, `lambda2_s`), pour laisser l'élaborateur dérouler `decide`. Le noyau revérifie chaque terme. |
| Contrôle officiel | `labo.py controler-lean` non lancé. Le cycle vise le niveau 3 et aucune cible n'est figée, comme au cycle 85. |

### Axiomes imprimés

Voici la sortie exacte :

```text
'Cyc86.tv_formule' depends on axioms: [propext, Quot.sound]
'Cyc86.tv_min' depends on axioms: [propext, Quot.sound]
'Cyc86.test_le' depends on axioms: [propext, Quot.sound]
'Cyc86.test_atteint' depends on axioms: [propext, Quot.sound]
'Cyc86.cauchy_schwarz_tv' depends on axioms: [propext, Quot.sound]
'Cyc86.markov_bas' depends on axioms: [propext]
'Cyc86.markov_haut' depends on axioms: [propext, Quot.sound]
'Cyc86.transfert' depends on axioms: [propext, Quot.sound]
'Cyc86.tv_echelle' depends on axioms: [propext]
'Cyc86.tv_constante' depends on axioms: [propext, Quot.sound]
'Cyc86.noyau_symetrique' depends on axioms: [propext, Quot.sound]
'Cyc86.noyau_un' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc86.image_omega' depends on axioms: [propext, Quot.sound]
'Cyc86.jouet_lambda_nul' depends on axioms: [propext, Quot.sound]
'Cyc86.jouet_tv' depends on axioms: [propext, Quot.sound]
'Cyc86.types_card' depends on axioms: [propext]
'Cyc86.RO3_card' depends on axioms: [propext]
'Cyc86.RO3_essentielles' depends on axioms: [propext]
'Cyc86.s_valeurs' depends on axioms: [propext]
'Cyc86.s_un' depends on axioms: [propext]
'Cyc86.s_trois' depends on axioms: [propext]
'Cyc86.somme_s' depends on axioms: [propext]
'Cyc86.evenement' depends on axioms: [propext]
'Cyc86.lambda2_s' depends on axioms: [propext]
'Cyc86.lambda2_r' depends on axioms: [propext, Quot.sound]
```

### Cadre Lean

- **Échelle entière.** E est une liste finie, et l'uniforme ν charge chaque position. r : α → ℕ est le poids, N = |E|, R = Σ_E r et r̄ = R/N. Toutes les probabilités sont multipliées par N·R :
  - ν(F)·N·R = R et ρ(F)·N·R = N·r(F) ;
  - 2·Λ·N·R = Σ_F |R − N·r(F)| (`dist`) ;
  - E_ν[(1 − r/r̄)₊]·N·R = Σ_F (R − N·r(F)), avec la soustraction tronquée de ℕ ;
  - ε = a/b et t = a/b sont des rationnels positifs, et l'on multiplie aussi par b ou par a.
- **𝔽₂^q.** Ses éléments sont codés par les entiers < 2^q, et l'addition par le xor (`^^^`).
- **Tables de vérité à n = 3.** Une fonction est un entier < 256 dont le bit x, avec x = x₁ + 2x₂ + 4x₃, donne la valeur au point x. Le type φ ∈ {0, …, 15} a pour bit y + 2z la valeur φ(y, z). La fonction `porte` évalue une porte en parallèle sur les huit points, par `&&&`, `|||` et `^^^`. Le noyau de Lean calcule ces opérations sur les entiers en arithmétique native, d'où des décomptes en quelques secondes.

## 2. Correspondance avec la démonstration

### 2.1 Lemme 0 (identités de Λ)

| Démonstration | Lean | Hypothèses Lean | Statut |
|---|---|---|---|
| Point 1 : Λ = E_ν[(1 − r/r̄)₊] | `tv_formule` : Σ_F \|R − N·r(F)\| = 2·Σ_F (R − N·r(F))₊ | aucune | prouvé |
| Point 1 : Λ = 1 − E_ν[min(1, r/r̄)] | `tv_min` : Σ_F (R − N·r)₊ + Σ_F min(R, N·r) = N·R | aucune | prouvé |
| Point 1 : l'événement {r < r̄} réalise la distance | `test_le` : pour tout A, ν(A) ≤ ρ(A) + Λ ; `test_atteint` : égalité pour A = {N·r < R} | A décidable | prouvé |
| Point 2 : Λ ≤ ½·√Var(r)/r̄ | `cauchy_schwarz_tv` : (Σ_F \|R − N·r\|)² ≤ N·Σ_F \|R − N·r\|², par `cauchy_schwarz` sur une liste | aucune | prouvé. L'élévation au carré est équivalente, car Var(r)/r̄² = N⁻¹·Σ_F (N·r − R)²/R² |
| Point 3, gauche : ε·ν(r ≥ ε·r̄) ≤ 1 − Λ | `markov_bas` : a·R·#{a·R ≤ b·N·r} ≤ b·Σ_F min(R, N·r) | ε = a/b, a ≤ b | prouvé |
| Point 3, droite : 1 − Λ ≤ ε + ν(r ≥ ε·r̄) | `markov_haut` : b·Σ_F min(R, N·r) ≤ a·N·R + b·R·#{a·R ≤ b·N·r} | ε = a/b | prouvé |
| Transfert de la consigne : ν(A) ≤ ν(r < t·r̄) + ρ(A)/t | `transfert` : a·R·\|A\| ≤ a·R·#{b·N·r < a·R} + b·N·Σ_{F∈A} r(F) | t = a/b, A décidable | prouvé |
| Théorème 2, point 3 : Λ ne dépend que de s | `tv_echelle` : remplacer r par c·r multiplie Σ(R − N·r)₊ par c, comme N·R | aucune | prouvé, pour le seul facteur c = 2^(k−1) |
| Théorème 15 : r constante ⟹ Λ = 0 | `tv_constante` | r ≡ c sur E | prouvé |
| Point 4 : Δₙ ≤ θₙ + max_j [Λⱼ + TV(π₊ρⱼ, U_π)] | — | — | **non formalisé** : convexité de TV sur un mélange, inégalité triangulaire et contraction par π. CYC-0085 a prouvé la contraction (`projection_contracte`) |

**Généralité.** Aucune de ces identités n'exige r > 0, ni une liste E sans doublon. La positivité ne sert qu'à donner un sens à ρ (R > 0). Le transfert vaut pour tout t > 0, et l'encadrement du point 3 demande seulement ε ≤ 1 pour la minoration.

### 2.2 Théorème 15 (modèle jouet, issue (d−))

| Démonstration | Lean | Hypothèses Lean | Statut |
|---|---|---|---|
| La chaîne est réversible pour l'uniforme sur Ω | `noyau_symetrique` : `noyau q A y y'` = `noyau q A y' y` pour y, y' ∈ A, où `noyau` compte les δ ≠ 0 qui mènent de y à y' avec y' ∈ A | A : liste d'entiers | prouvé. La transition y → y′ (y′ ≠ y) vaut `noyau`/(2^q − 1), et le rejet reste sur la diagonale : la symétrie hors diagonale est l'équilibre détaillé pour l'uniforme. La stationnarité qui s'en déduit n'est pas écrite en Lean. |
| P(δ ≠ 0) = 1 et déplacements de dimension pleine | `noyau_un` : si y ≠ y′ dans 𝔽₂^q et y′ ∈ A, exactement un δ ≠ 0 mène de y à y′ | y, y′ < 2^q | prouvé |
| Chaque y a r ≡ R « circuits », et l'image de unif(Ω) par π est unif(A) | `image_omega` : #{ω ∈ A × [R] : π(ω) = g} = R·[g ∈ A] ; `jouet_lambda_nul` : Λ = 0 | A sans doublon | prouvé |
| TV(π₊ unif(Ω), U_q) = 1 − \|A\|/2^q | `jouet_tv` : Σ_g \| \|G\|·[g ∈ A] − \|A\| \| = 2·\|A\|·(\|G\| − \|A\|), pour tout univers fini G ⊇ A | univers sans doublon et exhaustif, A ⊆ G sans doublon | prouvé, pour tout univers. Le cas G = 𝔽₂^q et la borne 1 − 2^(−q/2) quand \|A\| ≤ 2^(q/2) sont de l'arithmétique non écrite |

### 2.3 Théorème 8, point 1 (Λ₂ = 96/475)

Objets définis en Lean, à n = 3 :
- `types` : les types φ qui dépendent de leurs deux entrées. `types_card` établit qu'il y en a 10.
- `coupe a b c` : l'ensemble des tables φ(ψ(a, b), c), pour φ et ψ dans `types`. Avec (a, b, c) = (x₂, x₃, x₁), (x₁, x₃, x₂) et (x₁, x₂, x₃), on obtient S₁, S₂ et S₃.
- `RO3` = S₁ ∪ S₂ ∪ S₃. La fonction s(F) compte les k tels que F ∈ S_k.

| Démonstration | Lean (`decide`) | Statut |
|---|---|---|
| \|E⁼₂\| = 114 à n = 3 (contrôle calculé du théorème 7) | `RO3_card` : \|RO₃\| = 114 | prouvé pour RO₃. L'égalité RO₃ = E⁼₂ (proposition 3) n'est pas formalisée |
| Proposition 3, point 2 : les formules de lecture unique dépendent de toutes leurs variables | `RO3_essentielles` | prouvé à N = 3 |
| s ∈ {1, 3} sur RO₃ | `s_valeurs` | prouvé pour s = nombre de coupures de tête. L'identification de ce nombre à s(F) (lemme 4, point 2, avec s(g_A)·s(g_B) = 1 quand \|A\|, \|B\| ≤ 2) n'est pas formalisée |
| 96 fonctions de s = 1 et 18 de s = 3 | `s_un`, `s_trois` | prouvé |
| Σ_{RO₃} s = 2·5^k·(2k − 1)!! = 150 pour k = 2 (preuve du théorème 8, point 2) | `somme_s` : Σ s = 150 | prouvé. Cela concorde aussi avec Σ r = 10²·3!! = 300 (théorème 7) |
| L'événement {s = 1} = {r < r̄} réalise la distance | `evenement` : N·s(F) < R ⟺ s(F) = 1 sur RO₃ | prouvé |
| Λ₂ = 96/475 pour la pondération par s | `lambda2_s` : 475·Σ_F \|R − N·s(F)\| = 2·96·N·R | prouvé |
| Même valeur pour r = 2^(k−1)·s = 2s | `lambda2_r`, déduit de `lambda2_s` par `tv_formule` et `tv_echelle` | prouvé. L'identité r = 2s (théorème 2) n'est pas formalisée |
| Var ln r = (ln 3)²·48/361 | — | non formalisé (logarithmes réels). La partie rationnelle, la variance d'une Bernoulli(18/114 = 3/19), est de l'arithmétique |
| Λ₂(n) ne dépend pas de n ≥ 3 | — | non formalisé : chaque bloc RO_V a même taille et même Σ s (preuve du théorème 8, point 2) |

**Ce que ce calcul garantit.** Le comptage 96/18 et la valeur 96/475 sont justes pour l'objet combinatoire « nombre de coupures de tête des formules de lecture unique sur trois variables ». Le lien avec r(F), le nombre de classes de circuits minimaux, repose sur la proposition 3, le lemme 4 et le théorème 2. Ils sont démontrés sur papier et contrôlés par l'expérience (`experience.py`, force brute à k ≤ 3), mais pas en Lean.

## 3. La lacune et l'effort estimé

Les efforts sont des ordres de grandeur pour un formaliseur qui connaît Lean 4, sans Mathlib, puisque la recette interdit de télécharger des paquets. Ce ne sont pas des mesures.

| Pièce manquante | Ce qu'il faut écrire | Effort sans Mathlib |
|---|---|---|
| Modèle de circuits de B₂ et sa sémantique | Les portes, les fils, l'ordre topologique et l'évaluation, sur des tables de vérité codées en entiers, comme ici. C'est la même pièce que pour CYC-0084 et CYC-0085 (point 4 de leur théorème). | 400 à 700 lignes, deux à quatre journées, à mutualiser |
| Classes de circuits et r(F) | L'équivalence par renumérotation et par échange des fils avec transposition du type, puis le comptage des classes. Un comptage fiable passe par le lemme 1, point 4 (une classe est un ensemble de triplets). | 500 à 900 lignes, trois à cinq journées |
| Lemme 1 (rigidité) | Cinq réductions de circuit, chacune avec une preuve de correction et d'absence de cycle. | 600 à 1 200 lignes, quatre à six journées |
| Théorème 2 (polarités, r = 2^(k−1)·s) | L'action σ_U, sa liberté par le lemme 1, la normalisation. | 300 à 600 lignes, deux journées |
| Tranche de lecture unique (proposition 3, lemmes 4 à 6, théorème 7) | Le décompte des places d'entrée, les coupures de tête, le graphe G_F, la factorisation la plus fine, l'exclusivité ET/OU, la récurrence sur les arbres et T_b = (2b − 3)!!. | 1 500 à 3 000 lignes, deux à quatre semaines |
| E⁼₂ = RO₃ à n = 3, par calcul | Énumérer les 16·25·16·36 programmes de deux portes et prouver que la clôture coïncide avec RO₃ pour les fonctions à trois variables essentielles. `decide` pourrait passer avec le codage en entiers, mais il faut prouver que l'énumération couvre tous les programmes. | 150 à 300 lignes, une journée, au risque de dépasser le temps du noyau |
| Théorème 8, point 2 (borne en (2k)^(2k)(k+1)/(n − k)) | Les binomiaux, le comptage des programmes hors tranche, l'inégalité triangulaire sur les mélanges. | 400 à 800 lignes, trois journées, après la tranche |
| Proposition 10 (déplacement exact) | L'affinité de la sortie en la valeur d'une porte, et l'identité F ⊕ F_{v,θ} = ∂ᵥF·(αZ ⊕ β′Y ⊕ c_θ). C'est court une fois la sémantique écrite. | 200 à 400 lignes, une à deux journées |
| Lemme 17 et théorème 18 (test de densité) | L'inversion de Möbius restreinte aux parties de taille au plus 3 est combinatoire (200 à 400 lignes). Hoeffding demande des réels et l'exponentielle. | Hoeffding est hors de portée raisonnable sans Mathlib : deux semaines au moins. Avec Mathlib, quelques jours. |
| Lemme 0, point 4, et proposition 16 | La convexité de TV et la contraction (déjà au cycle 85). L'identité de Fourier est un calcul de covariance sur une loi stationnaire. | 200 à 400 lignes, une à deux journées |

**Total.** Formaliser le théorème 8 en entier, à partir du modèle de circuits, demande de quatre à huit semaines sans Mathlib. La tranche de lecture unique en prend la plus grande part. Les pièces déjà compilées ici en sont la couche abstraite : il suffira de les instancier une fois r(F) défini en Lean.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **Le lemme 0 tient tel qu'écrit.** Les preuves Lean n'emploient que l'égalité des masses, Σ_F N·r(F) = N·R (`masse_egale`), et des inégalités point par point. L'hypothèse r > 0 de la consigne n'est pas nécessaire.
2. **Le transfert demandé par la direction ne figure pas sous cette forme dans la démonstration.** ν(A) ≤ ν(r < t·r̄) + ρ(A)/t est une inégalité de Markov voisine du point 3. Elle est prouvée (`transfert`) et pourra servir si un cycle doit passer d'un événement rare sous ρ à un événement rare sous ν.
3. **Le modèle jouet dit un peu plus que le théorème 15.** `jouet_tv` vaut pour tout univers fini, et `noyau_symetrique` n'utilise que l'involution δ ↦ y ⊕ δ, sans hypothèse sur A. L'architecture « propositions symétriques, rejet par l'état d'arrivée » suffit donc à la réversibilité. C'est la même structure que la proposition 13.
4. **Recoupement de Σ s.** Le calcul `somme_s` = 150 confirme, pour k = 2, la valeur Σ_{RO_{k+1}} s = 2·5^k·(2k − 1)!! employée dans la preuve du théorème 8, point 2. Il confirme aussi Σ r = 300 au théorème 7.
5. **La valeur 96/475 ne dépend pas du facteur 2^(k−1).** `lambda2_r` le vérifie pour k = 2, et `tv_echelle` en toute généralité. C'est le point 3 du théorème 2.

## 5. Condition de réexamen

Rouvrir la formalisation, et figer d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :

- un cycle vise le niveau 4 en s'appuyant sur le théorème 8 (Λₖ(n) → Λ_RO(k + 1) > 0) ou sur la proposition 13 ;
- le modèle de circuits est formalisé pour CYC-0084 ou CYC-0085. Il permettrait alors d'écrire r(F), puis le théorème 2 et l'égalité RO₃ = E⁼₂ ;
- la critique ou l'audit modifie le lemme 0, le théorème 15 ou la valeur de Λ₂. [Concentration.lean](Concentration.lean) reste valable tant que Λ est la distance entre l'uniforme sur une liste et la pondération par un poids entier.
