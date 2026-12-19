<!-- CYC-0094 · formaliseur (phase 7) · 2026-12-11 · claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du contradicteur et de la direction · lus : spec.md, démonstration 05_PROOFS/DRAFTS/CYC-0094.md (en entier), modèle 06_LEAN/CYC-0088/formalisation.md et Motif.lean · non lus : explorations, confrontation, critique, notes-direction.md · aucune opération git, rien écrit hors de 06_LEAN/CYC-0094/, aucun téléchargement, Lean d'OpenAI non recompilé -->

# CYC-0094 · Formalisation du pliage tronqué, du système triangulaire, de l'identification par sommes de support et des témoins

## Questions et réponses

**Qu'est-ce que Lean a vérifié en général ?** Les lemmes algébriques de la démonstration, sur **tout anneau commutatif** et pour **tous n et k**. Lean a vérifié le lemme P1 : Φ_i, défini par spécialisations, envoie un bloc pur d'exposant ≥ 1 sur sa variable à l'exposant 1, et un bloc vide ou mixte sur 0. Les Φ_i sont linéaires et commutent deux à deux. Le système (★) est résoluble, avec une solution unique sur {0, …, k}. Lean a aussi vérifié le lemme P2 en entier, avec sa forme renforcée et le cas deg P ≤ n + k, puis la partie algébrique du théorème 0 (combinée au lemme B). Il a vérifié la partie algébrique du lemme 4 pour tout D : la somme sur les degrés n à D des sommes de support égale Σ_x(P), donc c_x pour un polynôme juste sur le cube. Enfin, les trois témoins sont justes sur le cube pour tout n et toute table.

**Et sur petits cas ?** Lean a calculé les poids explicites w_m = Σ_i (−1)^i C(n − m, i) et contrôlé qu'ils résolvent (★) pour n ≤ 4 et k ≤ 2, sur ℤ, 𝔽₂ et 𝔽₃. Il a aussi calculé les témoins. Le témoin à k + 1 blocs en excès fait lire c − 1 à Q_k sur la case (0…0), pour les neuf couples (n, k) avec k < n ≤ 4 et k ≤ 2, sur ℤ, 𝔽₂ et 𝔽₃. Pour le témoin T2 en D = n + 1 et pour f_n(Z²) en D = 2n, à n = 2 et 3, sur ℤ et 𝔽₂, la composante de degré n est fausse et la somme de support est juste. Le fichier [Repliement.lean](Repliement.lean) compile avec le code 0, sans `sorry`, `axiom`, `native_decide` ni `set_option`.

**Qu'est-ce qui n'est pas vérifié ?** Lean ne vérifie rien de ce qui touche aux circuits. Il n'y a ni modèle de circuit, ni taille (lemme P3), ni homogénéisation tronquée de circuits (lemme 2), ni palette (lemme 3). Le lemme 1 sur les arbres d'analyse, le lemme 5 (algorithme par lots), la proposition 6, le budget du § 6 et le théorème final restent aussi hors de Lean. L'expression explicite des poids n'est prouvée que sur les petits cas ; en général, Lean prouve seulement l'existence et l'unicité de la solution de (★).

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "pliage spécialisations poids triangulaires"` : aucune fiche ne contient les trois mots. Les plus proches (cas nº 16, familles OpenAI 177, 249, 180…) sont hors sujet.
- `python3 -B memoire.py mots "Lean repliement sommes de support"` : une seule fiche, le cadrage C-496 (`fiches/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md`), qui pose la question du cycle sans rien formaliser.
- Dans `laboratoire/06_LEAN/`, la seule pièce réutilisable est la formalisation du cycle 88 ([Motif.lean](../CYC-0088/Motif.lean)) : lemmes A et B, représentation des polynômes sans Mathlib. Je reprends son code tel quel, sous l'espace de noms `Cyc94`, sans ses théorèmes de calcul.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Repliement.lean](Repliement.lean), 1 912 lignes, SHA-256 `571f528949d8f7af4c9c53c38322d156e4b0591ea6f68ee45208176e8d69f791`. Les lignes 1 à 800 environ reprennent le code de `CYC-0088/Motif.lean`, puis vient la partie nouvelle. |
| Noyau | Lean 4.24.0, binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'au cycle 88 |
| Bibliothèques | aucune importation, préambule `Init` seul ; `Lean.Grind.CommRing` et `grind` font partie du cœur |
| Commande | depuis `laboratoire/06_LEAN/CYC-0094/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Repliement.lean` |
| Résultat | code de sortie 0 sur trois compilations ; la sortie ne contient que les lignes de `#print axioms` |
| Durée mesurée | temps réel (`/usr/bin/time -p`) : 7,75 s, 7,96 s et 8,23 s |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `axiom`, ni `set_option` (contrôle par `grep`). Trois calculs (`calcul_direct_*`) emploient `decide +kernel` : le noyau évalue la décision seul, ce qui évite la limite de récursion de l'élaborateur, sans ajouter d'axiome (voir ci-dessous) |
| Contrôle officiel | `labo.py controler-lean CYC-0094 Opus-formaliseur-cyc94 <binaire> laboratoire/06_LEAN/CYC-0094/Repliement.lean Cyc94.principal` : « Preuve contrôlée par Lean et reçu enregistré. » (8,1 s mesurées) |

