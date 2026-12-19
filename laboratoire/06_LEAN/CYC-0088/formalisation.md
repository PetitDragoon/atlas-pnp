<!-- CYC-0088 · formaliseur (phase 7) · 2026-12-07 · claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du contradicteur et de la direction · lus : spec.md, démonstration 05_PROOFS/DRAFTS/CYC-0088.md (en entier), modèle de forme 06_LEAN/CYC-0086/formalisation.md et Concentration.lean (début) · non lus : explorations, confrontation, critique, notes-direction.md, memoire/evaluation/, dossier Médias · aucune opération git, rien écrit dans memoire/, aucun téléchargement, Lean d'OpenAI non recompilé -->

# CYC-0088 · Formalisation des lemmes A et B, du seuil et des témoins de l'étape d'identification

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Les lemmes algébriques de la démonstration, sur **tout anneau commutatif**. Lemme A en entier : (A1) et (A2) pour tout polynôme homogène, (A3) le seuil, (A4) et (A5) dans les deux sens. Lemme B en entier, B1 à B4, pour toute fonction multilinéaire f et tout support S. Il a aussi vérifié le point 1 du corollaire (case juste si et seulement si δ = 0), la forme générale du témoin T2 et la justesse sur le cube de T1 et C0, pour tout n et toute table. Enfin, il a calculé les quatre témoins T1, C0, T2 et T3 à n = 2 et n = 3, sur ℤ et sur 𝔽₂. Le fichier [Motif.lean](Motif.lean) compile avec le code 0, sans `sorry`, `axiom` ni `native_decide`.

**Qu'est-ce qui n'est pas vérifié ?** Tout ce qui touche aux circuits et à la preuve d'OpenAI. Il n'y a ni modèle de circuits, ni tailles (s + 1, s + 2, s + n + 2, s + n + 1), ni homogénéisation. La table des étapes, les propositions M et C′, les réparations et l'échelle restent hors de Lean. L'équivalence « nul sur le cube ⇔ appartient à I » n'est formalisée que dans un sens : un multiple d'un générateur s'annule sur le cube. Le lemme B prend directement l'hypothèse sous la forme de l'énoncé du cycle, l'égalité des valeurs sur {0,1}^N.

**Quels axiomes ?** `propext`, `Classical.choice` et `Quot.sound` pour le théorème principal `Cyc88.principal` et les lemmes généraux. `Classical.choice` vient de la tactique `grind` et des disjonctions de cas sur des propositions. Les calculs par `decide` n'emploient que `propext`, plus `Quot.sound` quand ils passent par 𝔽₂. C'est le sous-ensemble admis.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Lean multilinéarisation idéal cube"` rend une seule fiche : le blocage du 6 décembre, « lire une séparation algébrique sur les bits », qui énonce le constat 1 sans le formaliser.
- `mots_sens.py -k 6`, question « Existe-t-il une formalisation Lean de polynômes, de l'idéal du cube ou de la multilinéarisation ? ». Elle rend la fiche du dépôt khanukov/p-np2 et les veilles OpenAI 127, 379, 159, 329 et 301. Aucune ne fournit de représentation réutilisable des polynômes en Lean sans Mathlib.
- Une recherche par mots dans `laboratoire/06_LEAN/` (« multilin », « cube », « idéal ») rend CYC-0069 (cube de paramètres réels) et CYC-0082 (cube booléen, sans polynômes). Rien n'est repris. Du cycle 86, je reprends le style : préambule `Init`, sommes sur des listes, `decide` pour les calculs finis.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Motif.lean](Motif.lean), 1 063 lignes, SHA-256 `606a1c135124f676b7ed5f89ef8f37cc8aee6c0191a701a191ffc2a166773b3e` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613e), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, le même qu'aux cycles 83 à 86 |
| Bibliothèques | aucune importation, préambule `Init` seul ; la classe `Lean.Grind.CommRing` et la tactique `grind` font partie du cœur de Lean 4.24 |
| Commande | depuis `laboratoire/06_LEAN/CYC-0088/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Motif.lean` |
| Résultat | code de sortie 0 sur trois compilations. La sortie ne contient que les lignes de `#print axioms`. |
| Durée mesurée | temps réel (`/usr/bin/time -p`) : 6,49 s à froid, puis 4,01 s et 3,74 s |
| Interdits | ni `sorry`, ni `admit`, ni `native_decide`, ni `axiom` (contrôle par `grep`, aucune occurrence) ; aucune option `set_option` |
| Contrôle officiel | `labo.py controler-lean CYC-0088 Opus-formaliseur-cyc88 <binaire> laboratoire/06_LEAN/CYC-0088/Motif.lean Cyc88.principal` : « Preuve contrôlée par Lean et reçu enregistré. » Aucune cible n'était figée : le reçu n'a pas de correspondance de cible. Le cycle vise le niveau 3. |

