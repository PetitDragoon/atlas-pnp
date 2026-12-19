<!-- CYC-0091, formaliseur (phase 7). Session Claude (Opus 5.5, claude-opus-5-5), 8 décembre 2026, contexte neuf, rôle distinct des explorateurs, du rédacteur, de l'expérimentateur, du contradicteur et de l'auditeur. Pièces lues : énoncé (01_PROBLEM/cycle-0091/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0091.md, en entier), recette 06_LEAN/README.md, RECETTE.txt et noyaux.json, modèles de forme 06_LEAN/CYC-0090 (formalisation.md, Clauses.lean), 06_LEAN/CYC-0089 (Potentiel.lean, en-tête), 06_LEAN/CYC-0087 (formalisation.md, Certificat.lean, en-tête, cible.lean.txt), critères 00_GOVERNANCE/QUALITY_GATES.md. Non lus : explorations, confrontation, carte, notes de la direction, expérience de la phase 6, critique, programmes du rédacteur, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucune installation, aucune requête réseau. Seul appel à labo.py : controler-lean. -->

# Formalisation du cycle CYC-0091 : pont vers Tseitin, surface, lemme de coupe et relation de BGIP

## Questions et réponses

**Qu'est-ce que Lean a vérifié ?** Six blocs, dans un seul fichier, [Pont.lean](Pont.lean) (1 220 lignes, 67 théorèmes). (I) L'identité de face f_Q = Σ_{∂Q} σ − 2, en tout point entier. (II) Le cœur local de la substitution σ_e du théorème 6.2. Sur toute coloration propre d'une face et pour les 16 choix de sens de référence, Σ_{∂Q} σ_e ≡ c_Q (mod 2) et π_Q(σ) = 0 ; sur deux sommets, σ ∈ {0, 1}. (III) La structure de G_{k,r} pour k ≤ 3, r ≤ 3 et (k, r) = (4, 3) : faces, deux faces par arête, liens en cycles, n(2r − 1) arêtes cohérentes, Σ c_Q = n(2r − 1). (IV) Le lemme de coupe 6.3, prouvé **en général** à partir de six hypothèses sur les deux familles de chemins du dual. Ces hypothèses sont vérifiées sur les mêmes dix couples. (V) Le cœur combinatoire du théorème 6.4, prouvé en général sur les monômes signés de BGIP : bord d'une différence symétrique, additivité des charges, transitivité de la relation sous l'hypothèse de coupe, 1 ≢ −1 par connexité, classe d'un axiome. Puis son application aux dix couples. (VI) Q1-d en général sur tout anneau où a = −a force a = 0, et Q1-c sur les dix couples. Toutes les preuves finies passent par `decide`.

**Le théorème 6.4 (degré de Tseitin ≥ ⌊min(k, r)/2⌋ + 1) est-il donc démontré formellement ?** Non. Lean contrôle les deux endroits où la démonstration remplace l'expansion de BGIP. Le premier est la transitivité de la relation, qui demande le lemme 6.3. Le second est 1 ≢ −1, qui demande la connexité. Lean ne contrôle ni l'opérateur de réduction R de BGIP, ni la conclusion « pas de réfutation PC de degré d ». Le lemme 6.3 n'y est établi que pour les dix couples contrôlés, sous sa forme abstraite générale. Il en va de même du théorème 6.2 : Lean vérifie que π_Q(σ) et σ² − σ s'annulent là où il le faut. Le passage à « π_Q(σ) ∈ I₈ » est le lemme 0.4, qui reste hors de Lean, comme le décompte des degrés.

**Quels axiomes ?** Sur les 67 déclarations, 17 n'en emploient aucun, 30 emploient `propext` seul ou avec `Quot.sound`, et 20 les trois axiomes admis (`propext`, `Classical.choice`, `Quot.sound`). `Classical.choice` vient des tactiques `grind`, `omega` et `simp`. `labo.py controler-lean` a contrôlé `Cyc91.relation_transitive_petits` et enregistré son reçu.

## Ce que le carnet savait déjà

