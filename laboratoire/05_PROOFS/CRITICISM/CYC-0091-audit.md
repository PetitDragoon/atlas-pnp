# CYC-0091 · Audit (phase 8) : degré du Nullstellensatz de la 3-coloration des Mycielski généralisés, pont vers Tseitin et cadre d'Euler

Auditeur (agent Claude, modèle claude-opus-5-5, contexte neuf), 8 décembre 2026. Je n'ai écrit aucune pièce du cycle : ni exploration, ni démonstration, ni expérience, ni critique, ni formalisation. J'ai lu en entier `QUALITY_GATES.md`, l'énoncé figé, les notes de la direction, la démonstration déposée (v1), la critique, la réponse du rédacteur, la version corrigée (v2), le rapport d'expérience, la formalisation et `Pont.lean`, et la confrontation. J'ai comparé v1 et v2 par `diff`. J'ai consulté les sorties des programmes de A, B, C, du rédacteur, de l'expérimentateur et du contradicteur, sans exécuter ni importer leur code. J'ai relu dans l'extraction locale de Buss, Grigoriev, Impagliazzo et Pitassi 2001 (BGIP) le théorème 6, la définition d-laurentienne, le théorème 10, la proposition 11 et les lemmes 12 à 14 (p. 13 à 17 de l'extraction). Mon code est neuf, en Python 3 (bibliothèque standard) et en C, dans [`07_EXPERIMENTS/CYC-0091/audit/`](../../07_EXPERIMENTS/CYC-0091/audit/) : il vérifie terme à terme les deux certificats rationnels de degré 7 de l'expérience et recalcule le degré NS de Tseitin sur le dual pour quinze couples, dont G*_{4,3}. J'ai recompilé `Pont.lean` avec le noyau fixé, sur une copie hors du dépôt. Aucune opération git, aucun téléchargement, aucune requête réseau, aucune installation, aucun code tiers. `labo.py` n'a été appelé qu'en lecture (`journal`).

## Questions et réponses

**Les résultats démontrés de la v2 tiennent-ils ?** Oui. J'ai relu à la main chaque preuve de la chaîne : pont vers Tseitin (6.1 à 6.4), lemme de coupe, caractérisation d_NS(Ts₂(G*)) = 4 + W, proposition 7.2 réparée, Q1-c, Q1-d, question 2, B1, δ(t) et lemme 0.3 bis. Je n'ai trouvé aucune erreur qui change un énoncé. En revanche, la v2 n'a pas intégré l'expérience, et plusieurs statuts y sont périmés. Le plus important : G_{4,3} a une réfutation **entière** de degré 7, de constante 108, que j'ai vérifiée terme à terme avec mon propre code. Donc d_NS(G_{4,3}) ≤ 7 sur tout corps de caractéristique ≠ 2, 3, ℚ compris, et non 8.

**Quel niveau ?** Niveau 3 pour les résultats démontrés du tableau final, avec pour texte validé la v2 (SHA-256 `eddc2c32…`) corrigée par l'errata de la section 6. Niveau 3, comme fait fini, pour d(G_{4,3}) = 7 sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}. Le majorant y est un certificat vérifié par trois programmes, dont le mien. Le minorant est un calcul exhaustif mené par trois ou quatre programmes concordants. Le niveau 4 est exclu : aucune cible Lean n'a été figée.

**Quelle décision recommander ?** Poursuivre au niveau 3, en consignant la v2 et l'errata de cet audit comme corrections mineures, sans cycle de révision. Il faut aussi clore la transformation T1 sur cette famille, au titre de l'issue (a) du critère d'arrêt. La question 1 reste ouverte, réduite au lemme L_𝒫(d) ou à R_p(c). C'est un résultat local sur une famille de graphes et un système de preuve fixé : il ne dit rien de direct sur P contre NP.

## Ce que le carnet savait déjà

Requêtes du 8 décembre 2026, depuis la racine du projet :
- par les mots, `python3 -B memoire.py mots "Mycielski Tseitin certificat"` : deux fiches, le blocage « une borne qui tombe quand le système monte d'un cran » et la fiche du cycle 87 ;
- par les mots, `memoire.py mots "réfutation degré 7 G_{4,3}"` : la fiche du cycle 87 en tête, puis le cadrage T1, le blocage T3, et des fiches sans rapport (famille OpenAI 113, cas nº 16, veille pequalnp sur les circuits, deux fiches ETH) ;
- par le sens, `mots_sens.py --index ~/.cache/second-cerveau/pnp -k 6 "Un certificat entier de degré 7 réfute-t-il la 3-coloration de G_{4,3} sur ℚ, et que vaut le degré sur 𝔽₃ ?"` : la fiche du cycle 87 (section « Liaisons ») au rang 1, puis le blocage T3, le cadrage T1 (« Du corps 𝔽_p à ℚ »), la fiche « le degré du certificat croît avec le cercle » (hors cycle, sur une autre famille), la famille OpenAI 157 et le concept « Transporter un résultat » ;
- par le sens, `… "Le degré du Nullstellensatz de Tseitin sur le dual d'une quadrangulation se calcule-t-il par un chemin de bascules de faces ?"` : la fiche du cycle 87, le blocage T3 (« Conditions de réexamen »), la fiche « méthode polynomiale », le cadrage T1, les familles OpenAI 068 et 306. Aucune ne contient de caractérisation de ce degré.

J'ai lu en entier la fiche du cycle 87. Elle donne G_{4,3} ≥ 6 modulo deux grands premiers, d_NS^ℚ(G_{1,1}) = 4, la monotonie au niveau 2 et le lemme L(d) ouvert. Elle note aussi que des familles de degré linéaire existent déjà pour la coloration (Lauria 2017), et que l'intérêt de la famille tient à la séparation des caractéristiques, non à la borne. Le carnet ne contient ni la valeur 7 de G_{4,3}, ni aucun certificat de degré 7, ni aucun calcul du degré de Tseitin sur un dual de surface. Les requêtes des autres intervenants (dans leurs pièces) n'ont rien trouvé de plus.

## Pièces examinées

Empreintes recalculées le 8 décembre 2026 et comparées au journal (`labo.py journal CYC-0091`). Les huit pièces déposées coïncident avec leurs événements.

