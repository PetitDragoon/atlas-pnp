# CYC-0093 · Littérature

Statut — Dossier du bibliothécaire du cycle (agent Claude Opus, contexte neuf). Énoncé figé lu en entier ; notes de la direction non lues. Carnet interrogé d'abord, puis pages HTML seulement (ar5iv, arXiv HTML, pages de résumé arXiv) ; aucun PDF ouvert, aucun téléchargement, aucun code tiers exécuté. Les marques `[déduit]` sont du bibliothécaire et ne sont pas relues. Rien n'est au registre.
Relevé — 2026-12-08

## Questions et réponses

**Le théorème « à toutes les échelles » que le cadrage du 8 décembre disait introuvable existe-t-il ?** Oui, sous la forme d'ensembles nuls aléatoires. Chang 2024, théorème 3 (lu sur arXiv HTML, v3) : pour une métrique de type négatif finie et toute échelle τ, il existe une loi sur les parties Z telle que, pour tout λ ≤ 1/2 et toute paire (x, y) à distance ≥ τ, la probabilité que x ∈ Z et d(y, Z) ≥ λβτ soit au moins une constante universelle fois (|B(y, 19βτ)|/|B(y, βτ)|)^{−λ²}. Avec la mesure de comptage, ce rapport vaut au plus N. On en tire c_X(R) ≥ c₀·N(X)^{−(R/(βsQ))²}·#{étiquettes éloignées au seuil s}, tant que R ≤ βsQ/2 `[déduit]`. Les constantes β et c₀ ne sont pas chiffrées.

**Que change la relecture sur la source pour les dossiers G et H ?** Les énoncés de Manurangsi 2018, Rothvoss 2016 et Arora 2008 sont confirmés, avec trois précisions : la boule de Manurangsi 2018 est ouverte, celle de Rothvoss 2016 fermée ; l'étalement porte sur les couples ordonnés, diagonale comprise ; la preuve du théorème 3.1 d'Arora 2008 n'est qu'esquissée dans l'article, qui renvoie les détails à la version longue de Lee 2005 (PDF).

**Quelle famille de formules, et quel plancher ?** Les formules dont le graphe d'incidence variables–clauses est biparti 3-régulier et presque ramanujien (Brito 2022 : presque toutes les formules aléatoires de ce type). Tout partage des variables en parties de taille ≤ n/2 coupe alors au moins (1 − o(1))·n/12 clauses `[déduit, élémentaire]`. Avec Chang 2024, on obtient E*_libre ≥ c·n·(log log n)^{3/2}/√log n `[déduit, conditionnel au théorème cité]`, entre le plancher n·log log n/√log n annoncé par le cadrage et l'ordre n·(log log n)²/√log n du cas peuplé.

## Ce que le carnet savait déjà

Requêtes tapées le 8 décembre 2026, depuis la racine du projet.

- `memoire.py mots "type négatif séparation horaires étiquettes"` : aucune fiche ne contient tous les mots ; en tête, la [fiche du cycle 89](../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md) et le [cadrage du 7 décembre](../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md).
- `memoire.py mots "ensembles nuls aléatoires"` : seulement la famille de veille 152, sans rapport.
- `memoire.py mots "expanseur biparti biregulier formule"` : aucune fiche complète ; les plus proches sont la [résolution taille–largeur](../../fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md) (formules expansives, Tseitin, formules aléatoires) et la [résolution PCP](../../fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md) (graphes de contraintes expanseurs). Ni l'une ni l'autre ne borne les occurrences à trois.
- `memoire.py mots "rigidité rang support distance"` : le cadrage du 7 décembre seul.
- `mots_sens.py`, quatre questions, -k 10 :
  - « Formules 3-CNF où chaque variable a trois occurrences et dont le graphe d'incidence est un expanseur » : la [fiche de Kintali 2026](../../fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md) (le modèle de coût, sans expansion), les familles 178, 346, 138, les fiches de fond 19, 28 et 62. Aucune construction d'expanseur à occurrences bornées.
  - « Tout partage des variables en petites parties coupe une fraction constante des clauses » : fiches sur les partages internes et les blocs disjoints (28 et 29 novembre), familles 005 et 053. Aucun énoncé d'expansion.
  - « Minorer le rang d'une matrice dont le support est imposé par une distance entre points » : la fiche du cycle 89, la fiche de fond 16, les familles 094, 380, 239. Aucun minorant hors du cycle 89.
  - « Théorème de séparation pour les métriques de type négatif appliqué à un minrang ou un code d'index » : le cadrage du 7 décembre (section T2), la [résolution du codage d'index](../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md), la fiche du cycle 89, la famille 324. Aucun emploi d'un tel théorème.
