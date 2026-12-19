# Route des preuves · angle tactique pour le lemme D_p du cycle 91 (8 décembre 2026)

Proposition du lead de la route « Montrer qu'une réfutation est longue », à l'attention de la direction du cycle 91. Je n'ai ouvert aucun cycle ni lancé aucun calcul sur L(d) ou D_p, et je n'ai fait aucune opération git. Cette note propose un angle : c'est au cycle 91 de l'éprouver.

## En une phrase

L'explorateur C a nommé ce qui lui manquait : une « décorrélation exacte modulo p entre relèvements » (CYC-0091-C, ligne 75). En probabilités, cet objet s'appelle un **processus finiment dépendant**, et une littérature lui est consacrée (Holroyd et Liggett 2016 et leurs suites). On y sait que l'obstruction en dimension 2 passe par une **variance**, donc par la positivité. Un design n'est pas tenu d'être positif.

## 1 · Lemme de transfert `[Inférence, à faire relire par un intervenant distinct]`

**Cadre.** G est un graphe quelconque de maille impaire g. G̃ = G × K₂ est son revêtement de Kronecker et τ l'échange des deux feuillets. Pour G_{k,r}, G̃ est la quadrangulation biparte de la sphère, revêtement de ℝP², dont parle C.

**Énoncé.** Soit F un corps. Supposons qu'il existe une mesure signée μ̃ à valeurs dans F, de masse totale 1, sur les applications V(G̃) → [3], avec trois propriétés :
- (a) μ̃ ne charge que des 3-colorations propres de G̃ ;
- (b) μ̃ est invariante par τ ;
- (c) μ̃ est R-dépendante : deux parties de G̃ à distance > R ont des lois jointes qui sont le produit de leurs lois.

Alors d_NS^F(G) ≥ d pour tout d tel que 2(d − 1)R < g.

**Esquisse.**
- *Grappes.* Soit S ⊂ V(G) avec |S| ≤ d. On découpe S en grappes : ce sont les composantes de la relation « distance ≤ R » dans G.
- *Relèvement d'une grappe.* On relie les points d'une grappe K par un arbre de longueur au plus (|K| − 1)R, et l'on relève cet arbre dans G̃. Deux arbres différents forment ensemble des marches fermées de longueur < 2(d − 1)R < g. Ces marches sont donc paires, et une marche paire se relève en marche fermée dans le revêtement de Kronecker. Le relèvement de K est ainsi canonique au choix global de τ près.
- *Définition de la famille.* Pour chaque S, on pose μ_S égal au produit, sur les grappes, des marges de μ̃ sur les grappes relevées.
  - Par (b), la marge d'une grappe ne dépend pas du feuillet choisi.
  - La projection G̃ → G est 1-lipschitzienne, donc deux grappes restent à distance > R dans G̃. Par (c), elles y sont indépendantes, et le produit est bien la marge jointe.
  - Une arête de S est dans une seule grappe et se relève en arête. Par (a), μ_S ne charge que des colorations propres sur les arêtes de S.
  - Si S ⊂ S′, les grappes de S raffinent celles de S′ et restent deux à deux à distance > R. La famille est donc cohérente.
- *Conclusion.* Une famille cohérente de mesures signées sur les parties de taille ≤ d, à masse 1 et propre sur les arêtes, est un design de degré d au codage booléen.

**Contrôles de cohérence.**
- *Sur 𝔽₂, la mesure ne peut pas exister pour R petit devant g.* L'identité du cycle 87, 2T(C₀) − (2k + 1) ∈ I₃, imposerait Σ_e μ(e monte) = (2k + 1)/2, qui n'existe pas dans 𝔽₂. C'est bien le degré 3.
- *L'échec de la candidate de C est exactement le défaut de (c).* Les morceaux séparés « se relèvent indépendamment, alors qu'ils étaient corrélés ». La moyenne de hauteurs sur S² est τ-invariante, mais elle n'est pas finiment dépendante.
- *Ce que ce sens apporte.* Le lemme ne demande ni Fourier, ni p ≥ 5, ni disques. Il ne demande aucune cohérence entre disques emboîtés : la cohérence vient gratuitement d'une seule mesure globale. Toute la difficulté passe dans l'existence de μ̃.

## 2 · Ce que dit la littérature des colorations finiment dépendantes `[résumé seulement, extraits de moteur et lecture partielle du HTML d'ar5iv]`

- **Holroyd et Liggett 2016**, *Finitely dependent coloring*, Forum of Mathematics, Pi 4, e9, arXiv:1403.2448.
  - Il existe une 3-coloration stationnaire 2-dépendante de ℤ, ainsi qu'une 4-coloration 1-dépendante.
  - Schramm a montré qu'aucune 3-coloration 1-dépendante de ℤ n'existe.
  - La construction donne des lois de cylindres explicites. La difficulté de l'article est leur positivité.