| Pièce | SHA-256 | Journal |
|---|---|---|
| `01_PROBLEM/cycle-0091/spec.md` | `82ae8c036c5c92d2222ebc645a09300d0f36921eda4b2b4b6355c9e897377527` | 2908, identique |
| `01_PROBLEM/cycle-0091/carte.md` | `b4730a5fe592f34d1cadd9233565f3931c16eb975d24db138b9575683549f80d` | 2913, identique |
| `01_PROBLEM/cycle-0091/notes-direction.md` | `db133ddd1a411feef072b486e6aae6c7ffb9ca59ed48ab3ce88e588ee2b32a37` | non déposé |
| `03_EXPLORATION/CYC-0091-confrontation.md` | `384116e312e42e7fb4d3d1e801ab98d0f2673c9da73cf9d837ee2c147eb18baa` | 2960, identique |
| `05_PROOFS/DRAFTS/CYC-0091.md` (v1, déposée) | `ca7ad7bdfb16678902b6b1ac53b7ec85536a0478280f0f2455a460e4ec54d58f` | 2963, identique |
| `05_PROOFS/DRAFTS/CYC-0091-v2.md` (**texte validé**, avec l'errata § 6) | `eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b` | non déposé |
| `05_PROOFS/CRITICISM/CYC-0091-critique.md` | `0aa32819efd976878fc62edfb2b9a6af20923dcb71ae87e0b0975b8db06515ed` | 2966, identique |
| `05_PROOFS/CRITICISM/CYC-0091-reponse.md` | `b614184ba22835b32dacb8df4e28d9741a84cf9ee2dd9cca3139178eb95b59d5` | non déposé |
| `07_EXPERIMENTS/CYC-0091/experience.md` | `c5bf24415ecf57f29d9ef37c026fd81394f0cdcd7877d6c33b37e6fcd16e270b` | 2964, identique |
| `07_EXPERIMENTS/CYC-0091/experience/sorties/cert_G43_Q_d7.txt` (certificat vérifié) | `2f1a05b93dcac279041b189220385cddab5e182e6eea52389b14bb46da5fef31` | — |
| `06_LEAN/CYC-0091/Pont.lean` | `ece70825e06f9b3588d92449cb869dcc795f406fa95c674e9b2d27a2a8adaefc` | 2967, identique |
| `06_LEAN/CYC-0091/formalisation.md` | `33afedfc1d67fa0613985e0db08b0fb80163dbb2055ba7be41f9443b7a5779d5` | 2969, identique |
| `audit/verif_certificat.py` (auditeur) | `3ea7e8f1401a05ae02d1b6369b3d3fc15ad035d7ce9e2445c7edaf77aca566a8` | — |
| `audit/ts_audit.c` et `audit/balayage.sh` (auditeur) | `0316d8fa…d11937` et `e37c0691…2966d51` | — |

**Différences entre v1 et v2** (`diff` relu, 101 lignes modifiées). Elles se limitent aux onze changements annoncés en tête de la v2 : O1 (phrase de tête, § 3), O2 (proposition 7.2 et § 7.4), O3 (§ 6.3), O4 (proposition 5.3), O5 (remarque 4.3), O6 (lemme 0.3 bis, proposition 8.1), et les remarques du formaliseur (§ 5.3, lemme 6.3). Il s'y ajoutent les statuts du § 3 et du § 8.4, le nouveau calcul de Tseitin du § 6.4 et le coût. Aucune valeur démontrée ne change.

## 1. Hypothèses et correspondance avec l'énoncé figé

- **Objets.** La v2 reprend exactement le graphe, le codage booléen (B), (S), (U), (A) et la définition du degré NS de l'énoncé (deg(g_p·p) ≤ d). Mon code reconstruit G_{k,r} depuis l'énoncé (n(2r + 2) arêtes, contrôlé) et les faces depuis le § 5.1. Il vérifie que chaque face est un 4-cycle du graphe et que chaque arête est dans exactement deux faces distinctes (`ts_audit.c`, quinze couples).
- **Réponses aux questions.**
  - *Question 1* : pas de réponse. La v2 donne une réduction exacte à un lemme nommé, L_𝒫(d) (proposition 8.1), et un renforcement conditionnel, R_p(c). L'énoncé admet ce type de réponse.
  - *Question 2* : démontrée, et même une équivalence (corollaire 1.3).
  - *Question 3* : majorants seulement.
  - *Question 4* : valeurs exactes, dont G_{4,3} = 7 sur trois corps ; 𝔽₃ reste indécidé pour G_{4,3}.
- **Hypothèses ajoutées.**
  - k ≥ 2 pour B1, explicite depuis O1.
  - Faits du cycle 87 admis à leur niveau : (F4) et (F5) au niveau 3, et 4r + 7.
  - Le théorème de finitude uniforme des structures o-minimales (van den Dries 1998), cité de mémoire pour N2.

  Toutes sont déclarées dans le texte.

## 2. Relecture des preuves de la chaîne (v2)

### 2.1 Théorème 6.2 (d_col ≤ 2·d_Ts, NS et PC, constante 0) et lemme 6.1 — juste

- *Charges.* La référence d'une arête est le sens de sa première face. Une arête cohérente est parcourue une fois contre la référence, une incohérente zéro fois. Donc Σ c_Q = n(2r − 1), impair (théorème 5.1).
- *Annulation de π_Q(σ).* Sur une coloration propre d'un 4-cycle, les quatre pas ±1 ont une somme ≡ 0 (mod 3) et de valeur absolue ≤ 4 : elle vaut 0, donc il y a deux pas montants. Une arête parcourue contre la référence a pour pas montant 1 − σ_e, par E1. D'où Σ_{∂Q} σ_e ≡ 2 + c_Q ≡ c_Q (mod 2), et π_Q(σ) = 0.
- *Degrés.* σ_e est à valeurs dans {0, 1} sur toute coloration de ses deux extrémités, propre ou non. Le lemme 0.4 donne σ_e² − σ_e ∈ I₄ et π_Q(σ) ∈ I₈. Les facteurs sont 4 = 2·2 et 8 = 2·4 : la substitution double exactement le degré de chaque axiome. En NS, deg(g_i(σ)·certificat de a_i(σ)) ≤ 2(deg g_i + deg a_i) ≤ 2d. En PC, une multiplication par t_e devient deux multiplications par une variable et une somme, et les axiomes se dérivent en degré 8 ≤ 2d.
- *Portée.* La généralisation à toute quadrangulation d'une surface fermée est juste. Elle n'emploie que le 4-cycle de chaque face et la double couverture des arêtes.

`pi_nul` et `parite_face` (Lean) contrôlent l'étape locale pour les 16 sens de référence possibles. La remarque de la critique sur la corde de B_j pour k = 1 est juste et sans effet.

### 2.2 Lemme 6.3 (coupes du dual) — juste

- Les r + 2 membres de 𝒵 sont deux à deux disjoints en arêtes : H₀, H_r et r zigzags de 2n arêtes. Ils couvrent n + n + 2nr = n(2r + 2) arêtes, soit toutes.
- Si b ≤ r + 1, l'un d'eux, Z, n'est pas coupé ; il est connexe, donc d'un seul côté T.
- Une diagonale non coupée rencontre Z, donc elle est dans T. Un sommet hors de T a donc ses deux diagonales coupées. Les diagonales sont disjointes en arêtes, donc au plus b d'entre elles sont coupées, chacune de r + 1 sommets.
- Double comptage : 2·|V ∖ T| ≤ b(r + 1).
- (L2) : b ≤ min(k, r) donne 4·|V ∖ T| ≤ 2k(r + 1) < (2k + 1)(r + 1) = N. L'inégalité stricte est obtenue sans la parité de b.

Le contrôle exhaustif porte sur 18 couples (rédacteur) et 22 couples (contradicteur, dual reconstruit depuis les faces). Lean prouve `coupe_L1` et `coupe_L2` en général sous (H1)–(H6), et vérifie (H1)–(H6) pour dix couples.

### 2.3 Théorème 6.4 (adaptation de BGIP) — juste, relu sur la source

J'ai relu le texte source. Le théorème 6 (p. 13 de l'extraction) conclut à l'absence de réfutation PC de degré d dès qu'une relation d-laurentienne contient les axiomes et sépare 1 de −1. La définition d-laurentienne et le lemme 13 n'emploient aucune propriété du graphe : le produit par une variable conserve le produit m₁m₂. Le lemme 14 n'en emploie pas non plus : S = ∅ pour y² − 1, S = {sommet} pour un axiome de parité. L'expansion ne sert qu'à deux endroits : au lemme 12, où « Proposition 11 implies that |E(S₁)| ≥ ε|S₁| » donne |S_i| < n/4 ; et dans la dernière ligne du théorème 10 (E(S) non vide). Les deux remplacements de la v2 sont justes :
- *Transitivité.* |E(S_i)| ≤ |m_i Δ m_{i+1}| ≤ 2d ≤ min(k, r). Par (L2), le petit côté de S_i a moins de N/4 sommets. Comme |S_i| < N/2, l'autre côté en a plus de N/2 : ce petit côté est S_i lui-même. Donc |S₁ Δ S₂| < N/2.
- *Fin.* E(S) = ∅ et |S| < N/2 forcent S = ∅ par connexité ; c(∅) = 0 est pair.
- *Charges générales.* c(S₁ Δ S₂) ≡ c(S₁) + c(S₂).