### Axiomes imprimés

```text
'Cyc88.principal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeA2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.seuil' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeA_hom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeA5' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeA5_hom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeB1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeB2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.degre_hors_ml' depends on axioms: [propext, Quot.sound]
'Cyc88.lemmeB3_deg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.lemmeB4' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.corollaire_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.sqVar_fonctionnel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.temoinT2_general' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.case_fausse' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc88.witnesses_Z_n2' depends on axioms: [propext]
'Cyc88.witnesses_Z_n3' depends on axioms: [propext]
'Cyc88.witnesses_F2' depends on axioms: [propext, Quot.sound]
'Cyc88.T3_hors_motif' depends on axioms: [propext]
'Cyc88.tables_non_nulles' depends on axioms: [propext, Quot.sound]
```

### Cadre Lean : ce que la représentation capture

- **Anneau.** On prend tout type `R` muni de `Lean.Grind.CommRing`, donc tout anneau commutatif. Cela couvre K de toute caractéristique, ℤ, 𝔽₂ et 𝔽₃. Les calculs finis se font sur ℤ et sur 𝔽₂ = `Fin 2`.
- **Monômes.** Un monôme est une liste d'exposants `List Nat`, de longueur N pour N variables. La variable Z_(i,b) occupe la position 2(i − 1) + b ; Z_(1,0) est donc la position 0. `addE` additionne les exposants, `degM` donne le degré, `unitE N k` est Z_k.
- **Polynômes.** Un polynôme est une somme formelle `List (Mono × R)`, non normalisée : un monôme peut y figurer plusieurs fois, ou avec le coefficient 0.
  - `coef P e` est la somme des coefficients des termes d'exposant e, c'est-à-dire le vrai coefficient [e]P.
  - `evalP P a` est la valeur au point a.
  - Les énoncés portent sur `coef` et `evalP`, et ne dépendent donc pas de l'écriture choisie.
  - `hom d P` garde les termes de degré d. `coef_hom` établit [e]hom_d(P) = [e]P si deg e = d, et 0 sinon : c'est la composante homogène.
  - `mulP` est le produit, `scaleP` le produit par un scalaire, `++` la somme.
- **Idéal du cube.** `gen N k` est le générateur Z_k² − Z_k, et `genProd N ks` le produit Π_{k ∈ ks} (Z_k² − Z_k). `InIdealPow N m G` dit que G est une somme de termes c·(−1)^m·Π_{j ≤ m} (Z_(k_j)² − Z_(k_j))·q, avec q un monôme. Ce sont les éléments de I^m, écrits monôme multiplicateur par monôme multiplicateur.
- **Hypothèse fonctionnelle.** « P ≡ f modulo I » est pris sous la forme de l'énoncé du cycle : `evalP P a = evalP f a` pour tout a de longueur N à coordonnées dans {0, 1} (`Cube a`).
- **Circuits.** Ils ne sont pas modélisés. [C] est un polynôme quelconque. Remplacer la porte d'entrée Z_k par la porte Z_k·Z_k agit sur [C] en doublant l'exposant de Z_k : c'est `sqVar k`. Les tailles ne sont pas formalisées.
- **Motif.** `Sx x` est le support S_x de la case x ∈ {0,1}ⁿ, `mlE S` le monôme multilinéaire de support S, et `fPoly n c` = Σ_x c_x m_x. `supp e` est le support d'un monôme, `suppSum P S` la somme de B1 et `defect P S` le défaut δ_S(P).

## 2. Correspondance avec la démonstration

### 2.1 Lemme A

