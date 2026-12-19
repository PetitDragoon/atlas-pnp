# CYC-0097 · Audit

Auditeur du cycle (auditeur-cyc97, modèle claude-opus-5-5, contexte neuf), 15 décembre 2026. Je n'ai écrit aucune autre pièce du cycle : ni exploration, ni démonstration, ni expérience, ni critique, ni formalisation.
- **Lu en entier, ligne à ligne :** l'énoncé figé, la version 2 de la démonstration, la critique, la réponse du rédacteur. Comparé à la version 1 par `diff`.
- **Lu en entier :** le rapport d'expérience, la formalisation et les énoncés de `Noyau.lean` (preuves de `irredondance`, `mul_somme`, `carre_somme`, `prefixe_vivant_iff`, objets de l'énoncé), les deux fiches du 15 décembre et les sections 1 à 9 du rapport O.
- **Consulté pour le contexte :** la confrontation, les tableaux et limites des deux dépôts de littérature, la sortie `sortie_t5.txt` du contradicteur et la ligne de `t5_hyp.py` qui l'imprime.
- **Non lues :** les notes de la direction.
- **Mon code :** neuf, Python 3 standard et C, dans [`07_EXPERIMENTS/CYC-0097/audit/`](../../07_EXPERIMENTS/CYC-0097/audit/). Aucun programme du cycle n'est importé. Lean recompilé sur une copie hors du dépôt, avec le binaire approuvé.
- **Aucune** opération git, aucun téléchargement, aucune requête réseau, aucune écriture dans `memoire/` ni au registre.

## Questions et réponses

**Le théorème de la version 2 tient-il ?** Oui. J'ai refait chaque preuve des sept parties. Aucun pas n'est faux. Deux phrases sur l'absorption par 0 sont inexactes (errata E1 et E2) ; elles ne changent aucun énoncé. Mon code retrouve toutes les valeurs témoins : 36 valeurs de décision, 36 de restitution, « Fano contre triples », 𝒫(ℤ₄) jusqu'à n = 3, les cas dégénérés de 3-SAT et les témoins de O1, O3 et O5. **Aucun écart** avec la v2, l'expérience ou la critique.

**Qui a raison sur O1 ?** Le contradicteur, pour l'identité de 3-SAT. Sans absorption, P_F ⊗ 0 reste sous H : pour r ≥ 1, chaque u_a ⊗ 0 ≤ u_a ⊗ u_b ≤ H. L'identité G_F = H d'une formule à clause vide tient donc sans absorption ; je le vérifie dans les 38 tables non absorbantes de taille 3 et 4. Le rédacteur a raison sur un point voisin, qu'il n'a pas nommé ainsi : le **circuit factorisé** de Q_F n'égale sa somme qu'avec l'absorption. Une table de taille 4 le montre.

**Quel niveau ?** Niveau 3 pour l'énoncé du cycle, avec la v2 et les errata de cet audit pour texte validé. Le niveau 4 est exclu : aucune cible Lean n'a été figée, et Lean ne couvre que le noyau d'ordre des parties 1 et 2. Le résultat est local : boîte noire, prolongement f̂ fixé, coût en évaluations. Il ne dit rien de P contre NP.

## Ce que le carnet savait déjà