D'où d_PC ≥ ⌊min(k, r)/2⌋ + 1 en caractéristique ≠ 2, 𝔽₃ compris, et d_NS aussi. L'énoncé général (toute coupe de taille ≤ 2d a un côté < N/4) est juste. Le passage aux variables ±1 est linéaire et inversible dès que 2 l'est : t² − t = (y² − 1)/4, et π_Q est un multiple scalaire du binôme. L'objection O3 est correctement levée : la v2 ne parle plus d'« opérateur de réduction ».

### 2.4 « d_NS(Ts₂(G*)) = 4 + W » — juste

- *Réduction.* La réduction multilinéaire est une application linéaire qui tue les multiples de y_e² − 1. Elle envoie m·(y_{∂Q} − ε_Q), avec deg m ≤ d − 4, sur e_A − ε_Q e_{A Δ ∂Q}, avec |A| ≤ d − 4.
- *Relèvement.* Réciproquement, y_A·y_{∂Q} − y_{A Δ ∂Q} est un multiple des axiomes booléens de degré ≤ |A| + 4 ≤ d. Les deux espaces contiennent donc 1 en même temps.
- *Graphe signé.* L'espace engendré par des binômes e_A − s·e_B contient e_∅ si et seulement si la composante de ∅ est déséquilibrée (2 inversible).
- *Lecture sur les faces.* Une marche depuis e_∅ se relève de façon unique en une marche de parties S de faces depuis ∅. Elle revient à e_∅ en S = ∅ (signe +) ou en S = V (signe (−1)^{c(V)} = −1). Un pas S → S Δ {Q} est permis si et seulement si l'une des deux extrémités a un bord ≤ d − 4.

C'est exactement l'énoncé. L'expérimentateur l'a démontré indépendamment (lemme E4-L), et le contradicteur l'a contrôlé par algèbre directe sur trois couples. **Remarque de l'auditeur** `[Inférence, non relue par un tiers]` : tout chemin de ∅ à V passe par un pas entre des parties de tailles ⌊N/2⌋ et ⌊N/2⌋ + 1. Les deux côtés y ont au moins N/4 sommets dès que N ≥ 4. Par la contraposée de (L2), leurs deux bords dépassent min(k, r). D'où d_NS(Ts₂(G*_{k,r})) ≥ min(k, r) + 5 en caractéristique ≠ 2. C'est une borne NS sur Tseitin seulement ; elle ne passe pas à la coloration.

### 2.5 Proposition 7.2 réparée (non-uniformité au sens de Krajíček 2000) — juste

- *Γ et les blocs.* Γ, le groupe des permutations de variables qui préservent P(G) comme ensemble, envoie chaque axiome (S) sur un axiome (S) : c'est le seul type de degré 1 à terme constant. Il permute donc les blocs, et préserve les arêtes par (A).
- *Noyau.* Son noyau induit π_v ∈ S₃ en chaque sommet. (A) impose π_u(a) = π_v(a) sur chaque arête, d'où une seule π, car G est connexe. Γ est donc une extension d'un sous-groupe de D_n (lemme 7.1, relu) par un sous-groupe de S₃, résoluble.
- *Action de S_m.* Pour m ≥ 5, les sous-groupes distingués de S_m sont 1, A_m et S_m ; l'image dans Γ est résoluble, donc le noyau contient A_m. A_m fixe chaque variable, donc chaque indice.
- *Le 3-cycle.* Avec b hors du support (m ≥ s² + 1) et c quelconque, (a b c) envoie la partie qui contient a sur une partie qui contient b, absente de l'indice.
- *Petits m.* Le cas m < max(5, s² + 1) borne le nombre d'indices.

La conclusion vaut pour k ≥ 2 ; k = 1 reste ouvert, comme le texte le dit. La portée (coïncidence comme ensembles de polynômes) est correctement restreinte.

### 2.6 Q1-c, Q1-d, question 2, B1, δ(t), lemme 0.3 bis — justes

