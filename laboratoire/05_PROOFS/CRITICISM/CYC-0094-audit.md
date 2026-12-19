<!-- CYC-0094 · auditeur (phase 8) · 11 décembre 2026 · modèle claude-opus-5-5, contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du contradicteur, du formaliseur et de la direction · lus en entier : spec.md, carte.md, DRAFTS/CYC-0094-v2.md, CRITICISM/CYC-0094-critique.md et -reponse.md, 03_EXPLORATION/CYC-0094-confrontation.md, 06_LEAN/CYC-0094/formalisation.md, experience.md et sa sortie ; lus en partie : Repliement.lean (l. 860–1912 et définitions de base), DRAFTS/CYC-0094.md (diff avec la v2), CYC-0088-v2.md (lemme R, proposition C′, H2) ; Paper.tex relu sur les l. 61–68, 158–163, 211–214, 280–348, 725–940, 1050–1300 · non lu : notes-direction.md, preuve du lemme d'époque (l. 940–1050) · aucune opération git, aucun téléchargement, Lean d'OpenAI non recompilé -->
# CYC-0094 · Audit de la démonstration, version 2

Auditeur du cycle, 11 décembre 2026. Pièce auditée : [CYC-0094-v2](../DRAFTS/CYC-0094-v2.md), SHA-256 `a319ba8355caeed53881f0870b585f0d0c7880906228906f186d03a4489b658b`, recalculé et identique à l'annonce. Énoncé de référence : [spec.md](../../01_PROBLEM/cycle-0094/spec.md).

## Questions et réponses

**Le résultat tient-il ?** Oui, sous les hypothèses qu'il déclare. Je n'ai trouvé aucune erreur dans les preuves. Les quatre familles de recalcul (Lean, expérience, script du contradicteur, mon script) passent sans échec. Le seuil ε < 2τ/3 de la longueur chargée se retrouve exactement en rationnels, et aussi par un calcul direct avec T = ⌊τ·log₂ n⌋. Les citations du texte que j'ai relues sont exactes.

**Quel verdict pour le niveau 3 ?** Conforme avec réserves. Le théorème 0 est démontré sous (R), H1 et H2. Le théorème final est démontré sous (R), H1p, L et (E), et le titre le dit. J'ai relevé sept réserves, toutes d'écriture ou de portée. Aucune n'est bloquante et aucune n'appelle de version 3. La plus utile à corriger porte sur une phrase de (E) : la « croissance polynomiale de degré jusqu'à 1,1 en t » ne vaut que pour la part par processeur t/r, pas pour t (réserve A1).

**Que vaut le résultat ?** C'est un théorème local et conditionnel. Il dit que, si la preuve d'OpenAI est juste pour le format Y, son budget accepte aussi le format par sommes de support jusqu'à D = n^(1+ε). Il mesure la marge de cette preuve ; il ne l'étaye pas, et la v2 le dit au § 7.1. Avec τ = 10^(−7), mon calcul direct montre que la marge de la l. 1077 ne se manifeste qu'au-delà de log₂ n ≈ 10^10. Le gain est donc qualitatif, comme la v2 l'annonce.

## Pièces examinées

| Pièce | Empreinte ou état |
|---|---|
| Démonstration v2 | SHA-256 `a319ba83…b658b`, conforme à l'annonce |
| Démonstration v1 | figée ; diff des §§ 2–3 avec la v2 : seuls le verdict O1 (« condition suffisante », O au lieu de Θ) et la nuance sur c₀ changent |
| `Paper.tex` | SHA-256 `e67f1b60…41c2`, conforme à la v2 ; 1 317 lignes |
| `Repliement.lean` | SHA-256 `571f5289…f791`, identique au rapport du formaliseur |
| `experience.py` et `sorties/experience.txt` | rejoués, sortie identique (voir § 3) |
| `contradicteur/controle.py` | rejoué |
| Mon script | `laboratoire/07_EXPERIMENTS/CYC-0094/auditeur/recalcul.py` (SHA-256 `e37a6472…e1d2e1`), sortie `auditeur/sortie_recalcul.txt` (SHA-256 `b292409d…45ee4`) |

## 1. Hypothèses