- **Par les mots, dans `laboratoire/06_LEAN/`** (`grep -rliE "tseitin|quadrangul|coloration|mycielski"` sur les `.lean` et les `.md`) : seul [CYC-0087/formalisation.md](../CYC-0087/formalisation.md) répond. Le cycle 87 a formalisé le majorant d_NS^{𝔽₂}(G_{k,r}) ≤ 3, avec le même codage des sommets (i·n + j, puis z) et les identités E1, E2 sur ℤ. Je reprends sa définition du pas montant s(u, v) = Σ_a x_{u,a}x_{v,a+1} et du point « valeurs entières des variables ». Je n'ai trouvé aucune formalisation de Tseitin, d'une surface, d'une coupe de graphe ou de la relation de BGIP.
- **Par les mots, dans le carnet** : `memoire.py mots "Lean quadrangulation Tseitin"` ne rend que la fiche du 7 décembre sur les Mycielski généralisés (cycle 87). `memoire.py mots "formalisation Lean coloration"` rend la même fiche, puis le relevé pequalnp du 6 décembre et les familles OpenAI 160, 189 et 180, sans formalisation réutilisable.
- **Par le sens** (`mots_sens.py`, index `~/.cache/second-cerveau/pnp`, k = 8). Question : « Quelle formalisation Lean vérifie une identité de substitution entre la 3-coloration et Tseitin sur le dual d'une quadrangulation ? ». Rangs : la fiche des Mycielski généralisés (section « Résultat »), la fiche du 8 décembre « deux clauses ternaires exigent quatre termes » (cycle 90), puis les familles OpenAI 052, 130, 172, 030, 157 et 087 (sections « Portée des vérifications »). Aucune ne contient une formalisation de Tseitin ou de coupe.
- **Forme reprise** des cycles 87, 89 et 90 : préambule `Init` seul, valeurs entières, faits finis par `decide`, arguments généraux sous hypothèses nommées, hypothèses vérifiées par `decide` (comme `certificat_minore` au cycle 89).

## 1. Ce qui a été compilé

| Pièce | Valeur |
|---|---|
| Source | [Pont.lean](Pont.lean), 1 220 lignes, SHA-256 `ece70825e06f9b3588d92449cb869dcc795f406fa95c674e9b2d27a2a8adaefc` |
| Noyau | Lean 4.24.0 (arm64-apple-darwin23.6.0, commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b, Release), binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, celui que fixe `noyaux.json` |
| Bibliothèques | aucune importation : le préambule `Init` seul |
| Commande | depuis `laboratoire/06_LEAN/CYC-0091/` : `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Pont.lean` |
| Résultat | code de sortie 0 sur deux compilations (copie de travail, puis dépôt), sorties identiques : 67 lignes de `#print axioms`, rien d'autre. Temps réel 66,6 s puis 61,6 s (115,8 s de temps processeur). |
| Interdits | `grep -nE "sorry\|admit\|native_decide\|decide \+kernel\|^axiom\|^import" Pont.lean` : aucune occurrence. |
| Options | dans les sections `Structure`, `Dual`, `RelationDual` et `Q1petits` seulement : `set_option maxRecDepth 100000` et `set_option maxHeartbeats 0`, pour laisser l'élaborateur dérouler `decide` sur les listes de G_{4,3}. Le noyau revérifie chaque terme. |
| Contrôle officiel | `python3 -B laboratoire/labo.py controler-lean --modele-rapporte claude-opus-5-5 CYC-0091 formaliseur-cyc91 "$PWD/.outils/lean-4.24.0-darwin_aarch64/bin/lean" laboratoire/06_LEAN/CYC-0091/Pont.lean Cyc91.relation_transitive_petits`. Réponse : « Preuve contrôlée par Lean et reçu enregistré. » (59,9 s). Aucune cible n'est figée : le reçu ne contient pas de correspondance de cible. |

### Contre-épreuves par mutation

Six énoncés faux, compilés dans des copies de travail hors du dépôt (`/tmp/session`), sont tous rejetés (code 1). Pour cinq d'entre eux, `decide` prouve que la proposition est fausse.
1. **M1** : `pi_nul` sans l'hypothèse de propreté. Rejet par `decide` (1,8 s) : π_Q(σ) ne s'annule pas sur les colorations impropres.
2. **M2** : `pi_nul` avec (−1)^{c_Q + 1} au lieu de (−1)^{c_Q}. Rejet par `decide` (0,5 s) : la charge de la face est bien c_Q.
3. **M3** : `nb_coherentes` avec n·2r au lieu de n(2r − 1). Rejet par `decide` (28,5 s).
4. **M4** : faces T_j parcourues dans l'autre sens. `faces_cycles`, `deux_faces` et `liens_cycles` restent vrais, mais `nb_coherentes` et `charge_totale` sont rejetés par `decide` (24,3 s). Le compte n(2r − 1) dépend donc bien des orientations du § 5.1.
5. **M5** : famille 𝒵 privée de H_r (r + 1 membres). `hyp_coupe` est rejeté par `decide` (0,7 s).
6. **M6** : identité de face avec la constante −1 au lieu de −2. La preuve par `omega` échoue, et l'instance au point x = 0 est rejetée par `decide`.