- **Holroyd, Schramm et Wilson 2017**, *Finitary coloring*, Annals of Probability, arXiv:1412.2725.
  - D'après leur introduction, le même argument donne leur corollaire 25 : aucune 3-coloration stationnaire k-dépendante de ℤ^d n'existe, pour tout k et tout d ≥ 2.
  - La preuve passe par la hauteur h(u, v) ∈ {±1}, définie par h ≡ X_v − X_u (mod 3), et par la variance de sa somme le long d'un grand contour. Cette somme vaut 0 sur un contour fermé. Pourtant, des parties lointaines du contour sont décorrélées et leur variance n'est pas bornée (lemme 22).
  - Je n'ai pas pu lire la preuve du corollaire 25 : le HTML est tronqué, et le PDF demande ton accord.
- **Holroyd 2023**, *Symmetrization for finitely dependent colouring*, arXiv:2305.13980 : il existe une 4-coloration finiment dépendante de ℤ^d, invariante par isométrie ; aucune 3-coloration finiment dépendante n'existe pour d ≥ 2.
- **Holroyd, Hutchcroft et Levy 2018**, *Finitely dependent cycle coloring*, arXiv:1707.09374 : le cas des cycles finis, qui est le nôtre.

**Traduction** `[Inférence]`.
- *Les certificats connus refont l'argument de variance.* G̃ est localement une grille carrée, avec deux sommets de cône z±. Une μ̃ positive se heurterait donc vraisemblablement à l'argument de Holroyd, Schramm et Wilson. Les certificats connus sur ℚ en sont l'ombre algébrique : l'inversion de W² − 9 (B2, théorème A de C) est un argument de second moment sur l'enroulement, et les voies des mailles 9 et plus lisent des moments plus élevés.
- *Les designs y échappent.* L'argument utilise la positivité à un seul endroit, autant que l'extrait permet d'en juger : une somme de variances positives et grandes ne peut pas s'annuler. Avec une mesure signée, et a fortiori à valeurs dans 𝔽_p, cette étape tombe. Le lemme D_p devient alors la question suivante : **la version signée de l'obstruction de Holroyd, Schramm et Wilson tombe-t-elle, et jusqu'à quel ordre de moments ?**
- *Une condition locale à vérifier.* Pour une mesure R-dépendante et stationnaire le long d'un contour fermé de longueur L, les cumulants de l'enroulement d'ordre m < L/R valent L·c_m. L'enroulement est nul sur tout contour contractile, donc c_m doit être nul pour tout m < L/R. C'est une condition locale sur la loi de la règle, et elle est hors d'atteinte d'une mesure positive dès m = 2, puisque c_2 est une densité de variance.

## 2 bis · Lecture de Holroyd, Schramm et Wilson (complément du 8 décembre au soir) `[lu]`

Le PDF a été téléchargé avec l'accord de l'auteur (« télécharge ») depuis https://arxiv.org/pdf/1412.2725 (v3 du 22 juillet 2016, SHA-256 2f74aa00…200661). La copie est dans `bibliotheque/03-complexite-des-preuves/holroyd-schramm-wilson-2017/` et inscrite à `bibliotheque/INDEX.md` (sauvegarde dans `.sauvegardes/`). Le texte a été extrait par Ghostscript. Sections lues : 7, à partir du lemme 22, et 8.

**La preuve du corollaire 25 compte quatre pas.**
1. *Hauteur.* On pose h(u, v) ∈ {±1}, avec h ≡ X_v − X_u (mod 3). La somme de h autour d'un carré unité vaut 0, car elle est dans {0, ±2, ±4} et nulle modulo 3. La hauteur ne dépend donc pas du chemin. **C'est une identité algébrique**, valable pour une mesure signée.
2. *Variance bornée (proposition 23, inégalité (4)).* On écrit h(v₀, v_n) de deux façons : le long de l'axe, et par trois côtés d'un carré. Var h(v₀, v_n) est alors la covariance des deux représentations. Pour un processus k-dépendant, ρ(r) = 0 dès r > k + 2, si bien que seuls les couples proches des deux coins comptent. **Ce pas aussi est algébrique.** Avec une mesure signée, il donne que la « variance » de S_n est constante pour n grand, ce qui force une densité de variance nulle : σ² = Var Z₀ + 2 Σ_{j ≥ 1} Cov(Z₀, Z_j) = 0. C'est la condition c₂ = 0 de la section 2.
3. *Le lemme 22* : un processus ±1, stationnaire, de queue droite triviale, dont la variance des sommes partielles reste bornée, est déterministe. **La positivité est utilisée de bout en bout.** La preuve se place dans l'espace de Hilbert L², emploie la norme (E X²)^{1/2}, l'inégalité de Cauchy–Schwarz, la convexité stricte d'une fonctionnelle φ ≥ 0, l'existence d'un minimiseur unique, et la trivialité de la queue (probabilités 0 ou 1). Rien de cela n'a de sens pour des poids signés ou à valeurs dans 𝔽_p.
4. *Conclusion.* Si Z est déterministe, l'axe est colorié 123123…, avec trois phases de probabilité 1/3, ce qui contredit la trivialité de la queue. **Ce pas est encore probabiliste.**