Requêtes par les mots et par le sens, index du 15 décembre 2026 à 22 h 36 (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`) :
- « L'absorption par zéro est-elle nécessaire dans un semi-anneau idempotent pour l'identité de 3-SAT avec une clause vide ? » : la passe du 11 décembre (section « La forme exacte du mur »), les fiches de fond 69 et 28, des fiches de 2-SAT et de résolution, des veilles. Aucune ne traite de l'absorption par 0 hors du cube. `grep` sur la passe du 11 décembre : ni « absorb » ni « clause vide ».
- « Le nombre d'indices distingués par un point d'un prolongement idempotent masqué atteint-il la borne ν des familles admissibles ? » : la fiche du masque (rang 1), la fiche de l'erreur optimale (rang 2), puis des fiches sans rapport. Le carnet borne par la largeur β et sait β non atteint dans le losange Λ. Il n'a ni ν ni 𝒫(ℤ₄).
- « Erreur optimale de restitution d'un témoin en boîte noire sans symétrie des points autorisés » : la fiche de l'erreur optimale (rang 1), la fiche du masque, le blocage du témoin choisi par oracle, des veilles. Le carnet donne la minoration (N − C_q)/(N + 1) et son atteinte quand la réponse désigne le témoin, rien sans symétrie.

Lues en entier : les deux fiches du 15 décembre. Leurs énoncés sont repris et précisés par la v2 ; les corrections à y porter sont au § 10.

## Pièces examinées

Empreintes recalculées le 15 décembre 2026 et comparées au journal (`labo.py journal CYC-0097`). Toutes les pièces déposées coïncident avec leur événement.

| Pièce | SHA-256 | Journal |
|---|---|---|
| `01_PROBLEM/cycle-0097/spec.md` | `9ef9359ae6cb39830de20c7d799119d3a3d2268208ae46885025b621f7b1f863` | 3100, identique |
| `01_PROBLEM/cycle-0097/carte.md` | `6830f72e6135313284b74b8b51aa698cf323f598cb24398cc6838a1e89d27900` | 3105, identique |
| `02_LITERATURE/CYC-0097-litterature.md` | `c9b916a4424c4f92c5c8fb1729be9b1c9c3aad593d9cdc88b2dacd03e9dab8c7` | 3103, identique |
| `02_LITERATURE/CYC-0097-recherche-c.md` | `904674e47f52c36abb103eaec27b8856fd35050b1b56bc4120f7b9d77604be3c` | 3111, identique |
| `03_EXPLORATION/TEAM_A/CYC-0097-A.md` | `c1b785cc7160ad575295f53e1d79e2785a01e3f0e16e07d7d1fb1ba857c10b52` | 3109, identique |
| `03_EXPLORATION/TEAM_B/CYC-0097-B.md` | `d7e90d873c17094b6cdea9fda70f70a953b877f3a18b0c4fb59b8d6dd7ece948` | 3108, identique |
| `03_EXPLORATION/CYC-0097-C.md` | `fe976fdd06e6c73f9276acbc966ec360e601ebc4bcbe607993354ccd006a73e1` | 3107, identique |
| `03_EXPLORATION/CYC-0097-confrontation.md` | `f0be0f4568a8310c30ad61b79ede4ae1a1ce173f42fd2aa8d398806950f325b7` | 3112, identique |
| `05_PROOFS/DRAFTS/CYC-0097.md` (v1, déposée) | `007d7038c0bbe6383beafc4242885b8ecdf60590645bf7bc320cb99272d07ab8` | 3119, identique |
| `05_PROOFS/DRAFTS/CYC-0097-v2.md` (**texte validé**, avec les errata) | `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa` | non déposé |
| `05_PROOFS/CRITICISM/CYC-0097-critique.md` | `59c8b28aaf54e5e0306402fe3e934a49ab8f932aaeef6f906b75fa8603d7abbd` | 3124, identique |
| `05_PROOFS/CRITICISM/CYC-0097-reponse.md` | `9e3b72bb2b0b45c5fef0b7784c8c0776bb411245e0974af7233bf63c60e8e8aa` | non déposé |
| `07_EXPERIMENTS/CYC-0097/experience.md` | `d62060ef1e538be67df89903cf75e827f961ca96efa8e614afa9d18bc8af4177` | 3118, identique |
| `06_LEAN/CYC-0097/Noyau.lean` | `a93660ec025723dcb52b265a4869f919749dc9d9763762ea6ba0b2c0b8a2c342` | 3121, identique |
| `06_LEAN/CYC-0097/formalisation.md` | `d8f4eec1549fd835e0df06932ae44f501a53971627d9c52dd102e65d3be6723f` | 3123, identique |
| `fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md` | `5034bab995e8bb1e3492e8fb85c8a9bccbb2052a0da1fe831fd85cca5d4ed2b4` | hors cycle |
| `fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md` | `822a0c4b95e89a3cc42dde95ff7983716a676a7959566230db48d2e6e8fa2af0` | hors cycle |
| `02_LITERATURE/passe-objet-manquant-2026-12-11/O-contre-audit.md` | `188a8549857a82c28c4ba5d38b68662ddf5bd904ee6386abb8598b9d75981889` | hors cycle |
| `audit/sa_audit.py` (auditeur) | `e3bfb2f2e54105d8d691697e520dcefb1982488d2985a9e6a389b4eeaff74c81` | — |
| `audit/audit97.py` (auditeur) | `a70650a03d2e5195ebf7a8b03bfe4c2e4dad81154c5f6bac7feff3a18b442b84` | — |
| `audit/sortie_audit97.txt` (auditeur) | `98e86d3bd9937b6c30733a770d8834213a36ce9c658dad1d2c448a2a8193c824` | — |
| `audit/pz4.c` (auditeur) | `657214fc4bd28dafafaf2b59703b3868a421352b7e9d584ee4122236671ed7ac` | — |
| `audit/sortie_pz4.txt` (auditeur) | `3e09f7be83cf2242ede598cc39548e7acd2d23180bc99808971438fb6d16ac29` | — |
| `audit/lean_recompilation.txt` (auditeur) | `1084fd62080972fed7b9b19d8f7eeca7b1be0a908c97b191a0d0af3e17844116` | — |

**Écart de forme dans la confrontation.** Son tableau « Pièces ouvertes » donne `fe976fdd…73e1` pour `exploration-a` et `c1b785cc…0b52` pour `exploration-c`. Le journal et les fichiers disent l'inverse : `fe976fdd` est le rapport de C (événement 3107, auteur explorateur-c-cyc97), `c1b785cc` celui de A (3109). Les deux empreintes sont échangées dans ce tableau. Rien d'autre n'en dépend.

## 1. Correspondance avec l'énoncé figé

**Conventions.** La v2 reprend celles de l'énoncé : S commutatif, 0 ≠ 1, 0 absorbant, x ⊕ x = x ; H sur les couples ordonnés d'indices distincts ; erreur au pire cas sur f ≡ 0 et les N fonctions δ_a. Elle n'ajoute aucune hypothèse aux énoncés principaux. Elle signale, en plus, quelles hypothèses de l'énoncé ne servent pas ; deux de ces signalements sont à corriger (E1, E2).

| Question | Réponse de la v2 | Statut |
|---|---|---|
| 1 (a) ordre total | \|D(z)\| ≤ 1, atteint en tout point cohérent, pour tout n | énoncé démontré, borne atteinte |
| 1 (b) K morphismes séparants | \|D(z)\| ≤ min(N, K), sous la seule additivité ; atteint dans 𝔹^K ; non atteint par toute la classe (chaîne) | énoncé démontré, borne atteinte, plus général que la question |
| 1 (c) S fini | \|D(z)\| ≤ min(N, ⌊log₂\|S\|⌋) ; atteint pour toute taille s par 𝔹^K surmonté d'une chaîne | énoncé démontré, borne atteinte |
| 1 (d) S quelconque | \|D(z)\| ≤ min(N, ν(S)), ν ≤ β ; égalité si ν ≤ 2 ou treillis distributif ; non atteinte dans 𝒫(ℤ₄) ; ν infini possible | borne démontrée ; la valeur exacte ρ(S) reste sans description, **réponse partielle déclarée** |
| 1, ℤ_max | D(z) ≠ ∅ ⟺ Z_{i,0} ≠ Z_{i,1} pour tout i ; alors D = {a*} | énoncé démontré (exigence « description exacte ») |
| 2, dépendance | f̂(z) dépend exactement de f sur D(z) | énoncé démontré |
| 2, calcul de D(z) sans requête | oui ; un procédé de 1 + 2Σ\|π_k(D)\| tests et O(n + n\|D\|) opérations ; minoration n + 1 tests | majoration et minoration démontrées ; **optimum ouvert, déclaré** |
| 2, nombre exact de requêtes | \|D(z)\| au pire cas déterministe | énoncé démontré |
| 2, détermination | critère exact ; vrai sous morphismes multiplicatifs et treillis distributifs ; faux dans Π₃ | énoncé démontré et contre-exemple |
| 3, erreur optimale | (1 − κ_q)/(2 − κ_q), exacte, tout 𝒵, tout q | énoncé démontré : minoration pour tout algorithme et stratégie qui l'atteint |
| 3, un seul paramètre | κ_q suffit toujours ; C_q suffit sous symétrie ; contre-exemples sans symétrie (𝔹 à un point ; Fano contre triples) | énoncé démontré et contre-exemples |
| 3, adaptativité et aléa | l'adaptativité n'apporte rien ; sans aléa, 0 ou 1 | énoncé démontré |
| 4, restitution | ε_R ≥ L_q ≥ (N − C_q)/(N + 1) pour tout 𝒵 ; = L_q sous symétrie ; = (N − C_q)/(N + 1) sous injectivité ; sans symétrie, la minoration n'est pas la valeur | valeur exacte **sous symétrie seulement** ; M_q est un optimum sur les arbres, sans formule fermée ; cas général **partiel, déclaré** |
| 4, comparaison avec 3 | différentes sauf C_q ∈ {N − 1, N} (cas injectif) ; trois causes nommées | énoncé démontré |
| 5, région (c, s) | s ≥ c(1 − κ_q), prouveur et tours inutiles | énoncé démontré |
| 6, circuits | 2r − 1, 4m₂ + 9m₃ + m − 1, et 9r + 4m₂ + 9m₃ + m − 5 portes ; construction linéaire | énoncé démontré, comptes recomptés |
| 6, relation exacte | F insatisfaisable ⟺ G_F = H (polynômes, fonctions sur tout S, points cohérents) | énoncé démontré |
| 6, certificat et extraction | certificat de satisfaisabilité ; extraction en v tests et O(r + m) opérations (commutativité) ou r évaluations en boîte noire (sans) | énoncé démontré |
| 6, cas dégénérés | formule vide, clause vide, tautologie, variable répétée, clauses répétées | traités ; vérifiés par mon code (§ 4 v) |
| 7, sans masque | un point distingue les N indices ; décision sans erreur ; jeux inchangés avec D_g | démontré |
| 7, sans carrés | ℤ_max : D_g = V et restitution sans erreur ; Λ : D_g = V | démontré par exemples ; pas d'énoncé général pour la question 2 |
| 7, sans idempotence | ℕ : f entière en une évaluation (éléments exponentiels) ; 𝔽₂ : parité | démontré par exemples ; portée en bits déclarée |
| Valeurs témoins n = 1, 2 | max \|D\|, décision et restitution pour q = 1, 2, 3, en rationnels exacts | calculées, exhaustives ; retrouvées par mon code |

**Glissements.**
- Question 1 (d) : la question demande « la meilleure majoration » par un invariant. ρ(S) est la meilleure par définition, donc tautologique. La v2 le dit et donne ν, la meilleure **démontrée** ; c'est correct, et c'est une réponse partielle.
- Question 3 : « un seul paramètre suffit-il ? » κ_q suffit toujours, mais il dépend de q et se lit sur les réunions, pas sur la famille des D(z) seule. La v2 traite aussi la question visée, celle d'un paramètre lu sur les membres (C_q, taille maximale), et la tranche par Fano contre triples. Pas de glissement.
- Question 4 : la « plus petite erreur possible » n'est exacte que sous symétrie. La v2 le dit.
- Question 1 (b) : la v2 démontre plus que demandé (applications additives seulement). Correct (§ 2.4).

## 2. Relecture de la v2, preuve par preuve

Je donne un verdict par preuve : juste, juste avec erratum, ou lacune.

### 2.1 § 0, lemmes d'ordre
- **L0.1 à L0.5 : justes.** L0.5 tient sans commutativité, les deux ordres étant dans H.
- **L0.6 : juste.** 0 ≤ 0 ⊗ 0 ≤ 0 ⊗ 1 = 0 par L0.1 et L0.2.
- **L0.7 : juste.** La bijection (a, b) ↦ (a ⊕ t, b ⊕ t) préserve a ≠ b.
- **L0.8 : juste.** Nouvelle preuve sans absorption. Si les deux rails de i sont éteints, Z_{i,bᵢ}(z^R) = 0 et 0 ≤ 0 : le pas tient encore. Le remplacement d'un facteur se fait à gauche et à droite par L0.2, sans commutativité.
- **L0.9 : juste**, avec l'absorption (u_a ⊗ 0 = 0).
- **« Où sert l'absorption par 0 » : juste avec erratum E1.** La mention de l'identité 6.2 est inexacte.

### 2.2 § 1, partie 1
- **1.1, irrédondance : juste avec erratum E2.** La déduction est exacte. La phrase « ni l'absorption par 0 ne [sert] » est inexacte pour la preuve écrite dans un cas : si la famille des b ≠ a est vide, l'égalité u_a s = ⊕_{b≠a} u_a u_b est u_a ⊗ 0 = 0, qui est l'absorption. L'énoncé reste vrai sans elle : u_a ≤ 0 donne u_a = 0, puis u_a² = 0 ⊗ 0 = 0 ≤ h. En Lean, `irredondance` passe par `mul_somme`, dont le cas de base est `mul_zero` : Lean ne certifie donc pas l'absence d'absorption.
- **1.2, chaîne ρ ≤ ν ≤ β ≤ ⌊log₂\|S\|⌋ : juste.** J'ai refait l'injectivité de I ↦ ⊕_I y. L'hérédité des deux propriétés est exacte. La remarque sur la borne de C (largeur de l'ordre) est juste.
- **1.3, cas (a) : juste.**
- **1.4, cas (b) : juste.** L'injectivité de a ↦ k(a) vient de φ_k(u_a) > φ_k(u_b) > φ_k(u_a). Seule l'additivité sert. Atteinte dans 𝔹^K refaite composante par composante.
- **1.5, cas (c) : juste.** J'ai refait les cas de distributivité de L = 𝔹^K surmonté d'une chaîne, et l'atteinte par les atomes.
- **1.6, cas (d) : juste.**
  - ρ ≥ min(2, ν) : avec l'absorption, comme écrit.
  - Treillis distributif : chaque terme non constant du développement est ≤ M ; les quatre termes de (x_k ⊕ m_k) ∧ (x_l ⊕ m_l) sont ≤ M.
  - Λ et 𝒫(ℤ₃) : ν = 1 et 2 retrouvés par mon code.
  - Base 3 sans retenue : exacte.
- **1.7, 𝒫(ℤ₄) : juste.** J'ai refait les six pas.
  - Pas 2 : Z_{i,cᵢ} + y ⊆ u_c avec deux éléments de part et d'autre, d'où l'égalité. {k + 1 − y, k + 3 − y} est une classe de {0, 2}.
  - Pas 4 : u_e est une classe plus un singleton, donc une classe.
  - Pas 5 : la réunion des deux classes est ℤ₄.
  - La preuve s'appuie sur un fait fini : exactement deux triplets admissibles sur 560 et aucun quadruplet sur 1 820. Mon code le retrouve (§ 4 ii). C'est un fait fini établi par énumération exhaustive, ce que `QUALITY_GATES.md` admet.
- **1.8, ℤ_max : juste,** y compris les cas −∞ et n = 0.
- **1.9 : juste.** La non-calculabilité déclarée de ρ est exacte en l'état : la croissance en n ne donne pas de rang de stabilisation.

### 2.3 § 2, partie 2
- **2.1, localisation : juste.**
- **2.2, préfixes : juste.**
  - Le compte de tests est celui de ce procédé. La minoration n + 1 vient des N + 1 issues ∅ et {w}.
  - L'exemple de la chaîne (n + 1 tests) est exact.
  - Le développement de U_p² n'utilise pas la commutativité, H contenant les deux ordres. En Lean, en revanche, `carre_somme` utilise `mul_comm` : le noyau vérifie la conclusion, pas l'absence de commutativité.
- **2.3, circuit de H : juste.** Compte 3 + 7(n − 2) + 6 = 7n − 5. F_j ⊗_{l≠j} T_l donne les couples avec a_j ≠ b_j, par commutativité et idempotence.
- **2.4, requêtes : juste.**
- **2.5, détermination : juste.**
  - Critère d'injectivité de T ↦ V(T) : refait.
  - Cas multiplicatif : φ(u_a)² > φ(H) force φ(u_b) < φ(u_a).
  - Contre-exemple Π₃ et applications additives φ_j : refaits. Les images (1, 2, 2), (2, 1, 2), (2, 2, 1), (2, 2, 2) séparent, et φ_j respecte ⊕.

### 2.4 § 3, partie 3
- **3.1 à 3.4 : justes.** Le chemin fixe, l'égalisation de max(1 − p, p(1 − κ_q)) en p = 1/(2 − κ_q) et la stratégie sont exacts. Les cas limites (q = 0, 𝒵 vide, arrêt anticipé, répétition) sont couverts.
- **3.5, symétrie : juste.** E_λ\|U\| ≤ C_q donne κ_q ≤ C_q/N, et la translation uniforme l'atteint.
- **3.6 : juste.** La dualité faible suffit. Fano contre triples : primal et dual refaits à la main, puis par mon programme linéaire exact.
- **3.7 : juste.**

### 2.5 § 4, partie 4
- **4.1 à 4.3 : justes.** Changer la feuille passive donne M_q ≥ M′_q − 1. La somme des succès est ≤ M_q + 1. La réduction de la restitution à la décision est exacte. Les deux témoins de O3 sont refaits par mon jeu exact : 1/2 et 3/4.
- **4.4 : juste.** T^t est un arbre valide parce que 𝒵 est symétrique. Le mélange θ = (M_q + 1)/(N + 1) égalise les succès à (M_q + 1)/(N + 1).
- **4.5, 4.6 : justes.** En 4.6, le cas aᵢ = 1 passe par l'extinction de Z_{i,0} sans évaluation, puis L0.8 conserve a ∈ D(y).
- **4.7 : juste.** Adaptatif 1/5, non adaptatif 2/5 pour q = 2 ; 0 et 1/5 pour q = 3 ; retrouvés par mon code.

### 2.6 § 5, partie 5
- **5.1 à 5.4 : justes.** P* rejoue P pour H avec le même aléa ; H est public. Le conditionnement sur l'acceptation donne une loi sur 𝒰_q.

### 2.7 § 6, partie 6
- **6.1, circuits : justes.** Comptes refaits :
  - Q_C coûte (k − 1) + (k − 2) + 3(k − 1) = 5k − 6 ;
  - P_F coûte 2r − 1 ;
  - 4m₂ + 9m₃ ≤ 3r, puisque r ≥ 2m₂ + 3m₃.

  La mention « l'égalité Q_F = 0 = ⊕_{b∈∅} u_b emploie l'absorption par 0 » est exacte **pour le circuit** : sans absorption, il peut différer de sa somme (§ 3).
- **6.2, identité : juste avec erratum E1.** La puce « *Absorption* » est inexacte : P_F ⊗ 0 ≤ H tient sans absorption.
- **6.3, certificat : juste.**
- **6.4, extraction par les circuits : juste.** Π ⊗ Φ¹ ⊗ Σ_k égale la somme des u_a de A′₁, par commutativité, déclarée.
- **6.5, extraction en boîte noire : juste.** z^{(p0)} est (z^{(p)})^R avec R = {(i, 1)} ; L0.8 donne l'invariant.
- **6.6, cas dégénérés : justes.**
- **6.7 : juste.** Mon code retrouve l'échec du circuit factorisé de P_F dans les matrices booléennes 2 × 2 (§ 4 vi).

### 2.8 § 7 et tableau
- **7.0 à 7.3 : justes.** ℤ_max : H = −2nN + 2N − 3 < −nN pour n ≥ 1. Λ : H = ε² = 0. ℕ : chiffres en base 4.
- **Tableau des hypothèses : juste avec erratum E1** (ligne 6.2) **et E2** (ligne 1.1).

### 2.9 Différences entre la v1 et la v2

Le `diff` montre :
- les corrections annoncées pour O1 à O10 ;
- l'intégration des calculs de l'expérience (𝒫(ℤ₄) à n = 3, 𝒫(ℤ₅), 𝒫(ℤ₆), 𝒫(ℤ₇), 10n − 5 pour la récurrence de A) ;
- la forme abstraite du lemme 1.1 tirée de Lean.

Les mathématiques de la v1 étaient justes ; aucun énoncé principal ne change.

**Un changement dépasse la réponse aux objections : l'ajout « l'identité 6.2 emploie l'absorption ».** Il est inexact (E1), sans conséquence sur un énoncé. La forme abstraite de 1.1 est une généralisation correcte, avec la réserve E2.

## 3. Objections et réponses

| Objection | Réponse | Levée ? |
|---|---|---|
| O1 absorption par 0 | acceptée en partie, ajout sur 6.2 | **en partie** : L0.6 et L0.8 corrigés ; l'ajout sur 6.2 est inexact (E1) |
| O2 idempotence des circuits de P_F, Q_F | ligne scindée | oui |
| O3 restitution sans symétrie | témoins à la main, phrase ajoutée | oui ; 1/2 et 3/4 retrouvés par mon jeu exact |
| O4 coût optimal des tests | « coût de ce procédé », chaîne en n + 1 | oui |
| O5 sens de v | v = variables à au moins une occurrence | oui ; témoin retrouvé (2 affectations contre 1) |
| O6 calculabilité de ρ | phrase en 1.9 et dans les limites | oui |
| O7 multiplicativité nécessaire | Π₃ et applications φ_j | oui ; vérifié à la main |
| O8 phrase de tête de la partie 7 | liste exacte | oui |
| O9 portée en bits | remarques en 1.6 et 7.3 | oui |
| O10 « au plus K » | corrigé | oui |

**Le désaccord sur O1, tranché.**
- *Affirmation du rédacteur.* « Sans absorption, G_F = H ⊕ P_F ⊗ 0 peut différer de H. »
- *Preuve que c'est faux pour G_F défini par l'énoncé.* Q_F = ⊕_{b∈B_F} u_b vaut 0 quand B_F = ∅. Si r ≥ 1, P_F ⊗ 0 = ⊕_{a∈A_F} u_a ⊗ 0 (distributivité, A_F ≠ ∅). Pour chaque a, prenons b ≠ a (il existe, N ≥ 2) : 0 ≤ u_b (L0.1) donne u_a ⊗ 0 ≤ u_a ⊗ u_b ≤ H (L0.2, L0.5). Donc P_F ⊗ 0 ≤ H et G_F = H. Si r = 0, P_F = 1 et 1 ⊗ 0 = 0. L'identité tient sans absorption.
- *Exemple explicite.* T₃ = {0 < 1 < t}, ⊕ = max, 1 neutre, 0 ⊗ 0 = 0, 0 ⊗ t = t, t ⊗ x = t. C'est un semi-anneau commutatif idempotent : mon code vérifie tous les axiomes de l'énoncé sauf l'absorption, qui échoue (t ⊗ 0 = t ≠ 0). Pour F = (x₁) ∧ (), (x₁ ∨ ¬x₂) ∧ () et (x₁)(¬x₁)(), G_F = H en tout point de T₃ et des 38 tables non absorbantes de taille 3 et 4 : 0 violation.
- *Ce que le rédacteur avait de juste.* Le circuit factorisé Q_F = (⊗ des clauses non vides) ⊗ 0 n'égale pas sa somme sans absorption. Témoin trouvé par mon code (codes de `sortie_audit97.txt`) : une table de taille 4 dont l'ordre est la chaîne 0 < 3 < 2 < 1, d'unité 3, avec 0 ⊗ 2 = 2 et 2 ⊗ 2 = 1 ; F = (x₁) ∧ (), z = (Z_{1,0}, Z_{1,1}) = (0, 2). Alors H = 0 ⊗ 2 = 2, le circuit donne Q_F = 2 ⊗ 0 = 2 et G_F = 2 ⊕ (2 ⊗ 2) = 1 ≠ H, alors que la somme donne Q_F = 0 et G_F = 2 ⊕ (2 ⊗ 0) = 2 = H. Dans les 38 tables, le circuit diffère de H en 12 couples (table, formule, point). L'absorption sert donc en 6.1 (circuit de Q_F avec une clause vide), pas en 6.2.
- *Ce que disent les 38 tables du contradicteur.* Elles testaient « F satisfaisable ⇒ G_F ≠ H ». La remarque du rédacteur sur ce point est exacte, mais l'identité qu'il croyait non testée tient. Le contradicteur avait raison sur sa conclusion (« pour les conclusions testées, elle ne sert pas »).
- *Reste ouvert, des deux côtés :* L0.9 et ρ ≥ min(2, ν) sans absorption pour tout n. Mon code ne trouve pas de défaut pour n ≤ 2 dans les 38 tables (même résultat que le contradicteur).

**Remarque du rédacteur sur `sortie_t5.txt`.** La ligne imprime `commutatif ? True` pour les matrices booléennes 2 × 2. L'expression de `t5_hyp.py` (ligne 70) est `not axiomes(S) == [] and any(e[0] == 'mulcomm' ...)`. Elle vaut True quand le contrôle **trouve** un défaut de commutativité. L'étiquette est inversée ; la valeur dit « non commutatif ». Mon code confirme que ce semi-anneau n'est pas commutatif. Le contrôle du contradicteur portait bien sur un semi-anneau non commutatif. **Aucune conclusion de la critique n'en est affaiblie** ; le rédacteur a raison sur l'étiquette, à tort de croire l'indicateur fautif.

## 4. Rejeu indépendant

Commandes, depuis `laboratoire/07_EXPERIMENTS/CYC-0097/audit/` :
- `python3 -I -B audit97.py > sortie_audit97.txt` (24 s ; module `sa_audit.py`) ;
- `cc -O2 -o <scratchpad>/pz4 pz4.c && <scratchpad>/pz4 > sortie_pz4.txt` (1 s).

Toute l'arithmétique est exacte (tables finies, `Fraction`). Le jeu est résolu par un simplexe exact (règle de Bland) sur les ensembles de succès maximaux de tous les arbres adaptatifs, calculés par récursion sur les classes d'entrées.

**Écarts : aucun.** Toutes les valeurs ci-dessous coïncident avec la v2, l'expérience et la critique.

**(i) Six témoins, n = 1 et 2, exhaustif.** Axiomes vérifiés. Irrédondance vérifiée en chaque point, sur tous les b ≠ a.

| S | ν | β | max \|D\| n = 1 | n = 2 |
|---|---|---|---|---|
| 𝔹 | 1 | 1 | 1 | 1 |
| C₃ | 1 | 1 | 1 | 1 |
| 𝔹² | 2 | 2 | 2 | 2 |
| Λ | 1 | 2 | 1 | 1 |
| Π₃ | 2 | 2 | 2 | 2 |
| 𝒫(ℤ₃) | 2 | 3 | 2 | 2 |

**(ii) 𝒫(ℤ₄).**
- ν = 3 ; triplets admissibles parmi 560 : exactement ({0}, {2}, {1, 3}) et ({1}, {0, 2}, {3}) ; aucun quadruplet ; β = 4.
- n = 2 (65 536 points, Python et C, même histogramme) : 62 668, 1 540 et 1 328 points avec \|D\| = 0, 1, 2.
- n = 3 (16 777 216 points, C, exhaustif) : 16 720 936, 34 680 et 21 600. C'est l'histogramme de l'expérience à l'unité près ; maximum 2.
- En plus, par le jeu exact : décision 1/3, 0, 0 et restitution 2/5, 0, 0 pour n = 2 (la v2 les note « non calculé »).

**(iii) Jeux exacts, 𝒵 = S²ⁿ.** J'ai calculé les 72 valeurs (6 semi-anneaux, n = 1 et 2, q = 1 à 3, décision et restitution). Les 72 égalent le tableau de la v2. Dans chacun des 36 cas, on a à la fois décision = (1 − κ_q)/(2 − κ_q), κ_q = C_q/N et restitution = L_q, avec κ_q par programme linéaire et (M_q, M′_q) lus sur les arbres. Tirage demandé (graine 97) :
- décisions : 𝔹² (n = 1, q = 1) = 0 ; Π₃ (n = 2, q = 1) = 1/3 ; Λ (n = 2, q = 3) = 1/5 ;
- restitutions : 𝔹 (n = 2, q = 1) = 3/5 ; 𝔹 (n = 1, q = 2) = 0 ; 𝔹² (n = 2, q = 3) = 0.

**(iv) Fano contre triples (𝔹³, n = 3).** Les 93 parties de taille ≤ 3 sont réalisées comme D(z) par la construction de 3.6, et les points de 𝒵 sont de vrais points de 𝔹³.

| famille | κ₁ | κ₂ | κ₃ | jeu exact q = 1, 2, 3 |
|---|---|---|---|---|
| Fano | 3/10 | 5/9 | 7/9 | 7/17, 4/13, 2/11 |
| triples | 3/10 | 3/5 | 7/8 | 7/17, 2/7, 1/9 |

**(v) 3-SAT, cinq cas dégénérés.** Contrôle en tous les points de 𝔹 et C₃, et de Π₃ si r ≤ 2. Partout G_F = f̂ pour f = 1_{A_F∩B_F}. L'extraction par les circuits rend une solution en exactement v tests ; l'extraction en boîte noire en rend une en exactement r évaluations.
- **Formule vide :** satisfaisable, un point distinguant, 0 test.
- **Clause vide et (x₁) :** insatisfaisable, aucun point distinguant.
- **Tautologie x₁ ∨ ¬x₁ :** \|A ∩ B\| = 2 ; v = 1, r = 2.
- **Variable répétée (x₁ ∨ x₁ ∨ ¬x₂) :** \|A ∩ B\| = 3 ; v = 2, r = 3.
- **Clauses répétées (x₁ ∨ x₂)(x₁ ∨ x₂)(¬x₁) :** \|A ∩ B\| = 1 ; v = 2, r = 5.

**(vi) Témoins des objections.**
- **O1 :** § 3. T₃ et 38 tables ; identité 0 violation, circuit 12 écarts.
- **O3 :** 𝔹, n = 1, 𝒵 = {(0, 1)}, q = 1 : restitution exacte 1/2, L₁ = 1/3, décision 1/2. 𝔹, n = 2, 𝒵 = {point cohérent de 11}, q = 2 : 3/4, L₂ = 3/5, décision 1/2.
- **O5 :** F = (x₀), variables déclarées {x₀, x₁} : 2 affectations satisfaisantes, \|A_F ∩ B_F\| = 1.
- **Non commutatif :** dans les matrices booléennes 2 × 2, le circuit factorisé de P_F pour (x₁ ∨ x₂)(¬x₁) diffère de sa somme en 1 350 points sur 3 000 tirés.

## 5. Formalisation

**Recompilation.** Copie hors du dépôt, binaire `.outils/lean-4.24.0-darwin_aarch64/bin/lean` (SHA-256 `9544be23…b437`, seul noyau de `noyaux.json`), `-DwarningAsError=true`. Code de sortie 0, 1,8 s, 43 lignes `#print axioms` identiques à celles du rapport. Aucune occurrence de `sorry`, `native_decide`, `axiom`, `import` ni `set_option`. Le reçu `journal-lean` (événement 3122) porte la même source (`a93660ec…c342`) et le même binaire, déclaration `Cyc97.SAI.irredondance`, axiomes `propext` et `Quot.sound`.

**Structure.** `SAI` contient les champs de l'énoncé, dont `mul_zero` (absorption) et `mul_comm`. La structure est fidèle à l'énoncé.

**Correspondance des quatre énoncés.**
- **`irredondance`** ↔ lemme 1.1, forme abstraite. La famille est indexée par une liste (répétitions permises, a pas forcément dans l'indice), H quelconque, l'hypothèse ne porte que sur les u_a u_b de ce a. Correspondance exacte avec la forme abstraite de la v2. *Réserve :* la preuve emploie `mul_zero` via `mul_somme` (E2).
- **`localisation`** (et `localisation_objets`) ↔ 2.1, premier point : f̂ ne dépend que de f sur tout p ⊇ D(z). Le second point (dépendance effective en chaque a ∈ D) n'est couvert que par `D_iff`.
- **`borne_cardinal`** ↔ « β(S) ≤ ⌊log₂\|S\|⌋ » : 2^m ≤ longueur d'une liste exhaustive de S, avec égalité décidable. Une liste avec répétitions donne une borne plus faible. Fidèle pour S fini.
- **`prefixe_vivant_iff`** ↔ 2.2, deuxième et troisième tirets, pour une liste E et la somme ⊕_E u à la place de U_p. L'égalité U_p = ⊕_{ext(p)} u_a, le procédé et son compte ne sont pas formalisés. La preuve emploie `mul_comm` (`carre_somme`).
- **Objets** : `H` est la somme sur les couples ordonnés distincts de `masques n`, `uu` le produit des rails dans l'ordre des coordonnées. Fidèles à l'énoncé.

**Axiomes.** `propext`, `Quot.sound`, et `Classical.choice` pour 5 déclarations, tous admis.

**Non formalisé.** L0.6 à L0.9, ν et ρ comme invariants, les cas (a) à (d), 𝒫(ℤ₄), ℤ_max, le circuit de H, le nombre de requêtes, la détermination, et les parties 3 à 7 entières.

**Correspondance — sans objet :** aucune cible figée. Lean atteste un noyau abstrait juste, pas l'énoncé du cycle.

## 6. Portée exacte

**Ce qui est démontré** (niveau 3, avec les errata) :
- les parties 1 à 7 telles qu'énoncées dans la v2, pour le prolongement f̂ fixé de l'énoncé ;
- l'accès est en boîte noire, par évaluations de f̂ en des points de 𝒵.

Le coût est compté en évaluations, en requêtes à f, en tests d'égalité et en opérations de S, **jamais en bits**. Les exemples « ν infini » et « f entière en une évaluation » utilisent des éléments de taille exponentielle.

**Ce qui est calculé.**
- *Exhaustif :* valeurs témoins n ≤ 2 ; 𝒫(ℤ₄) jusqu'à n = 3. La liste des triplets admissibles de 𝒫(ℤ₄) est un fait fini dont dépend la preuve de 1.7.
- *Exhaustif à n fixé, sans énoncé général :* 𝒫(ℤ₅), 𝒫(ℤ₆), 𝒫(ℤ₇).
- *Non exhaustif :* ensembles 𝒵 tirés, formules aléatoires.

**Ce qui est ouvert, déclaré par la v2.**
- ρ(S) intrinsèque, et son calcul pour S fini.
- La non-atteinte de ν dans 𝒫(ℤ₅) et 𝒫(ℤ₇) pour tout n.
- Le coût optimal en tests, et l'optimalité de 7n − 5.
- M_q en forme fermée ; la restitution sans symétrie ; l'adaptativité pour 𝒵 = S²ⁿ.
- L0.9 et ρ ≥ min(2, ν) sans absorption.
- Le cas non commutatif.

**Ce que le résultat ne dit pas.**
- Rien sur un vérificateur qui lit le circuit : le circuit de G_a nomme a.
- Rien sur un autre prolongement que f̂, hors des théorèmes de jeu de 7.0.
- Rien sur les requêtes quantiques.
- Rien sur P contre NP.

L'identité de 3-SAT reprend une difficulté coNP connue de l'équivalence (voir § 7) ; elle ne donne aucun algorithme.

## 7. Antériorité

Les deux dépôts de littérature n'ont ouvert **aucun PDF** ; leurs verdicts reposent sur des résumés et des pages partielles.

**Ce qu'ils permettent d'affirmer :**
- la largeur d'un demi-treillis et 2^largeur ≤ \|S\| sont publiées (Ditor 1984, d'après Notaro 2025, lu en HTML partiel) ;
- le cas transitif κ_q = C_q/N est un corollaire d'une proposition publiée (Scheinerman et Ullman 1997, prop. 1.3.4, connue par citation seulement) ;
- l'argument de l'aiguille est celui de Fortnow et Sipser 1988 ;
- la difficulté coNP de l'équivalence avec le codage à deux rails et le prolongement sans masque est dans Bloniarz, Hunt et Rosenkrantz 1984 (lu en texte intégral selon la fiche du masque, avant ce cycle ; non relu ici) ;
- la condition de ν sur des singletons est celle des ensembles sans progression de trois termes (Salem et Spencer 1942 ; Behrend 1946).

**Ce qu'ils ne permettent pas d'affirmer :** qu'un énoncé du cycle est nouveau. Le masque, ν, la non-atteinte dans 𝒫(ℤ₄), la valeur exacte de la décision et de la restitution, et la région (c, s) sont « non retrouvés », ce qui ne veut pas dire nouveaux. Aucune affirmation ne peut recevoir `etabli` (pas de référence publiée lue pour l'énoncé exact) ni `reproduit`. **Statut qui convient : `candidat`** pour les résultats démontrés ici ; `refute` pour les trois énoncés réfutés.