- **Q1-c.** Σ_Q f_Q = Σ_{coh}(E1 + 1) + 2Σ_{incoh} σ − 2n(r + 1), d'où l'identité, et n(2r − 1) est impair. Vérifié comme identité de polynômes par trois programmes (rédacteur, contradicteur, expérience E3) et par Lean (`q1c`, `q1c_F2`, dix couples).
- **Q1-d.** L'indépendance des σ_{u→v} (supports disjoints) ramène la question à ∂₂λ = 0. Le cycle H₀ traverse n arêtes incohérentes, avec n impair : λ = 0 si 2 est inversible. Lean le prouve en général (`noyau_nul`, sur tout anneau où a = −a ⇒ a = 0). Le noyau est calculé de dimension 1, 0, 0 sur 𝔽₂, 𝔽₃, 𝔽₅ par deux programmes (contradicteur, expérience E3 sur 16 couples). La portée (coefficients constants seulement) est juste.
- **Question 2.**
  - *NS* : rangs de [A_d | b_d] et de A_d conservés hors des diviseurs de deux mineurs maximaux non nuls.
  - *PC* : algorithme du sous-espace stable (théorème 5 de BGIP), auquel s'applique le lemme de spécialisation 1.1.
  - Le corollaire 1.3 est une équivalence.
  - La « Limite » est juste : E(G) dépend de G, et c'est là que la question 1 reste ouverte.
