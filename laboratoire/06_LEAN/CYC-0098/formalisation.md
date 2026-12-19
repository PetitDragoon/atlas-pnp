<!-- CYC-0098, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 16 décembre 2026, contexte neuf, rôle distinct des explorateurs, du rédacteur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0098/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0098.md, en entier), modèle 06_LEAN/CYC-0096 (formalisation.md, Degre.lean : cadre et certificats), en-tête de 06_LEAN/CYC-0097/formalisation.md, recette 06_LEAN/README.md, RECETTE.txt, noyaux.json, code de `controler-lean` dans labo.py, données 07_EXPERIMENTS/CYC-0098/A/sorties/B_p{2,3}_n{2,3,4}.json, B/sorties/I{3,4}_ch_F{2,3}_D{4,6}.cert.json, A/verif_cert.py et B/verifier.py (format des fichiers). Non lus : notes de la direction, confrontation, critique, rapports des explorateurs, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation. Appels à labo.py : statut, controler-lean, lire. -->

# Formalisation du cycle CYC-0098 : certificats de chute, Cayley–Hamilton, retenue de Lucas et témoin multilinéaire

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Quatre fichiers autonomes, sans Mathlib, tous compilés sans erreur :
- [Chute.lean](Chute.lean) : les certificats calculés du théorème 2.2 (retenue de Lucas), pris dans les fichiers de l'explorateur A. Ce sont des certificats de l'énoncé, de degré exactement 4 sur 𝔽₂ pour n = 2 (13 termes), 6 sur 𝔽₃ pour n = 3 (119 termes) et 6 sur 𝔽₃ pour n = 4 (521 termes). C'est la pièce contrôlée par `labo.py controler-lean`.
- [CayleyHamilton.lean](CayleyHamilton.lean) : l'identité du théorème 2.3 dans ℤ[X, Y, s], pour n = 2 et n = 3 et pour toutes les entrées (a, b). Elle s'écrit n s^{n−1} W_{a,b} − (n + 1) s^n δ_{a,b} = Σ G^{a,b}_{i,j} (Z_{i,j} − s δ_{i,j}), avec des multiplicateurs explicites. S'y ajoutent les deux certificats « p | n » de l'explorateur B, sur 𝔽₂ (n = 2) et sur 𝔽₃ (n = 3).
- [Lucas.lean](Lucas.lean) : le cœur arithmétique de la retenue de Lucas. Si N = m·p^T + c, avec T ≥ 1, 1 ≤ m ≤ p − 1 et 1 ≤ c < p^T, alors C(N, c) ≡ 1 et C(N − s, c) ≡ 0 (mod p) pour 1 ≤ s ≤ c. **Sur une plage finie seulement** : p ∈ {2, 3, 5, 7} et N ≤ 127.
- [Temoin.lean](Temoin.lean) : le témoin multilinéaire du théorème 1.2 pour n = 2, sur ℤ, donc sur ℚ. Aucune famille g_{i,j} ∈ ℤ[x, y] de degré ≤ 3 ne donne Σ g_{i,j} f_{i,j} égal à une constante non nulle. C'est D_ℚ(2) ≥ 6 sous forme entière.

**Les résultats du cycle sont-ils donc démontrés formellement ?** Non. Lean contrôle des cas finis : trois majorants de la table, deux instances du théorème 2.3, une plage finie du cœur arithmétique du théorème 2.2, un minorant sur ℚ. Le théorème 2.2 et le théorème 2.3 en général, la frontière (corollaire 2.6), les bornes à p fixé (§ 3) et les minorants sur 𝔽_p restent hors de Lean. Le § 3 en donne la liste.

**Quels axiomes ?** Les théorèmes principaux emploient au plus les trois axiomes admis (`propext`, `Classical.choice`, `Quot.sound`). Les deux identités de Cayley–Hamilton emploient `propext` et `Quot.sound`. Les contrôles finis par `decide`, `lucas_controle_127` et `temoin_n2_eq0` à `temoin_n2_eq8`, n'emploient aucun axiome. Le reçu de `labo.py controler-lean` porte sur `Cyc98.chute_F3_n4_degre6`.

## Ce que le carnet savait déjà

- **Par les mots, dans `laboratoire/06_LEAN/`** : `grep -rliE "Lucas|choose|binom|Cayley|Hamilton|témoin dual|temoin dual"` sur les `.lean` et les `.md`. Réponses :
  - CYC-0094 (`Repliement.lean`) définit `binom` par la règle de Pascal, comme ici `choose`, mais ne traite ni Lucas ni la réduction modulo p ;
  - CYC-0089 (`Potentiel.lean`) contient un lemme sur le binôme central, sans rapport ;
  - les autres réponses (`Classical.choose`, `chooseBit`) sont des homonymes.

  Aucune formalisation antérieure du théorème de Lucas, de Cayley–Hamilton ou d'un témoin dual.