### Axiomes imprimés

```text
'Cyc94.principal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc94.lemmeP1', 'Cyc94.rep_phi', 'Cyc94.phi_comm', 'Cyc94.spec_eval', 'Cyc94.mulZ_eval',
'Cyc94.star_exists', 'Cyc94.star_unique', 'Cyc94.comptage', 'Cyc94.lemmeP2',
'Cyc94.lemmeP2_renforce', 'Cyc94.lemmeP2_degre', 'Cyc94.theoreme0_algebrique', 'Cyc94.lemmeB1',
'Cyc94.identification', 'Cyc94.identification_juste', 'Cyc94.dblAll_fonctionnel',
'Cyc94.Wk_juste', 'Cyc94.temoinT2_general' : [propext, Classical.choice, Quot.sound]
'Cyc94.poids_explicites', 'Cyc94.temoin_Wk', 'Cyc94.temoins_enonce' : [propext, Quot.sound]
'Cyc94.tables_non_nulles', 'Cyc94.calcul_direct_Z' : [propext]
'Cyc94.calcul_direct_F2', 'Cyc94.calcul_direct_F3' : [propext, Quot.sound]
```

Ce sont les trois axiomes standard du cœur, comme au cycle 88. `Classical.choice` vient de `grind` et des disjonctions de cas ; `Quot.sound` vient de 𝔽₂ et 𝔽₃ (`Fin`).

### Cadre Lean : ce que la représentation capture

- **Anneau, monômes, polynômes** : comme au cycle 88. `R` est tout anneau commutatif (`Lean.Grind.CommRing`). Un monôme est une `List Nat`, un polynôme une somme formelle `List (Mono × R)`. Les énoncés portent sur `coef` et `evalP`. La variable Z_(i,b) est à la position 2i + b, le bloc i étant compté **à partir de 0**.
- **Blocs.** `getBlk i e` donne les exposants (a, b) du bloc i. `setBlk i u v e` les remplace par (u, v), et `addBlk i u v e` leur ajoute (u, v).
- **Spécialisation.** `spec i u v P` agit terme à terme : le bloc i passe à (0, 0) et le coefficient est multiplié par u^a·v^b. `spec_eval` prouve que c'est la substitution Z_(i,0) ↦ u, Z_(i,1) ↦ v : evalP (spec i u v P) a = evalP P a′, où a′ est a avec son bloc i remplacé par (u, v). De même, `mulZ i b` est le produit par Z_(i,b) (`mulZ_eval`).
- **Pliage.** `phi i P` est la formule de la démonstration : Z_(i,0)·(P|_(1,0) − P|_(0,0)) + Z_(i,1)·(P|_(0,1) − P|_(0,0)). Φ_J = Π_(i∈J) Φ_i est `phiJ J`, avec J ⊆ {0, …, n − 1} donné par sa liste indicatrice. On l'applique dans l'ordre des indices croissants, ce qui est sans effet puisque les Φ_i commutent. `Qk n k w P` est Σ_(J ⊆ [n], |J| ≤ k) w_(|J|)·Φ_J(P).
- **Représentation d'un opérateur.** `Rep Op g` : pour toute fonctionnelle F, Σ_(t ∈ Op P) c_t·F(e_t) = Σ_(t ∈ P) c_t·F(g e_t) (0 si g e_t = none). Cette propriété contient la linéarité (`rep_lineaire`) et passe à la composition (`rep_comp`).
- **Excès.** `J0 e` marque les blocs d'exposant total ≥ 2, et `exc e` en compte le nombre. Pour un monôme de support S_x, cela coïncide avec J₀(β) de la démonstration.
- **(★).** `Star n k w` dit que Σ_(l=0)^(k−j) C(n − j, l)·w_(j+l) = 1 pour tout j ≤ k, c'est-à-dire (★) avec m = j + l. `binom` est le binomial par la règle de Pascal, et `natR` l'image d'un entier dans R.