- **B1.** Designs de degré 4 de G_{2,1} et G_{2,2} sur ℚ (dénominateurs | 12) et sur 𝔽₃ (groupe d'ordre 20), vérifiés sur toutes les équations non réduites par deux programmes indépendants (B, rejoué par le rédacteur, et contradicteur). Le transport par extension de corps et par homomorphisme est juste.
- **δ(t) et théorème A′.** J'ai refait la table : m(t) = ⌊(t + 2)/3⌋ compte les multiples impairs positifs de 3 qui sont ≤ 2t + 1 ; δ(t) = t + 4 sauf t ≤ 3 et t = 6.
  - *Lemme 4.2 (atteinte).* Pour v ≤ 2k − 1, Σρ_i = (−1 − v)/2 est dans [−k, k]. Pour v = 2k + 1, Σρ_i = −k. Le dernier pas du tour est forcé modulo 3, et {−1, 0, 1} sont distincts modulo 3.
  - *Degrés des lemmes 0.5 et 0.6.* Ils sont justes : φ(Q) ∈ I_{max(2|V|, |U|)}, Q·ψ(Q) ∈ I_{2|V|+1}, et 1 ∈ I_{ℓ+3}.
  - *Petite maille.* La formule 1 = (1/9)K′·K′ − (1/9)(K′² − 9) est de degré 5. Le contrôle de développement a été rejoué par le contradicteur.
- **Lemme 0.3 bis.** I_d est un sous-espace de F[x]_{≤d} qui ne contient pas 1. Une forme L nulle sur I_d avec L(1) = 1 donne λ(α) = L(x_α). La relation vient de x_α(X_v − 1) ∈ I_d (degré |α| + 1 ≤ d), et la convention λ = 0 sur les extensions impropres vient de ce que x_α x_{v,a} est alors un multiple de (A) de degré ≤ d. Juste. La proposition 8.1 (⇒) est donc complète. Dans le sens (⇐), g est croissante, N ≥ m − 2 et f(m) = g(m − 2) + 1, avec f = 0 pour m ≤ 2 : juste.
- **Remarque 4.3 (O5).** Le support {z} ∪ colonne n'induit que l'arête z(m, r), et l'atteinte des valeurs de K en découle par l'argument du lemme 4.2. Juste, sur la définition de K admise au niveau 3.

### 2.7 Points relus sans objection bloquante, avec une réserve de formulation

- Monotonie (proposition 2.1) et homomorphismes : juste ; 177 applications contrôlées par le contradicteur.
- Théorème 4.4 (6k + 3) : juste sous (F5).
- E1 à E3, N1 et N4 : justes. N2 : juste modulo la finitude uniforme o-minimale, non relue dans la source. E4 et N3 : esquisses, correctement marquées.
- § 8.2 : « La forme forte est strictement plus forte que L_𝒫 » est trop fort. L'exemple x = 1, p·x = 0 montre seulement que la réciproque n'est pas automatique en algèbre linéaire. Rien ne montre qu'elle échoue pour cette famille. À lire « n'en découle pas a priori ».

## 3. Objections du contradicteur, réponse et expériences

| Objection | Levée par la v2 ? | Ce que disent les expériences |
|---|---|---|
| O1 · k ≥ 2 omis en tête | **Oui** | d_NS(G_{1,1}) = 4 sur ℚ (cycle 87 et contradicteur, deux programmes) et sur 𝔽₃ (contradicteur, un programme). |
| O2 · proposition 7.2 (couleurs, support s², petits m) | **Oui**, réparation relue (§ 2.5) | \|Aut(G_{k,r})\| = 2n pour six couples (contradicteur). |
| O3 · description de BGIP | **Oui**, relu sur la source (§ 2.3) | Sans objet. |
| O4 · quantificateur de 5.3 | **Oui** | Noyaux 1, 0, 0 : contradicteur (5 couples) et expérience E3 (16 couples). |
| O5 · atteinte des valeurs de K | **Oui**, par une phrase sur G[U_K] | Valeurs de K′ vérifiées pour k ≤ 9 (contradicteur). |
| O6 · réciproque du lemme de design | **Oui** (lemme 0.3 bis) | Sans objet. |
| Critique § 2.13 · G_{4,3} = 7 « non éprouvé » | **Pas dans la v2**, qui n'a pas reçu l'expérience | L'expérience apporte un second programme et un certificat entier ; je l'ai vérifié (§ 4). |

## 4. Rapprochement des valeurs calculées

« Programmes » compte les implémentations écrites séparément qui portent la valeur. Toutes concordent, sauf mention.

| Valeur | Programmes et pièces | Concordance |
|---|---|---|
| G_{4,3}, aucune réfutation de degré 6 sur 𝔽₅, 𝔽₇ | **quatre** : A `ns_groupes` (rang 9 283 143, `A/sorties/G43_p{5,7}_d6.txt`) ; B `ns_orbites` (design invariant de degré 6 revérifié sur 23 238 301 équations, `B/sorties/G43_d6_p{5,7}.txt`) ; C (`C/lot5.txt`, groupe d'ordre 36, rang 901 353) ; expérience `ns_cert` (rang 9 283 143, `experience/sorties/E1_nscert_*`) | oui. Les rangs de C diffèrent par la formulation (primal réduit), pas par le verdict. |
| idem sur 𝔽_{1000003} | **trois** : A, B (design vérifié), expérience | oui |
| idem sur 𝔽_{999983} | **un** : A | — |
| G_{4,3}, réfutation de degré 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} | **deux** éliminations : B, et l'expérience `ns_cert`, qui suit le même ordre d'élimination que B (rang 12 407 391 chez les deux) ; certificats extraits et vérifiés par `verif_cert.c` et `verif_explicite.py` (expérience) | oui |
| **G_{4,3}, réfutation entière de degré 7, constante 108** | relèvement par l'expérience (`cert_rationnel.py`, quatre premiers) ; vérifiée par `verif_explicite.py` et **par mon code** (`audit/verif_certificat.py`, sortie `audit/sortie_cert_G43.txt`) : 2 892 lignes, 349 948 monômes propres distincts constante comprise, tous nuls sauf 1, qui vaut 108 ; 185 706 monômes impropres, tous de degré ≤ 7 | oui. Deux mutations (un coefficient modifié, une ligne retirée) sont rejetées (`audit/sortie_mutation.txt`). |
| d(G_{4,3}) = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} | conjonction des deux lignes précédentes ; 𝔽_{999983} aussi (minorant de A seul, majorant par le certificat entier) | oui |
| d^ℚ(G_{4,3}) | ≤ 7 par le certificat entier ; ≥ 5 par B1 | **contredit la v2** (§ 8.4 et § 9.7 : « 5 ≤ d^ℚ ≤ 8 ») |
| G_{5,3} : réfutation rationnelle de degré 7, constante 132, dénominateur 3 | expérience, et **mon code** (`audit/sortie_cert_G53.txt`) : 3 266 lignes, 473 254 monômes propres, tous nuls sauf la constante | oui. Valable en caractéristique ∉ {2, 3, 11}. |
| d(G_{5,3}) = 7 | 𝔽₅ et 𝔽_{1000003} : `ns_cert` (degré 6 exclu, un programme) et le certificat. Par monotonie (pli G_{5,3} → G_{4,3}), le minorant vaut aussi sur 𝔽₇, où le certificat s'applique : d^{𝔽₇}(G_{5,3}) = 7 `[Inférence de l'auditeur, deux lignes]` | oui |
| G_{4,4} ≥ 7 | 𝔽_{1000003} : B (design de degré 6 vérifié sur 99 286 153 équations), C (`C/lot4.txt`), expérience (même rang 40 702 489 que B) ; 𝔽₅, 𝔽₇ : C (`C/lot8_44.txt`) | oui |
| G_{4,4} ≤ ? | théorème A′, branche k : δ(4) = 8 si 3p > 9, d'où **G_{4,4} ∈ {7, 8}** sur 𝔽₅, 𝔽₇ et 𝔽_{1000003} | **contradiction** : l'expérience et les notes de la direction écrivent {7, 8, 9}, d'après le seul théorème A de C. Le théorème A′ (démontré, § 2.6) donne 8. |
| G_{4,3} sur 𝔽₃ | ≥ 6 : B (design de degré 5 vérifié, groupe d'ordre 36) et C (groupe d'ordre 4, exact). Degré 6 indécidé : A et C au plafond ; expérience E5, voie 1 non concluante (3 divise 36) et voie 2 au plafond | oui ; ouvert |
| d^{𝔽₃}(G_{2,1}), d^{𝔽₃}(G_{2,2}), d^{𝔽₃}(G_{3,1}) = 5 | explorateurs et contradicteur (`contradicteur/sorties/designs_*`) | oui, deux programmes |
| d^{𝔽₃}(G_{1,1}) = 4 | contradicteur seul | un programme |
| d_NS(Ts₂(G*)), convention de l'énoncé : 10 pour (1, r), r ≤ 3 ; 12 pour (2,1) ; 14 pour (2,2), (2,3), (2,4), (3,1), (4,1), (5,1) ; 16 pour (3,2) | rédacteur `ts_ns.c`, contradicteur `tseitin.py`, expérience `e4_tseitin.c` (convention stricte), **auditeur `ts_audit.c`** (`audit/sortie_tseitin_petits.txt`) | oui, **quatre** programmes sur les couples communs |
| 18 pour (3,3) et (4,2) ; **20 pour (4,3)** | contradicteur, expérience (strict), **auditeur** (`audit/sortie_tseitin_grands.txt`) | oui, **trois** programmes. La v2 écrit « un seul programme » : périmé. |
| 18 pour (5,2) | auditeur seul (`audit/sortie_tseitin_G52.txt`) ; l'expérience donne 14 en convention relâchée, soit 18 avec l'écart constant de 4 qu'elle observe | concordant |
| Coupes équilibrées et b* du dual | rédacteur (18 couples), contradicteur (22), expérience (36 couples par programmation dynamique, contrôlée par force brute sur 9) | oui sur les couples communs |
| Σ c_Q | n(2r − 1) avec la référence du § 6.1 (rédacteur, Lean) ; 2k − 1 avec la référence de l'expérience (orientation par indices) | pas une contradiction : seule la parité est invariante, et elle est impaire dans les deux cas |

**Contradictions entre pièces, à corriger.**
1. Plusieurs passages de la v2 sont périmés (statuts), sans erreur de preuve. Sont concernés : les « Questions et réponses », le § 8.4 (ligne (4, 3) et remarque sur ℚ), le § 9 (points 4, 6 et 7) et le § 6.4 (« 20 … un seul programme »). La réponse du rédacteur a les mêmes statuts. Errata au § 6.
2. G_{4,4} ∈ {7, 8, 9} (expérience, notes de la direction), au lieu de {7, 8} sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}.
3. L'expérience parle en tête d'un degré de Tseitin de « 10, 14, 16 » : c'est la convention relâchée (multilinéaire), et non celle de l'énoncé (14, 18, 20). Elle le dit, mais la phrase de tête peut induire en erreur.
4. L'expérience écrit « 349 948 monômes propres non constants ». Sa propre sortie et la mienne comptent 349 948 monômes propres, constante comprise. C'est sans effet.
5. La formalisation (écrite sur la v1) donne encore « l'opérateur de réduction R de BGIP » comme lacune. Après O3, la lacune est : le théorème 6 et les lemmes 7 à 9 (indépendants du graphe), le lemme 14 en entier, et l'idéal I_d du théorème 6.2.

## 5. Formalisation : recompilation et correspondance

**Recompilation** (`audit/lean_recompilation.txt`).
- Copie hors du dépôt, SHA-256 `ece70825…aadaefc`, identique au dépôt et au journal (2967).
- Noyau `.outils/lean-4.24.0-darwin_aarch64/bin/lean`, SHA-256 `9544be23…cbb437`.
- `-DwarningAsError=true` : code de sortie 0, 100,3 s de temps réel, 2,15 Go de mémoire résidente au maximum.
- 67 lignes `#print axioms`, rien d'autre : 17 déclarations sans axiome, 30 avec `propext` (et `Quot.sound`), 20 avec les trois axiomes admis.
- Aucune occurrence de `sorry`, `admit`, `native_decide`, `decide +kernel`, `axiom`, `import`, `implemented_by`, `extern`, `unsafe` ou `opaque`.

Le tout est conforme à la formalisation.

**Correspondance des déclarations avec les énoncés** (lue sur le source).