- **Le cadre du cycle 96** (`06_LEAN/CYC-0096/Degre.lean`) : polynômes formels en listes de termes, structure `Certificat`, contrôle par `decide`. Je l'ai repris tel quel pour les définitions. Le contrôle a été remplacé, car celui du cycle 96 est quadratique en le nombre de termes : sur le certificat de 521 termes, il dépassait dix minutes sans aboutir.
- **Par les mots, dans le carnet.** `memoire.py mots "Lean Lucas binomial"` rend la seule famille 242, sans rapport. `memoire.py mots "Lean certificat Nullstellensatz témoin"` rend quatre fiches : le degré de décomposition tensorielle (cycle 96), le blocage « une borne qui tombe quand le système monte d'un cran », les Mycielski généralisés et le cadrage T2 (b). Aucune ne contient de formalisation réutilisable ici.
- **Par le sens** : `mots_sens.py -k 10` (index du 16 décembre, 9 h 41), sur « vérifier formellement en Lean un certificat du Nullstellensatz ou un témoin dual, coefficients binomiaux modulo p ».
  - Il rend la fiche du cycle 96, le degré SOS des principes du rang, le concept « Contrôler un témoin ou une preuve », le relevé pequalnp A-167, le blocage déjà cité, les familles OpenAI 326, 242 et 348, la méthode polynomiale et la séparation des copies du degré.
  - J'ai parcouru les deux hits de veille les plus proches (A-167, famille 348) : ils portent sur d'autres objets.
  - Rien sur Lucas, Cayley–Hamilton ou un témoin de ce système.

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Sources (SHA-256) | les quatre fichiers ci-dessous |
| | [Chute.lean](Chute.lean), 1 174 lignes, `1352c7dbc6a9f98b56c6d7cb09272044be9518dca6c3fdf530449461f2e95b97` |
| | [CayleyHamilton.lean](CayleyHamilton.lean), 2 070 lignes, `b0df0698a8617d717f7ff6ccc6fe74090a0593e90be043191e0e4446bafce62f` |
| | [Lucas.lean](Lucas.lean), 183 lignes, `6be31588e84c1b1399ae855c1a33a42213328574ce9ee5de3cdd993081d46c02` |
| | [Temoin.lean](Temoin.lean), 804 lignes, `6affee7d3dea56ab6a3e5a9760176edc833eb740379e78c0d4a5906413168bd3` |
| Noyau | Lean (version 4.24.0, arm64-apple-darwin23.6.0, commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b, Release), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, celui que fixe `noyaux.json` |
| Bibliothèques | aucune importation : le préambule `Init` seul. Chaque fichier est autonome : la recette ne permet pas d'importer un fichier voisin, et le cadre (section « Polynômes formels », codage, équations) est donc recopié à l'identique dans Chute, CayleyHamilton et Temoin. |
| Commandes | depuis `laboratoire/06_LEAN/CYC-0098/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true F.lean`, pour F = Chute, CayleyHamilton, Lucas, Temoin |
| Résultat | code de sortie 0 pour les quatre fichiers, dans le dépôt, le 16 décembre 2026. La sortie ne contient que les lignes de `#print axioms` (31, 34, 8 et 54 lignes). Temps réel sur une machine chargée : 43 s, 80 s, 33 s et 41 s. |
| Interdits | `grep -cE "sorry\|admit\|native_decide\|decide \+kernel\|^axiom\|^import"` : 0 dans chaque fichier. |
| Options | `set_option maxRecDepth 100000` et `set_option maxHeartbeats 0` sur les déclarations qui déroulent `decide` ; `set_option linter.unusedSectionVars false` dans les sections génériques. Le noyau revérifie chaque terme. |
| Contrôle officiel | Lancé depuis la racine : `python3 -B laboratoire/labo.py controler-lean --modele-rapporte claude-opus-5-5 CYC-0098 formaliseur-cyc98 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0098/Chute.lean Cyc98.chute_F3_n4_degre6`. Réponse : « Preuve contrôlée par Lean et reçu enregistré. » (32,6 s). Le reçu (`labo.py lire CYC-0098 journal-lean`) porte la déclaration `Cyc98.chute_F3_n4_degre6`, les axiomes `Classical.choice`, `Quot.sound` et `propext`, la source `1352c7db…e62f` et le binaire `9544be23…b437`. Aucune cible n'est figée : le reçu ne contient pas de correspondance de cible. Les trois autres fichiers n'ont pas de reçu : `controler-lean` n'enregistre qu'une source par cycle, et chaque appel remplace la précédente. |

### Données transcrites

Les multiplicateurs des certificats sont des données. Un programme de travail hors dépôt les a transcrits des fichiers JSON du cycle, sans calcul : le nom `x{i}.{k}` (ou `["x", i, k]`) devient `X i k`, et `y{k}.{j}` devient `Y k j`. Les indices sont comptés depuis 0 : `X i k` est x_{i+1,k+1} de l'énoncé.

| Source | SHA-256 | Termes | Déclaration Lean |
|---|---|---|---|
| `07_EXPERIMENTS/CYC-0098/A/sorties/B_p2_n2.json` | `a5d8a6de…a166e` | 13 | `gP2n2`, `chute_F2_n2_degre4` |
| `A/sorties/B_p3_n3.json` | `a069db09…1e02e` | 119 | `gP3n3`, `chute_F3_n3_degre6` |
| `A/sorties/B_p3_n4.json` | `a6a2e3dc…99d08` | 521 | `gP3n4`, `chute_F3_n4_degre6` |
| `B/sorties/I3_ch_F2_D4.cert.json` | `f127a558…7dc113` | 13 | `gCert2`, `ch_F2_n2_degre4` |
| `B/sorties/I4_ch_F3_D6.cert.json` | `dacb6224…7725f` | 321 | `gCert3`, `ch_F3_n3_degre6` |