## 2. Correspondance avec la démonstration

### 2.1 Pliage par spécialisations (lemme P1)

| Démonstration | Lean | Ce que dit le théorème | Statut |
|---|---|---|---|
| P1 : Φ_i(u·Z_(i,0)^a Z_(i,1)^b) vaut u·Z_(i,0) si a ≥ 1, b = 0 ; u·Z_(i,1) si a = 0, b ≥ 1 ; 0 sinon | `lemmeP1` | coef (Φ_i [(e, c)]) e′ vaut c si a ≥ 1, b = 0 et e′ = e avec le bloc i remplacé par (1, 0) ; c si a = 0, b ≥ 1 et e′ = e avec le bloc i remplacé par (0, 1) ; 0 dans tous les autres cas (bloc vide, bloc mixte) | prouvé, tout anneau commutatif, tout monôme |
| « Les Φ_i sont linéaires » | `rep_phi`, `rep_lineaire` | Φ_i est représenté par `foldOne i` ; coefficients additifs et homogènes | prouvé |
| « … et commutent deux à deux » | `phi_comm` | i ≠ j ⇒ [e]Φ_i(Φ_j P) = [e]Φ_j(Φ_i P) pour tout e | prouvé |
| Φ_i n'emploie que des substitutions à 0 et 1 | `spec_eval`, `mulZ_eval` | `spec` est la substitution, `mulZ` le produit par la variable | prouvé |

### 2.2 Système triangulaire et pliage tronqué (lemme P2, théorème 0)

| Démonstration | Lean | Ce que dit le théorème | Statut |
|---|---|---|---|
| (★) est triangulaire de diagonale 1, donc a une solution unique | `star_exists`, `star_unique` | sur tout anneau commutatif, pour tous n et k, (★) a une solution, et deux solutions coïncident sur {0, …, k} | prouvé en général, par remontée de j = k à j = 0 |
| w_m = Σ_(i=0)^(k−m) (−1)^i C(n − m, i) | `wExp`, `poids_explicites`, `star_wExp` | `wExp n k` résout (★) | **petits cas seulement** : n ∈ {1, 2, 3, 4}, k ∈ {0, 1, 2}, sur ℤ, 𝔽₂, 𝔽₃ (12 couples (n, k), 24 équations par anneau). L'identité binomiale du pas 1 n'est pas formalisée en général |
| Pas 2 : Φ_J(Z^β) = m_x si et seulement si supp β = S_x et J ⊇ J₀(β) ; pas 3 : comptage par C(n − j₀, m − j₀) | `comptage` | pour tout β à 2n variables et toute fonction g : Σ_(J ⊆ [n]) g(\|J\|)·[Φ_J(Z^β) = m_x] = Σ_l C(n − a, l)·g(a + l) si supp β = S_x (avec a = \|J₀(β)\|), et 0 sinon | prouvé, par récurrence sur les blocs, avec la règle de Pascal (`pascal_sum`). C'est le cœur combinatoire |
| P2 : [m_x]Q_k(P) = Σ_(supp β = S_x, \|J₀(β)\| ≤ k) [Z^β]P | `lemmeP2` | égalité exacte, pour tout P à 2n variables, toute case x, toute solution w de (★) | prouvé en général |
| Forme renforcée : si tout monôme de support S_x a au plus k blocs en excès, alors [m_x]Q_k(P) = Σ_x(P), quel que soit le degré | `lemmeP2_renforce` | idem | prouvé |
| Pas 4 : un monôme de support S_x a un degré ≥ n + \|J₀(β)\| ; deg P ≤ n + k suffit | `degre_exc`, `lemmeP2_degre` | idem | prouvé |
| Théorème 0, partie algébrique : [m_x]hom_n(Q_k(P)) = c_x pour P juste sur le cube, deg P ≤ n + k | `theoreme0_algebrique` | pour toute cible multilinéaire f : [m_x]hom_n(Q_k P) = [m_x]f | prouvé (P2 + `coef_hom` + lemme B) |
| Les monômes mixtes n'atteignent jamais une case | contenu dans `comptage` (mauvais bloc ⇒ contribution nulle) | — | prouvé |
| Lemme P3 (taille 2(k + 1)(3n)^k(s + 3k + 2)), conclusion du théorème 0 par C′ | — | — | **non formalisé** (pas de circuits, C′ est sous H1 et H2) |