| Démonstration | Lean | Ce que dit le théorème | Statut |
|---|---|---|---|
| (A2), monôme : g = (−1)^m Π_j (Z_(k_j)² − Z_(k_j))·Q a pour composante de degré n le monôme Z^α | `lemmeA_hom`, `lemmeA_coef`, `lemmeA_degGe` | Pour toute liste ks d'indices < N et tout monôme q, avec α = Z_(k_1)⋯Z_(k_m)·q : hom_(deg α)(elemA) = [(α, 1)] au niveau des listes ; [e]hom_(deg α)(elemA) = 1 si e = α, 0 sinon ; tous les termes sont de degré ≥ deg α | prouvé. Le cœur est `hom_genProd` : hom_m(Π_j (Z_(k_j)² − Z_(k_j))) = (−1)^m Z_(k_1)⋯Z_(k_m), par récurrence sur m |
| « On choisit m indices dans le support de α, avec multiplicité » | `peel`, `decomposition` | Tout monôme de degré ≥ m s'écrit Z_(k_1)⋯Z_(k_m)·q | prouvé |
| (A1) et (A2) pour tout H homogène de degré n, par linéarité | `lemmeA2` | Pour m ≤ n et H homogène de degré n à N variables : il existe G avec `InIdealPow N m G`, tous les termes de G de degré ≥ n, et [e]hom_n(G) = [e]H pour tout e | prouvé. Le cas m = 0 est admis par l'énoncé Lean, où il est trivial |
| G ∈ I^m s'annule sur le cube | `InIdealPow.nul_sur_cube`, `evalP_elemA`, `evalP_gen` | Pour m ≥ 1 et tout point du cube de longueur N, G(a) = 0 | prouvé |
| (A3) seuil : I^(n+1) ⊆ 𝔪^(n+1) | `seuil`, `degGe_mulP`, `degGe_append`, `coef_of_degGe` | Pour tout produit de m générateurs par un polynôme Q quelconque, et tout e de degré < m, [e] = 0. La propriété passe aux sommes par `degGe_append` | prouvé. Avec m = n + 1 : aucun monôme de degré ≤ n |
| (A4) : −(Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) a pour composante de degré n le monôme m_(0…0) | `lemmeA_hom` avec ks = [k] (clause 4 de `principal`) ; instance concrète dans `witnesses_*` (T2) | Composante de degré deg(Z_k·q) réduite au monôme Z_k·q | prouvé en général. Le cas k = Z_(1,0), q = Z_(2,0)⋯Z_(n,0) est calculé à n = 2, 3 |
| (A5), sens direct : un élément de I de degré ≤ n ne touche aucune case multilinéaire de degré n | `lemmeA5` | Si g s'annule sur le cube et si tous ses termes sont de degré ≤ \|S\|, alors [m_S]g = 0 | prouvé, pour tout support S, comme cas f = 0 de B3 |
| (A5), sens réciproque : (Z² − Z)·m″ est de degré n et a pour composante de degré n le monôme Z²·m″ | `lemmeA5_hom`, `lemmeA5_degLe` | hom_(deg q + 2)((Z_k² − Z_k)·q) = [(Z_k²·q, 1)], et tous les termes sont de degré ≤ deg q + 2 | prouvé |
| « Coût : un circuit de taille ≤ n + 2 par monôme » | — | — | **non formalisé** (pas de circuits) |

### 2.2 Lemme B

Hypothèses Lean communes : P et f sont à N variables (`WF N`), f est multilinéaire (`Multilin f` : exposants ≤ 1), P et f coïncident sur le cube, S est une liste de N booléens. **P n'a aucune hypothèse de degré.**

| Démonstration | Lean | Ce que dit le théorème | Statut |
|---|---|---|---|
| (B1) Σ_{supp m = S_x} [m]P = c_x | `lemmeB1` | `suppSum P S = coef f (mlE S)` pour **tout** support S et toute f multilinéaire | prouvé. La preuve Lean ne passe pas par ML et l'unicité du représentant multilinéaire, mais par (B4) appliqué à P et à f : la somme alternée ne lit que des valeurs sur le cube (`alt_cube`), et elle extrait la somme de support S de tout polynôme (`alt_eval`). Les deux preuves sont valides, et celle-ci évite le lemme d'unicité |
| (B2) [m_x]P = c_x − δ_x(P) | `lemmeB2`, `suppSum_split` | `coef P (mlE S) = coef f (mlE S) - defect P S` | prouvé |
| (B2) δ_x ne porte que sur des monômes de degré ≥ n + 1 | `degre_hors_ml` | Si supp e = S et e ≠ m_S, alors deg e ≥ \|S\| + 1 | prouvé |
| (B3) deg P ≤ n, ou δ = 0, entraîne π(hom_n P) = π(c) | `lemmeB3`, `lemmeB3_deg`, `defect_nul` | Si δ_S(P) = 0, ou si tous les termes de P sont de degré ≤ \|S\|, alors [m_S]P = [m_S]f | prouvé |
| (B4) Σ_T (−1)^(n−\|T\|) P(e_(x,T)) = c_x | `lemmeB4`, `alt_eval`, `alt_mono` | `alt S (evalP P) = coef f (mlE S)`, où `alt` met à 0 les variables hors de S et parcourt {0,1} sur S avec le signe (−1)^(\|S\|−\|T\|) | prouvé. `alt_eval` vaut pour **tout** polynôme, sans hypothèse fonctionnelle : la somme alternée sur la face de S est la somme des coefficients de support S |