| Déclaration | Ce qu'elle établit | Rapport à la v2 |
|---|---|---|
| `face_identite`, `phi_symetrise` | f_Q = Σ σ − 2 en tout point entier | § 5.4, exact (identité en tout point de ℤ, passage à ℤ[x] hors Lean) |
| `sigma_booleen`, `parite_face`, `pi_nul` | étape locale du théorème 6.2 sur une face, 16 sens de référence | plus faible : ni I₄, ni I₈, ni le décompte 2d |
| `comptes`, `deux_faces`, `liens_cycles`, `nb_coherentes`, `charge_totale` | théorème 5.1 et lemme 6.1 pour dix couples (k ≤ 3, r ≤ 3, et (4, 3)) | fait fini ; la classification des surfaces est hors Lean |
| `coupe_L1`, `coupe_L2` | lemme 6.3 **en général** sous (H1)–(H6) ; (L2) stricte | exact pour la partie abstraite ; (H1)–(H6) vérifiés pour dix couples (`hyp_coupe`) |
| `rel_trans`, `un_pas_moins_un`, `axiome_equiv`, `bord_dsym`, `charge_dsym` | relation de BGIP à charges générales : transitivité sous l'hypothèse de coupe, 1 ≢ −1 par connexité, classe d'un axiome | exact pour les deux remplacements du § 6.3. Le théorème 6 et les lemmes 7 à 9 manquent. `relation_transitive_petits` n'a de contenu qu'au degré d = 1, sur cinq couples. |
| `noyau_nul`, `q1d_petits` | Q1-d (∂₂λ = 0 ⇒ λ = 0) en général sur tout anneau où a = −a ⇒ a = 0 ; instances pour dix couples | exact pour la partie « 2-cycle ⇒ 0 » ; l'équivalence « constante ⟺ 2-cycle » est hors Lean |
| `q1c_lineaire`, `q1c`, `q1c_F2` | identité de la proposition 5.2 et réfutation modulo 2 pour dix couples | exact pour ces couples |

Les hypothèses (H1)–(H6) traduisent fidèlement les propriétés du § 5.3 (multiensembles d'arêtes, r + 2 membres, au plus r + 1 sommets par diagonale, deux diagonales par sommet, rencontre). La mutation M5 de la formalisation, qui retire H_r, montre qu'elles ne sont pas vides. **Correspondance : sans objet au sens du niveau 4.** Aucune cible n'a été figée par `figer-cible`, et le reçu de `controler-lean` porte sur `Cyc91.relation_transitive_petits`, un énoncé fini bien plus faible que le théorème 6.4. Le niveau 4 est exclu pour tous les résultats. Lean apporte une vérification indépendante des faits finis et des deux remplacements, ce qui renforce le niveau 3 sans le dépasser.

## 6. Errata à joindre à la v2 (texte validé)

1. **« Questions et réponses », § 8.4, § 9.6.** « = 7 pour G_{4,3} sur 𝔽₅, 𝔽₇ et 𝔽_{1000003} (calculé, un seul programme) » devient : « = 7 sur 𝔽₅, 𝔽₇, 𝔽_{999983} et 𝔽_{1000003}. Le majorant est une réfutation entière de degré 7 et de constante 108, vérifiée terme à terme par trois programmes (expérience, auditeur). Le minorant est calculé par trois ou quatre programmes, un seul pour 999 983. »
2. **§ 8.4, remarque sur ℚ, et § 9.7.** « 5 ≤ d_NS^ℚ(G_{4,3}) ≤ 8 » devient « 5 ≤ d_NS^ℚ(G_{4,3}) ≤ 7 ». Plus généralement, d_NS(G_{4,3}) ≤ 7 sur tout corps de caractéristique ≠ 2, 3. Sur 𝔽₃, le certificat ne dit rien, puisque 3 divise 108.
3. **§ 8.4, ligne (4, 4).** Majorant 8 (δ(4), p ≥ 5), donc G_{4,4} ∈ {7, 8} sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}. Deux passes de 30 minutes au degré 7 n'ont rien trouvé (expérience, plafond atteint).
4. **Nouvelle ligne (5, 3).** d(G_{5,3}) = 7 sur 𝔽₅ et 𝔽_{1000003} (expérience, et certificat rationnel vérifié par l'auditeur) ; aussi sur 𝔽₇ par monotonie. d^ℚ(G_{5,3}) ≤ 7.
5. **§ 6.4 et § 9.4.** « 18 pour (3,3) et (4,2), 20 pour (4,3) [calculé, un seul programme] » devient « [calculé, trois programmes : contradicteur, expérience, auditeur] ». Ajouter 18 pour (5,2), calculé par l'auditeur seul.
6. **§ 8.2.** « strictement plus forte » devient « plus forte ; la réciproque n'est pas établie ».
7. **Formalisation, § 3.1, point 2.** La lacune n'est pas « l'opérateur R » mais le théorème 6 et les lemmes 7 à 9 de BGIP.

## 7. Statut, résultat par résultat

**Texte validé.** La v2 (`eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b`), avec l'errata de la section 6. La v1 (`ca7ad7bd…`) suffit pour tous les points sauf la proposition 7.2, la remarque 4.3 (atteinte des valeurs de K) et le sens (⇒) de la proposition 8.1, qui demandent les réparations de la v2.

| Résultat | Statut | Niveau |
|---|---|---|
| Question 2 : d_NS et d_PC sur 𝔽_p égalent leur valeur sur ℚ hors d'un ensemble fini E(G) ; implication et équivalence (théorème 1.2, corollaire 1.3) | validé, pour tout système fini à coefficients entiers | 3 |
| Monotonie par homomorphisme, NS et PC, sur tout corps (proposition 2.1) ; pli, marche, réduction à la diagonale | validé (porte C-501 du niveau 2 au niveau 3) | 3 |
| B1 : d_NS ≥ 5 pour k ≥ 2, caractéristique ≠ 2 ; hypothèse k ≥ 2 nécessaire (G_{1,1} = 4) | validé, démonstration + calcul fini, deux programmes | 3 |
| Théorème A′ : branches k et r (δ(t)), petite maille ; corollaire 4.5 (dont d = 5 pour k ∈ {2, 3} ou r ≤ 2, caractéristique ∉ {2, 3}) | validé ; branche r et 4r + 7 sous les faits du cycle 87 (niveau 3) | 3 |
| Théorème 4.4 : d_NS ≤ 6k + 3 sur tout corps | validé sous (F5) admis | 3 |
| Théorème 5.1 : quadrangulation de ℝP², n(2r − 1) arêtes cohérentes | validé ; contrôles : trois programmes, Lean sur dix couples | 3 |
| Q1-c (proposition 5.2) et Q1-d (proposition 5.3, coefficients constants seulement) | validé, avec la portée écrite | 3 |
| Théorème 6.2 : d_col ≤ 2·d_Ts, NS et PC, caractéristique ≠ 2, toute quadrangulation de surface fermée | validé | 3 |
| Lemme 6.3 (L1), (L2) stricte | validé ; Lean en général sous (H1)–(H6) | 3 |
| Théorème 6.4 : d_PC(Ts₂(G*_{k,r})) ≥ max(4, ⌊min(k, r)/2⌋ + 1), caractéristique ≠ 2, 𝔽₃ compris ; énoncé général par coupes | validé (adaptation de BGIP relue sur la source) | 3 |
| d_NS(Ts₂(G*)) = 4 + W, et ses valeurs de 10 à 20 | caractérisation validée (deux preuves indépendantes) ; valeurs calculées par deux à quatre programmes | 3 |
| Remarque de l'auditeur : d_NS(Ts₂(G*)) ≥ min(k, r) + 5 | inférence de l'auditeur, non relue | 2 |
| Lemme 7.1 et proposition 7.2 (non-uniformité, coïncidence comme ensembles, k ≥ 2) | validé après réparation O2 | 3 |
| Argument K₄, cas complet | validé ; deux cas ouverts | 3 (cas complet) |
| E1 à E3, N1, N4 | validés | 3 |
| N2 | dépend d'un théorème cité de mémoire, non relu | 2 |
| E4, N3 | esquisses | 1 |
| Proposition 8.1 (question 1 ⟺ L_𝒫(d) pour tout d) ; lemme 0.3 bis | validé | 3 |
| § 8.2 (forme forte) ; § 8.3 (R_p(c) ⇒ question 1) | validé comme implications conditionnelles ; « strictement » retiré | 3 (conditionnel) |
| **d(G_{4,3}) ≤ 7 en caractéristique ∉ {2, 3}, ℚ compris** | fait fini, certificat entier vérifié par trois programmes dont celui de l'auditeur | 3 |
| d(G_{4,3}) = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} (et 𝔽_{999983}) | fait fini ; minorant par trois ou quatre calculs exhaustifs concordants, dont un design vérifié (B), non rejoués par l'auditeur | 3 |
| d(G_{5,3}) = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} ; ≤ 7 sur ℚ | majorant vérifié par l'auditeur ; minorant par monotonie | 3 |
| G_{4,4} ∈ {7, 8} sur 𝔽₅, 𝔽₇, 𝔽_{1000003} | minorant calculé (trois programmes), majorant démontré | 3 |
| d^ℚ(G_{4,3}) = 7 ; d^{𝔽₃}(G_{4,3}) ; d(G_{4,4}) exact | **non établi** | — |
| Question 1, conjecture C, R_p(c), L_𝒫(d) | **ouvert** | 0 à 1 |