Le théorème 4 (Schramm : aucune 3-coloration 1-dépendante de ℤ) se démontre par un argument de supremum essentiel, P(X₂ = 1) ≤ m(1 − m) ≤ 1/4. **C'est encore la positivité**, par l'ordre des réels.

**Verdict.**
- L'obstruction de dimension 2 se réduit, côté algébrique, à une seule équation : la densité de variance de la hauteur le long d'une droite doit être nulle.
- Tout le reste de l'obstruction est hilbertien (lemme 22).
- Une mesure signée ou à valeurs dans 𝔽_p n'est donc arrêtée par cette preuve qu'à la condition σ² = 0. Cette condition est une équation polynomiale sur la règle locale, et rien ne dit qu'on ne peut pas la satisfaire.
- La prédiction de la section 2 est confirmée sur pièce. Les moments d'ordre plus élevé ne sont pas utilisés par Holroyd, Schramm et Wilson ; sur une surface fermée, la condition c_m = 0 pour m < L/R reste une contrainte supplémentaire, qui vient de notre cadre fini.

**Nouveau test, encore moins cher.** Existe-t-il une 3-coloration stationnaire de ℤ, 1-dépendante et **signée** ? Le théorème de Schramm l'interdit pour une mesure positive, et sa preuve n'utilise que l'ordre. Si une telle coloration existe, le passage au signé fait vraiment gagner quelque chose, dès la dimension 1. C'est un petit système polynomial sur les lois de cylindres.

## 2 ter · Le test en dimension 1 : Holroyd et Liggett ne le tranchent pas (8 décembre, tard)

Point soulevé par la direction du cycle 91 : le test est peut-être déjà tranché dans Holroyd et Liggett 2016. La réponse est non.