| Hypothèse | Énoncée | Nécessaire | Citée par le théorème | Commentaire |
|---|---|---|---|---|
| **(R)** raccourcissement strict en caractéristique p | § 1 | oui : c'est l'hypothèse du théorème d'étirement (l. 283) | oui (théorème final et théorème 0) | — |
| **H1** lemme 3.2 vrai tel qu'énoncé | § 1 | pour le théorème 0 seulement, par C′ | oui, au théorème 0 | la v2 dit à juste titre que H1p n'en découle pas |
| **H2** F ne lit que les cases indexées par x | § 1, [lu] | pour le théorème 0 seulement | oui, au théorème 0 | relu : « slots indexed by x, other coefficient slots ignored » (l. 743), exact ; inutile au théorème final, puisque Y^Σ(a) = c sur toutes les coordonnées (lemme 4) |
| **H1p** la preuve des §§ 6–9 est juste pour Y | § 1 | oui : c'est le socle du delta de preuve ; par l'équivalence du § 7.1, tout repose sur elle | oui, et aussi dans le titre et la première réponse | permise par l'énoncé (« on la prend comme annoncée ») ; elle est explicite, ce qui lève l'objection 1 |
| **L** inventaire fermé des entrées du format et des lots | § 1, [lu], relu par le contradicteur | oui : c'est ce qui rend le delta de preuve complet | oui | relu par moi sur les l. 725–940 et 1050–1300, voir § 5 ; complet en substance, avec deux omissions d'écriture sans effet (réserve A3) |
| **(E)** mises à l'échelle linéaires en t (l. 1088, 1093–1095 et 1216, 1116–1121) | § 1, `[Inférence d'échelle]` | oui, pour B13–B15 | oui | justifiée par les l. 933–935 et 1089, que j'ai relues ; la phrase sur la croissance « de degré 1,1 en t » est fausse telle qu'écrite (réserve A1) ; B20 est marqué inférence mais n'est pas dans la liste (réserve A4) |
| Lemme B, lemme R, proposition C′ | § 1, (B) et (C′) | acquis du cycle 88 | via les lemmes 4 et le théorème 0 | relus dans `CYC-0088-v2.md` (l. 116–175 et 258–272) : la v2 les cite fidèlement (O(s·n²) ≤ M, π(hom_n([C])) = π(c)) ; B1 est aussi prouvé en Lean, sans hypothèse de degré |

**Ordre des quantificateurs.** Le théorème final fixe ε < 2τ/3, puis ρ ≤ min(ρ₀, ρ₁(ε)), puis σ′ < σ = ρ/2. J'ai relu toutes les mentions de ρ (l. 304, 755, 825–826, 836–839, 843) : ce sont des exigences « ρ assez petit », monotones, et aucune ne borne ρ par en dessous. Prendre ρ après ε est donc permis, et σ′ dépend de ε, comme l'énoncé du cycle l'autorise. La constante c₁ des polylogarithmes de la construction modifiée est indépendante de ρ. Le seul ajout est le coût d'un nom, O(n^σ) = O((log r)^(1/2)) pas, à exposant fixe. La v2 le dit dans le coût du lemme 5, mais pas en toutes lettres à B9 (note N1).

## 2. Correspondance

### 2.1 Objections de la critique

| Obj. | Classe | Annoncé par la réponse | Constaté dans la v2 |
|---|---|---|---|
| 1 | C | H1★ → H1p ∧ L au § 1 ; titre, première réponse, théorème | fait : § 1 (H1p, L avec la liste (a)–(c) en toutes lettres), titre, première réponse, en-tête du théorème du § 7, preuve de la proposition 6 qui vérifie (a), (b) et (c), bilan du § 13 |
| 2 | m | E1 reclassé, γ < 1/22, nuance sur c₁ | fait : B8 et sa dérivation, B9 (γ < 1/22, c₁ dépend de q = 2^(D_sh)), ligne 46 de l'inventaire |
| 3 | m | B20, B15 corrigés ; E2–E4 « linéaires par les l. 933–935 » | fait. La remarque reprise de la critique (« degré 1,1 en t ») est imprécise : réserve A1 |
| 4 | C | 199τ/300 « sans rechoisir ρ » retiré | fait au § 6.2 (définition de κ, B9) et au § 12. Une phrase sur la v1 reste dans l'encadré du théorème (réserve A6) |
| 5 | m | Õ(1) pas par nœud | fait (lemme 5, coût) |
| 6 | m | « condition suffisante, pas un seuil » | fait (verdict O1) |
| 7 | m | nuance sur c₀ | fait (après le lemme 3) |
| 8 | C | § 9 : fonction couverte, AC⁰[⊕], mesure de taille | fait : (a) aux 4ⁿ points, témoin C3 ; (b) correction pour D ≥ 2n ; (c) fils ou portes binaires |
| 9 | m | l. 816, 899, 1112–1114, 1218 ; seuil X₀/22 | fait (inventaire du § 6.1) |
| 10 | m | « la majoration du texte » | fait (§ 8) |
| 11 | m | Hakoniemi, Limaye et Tzameret situés, `[Inférence]` | fait (§ 9, références) |
| 12 | m | § 7.1 | fait |

Toutes les corrections annoncées sont à l'endroit indiqué.

### 2.2 Écarts de la confrontation

| Écart | Tranché ? | Où |
|---|---|---|
| 1. Borne sur ε (199τ/300 contre 2τ/3) | oui : 2τ/3 avec ρ après ε ; 199τ/300 seulement comme seuil dominé, en choisissant ρ pour la construction modifiée | §§ 6.2 (B9), 7, 12 |
| 2. Variante de B à ξ abaissé | oui : remarque non démontrée, `[Inférence]` | § 7 |
| 3. Construction de l'état initial | oui : spécialisations tronquées, Hasse et la forme de B mentionnés ; forme renforcée de C démontrée | § 2 |
| 4. Inférences restantes | oui : E2–E4 avec marges ; W + λZ déduit des affirmations du texte | §§ 1, 6.2, 13 |
| 5. Base du logarithme | oui : l. 213, relue (« We take log base two throughout ») | §§ 0, 7 |
| Écart de procédure (B a lu C-496) | consigné | § 12 |
| Trois candidats de C | traités un par un | § 6.3 |

### 2.3 Lean, énoncé par énoncé

La formalisation a été faite sur la v1. Les énoncés des lemmes P1, P2, du système (★), du théorème 0 et du lemme 4 sont textuellement les mêmes en v2 (diff), donc la correspondance se transporte.

| Énoncé de la v2 | Déclaration Lean | Correspondance |
|---|---|---|
| P1 : action de Φ_i sur u·Z_(i,0)^a Z_(i,1)^b | `lemmeP1` ; `spec_eval`, `mulZ_eval` | exacte. `phi` est la formule de la v2 ; `spec` est prouvée égale à la substitution ; la convention 0⁰ = 1 est celle de `pow_zero` |
| P1 : linéarité, commutation | `rep_phi`, `rep_lineaire`, `phi_comm` | exacte |
| (★) a une solution entière unique | `star_exists`, `star_unique` (tout anneau commutatif) | plus forte que la v2 sur l'existence et l'unicité ; la forme explicite w_m n'est prouvée en Lean que pour n ≤ 4, k ≤ 2 (`poids_explicites`). La preuve générale est celle, à la main, du pas 1 de P2 ; je l'ai recontrôlée sur ℤ pour n ≤ 40 (12 341 égalités) |
| P2 : [m_x]Q_k(P) = Σ_(supp β = S_x, \|J₀(β)\| ≤ k)[Z^β]P | `lemmeP2` | exacte, pour toute solution w de (★). `J0` marque les blocs d'exposant total ≥ 2 ; sur un monôme de support S_x, un seul exposant par bloc est non nul, et cela coïncide avec J₀(β) de la v2 |
| Forme renforcée | `lemmeP2_renforce` | exacte |
| P2, pas 4 (deg P ≤ n + k) | `degre_exc`, `lemmeP2_degre` | exacte. L'hypothèse de degré porte sur chaque terme de la liste qui représente P ; on prend la représentation réduite, donc c'est deg P ≤ n + k |
| Théorème 0, partie algébrique | `theoreme0_algebrique` | exacte pour la partie polynomiale ; P3 et l'appel à C′ ne sont pas en Lean (documenté) |
| Lemme B (B1), (B0) | `lemmeB1`, `alt_eval` | exacte, sans hypothèse de degré |
| Lemme 4 (partie polynomiale) : Σ_(k=n)^D Σ_x(hom_k P) = Σ_x(P) = c_x | `identification`, `identification_juste` | exacte. Le point a de la palette (lemme 3) n'est pas en Lean (documenté) |
| Témoins T2, f_n(Z²), W à k + 1 blocs | `temoinT2_general`, `dblAll_fonctionnel`, `Wk_juste` ; `temoins_enonce`, `temoin_Wk`, `calcul_direct_*` | justesse sur le cube pour tout n et toute table ; valeurs sur petits cas, ℤ, 𝔽₂, 𝔽₃ |
| Lemmes 1, 2, 3, 5, P3, proposition 6, budget, théorème final | — | hors de Lean, et le rapport du formaliseur le dit |

`Cube a` signifie « coordonnées dans {0, 1} », et non « idempotentes » : l'hypothèse de justesse est donc bien celle de l'énoncé. Aucune cible n'a été figée, donc le niveau 4 n'est pas en jeu.

## 3. Preuves reçues : recompilation et rejeux

| Contrôle | Commande | Résultat | Durée **mesurée** (cette machine) |
|---|---|---|---|
| Lean | `cd laboratoire/06_LEAN/CYC-0094 && ../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Repliement.lean` | code 0 ; sortie limitée aux 26 lignes `#print axioms` ; axiomes `propext`, `Classical.choice`, `Quot.sound` au plus, identiques au rapport | 8,79 s réelles (14,72 s utilisateur) |
| Interdits | `grep` de `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, puis `unsafe`, `implemented_by`, `extern`, `opaque`, `csimp`, `ofReduceBool` | aucune occurrence ; trois `decide +kernel` (l. 1808, 1812, 1816), évaluation par le noyau, sans axiome ajouté | — |
| Expérience | `python3 -I -B experience.py`, puis `diff` avec `sorties/experience.txt` | code 0 ; sortie **identique** ; 10 097 contrôles, 0 échec | 0,54 s (`perf_counter`), 0,61 s réelles |
| Contradicteur | `python3 -I -B contradicteur/controle.py` | 10 718 contrôles, 0 échec | 0,28 s réelles |
| Mon recalcul | `python3 -I -B auditeur/recalcul.py` | 16 278 contrôles, 0 échec ; sortie déterministe (deux exécutions identiques) | 0,46 à 0,48 s (`perf_counter`), 0,49 à 0,51 s réelles |

### Ce que mon script recalcule (écrit sans réutiliser le code des autres rôles)

- **A. Lemme B pour D > n.** p = 2, 3, 5 ; (n, D) = (2,3), (2,4), (3,4), (3,6), (3,8), (4,6), (4,8). P = f_n + un élément de l'idéal du cube de degré ≤ D, avec des termes adverses de support S_x à exposants ≥ 2. Les contrôles portent sur la justesse sur tout le cube, les sommes de support égales à c_x et le lemme 4 (somme sur les composantes de degré n à D). (B0) est contrôlé sur des polynômes quelconques. Tout est juste. La lecture de degré n est fausse sur 3 à 26 cases par configuration, donc le contrôle n'est pas vide.
- **B. Théorème 0.** (★) sur ℤ pour n ≤ 40. Q_k est calculé par substitutions à 0 et 1, sans la formule de P2. Cases justes en p = 2, 3, 5 pour (n, k) ∈ {(2,1), (3,1), (3,2), (4,1), (4,2), (4,3)}. Le témoin à k + 1 blocs est lu c₀ − 1 par Q_k, puis relu juste par Q_(k+1). Pour f_n(Z²) : motif nul, Q_n juste et Q_(n−1) nul, en p = 2 et 3. La majoration de P3 est contrôlée pour n < 30. L'inégalité finale log₂ O(s′n²) < n^σ, calculée en logarithmes, tient au-delà de log₂ n = 33, 85 et 329 pour trois jeux (σ, σ′, c).
- **C. Budget.** Les résultats sont détaillés au § 4.

## 4. Seuil de la longueur chargée et marges des postes

**Seuil B9 (l. 1074–1078).** Premier terme : 2^(−T)·r·n^(1+ε+κ), avec 2^T ≥ n^τ/2 (l. 213, 834). Il est comparé à γ·X₀ = γ·r·n^(1−τ/3). En exposant, la condition est 1 + ε + κ − τ < 1 − τ/3, soit ε < 2τ/3 − κ. En rationnels exacts, pour τ ∈ {10^(−7), 10^(−3), 10^(−2)}, on trouve **2τ/3** pour κ → 0 (ρ pris après ε) et **199τ/300** pour κ = ξ/100. Les deux valeurs sont celles de la v2.

**Contrôle direct, sans exposant asymptotique.** Avec n = 2^L, T = ⌊τL⌋, τ = 10^(−7), κ = 0, le script calcule log₂(premier terme/(X₀/22)) :

| L = log₂ n | 10^9 | 10^10 | 10^11 | 10^12 |
|---|---|---|---|---|
| ε = 2τ/3 − τ/100 | +3,46 | −5,54 | −95,5 | −996 |
| ε = 2τ/3 + τ/100 | +5,46 | +14,5 | +104 | +1 000 |

Sous le seuil, le rapport devient négatif et diverge ; au-dessus, il diverge positivement. La dichotomie est bien au seuil annoncé. Pour τ = 10^(−7), la garantie ne joue qu'au-delà de log₂ n ≈ 10^10, ce qui confirme le caractère qualitatif du gain (§ 7.1 de la v2).

**Ce que la l. 1077 exige.** La charge par paire est (11/12)(1 + 2γ)X₀/R < X₀/R, ce qui équivaut à γ < 1/22. Le calcul est exact, et la frontière γ = 1/22 tombe juste. C'est conforme à la v2 (B9, ligne 46).

**Récurrence d'époque normalisée.** On itère Φ_(j+1) = K₀(Φ_j/2 + cV), on divise par K₀^T, et l'on obtient 2^(−T)Φ₀ plus un reste ≤ cV. Contrôlé pour K₀ ∈ {2, 3, 8, 64} et T ≤ 40. Le second terme est donc bien O(V₀), comme à la l. 1077.

**Autres postes** (τ = 10^(−7), κ → 0 ; R, C_*^T et 2^T ≤ n^(10^(−7)), l. 836) :

| Poste | Seuil ε* recalculé | Seuil de la v2 | Accord |
|---|---|---|---|
| B10 second terme O(V₀) = r·n^(0,8+ε) | 0,2 − τ/3 | 0,2 − τ/3 − κ | oui |
| B13 reconstruction, prudent | 0,13 | 0,13 | oui |
| B13 reconstruction, fin (R·T·V₀·C_*^T) | 0,1499998 | 0,149 | oui (la v2 arrondit par défaut) |
| B14 profils au grand livre | 0,08 | 0,08 | oui |
| B15 étiquetage (R^128·n^0,003·V₀) | 0,1469872 | 0,147 | oui |
| B20 appels, partie en D (V₀·n^0,001) | 0,149 | 0,149 | oui ; le terme O(X₀) de la même ligne ne tient pas sous r·n^0,95 (réserve A2) |
| B21 terme Õ(X₀) | condition κ < ξ/2, indépendante de ε | idem | oui |
| B2 degré de la ligne | log₂(R(2D − 1)) = O(log n) ≤ n^ρ | marge exponentielle | oui |
| B1 palette | n^σ′ + O(log n) < n^σ | tout σ′ < σ | oui |

**Valeurs explicites.** 2τ/3 ≤ 6,67·10^(−8), et n^ε > 2 seulement pour log₂ n > 1,5·10^7 : c'est conforme. Pour la cible D = 2n, la borne (premier terme)/X₀ ≤ 4n^(−2τ/3) est contrôlée. Pour le contrefactuel au logarithme naturel, on trouve 0,3565τ avec κ = ξ/100 et 0,3598τ avec ρ pris après ε (réserve A5).

## 5. Citations du texte et rapprochement de L

### 5.1 Lignes citées pour les postes

| Lignes | Ce que dit le texte (relu) | Usage dans la v2 | Exacte ? |
|---|---|---|---|
| 754–755 | lots de coût Õ(rn) ; « we hide fixed polylogs in rn; ρ is very small » | B3, convention Õ | oui |
| 830 | « generous polynomial slack except in the total width of exterior links » | § 8 : « la seule inégalité serrée » | citation exacte. Le texte nomme la largeur des liens extérieurs ; B9 est le terme o(RX₀) qui s'y ajoute (l. 1079–1083, 1172). L'identification est juste, mais elle est une lecture, pas une phrase du texte |
| 831–832 | K₀ ≥ 2, C_* ≥ 2 fixes | valeur explicite d'ε | oui |
| 834 | T = ⌊τ log n⌋, R = K₀^T, ξ = τ/3, X₀ = r·n^(1−ξ) | § 0 | oui |
| 836–839 | R, C_*^T, 2^T ≤ n^(10^(−7)) ; puis ρ petit ; polylogs dans O(n^(ξ/100)) ; « fixed powers of logs in our algorithms are independent of ρ » | κ, B9, choix de ρ | oui |
| 856 | « total degree r(2n − 1) » | B22, rembourrage | oui |
| 857 | RAM ordinaire Õ(rn) | lemme 5 | oui |
| 858–864 | une analyse par case, validation des feuilles, agrégation par compteurs, « One parse costs Õ(n) » (l. 864) | lemme 5 | oui |
| 865–868 | liens vifs dans le même temps ; recollement | lemme 5, B25 | oui |
| 870 | B = ⌊n^(.2)⌋, t = Õ(rn^(.8)), « same at all teams » | M3, B4 | oui |
| 1057 | ℓ minimal avec 2^(q(ℓ−1)) ≥ t | B7 | oui |
| 1058–1066 | codage de Gray ; routes polylogarithmiques ; polylog seaux par site | B8 | oui |
| 1068–1069 | Õ(1) descripteurs par site, charge Õ(n^(.2)) | B6 | oui |
| 1072 | V₀ = Õ(rn^(.8)), W + λZ = Õ(rn) | B7, B8 | oui |
| 1074–1078 | T époques, normalisation par équipe, O(2^(−T))Õ(rn) + O(V₀) = o(X₀) | B9, B10 | oui |
| 1088 | reconstruction publique O(rn^(.82)) ticks, nombre nu | B13, E2 | oui ; la justification (l. 1089–1091 : O(RT) applications, borne par site, polylogs) se lit comme linéaire en le nombre de sites, d'où E2 |
| 1216 | ⌈rn^(.90)⌉ bits par paire physique, « suffices by the reconstruction bounds and Rrn^(.2) literal volume » | B14, E3 | oui |
| 1271 | O(rn^(.95)) + Õ(X₀) ticks, « increasing the first exponent a little, say to .96, if needed » | B21 | oui |
| 1292 | « The symbolic row has degree Rr ≤ L/(2n) » | B2, M6 | oui |

J'ai aussi relu, sans écart : l. 213 (base 2), 283, 290–299, 304–308, 310–326, 339–341, 742–747, 783–787, 795–804, 816, 845, 897–899, 911–915, 928–929, 933–935, 1079–1083, 1087, 1089, 1105, 1112–1114, 1121, 1165–1174, 1178, 1189–1196, 1201–1202, 1218, 1225–1228, 1238–1251, 1259–1269, 1276–1292.

### 5.2 Rapprochement de L avec les l. 725–1295

J'ai cherché une ligne où le format ou le coût d'une requête entre sans être dans la liste L, ni dans les rubriques « côté vif », « polylogarithmes », « largeurs indépendantes de D » et « lemme d'époque ». Voici ce que j'ai trouvé :

- **l. 742–747** (coordonnée primée, « put the same coordinate of Y(X) at every processor »). Le format y entre par définition. La v2 traite ce point à l'étape M1 et à la ligne 27 de l'inventaire, mais pas dans l'énoncé de L, dont les points (a) à (c) ne le nomment pas (réserve A3).
- **l. 1064–1069** (« costs polylog factors », descripteurs Õ(1), charge Õ(n^(.2))). t y entre de façon polylogarithmique, ce qui est absorbé dans κ. La ligne n'est nommée ni dans L ni dans la rubrique « polylogarithmes », qui cite les l. 816 et 899 (réserve A3).
- **l. 874, 1201–1202, 1244–1246** (entrées d'exposants, vecteurs proposés au grand livre, données des appels). Ce sont des compteurs de O(log(rD)) bits, au nombre de h = poly(M) ≪ r. Les postes B17 et B18 les couvrent.
- **l. 1237–1240** (travail interne Õ(X₀)). D n'y entre que par la largeur entre cellules, donc par B9. Le poste B21 le couvre.
- **l. 1251** (validateurs de seaux du lot, O(n^15) par seau). Un seau couvre B = n^(0,2) pas de mots de O(log(nr)) bits, quel que soit D. La ligne ne dépend pas de D.

Aucune de ces lignes ne fait mordre une contrainte sous D = 2n. Je confirme donc la conclusion du contradicteur : **L est complète en substance**, et la seule contrainte serrée reste B9. Comme lui, je n'ai pas relu la preuve du lemme d'époque (l. 940–1050) ; son énoncé ne lit pas les boîtes (l. 884), et je l'admets.

## 6. Réserves

Aucune n'est bloquante. Aucune ne change le théorème ni le seuil.

- **A1 (portée de (E), à corriger dans le texte).** Le § 1, (E), et la critique (obj. 3) écrivent qu'« une croissance polynomiale de degré jusqu'à environ 1,1 en t » laisserait les postes intacts. C'est faux tel qu'écrit. Comme t ≥ r = 2^(n^ρ), une croissance en t^(1+δ) dépasse r·n^(0,95) dès que δ·n^ρ > 0,95·log₂ n, même à ε = 0 (contrôle du script). Le chiffre 1,1 vient de 0,90/0,82 ; il vaut pour une croissance en la part par processeur t/r = n^(0,8+ε). (E) demande donc vraiment une croissance quasi linéaire en t, à un facteur n^(o(1)) près. C'est ce que justifient les l. 933–935 et 1089. La marge n^(0,08) ne rend pas (E) « presque superflue ». Il faut récrire la phrase : « linéaire en t, à un facteur n^(o(1)) près ; une croissance polynomiale de la part par processeur t/r jusqu'au degré 1,1 resterait admissible ».
- **A2 (B20, écriture).** La ligne B20 range le terme O(X₀) des bits entre cellules sous la contrainte « ≤ r·n^(0,95) ». Or 1 − ξ > 0,95. Ce terme relève du Õ(X₀) de la l. 1271 (poste B21). Le seuil 0,149 ne concerne que la partie V₀·n^(0,001).
- **A3 (L, écriture).** L'énoncé de L ne nomme pas les l. 742–747, où le format entre par définition et que traite l'étape M1, ni les l. 1064–1069, polylogarithmiques en t. Ces deux omissions sont sans effet.
- **A4 ((E) et B20).** B20 est marqué `[Inférence d'échelle]` au § 13, mais n'est pas dans la liste des trois grandeurs de (E). Il faut l'y ajouter, ou le reclasser en « déduit » : il se déduit de la l. 1087 (O(n^(0,001)) descripteurs par cellule) et de B7 (au plus V₀ cellules).
- **A5 (contrefactuel).** Le « ε < 0,3565τ » des §§ 7 et 11 correspond à la lecture κ = ξ/100, retirée. Avec ρ pris après ε, on obtient ε < (ln 2 − 1/3)τ ≈ 0,3598τ. C'est sans effet, puisque le contrefactuel n'est pas retenu.
- **A6 (rédaction).** L'encadré du théorème final contient une phrase sur la lecture retirée de la v1 (199τ/300). Elle a sa place hors de l'énoncé.
- **A7 (étiquettes obsolètes).** `sorties/experience.txt` porte encore « démontré sous H1★ », et `experience.md` comme `formalisation.md` renvoient à la v1 et à H1★. La v2 dit à juste titre que l'expérience est inchangée. Les étiquettes sont seulement à mettre à jour lors d'une prochaine passe.

**Notes sans réserve.**
- **N1.** L'indépendance de c₁ par rapport à ρ, pour la construction modifiée, est justifiée dans le coût du lemme 5 (noms de O(n^σ) = O((log r)^(1/2)) pas). Elle gagnerait à être rappelée à B9.
- **N2.** Le verdict O1 dit « e = O(n^σ/log n), un peu mieux que o(n^σ/log n) ». Le contenu exact est e ≤ c·n^σ/log₂(3n) pour tout c < 1. L'écriture « O » est lâche, mais la phrase qui suit (« ce n'est pas un seuil ») lève l'ambiguïté.