**Portée.** Ce sont des résultats locaux sur une famille de graphes, G_{k,r}, et sur deux systèmes de preuve algébriques, NS et PC, au codage booléen fixé. Le pont vers Tseitin ne donne qu'un majorant de la coloration. Le minorant de Tseitin (théorème 6.4) est une condition nécessaire de la conjecture C, satisfaite, et non un minorant de la coloration. Le témoin G_{4,3} = 7 ne démontre aucune croissance. Rien ici ne touche P contre NP, ni les barrières : on borne un système de preuve fixé sur une famille fixée. Le blocage du tableau du projet (« borne qui tombe quand le système monte d'un cran ») n'a pas bougé. Les majorants sont linéaires en min(k, r), les minorants restent constants (5, puis 7 sur deux témoins).

## 8. Recommandation à la direction

**Décision recommandée : poursuivre, niveau 3**, pour les résultats validés de la section 7. La v2 et l'errata de la section 6 sont des corrections mineures, sans cycle de révision.
1. Aucun résultat n'était encore validé.
2. La v2 ne change aucun énoncé démontré (`diff` relu).
3. L'errata ne corrige que des statuts de calcul : il les **renforce**, et ne retire qu'un adverbe.

Je recommande de citer dans le motif de `labo.py decider` les empreintes de la v2 (`eddc2c32…`), de la réponse (`b614184b…`), du certificat entier (`2f1a05b9…`) et du présent audit.