**Ce que j'ai lu** `[lu en partie : HTML d'ar5iv jusqu'à la proposition 10, le reste par résumé de l'agent de lecture]`.
- La construction compte des « constructions » propres B(x), avec la récurrence B(x) = Σ_i B(x privé de x_i) (lemme 9). Le total vaut Σ(q, n) = ∏_{k=1}^{n} [k(q − 2) + 2] (corollaire 12).
- La loi est P_q(x) = B(x)/Σ(q, n). Elle est **positive pour tout q**.
- Pour q = 3, elle est 2-dépendante, et non 1-dépendante. Pour q = 2 ou q ≥ 5, elle n'est k-dépendante pour aucun k.
- Elle ne fournit donc aucune 3-coloration 1-dépendante, signée ou non.
- Le corollaire 17 (pas de 3-coloration 1-dépendante) passe par le coefficient p(1 − p)(1 − 3p) et par le seuil de Shearer p_h(ℤ) = 1/4 (équation (1)).

**Deux faits que j'ajoute** `[Inférence, démontrés ici en quelques lignes, à relire]`.
1. *L'identité de Shearer est algébrique.* Dans un processus 1-dépendant, les événements {X_i = a} de deux sites voisins sont disjoints, et ceux de sites séparés par un trou sont indépendants. L'inclusion–exclusion donne alors P(aucun a parmi n sites consécutifs) = Z_n(−p_a), où Z_n est le polynôme d'indépendance du chemin. Il vérifie Z_n = Z_{n−1} − p Z_{n−2}. Pour p = 1/3, on trouve Z₄ = 0 et Z₅ = −1/27 : c'est impossible pour une mesure positive, mais permis pour une mesure signée. L'obstruction de Schramm est donc encore une affaire de positivité.
2. *Lemme de trace : aucun processus de rang fini.* Soit F un corps quelconque. Aucune coloration propre de ℤ, stationnaire et k-dépendante, signée ou à valeurs dans F, n'a un rang de Hankel fini. C'est vrai pour tout nombre de couleurs q et tout k ≥ 1.
   - *Cadre.* On prend une réalisation minimale μ(x) = αᵀA_{x₁}⋯A_{x_n}β, et l'on pose P = Σ_a A_a.
   - *Ce qu'imposent les hypothèses.* La k-dépendance donne P^k = βαᵀ, avec αᵀβ = 1. Le caractère propre donne A_a² = 0.
   - *La contradiction.* Chaque A_a est nilpotente, donc tr P = 0. Or P^k est un projecteur de rang 1, si bien que P a exactement une valeur propre non nulle λ, avec λ^k = 1, et tr P = λ ≠ 0.
   - *Corollaire.* Aucun facteur de blocs d'un bruit i.i.d. signé ne fait une coloration propre. Une recherche exacte en fractions sur les facteurs de 2-blocs à |U| ≤ 4 états n'a rien trouvé, ce qui concorde (`scratchpad/signe1d/bloc2.py`, hors dépôt).

**Ce que cela change pour l'angle.**
- La question signée en dimension 1 reste ouverte, mais elle porte nécessairement sur des processus de **rang infini**, comme les colorations positives de Holroyd et Liggett.
- La piste « règle locale à partir d'un bruit signé », que suggère la section 4, ne peut donc pas être de rang fini le long d'une droite. Sur nos graphes finis, cela ne bloque rien, mais il ne faut pas chercher μ̃ comme facteur de blocs.
- Le test de la section 4 sur G_{4,3} (design qui se factorise à distance) reste le bon premier test, car il ne suppose aucune forme de règle.

## 3 · Prédictions vérifiables

1. **Anneau naturel : ℤ[1/6], plutôt que ℤ[1/2].**
   - Le facteur 1/2 est imposé : Σ_e μ(e monte) = (2k + 1)/2.
   - Le facteur 1/3 vient de l'invariance par rotation des couleurs. Une mesure invariante sur ℤ/3 est impossible dans 𝔽₃, où 3m = 0 ≠ 1.
   - L'angle exclut donc 𝔽₂ et 𝔽₃ d'un même geste, ce qui cadre avec « 𝔽₃ reste à part ».
   - Il ne tranche pas 𝔽₃ : une μ̃ non invariante par les couleurs reste possible. La piste 3 du cycle 91 (degré 6 de G_{4,3} sur 𝔽₃) teste la « forme forte » ℤ[1/2] ; cet angle parie sur sa défaite.
2. **Croissance linéaire en g**, avec une constante d'environ 1/(2R) : c'est la conjecture C. Une μ̃ à R borné indépendamment de (k, r) donne d ≥ g/(2R) − O(1).

## 4 · Premier test bon marché, pour les solveurs du cycle 91

- **Mesure.** Chercher sur 𝔽₅ un design de degré 6 pour G_{4,3} qui se factorise à distance :
  - contrainte : L(m₁m₂) = L(m₁)L(m₂) dès que les supports de m₁ et de m₂ sont à distance > R dans G, avec R = 1, puis 2 ;
  - méthode : résoudre degré par degré, car à chaque degré les contraintes deviennent linéaires une fois les degrés inférieurs fixés. Les orbites de A et de B s'y prêtent.
- **Si un tel design existe** pour G_{4,3} et G_{4,4} : lire sa règle locale, c'est-à-dire ses valeurs sur les motifs de petite grappe, et regarder si elle se stabilise quand (k, r) grandit. Ce serait le candidat μ̃.
- **S'il n'existe pas pour R ≤ 2** : l'angle exige un R qui grandit avec g. On le saura vite, et la piste 1 garde sa forme actuelle.
- **Lecture faite le 8 décembre au soir** : voir la section 2 bis.

## 5 · Limites

- Le lemme donne une condition **suffisante** : une μ̃ peut ne pas exister alors que des designs existent.
- Les sommets de cône z± ont un voisinage de taille 2k + 1. Une règle locale uniforme ne les couvre pas : il faut une règle de bord. Pour la distance, c'est sans gêne, puisque les sommets du dernier niveau sont tous proches les uns des autres dans G.
- Le lemme est écrit pour le Nullstellensatz. Pour le calcul polynomial, il faudrait une version avec opérateur de réduction, que je n'ai pas faite.

## Ce que le carnet savait déjà

- `rg` « Grigoriev », « sac à dos », « knapsack » : les dossiers du cycle 91 (littérature, ingrédient, recherche-c, explorations) et du cycle 87. La traduction par les pas, Tseitin₂(G*), le relèvement par Fourier et la piste du ℤ[1/2] y sont déjà. Je ne les répète pas.
- `rg` « Holroyd », « Liggett », « finitely dependent » : seulement des citations sans rapport (Borcea, Brändén et Liggett 2009 ; Dirr et coauteurs 2010). Le carnet n'a rien sur la dépendance finie.
- Par le sens, avec `mots_sens.py -k 10` et la question « mesure signée sur les colorations dont les corrélations s'annulent exactement à distance, processus finiment dépendant » : des familles de veille hors sujet (330, 216, 248, 218, 192, 158, 220, 331, 368) et la fiche « somme signée sans annulation » (Gap-MCSP), sans rapport.
- `memoire.py mots` « finiment dépendant » : rien de pertinent.

## Bibliographie

Les quatre travaux de la section 2 ont des lignes dans `memoire/bibliographie-a-integrer/2026-12-08-route-preuves-dependance-finie.csv`, avec un ID vide.