## 7. Verdict

**Conforme avec réserves pour le niveau 3.** Les réserves sont A1 à A7, toutes d'écriture ou de portée, et aucune ne demande de nouvelle version auditée.

Ce que le niveau 3 couvre :
- **démontré sans hypothèse sur le texte** : les lemmes P1, P2, P3, 1, 2, 3, 4 et 5, et la variante rembourrée (P1, P2, la partie polynomiale du lemme 4 et le lemme B sont aussi prouvés en Lean, pour tout n, tout k et tout D) ;
- **démontré sous (R), H1 et H2** : le théorème 0, qui confirme l'état initial pour e ≤ c·n^σ/log₂(3n), c < 1, en toute caractéristique, 2 comprise ;
- **démontré sous (R), H1p, L et (E)** : la proposition 6 et le théorème final, soit D(n) = n^(1+ε) pour tout ε < 2τ/3, avec ρ pris après ε. La cible D = 2n et la cible haute sont atteintes. L est relue par deux intervenants distincts, le contradicteur et moi.

Ce qu'il ne couvre pas : la validité de la preuve d'OpenAI (H1p), qui est hors périmètre et porte tout le poids (§ 7.1) ; le comportement au-delà de n^(1+2τ/3), où la preuve cesse de s'appliquer sans qu'il y ait de témoin ; et la variante à ξ abaissé. Le résultat porte sur un sous-problème : un modèle à degré formel borné, sous condition. Il ne change pas l'obstacle du tableau du projet au-delà de ce modèle.