**Pour la piste** (critère d'arrêt déclaré) :
- **Issue (a)** : établie pour la famille telle quelle, au sens strict (coïncidence comme ensembles, proposition 7.2), et la direction a fermé la piste 2 sur le théorème 6.1. La clause « ni dans une famille plus riche qui la contient » reste ouverte dans deux cas de l'argument K₄ (types différents, supports qui se rencontrent). Je recommande de **clore T1 sur cette famille**. Les conditions de réexamen sont celles des notes : une version du théorème 4.1 de Krajíček 2000 pour un groupe diédral ou une base ordonnée, ou un cas K₄ tranché.
- **Issues (b) et (c)** : non atteintes.
- **Question 1** : elle reste ouverte et prend la forme exacte L_𝒫(d) (ou R_p(c), propriété (iii) des mesures sur les disques). Les deux calculs qui la réorientent :
  1. d(G_{4,4}) ∈ {7, 8}, au degré 7. Le degré 8 réfuterait la forme « le degré ne dépend que de g » de la conjecture C.
  2. G_{4,3} au degré 6 sur 𝔽₃. Une réfutation y réfuterait la forme forte sur ℤ[1/2].

**Inscriptions au registre** (à la direction ; je n'ai rien écrit) :
- une affirmation par ligne validée de la section 7 ;
- l'affirmation réfutée « P(G_{k,r}) entre dans le cadre du théorème 6.1 de Krajíček 2000 », avec la cause « lemme manquant », dans le registre et dans la mémoire des échecs, comme le prévoient les notes ;
- les dépendances à déclarer :
  - la proposition 8.1 dépend du lemme 0.3 bis et de la proposition 2.1 ;
  - le théorème 6.4 dépend du lemme 6.3 et de la connexité de G* ;
  - le théorème 6.2 dépend du théorème 5.1 et du lemme 0.4 ;
  - la branche r de A′ dépend de (F4), qui vient du cycle 87.

  Les relectures de ce cycle s'inscrivent avec l'origine `interne`.

## 9. Faiblesses de procédure

1. **Plafond d'appels dépassé : 11 pour 9.** Il y a eu bibliothécaire, A, B, C, seconde recherche, bibliothécaire de l'ingrédient, rédacteur (v1, puis réponse et v2), expérimentateur, contradicteur, formaliseur et auditeur. Les motifs sont écrits dans les notes de la direction : demande de l'auteur pour l'ingrédient, puis porte de la phase 7. La section « Plafond » des notes s'est contredite une fois (« Le formaliseur n'est pas appelé »), puis s'est corrigée. Coûts rapportés : 1,35 million de tokens pour les cinq premiers appels (confrontation), 84 987 pour l'expérimentateur. Je n'ai pas de mesure de mes propres tokens : **inconnue**. Le total est à inscrire au bilan.
2. **Une seule famille de modèles.** Tous les intervenants sont des agents Claude. Les concordances du tableau 4 sont indépendantes par le code et le contexte, pas par la famille. Pour toute communication extérieure, une relecture d'une autre famille ou humaine devrait porter en priorité sur le § 6.3 (adaptation de BGIP) et sur la proposition 7.2.
3. **Pièces non déposées.** La v2, la réponse et les notes de la direction ne sont pas figées au registre. Leurs empreintes, ci-dessus, sont le seul lien entre le texte validé et le cycle.
4. **La v2 n'a pas reçu l'expérience** (consigne de séparation des rôles). D'où des statuts périmés que seul l'audit rapproche (section 6). La règle de séparation est respectée, mais elle demande une étape de mise à jour avant la fiche.
5. **Indépendance partielle de `ns_cert`.** Le programme de l'expérience suit l'ordre d'élimination de B, et ses comptes intermédiaires sont identiques à ceux de B. Pour la réfutation de degré 7, l'indépendance forte vient de la vérification des certificats (trois vérificateurs, dont le mien), pas de l'élimination.
6. **Minorants non rejoués par l'audit.** Les calculs de rang de degré 6 (9 à 40 millions d'inconnues) dépassent mon plafond. Le design de degré 6 de B pour G_{4,3} est vérifié par B seul, et n'est pas conservé dans un fichier relisible.
7. **Plafonds atteints dans l'expérience** (six), sur une machine partagée sous forte pression mémoire. Les temps mur ne sont pas des références.
8. **Formalisation sur la v1.** Elle n'a pas été reprise après O3 : sa description de la lacune est périmée (errata 7).
9. **Bibliographie.** La correction de la notice BIB-07424 (BGIP, PDF gratuit de l'auteur, et non « payant ») est annoncée par la direction et n'est pas encore faite.

## 10. Tableau final

| Résultat | Statut | Niveau | Pièces |
|---|---|---|---|
| Question 2 (transfert 𝔽_p ↔ ℚ, équivalence) | validé | 3 | v2 § 1 ; critique § 2.6 ; confrontation |
| Monotonie et homomorphismes | validé | 3 | v2 § 2 ; `contradicteur/surface.py homs` |
| B1 (≥ 5, k ≥ 2, car ≠ 2) | validé | 3 | v2 § 3 ; `B/sorties/design_*`, `redacteur/rejeu_*`, `contradicteur/sorties/designs_*` |
| A′, δ(t), corollaire 4.5 ; 6k + 3 | validé (sous faits du cycle 87) | 3 | v2 § 4 ; `redacteur/sorties/verif_*` |
| Surface ℝP², Q1-c, Q1-d | validé | 3 | v2 § 5 ; Lean ; `experience/sorties/E3_q1d.txt` |
| Pont : théorème 6.2, lemme 6.3, théorème 6.4, d_NS(Ts₂) = 4 + W | validé | 3 | v2 § 6 ; BGIP p. 13–17 ; Lean ; `audit/sortie_tseitin_*.txt` |
| Non-uniformité (7.1, 7.2), cas complet K₄, E1–E3, N1, N4 | validé | 3 | v2 § 7 ; critique O2 |
| N2 ; E4, N3 | dépend d'une source non relue ; esquisses | 2 ; 1 | v2 § 7.1 |
| Réduction de la question 1 à L_𝒫(d) ; conditionnels § 8.2–8.3 | validé | 3 | v2 § 8 |
| d(G_{4,3}) ≤ 7 en car ∉ {2, 3}, ℚ compris | validé, certificat entier | 3 | `experience/sorties/cert_G43_Q_d7.txt` ; `audit/sortie_cert_G43.txt` |
| d(G_{4,3}) = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003}, 𝔽_{999983} | validé, fait fini | 3 | tableau 4 |
| d(G_{5,3}) = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} ; ≤ 7 sur ℚ | validé | 3 | `experience/sorties/cert_G53_Q_d7.txt` ; `audit/sortie_cert_G53.txt` |
| G_{4,4} ∈ {7, 8} sur 𝔽₅, 𝔽₇, 𝔽_{1000003} | validé | 3 | tableau 4 ; v2 § 4.2 |
| d^ℚ(G_{4,3}), d^{𝔽₃}(G_{4,3}), d(G_{4,4}) exacts ; question 1 ; conjecture C | non établi, ouvert | — | v2 § 9 |
| Formalisation | 67 déclarations recompilées, axiomes admis, aucune cible figée | — (niveau 4 exclu) | `Pont.lean` ; `audit/lean_recompilation.txt` |

**Niveau global recommandé : 3**, pour des résultats locaux. Décision : **poursuivre**, avec l'errata ; **clore T1** sur cette famille au titre de l'issue (a).

## Coût mesuré

Mesures `/usr/bin/time -l` sur la machine du carnet. Le plafond de 30 minutes par commande a été respecté.

| Commande (depuis `07_EXPERIMENTS/CYC-0091/audit/`) | Temps réel | Mémoire résidente max |
|---|---|---|
| `python3 -I -B verif_certificat.py 4 3 7 ../experience/sorties/cert_G43_Q_d7.txt` | 1,7 s | 187 Mo |
| `python3 -I -B verif_certificat.py 5 3 7 ../experience/sorties/cert_G53_Q_d7.txt` | 2,3 s | 264 Mo |
| deux mutations du certificat de G_{4,3}, plus un contrôle négatif (G_{5,3} au degré 6, refusé) | < 3 s chacune | < 200 Mo |
| `cc -O2 -o ts_audit ts_audit.c` puis `./balayage.sh`, 11 petits couples | 1,7 s | 262 Mo |
| idem (3,3), (4,2) | 2,6 s ; 2,5 s | 885 Mo ; 806 Mo |
| idem (4,3), seuils 0 à 16 | 116,7 s | 718 Mo |
| idem (5,2) | 8,2 s | 472 Mo |
| recompilation de `Pont.lean` (copie hors dépôt) | 100,3 s | 2,15 Go |

- Appels d'outils : environ 45. Tokens : non mesurés.
- Aucun téléchargement, aucune requête réseau, aucune opération git, aucune écriture au registre.
- Seul `labo.py journal` a été appelé.

## Références

- Buss, Grigoriev, Impagliazzo et Pitassi 2001 (BGIP, BIB-07424) : théorème 6, théorème 10, proposition 11, lemmes 12 à 14, relus dans l'extraction locale.
- Krajíček 2000 : non relu par l'auditeur. Le résumé de la v2 a été contrôlé par le contradicteur.
- van den Dries 1998 : cité par le rédacteur pour N2, non relu (registre en attente du rédacteur).
- Youngs 1996, Lauria 2017 : cités d'après la fiche du cycle 87, non relus.