### 2.3 Lemme B étendu et identification (lemme 4)

| Démonstration | Lean | Ce que dit le théorème | Statut |
|---|---|---|---|
| (B1) pour P juste sur le cube, Σ_S(P) = [m_S]f | `lemmeB1` (repris du cycle 88) | aucune hypothèse de degré sur P | prouvé, **vaut pour tout D** |
| (B0) la somme alternée sur la face de S donne Σ_S(P) pour tout P | `alt_eval` (repris) | idem | prouvé |
| Lemme 4 : Y^Σ_x(a) = Σ_(k=n)^D Σ_(supp β = S_x, \|β\| = k)[Z^β]hom_k([C]) = Σ_x([C]) = c_x | `identification`, `identification_juste` | si tous les termes de P sont de degré ≤ D : Σ_(l=0)^(D−n) Σ_(S_x)(hom_(n+l) P) = Σ_x(P) ; avec la justesse sur le cube, = [m_x]f | prouvé pour tout n, tout D, tout anneau. Seule la partie polynomiale est en Lean : le point a de la palette (lemme 3) ne l'est pas |

**Ce qui change pour D > n** (point 3 de la mission). Le lemme B1 n'a jamais eu d'hypothèse de degré, ni dans la démonstration du cycle 88 ni dans Lean : il vaut tel quel pour deg P ≤ D, quel que soit D. Ce qui casse au-delà de n, c'est son corollaire B3, la lecture de la case [m_x]P = c_x − δ_x(P). Le défaut δ_x n'est nul que si aucun monôme de support S_x n'a de degré > n, ce qui est garanti en degré ≤ n (`defect_nul`). En D = n + 1, T2 a un défaut 1 ; en D = 2n, f_n(Z²) a un défaut c_x (§ 2.4). La démonstration du cycle 94 contourne B3 de deux façons : le pliage Q_k pour un excès ≤ k (P2), et la lecture de toutes les sommes de support sur les degrés n à D (lemme 4). Les deux sont prouvées ici.

### 2.4 Témoins (justesse en général, valeurs par calcul décidable)

Tables d'essai : cZ(x) = 1 + (entier codé par x) sur ℤ ; cF2 ≡ 1 sur 𝔽₂ ; cF3(x) ∈ {1, 2} sur 𝔽₃ (`Fin 3`). Aucune case n'est nulle (`tables_non_nulles`, à n = 4), donc une case annoncée « 0 » ou « c − 1 » est bien fausse (`case_fausse`, repris).

| Témoin | Justesse sur le cube | Degré | Valeurs calculées | Théorèmes |
|---|---|---|---|---|
| T2 = f_n + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) (D = n + 1) | prouvée pour tout n ≥ 1, toute table, tout anneau (`temoinT2_general`) | ≤ n + 1, atteint | composante de degré n : c_(0…0) − 1 en (0…0), c_x ailleurs (**fausse**) ; sommes de support : c_x partout (**justes**) ; Q₁ : c_x (juste) ; Q₀ : c − 1 en (0…0) | `temoins_enonce`, n = 2, 3, sur ℤ et 𝔽₂ |
| f_n(Z²) (D = 2n) | prouvée pour tout n, toute table, tout anneau (`dblAll_fonctionnel`) | = 2n pour tous les termes | composante de degré n : 0 partout (**fausse**) ; sommes de support : c_x (**justes**) ; Q_n : c_x ; Q_(n−1) : 0 partout | idem |
| W = f_n + Π_(i≤k+1)(Z_(i,0)² − Z_(i,0))·Π_(i>k+1) Z_(i,0) (k + 1 blocs en excès) | prouvée pour tout k < n, toute table, tout anneau (`Wk_juste`) | ≤ n + k + 1, atteint | Q_k : c_(0…0) − 1 en (0…0), c_x ailleurs (**échoue**) ; Q_(k+1) : c_x ; sommes de support : c_x | `temoin_Wk`, (n, k) ∈ {(1,0), (2,0), (2,1), (3,0), (3,1), (3,2), (4,0), (4,1), (4,2)}, sur ℤ, 𝔽₂, 𝔽₃ |