## 8. Coût mesuré et budget

- **Mesuré par moi** : recompilation Lean en 8,79 s réelles ; expérience en 0,54 s ; script du contradicteur en 0,28 s ; mon recalcul en 0,47 s environ. Ces durées sont celles des contrôles sur de petits cas.
- **Budget, non mesuré** : les coûts Õ(rD) du lot, t_b = Õ(rD·n^(−0,2)) et les postes B1–B25 sont des bornes asymptotiques du texte et de la v2, en ticks d'une RAM abstraite. Aucun programme ne les exécute. Mes contrôles du § 4 portent sur leurs exposants et, pour B9, sur la valeur exacte du premier terme avec T = ⌊τ·log₂ n⌋, calculée en logarithmes.

## 9. Ce que je n'ai pas vérifié

- La preuve du lemme d'époque (l. 940–1050) et le reste des §§ 4–5 du texte, hors du chemin à constantes dans F_p.
- La RAM compilée du lemme 5 : K4 et mes contrôles vérifient l'identité de comptage, pas la compilation.
- L'antériorité de la classe booléenne du § 9 (⊕ d'arité non bornée, peu de niveaux de ∧), que la v2 laisse ouverte.
- La page arXiv de Hakoniemi, Limaye et Tzameret, lue par le seul contradicteur.

