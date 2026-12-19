# G · Métriques de type négatif : séparer deux grandes parties d'un ensemble de mots étalé

Statut — Dossier de bibliothécaire (agent Claude Opus), route « Accélérer 3-SAT ». Hypothèse du lead vérifiée (la distance de Hamming est de type négatif, et même ℓ₁). Déduction de la cible faite à partir d'énoncés publiés lus sur des pages HTML (ar5iv, arXiv) ; aucun PDF ouvert ; constantes jamais explicites dans les sources lues. Rien n'est au registre.  
Relevé — 2026-12-08

## Questions et réponses

**Un ensemble de N mots de [r]^Q, étalé en distance de Hamming, contient-il deux parties de taille linéaire à distance b·Q/√log N ?** Oui. La distance de Hamming divisée par Q est une métrique de type négatif de diamètre au plus 1, et le théorème de structure d'ARV, sous la forme de Lee 2005 réécrite par Manurangsi 2018 (théorème 3.7), donne deux parties de taille Ω(N) à distance Ω(1/√log N) après normalisation. Les constantes ne dépendent que de l'étalement ; aucune source lue ne les chiffre.

**Cela lève-t-il l'obligation O1 du cycle 89 ?** En partie seulement. Comme N ≤ r^Q, la séparation garantie vaut au moins b·√(Q/log r) : sous l'écart-type quand K est dense. Elle ne dépasse √Q que si |K| = e^{o(Q)}. Pour R ≫ √Q sur un K dense, il faudrait une version « petite mesure » (deux parties de mesure μ à distance Q·√(log(1/μ)/log N)) que je n'ai trouvée publiée nulle part ; elle donnerait O1 avec κ = O(log r).

**La variante à deux familles et à liste de paires est-elle publiée ?** Pas sous cette forme, mais elle se déduit en quelques lignes du théorème 3.1 d'Arora 2008 (ensembles nuls aléatoires pour les métriques de type négatif, lu sur ar5iv) : une fraction p de la liste est séparée à distance Ω(Q/√log N), d'où S et T de taille ≥ p·|liste|/3.

## Ce que le carnet savait déjà

Requêtes tapées le 8 décembre 2026 depuis la racine du projet.