### 2.3 Corollaire du seuil

| Démonstration | Lean | Statut |
|---|---|---|
| Point 1 : cases justes ⇔ δ([C]) = 0 | `corollaire_iff`, case par case | prouvé |
| Point 2 : justes dès que deg [C] ≤ n ; hom_n([C]) diffère de f_n seulement par des monômes non multilinéaires | `lemmeB3_deg` pour les cases ; `lemmeA5` appliqué à q = [C] − f_n pour la seconde phrase | prouvé pour les cases. La seconde phrase est la combinaison de `lemmeA5` (sens direct) et de `coef_hom`, sans énoncé Lean séparé |
| Point 3 : T2 est fonctionnel, de degré formel n + 1, et sa case (0…0) vaut c_(0…0) − 1 | `temoinT2_general`, `case_fausse` ; degré calculé dans `T3_hors_motif` à n = 3 | prouvé en général pour la justesse et la case : C + (Z_k² − Z_k)·q coïncide avec C sur le cube, et [Z_k q] baisse de 1. Le degré formel n + 1 n'est vérifié qu'à n = 3 avec [C] = f_3. Voir l'écart 1 |

### 2.4 Témoins (calcul décidable)

Les tables d'essai sont cZ(x) = 1 + (entier codé par x), sur ℤ, de 1 à 8, toutes non nulles, et cF2 ≡ 1 sur 𝔽₂ (impair). « Juste » signifie : égalité des valeurs avec f_n sur les 2^(2n) points du cube. « Motif » donne la valeur de chacune des 2ⁿ cases.

| Témoin | Polynôme Lean | Justesse sur le cube | Cases du motif calculées | Théorèmes |
|---|---|---|---|---|
| T1 (une porte) | `T1 n c` = `sqVar 0 (fPoly n c)` (Z_(1,0) → Z_(1,0)²) | prouvée pour tout n, toute table, tout anneau (`sqVar_fonctionnel`) ; recalculée à n = 2, 3 | c_x si x₁ = 1, 0 si x₁ = 0 | `witnesses_Z_n2`, `witnesses_Z_n3`, `witnesses_F2` |
| C0 (deux portes) | `C0 n c` = `sqVar 1 (sqVar 0 (fPoly n c))` | idem | toutes nulles | idem |
| T2 | `T2 n c` = f_n + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) | prouvée en général (`temoinT2_general`) ; recalculée | c_(0…0) − 1 en (0…0), c_x ailleurs ; sur 𝔽₂ : 0 au lieu de 1 | idem |
| T3 (contre-témoin) | `T3 n c` = f_n + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n−1,0) | recalculée à n = 2, 3 | toutes justes | idem, plus `T3_hors_motif` : à n = 3, le monôme Z_(1,0)²·Z_(2,0) (degré 3 = n) a le coefficient 1 dans T3 et 0 dans f_3. T3 est de degré ≤ 3 ; T2 est de degré ≤ 4 et atteint 4 |

`tables_non_nulles` contrôle que les cases annoncées « 0 » ou « c − 1 » diffèrent bien de c_x (motif ≠ c pour T1, C0 et T2 sur ℤ, pour T1 et T2 sur 𝔽₂). Le théorème `principal` reprend les clauses générales et les huit contrôles à n = 3 sur ℤ.

## 3. Ce qui reste hors de la formalisation