## Ce que le carnet savait déjà

Je n'ai lancé aucune requête par les mots ou par le sens : mon rôle est de rapprocher les pièces du cycle, pas de faire une synthèse. Les acquis mobilisés sont ceux que la v2 cite et que j'ai relus à la source : le lemme B, le lemme R, la proposition C′ et H2 dans `laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md` (l. 116–175, 247–272). Leur citation dans la v2 est fidèle.

## Références

| Clé | Œuvre | Usage ici | Lecture |
|---|---|---|---|
| OpenAI 2026 | OpenAI, *VP and VNP are different*, manuscrit TeX du 23 novembre 2026, dépôt openai/math, révision 3344da59, copie locale `Paper.tex` | citations des postes, rapprochement de L | [lu] l. 61–68, 158–163, 211–214, 280–348, 725–940, 1050–1300 |
| Hrubeš 2016 | P. Hrubeš, *On hardness of multilinearization, and VNP completeness in characteristics two*, ACM ToCT 9(1) | cité par la v2 (§§ 7.1, 8) | non lu |
| Hakoniemi 2024 | T. Hakoniemi, N. Limaye, I. Tzameret, *Functional Lower Bounds in Algebraic Proofs: Symmetry, Lifting, and Barriers*, arXiv:2412.20114 | cité par la v2 (§ 9) | non lu |

Pièces : `laboratoire/07_EXPERIMENTS/CYC-0094/auditeur/recalcul.py` et `auditeur/sortie_recalcul.txt`.