### Axiomes imprimés

```text
'Cyc91.phi_symetrise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.face_identite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.XX_certificat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.sigma_booleen' depends on axioms: [propext]
'Cyc91.E1_propre' depends on axioms: [propext]
'Cyc91.E2_propre' depends on axioms: [propext]
'Cyc91.deux_pas_montants' depends on axioms: [propext]
'Cyc91.parite_face' depends on axioms: [propext]
'Cyc91.pi_nul' depends on axioms: [propext]
'Cyc91.colorations_face' does not depend on any axioms
'Cyc91.comptes' does not depend on any axioms
'Cyc91.faces_cycles' does not depend on any axioms
'Cyc91.deux_faces' does not depend on any axioms
'Cyc91.liens_cycles' does not depend on any axioms
'Cyc91.nb_coherentes' does not depend on any axioms
'Cyc91.charge_totale' does not depend on any axioms
'Cyc91.sumN_zero' depends on axioms: [propext]
'Cyc91.sumN_add' depends on axioms: [propext, Quot.sound]
'Cyc91.sumN_mul' depends on axioms: [propext]
'Cyc91.sumN_le' depends on axioms: [propext, Quot.sound]
'Cyc91.sumN_comm' depends on axioms: [propext, Quot.sound]
'Cyc91.countP_sumN' depends on axioms: [propext, Quot.sound]
'Cyc91.countP_flatMap' depends on axioms: [propext]
'Cyc91.existe_nul' depends on axioms: [propext, Quot.sound]
'Cyc91.coupe_norm' does not depend on any axioms
'Cyc91.nbCoupe_norm' depends on axioms: [propext]
'Cyc91.nbCoupe_perm' depends on axioms: [propext, Quot.sound]
'Cyc91.chemin_constant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.coupe_L1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.coupe_L2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.hyp_coupe' depends on axioms: [propext, Quot.sound]
'Cyc91.couples_impairs' does not depend on any axioms
'Cyc91.hypCoupe_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.coupe_L1_petits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.coupe_L2_petits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.bord_dsym' does not depend on any axioms
'Cyc91.parite_xor' does not depend on any axioms
'Cyc91.charge_dsym' depends on axioms: [propext, Quot.sound]
'Cyc91.countP_xor_le' depends on axioms: [propext, Quot.sound]
'Cyc91.card_dsym' depends on axioms: [propext, Quot.sound]
'Cyc91.parite_faux' does not depend on any axioms
'Cyc91.rel_refl' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.rel_symm' does not depend on any axioms
'Cyc91.rel_trans' depends on axioms: [propext, Quot.sound]
'Cyc91.un_pas_moins_un' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.connexe_de_parents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.axiome_equiv' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.parents_ok' does not depend on any axioms
'Cyc91.parentsOK_spec' depends on axioms: [propext, Quot.sound]
'Cyc91.relation_transitive_petits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.un_pas_moins_un_petits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.noyau_nul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.hyp_Int' depends on axioms: [propext, Quot.sound]
'Cyc91.hyp_F3' depends on axioms: [propext]
'Cyc91.F2_echoue' depends on axioms: [propext]
'Cyc91.sumI_perm' depends on axioms: [propext, Quot.sound]
'Cyc91.sumI_append' depends on axioms: [propext, Quot.sound]
'Cyc91.sumI_flatMap' depends on axioms: [propext, Quot.sound]
'Cyc91.sumI_add' depends on axioms: [propext, Quot.sound]
'Cyc91.sumI_sub_const' depends on axioms: [propext, Quot.sound]
'Cyc91.sumI_congr' does not depend on any axioms
'Cyc91.q1c_lineaire' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.q1c' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.hyp_q1c' does not depend on any axioms
'Cyc91.q1c_F2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cyc91.hyp_q1d' does not depend on any axioms
'Cyc91.q1d_petits' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Tous appartiennent au sous-ensemble admis par la recette.

### Cadre Lean

- **Points et polynômes.** Un point est une fonction `Pt = Nat → Fin 3 → Int` : la valeur entière de chaque variable x_{v,a}. Une identité de polynômes est prouvée en tout point entier, par `grind` ou `omega`. C'est la forme du cycle 87. Le passage à l'égalité dans ℤ[x] est classique et n'est pas écrit.
- **Colorations.** `ind col` est le point indicateur d'une coloration : x_{v,a} = 1 si v reçoit a, 0 sinon. `col4 c0 c1 c2 c3` colorie les sommets 0, 1, 2, 3 d'une face. Les quantificateurs sur `Fin 3` et `Bool` sont dépliés par `decide`.
- **G_{k,r}.** On écrit n = 2k + 1. Le sommet (j, i) porte le numéro i·n + j et z le numéro (r + 1)·n. `aretes n r` suit l'énoncé et `faces n r` suit le § 5.1, avec F_{i,j} au rang i·n + j. Les couples contrôlés sont `couples` = {(n, r) : n ∈ {3, 5, 7}, r ∈ {1, 2, 3}} ∪ {(9, 3)}, soit k ≤ 3, r ≤ 3 et le témoin G_{4,3}.
- **Parties et coupes.** Une partie des sommets du dual est une fonction `S : Nat → Bool`. `coupe S e` dit si l'arête e est coupée, `nbCoupe E S` vaut b = |E(S)|, `card N S` vaut |S| parmi 0, …, N − 1. Une arête non orientée est écrite (min, max) par `norm`, et « même multiensemble d'arêtes » se dit `List.Perm` après `norm`.

## 2. Table des déclarations et correspondance avec la démonstration

« ∀ couples » signifie : pour les dix couples ci-dessus.

### 2.1 Identités de polynômes (§ 0.1, (F1), § 5.4)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `phi_symetrise` | Φ(a, c) + Φ(c, a) = 2X_aX_c en tout point entier | § 5.4, « les neuf couples de couleurs apparaissent deux fois » | `grind` |
| `face_identite` | f_Q = σ_{a→b} + σ_{b→c} + σ_{c→d} + σ_{d→a} − 2 en tout point entier | § 5.4, identité en gras | `omega` sur `phi_symetrise` |
| `XX_certificat` | X_aX_c − 1 = X_a(X_c − 1) + (X_a − 1) | § 5.4, certificat | `grind` |
| `E1_propre`, `E2_propre` | E1 et E2 s'annulent sur les arêtes et les chemins proprement coloriés | (F1), contrôle de cohérence des définitions (l'appartenance à I₂, I₃ est admise du cycle 87) | `decide` |
| `deux_pas_montants` | un 4-cycle proprement colorié a exactement deux pas montants | § 5.4 et théorème 6.2, étape 3 | `decide` |

### 2.2 Substitution σ_e du théorème 6.2, sur une face

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `sigma_booleen` | sur toute coloration (propre ou non) de deux sommets, σ ∈ {0, 1} et σ² − σ = 0 | théorème 6.2, étape 2 (« σ_e² − σ_e est nul sur toutes les colorations des deux extrémités ») | `decide` |
| `parite_face` | sur toute coloration propre de la face (a, b, c, d) et pour chacun des 16 choix de sens de référence, Σ_{∂Q} t_e ≡ c_Q (mod 2), où t_e est le pas montant dans le sens de référence | théorème 6.2, étape 3 | `decide` |
| `pi_nul` | dans les mêmes conditions, 2π_Q(σ) = 1 − (−1)^{c_Q}Π(1 − 2σ_e) = 0 | théorème 6.2, étape 3 (« π_Q(σ) s'annule ») | `decide` |
| `colorations_face` | le 4-cycle a 18 colorations propres | non-vacuité de `parite_face` et `pi_nul` | `decide` |

Les 16 choix couvrent toutes les configurations possibles d'une face, quel que soit le sens de référence fixé par la première face (§ 6.1). La face est traitée comme 4-cycle seul. S'il existait une arête entre deux sommets opposés, les colorations propres de G[U] seraient moins nombreuses, et l'annulation resterait vraie.

### 2.3 G_{k,r} (théorème 5.1, lemme 6.1)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `comptes` | ∀ couples : n(2r + 2) arêtes, n(r + 1) faces, V − E + F = 1 | énoncé (« (2k + 1)(2r + 2) arêtes ») et théorème 5.1 (χ = 1) | `decide` |
| `faces_cycles` | ∀ couples : chaque face a quatre sommets distincts et ses côtés sont des arêtes | § 5.1 | `decide` |
| `deux_faces` | ∀ couples : arêtes sans doublon, chaque arête dans exactement deux faces et deux côtés orientés | théorème 5.1, premier point | `decide` |
| `liens_cycles` | ∀ couples, pour chaque sommet v (z compris) : la marche autour de v traverse des faces deux à deux distinctes, en nombre égal au degré de v, et revient à la face de départ | théorème 5.1, « les liens de sommets sont des cycles » | `decide` |
| `nb_coherentes` | ∀ couples : n(2r − 1) arêtes cohérentes | théorème 5.1, cohérence | `decide` |
| `charge_totale` | ∀ couples : Σ_Q c_Q = n(2r − 1), impair (référence = sens de la première face) | lemme 6.1 | `decide` |

La conclusion topologique « surface fermée connexe de caractéristique 1, donc ℝP² » (classification) n'est pas en Lean. Les charges totales retrouvent celles du contrôle du rédacteur : 3, 5, 15 et 35 pour (1, 1), (2, 1), (2, 2) et (3, 3).

### 2.4 Lemme de coupe 6.3

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `chemin_constant` | un chemin dont aucune arête n'est coupée est tout entier d'un côté | preuve, « il est connexe, donc tout entier d'un côté » | récurrence |
| `existe_nul` | si Σ f < longueur, un terme est nul (tiroirs) | « si b ≤ r + 1, l'un d'eux, Z, n'est pas coupé » | récurrence |
| `sumN_comm`, `countP_sumN`, `countP_flatMap`, … | sommes finies, échange de sommes | double comptage | récurrence |
| `coupe_L1` | **en général** : sous les hypothèses (H1) à (H6) ci-dessous, si b ≤ r + 1, alors 2·min(\|S\|, N − \|S\|) ≤ b(r + 1) | lemme 6.3 (L1) et sa preuve | preuve écrite |
| `coupe_L2` | **en général** : mêmes hypothèses, N = (2k + 1)(r + 1) et b ≤ min(k, r), alors 4·min(\|S\|, N − \|S\|) < N | lemme 6.3 (L2) | preuve écrite |
| `hyp_coupe` | ∀ couples : (H1) à (H6) sont vraies pour G*_{k,r}, ses 2n diagonales et sa famille 𝒵 | § 5.3 | `decide` |
| `coupe_L1_petits`, `coupe_L2_petits` | ∀ couples, ∀ S : (L1) et (L2) sur G*_{k,r} | lemme 6.3 | `coupe_L1`, `coupe_L2` et `hyp_coupe` |

Les hypothèses de `coupe_L1` :
- (H1) les arêtes des diagonales, complétées par un reste R, forment exactement le multiensemble des arêtes du dual. R est fait des arêtes de H₀ et de H_r.
- (H2) les arêtes des membres de 𝒵 forment exactement ce multiensemble.
- (H3) 𝒵 a r + 2 membres.
- (H4) chaque diagonale a au plus r + 1 sommets.
- (H5) chaque sommet est sur exactement deux diagonales.
- (H6) chaque diagonale rencontre chaque membre de 𝒵.

La preuve Lean suit celle du texte : par les tiroirs, un membre Z de 𝒵 n'est pas coupé ; tout sommet de l'autre côté a ses deux diagonales coupées ; on compte par double comptage. Deux écarts de forme :
- (L2) est prouvé avec l'inégalité **stricte** 4·min < N, et **sans** l'argument de parité de b. De 2·min ≤ b(r + 1) et b ≤ k on tire 4·min ≤ 2k(r + 1) < (2k + 1)(r + 1). La parité de b (4-régularité) n'est donc pas nécessaire.
- Les diagonales ne couvrent pas toutes les arêtes, seulement celles entre niveaux. Le texte (« deux familles d'arêtes disjointes le couvrent ») doit se lire « deux familles, chacune formée de membres disjoints en arêtes ». La famille 𝒵 couvre tout, les diagonales couvrent les arêtes entre niveaux. Seule l'inégalité Σ_D |E(S) ∩ D| ≤ b sert, d'où le reste R en (H1).

### 2.5 Théorème 6.4 : la relation de BGIP

Objets. Un monôme signé (−1)^b·m est une partie m des arêtes (`Nat × Nat → Bool`, lue sur la liste E) et un bit b. `Rel N E c d m₁ b₁ m₂ b₂` dit : deg m₁ ≤ d, deg m₂ ≤ d, et il existe S avec m₁ Δ m₂ = E(S) sur E, 2|S| < N et c(S) ≡ b₁ + b₂ (mod 2). C'est la relation du § 6.3, au degré d, pour une charge c quelconque.

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `bord_dsym` | E(S Δ T) = E(S) Δ E(T), arête par arête | « différence symétrique de bords », remplacement 3 | `cases` |
| `charge_dsym` | c(S Δ T) ≡ c(S) + c(T) (mod 2) | remplacement 3 (charges générales) | récurrence |
| `card_dsym` | \|S Δ T\| ≤ \|S\| + \|T\| | lemme 12, « différence symétrique de taille ≤ N/2 » | récurrence |
| `rel_refl`, `rel_symm` | la relation est réflexive (si N > 0) et symétrique | structure de la preuve de BGIP | preuve écrite |
| `rel_trans` | **en général** : si toute partie de bord ≤ 2d a un petit côté de taille < N/4, la relation de degré d est transitive | lemme 12 via la proposition 11 ; « où l'expansion sert », point 1 | preuve écrite |
| `un_pas_moins_un` | **en général** : si E(S) = ∅ force S constant sur 0, …, N − 1, alors 1 ≢ −1 | « où l'expansion sert », point 2, et remplacement 2 | preuve écrite |
| `connexe_de_parents` | si tout sommet v > 0 a un voisin plus petit, E(S) = ∅ force S constant | connexité de G* (§ 5.3) | récurrence |
| `axiome_equiv` | avec S = {Q} : le monôme ∂Q de signe c_Q est équivalent à 1, dès que deg ∂Q ≤ d et N > 2 | lemme 14, « avec S = {Q} pour l'axiome de Q » | preuve écrite |
| `parents_ok` | ∀ couples : tout sommet v > 0 de G* a un voisin plus petit | § 5.3, connexité | `decide` |
| `relation_transitive_petits` | ∀ couples, ∀ d avec 2d ≤ min(k, r), ∀ charges c : la relation de degré d sur G*_{k,r} est transitive | théorème 6.4, remplacement 1 | `rel_trans` et `coupe_L2_petits` ; **contrôlé par `labo.py controler-lean`** |
| `un_pas_moins_un_petits` | ∀ couples, ∀ d, ∀ c : 1 ≢ −1 sur G*_{k,r} | théorème 6.4, remplacement 2 | `un_pas_moins_un` et `parents_ok` |

Sur les dix couples, `relation_transitive_petits` n'a de contenu au-delà de d = 0 que pour min(k, r) ≥ 2 : (2, 2), (2, 3), (3, 2), (3, 3) et (4, 3), avec d = 1. Ni la transitivité ni 1 ≢ −1 n'emploient le total impair des charges. Il ne sert qu'à exclure S = V, déjà exclu par 2|S| < N. C'est ce que dit le remplacement 3 du texte.

### 2.6 Q1-d et Q1-c (§ 5.4, § 5.5)

| Nom Lean | Énoncé en mots | Passage | Tactique |
|---|---|---|---|
| `noyau_nul` | **en général**, sur tout type muni de − avec − − a = a, −0 = 0 et (a = −a ⇒ a = 0) : si les faces 0, …, n − 1 forment un cycle d'arêtes incohérentes, si n est impair et si tout sommet v > 0 a un voisin plus petit, alors ∂₂λ = 0 force λ = 0 | proposition 5.3, cas car F ≠ 2 | preuve écrite |
| `hyp_Int`, `hyp_F3` | ℤ et 𝔽₃ (`Fin 3`) vérifient les hypothèses algébriques | caractéristiques 0 et 3 | `omega`, `decide` |
| `F2_echoue` | 𝔽₂ ne les vérifie pas (1 = −1) | proposition 5.3, cas car F = 2 | `decide` |
| `q1d_petits` | ∀ couples, sur tout anneau de ce type : ∂₂λ = 0 sur G*_{k,r} force λ = 0 | proposition 5.3 | `noyau_nul` et `hyp_q1d` |
| `q1c_lineaire` | **en général**, sous des hypothèses calculables (multiensemble des côtés, n(2r − 1) arêtes cohérentes, n(r + 1) faces de quatre sommets) : Σ_Q(Σ_{∂Q}σ − 2) − Σ_{coh.}(σ_{u→v} + σ_{v→u} − 1) = n(2r − 1) + 2(Σ_{incoh.}σ_e − n(r + 1)) pour toute fonction σ | preuve de la proposition 5.2 | preuve écrite |
| `q1c` | même identité avec f_Q et E1 en tout point entier x | proposition 5.2 | `q1c_lineaire` et `face_identite` |
| `q1c_F2` | ∀ couples, ∀ x : Σ_Q f_Q − Σ_{coh.} E1 − 1 est pair | proposition 5.2, réfutation de degré 3 sur 𝔽₂ | `q1c`, `hyp_q1c`, `charge_totale` |

La preuve Lean de Q1-d est plus courte que celle du texte. Le texte cherche un cycle de G* qui traverse un nombre impair d'arêtes incohérentes, par l'absurde et via le théorème 5.1. Lean en prend un explicite : le cycle du niveau 0, B₀, B₁, …, B_{n−1}, dont les n arêtes de base sont toutes incohérentes, avec n impair. `noyau_nul` couvre toute caractéristique ≠ 2 de façon abstraite. La partie « constante ⟺ ∂₂λ = 0 » de la proposition 5.3 repose sur l'indépendance linéaire des σ_{u→v} (supports de monômes disjoints). Elle n'est pas formalisée : Lean part directement des équations ∂₂λ = 0.

## 3. La lacune

### 3.1 Ce que Lean ne contrôle pas

1. **L'idéal I_d et le degré d'une réfutation.** Lean n'a ni I_d, ni le lemme 0.3 (design), ni le lemme 0.4 (complétude locale). Le théorème 6.2 entre donc en Lean par ses faits locaux. Le passage « nul sur les colorations propres ⇒ dans I₈ » et le décompte « degré ≤ 2d » restent sur papier. Le cas PC (multiplication par t_e devenue multiplication par σ_e) aussi.
2. **L'opérateur de réduction R de BGIP** et la conclusion du théorème 6.4 (« pas de réfutation PC de degré d si 2d ≤ min(k, r) »). Lean contrôle la transitivité, 1 ≢ −1 et la classe d'un axiome. Restent la construction de R (représentant de chaque classe), le fait que R tue les multiples d'axiomes multipliés par des variables (lemme 14 en entier), et le raisonnement de BGIP antérieur au lemme 12. Le rédacteur ne l'a pas non plus relu (`[Inférence]` du § 6.3).
3. **G_{k,r} pour k, r quelconques.** Les faits du théorème 5.1, du lemme 6.1, de (H1) à (H6) et de la connexité ne sont vérifiés que pour dix couples. Les preuves générales du texte (lecture des faces, comptes) restent sur papier, ainsi que la classification des surfaces.
4. **Les autres sections de la démonstration** : transfert de corps (§ 1), monotonie (§ 2), minorant B1 (designs calculés, § 3), majorants (§ 4, dont le lemme de contraction 4.1, qui est une identité linéaire en les ρ et se prêterait à la même méthode que `q1c_lineaire`), cadre d'Euler (§ 7), réduction de la question 1 (§ 8).
5. **Le passage des points entiers à ℤ[x]** pour les identités de polynômes, comme au cycle 87.

### 3.2 Ce qu'il faudrait pour un niveau 4

Le cycle ne vise pas le niveau 4, et aucune cible n'est figée. Ce sont des ordres de grandeur sans Mathlib, pas des mesures.
- **Théorème 6.4 en entier.** Formaliser les polynômes multilinéaires sur les arêtes, l'opérateur R et le lemme 14, soit 800 à 1 500 lignes. La couche combinatoire de ce fichier servirait telle quelle (`rel_trans`, `un_pas_moins_un`, `axiome_equiv`). L'hypothèse de coupe pour tous k, r demande (H1) à (H6) en général. Ce sont des calculs modulo n sur les indices des faces, soit 300 à 600 lignes.
- **Théorème 6.2 en entier.** Demande I_d et le lemme 0.4 sur des polynômes explicites, soit 500 à 1 000 lignes. Le certificat de degré 8 par face pourrait aussi être écrit comme au cycle 87, terme à terme, en évitant le lemme 0.4.

## 4. Remarques pour la critique et l'audit

Ces remarques viennent de la lecture faite pour formaliser. Ce n'est pas une critique complète.

1. **(L2) vaut avec l'inégalité stricte, sans la parité de b.** Le texte énonce min ≤ N/4, mais la transitivité demande des parties de taille < N/4 pour que leur différence symétrique reste < N/2. La preuve du texte donne bien la stricte (⌊k/2⌋(r + 1) < N/4). Lean la tire directement de (L1), sans la 4-régularité.
2. **Le mot « couvrent » du § 5.3** : seule 𝒵 couvre toutes les arêtes ; les diagonales couvrent celles entre niveaux. La preuve n'utilise que Σ_D |E(S) ∩ D| ≤ b, ce qui suffit (mutation M5 : retirer un membre de 𝒵 casse (H2) et (H3)).
3. **Q1-d a une preuve plus directe** : le cycle du niveau 0, n arêtes de base toutes incohérentes, n impair. Elle évite l'argument par l'absurde sur les orientations.
4. **La charge c_Q dépend du sens de référence, sa parité totale non.** Les 16 choix de `pi_nul` couvrent tous les sens possibles. Le total n(2r − 1) dépend des orientations des faces du § 5.1 (mutation M4), sa parité non (3n incohérentes, nombre impair, invariant par retournement).
5. **Portée des contrôles finis** : k ≤ 3, r ≤ 3 et (4, 3). La transitivité n'a de contenu qu'au degré d = 1, pour cinq couples. Elle ne dit rien d'un degré qui croît.

## 5. Rejeu

Depuis la racine du projet :

```sh
cd laboratoire/06_LEAN/CYC-0091
../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Pont.lean
shasum -a 256 Pont.lean    # ece70825…aadaefc
grep -nE "sorry|admit|native_decide|decide \+kernel|^axiom|^import" Pont.lean   # aucune occurrence
```

Le contrôle officiel (`labo.py controler-lean`, § 1) enregistre un nouveau reçu à chaque appel. Il n'est à relancer que pour un nouveau contrôle.

## 6. Coût mesuré

- Temps réel de la session du formaliseur : environ 30 minutes, du début des recherches dans le carnet au contrôle officiel. Environ 45 appels d'outils.
- Compilations du fichier final : 66,6 s et 61,6 s de temps réel (115,8 s de temps processeur sur la seconde). Contrôle officiel : 59,9 s.
- Contre-épreuves : 1,8 s, 0,5 s, 28,5 s, 24,3 s, 0,7 s et moins de 2 s pour M6.
- Essai abandonné : vérifier (L2) par énumération des 2¹⁵ parties de G*_{2,2} avec `decide`. 2 048 parties prenaient 74 s ; l'essai a été arrêté. Le lemme a été prouvé sous forme abstraite à la place, ce qui couvre aussi G*_{4,3} (N = 36).
- Aucun téléchargement, aucune requête réseau, aucune opération git.

## 7. Bibliographie

Seul travail cité : Buss, Grigoriev, Impagliazzo et Pitassi 2001 (BGIP, « Buss 2001 », `BIB-07424`), déjà présent dans `memoire/bibliographie.csv`. Aucune ligne d'attente n'est donc nécessaire. Je ne l'ai pas lu : les renvois au lemme 12, au lemme 14, à la proposition 11 et au théorème 10 viennent de la démonstration du rédacteur.

## 8. Condition de réexamen

Rouvrir la formalisation, en figeant d'abord une cible avec `labo.py figer-cible`, dans l'un des cas suivants :
- un cycle vise le niveau 4 pour le théorème 6.4 (Tseitin du dual) ou pour le théorème 6.2 (réduction de degré 2) ;
- la critique ou l'audit modifie les faces du § 5.1, les familles du § 5.3 ou l'énoncé du lemme 6.3. [Pont.lean](Pont.lean) reste valable tant que ces définitions sont inchangées ;
- on veut étendre les faits finis à d'autres couples. Il suffit d'ajouter le couple à `couples` ; le coût croît à peu près comme le carré du nombre d'arêtes.