- **Lus en entier** : le [cadrage du 8 décembre](../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md), les dossiers [G](route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md), les sections 0, 1, 2 et 7 de la [démonstration v2 du cycle 89](../05_PROOFS/DRAFTS/CYC-0089-v2.md). Lue en partie : la fiche de Kintali 2026 (questions, ce qui a débloqué, début de la preuve).
- **Bilan.** Le carnet avait déjà : le lemme du bloc triangulaire, le potentiel lipschitzien (théorème 3 et 16 iii du cycle 89), la borne par moyenne, et deux déductions non relues des bibliothécaires G et H (séparation à l'échelle 1/√log N par Manurangsi 2018 et Arora 2008). Il disait introuvable une version « à petite mesure ». Il n'avait lu que le résumé de Chang 2024, et n'avait aucune source sur des formules expansives à trois occurrences par variable.

## Point 2 · Énoncés relus sur la source

### Manurangsi 2018 (Manurangsi et Trevisan), arXiv:1807.09898

Lu sur ar5iv, `https://ar5iv.labs.arxiv.org/html/1807.09898`, section 3 `[lu]`.

- **Définition 3.5.** Une métrique d sur X est une fonction positive, nulle sur la diagonale, symétrique, qui vérifie l'inégalité triangulaire. Une note attachée à cette définition dit qu'on n'exige pas la séparation des points (d(x, y) = 0 n'impose pas x = y) : d peut être une pseudo-métrique. Dans le même bloc :
  - diam(d) = max_{x,y ∈ X} d(x, y) ;
  - **α-étalée** : Σ_{(x,y) ∈ X×X} d(x, y) ≥ α·|X|², somme sur les couples ordonnés, diagonale comprise ;
  - boule **ouverte** : B_d(x, r) = { y ∈ X : d(x, y) < r } ;
  - **(r, m)-creuse** : |B_d(x, r)| ≤ m pour tout x ∈ X ;
  - d(S, T) = min_{y ∈ S, z ∈ T} d(y, z).
- **Définition 3.6.** (X, d) est de type négatif si √d est euclidienne : il existe f : X → ℝ^q avec ‖f(x) − f(y)‖₂² = d(x, y).
- **Théorème 3.7** (attribué à ARV et à Lee). Pour α, r > 0 et m entier : si (X, d) est de type négatif, de diamètre ≤ 1, α-étalée et (r, m)-creuse, il existe T, T′ ⊂ X disjoints, de taille Ω_{α,r}(|X|), avec d(T, T′) ≥ Ω_{α,r}(1/√log m). On les trouve en temps polynomial probabiliste.
- **Remarque qui suit.** Δ = Ω(1/√log m) vient de la version de Lee ; ARV ne donnaient que Ω(1/(log m)^{2/3}). Même Lee ne l'énonce pas sous cette forme : il prend m = |X|. Les auteurs tirent la forme creuse de l'hypothèse de récurrence de la preuve du lemme 4.2 de Lee, et du lemme 4.1, qui force |B(x, r)| > m sur un ensemble témoin S de l'échec.
- **Constantes.** Non chiffrées.
- **Comptage.** X est un ensemble et |X| son cardinal. Les points « confondus » entrent comme éléments distincts à distance 0.

### Rothvoss 2016, arXiv:1607.00854

Lu sur ar5iv, `https://ar5iv.labs.arxiv.org/html/1607.00854`, sections 3, 5 et 6 `[lu]`.