## 8. Niveau proposé

**Niveau 3.**
- *Démonstration complète en langage mathématique :* oui pour les sept parties, aux réserves déclarées près ; les parties non résolues sont nommées comme telles et ne sont pas revendiquées.
- *Revue :* critique indépendante, réponse, version 2, et cet audit, avec un rejeu exact.
- *Portée précisée :* § 6.
- Les faits finis utilisés dans les preuves (triplets de 𝒫(ℤ₄)) sont exhaustifs et retrouvés par quatre programmes, dont celui de l'audit.

**Niveau 4 exclu.** Aucune cible Lean n'a été figée pendant les phases 1 à 5. La règle de `QUALITY_GATES.md` réserve le niveau 4 à une proposition figée avant la démonstration et rapprochée par l'auditeur. Le développement Lean, compilé et sain, n'est qu'une pièce de niveau 3 sur un noyau d'ordre. Un futur niveau 4 demanderait un nouveau cycle, avec une cible figée d'avance : par exemple la borne \|D(z)\| ≤ ν(S) et la valeur (1 − κ_q)/(2 − κ_q), qui demande un modèle d'arbres de décision.

## 9. Affirmations proposées

Voir la section « Affirmations proposées » en fin de rapport.

## 10. Errata et corrections

### Errata à joindre à la v2