- **Circuits et tailles.** Ce sont s + 1 (T1), s + 2 (C0), s + n + 2 (T2), s + n + 1 (T3) et « ≤ n + 2 par monôme » au lemme A. Il faudrait un modèle de circuits avec partage, du même type que celui qu'estimait le cycle 86 (400 à 700 lignes).
- **Homogénéisation** (K1, Bürgisser 2024, proposition 2.2) et toute la table R2/R3.
- **Équivalence « nul sur le cube ⇔ ∈ I ».** Seul le sens ⇐ est prouvé (`InIdealPow.nul_sur_cube`). Le lemme B n'en a pas besoin, puisqu'il prend l'hypothèse sous forme de valeurs.
- **Lemme B pour un circuit de bord**, la proposition M, la proposition C′ (sous H1 et H2), les réparations (a), (b), (c), l'échelle, le filtre d'algébrisation, la question Q4 : rien de cela n'est en Lean.
- **Exemple de la permanente** (« une petite formule produit des permanents dans les cases ») : non formalisé.
- **Témoins pour n ≥ 4** : seules les formes générales (justesse de T1, C0, T2 et case de T2) valent pour tout n. Les valeurs de toutes les cases ne sont calculées qu'à n = 2 et 3.

## 4. Écarts relevés dans la démonstration

1. **T2 et corollaire, point 3 : l'hypothèse sur C est trop faible.** La démonstration écrit « tout circuit C tel que hom_n([C]) = f_n », puis « le circuit C + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) est fonctionnel, de degré formel n + 1 » (corollaire, point 3, et témoin T2). Or hom_n([C]) = f_n ne rend pas C fonctionnel. Par exemple, [C] = f_n + 1 a la bonne composante de degré n et vaut f_n + 1 sur tout le cube. Lean prouve l'énoncé juste (`temoinT2_general`) : T2 coïncide avec C sur le cube. **T2 est donc fonctionnel si et seulement si C l'est**, par exemple si [C] = f_n, comme pour T1. De même, « de degré formel n + 1 » demande deg [C] ≤ n + 1. La conclusion du cycle n'en souffre pas : il suffit de partir du circuit naïf, avec [C] = f_n. Mais l'hypothèse est à corriger en « C fonctionnel avec hom_n([C]) = f_n », ou « [C] = f_n ».
2. **Le lemme B vaut sur tout anneau commutatif, pour toute f multilinéaire et tout support S**, et pas seulement sur un corps, pour f_n et pour les supports S_x. La démonstration dit « sur tout corps » ; Lean donne un peu plus. Le lemme A vaut aussi sur tout anneau commutatif.
3. **Preuve de B1 sans unicité du représentant multilinéaire.** La démonstration passe par ML(P) = f_n, qui demande qu'un polynôme multilinéaire nul sur le cube soit nul. Lean obtient B1 par B4, appliqué à P et à f. L'identité clé `alt_eval` vaut pour tout polynôme : la somme alternée sur la face de S donne la somme des coefficients de support S. L'ordre logique B4 ⇒ B1 est plus court, et il montre que B1 est une donnée de sorte V, comme le dit le paragraphe « Lecture » de la démonstration.
4. **(A2) : le cas m = n est atteint.** L'élément obtenu a alors le facteur Q = 1. L'énoncé Lean couvre aussi m = 0, trivial. Aucun écart sur le signe : (−1)^m·(−1)^m = 1 est vérifié (`neg_one_pow_sq`).
5. **(A5), sens réciproque.** Il demande n ≥ 2, pour écrire Z²·m″ avec deg m″ = n − 2. La démonstration ne le dit pas, mais un monôme non multilinéaire de degré n n'existe que si n ≥ 2. Rien à corriger.

Aucune erreur n'a été trouvée dans les lemmes A et B eux-mêmes, ni dans les valeurs des cases des quatre témoins.

## 5. Condition de réexamen

- Si un cycle vise le niveau 4 sur ces lemmes : figer d'abord une cible avec `labo.py figer-cible`, par exemple `Cyc88.lemmeB2` et `Cyc88.lemmeA2`, et ajouter un modèle de circuits pour les tailles des témoins.
- Si la critique ou l'audit change la définition du défaut δ, la forme de T2 ou celle de l'hypothèse fonctionnelle : rouvrir [Motif.lean](Motif.lean). Il reste valable tant que « fonctionnel » signifie « égal à f sur {0,1}^N » et que δ_S(P) est la somme des coefficients des monômes de support S autres que m_S.