Les valeurs de Q_k ci-dessus sont lues par le membre droit de P2 (`pliage`), relié à coef (Q_k …) par `lecture_Qk`. Pour contrôler l'opérateur lui-même, `calcul_direct_Z`, `calcul_direct_F2` et `calcul_direct_F3` évaluent Q_k directement avec les spécialisations, sans passer par P2. Ils couvrent Q₁ et Q₀ sur T2 à n = 2, Q₂ et Q₁ sur f_2(Z²), et Q₁ sur W à n = 3, k = 1 : mêmes valeurs, sur les trois anneaux.

## 3. Ce qui reste hors de la formalisation (lacunes)

- **Circuits et tailles** : le lemme P3 (taille de Q_k(P)), le passage de [C] au circuit et la conclusion du théorème 0 par la proposition C′ (sous (R), H1, H2). Il faudrait un modèle de circuits avec partage, déjà estimé à 400 à 700 lignes au cycle 86.
- **Format Y^Σ** : l'homogénéisation tronquée d'un circuit (lemme 2), la couverture par la palette et le point a (lemme 3), le développement en arbres d'analyse (lemme 1), la variante rembourrée.
- **Rejeu et budget** : le lemme 5 (RAM par lots, coût Õ(rD)), la proposition 6 sous H1★ et (E), la comptabilité B1 à B25, les inférences d'échelle E1 à E4, la contrainte limitante B9 et le théorème final en D = n^(1+ε). Rien de cela n'est un énoncé algébrique fini ; tout dépend du texte d'OpenAI, qui n'est pas en Lean ici.
- **Poids explicites en général** : l'identité Σ_l C(n − j, l)·Σ_i (−1)^i C(n − j − l, i) = 1 n'est vérifiée que pour n ≤ 4 et k ≤ 2. L'énoncé général (existence et unicité) suffit pour P2 et le théorème 0.
- **Égalité des formes de C et de B** (Σ_(|E|≤k) Π_(i∈E)(Φ_i − Id)) : non formalisée.
- **Coefficient de f_n** : les énoncés généraux portent sur [m_x]f pour toute f multilinéaire ; l'égalité [m_x]f_n = c_x n'est pas énoncée à part, et les calculs comparent directement à la table.

## 4. Écarts relevés dans la démonstration

1. **Aucune erreur trouvée** dans P1, P2, le comptage par C(n − j₀, m − j₀), la forme renforcée, le pas 4, la partie algébrique du théorème 0 et du lemme 4, ni dans les valeurs annoncées pour les témoins (K2, K5 de l'expérience).
2. **P2 et (★) valent sur tout anneau commutatif**, et pas seulement sur ℤ puis modulo p. L'existence d'une solution, par remontée, n'emploie que la diagonale 1. La solution entière explicite se réduit modulo p, ce qui est cohérent avec la démonstration.
3. **La justesse de T2 dépend de celle de C.** Le cycle 88 avait relevé ce point ; ici T2 est construit sur [C] = f_n, et il est juste. La démonstration du cycle 94 écrit bien « C₀ + … » avec C₀ juste : rien à corriger.
4. **Lemme 4 quand D < n.** La somme sur k = n, …, D est vide, et Σ_x(P) = 0 parce qu'aucun monôme de support S_x n'est de degré < n. L'égalité reste vraie. Ce cas n'intervient pas dans la démonstration.
5. **Ordre de composition dans Φ_J.** Lean applique les Φ_i par indices croissants. La démonstration écrit un produit sans ordre, ce qui est licite par `phi_comm`.

## 5. Condition de réexamen

- Si la critique ou l'audit change la définition de Φ_i, de Q_k, de (★) ou de J₀, il faut rouvrir [Repliement.lean](Repliement.lean). Le fichier reste valable tant que Φ_i est la formule par spécialisations du lemme P1, que Q_k somme sur les parties de taille ≤ k avec le poids w_(|J|), et que J₀ marque les blocs d'exposant ≥ 2.
- Si un cycle vise le niveau 4 sur ces lemmes, il faut d'abord figer une cible avec `labo.py figer-cible`, par exemple `Cyc94.lemmeP2` et `Cyc94.identification_juste`, et ajouter un modèle de circuits pour P3.