- **Notations.** d(i, j) = ‖v_i − v_j‖₂² ; boule **fermée** B(i, r) = { j : d(i, j) ≤ r } ; L, R sont Δ-séparés si d(L, R) ≥ Δ.
- **Théorème 4 (structure d'ARV).** Soient des vecteurs v_i ∈ ℝ^m, i ∈ V, |V| = n, avec : 1/8 ≤ ‖v_i‖² ≤ 2 ; |B(i, 1/8)| ≤ (3/4)·n pour tout i ; ‖v_i − v_j‖² ≤ ‖v_i − v_k‖² + ‖v_k − v_j‖² pour tous i, j, k. Un algorithme polynomial trouve alors, avec probabilité constante, L, R de taille Ω(n) avec d(L, R) ≥ Δ = Θ(1/√log n). L'algorithme demande aussi l'inégalité triangulaire avec le vecteur v₀ = 0.
- **Lemme 5.** Il existe une constante absolue c′ > 0 telle que, pour g gaussien standard, P_g[min(|L|, |R|) ≥ c′n] ≥ c′, avec L = { i : ⟨v_i, g⟩ ≤ −1 } et R = { i : ⟨v_i, g⟩ ≥ 1 } (ensembles définis à l'étape 2 de l'algorithme).
- **Théorème 6** (attribué à ARV et Lee 2005). Pour toute constante c > 0, il existe Δ = Θ_c(1/√log n) tel que, sous la seule inégalité triangulaire des carrés, avec E(g) = { (i, j) : ⟨v_j − v_i, g⟩ ≥ 2 et ‖v_i − v_j‖² ≤ Δ }, on ait E_g[β(E(g))] ≤ c·n, β désignant la taille d'un plus grand couplage. Ni borne de norme ni condition de boule.
- **Lemme 7.** Si le théorème 6 est faux pour les v_i, il existe V′ ⊂ V, |V′| ≥ c·n, et un couplage M′(g) ⊂ M(g) sur V′ tels que chaque i ∈ V′ ait une arête sortante et une arête entrante dans M′(g) avec probabilité ≥ c/8 chacune.
- **Attribution.** ARV ne prouvaient le théorème 6 que pour Δ = Θ((log n)^{−2/3}) ; la forme énoncée « was first proven by Lee ».
- **Constantes.** c′ est « assez petite », non chiffrée ; c := (c′/2)² ; succès avec probabilité ≥ c′/2 ; sorties de taille ≥ (c′/2)·n.
- **V est un ensemble d'indices** : deux indices peuvent porter le même vecteur.

### Arora 2008 (Arora, Lee et Naor), arXiv:math/0508154

Lu sur ar5iv, `https://ar5iv.labs.arxiv.org/html/math/0508154`, section 3 `[lu]`.

- **Type négatif** : (X, √d) se plonge isométriquement dans un espace euclidien.
- **Théorème 3.1.** Il existe des constantes C ≥ 1 et 0 < p < 1/2 telles que, pour tout espace métrique (Y, d) de type négatif à n points et tout Δ > 0, il existe une loi μ sur les parties U ⊂ Y avec
  μ{ U : y ∈ U et d(x, U) ≥ Δ/(C√log n) } ≥ p
  **pour tous x, y ∈ Y tels que d(x, y) ≥ Δ/16**.
  - Quantificateurs : μ dépend de Δ (et de Y), pas de la paire ; C et p sont absolus, non chiffrés (le fait 3.4, autre énoncé, emploie p = 1/8) ; tout Δ > 0 est permis.
  - Attention au sens : c'est **y** qui est dans U et **x** qui en est loin.
  - L'article parle d'espaces métriques, pas de pseudo-métriques ; n est le nombre de points.
- **Définition 3.2 (ensembles nuls aléatoires).** X admet un ensemble nul aléatoire à l'échelle Δ, ζ-étalant avec probabilité p, s'il existe une loi sur les parties Z telle que, pour tous x, y avec d(x, y) ≥ Δ, P{ y ∈ Z et d(x, Z) ≥ Δ/ζ } ≥ p. ζ(X ; p) est le plus petit ζ qui convient à toutes les échelles ; ζ_k(X ; p) est son maximum sur les parties de taille ≤ k.
- **Lemme 3.5.** Pour tout S ⊂ X et τ > 0, il existe φ : X → L₂ 1-lipschitzienne avec ‖φ(x) − φ(y)‖ ≥ τ√p/ζ(S ; p) pour x, y ∈ S, d(x, y) ≥ τ.
- **Statut de la preuve.** Le théorème est présenté comme la concaténation d'ARV, du renforcement de Lee et de la repondération de Chawla 2005. L'article n'en donne qu'une esquisse : les détails complets sont renvoyés à la version longue de Lee 2005, qui prouve un résultat plus général. **Cela n'était pas dit dans le dossier G.**

### Lee 2005 et Arora 2009 (ARV)

- Lee 2005 : seule la notice est accessible en HTML ; le texte est en PDF, non ouvert. L'attribution de Δ = Θ(1/√log n) à Lee est confirmée par Rothvoss 2016 et Manurangsi 2018 `[lu]`, et le rôle de sa version longue dans la preuve du théorème 3.1 par Arora 2008 `[lu]`.
- Arora 2009 (version de revue d'ARV) et Arora 2004 (conférence) : PDF seulement, non ouverts. La question de savoir si la version de revue intègre l'exposant de Lee reste ouverte.

### Chang 2024 (Chang, Naor et Ren), arXiv:2410.21931

Lu sur arXiv HTML, `https://arxiv.org/html/2410.21931` (v3 du 11 mars 2025), introduction et énoncés des théorèmes 1, 3, 7 et 8 `[lu : énoncés ; preuves non lues]`. Page de résumé `https://arxiv.org/abs/2410.21931` lue : aucune référence de revue.

- **Définition 2.** (M, d) est (s, ε)-quasi-symétriquement hilbertien s'il existe une injection φ dans un espace de Hilbert telle que, pour tous x, y, z : d(x, y) ≤ s·d(x, z) entraîne ‖φ(x) − φ(y)‖ ≤ (1 − ε)·‖φ(x) − φ(z)‖. L'article dit que ce cadre « contient toutes les métriques de type négatif », sans donner s et ε.
- **Théorème 1.** Pour un espace fini qui se plonge quasi-symétriquement (module η) dans un Hilbert, et une mesure μ non dégénérée, il existe pour tout τ > 0 une loi sur les parties non vides Z telle que, pour tous x, y avec d(x, y) ≥ τ :
  P[ d(y, Z) ≥ βτ/√(1 + log(μ(B(y, κβτ))/μ(B(y, βτ)))) et x ∈ Z ] ≥ une constante universelle,
  avec κ > 1 universel, β = β(η) > 0, boules fermées.
- **Théorème 3 (forme quantitative).** Il existe une constante universelle α > 1 telle que : pour 0 < s, ε ≤ 1/2, β = s^{α/ε}, (M, d) fini et (s, ε)-quasi-symétriquement hilbertien, μ mesure non dégénérée sur M, alors pour tout τ > 0 il existe une loi P^τ sur les parties non vides de M telle que, **pour tout 0 < λ ≤ 1/2 et tous x, y avec d(x, y) ≥ τ** :
  P^τ[ d(y, Z) ≥ λβτ et x ∈ Z ] ≥ κ₀·( μ(B(y, 19βτ)) / μ(B(y, βτ)) )^{−λ²},
  où κ₀ > 0 est universel (convention de l'article : a ≲ b signifie a ≤ κb pour une constante universelle ; aucun indice sur ≲ dans cet énoncé). Une note dit que la constante 19 n'est pas optimale. La loi P^τ ne dépend pas de λ.
  - Ici, c'est **x** qui est dans Z et **y** qui en est loin.
  - La mesure de comptage est citée comme exemple de mesure non dégénérée.
- **Théorème 4** : sans hypothèse hilbertienne, l'exposant devient linéaire en λ (−8λ).
- **Théorèmes 7 et 8** : diamètre observable et absence de super-concentration, pour des espaces 5ⁿ-doublants ; constantes dépendant de (s, ε). Ils ne servent pas ici.
- **Applications annoncées** : l'écart d'intégralité de Goemans–Linial est Θ(√log n), et la distorsion euclidienne des parties à n points de ℓ₁ est Θ(√log n).
- **Statut** : prépublication ; publication en revue non vérifiée.

**Ce qui diffère des dossiers du 8 décembre.** Le dossier G n'avait lu que le résumé de Chang 2024 et le dossier H ne le citait pas. Les deux, et le cadrage, disaient qu'aucune loi de compromis entre séparation et mesure n'était publiée. Le théorème 3 en est une, sous forme d'ensembles nuls aléatoires : séparation λβτ avec probabilité ≥ κ₀·N^{−λ²}.

## Point 3 · Les hypothèses dans le modèle du cycle

**Type négatif `[déduit, élémentaire]`.** Pour x ∈ [r]^Q, soit e(x) ∈ {0, 1}^{rQ} le marquage de la lettre de chaque position, et v_x = e(x)/√Q. Alors ‖v_x‖ = 1 et ‖v_x − v_y‖² = 2·dist(x, y)/Q. Donc :
- dist/Q (diamètre ≤ 1) et dist elle-même sont de type négatif au sens de Manurangsi 2018 et d'Arora 2008 : √dist = ‖φ(x) − φ(y)‖ avec φ(x) = √(Q/2)·v_x ;
- dans Rothvoss 2016, on prend les v_x tels quels : normes 1 ∈ [1/8, 2] ; inégalité avec v₀ = 0 vraie, car 0 ≤ ⟨v_x, v_y⟩ ≤ 1 ;
- dans Chang 2024, la distance dist (sur des horaires distincts) est (1/4, 1/2)-quasi-symétriquement hilbertienne : si dist(x, y) ≤ dist(x, z)/4, alors ‖φ(x) − φ(y)‖ = √dist(x, y) ≤ ½·√dist(x, z). L'injection φ est injective sur des horaires distincts. On peut donc prendre s = 1/4, ε = 1/2 et β = 4^{−2α}.

**Étalement.** Il n'est demandé que par Manurangsi 2018 (α-étalement sur les points) et, sous une autre forme, par Rothvoss 2016 (|B(i, 1/8)| ≤ 3n/4, soit au plus les trois quarts des points à distance ≤ Q/16 de chacun). Il porte sur l'ensemble des points, pas sur les étiquettes.
- Pour X = K × K avec K équilibré : la proposition 18 (v) du cycle 89 donne une distance moyenne ≥ Q(1 − 2/r) sur les couples ordonnés, diagonale comprise, donc α = 1 − 2/r pour dist/Q.
- Dans le modèle à horaires libres, les horaires des clauses ne sont pas contraints : l'ensemble des horaires peut ne pas être étalé. La forme par paires (Arora 2008, Chang 2024) n'exige pas d'étalement. Seules comptent les étiquettes éloignées : la propriété qui les fournit est l'expansion de la formule (point 5).

**Points confondus.**
- Manurangsi 2018 : admis (pseudo-métrique), comptés comme éléments.
- Rothvoss 2016 : admis (V est un ensemble d'indices).
- Arora 2008 et Chang 2024 : espaces métriques, donc points distincts.
- Dans le modèle, on travaille sur l'ensemble des **horaires distincts** qui apparaissent dans X. Une étiquette (a, d) est une paire de deux de ces points. Il n'y a rien à fusionner, et **n du théorème = N(X)**. Avec la mesure de comptage de Chang 2024, le rapport des boules est ≤ N(X) ; une mesure pondérée (par exemple par les multiplicités) donnerait un rapport local, parfois meilleur `[déduit]`.

**Échelle.** Le seuil « éloignée au seuil s » (dist(a, d) ≥ sQ) se traduit par τ = sQ dans Chang 2024, et par Δ = 16sQ dans Arora 2008 (paires à distance ≥ Δ/16).

## Point 4 · Tentative de déduction

**Théorème employé : Chang 2024, théorème 3** (le plus général des énoncés lus ; il contient l'échelle d'Arora 2008 en λ ≍ 1/√log N).

**Énoncé obtenu `[déduit, à vérifier par le cycle]`.** Soit X un ensemble fini d'étiquettes, N = N(X), s ∈ ]0, 1], E_s(X) = #{ (a, d) ∈ X : dist(a, d) ≥ sQ }. Pour tout entier R avec 1 ≤ R ≤ βsQ/2 :

  c_X(R) ≥ κ₀ · N^{−(R/(βsQ))²} · E_s(X),

avec β = 4^{−2α}, et α, κ₀ les constantes universelles non chiffrées de Chang 2024. Sur tout corps.

**Déduction pas à pas.**
1. M = ensemble des horaires distincts de X, avec d = dist et μ = mesure de comptage. Hypothèses du théorème vérifiées au point 3, avec (s, ε) = (1/4, 1/2).
2. τ = sQ ; λ = R/(βsQ) ≤ 1/2. Pour chaque étiquette éloignée (a, d), on prend x = a et y = d (dist(a, d) ≥ τ). Alors P^τ[a ∈ Z et dist(d, Z) ≥ λβτ = R] ≥ κ₀·(μ(B(d, 19βτ))/μ(B(d, βτ)))^{−λ²} ≥ κ₀·N^{−λ²}, car μ(B(d, βτ)) ≥ 1 (le point d) et μ(B(d, 19βτ)) ≤ N.
3. Pour Z fixé, on pose φ(x) = min(dist(x, Z), R) sur tout [r]^Q. φ est entière et 1-lipschitzienne. Si a ∈ Z et dist(d, Z) ≥ R, alors φ(d) − φ(a) = R.
4. Par le fait acquis « Potentiel », c_X(R) ≥ #{ u ∈ X : φ(d_u) − φ(a_u) ≥ R } pour ce Z. En moyenne sur Z, ce nombre est au moins κ₀·N^{−λ²}·E_s(X). Un Z au moins atteint la moyenne.

**Réponse à la question 2.**
- Fraction constante : si R/Q ≤ βs/√(ln N) (et ≤ βs/2), alors N^{−λ²} ≥ e^{−1}, donc c_X(R) ≥ (κ₀/e)·E_s(X). C'est l'échelle 1/√log N d'ARV et de Lee, retrouvée aussi par Arora 2008 avec p à la place de κ₀/e.
- Au-delà, jusqu'à R/Q = βs/2 : décroissance en N^{−κt²}, t = R/Q, κ = 1/(βs)². Le dossier H montre, sur le cube binaire recopié, que cette forme est la bonne à constante près dans l'exposant (cycle 89, théorèmes 3 et 11).
- Au-delà de βsQ/2 : le théorème ne dit rien. On sait seulement que c_X peut valoir 0 (toutes les étiquettes à distance < R) ou |K|(|K| − 1)/2 (codes) : aucune borne uniforme en (R/Q, N, E_s) n'est possible sans autre hypothèse.

**Ce qui pourrait faire échouer la déduction.**
1. *Sens de la paire.* Arora 2008 met y dans U ; Chang 2024 met x dans Z. Il faut choisir x = a dans Chang 2024, ou échanger les rôles dans Arora 2008. Sans conséquence, mais à écrire.
2. *Injectivité.* Chang 2024 demande un plongement injectif : il faut travailler sur les horaires distincts, pas sur un multi-ensemble. C'est le cas ici.
3. *Constantes.* α et κ₀ ne sont pas chiffrées. La borne est un ordre de grandeur. Un niveau 3 « avec constantes » pour la question 2 n'est pas accessible par cette voie, ce que l'énoncé du cycle permet.
4. *Statut de la source.* Chang 2024 est une prépublication ; sa preuve n'a pas été lue. Arora 2008 est publié, mais sa preuve n'y est qu'esquissée. Le cycle devrait le dire.
5. *Plage λ ≤ 1/2.* Elle limite R à βsQ/2, une petite fraction de Q.
6. *Choix de τ.* On peut aussi prendre τ égal à la distance de chaque étiquette, mais la loi P^τ dépend de τ : il faut un seul τ pour toutes les étiquettes comptées. D'où le seuil s.

## Point 5 · La famille de formules

**Énoncé publié employé.** Brito 2022 (Brito, Dumitriu et Harris), lu sur ar5iv, `https://ar5iv.labs.arxiv.org/html/1804.07808`, théorème 4 `[lu : énoncé ; preuve non lue]`. Modèle : graphe biparti simple uniforme, parties de tailles n ≤ m, degrés d₁ à gauche et d₂ à droite. Le modèle de configuration peut créer des arêtes multiples, mais la probabilité d'un graphe simple reste minorée par une constante. Conclusion : asymptotiquement presque sûrement, la deuxième valeur propre η de la matrice d'adjacence vérifie η ≤ √(d₁ − 1) + √(d₂ − 1) + ε_n, avec ε_n → 0. Pour d₁ = d₂ = 3 : η ≤ 2√2 + o(1). Publié en revue en 2022, d'après la page arXiv `[lu]` (référence dans la ligne de bibliographie).

**Autre source.** Friedman 2004 (prépublication ; version de revue Friedman 2008), page de résumé lue `[résumé seulement]` : pour d > 2 fixé, un graphe d-régulier aléatoire a une deuxième valeur propre ≤ 2√(d − 1) + ε avec probabilité → 1. Que la borne porte sur toutes les valeurs propres autres que d, en valeur absolue : `[de mémoire]`. Le revêtement double d'un graphe 3-régulier H (variables = sommets, clause v = voisinage de v) donne une formule du type voulu `[déduit]`. Constructions explicites de graphes 3-réguliers ramanujiens : non relues, `[non vérifié]`.

**La famille.** F_n : n variables, n clauses, chaque clause a exactement trois variables distinctes, chaque variable trois occurrences ; signes quelconques ; graphe d'incidence B simple avec η(B) ≤ 2√2 + ε. M = 3n.

**Lemme de coupe `[déduit, élémentaire]`.** Soit N la matrice d'incidence n × n et G = NNᵀ − 3I : c'est le multigraphe 6-régulier sur les variables, où chaque clause place un triangle. Ses valeurs propres autres que 6 sont ≤ η² − 3 ≤ 5 + ε₁, avec ε₁ = (2√2 + ε)² − 8. Par le quotient de Rayleigh appliqué à 1_S − (|S|/n)·1, on obtient e_G(S, Sᶜ) ≥ (1 − ε₁)·|S|·|Sᶜ|/n ≥ (1 − ε₁)·|S|/2 pour |S| ≤ n/2. Pour un partage en parties de taille ≤ n/2, la somme sur les parties donne au moins (1 − ε₁)·n/4 arêtes coupées. Une clause coupée porte au plus 3 arêtes coupées, une clause entière aucune. **Au moins (1 − ε₁)·n/12 clauses ont leurs variables dans au moins deux parties.**

**Énoncé le plus simple qui garantit la propriété demandée.** « La deuxième valeur propre du graphe biparti d'incidence, (3, 3)-régulier, est au plus 3 − δ » (un trou spectral) donne, par le même calcul, une fraction constante de clauses coupées. Il faut des parties de taille ≤ n/2, donc 2n/r ≤ n/2, soit r ≥ 4. Les cas r = 2 et r = 3 coûtent déjà 2n/r ≥ 2n/3 dans l'exposant.

**De la coupe aux étiquettes éloignées `[déduit]`.** À la position t, les parties sont les classes { v : a_v(t) = g }, de taille ≤ 2n/r. Une clause coupée a au moins une occurrence avec a_v(t) ≠ d_e(t), quel que soit d_e(t). Donc Σ_{(e,v)} dist(a_v, d_e) ≥ (1 − ε₁)·nQ/12, soit une moyenne ≥ γQ par occurrence, avec γ = (1 − ε₁)/36. Avec s = γ/2, au moins 3n(γ − s)/(1 − s) ≥ (1 − ε₁)·n/24 occurrences sont éloignées au seuil s. Le nombre d'étiquettes éloignées est au moins ce nombre divisé par h.

**Plancher `[déduit, conditionnel à Chang 2024 ; esquisse à refaire par le cycle]`.** On pose t = R/Q et m_s le nombre d'occurrences éloignées.
- Lignes de mesure : L = r·h·c_X(R) ≥ r·κ₀·N^{−λ²}·m_s, avec λ = t/(βs). Le facteur h se simplifie.
- Exposant : E ≥ 2n/r + L·log₂(2|X| + 1) + log₂ C_q, avec log₂ C_q ≥ q·log₂(n/q) et q = ⌊3nt⌋.
- Si t > βs/2 : q est linéaire en n, et E = Ω(n).
- Sinon : en minimisant 2n/r + r·κ₀·m_s·N^{−λ²} sur r, puis en utilisant N ≤ 2n, on obtient E ≥ c₁·n·exp(−t²·ln(2n)/(2β²s²)) + 3nt·log₂(1/(3t)) − O(log n). En équilibrant les deux termes, t ≍ √(log log n/log n), d'où :

  **E*_libre(F_n) ≥ c·n·(log log n)^{3/2}/√log n** pour n assez grand, avec c > 0 non chiffrée.

- Le facteur log₂(2|X| + 1) ≥ log₂(N + 1) (car N ≤ 2|X|) ne change que la constante.
- **Comparaison.** Le cadrage annonçait n·log log n/√log n avec la seule échelle d'ARV. Le cas peuplé donne n·(log log n)²/√log n. L'écart restant est un facteur √(log log n). Il vient de ce que la borne N^{−κt²} est juste pour le cube binaire, alors que l'équilibre impose un grand alphabet (r ≳ √log n), où la vraie décroissance peut être plus rapide.

**Exemple limite : clauses disjointes.** Si les clauses n'ont aucune variable commune, on peut mettre dans chaque groupe des clauses entières et prendre d_e = a_v pour toutes les occurrences : X est fait d'étiquettes (a, a), c_X = 0, et l'exposant se réduit à 2n/r + log₂(2Qr) + log₂ C_q `[déduit]`. Un plancher ne peut donc pas valoir pour toutes les formules : il faut une hypothèse d'expansion.

## Point 6 · Antériorité (R1)

Requêtes faites le 8 décembre 2026, toutes génériques, dans le moteur de recherche web :
1. `minrank lower bound graph defined by Hamming distance "minrank"` ;
2. `"index coding" "sparsest cut" OR "negative type" OR "random zero sets" lower bound broadcast rate` ;
3. `minimum rank matrix prescribed zero pattern nonzero diagonal lower bound isoperimetry geometric graph` ;
4. `index coding side information geometric graph distance threshold minrank unit disk` ;
5. `matrix rigidity lower bound "identity" matrix support pattern rank "zero pattern" distance graph Hamming` ;
6. `metric labeling ARV "random zero sets" application rank lower bound OR communication complexity lower bound` ;
7. `"minrank" OR "Haemers bound" "Hamming graph" OR "distance graph" OR "geometric graph" lower bound`.

**Ce qui est revenu, et pourquoi cela ne s'applique pas.**
- **Codage d'index sur graphes de disques.** Agarwal 2019 (Agarwal, Flodin et Mazumdar), page de résumé lue `[résumé seulement]` : approximations à facteur constant du débit de diffusion pour les graphes de disques, par programmes linéaires. C'est le seul travail trouvé où l'information latérale est géométrique. Il construit des codes (bornes supérieures) ; le résumé ne mentionne ni minorant du minrang ni théorème de séparation.
- **Minrang de motifs « ensembles trompeurs ».** Pourmoradnasseri 2016 (Pourmoradnasseri et Theis), page de résumé lue `[résumé seulement]` : rang minimal des matrices à diagonale non nulle et à motif de zéros aléatoire (pour chaque paire hors diagonale, l'un des deux coefficients est nul). Rang Ω(n) pour plusieurs densités ; la borne √n de Dietzfelbinger 1996 est citée `[résumé seulement]`. Le motif est aléatoire, pas défini par une distance.
- **Minrang de graphes aléatoires ou à sous-graphe interdit.** Golovnev 2018, Haviv 2012, Haviv 2018, Haviv 2018b : déjà au carnet. Ce sont des arguments de comptage, sans géométrie.
- **Programmes linéaires d'entropie.** Blasiak 2010 et sa suite sur les produits : minorants informationnels, sans distance (déjà au dossier H).
- **Rigidité et rang à motif imposé.** Barak 2011 (matrices de dessins), extrait de recherche `[résumé seulement]` : rang ≥ n − (qtn/2k)² pour les matrices de dessins (q, k, t), par le seul motif de support. Le motif est combinatoire (intersections bornées), pas métrique. Les extraits sur la rigidité restreinte aux positions non nulles ne minorent pas un rang à support prescrit par une distance.
- **Étiquetage métrique, complexité de communication** : aucun résultat ne relie ARV ou les ensembles nuls aléatoires à un rang.
- **Suites du manuscrit OpenAI 2026** : le dossier H n'avait trouvé aucun travail public qui borne le nombre de mesures ; requête non refaite.

**Conclusion.** Aucun résultat publié trouvé qui :
- encadre c_X(R) pour un X qui n'est pas tout [r]^Q × [r]^Q ;
- minore un rang « identité moins M » à support prescrit par une distance sur un ensemble de points quelconque ;
- ou emploie un théorème de séparation métrique (ARV, Lee, Arora 2008, Chang 2024) pour minorer un minrang ou une longueur de code d'index.

Les principes employés sont publiés séparément : le bloc triangulaire (Bar-Yossef 2011), les ensembles nuls aléatoires (Arora 2008, Chang 2024). Leur assemblage par un potentiel lipschitzien n'a pas été trouvé. Sept requêtes ne prouvent pas l'absence.

## Non vérifié

- Les preuves de Chang 2024 (théorème 3) et de Brito 2022 (théorème 4) n'ont pas été lues. Chang 2024 est une prépublication.
- Le théorème 3.1 d'Arora 2008 n'est qu'esquissé dans l'article ; la preuve complète est dans la version longue de Lee 2005, en PDF, non ouverte.
- Lee 2005, Arora 2009 et Arora 2004 : PDF seulement, non ouverts.
- Les constantes α, κ₀ (Chang 2024), C, p (Arora 2008), c′ (Rothvoss 2016) et Ω_{α,r} (Manurangsi 2018) ne sont chiffrées nulle part dans ce qui a été lu.
- Le passage « métrique de type négatif ⇒ (1/4, 1/2)-quasi-symétriquement hilbertien » est ma vérification, pas un énoncé lu.
- Toutes les marques `[déduit]` : énoncé de la question 2, lemme de coupe, passage aux étiquettes éloignées, plancher en (log log n)^{3/2}, exemple des clauses disjointes. Rien n'a été relu par un tiers. Le calcul du plancher est une esquisse : les termes d'ordre inférieur et la plage de n ne sont pas contrôlés.
- Friedman 2004 sous sa forme en valeur absolue, et l'existence de constructions explicites de graphes 3-réguliers ramanujiens non bipartis : de mémoire.
- Agarwal 2019, Pourmoradnasseri 2016, Dietzfelbinger 1996, Barak 2011 : résumés ou extraits de recherche seulement.

## Sources

- Manurangsi 2018 — P. Manurangsi, L. Trevisan, arXiv:1807.09898 `[lu : ar5iv, définitions 3.5 et 3.6, note sur les pseudo-métriques, théorème 3.7 et remarque]`.
- Rothvoss 2016 — T. Rothvoss, arXiv:1607.00854 `[lu : ar5iv, théorèmes 4 et 6, lemmes 5 et 7, constantes]`.
- Arora 2008 — S. Arora, J. R. Lee, A. Naor, arXiv:math/0508154 `[lu : ar5iv, section 3, théorème 3.1, définition 3.2, lemme 3.5, statut de la preuve]`.
- Chang 2024 — A. Chang, A. Naor, K. Ren, arXiv:2410.21931 `[lu : arXiv HTML v3, définition 2, théorèmes 1, 3, 4, 7, 8 ; preuves non lues]`.
- Lee 2005 — J. R. Lee, SODA 2005 `[non ouvert : PDF ; attribution lue chez Rothvoss 2016, Manurangsi 2018, Arora 2008]`.
- Arora 2009 — S. Arora, S. Rao, U. Vazirani, version de revue d'ARV `[non ouvert : PDF]`.
- Arora 2004 — même titre, version de conférence `[non ouvert : PDF]`.
- Chawla 2005 — S. Chawla, A. Gupta, H. Räcke `[cité par Arora 2008, non lu]`.
- Brito 2022 — G. Brito, I. Dumitriu, K. D. Harris, arXiv:1804.07808 `[lu : ar5iv, théorème 4 et modèle ; page arXiv pour la revue]`.
- Friedman 2004 — J. Friedman, arXiv:cs/0405020 `[résumé seulement : page arXiv]` ; Friedman 2008, version de revue `[non lu]`.
- Agarwal 2019 — A. Agarwal, L. Flodin, A. Mazumdar, arXiv:1807.07193 `[résumé seulement : page arXiv]`.
- Pourmoradnasseri 2016 — M. Pourmoradnasseri, D. O. Theis, arXiv:1608.07038 `[résumé seulement : page arXiv]`.
- Dietzfelbinger 1996 — borne √n du rang des matrices d'ensembles trompeurs `[cité par Pourmoradnasseri 2016, non lu]`.
- Barak 2011 — B. Barak, Z. Dvir, A. Wigderson, A. Yehudayoff, rangs des matrices de dessins, arXiv:1009.4375 `[résumé seulement : extrait de recherche]`.
- Golovnev 2018, Haviv 2012, Haviv 2018, Haviv 2018b, Blasiak 2010, Bar-Yossef 2011 `[déjà au carnet ; extraits de recherche revus, rien de nouveau]`.
- Kintali 2026, OpenAI 2026 `[lus dans le carnet : fiche de Kintali 2026, énoncé du cycle]`.
- Pièces du carnet : [énoncé du cycle](../01_PROBLEM/cycle-0093/spec.md), [cadrage du 8 décembre](../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md), dossiers [G](route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md), [démonstration v2 du cycle 89](../05_PROOFS/DRAFTS/CYC-0089-v2.md).