**E1 · L'identité de 3-SAT n'emploie pas l'absorption par 0.**
- « Ce qui change », premier tiret : « et dans l'identité de 3-SAT quand F a une clause vide » → « et dans l'égalité du circuit factorisé de Q_F à sa somme quand F a une clause vide (6.1) ».
- « Où sert l'absorption par 0 » : « et l'identité 6.2 quand F a une clause vide (P_F ⊗ 0 = 0) » → « et le circuit factorisé de Q_F quand F a une clause vide (6.1) ; l'identité 6.2 ne l'emploie pas ».
- 6.2, puce « *Absorption* » : la remplacer par « Si B_F = ∅, P_F ⊗ 0 ≤ H sans absorption : pour r ≥ 1, u_a ⊗ 0 ≤ u_a ⊗ u_b ≤ H pour un b ≠ a (L0.1, L0.2, L0.5) ; pour r = 0, P_F = 1 et 1 ⊗ 0 = 0. »
- Tableau, ligne « 6.2 identité, 6.3 certificat », colonne « 0 absorbant » : « oui (clause vide) » → « — ». Les lignes 6.1 restent « oui (clause vide) ». Témoin : la table de taille 4 du § 3.

**E2 · Lemme 1.1 et famille vide.**
- 1.1, phrase « ni la commutativité, ni la forme produit des u_b, ni l'absorption par 0 ne servent » → « ni la commutativité ni la forme produit des u_b ne servent ; l'absorption ne sert que si la famille des b ≠ a est vide, et ce cas se traite sans elle : u_a ≤ 0 donne u_a = 0 et u_a² = 0 ⊗ 0 = 0 ≤ h (L0.6). La preuve Lean, elle, emploie `mul_zero`. »
- Même remarque pour « ν ≤ β » (famille d'un seul élément).

**E3 · Note pour la confrontation** (pièce figée, à ne pas modifier) : les empreintes de `exploration-a` et `exploration-c` sont échangées dans son tableau « Pièces ouvertes ».

### Corrections à porter à la fiche du masque

| Ligne | Phrase actuelle | Phrase corrigée |
|---|---|---|
| 71 | « H a un circuit de 7n − 5 portes. » | « H a un circuit de 7n − 5 portes pour n ≥ 2 (une porte pour n = 1). » |
| 73 | « Donc \|A(z)\| ≤ β(S) : 1 pour une chaîne, K pour K chaînes séparantes, ⌊log₂\|S\|⌋ si S est fini. » | « Donc \|A(z)\| ≤ ν(S) ≤ β(S) : au plus 1 pour une chaîne, au plus K pour K applications additives séparantes vers des chaînes, au plus ⌊log₂\|S\|⌋ si S est fini. ν n'est pas toujours atteint (𝒫(ℤ₄) : ν = 3, au plus 2 témoins), β non plus (Λ, 𝒫(ℤ₃)) (CYC-0097). » |
| 78 | « Ces objets ont une taille O(r). » | « Ces objets ont une taille O(r + m), m clauses (clauses vides comprises). » |
| 117 | « Hors des semi-anneaux séparés par des chaînes, la valeur peut ne pas déterminer f sur A(z). » | « Hors des semi-anneaux séparés par des morphismes (qui respectent ⊕ et ⊗) vers des chaînes, et des treillis distributifs, la valeur peut ne pas déterminer f sur A(z). Des applications seulement additives ne suffisent pas : Π₃ (CYC-0097). » |
| 118 | « Avec des chaînes séparantes, toute f coûte \|A(z)\| requêtes. » | « Avec des morphismes séparants vers des chaînes, toute f coûte \|A(z)\| requêtes. » |
| 123 | « Hypothèses : idempotence, distributivité et test d'égalité exact dans S. Ni ordre total, ni commutativité, ni finitude. » | « Hypothèses : idempotence, distributivité et test d'égalité exact dans S ; ni ordre total ni finitude. La scission n'utilise pas la commutativité, mais le coût en O(r + m) opérations passe par les circuits factorisés de P_F et Q_F, qui la demandent (faux dans les matrices booléennes 2 × 2). Sans commutativité, l'extraction en boîte noire sur G_F tient en r évaluations (CYC-0097). » |
| 125 | « **Coût en opérations.** O(r) opérations de S et exactement v tests d'égalité. » | « **Coût en opérations.** O(r + m) opérations de S et exactement v tests d'égalité, v comptant les variables qui ont au moins une occurrence ; commutativité requise. » |

### Corrections à porter à la fiche de l'erreur optimale

| Ligne | Phrase actuelle | Phrase corrigée |
|---|---|---|
| 42 | « min(N, q) ≤ C_q ≤ min(N, qβ(S)) quand 𝒵 contient le cube. » | « min(N, q) ≤ C_q ≤ min(N, qν(S)) ≤ min(N, qβ(S)) quand 𝒵 contient le cube. » |
| 63 | « C'est le cas quand des morphismes vers des chaînes séparent S. » | « C'est le cas quand des morphismes (qui respectent ⊕ et ⊗) vers des chaînes séparent S, et dans un treillis distributif. Sous la symétrie seule, la valeur exacte est L_q, en (M_q, M′_q), et peut dépasser (N − C_q)/(N + 1) : Π₃, n = 2, q = 1, 3/5 contre 2/5. Sans symétrie, même max(L_q, ε*) n'est pas la valeur (CYC-0097). » |
| 95 | « … la valeur de la restitution. » | « … une minoration de la restitution, qui n'en est la valeur que sous la symétrie et quand la réponse désigne le témoin. » |
| 110 | « Ces contrôles donnent C_q ; la valeur du jeu repose sur la preuve, faute de solveur linéaire. » | « Ces contrôles donnent C_q. Les valeurs exactes du jeu ont depuis été calculées sur tous les arbres adaptatifs par trois programmes indépendants (CYC-0097), qui les confirment. » |
| 128 | « Il n'avait ni la valeur exacte, ni la condition de symétrie, ni la valeur de la restitution, ni la région (c, s). » | « Il n'avait ni la valeur exacte, ni la condition de symétrie, ni la minoration de la restitution, ni la région (c, s). » |

### Corrections à porter au rapport O

| Endroit | Phrase actuelle | Phrase corrigée |
|---|---|---|
| Bilan du carnet (ligne 27) | « ni la valeur de la restitution » | « ni la minoration de la restitution » |
| Théorème 1, point 1 | « H a un circuit de 7n − 5 portes. » | « … pour n ≥ 2. » |
| Théorème 1, point 3 | « \|A(z)\| ≤ β(S) » | « \|A(z)\| ≤ ν(S) ≤ β(S) » (ν défini comme au cycle CYC-0097) |
| Théorème 1, point 8 | « en O(r) opérations de S et exactement v tests d'égalité (r occurrences, v variables) » | « en O(r + m) opérations de S, par les circuits factorisés (commutativité), et exactement v tests d'égalité (v variables qui ont au moins une occurrence) » |
| Preuve 8, dernière phrase | « Hypothèses utilisées : idempotence, distributivité, test d'égalité exact. » | « Hypothèses utilisées : idempotence, distributivité, test d'égalité exact ; la commutativité pour le coût, qui passe par les circuits factorisés de P_F. » |
| Proposition 3, point 2 | « C'est le cas quand des morphismes vers des chaînes séparent S. » | « … des morphismes qui respectent ⊕ et ⊗ … Sans injectivité, sous la symétrie, la valeur est L_q (CYC-0097). » |
| § 9, dernière phrase | « La valeur du jeu κ_q n'a pas été recalculée par programme linéaire, faute de solveur : elle repose sur la preuve. » | Ajouter : « Recalculée depuis par trois programmes indépendants (CYC-0097) : conforme. » |

## 11. Faiblesses de procédure

1. **Une seule famille de modèles.** Tous les intervenants du cycle sont des agents Claude Opus 5.5 ; O était un modèle Claude d'une autre gamme. Les concordances sont indépendantes par le contexte et par le code, pas par la famille. Avant toute communication extérieure, une relecture d'une autre famille devrait porter d'abord sur 1.7 (𝒫(ℤ₄)) et sur les parties 3 et 4.
2. **La direction est l'auteur d'une pièce consolidée.** La fiche du masque est une consolidation de la direction, et le cycle la consolide à son tour. La fiche de l'erreur optimale et le rapport O ont eu un seul lecteur avant ce cycle. Le cycle donne leur première revue indépendante.
3. **Aucun PDF ouvert.** L'antériorité repose sur des résumés et des citations, et sur une lecture de BHR antérieure au cycle, non relue.
4. **Cible Lean non figée.** Elle exclut le niveau 4. La fiche du masque proposait pourtant une cible (section « Cible Lean à figer avant toute preuve ») ; elle n'a pas été figée par `figer-cible`.
5. **Pièces non déposées.** La v2 et la réponse ne sont pas au registre ; leurs empreintes, ci-dessus, sont le seul lien avec le cycle.
6. **Lecture de la v1 seulement** par le contradicteur et le formaliseur, comme prévu. La v2 n'a pas reçu de contre-lecture autre que cet audit.
7. **Écart de forme** dans la confrontation (E3).

## Texte validé

`laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md`, SHA-256 `a940d057cf59928405de596aeaa18fa083e0e090b81c674a4cbf4099a7fa1cfa`, **avec les errata E1 et E2 de cet audit**. La v1 (`007d7038…7ab8`, dépôt `demonstration`) reste la pièce figée d'origine.

## Niveau proposé

**Niveau 3** pour l'énoncé du cycle : démonstration complète des parties 1 à 7, revue, portée précisée, errata E1 et E2. Les parties ouvertes (ρ intrinsèque, coût optimal des tests, restitution sans symétrie, cas sans absorption ou non commutatif) ne sont pas revendiquées. **Niveau 4 exclu** : aucune cible figée. Résultat local sur un prolongement en boîte noire, sans conséquence pour P contre NP.

## Affirmations proposées

À inscrire par la direction ; je n'ai rien écrit au registre.
- **Pièces communes :** v2 (`a940d057…1cfa`), `depot:CYC-0097/critique`, `depot:CYC-0097/experience`, `depot:CYC-0097/audit`.
- **Relectures :** origine `interne`.
- **Convention commune** des énoncés A1 à A8 : S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, ⊕ idempotent ; n ≥ 0, N = 2ⁿ. Les objets u_a, H, f̂, G_a et D(z) = {a : G_a(z) ≠ H(z)} sont ceux de l'énoncé figé de CYC-0097. ν(S) est la taille maximale d'une famille y₁, …, y_m avec yᵢ² ≰ ⊕_{j≠k} y_j y_k pour tout i ; β(S) celle d'une famille irrédondante. L'accès à f se fait par évaluations de f̂ en des points d'un ensemble 𝒵 ⊆ S²ⁿ.

| # | Énoncé | Statut | Justification et pièces |
|---|---|---|---|
| A1 | **Borne.** Pour tout S, tout n et tout z ∈ S²ⁿ : \|D(z)\| ≤ min(N, ν(S)), 1 ≤ ν(S) ≤ β(S), et β(S) ≤ ⌊log₂\|S\|⌋ si S est fini. Si l'ordre naturel est total, \|D(z)\| ≤ 1, atteint en tout point cohérent. S'il existe K applications qui respectent ⊕, vers des ensembles totalement ordonnés où ⊕ est le maximum, et qui séparent S, alors \|D(z)\| ≤ min(N, K), atteint dans 𝔹^K pour tout n. Pour tout s ≥ 2, un semi-anneau de taille s atteint min(N, ⌊log₂ s⌋). sup_{n,z} \|D(z)\| = ν(S) si ν(S) ≤ 2 ou si S est un treillis distributif. | `candidat` | v2 §§ 0, 1.1 à 1.6 ; audit §§ 2.2, 4 (i) ; Lean `irredondance`, `admissible_irredondante`, `borne_cardinal` (noyau abstrait) ; `depot:CYC-0097/source-lean`. La largeur et 2^β ≤ \|S\| sont dans Ditor 1984 (non lu) ; l'étape propre (irrédondance des indices distingués) n'est pas retrouvée. |
| A2 | **Non-atteinte de ν.** Dans 𝒫(ℤ₄) (réunion, somme de Minkowski), ν = 3, et pour tout n ≥ 1 et tout z, \|D(z)\| ≤ 2, valeur atteinte. Dans Λ = 𝔹[ε]/(ε²), ν = 1 < β = 2 ; dans 𝒫(ℤ₃), ν = 2 < β = 3. | `candidat` | v2 § 1.7, 1.6 ; preuve pour tout n, appuyée sur un fait fini exhaustif (2 triplets admissibles sur 560, aucun quadruplet sur 1 820) retrouvé par C, l'expérience, le contradicteur et l'audit ; n = 3 exhaustif (16 777 216 points) par l'expérience, le contradicteur et l'audit (`sortie_pz4.txt`). Dépend de A1. |
| A3 | **Réfuté :** « pour tout semi-anneau S de la convention, sup_{n,z} \|D(z)\| = ν(S) » (conjecture de l'exploration A, CYC-0097). | `refute`, cause `contre-exemple` | Témoin : 𝒫(ℤ₄), ν = 3 et sup = 2 (A2). Ce qui reste : égalité si ν ≤ 2 et dans les treillis distributifs ; égalité observée dans 𝒫(ℤ₆) (n ≤ 3). Réexamen : une caractérisation des S où ν est atteint. Dépend de A2. |
| A4 | **Une évaluation.** Pour tout S, z et f : f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)², et f̂(z) dépend de f(a) pour chaque a ∈ D(z). Le nombre de requêtes à f nécessaires et suffisantes au pire cas déterministe pour calculer f̂(z) vaut \|D(z)\|. D(z) se calcule sans requête par la descente dans l'arbre des préfixes, en exactement 1 + 2Σ_{k<n} \|π_k(D(z))\| ≤ 1 + 2n\|D(z)\| tests d'égalité si D(z) ≠ ∅ (1 sinon) ; tout procédé par tests d'égalité qui rend D(z) en fait au moins n + 1 au pire cas (n ≥ 1). f̂(z) détermine f sur D(z) pour toute f si et seulement si u_a² ≰ H ⊕ ⊕_{b∈D(z)∖{a}} u_b² pour tout a ∈ D(z) ; c'est vrai sous des morphismes séparants (⊕ et ⊗) vers des chaînes et dans les treillis distributifs, faux dans Π₃ (n = 1, z = ({0}, {1})) alors que Π₃ est séparé par trois applications additives vers une chaîne. | `candidat` | v2 § 2 ; audit § 2.3 ; Lean `localisation`, `localisation_objets`, `prefixe_vivant_iff` (formes abstraites) ; expérience E3. |
| A5 | **Décision.** Pour tout S, tout 𝒵 ⊆ S²ⁿ et tout q ≥ 0, l'erreur optimale au pire cas d'un algorithme adaptatif et aléatoire à au plus q évaluations, pour distinguer f ≡ 0 des δ_a, vaut (1 − κ_q)/(2 − κ_q), avec κ_q = max_λ min_a λ(U ∋ a) sur les lois λ sur les réunions d'au plus q ensembles D(z), z ∈ 𝒵. Elle est atteinte par un algorithme non adaptatif. Si 𝒵 est stable par l'échange des deux rails de chaque coordonnée, κ_q = C_q/N, C_q étant la taille maximale d'une telle réunion. Sans cette stabilité, ni C_q ni (κ₁, taille maximale des D(z)) ne déterminent l'erreur : dans 𝔹³, n = 3, q = 2, deux familles de même κ₁ = 3/10 et de même taille maximale 3 donnent 4/13 et 2/7. Un algorithme déterministe a l'erreur 0 ou 1. | `candidat` ; la réduction κ_q = C_q/N sous transitivité est un corollaire de Scheinerman et Ullman 1997, prop. 1.3.4 (connue par citation, non lue) | v2 § 3 ; audit § 4 (iii), (iv) ; expérience E5, E6 ; critique (400 familles). Vaut pour tout prolongement avec son propre D(z) (v2 § 7.0). |
| A6 | **Restitution.** Même cadre, la réponse devant être a sur δ_a et « aucun » sur f ≡ 0. Pour tout 𝒵, l'erreur optimale ε_R(q) vérifie ε_R(q) ≥ L_q ≥ (N − C_q)/(N + 1) et ε_R(q) ≥ (1 − κ_q)/(2 − κ_q), où L_q = (N − M_q)/(N + 1) si M′_q = M_q + 1, et (N − M_q)/N si M′_q = M_q (M_q, M′_q : maxima du nombre de δ_a restitués par un arbre déterministe, respectivement parmi ceux qui rendent « aucun » sur f ≡ 0 et parmi tous). Si 𝒵 est stable par l'échange des rails, ε_R(q) = L_q. Si de plus a ↦ G_a(z) est injective sur D(z) pour tout z ∈ 𝒵, ε_R(q) = (N − C_q)/(N + 1). Sans stabilité, il existe 𝒵 avec ε_R(q) > max(L_q, (1 − κ_q)/(2 − κ_q)) (𝔹, n = 2, 𝒵 = {point cohérent de 11}, q = 2 : 3/4). L'adaptativité peut abaisser l'erreur de restitution : dans Π₃, n = 2, pour un 𝒵 stable de 8 points (translatés d'un point à collision et points cohérents), 1/5 en adaptatif contre 2/5 en non adaptatif à q = 2. | `candidat` | v2 § 4 ; audit §§ 2.5, 4 (iii), (vi), exemple 4.7 ; expérience E7. Dépend de A5. |
| A7 | **Version interactive.** Pour un vérificateur probabiliste à au plus q évaluations de g ∈ {H} ∪ {G_a} en des points de 𝒵, dialoguant en un nombre quelconque de tours avec un prouveur sans borne de calcul, les couples (complétude c, erreur de sûreté s) réalisables sont exactement ceux avec s ≥ c(1 − κ_q) ; un vérificateur sans prouveur les réalise tous. | `candidat` ; la nécessité reprend l'argument de Fortnow et Sipser 1988 | v2 § 5 ; audit § 2.6. Dépend de A5 (définition de κ_q). Ne vaut pas pour un vérificateur qui lit le circuit. |
| A8 | **3-SAT.** Pour toute formule F de l'énoncé (r occurrences, m clauses, v variables qui ont au moins une occurrence) : G_F = f̂ pour f l'indicatrice de A_F ∩ B_F, identiquement et sans commutativité ; A_F ∩ B_F est en bijection avec les affectations satisfaisantes des v variables. Donc F est insatisfaisable si et seulement si G_F = H, comme polynômes, comme fonctions sur S^{2r} pour tout S de la convention, ou aux points cohérents. P_F, Q_F et G_F ont des circuits de 2r − 1, 4m₂ + 9m₃ + m − 1 et 9r + 4m₂ + 9m₃ + m − 5 portes (r ≥ 2, m ≥ 1), construits en temps linéaire. D'un z avec G_F(z) ≠ H(z), on extrait une affectation satisfaisante en exactement v tests d'égalité et O(r + m) opérations par les circuits, ou en r évaluations de G_F, r tests et O(r²) opérations en boîte noire sans commutativité. Ces énoncés valent pour la formule vide, la clause vide, les clauses tautologiques, les variables répétées et les clauses répétées. | `candidat` ; la difficulté coNP de l'équivalence avec codage à deux rails est publiée (Bloniarz, Hunt et Rosenkrantz 1984), pas le masque ni l'extraction | v2 § 6 avec l'erratum E1 ; audit §§ 2.7, 3, 4 (v) ; expérience E8. Dépend de A4 (localisation pour le certificat). |
| A9 | **Réfuté :** « les circuits factorisés de P_F (produit sur les variables) et de Q_F (produit sur les clauses) égalent leurs sommes, et l'extraction en O(r) opérations et v tests vaut sans commutativité de ⊗ » (fiche du masque, « Portée » ; rapport O, théorème 1, point 8). | `refute`, cause `hypothese-trop-faible` | Témoin : matrices booléennes 2 × 2, F = (x₁ ∨ x₂)(¬x₁) : le circuit factorisé de P_F diffère de sa somme en 1 350 points sur 3 000 (audit § 4 vi ; aussi l'exploration B et le contradicteur). Ce qui reste : identité, certificat et extraction en boîte noire en r évaluations, sans commutativité. Réexamen : un circuit polynomial non commutatif de P_F et Q_F. |
| A10 | **Réfuté :** « si 𝒵 est stable par l'échange des rails, l'erreur optimale de restitution vaut (N − C_q)/(N + 1) » (lecture de la fiche de l'erreur optimale, qui donne « la valeur de la restitution »). | `refute`, cause `contre-exemple` | Témoin : Π₃, 𝒵 = S²ⁿ, n = 2, q = 1 : valeur exacte 3/5, contre 2/5 ; n = 1, q = 1 : 1/3 contre 0 (audit § 4 iii ; expérience E7). Ce qui reste : minoration pour tout 𝒵 ; égalité sous injectivité. Réexamen : aucun, la valeur exacte est A6. Dépend de A6. |

**Dépendances à déclarer** (`affirmations.py dependre`) :
- A2 dépend de A1 ; A3 de A2 ;
- A6 et A7 dépendent de A5 ;
- A8 dépend de A4 ;
- A10 dépend de A6.

**Mémoire des échecs.** A3, A9 et A10, avec leurs témoins, causes, restes et conditions de réexamen ci-dessus.

## Coût mesuré

Temps réels mesurés sur la machine du carnet.

| Commande | Temps réel |
|---|---|
| `python3 -I -B audit97.py` (sections i à vi, 4.7, non commutatif) | 24 s |
| `pz4` (𝒫(ℤ₄), n = 2 et 3, exhaustif) | 1,0 s |
| `lean -DwarningAsError=true Noyau.lean` (copie) | 1,8 s |

- Tokens : **non mesurés**.
- Appels à `labo.py` : `lire`, `statut` et `journal`, en lecture, avant le dépôt.

## Références

- Ditor 1984 et Notaro 2025 : largeur d'un demi-treillis, d'après le dossier de littérature ; non lus par l'audit.
- Scheinerman et Ullman 1997, proposition 1.3.4 : connue par citation ; non lue.
- Fortnow et Sipser 1988 : argument de l'aiguille ; non relu.
- Bloniarz, Hunt et Rosenkrantz 1984 : réduction de l'équivalence ; lu par la direction avant le cycle selon la fiche du masque ; non relu.
- Salem et Spencer 1942 ; Behrend 1946 : ensembles sans progression de trois termes, d'après la seconde recherche ; non lus.

Contrôle bibliographique : `verifier_bibliographie.py` avec les deux registres d'attente du cycle (`2026-12-15-cyc97-litterature.csv`, `2026-12-15-cyc97-recherche-c.csv`) sur ce fichier : 7 citations repérées, 7 présentes, 0 manquante.