Les 13 termes de `B_p2_n2.json` (retenue de Lucas) et de `I3_ch_F2_D4.cert.json` (Cayley–Hamilton) sont les mêmes, à l'ordre près (comparaison faite par le programme de travail). Pour n = 2 et p = 2, les deux constructions donnent donc le même certificat.

Les multiplicateurs G^{a,b} de l'identité de Cayley–Hamilton ont été calculés par un programme de travail hors dépôt (`ch.py`, Python standard). Ce programme suit la preuve du théorème 2.3 :
- il écrit Cayley–Hamilton pour W = YX à l'aide de e_k(Z) et de Y Z^{j−1} X ;
- il substitue Z = sI + F, où les F_{i,j} sont des symboles ;
- la partie sans F vaut (−1)^{n+1}[n s^{n−1} W_{a,b} − (n + 1) s^n δ_{a,b}] : le programme le contrôle ;
- dans chaque monôme qui contient des F, il retient le premier F_{i,j} comme générateur, et récrit les autres F_{k,l} comme Z_{k,l} − s δ_{k,l}.

Le programme revérifie l'identité obtenue avant de l'écrire. Lean ne contrôle pas cette construction. Il vérifie l'identité finale, coefficient par coefficient. G^{a,b} compte 12 à 14 termes pour n = 2, et 112 à 120 termes pour n = 3.

### Contre-épreuves par mutation