- `memoire.py mots "type négatif ARV séparation Hamming"` : aucune fiche ne contient tous les mots ; les plus proches sont la [fiche du cycle 89](../../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md), le [cadrage de la route](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md), la fiche 86 (recâblage, test de densité sur la sphère) et des familles de veille sans rapport (087, 132, 166, 190).
- `memoire.py mots "minrang code d'index interpolation"` : le cadrage, la [résolution du codage d'index par le minrang](../../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md), la résolution « ETH vue comme un permanent creux ».
- `mots_sens.py`, trois questions, -k 10 :
  - « séparer deux grandes parties d'un ensemble de mots étalé en distance de Hamming » : familles 166, 099, 073, 182, 190, 098, 089, 084, 324 ; « deux preuves de VP ≠ VNP par la méthode ». Rien sur la séparation de parties.
  - « plongement euclidien et coupe la plus creuse, théorème de structure » : familles 117, 343, 031, 260, 089, 292, 172, 324 ; le cadrage T1 ; le dépôt 45ck. La famille 117 est la seule pertinente.
  - « minorer le minrang ou le nombre de mesures par une géométrie de distances » : cadrage (section T2), codage d'index, fiche du cycle 89, familles 084, 121, 344, 081, 193, 094, 073.
- `grep` de « Arora 2009 », « Linial 1995 », « Expander flows », « sparsest cut », « coupe la plus creuse », « type négatif » dans `fiches/` et `laboratoire/02_LITERATURE/` : la [famille 117](../../../fiches/openai-math-117/README.md) et ses [travaux antérieurs](../coupes-a-demande-uniforme-travaux-anterieurs.md) (deux manuscrits OpenAI du 24 septembre 2026 sur la coupe la plus creuse uniforme ; M2 construit un écart d'intégralité c·√log n/(log log n)³ pour la relaxation de Goemans–Linial, ce qui montre qu'ARV est presque optimal) ; ailleurs, « Arora 2009 » désigne le livre d'Arora et Barak. Les lignes ARV (BIB-00305) et Linial 1995 (BIB-04390) existent dans la bibliographie, « cité, non lu ».
- Lues en entier : la fiche du cycle 89, la résolution du codage d'index, les sections 0, 1, 2 et 7 de la [démonstration v2 du cycle 89](../../05_PROOFS/DRAFTS/CYC-0089-v2.md) ; le cadrage en partie (questions, ce qui manquait, témoin, ce que le carnet savait).
- **Bilan.** Le carnet n'avait jamais employé ARV ni les métriques de type négatif dans la route 3-SAT. Le vocabulaire utile est celui du cycle 89 : horaires a, d ∈ [r]^Q ; étiquettes u = (a_u, d_u) ; potentiel φ entier et 1-lipschitzien ; bloc triangulaire sur un ensemble sans cycle (lemme 2) ; borne c_{K×K}(R) ≥ #{(a, d) ∈ K² : φ(d) − φ(a) ≥ R} (théorème 16 iii) ; obligation O1 : trouver φ avec P[φ(d) − φ(a) ≥ R] ≥ e^{−κR²/Q}/poly(Q) pour K équilibré. Le lien avec la question posée : si S, T ⊂ K vérifient dist(S, T) ≥ R, alors φ(x) = min(dist(x, S), R) est entier, 1-lipschitzien, nul sur S, égal à R sur T, et P[φ(d) − φ(a) ≥ R] ≥ (|S|/|K|)·(|T|/|K|) `[déduit]`.

## 2. Le théorème de structure d'ARV : énoncé exact

**Vérification de l'hypothèse du lead `[déduit, élémentaire]`.** Pour x ∈ [r]^Q, soit v_x = (e_{x_t})_t/√Q ∈ ℝ^{rQ}. Alors ‖v_x‖² = 1 et ‖v_x − v_y‖² = Σ_t ‖e_{x_t} − e_{y_t}‖²/Q = 2·dist(x, y)/Q. Les carrés des distances vérifient l'inégalité triangulaire, puisque dist est une métrique. La distance dist/Q est donc de type négatif (√ de la distance euclidienne au carré, au facteur ½ près), de diamètre au plus 1. Elle est même ℓ₁ : dist(x, y) = ½‖v_x − v_y‖₁·√Q.

**Forme d'Arora 2009 (revue) et d'Arora 2004 (conférence)** `[de mémoire pour les définitions ; résumé seulement pour les pages de notice]`. Vecteurs unité v_1, …, v_n (représentation unité ℓ₂² : ‖v_i‖ = 1 et inégalités triangulaires sur les carrés) ; « c-spread » : Σ_{i<j} ‖v_i − v_j‖² ≥ c·n² ; « Δ-separated » : ‖v_i − v_j‖² ≥ Δ pour tout i ∈ S, j ∈ T. Conclusion : il existe S, T de taille ≥ c′n, Δ-séparés, avec c′ = c′(c). Les pages de notice lues (Princeton, pour la conférence et pour la revue) ne donnent qu'un résumé : un « théorème géométrique sur les projections de points de ℝ^d », prouvé par concentration de la mesure.

**Dépendance de Δ en n.** C'est le point important.
- Rothvoss 2016, section 6 `[lu, ar5iv]` : la preuve d'ARV ne donnait le théorème que pour Δ = Θ((log n)^{−2/3}) ; l'énoncé avec Δ = Θ(1/√log n) est « first proven by Lee ». Il ajoute qu'ARV avait besoin de beaucoup de travail en plus pour obtenir l'approximation en O(√log n).
- Manurangsi 2018, remarque après le théorème 3.7 `[lu, ar5iv]` : même attribution ; ARV donne Ω(1/(log m)^{2/3}), Lee 2005 donne Ω(1/√log m).
- Je n'ai pas pu vérifier si la version de revue (2009) intègre l'amélioration de Lee : les deux pages de l'ACM ont refusé l'accès, le texte n'existe qu'en PDF. Manurangsi 2018 cite la version de revue avec la puissance 2/3 `[lu]`, ce qui suggère qu'elle ne l'intègre pas.

**Forme de Rothvoss 2016, théorème 4** `[lu, ar5iv]`. n vecteurs de ℝ^m avec 1/8 ≤ ‖v_i‖² ≤ 2, inégalités triangulaires sur les carrés, et |B(i, 1/8)| ≤ (3/4)n pour tout i. Un algorithme polynomial trouve, avec probabilité constante, L, R de taille Ω(n) avec d(L, R) ≥ Δ = Θ(1/√log n). Le mot « spread » n'y figure pas : l'étalement est remplacé par l'absence de boule lourde.

**Forme métrique de Manurangsi 2018, théorème 3.7** `[lu, ar5iv ; la racine carrée, perdue dans le texte aplati, est dans la source LaTeX]`. Pour α, r > 0 et m entier, toute métrique de type négatif (X, d) de diamètre ≤ 1, α-étalée (Σ_{x,y} d(x, y) ≥ α|X|²) et (r, m)-creuse (|B(x, r)| ≤ m pour tout x) contient T, T′ disjoints de taille Ω_{α,r}(|X|) avec d(T, T′) ≥ Ω_{α,r}(1/√log m). Avec m = |X|, c'est l'énoncé usuel. Attribution : ARV et Lee 2005 ; Lee n'énonce que m = |X|, et les auteurs déduisent la forme creuse de ses lemmes 4.1 et 4.2.

**Points confondus.** Manurangsi 2018, note 3 `[lu]` : la métrique peut être une pseudo-métrique. Les multi-ensembles sont donc admis ; n compte alors les points avec multiplicité. On peut aussi fusionner les copies : la séparation entre ensembles ne change pas et log n diminue.

**Poids.** Arora 2008, théorème 3.1 `[lu, ar5iv]`, combine ARV, Lee 2005 et la repondération de Chawla 2005 ; sa preuve emploie des poids entiers sur les paires. Une version à poids sur les points se ramène à la duplication. Je n'ai pas trouvé d'énoncé où log n serait remplacé par l'entropie ou par le logarithme du nombre de points distincts, sauf la forme creuse et la forme à croissance locale (Chang 2024, section 4).

**Constantes explicites.** Aucune trouvée. Rothvoss 2016 `[lu]` : c′ est une petite constante absolue, c := (c′/2)², aucune valeur numérique ; Δ = Θ_c(1/√log n). Sherman 2009 `[résumé seulement]` : version algorithmique, bornes asymptotiques seulement. Arora 2008 `[lu]` : constantes C ≥ 1 et 0 < p < 1/2 non chiffrées. Arora, Hazan et Kale 2004 (version rapide en Õ(n²)) : non lu ; je ne sais pas s'il chiffre les constantes `[non vérifié]`. Lee 2005 : PDF seulement, non ouvert.

## 3. La couverture par couplages et la variante à deux familles

**Énoncé du cœur, forme de Rothvoss 2016, théorème 6 (attribué à ARV et Lee 2005)** `[lu, ar5iv]`. Sous les hypothèses du théorème 4, pour toute constante c > 0 il existe Δ = Θ_c(1/√log n) tel que, pour g gaussien standard de ℝ^m, en posant

  E(g) = { (i, j) : ⟨v_j − v_i, g⟩ ≥ 2 et ‖v_i − v_j‖² ≤ Δ },

on ait E_g[β(E(g))] ≤ c·n, où β est la taille d'un plus grand couplage. Autrement dit : en moyenne sur la direction, il n'y a pas de grand couplage de paires proches (≤ Δ) et étirées (écart de projection ≥ 2). Le lemme 7 fait la réduction : si le théorème 4 échouait, on aurait V′ de taille ≥ c·n où chaque point a une arête sortante et une entrante avec probabilité ≥ c/8.

**Forme d'origine** `[de mémoire]` : ARV parlent d'ensembles « (σ, δ, c′)-matching covered » : pour une fraction δ des directions u, un couplage de c′n paires à distance ≤ Δ et d'écart de projection ≥ σ/√d. Le chaînage de k couplages donne des paires à distance ≤ kΔ et d'écart kσ ; la queue gaussienne et la concentration de la mesure bornent k, d'où la contradiction. L'expression « matching-chaining argument at the heart of their proof » est de Sherman 2009 `[résumé seulement, page arXiv lue]`.

**La variante demandée.** P = A ∪ Δ′, une liste L de paires (a, d), a ∈ A, d ∈ Δ′, toutes à distance ≥ c·Q, chaque point dans au plus trois paires ; on veut S ⊂ A, T ⊂ Δ′ séparés de R avec une fraction constante de L dans S × T.

- **Ce qui est publié et lu.** Arora 2008, théorème 3.1 `[lu, ar5iv]` : il existe C ≥ 1 et 0 < p < 1/2 tels que, pour toute métrique (Y, d) de type négatif à n points et tout Δ > 0, il existe une loi μ sur les parties U ⊂ Y telle que, pour tous x, y avec d(x, y) ≥ Δ/16, μ{U : y ∈ U et d(x, U) ≥ Δ/(C√log n)} ≥ p. Ce sont les « ensembles nuls aléatoires » (définition 3.2). La version récente de Chang 2024 `[lu : résumé, page arXiv]` remplace √log n par √(1 + log(|B(y, κβτ)|/|B(y, βτ)|)) et vaut pour toute métrique qui se plonge quasi symétriquement dans un espace de Hilbert, ce qui contient les métriques de type négatif `[déduit : l'identité de (X, d) vers (X, √d) est quasi symétrique, de module t ↦ √t]` ; elle donne aussi Θ(√log n) pour l'écart d'intégralité de Goemans–Linial à demandes générales.
- **Déduction** `[déduit ici, à faire relire]`. On travaille avec d = dist/Q sur les points distincts de P (n ≤ N). On pose Δ = 16c, de sorte que chaque paire de L vérifie d(a, d) ≥ Δ/16. Pour U tiré selon μ, chaque paire est « bonne » (a ∈ U et dist(d, U) ≥ R := 16c·Q/(C√log n)) avec probabilité ≥ p. Il existe donc U pour lequel au moins p·|L| paires sont bonnes. On pose S = {a : (a, d) bonne} ⊂ U ∩ A et T = {d : (a, d) bonne} ⊂ Δ′. Tout d ∈ T est à distance ≥ R de U, donc de S : dist(S, T) ≥ R. Chaque point étant dans au plus trois paires, |S|, |T| ≥ p|L|/3. Une fraction p de L tombe dans S × T. Le potentiel φ(x) = min(dist(x, U), R) est entier, 1-lipschitzien et vaut 0 en a, R en d pour toute paire bonne.
- **Ce que la déduction n'emploie pas.** Ni l'étalement global de P, ni la borne de degré (sauf pour la taille de S et T), ni le fait que A et Δ′ soient disjoints. Elle ne donne pas de constantes.
- **Demandes générales.** Chawla 2005 `[résumé seulement]` : plongement des métriques de type négatif dans ℓ₂ de distorsion O(log^{3/4} n), d'où O(log^{3/4} k) pour la coupe la plus creuse à demandes générales. Arora 2008 `[lu : résumé]` : distorsion O(√log n · log log n), et O(√log k · log log k) pour des demandes portées par k points. Ces plongements donnent une séparation moyenne sur les paires de demande, pas directement deux ensembles ; c'est le théorème 3.1, étape interne de leur preuve, qui donne la forme voulue.

## 4. Version à petite mesure, forme « queue gaussienne »

**Ce que j'ai cherché.** Un énoncé : deux parties de mesure ≥ μ à distance Ω(√(log(1/μ)/log N)) en distance au carré normalisée.

**Non trouvé publié.** Ni dans Rothvoss 2016, ni dans Arora 2008 (« small sets » n'y désigne que ζ_k, le maximum sur les parties de taille ≤ k), ni dans Manurangsi 2018 `[lu]`. Les deux formes voisines publiées sont d'une autre nature :

- **Forme creuse** (Manurangsi 2018, théorème 3.7 `[lu]`) : si chaque boule de rayon r contient au plus m points, la séparation est Ω_{α,r}(1/√log m). Pour [r]^Q avec r constant, une boule de Hamming de rayon ρQ contient environ exp(Q·(H(ρ) + ρ·log(r − 1))) mots, donc log m reste d'ordre Q dès que ρ est fixé `[déduit]` : aucun gain sur un K dense, sauf à faire tendre ρ vers 0, ce que les constantes Ω_{α,r} ne permettent pas.
- **Forme à croissance locale** (Chang 2024 `[lu : résumé]`) : la séparation à l'échelle τ est βτ/√(1 + log(|B(y, κβτ)|/|B(y, βτ)|)). Sur [r]^Q, à τ d'ordre Q, ce rapport de boules est exponentiel en Q `[déduit]` : même conclusion.

**Expansion des petits ensembles.** Elle va dans l'autre sens : elle cherche de petits ensembles à bord faible, et la perte grandit quand la mesure diminue.
- Bansal 2011 `[lu : page arXiv et définitions sur ar5iv]` : approximation bicritère en O(√(log n · log(1/ρ))) pour l'expansion des ensembles de mesure ≤ ρ. L'outil est le « séparateur orthogonal » (définition 2.2, théorème 2.2, attribué à Chlamtáč 2006) : une loi sur les parties S telle que P(u ∈ S) = α‖u‖², que deux vecteurs éloignés soient rarement ensemble dans S (facteur 1/m), et que P(1_S(u) ≠ 1_S(v)) ≤ αD‖u − v‖², avec D = O_β(√(log n · log m)). C'est une borne supérieure sur la probabilité de couper, pas une séparation en distance.
- Raghavendra 2010 `[lu : page de l'auteur, résumé]` : approximation du profil spectral Λ_G(δ) à un facteur log(1/δ) ; la borne « conductance O(√(Λ log(1/δ))) pour un ensemble de volume O(δ) » est rapportée par un résultat de recherche `[résumé seulement]`.

**Pourquoi la forme cherchée est plausible** `[déduit, non démontré]`. Elle est juste aux deux bouts : μ constant redonne ARV, μ = 1/N redonne deux points à distance constante (l'étalement suffit). Elle est juste sur le cube {0,1}^Q : deux demi-espaces {Σx ≤ Q/2 − R/2} et {Σx ≥ Q/2 + R/2} ont une mesure ≈ e^{−R²/(2Q)}, donc R/Q ≈ √(log(1/μ)/Q) = √(log(1/μ)/log N). Dans la preuve d'ARV, elle correspond à prendre un seuil de projection σ ≈ √(log(1/μ)) au lieu d'une constante. **Première étape à prouver** : l'analogue du lemme 5 de Rothvoss 2016 (avec probabilité constante sur g, les ensembles {⟨v, g⟩ ≤ −σ} et {⟨v, g⟩ ≥ σ} ont une mesure ≥ c′) au niveau σ ≈ √(2 log(1/μ)) avec mesure ≥ μ. C'est une anticoncentration des projections gaussiennes de K, l'ingrédient même qui manque à O1. Le chaînage du théorème 6 devrait ensuite se transporter, la queue gaussienne gardant la même forme.

## 5. Ce qui fait marcher l'hypothèse : métriques quelconques

**Les expanseurs font tomber la séparation à l'ordre 1/log N** `[déduit, élémentaire ; cadre de Linial 1995 de mémoire]`. Soit G un graphe d-régulier à N sommets, d fixé, d'expansion par sommets ε > 0 : |N(A)| ≥ (1 + ε)|A| pour |A| ≤ N/2. Avec la distance de plus court chemin :
- le diamètre est O(log N), et la distance moyenne est ≥ log_{d}N − O(1) (une boule de rayon k a au plus d^k + 1 points) : la métrique normalisée par le diamètre est étalée ;
- si |S|, |T| ≥ c′N, les voisinages de S et T de rayon k = O(log(1/c′)/ε) dépassent chacun N/2, donc se rencontrent : dist(S, T) ≤ 2k = O(1).
La séparation normalisée est donc O(1/log N), contre Ω(1/√log N) pour le type négatif. Linial 1995 `[de mémoire : ligne BIB-04390, « cité, non lu »]` montre que ces métriques demandent une distorsion Ω(log n) pour se plonger dans ℓ₁ ou ℓ₂ ; Bourgain 1985 `[de mémoire]` donne O(log n) pour toute métrique. Leighton 1999 `[de mémoire]` donne l'écart Θ(log n) entre flot multiflot et coupe, atteint sur les expanseurs.

**Ce qui fait marcher l'hypothèse.** C'est le type négatif, pas l'étalement : l'étalement est le même pour l'expanseur et pour le cube. Pour une métrique quelconque étalée, je n'ai pas trouvé d'énoncé publié qui garantisse deux parties de taille linéaire à distance Ω(1/log N) ; l'expanseur montre qu'on ne peut pas espérer mieux `[non vérifié pour la borne inférieure]`.

**L'ordre 1/√log N est atteint dans notre cadre** `[déduit]`. Sur {0,1}^Q avec N = 2^Q, deux parties de mesure constante sont à distance O(√Q) (concentration de Hamming), soit Q/√log N à constante près : ARV est optimal sur le cube booléen. Sur [r]^Q entier, la vérité est d'ordre √Q, alors qu'ARV donne √(Q/log r) : la perte est un facteur √log r. Côté instances difficiles, la famille 117 (M2) construit un écart d'intégralité c·√log n/(log log n)³ pour la relaxation de Goemans–Linial à demande uniforme.

## 6. Tentative de déduction

**Théorème employé** : Manurangsi 2018, théorème 3.7, avec m = |X| (forme de Lee 2005).

**Traduction.**
- X = P, multi-ensemble de N mots, d = dist/Q. Type négatif : section 2 ci-dessus. Pseudo-métrique admise (note 3). diam(d) ≤ 1.
- α-étalement : Σ_{x,y ∈ P} d(x, y) = N²·(distance moyenne)/Q ≥ c·N². Donc α = c (moyenne sur les couples ordonnés, diagonale comprise ; si l'étalement porte sur les paires distinctes, α = c(1 − 1/N)).
- (r, m)-creux avec m = N : trivial.

**Conclusion.** Il existe S, T ⊂ P disjoints, |S|, |T| ≥ c′(c)·N, avec dist(S, T) ≥ b(c)·Q/√log N. C'est la cible. Pour K équilibré du cycle 89, c = 1 − 2/r (proposition 18 v). Avec φ = min(dist(·, S), R) : P_{a,d∈K}[φ(d) − φ(a) ≥ R] ≥ c′² pour tout R ≤ b·Q/√log|K|.

**Raisons pour lesquelles cela pourrait ne pas s'appliquer, examinées une à une.**
1. **Normalisation.** ARV parle de distance au carré entre vecteurs unité ; ici ‖v_x − v_y‖² = 2·dist/Q. Le facteur 2 passe dans les constantes. Pas d'obstacle.
2. **Points confondus.** Admis (pseudo-métrique). En fusionnant les copies, log N devient le logarithme du nombre de mots distincts : c'est mieux. Pas d'obstacle.
3. **Étalement défini autrement.** Rothvoss 2016 demande l'absence de boule lourde (|B(i, 1/8)| ≤ 3n/4) au lieu de l'étalement. Avec l'étalement c seul, une boule peut porter les trois quarts des points si c est petit : on se ramène alors au cas trivial (la boule contre le reste, à condition de prendre un rayon proportionnel à c). La forme métrique de Manurangsi 2018 prend l'étalement directement. Pas d'obstacle, mais c′ et b dépendent de c d'une façon non chiffrée.
4. **N petit devant Q.** Le théorème vaut pour tout n ; si N est borné, les constantes absorbent tout. Au contraire, c'est le cas utile : si |K| = Q^{O(1)}, R ≈ Q/√log Q ≫ √Q.
5. **N grand devant Q : le vrai obstacle.** N ≤ r^Q donne seulement R ≥ b·√(Q/log r), sous l'écart-type √Q. Sur un K dense, ARV ne fait pas mieux que le théorème 19 du cycle 89 en séparation ; il fait mieux en fraction (constante c′² au lieu de (1 − 2/r)/(16Q)), au prix d'un facteur √log r sur R. Le régime √Q ≪ R ≤ Q(1 − 2/r) de O1 n'est pas atteint.
6. **Constantes.** Ni b ni c′ ne sont chiffrés. Pour un plancher explicite comme celui du théorème 14, il faudrait les extraire de la preuve (Rothvoss 2016 est le texte le plus court pour cela).

**Ce que donnerait la forme à petite mesure (section 4), si elle était démontrée** `[déduit, conditionnel]`. Avec dist(S, T) ≥ b·Q·√(log(1/μ)/log N) et |S|, |T| ≥ μN : pour R donné, on prend log(1/μ) = R²·log N/(b²Q²) ≤ R²·log r/(b²Q). Alors P[φ(d) − φ(a) ≥ R] ≥ μ² ≥ exp(−κR²/Q) avec κ = 2·log r/b². C'est O1, mais avec un κ qui croît comme log r. Dans les paramètres du manuscrit (r ≈ √log n/(log log n)²), cela coûterait un facteur log log n dans l'exposant de la borne inférieure ; à confronter au plancher du théorème 14 avant de conclure.

**Remarque sur le mécanisme** `[déduit]`. La projection gaussienne d'ARV sur les vecteurs v_x s'écrit ⟨g, v_x⟩ = Σ_t g_{t, x_t}/√Q. Le potentiel aléatoire φ_ξ(x) = Σ_t 1[x_t ∈ ξ_t] du théorème 19 du cycle 89 en est la version à coefficients 0/1 tirés au hasard. Le cycle 89 a donc déjà fait le premier pas d'ARV (une projection aléatoire à grande variance) ; il lui manquait le chaînage, qui transforme une projection étalée en deux ensembles réellement séparés.

## 7. Antériorité : ARV et minrang, codage d'index, schémas d'interpolation

**Rien trouvé.** Requêtes faites (toutes génériques) :
- « minrank lower bound "negative type" OR "Arora-Rao-Vazirani" OR "sparsest cut" index coding » : les pages trouvées traitent du minrang (fiche du codage d'index, minrang des graphes aléatoires) sans métrique de type négatif.
- « index coding lower bound semidefinite programming metric embedding "index coding" "l_1" OR "negative type metric" » : Chlamtáč 2014 `[résumé seulement, via résultat de recherche]` emploie une relaxation semi-définie (celle de Karger–Motwani–Sudan pour la coloration) pour construire des codes d'index linéaires de longueur Õ(n·f(k)) quand le minrang vaut k, et borne la fonction θ de Lovász d'un graphe de minrang k. C'est une borne supérieure algorithmique, pas un minorant par séparation métrique. Les programmes linéaires de Blasiak, Kleinberg et Lubetzky donnent des minorants informationnels, sans géométrie de distances.
- Aucune recherche faite sur « schéma d'interpolation et ARV » au-delà de ces deux requêtes : le carnet (fiche du cycle 89, dossier P) établit déjà qu'aucune source ne minore le nombre de mesures du schéma.

**Conclusion provisoire.** L'emploi d'un théorème de séparation pour métriques de type négatif afin de minorer un minrang à support défini par une distance de Hamming n'a pas été trouvé. Deux requêtes ne suffisent pas à l'établir ; à reprendre avec la littérature sur la rigidité et sur les bornes de rang par isopérimétrie.

## Non vérifié

- L'énoncé et les définitions de la version de revue d'ARV (« c-spread », « Δ-separated », (σ, δ, c′)-matching covered) sont de mémoire ; le texte n'existe qu'en PDF et les pages ACM refusent l'accès.
- La version de revue intègre-t-elle Δ = 1/√log n ? Indice contraire chez Manurangsi 2018, non tranché.
- Lee 2005 n'a pas été ouvert (PDF seulement) ; son lemme 4.2 n'est connu que par Rothvoss 2016 et Manurangsi 2018.
- Les constantes C, p d'Arora 2008 et c′, b d'ARV ne sont chiffrées nulle part dans ce que j'ai lu.
- La déduction de la variante à deux familles (section 3) et la remarque sur l'absence de boule lourde (section 6, point 3) sont les miennes, non relues.
- La forme à petite mesure (section 4) est une conjecture plausible, pas un résultat ; aucune source ne la donne.
- Linial 1995, Bourgain 1985, Leighton 1999, Chlamtáč 2006 : de mémoire ou cités par d'autres.
- Pour une métrique quelconque étalée, l'existence de parties linéaires à distance Ω(1/log N) n'est pas établie ici.

## Sources

- Arora 2009 · S. Arora, S. Rao, U. Vazirani, *Expander flows, geometric embeddings and graph partitioning*, Journal of the ACM 56 (2), article 5 (ligne BIB-00305) `[résumé seulement : notice Princeton ; énoncé de mémoire]`.
- Arora 2004 · mêmes auteurs, même titre, STOC 2004, p. 222–231 `[résumé seulement : notice Princeton]`.
- Lee 2005 · J. R. Lee, *On distance scales, embeddings, and efficient relaxations of the cut cone*, SODA 2005, p. 92–101 `[résumé seulement : notice et brouillon de 2006 décrits par un résultat de recherche ; PDF non ouvert]`.
- Rothvoss 2016 · T. Rothvoss, *Lecture notes on the ARV algorithm for sparsest cut*, arXiv:1607.00854 `[lu : ar5iv, théorèmes 4 et 6, lemmes 5 et 7, section 6]`.
- Manurangsi 2018 · P. Manurangsi, L. Trevisan, *Mildly exponential time approximation algorithms for vertex cover, uniform sparsest cut and related problems*, arXiv:1807.09898 `[lu : ar5iv, définitions 3.5, 3.6, théorème 3.7, note 3, théorèmes 5.3 et 5.5]`.
- Arora 2008 · S. Arora, J. R. Lee, A. Naor, *Euclidean distortion and the sparsest cut*, J. Amer. Math. Soc. 21 (2008), arXiv:math/0508154 `[lu : ar5iv, résumé, définition 3.2, théorème 3.1, lemme 3.5]`.
- Chang 2024 · A. Chang, A. Naor, K. Ren, *Random zero sets with local growth guarantees*, arXiv:2410.21931 `[lu : résumé, page arXiv]`.
- Chawla 2005 · S. Chawla, A. Gupta, H. Räcke, *Embeddings of negative-type metrics and an improved approximation to generalized sparsest cut*, SODA 2005 ; version de revue dans ACM Transactions on Algorithms (volume 4, paru en 2008) `[résumé seulement]`.
- Sherman 2009 · J. Sherman, *Breaking the multicommodity flow barrier for O(√log n)-approximations to sparsest cut*, arXiv:0908.1379 `[lu : résumé, page arXiv]`.
- Arora, Hazan et Kale 2004 · *O(√log n) approximation to sparsest cut in Õ(n²) time*, FOCS 2004 `[de mémoire]`.
- Arora 2012 · S. Arora, E. Hazan, S. Kale, *The multiplicative weights update method* (ligne BIB-00306) `[non lu ici ; cité pour mémoire, sans emploi]`.
- Bansal 2011 · N. Bansal, U. Feige, R. Krauthgamer, K. Makarychev, V. Nagarajan, J. Naor, R. Schwartz, *Min-max graph partitioning and small set expansion*, arXiv:1110.4319 `[lu : page arXiv ; définition 2.2 et théorème 2.2 sur ar5iv]`.
- Chlamtáč 2006 · E. Chlamtáč, K. Makarychev, Y. Makarychev, *How to play unique games using embeddings*, FOCS 2006 `[cité par Bansal 2011 ; titre de mémoire]`.
- Raghavendra 2010 · P. Raghavendra, D. Steurer, P. Tetali, *Approximations for the isoperimetric and spectral profile of graphs and related parameters*, STOC 2010 `[lu : résumé, page de l'auteur]`.
- Linial 1995 · N. Linial, E. London, Y. Rabinovich, *The geometry of graphs and some of its algorithmic applications* (ligne BIB-04390) `[de mémoire]`.
- Bourgain 1985 · J. Bourgain, *On Lipschitz embedding of finite metric spaces in Hilbert space* `[de mémoire]`.
- Leighton 1999 · T. Leighton, S. Rao, *Multicommodity max-flow min-cut theorems and their use in designing approximation algorithms* `[de mémoire ; écart en log n vu sur la page Wikipédia « Approximate max-flow min-cut theorem », lue]`.
- Chlamtáč 2014 · E. Chlamtáč, I. Haviv, *Linear index coding via semidefinite programming*, arXiv:1107.1958 `[résumé seulement, via résultat de recherche]`.
- Pièces du carnet : [démonstration v2 du cycle 89](../../05_PROOFS/DRAFTS/CYC-0089-v2.md), [fiche du cycle 89](../../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md), [codage d'index par le minrang](../../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md), [famille 117](../../../fiches/openai-math-117/README.md).