Dix copies mutées, compilées hors du dépôt (`/tmp/session`), une à une, à partir des fichiers finaux. **Toutes sont rejetées** (code 1, avec une erreur `decide` à l'endroit muté).

| Mutation | Énoncé faux | Rejet |
|---|---|---|
| M1 | premier terme de g_{0,0} dans le certificat de D₃(3) : coefficient 1 au lieu de 2 | `decide` réfute `verifCert` (34 s) |
| M2 | certificat de D₃(4) annoncé en degré 5 | `decide` réfute `verifCert` et le témoin de degré (5 s) |
| M3 | certificat de D₃(3) (𝔽₃) lu sur 𝔽₂ | `decide` réfute `verifCert` et le témoin de degré (34 s) |
| M4 | dans le certificat de D₂(2), x_{1,1}y_{1,1} remplacé par x_{1,1}²y_{1,1}², degré annoncé 6 | `decide` réfute `verifCert` (31 s) |
| M5 | identité de Cayley–Hamilton avec −n s^n au lieu de −(n + 1) s^n | `decide` réfute `verifEgal`, pour n = 2 et pour n = 3 (22 s) |
| M6 | premier terme de G^{0,0} (n = 2) de signe opposé | `decide` réfute `verifEgal` pour n = 2 (81 s) |
| M7 | Lucas : s parcourt 1 à c + 1 au lieu de 1 à c | `decide` réfute `lucasTout` (1 s) |
| M8 | Lucas : c parcourt 1 à p^T au lieu de 1 à p^T − 1 | `decide` réfute `lucasTout`, et `lucas_de` ne se type plus (moins de 1 s) |
| M9 | témoin : n!·L(m) = 1 sur les monômes admissibles diagonaux, au lieu de (n − s)! | `decide` réfute `verifTemoin` pour plusieurs équations (23 s) |
| M10 | témoin annoncé jusqu'au degré 4 = 2n (équation f_{1,1}) | `decide` réfute `verifTemoin 2 3 4 0` (35 s) |

- **M4 est la mutation de principe.** Sur 𝔽₂, x_{1,1}²y_{1,1}² et x_{1,1}y_{1,1} sont la même fonction. Le bloc muté serait donc accepté par toute vérification en des points de 𝔽₂. Le contrôle formel, qui compare les monômes, le rejette.
- **M7 et M8 montrent que les bornes s ≤ c et c < p^T sont nécessaires** : sans elles, l'énoncé est faux dans la plage contrôlée. Pour M7, s = c + 1 donne C(m·p^T − 1, c), qui n'est pas divisible par p. Pour M8, c = p^T donne C((m + 1)·p^T, p^T) ≡ m + 1 (mod p), qui ne vaut pas 1.
- **M10 montre que le témoin s'arrête au degré 2n − 1.** Au degré 2n, les monômes admissibles à n termes le mettent en défaut, comme l'exige le certificat de degré 2(n + 1).

Aucune négation d'énoncé muté n'a été démontrée dans Lean. Le rejet par `decide` montre seulement que le booléen de contrôle vaut faux.

### Axiomes imprimés (déclarations principales)

```text
'Cyc98.chute_F2_n2_degre4' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.chute_F3_n3_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.chute_F3_n4_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.cayley_hamilton_2' depends on axioms: [propext, Quot.sound]
'Cyc98.cayley_hamilton_3' depends on axioms: [propext, Quot.sound]
'Cyc98.ch_F2_n2_degre4' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.ch_F3_n3_degre6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.lucas_controle_127' does not depend on any axioms
'Cyc98.retenue_lucas' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.temoin_n2_eq0' does not depend on any axioms        (de même eq1 à eq8)
'Cyc98.pas_de_combinaison' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc98.minorant_Q_n2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Les sorties complètes (127 lignes au total) sont produites par la fin de chaque fichier. Toutes appartiennent au sous-ensemble admis par la recette.
- `Classical.choice` vient de `support`, qui raisonne par l'absurde (`Classical.byContradiction`), et des tactiques `simp` et `omega`.
- Dans Lucas.lean, il vient de `ligne_getD` et de `table_choose` (`simp`, `omega`).

### Cadre Lean

- **Polynômes formels (repris du cycle 96).**
  - Un monôme est un vecteur d'exposants, `Mono = List Nat`, de longueur fixée (`nvars n N = 2nN` variables).
  - Un polynôme est une liste de termes (coefficient, monôme), non normalisée.
  - `coeff p m` est la somme des coefficients des termes de p qui portent le monôme m. `pmul` développe tous les produits de termes.
  - `Certificat nv D fs gs` est la structure du cycle 96, recopiée mot pour mot. Elle a quatre clauses : autant de multiplicateurs que d'équations ; ∀ m, coeff(Σ_J g_J f_J) m = δ_{m,1} ; tout monôme de coefficient non nul d'un produit g_J f_J est de degré ≤ D ; l'un d'eux est de degré D.
  - Aucune évaluation en un point n'intervient (mutation M4).
- **Équations** (`eqn`, `eqns`). On a f_{i,j} = Σ_{k<n} x_{i,k} y_{k,j} − δ_{i,j}, construit à partir de la définition de l'énoncé. Les variables sont numérotées ainsi : x_{i,k} ↦ i·n + k, y_{k,j} ↦ N·n + k·N + j. Les équations sont rangées selon (i, j) dans l'ordre lexicographique. Il n'y a aucun axiome booléen. La constante −1 est celle du corps.
- **Corps.** 𝔽_p est `Fin p`, dont l'addition et la multiplication sont celles du cœur de Lean, modulo p. Les coefficients entiers des fichiers y sont envoyés par `red p` (reste modulo p). Sur ℤ, c'est `Int`.
- **Le contrôle rapide** (nouveau). `verifCert` procède en trois temps.
  1. Il contrôle les longueurs, puis le degré : deg(terme de g) + 2 ≤ D, et deg(terme de f) ≤ 2.
  2. Il code chaque vecteur d'exposants par un entier en base D + 1 (`enc`), et développe Σ g f sur les codes, où le produit des monômes devient l'addition des codes.
  3. Il trie par fusion en regroupant les termes semblables, retire les coefficients nuls (`normal`) et compare le résultat à `[(1, 0)]`.

  Le théorème `certificat_de` prouve que ce booléen entraîne `Certificat`. Les lemmes en jeu sont les suivants.
  - `coeff_normal` : la fusion et le filtrage conservent tous les coefficients. Ce lemme ne demande que l'associativité, la commutativité et le neutre de l'addition. Il ne suppose pas que le tri réussit : si les termes n'étaient pas regroupés, le contrôle échouerait, sans fausse acceptation.
  - `enc_mmul` : le codage est additif.
  - `enc_inj` : il est injectif sur les vecteurs de même longueur à entrées < D + 1.
  - `le_deg` : toute entrée est au plus le degré, et les bornes de l'étape 1 garantissent donc que les entrées sont < D + 1.
  - Les monômes trop longs, ou d'entrée trop grande, ne figurent dans aucun produit : leur coefficient est nul, comme δ_{m,1}.

  Le gain est net : le certificat de 119 termes passe de 14 s (contrôle quadratique) à 5 s, et celui de 521 termes de plus de dix minutes à 38 s.
- **Égalité de deux polynômes sur ℤ** (`verifEgal`, `egal_de`). Le principe est le même : la forme normale de p − Σ g f, calculée sur les codes, doit être vide. On en tire ∀ m, coeff p m = coeff (Σ g f) m.
- **Binomiaux** (`choose`). C'est la définition par la règle de Pascal, identique au `binom` du cycle 94 et à la définition usuelle (`Nat.choose` de Mathlib). Pour calculer, `table B` empile les lignes 0 à B du triangle de Pascal, chacune obtenue à partir de la précédente. `table_choose` prouve que l'entrée (n, k) de la table vaut `choose n k` pour tout n ≤ B.
- **Prolongement linéaire d'une forme** (`Lext φ p = Σ_t c_t φ(m_t)`). `Lext_coeff` prouve qu'il ne dépend que des coefficients de p. Il se calcule sur toute liste K sans répétition qui contient les monômes de p, par Σ_{m∈K} coeff p m · φ(m). C'est ce qui permet de passer de « coeff(Σ g f) = d₀·δ » à « Lext(Σ g f) = d₀·φ(1) ».

## 2. Table des déclarations et correspondance avec la démonstration

### 2.1 Certificats de chute (Chute.lean)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `coeff_normal`, `coeff_fusion`, `coeff_trier`, `coeff_app` | la forme normale par fusion a les mêmes coefficients que la liste de départ | cadre | récurrence |
| `enc_mmul`, `enc_inj`, `enc_un`, `deg_mmul`, `length_mmul`, `le_deg` | codage additif et injectif sur les vecteurs bornés | cadre | récurrence, `omega` |
| `encP_pmul`, `encP_somme`, `coeff_enc`, `mem_somme`, `mem_pmul` | le développement sur les codes est l'image du développement formel | cadre | `simp`, récurrence |
| `certificat_de` | `verifCert` et un monôme témoin de degré D donnent `Certificat` | définition du certificat (énoncé) | assemblage |
| `chute_F2_n2_degre4` | les 13 termes de `B_p2_n2.json` forment un certificat de XY = I₃ (n = 2) sur 𝔽₂, de degré exactement 4 | th. 2.2, table § 4 (𝔽₂, n = 2) | `decide` |
| `chute_F3_n3_degre6` | les 119 termes de `B_p3_n3.json` forment un certificat de XY = I₄ (n = 3) sur 𝔽₃, de degré exactement 6 | th. 2.2, cor. 2.5, table § 4 | `decide` |
| `chute_F3_n4_degre6` | les 521 termes de `B_p3_n4.json` forment un certificat de XY = I₅ (n = 4) sur 𝔽₃, de degré exactement 6 | th. 2.2, cor. 2.5, table § 4 | `decide` |

Ces trois théorèmes prouvent **D₂(2) ≤ 4, D₃(3) ≤ 6 et D₃(4) ≤ 6**, au sens exact de l'énoncé : degré des produits g·f, multiplicateurs compris. Ils ne prouvent pas les égalités de la table, faute des minorants (§ 3.1, point 2). Les monômes témoins du degré atteint sont x_{1,1}y_{1,1}x_{2,2}y_{2,2} (n = 2) et x_{1,1}x_{2,2}x_{3,3}y_{1,1}y_{2,2}y_{3,3} (n = 3), tous deux dans g_{1,1}f_{1,1}, ainsi que x_{1,1}x_{2,3}x_{3,4}y_{1,1}y_{3,2}y_{4,3} (n = 4).

### 2.2 Cayley–Hamilton (CayleyHamilton.lean)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `coeff_negP`, `egal_de` | contrôle de l'égalité de deux polynômes de ℤ[V] par la forme normale de leur différence | cadre | récurrence, `omega` |
| `eqnH`, `eqnsH` (définitions) | les générateurs Z_{i,j} − s δ_{i,j} de I, avec Z = XY ; s est la variable de numéro 2nN | § 0.3, idéal I | — |
| `cibleCH` (définition) | n s^{n−1} W_{a,b} − (n + 1) s^n δ_{a,b}, avec W_{a,b} = Σ_{i<N} y_{a,i} x_{i,b} | th. 2.3 | — |
| `cayley_hamilton_2` | pour tous a, b < 2 et tout monôme m : coeff(cibleCH 2 3 a b) m = coeff(Σ_{i,j} G^{a,b}_{i,j}(Z_{i,j} − s δ_{i,j})) m, dans ℤ[X, Y, s] | th. 2.3, n = 2 | `decide` |
| `cayley_hamilton_3` | idem pour n = 3, a, b < 3 | th. 2.3, n = 3 | `decide` |
| `ch_F2_n2_degre4` | les 13 termes de `I3_ch_F2_D4.cert.json` forment un certificat de l'énoncé sur 𝔽₂ (n = 2), de degré exactement 4 | th. 2.3, « 2 \| 2 » | `decide` |
| `ch_F3_n3_degre6` | les 321 termes de `I4_ch_F3_D6.cert.json` forment un certificat de l'énoncé sur 𝔽₃ (n = 3), de degré exactement 6 | th. 2.3, « 3 \| 3 » | `decide` |

`cayley_hamilton_n` est l'énoncé du théorème 2.3, « n·s^{n−1}·W = (n + 1)·s^n·I_n dans R(n, n + 1) », sur ℤ et pour n = 2, 3 : une égalité de polynômes de ℤ[X, Y, s] dont le membre de droite est dans I donne la relation dans R = ℤ[X, Y, s]/I. Les deux membres et les générateurs sont construits à partir des définitions ; seuls les G^{a,b} sont des données. L'identité est homogène de degré 2n pour la graduation du texte (deg s = 2). Dans Lean, `deg` compte s pour 1. La borne D = 2n passée à `verifEgal` ne sert qu'au codage et n'est pas un énoncé.

### 2.3 Retenue de Lucas (Lucas.lean)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `choose` (définition) | C(n, k) par la règle de Pascal | — | — |
| `ligne_length`, `choose_grand`, `ligne_getD`, `lignesDe_get`, `table_choose` | la table des lignes du triangle de Pascal donne C(n, k) pour n ≤ B | outil | récurrence, `omega` |
| `lucasOK`, `lucasTout` (définitions) | contrôle booléen de « C(N, c) mod p = 1 et C(N − s, c) mod p = 0 pour 1 ≤ s ≤ c », pour tous T, m, c avec p^T ≤ B, 1 ≤ m ≤ p − 1, 1 ≤ c < p^T, N = m·p^T + c ≤ B | preuve du th. 2.2, « membre de droite modulo p » | — |
| `lucas_controle_127` | le contrôle vaut vrai pour B = 127 et p = 2, 3, 5, 7 | idem | `decide` |
| `lucas_de` | le contrôle entraîne l'énoncé, pour tout p ≥ 2 et tout B | idem | `omega`, `table_choose` |
| `retenue_lucas` | pour p ∈ {2, 3, 5, 7}, T ≥ 1, 1 ≤ m ≤ p − 1, 1 ≤ c < p^T et m·p^T + c ≤ 127 : C(m p^T + c, c) mod p = 1, et C(m p^T + c − s, c) mod p = 0 pour 1 ≤ s ≤ c | preuve du th. 2.2 (S = ∅, puis 1 ≤ \|S\| ≤ a ≤ c) | assemblage |

Couverture de la plage N ≤ 127 :
- **p = 2** : T ≤ 6, entièrement (2⁶ + 63 = 127).
- **p = 3** : T ≤ 3 entièrement ; T = 4 pour c ≤ 46.
- **p = 5** : T ≤ 2 entièrement ; T = 3 pour c ≤ 2.
- **p = 7** : T = 1 entièrement ; T = 2 pour m = 1 entièrement, et pour m = 2 avec c ≤ 29.

Toutes les valeurs de la table du § 4 et des corollaires 2.5 et 3.4 (N ≤ 21) sont dans la plage.

### 2.4 Témoin multilinéaire (Temoin.lean)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `Lw n N` (définition) | n!·L(m), à valeurs entières | th. 1.2 (le témoin) | — |
| `monos`, `monos_complet` | la liste des vecteurs d'exposants de longueur v et de degré ≤ d les contient tous | outil | récurrence |
| `Lext_app`, `Lext_coeff`, `Lext_pmul`, `Lext_somme`, `sK_*`, `ded`, `mem_ded`, `nodup_ded` | le prolongement linéaire ne dépend que des coefficients, et se calcule terme à terme | outil | récurrence, `omega` |
| `verifTemoin n N d k` (définition) | pour tout monôme μ de degré ≤ d, n!·L(μ·f_k) = 0, f_k étant la k-ième équation | th. 1.2, preuve (cas 1 et 2) | — |
| `temoin_n2_eq0` … `temoin_n2_eq8`, `temoin_n2` | le contrôle vaut vrai pour n = 2, N = 3, d = 3, et pour chacune des 9 équations (455 monômes chacune) | th. 1.2, n = 2 | `decide` |
| `temoin_n2_un` | 2!·L(1) = 2 | L(1) = 1 | `decide` |
| `pas_de_combinaison` | pour tous n, N, d : si le contrôle vaut vrai pour toutes les équations et si n!·L(1) ≠ 0, alors aucune famille g ∈ ℤ[x, y] à monômes en 2nN variables, de degré ≤ d, ne donne Σ g f = d₀ avec d₀ ≠ 0 | dualité, sens facile | `Lext_coeff`, `omega` |
| `minorant_Q_n2` | le cas n = 2, N = 3, d = 3 | th. 1.2 et cor. 1.4 pour n = 2 : D_ℚ(2) ≥ 6 | assemblage |

`Lw` est la forme n!·L du texte, écrite terme par terme.
- Pour chaque terme k, `etat` lit les exposants des x_{·,k} et des y_{k,·}. Il rend 0 si le monôme n'en contient aucun. Il rend 1 s'il contient exactement x_{a,k} et y_{k,a}, à l'exposant 1, avec le même a. Il rend 2 dans tous les autres cas.
- `Lw` vaut (n − s)! si tous les états valent 0 ou 1 (s étant le nombre de 1), et 0 sinon.
- C'est la formule du texte : un monôme admissible mais non diagonal (a_k ≠ b_k) a un produit Π δ(a_k, b_k) nul, et L y vaut 0 de toute façon.

La conclusion `minorant_Q_n2` ne dépend pas de cette identification. Le contrôle fini porte sur la fonction `Lw` telle qu'elle est écrite, et l'argument de dualité vaut pour toute fonction qui passe ce contrôle.

**Lecture de `minorant_Q_n2`.** Supposons un certificat sur ℚ de degré ≤ 5 (degré des produits g·f). Alors deg g ≤ 3, et en chassant un dénominateur commun d₀ on obtient des g entiers avec Σ g f = d₀ ≠ 0, ce que le théorème exclut. Donc D_ℚ(2) ≥ 6. Le contrôle couvre les monômes de degré 3 : il traite directement le cas d'un degré impair, sans la parité de la proposition 0.2.

## 3. La lacune

### 3.1 Ce que Lean ne contrôle pas

1. **Le théorème 2.2 en général.**
   - Lean a trois de ses certificats, développés (n = 2, 3, 4), et le cœur arithmétique sur N ≤ 127. Il n'a ni le lemme 2.1 (discriminants mixtes), ni la somme alternée sur S ⊆ A, ni l'annulation du membre de gauche, ni la proposition 0.2 qui passe de s^K = 0 à un certificat.
   - Il n'a pas non plus le théorème de Lucas pour tout N : ni Mathlib ni le cœur de Lean 4.24 ne le contiennent. L'énoncé `retenue_lucas` est faux hors de ses hypothèses (mutations M7 et M8), mais il n'est démontré que sur la plage finie.
2. **Les minorants de la table sur 𝔽_p.**
   - D₂(2) ≥ 4, D₃(3) ≥ 6 et D₃(4) ≥ 6 ne sont pas formalisés : il faudrait des témoins sur 𝔽₂ et 𝔽₃, et la monotonie du lemme 0.3.
   - Les trois théorèmes de Chute.lean ne donnent donc que les majorants.
   - Le témoin entier `Lw 2 3`, réduit modulo p ≥ 3, donnerait D_p(2) ≥ 6 pour p ∈ {3, 5, 7}, puisque 2!·L(1) = 2 ≢ 0. Ce passage n'est pas écrit : il demande de refaire le contrôle dans `Fin p`, ou d'écrire un lemme de transport.
3. **Le théorème 1.2 pour n ≥ 3, et pour N > n + 1.** Seul le cas n = 2, N = 3 est contrôlé. Pour n = 3, il faudrait 118 755 monômes de degré ≤ 5 en 24 variables, pour 16 équations. Le contrôle par énumération croît plus vite que linéairement sous `decide` : regroupées, les 9 équations de n = 2 dépassaient dix minutes ; séparées, elles prennent 41 s. n = 3 est hors de portée sans une preuve générale du témoin (cas 1 et 2 de la preuve du texte, sur les vecteurs d'exposants).
4. **Deux passages admis dans la lecture de `minorant_Q_n2`.**
   - Le passage de ℚ à ℤ (chasser les dénominateurs). Le cœur de Lean n'a pas de rationnels, et l'énoncé Lean est la forme entière.
   - L'égalité deg(g·f) = deg g + 2 dans un anneau intègre, qui relie le degré de l'énoncé au degré des multiplicateurs. L'énoncé de l'énoncé figé la donne (« max deg g, qui vaut D − 2 »), mais Lean ne la démontre pas.
5. **Le théorème 2.3 pour n quelconque**, et son corollaire « p | n ⇒ s^n = 0 ». Pour n = 2 et 3, le passage de l'identité entière (`cayley_hamilton_n`) au certificat sur 𝔽_p n'est pas écrit dans Lean : réduction modulo p, entrée (1, 1), déshomogénéisation s = 1. Il est seulement contrôlé par ses résultats, les certificats de B (`ch_F2_n2_degre4`, `ch_F3_n3_degre6`). Je n'ai pas vérifié que ces certificats sont exactement l'image de mes G^{a,b}. Le passage de ℤ à un anneau quelconque, par le morphisme ℤ → A, n'est pas écrit non plus.
6. **Le reste du texte** :
   - la proposition 0.2 (réduction homogène, D = 2e), le lemme 0.1 et le lemme 0.3 ;
   - le théorème 1.1 en général (le cycle 96 avait contrôlé son instance n = 2 sur ℤ, `Cyc96.I3_Z_degre6`, sur le même système écrit dans une autre numérotation des variables) ;
   - la proposition 1.3, les corollaires 1.4, 2.5 et 2.6 ;
   - tout le § 3 (lemme 3.1 des pigeons, théorème 3.2 par blocs, bases du § 3.4, théorème 3.3, corollaire 3.4) ;
   - les cases de la table hors des trois certificats, les propositions 5.1 à 5.3 et la question 4.

   En particulier, **D_ℚ(2) = 6 n'est pas réuni dans un seul énoncé Lean** : le minorant est ici, le majorant au cycle 96, et les deux fichiers ne numérotent pas les variables de la même façon.

### 3.2 Ce qu'il faudrait pour aller plus loin

Le cycle ne vise pas le niveau 4, et aucune cible n'est figée. Les ordres de grandeur ci-dessous sont des estimations, pas des mesures.
- **Lucas pour tout N**, sans Mathlib : 200 à 400 lignes. Il faudrait la formule de Vandermonde, qui découle de la règle de Pascal par récurrence, puis p | C(p^T, i) pour 0 < i < p^T, par i·C(M, i) = M·C(M − 1, i − 1) et le lemme d'Euclide (`Nat.Coprime.dvd_of_dvd_mul_left` est dans le cœur), et enfin C(m p^T + r, c) ≡ C(r, c) pour r, c < p^T. Les deux conclusions de `retenue_lucas` en découlent.
- **Le théorème 2.2 comme identité**, pour une taille donnée : contrôler directement l'identité de la preuve (somme alternée des d_R contre les C(N − |S|, c) s^{K−|S|} d_S) serait une identité polynomiale de grande taille. Pour n = 4, les mineurs 3 × 3 de W développés comptent déjà des milliers de termes. C'est faisable avec le contrôle de ce cycle, au prix d'un fichier par instance.
- **Le témoin de Kunisky pour tout n** : une preuve générale des cas 1 et 2 sur les vecteurs d'exposants, soit 300 à 600 lignes, puis `pas_de_combinaison` tel quel.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **Les certificats de A sont justes tels qu'écrits.** Ils compilent avec le degré annoncé, au sens exact de l'énoncé : degré des produits, sur les coefficients non nuls.
2. **Pour n = 2 et p = 2, le certificat de la retenue de Lucas et celui de Cayley–Hamilton sont identiques**, à l'ordre des termes près. La remarque 2.4 du texte (les deux bornes coïncident quand c = 1) se voit donc jusque dans les multiplicateurs, sur ce cas.
3. **Les bornes s ≤ c et c < p^T du cœur arithmétique sont nécessaires**, pas seulement suffisantes (M7, M8). Le texte emploie |S| ≤ a = min(c, n) ≤ c, ce qui reste dans la plage démontrée.
4. **Le témoin vaut jusqu'au degré 2n − 1 exactement** (M10). Il traite directement les degrés impairs. La parité de la proposition 0.2 n'est donc pas nécessaire pour D_ℚ(2) ≥ 6.
5. **L'identité de Cayley–Hamilton a des multiplicateurs courts** : au plus 14 termes pour n = 2, au plus 120 pour n = 3, de degré 2n − 2 pour la graduation du texte. La construction du texte (Cayley–Hamilton pour W, puis Z = sI + F) les donne directement, sans solveur.

## 5. Rejeu

Depuis la racine du projet :

```sh
cd laboratoire/06_LEAN/CYC-0098
for f in Chute CayleyHamilton Lucas Temoin; do
  ../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true $f.lean
done
shasum -a 256 *.lean   # 1352c7db…, b0df0698…, 6be31588…, 6affee7d…
grep -cE "sorry|admit|native_decide|decide \+kernel|^axiom|^import" *.lean   # 0 partout
```

Chaque compilation doit rendre le code 0 et n'imprimer que des lignes `#print axioms`. Le contrôle officiel (`labo.py controler-lean`, § 1) enregistre un nouveau reçu à chaque appel : il n'est à relancer que pour un nouveau contrôle. Lancées en arrière-plan sur une machine chargée, les compilations prennent plusieurs fois plus longtemps : le processus y reçoit 10 à 20 % d'un cœur.

## 6. Coût mesuré

- Session du formaliseur : environ 1 h 30 de temps réel le 16 décembre 2026, avec environ 90 appels d'outils. Une grande part de ce temps est de l'attente de compilations.
- Compilations finales dans le dépôt : 43 s (Chute), 80 s (CayleyHamilton), 33 s (Lucas), 41 s (Temoin). Contrôle officiel : 32,6 s.
- Contre-épreuves : de moins de 1 s à 81 s chacune, environ 4 min 30 au total.
- **Essais abandonnés.**
  - Le contrôle quadratique du cycle 96, appliqué au certificat de 521 termes, a tourné plus de dix minutes sans aboutir. Il a été remplacé par le codage et la fusion (§ 1, « Cadre Lean »).
  - Le contrôle du témoin en un seul `decide` (9 équations ensemble) dépassait aussi dix minutes. Il a été séparé en neuf théorèmes.
  - Une table de Lucas jusqu'à N = 127 prend environ 37 s ; je n'ai pas poussé au-delà.
- Programmes de travail, hors dépôt, dans le dossier temporaire de la session (`/tmp/session`) :
  - `gen.py`, `gen2.py`, `convB.py`, `assemble.py` : transcription des JSON et choix des monômes témoins du degré atteint ;
  - `ch.py`, `mkch.py` : construction et contrôle en Python des G^{a,b} ;
  - `mut/` : contre-épreuves.
- Aucun téléchargement, aucune installation, aucune opération git.

## 7. Bibliographie

Ce fichier ne cite aucun travail en dehors de ceux de la démonstration, et aucun sous la forme « Nom année ». Le théorème de Lucas et le témoin du théorème 1.2 sont désignés par leur rôle dans le texte, dont la table des références porte les sources. Je n'ai lu aucune de ces sources. Aucune ligne de bibliographie n'est à ajouter pour ce fichier.

## 8. Condition de réexamen

Rouvrir la formalisation, en figeant d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :
- un cycle vise le niveau 4 pour la retenue de Lucas. La première étape est alors Lucas pour tout N (§ 3.2), puis le lemme 2.1 comme identité générale ;
- la critique ou l'audit modifie un certificat de A ou de B, la définition des équations ou leur ordre. Les fichiers restent valables tant qu'ils sont inchangés : leurs empreintes sont au § 1 ;
- on veut d'autres cases de la table. Il suffit d'ajouter un bloc de données et un appel à `certificat_de`. Le coût croît à peu près comme T log T en le nombre T de termes développés. Pour les certificats de plus de 10 000 termes (D₃(5), D₃(6)), il faudra mesurer d'abord : 521 termes prennent 38 s ;
- on veut les minorants sur 𝔽_p. Il faut alors refaire `verifTemoin` dans `Fin p`, ou écrire le lemme de transport ℤ → 𝔽_p (§ 3.1, point 2).
