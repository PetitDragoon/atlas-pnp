# CYC-0093 · Critique du contradicteur

Contradicteur (agent Claude Opus, contexte neuf), 8 décembre 2026. Pièces lues : l’[énoncé figé](../../01_PROBLEM/cycle-0093/spec.md), la [démonstration](../DRAFTS/CYC-0093.md) en entier, l’expérience (`laboratoire/07_EXPERIMENTS/CYC-0093/experience.py`, sa sortie, le [compte rendu](../../07_EXPERIMENTS/RESULTS/CYC-0093-experience.md)), la [démonstration v2 du cycle 89](../DRAFTS/CYC-0089-v2.md) (sections 1 à 6) et son [errata](../DRAFTS/CYC-0089-v2-errata.md). Sources relues moi-même sur des pages HTML : ar5iv de math/0508154, arXiv HTML de 2410.21931 (v3), ar5iv de 1804.07808, ar5iv de cs/0511084. Aucun PDF, aucun téléchargement, aucune exploration ni dossier de littérature ouverts. Tests : `laboratoire/07_EXPERIMENTS/CYC-0093/contradicteur/tests_adverses.py`, sortie `sortie_tests_adverses.txt`.

## Questions et réponses

**La démonstration tient-elle ?** Oui, pour l’essentiel. J’ai relu ligne à ligne toutes les preuves dont dépendent les résultats principaux et refait les constantes : je n’ai trouvé aucune erreur qui fasse tomber un théorème. Les trois énoncés cités sont transcrits fidèlement, quantificateur par quantificateur. Aucune objection majeure.

**Qu’est-ce qui doit changer ?** Six points, aucun bloquant. (1) Les théorèmes 17 et 28 reposent sur une prépublication, alors que l’énoncé n’autorise que la citation d’un « théorème publié » : il faut les présenter comme conditionnels, hors de la réponse R2 (b). (2) Le lemme 13 n’est pas « le lemme 3.1 de Mendel 2007 » : la source a d’autres paramètres. (3) Le contrôle C13 confond log₂ n et log₂ log₂ n, et deux phrases du texte en héritent. (4) La proposition 30 sort du modèle pour n = 3, 4, 5. (5) La conséquence de la proposition 18 ne vaut que pour s ≤ 1/2. (6) Une marge numérique du théorème 28 est mal écrite.

**Qu’est-ce qui reste fragile ?** Pas la logique, mais ce qui est admis : la preuve de Chang 2024 n’a été lue par personne, celle d’Arora 2008 n’est qu’esquissée dans l’article, et leurs constantes ne sont pas chiffrées. Les planchers 27 et 28 n’ont donc aucun seuil numérique. Seul le théorème 26 est entièrement démontré et chiffré.

## Ce que le carnet savait déjà

Mes entrées étaient limitées aux pièces ci-dessus ; je n’ai pas interrogé le carnet. Elles donnaient :

- du cycle 89 (v2 et errata) : le lemme 2 (bloc triangulaire), le théorème 3 (potentiel), le théorème 4 (b), (c) (queue pour r pair), le théorème 11 (iii) (majorant 2D·e^{−R²/(2Q)} sur ℚ), le théorème 12 (iii) (encadrement x/4 ≤ ln(D/c) ≤ 96,3·x), les théorèmes 14 et 15 (plancher et majorant du cas peuplé). J’ai vérifié que chaque emprunt du rédacteur correspond au texte de la v2. Je n’ai trouvé aucune constante recopiée de travers. L’errata restreint la famille V₀ f(W₀) à ℚ ou 𝔽_p avec p impair ≥ R ; la démonstration respecte cette restriction (théorème 29, proposition 18 (ii)) ;
- de l’énoncé : le modèle de coût à horaires libres et les exemples limites ;
- de la démonstration : ses propres comptes rendus de lecture des sources (bibliothécaire et explorateur A). Je les ai refaits moi-même (section « Énoncés cités »).

## Objections

### O1 · Les théorèmes 17 et 28 citent une prépublication, que l’énoncé n’autorise pas comme pièce de R2 (b) — moyenne

*Endroit.* Théorème 17 (§ 3.4), théorème 28 (§ 4.5), « Réponse à la question 2 », « Questions et réponses » (deuxième et troisième réponses), « Portée ».

*Raisonnement.* L’énoncé figé, R2 (b), dit : « Un théorème **publié** peut être cité sans être redémontré ». Chang 2024 (arXiv:2410.21931) est une prépublication. La page arXiv HTML relue (v3, 11 mars 2025) ne mentionne aucune revue. La démonstration le reconnaît (« prépublication, preuve non lue »). Mais elle classe quand même les théorèmes 17 et 28 parmi les réponses aux questions 2 et 3, au même rang que le théorème 16 (Arora 2008, publié). Les résumés en tête et en « Portée » annoncent l’ordre n·(log log n)^{3/2}/√log n et l’écart √(log log n) comme résultats du cycle.

*Ce qui la lèverait.* Présenter les théorèmes 17 et 28 comme des énoncés conditionnels : « si le théorème 3 de Chang 2024 est vrai tel qu’énoncé, alors … ». Les sortir de la réponse R2 (b). Écrire que l’écart démontré au sens de l’énoncé est log log n (avec Arora 2008), et √(log log n) seulement sous condition. La déduction elle-même est juste (voir « Ce qui résiste »).

### O2 · Le lemme 13 n’est pas le lemme 3.1 de Mendel 2007 ; identifiant à corriger — mineure

*Endroit.* Remarque après le lemme 13 : « le lemme est le lemme 3.1 de Mendel 2007, preuve comprise, avec l’exposant 16t/Δ ». Références : Mendel 2007 sans identifiant.

*Témoin.* Sur ar5iv (cs/0511084, Mendel et Naor, J. Eur. Math. Soc. 9 (2007)), le lemme 3.1 a pour hypothèse 0 < t ≤ Δ/8. Sa borne est (|B(x, Δ/8)|/|B(x, Δ)|)^{16t/Δ}, et sa preuve passe par l’inégalité arithmético-géométrique. Le lemme 13 du rédacteur prend ρ ≤ Δ/4, l’exposant 8ρ/Δ et le rapport g(Δ/4 − ρ)/g(Δ/2 + ρ). C’est un énoncé différent, plus fort, démontré ici de façon autonome par Jensen ; je l’ai vérifié. Le tirage (rayon uniforme dans [Δ/4, Δ/2], permutation uniforme) est bien le même. Autre point : l’identifiant math/0511084, donné dans ma consigne pour Mendel 2007, est un autre article (R. L. Griess, réseaux de Barnes–Wall). Le bon identifiant est **cs/0511084**.

*Ce qui la lèverait.* Écrire « même partition que Calinescu–Karloff–Rabani ; Mendel 2007, lemme 3.1, donne une variante (t ≤ Δ/8, exposant 16t/Δ) ; la forme ci-dessus est démontrée ici ». Ajouter arXiv:cs/0511084 à la référence.

### O3 · Le contrôle C13 confond log₂ n et log₂ log₂ n ; deux phrases du texte sont fausses — mineure (contrôle mal décrit)

*Endroit.* `experience.py`, fonction C13 : la boucle `for e in (10, 16, 32, 64, 128)` pose `ell = 2.0 ** e`. La colonne affichée « ℓ = log₂ n » vaut donc λ = log₂ log₂ n. Le compte rendu et la démonstration reprennent l’étiquette fausse : § 4.3, « l’hypothèse sur n tient pour ℓ = log₂ n ≥ 10 » ; « Portée », « ε_T ≈ 6·10⁻⁶ à log₂ n = 16 ».

*Témoin (T5).* Pour θ ≈ 0,0539 et log₂ n = 10, il faudrait n ≥ 32Λ/(θ ln Λ) ≈ 2 230 > 1 024. L’hypothèse du théorème 26 est donc fausse à ℓ = 10 ; elle ne tient qu’à partir de ℓ = 12. À log₂ n = 16, ε_T ≈ 1,25·10⁻³. Les 6·10⁻⁶ correspondent à log₂ log₂ n = 16, soit n = 2^65536. La conclusion du C13 (plancher implicite ≥ explicite, majorant > plancher) reste vraie sur la grille réellement parcourue.

*Ce qui la lèverait.* Rebaptiser la colonne en λ = log₂ log₂ n. Corriger les deux phrases : « l’hypothèse tient pour log₂ n ≥ 12 (θ ≈ 0,0539) » ; « ε_T ≈ 1,3·10⁻³ à log₂ n = 16, 6·10⁻⁶ à log₂ log₂ n = 16 ».

### O4 · Proposition 30 hors du modèle pour n = 3, 4, 5 — mineure

*Endroit.* Proposition 30 : « r = ⌊n/3⌋ », énoncé « n ≥ 3 ».

*Témoin (T6).* Pour n ∈ {3, 4, 5}, r = 1, alors que le modèle exige r ≥ 2.

*Ce qui la lèverait.* Prendre r = max(2, ⌊n/3⌋) : pour r = 2, l’équilibre (au plus n variables par lettre) est vide et E = log₂(2Q·2) + n = O(1) pour ces n. Ou bien énoncer n ≥ 6. La conclusion O(log n) ne change pas.

### O5 · La conséquence de la proposition 18 est énoncée pour tout seuil s, démontrée pour s ≤ 1/2 — mineure

*Endroit.* « Conséquences » après la proposition 18 : « Aucune borne de la forme p·|Far_s| avec p constant ne vaut au-delà de t ≫ 1/√log N ».

*Raisonnement (T7).* Le plafond c ≤ 2·N^{−t²/(4 ln 2)}·|Far_{1/4}| emploie |Far_{1/4}| ≥ N²/2. Sur le cube recopié, |Far_s| ≥ N²/2 vaut encore pour s ≤ 1/2. En revanche |Far_s|/N² ≈ 10⁻³ pour s = 3/4 et 10⁻⁷ pour s = 9/10 à k = 40 : pour s > 1/2 fixé, |Far_s| est exponentiellement petit en k = log₂ N. Le rapport c/|Far_s| n’est alors plus contrôlé à t ≍ 1/√log N. L’optimalité de l’échelle du théorème 16 n’est donc établie que pour s ≤ 1/2.

*Ce qui la lèverait.* Ajouter « pour tout s ≤ 1/2 fixé ». Ou donner un exemple pour s plus grand.

### O6 · Théorème 28 : marge numérique mal écrite — mineure

*Endroit.* Preuve du théorème 28 : « 1/n ≤ 0,03·βθ·√(ln Λ/Λ) (deuxième hypothèse) ».

*Raisonnement (T5).* L’hypothèse n ≥ 33/(βθ√(ln Λ/Λ)) donne 1/n ≤ βθ√(ln Λ/Λ)/33 ≈ 0,0303·βθ√(…), pas 0,03. Ce dont la preuve a besoin est 1/n ≤ (3/(4√2) − ½)·βθ√(…) = 0,030330·βθ√(…). Or 1/33 = 0,030303 : l’inégalité tient, avec une marge de 3·10⁻⁵. Pas d’erreur logique, mais l’étape écrite est fausse et la marge très mince.

*Ce qui la lèverait.* Écrire 1/n ≤ βθ√(…)/33 ≤ (3/(4√2) − ½)·βθ√(…). Ou prendre n ≥ 34/(…).

### O7 · La question 2 demande une borne en R/Q ; le théorème 14 est écrit en (R − 1)/⌈sQ⌉ — mineure

*Endroit.* Théorème 14 et « Réponse à la question 2 sans source ».

*Raisonnement.* L’énoncé demande une borne « qui ne dépende que du rapport R/Q, de N(X) et du nombre d’étiquettes éloignées ». L’exposant 8(R − 1)/⌈sQ⌉ dépend de R et de Q séparément. Comme (R − 1)/⌈sQ⌉ ≤ t/s, le théorème donne aussitôt c_X(R) ≥ ½·N^{−8t/s}·|Far_s| pour t ≤ s/4 : cette forme répond exactement à la question. Elle n’est écrite qu’implicitement (§ 6, « R/Q constant »).

*Ce qui la lèverait.* Énoncer ce corollaire avec le théorème 14.

### O8 · « Aucun gain polynomial dans l’exposant » : formule ambiguë — mineure

*Endroit.* « Portée », phrase sur la route « Accélérer 3-SAT ».

*Raisonnement.* Ce qui est démontré : E*_libre ≥ n^{1−o(1)} (précisément n·(log log n)²/log n) sur 𝓕(λ₀), dans le modèle déclaré. « Gain polynomial dans l’exposant » peut se lire comme « exposant n^{1−δ} », ce qui est exact. On peut aussi le lire comme un énoncé sur tout algorithme de comptage, et ce serait hors du modèle. La phrase dit bien « dans ce modèle, sur ces formules », mais elle peut être citée isolément.

*Ce qui la lèverait.* Écrire « aucun choix d’horaires ne donne un exposant E*_libre = O(n^{1−δ}) sur 𝓕(λ₀) ».

## Énoncés cités : comparaison aux sources

Relu moi-même le 8 décembre 2026, sur des pages HTML seulement.

| Source | Ce que dit la source (relu) | Forme employée | Écart |
|---|---|---|---|
| Arora 2008, théorème 3.1 (ar5iv math/0508154) | Il existe des constantes C ≥ 1 et 0 < p < 1/2 telles que, pour tout espace métrique (Y, d) de type négatif à n points et tout Δ > 0, il existe une loi μ sur les parties U ⊆ Y avec, **pour tous** x, y tels que d(x, y) ≥ Δ/16, μ{U : y ∈ U et d(x, U) ≥ Δ/(C√log n)} ≥ p. Type négatif : (X, √d) isométrique à une partie d’un espace euclidien. Base du log non précisée. Preuve marquée « Proof (sketch) », détails renvoyés à la version longue de Lee. | Théorème 16 : y = a_u, x = d_u, Δ = 16sQ, n = N, C_e = C/√ln b | Aucun. Sens de la paire, seuil Δ/16, échelle unique (μ dépend de Δ seul), constantes universelles, type négatif (dist = ‖ψ(x) − ψ(y)‖², lemme 12) : tout est conforme. Comme la garantie vaut pour tous les couples et que dist est symétrique, le sens n’est d’ailleurs pas critique. Article publié, preuve esquissée. |
| Chang 2024, définition 2 et théorème 3 (arXiv HTML 2410.21931v3, 11 mars 2025) | (s, ε)-quasi-symétriquement hilbertien : il existe une injection φ dans un espace de Hilbert telle que d(x, y) ≤ s·d(x, z) entraîne ‖φ(x) − φ(y)‖ ≤ (1 − ε)‖φ(x) − φ(z)‖. Théorème 3 : α > 1 universel ; 0 < s, ε ≤ 1/2, β = s^{α/ε} ; (ℳ, d) fini, μ non dégénérée (0 < μ(B(x, r)) < ∞ pour tout x et tout r > 0) ; pour tout τ > 0, il existe une loi ℙ^τ sur les parties non vides telle que, pour tout 0 < λ ≤ 1/2 et tous x, y avec d(x, y) ≥ τ, ℙ^τ[d(y, Z) ≥ λβτ et x ∈ Z] ≳ (μ(B(y, 19βτ))/μ(B(y, βτ)))^{−λ²}. Boules fermées, centrées en y. ≲ : constante universelle. | Théorème 17 : (s, ε) = (1/4, 1/2), β = 4^{−2α}, x = a_u, y = d_u, τ = sQ, λ = R/(βsQ), mesure de comptage | Aucun écart de traduction. La quasi-symétrie est vérifiée correctement (√dist ≤ ½√dist dès que dist ≤ ¼·dist). La loi ne dépend ni de λ ni de la paire. **Statut** : prépublication, preuve non lue (je n’ai lu que la première partie de la page, la preuve est plus loin) — voir O1. |
| Brito 2022, théorème 4 (ar5iv 1804.07808) | Pour G ∼ 𝒢(n, m, d₁, d₂), loi uniforme sur les graphes **simples** bipartis birégulières, la deuxième valeur propre de la matrice d’adjacence vérifie η ≤ √(d₁ − 1) + √(d₂ − 1) + ε′_n **asymptotiquement presque sûrement**, ε′_n → 0. Convention d₁ ≥ d₂ ; le point (i) n’exclut pas d₁ = d₂. | Existence, pour tout n assez grand, de formules de 𝓕(λ₀) pour tout λ₀ > 2√2 | Conforme. La deuxième valeur propre d’adjacence du graphe biparti est σ₂(B). La simplicité du graphe correspond à « trois variables distinctes par clause ». La page ar5iv ne donne pas la référence en revue (CPC 31, 2022) : elle n’est pas vérifiée ici. Seule l’existence est employée. |
| Mendel 2007, lemme 3.1 (ar5iv cs/0511084) | Pour tout Δ > 0, il existe une loi sur des partitions Δ-bornées ; pour 0 < t ≤ Δ/8 : Pr[B(x, t) ⊆ 𝒫(x)] ≥ (\|B(x, Δ/8)\|/\|B(x, Δ)\|)^{16t/Δ}. Rayon uniforme sur [Δ/4, Δ/2], permutation uniforme. Preuve complète. Article publié (J. Eur. Math. Soc. 9 (2007)). | Attribution du lemme 13, sans emploi logique | Paramètres différents : voir O2. Le lemme 13 est démontré à part ; il n’en dépend pas. |
| Miller 2013 | Non relu (attribution seulement, aucun emploi logique). | Remarque 15 | Sans objet. |

## Hypothèses réellement employées et portée

**Lemme 1, corollaire 2, théorème 4, lemmes 3, 5, 6, proposition 7.** Seules servent l’intégralité et le caractère 1-lipschitzien de φ sur S(X), et l’absence de cycle. Le corps est quelconque. Rien ne dépend de r, de l’équilibre, ni d’une structure produit. Les identités de loi (lemme 3) emploient l’indépendance entre positions et l’échangeabilité des lettres dans le tirage (E). Le transport à des multi-ensembles d’étiquettes est immédiat : c_X ne voit que l’ensemble X ; les multiplicités n’entrent que par h dans le coût.

**Lemme 13, théorème 14.** Seule l’inégalité triangulaire sert : ni le type négatif, ni l’intégralité des distances. Je l’ai testé sur des métriques rationnelles non entières (T1). L’intégralité ne sert qu’à écrire Far_s avec m_s = ⌈sQ⌉. Toutes les étiquettes de Far_s partagent la même échelle Δ = m_s : c’est ce qui permet une seule partition. Si l’on retirait R − 1 ≤ m_s/4, la proposition 20 (i) montre qu’aucune fraction de |Far_s| ne tient au-delà de R > ⌈sQ⌉. Entre ⌈sQ⌉/4 et ⌈sQ⌉, la question est ouverte.

**Théorèmes 16, 17.** Le type négatif sert au théorème 16. Pour le théorème 17, il sert sous la forme quasi-symétrique (1/4, 1/2). Une métrique quelconque (par exemple l’expanseur, non traité, L14) ne relève pas de ces théorèmes. La forme générale de Chang 2024 (théorème 4 de la source, exposant −8λ, relu en passant) donnerait une décroissance linéaire en λ, comme le théorème 14.

**Lemmes 22 à 25, théorèmes 26 à 28 (planchers).** Ce qui sert vraiment : (a) la birégularité exacte (3, 3), pour B𝟙 = 3𝟙 et 𝟙ᵀB = 3𝟙ᵀ dans le lemme de mélange ; (b) σ₂ ≤ λ₀ < 3 ; (c) l’équilibre des horaires de **variables**, qui donne |V_g| ≤ 2n/r au lemme 22 ; (d) r ≥ 2/ε, qui vient du terme 2^{2n/r} ; (e) N(X) ≤ 2n, parce qu’il y a n clauses. Ce qui se passe si l’on retire :
- l’expansion : la proposition 30 donne E*_libre = O(log n) ; le plancher tombe ;
- la régularité : une formule à clauses de taille ≤ 3 et à occurrences ≤ 3, non régulière, n’est plus couverte ; il faudrait un lemme de mélange pour matrices non birégulières, par exemple normalisées ;
- l’équilibre des variables : le lemme 22 (ii) ne borne plus Σ|V_g||C_g| ; l’équilibre n’est pas une hypothèse du cycle mais une contrainte du modèle, donc rien à transporter ;
- des clauses plus larges (k littéraux) ou plus d’occurrences : le lemme 22 se transporte (k-birégulier, σ₂/k) ; le coût change par M ≤ k·n et le terme C_q par q = ⌊3nR/Q⌋, qui est propre au modèle à trois occurrences : à refaire ;
- un autre corps : les minorations valent sur tout corps ; la majoration (théorème 29) demande ℚ ou 𝔽_p avec p impair ≥ R, donc aucun p fixé quand n → ∞ ;
- une autre base dans (2|X| + 1)^L : seul log₂ 3 ≤ log₂(2|X| + 1) sert ; une base ≥ 2 changerait c_θ d’une constante ; une base 1 annulerait T₂ et tout le plancher ;
- un autre nombre de lignes (L = r·h·c) : le facteur r est essentiel. Il fait apparaître r ≥ 2/ε dans T₂ ≥ r·f·(…), d’où le Λ_ε de l’étape (2). Si L = h·c seulement, c_θ devient ε·c_θ et la forme du plancher change ; à refaire.

*Conclusion, coût, existence de la famille, séparés.* La conclusion (borne sur E*_libre) vaut pour chaque formule de 𝓕(λ₀) au-delà d’un seuil en n. Le coût est celui du modèle, pris tel quel. L’existence d’une suite infinie de formules repose sur Brito 2022, publié et relu. Sans cette citation, on n’a que Heawood (n = 7) et le double revêtement de Petersen (n = 10), sur lesquels les planchers asymptotiques sont vides. D’autres familles d’expanseurs bipartis 3-réguliers connues suffiraient aussi ; la démonstration le dit.

**Théorème 29 (majoration).** Ce qui sert : D² ≤ n/64 (donc N₀ ≤ n), le tourniquet (équilibre), le glouton (h ≤ T + 2) et la restriction principale de V₀ f(W₀) (rang ≤ celui de la matrice entière). La structure de la formule ne sert pas : la borne vaut pour **toute** formule du modèle. Je l’ai testé sur des formules adverses (T4) : clauses dont les trois variables ont le même horaire, clauses d’une ou deux variables. Le théorème 15 du cycle 89 est bien repris étape par étape : (Q2) et (Q5) ne voient que (r, Q, R, n) ; (Q3) voit h, |X| et le rang ; le terme 4,505/√ℓ = 1,505 + 2 + 1 est juste. Le majorant vaut sur ℚ.

**Modèle.** Je n’ai trouvé aucun endroit où la démonstration affirme davantage qu’un énoncé sur le modèle déclaré, sauf l’ambiguïté de O8. Le « Ce qu’il ne dit pas » est correct : rien sur les autres lois de coût, rien sur l’hypothèse du temps exponentiel.

## Tests adverses

Programme : `laboratoire/07_EXPERIMENTS/CYC-0093/contradicteur/tests_adverses.py` (bibliothèque standard, graine 930093). Sortie : `sortie_tests_adverses.txt`. Durée ≈ 47 s, Python 3.14.8.

| | Test | Nature | Résultat |
|---|---|---|---|
| T1 | Lemme 13 sur 18 métriques **rationnelles non entières** (plus courts chemins pondérés, deux grappes aux distances proches des seuils Δ/4 ± ρ et Δ/2 ± ρ, métriques en étoile), N = 4 à 6, plusieurs Δ, ρ ∈ {0, Δ/8, Δ/4 − 1/1000, Δ/4} et les distances ≤ Δ/4. Toutes les permutations ; β intégré exactement par morceaux (points de rupture d(x, p) et d(x, p) ± ρ). | (ii) exact en fractions ; (iii) comparaison finale en flottant | 2 060 cas, aucune violation ; rapport minimal à N^{−8ρ/Δ} : 1,14 pour ρ > 0. L’expérience du rédacteur (C5) ne testait que des distances entières : le lemme est confirmé hors de ce cas. |
| T2 | Théorème 14 contre un **majorant** de c_X (plus petite partition de B′ en cliques bidirigées, exhaustive), sur 150 X : un tiers aléatoires, deux tiers concentrés en deux grappes d’horaires éloignées (cas adverse : beaucoup d’étiquettes éloignées, peu d’horaires). | exact sauf N^{…} | 569 cas (X, s, R), aucune violation ; le rapport majorant/borne descend à 1,000 à R = 1 : la constante ½ est atteinte. |
| T3 | Lemme 22 sur 9 graphes bipartis 3-réguliers simples aléatoires (n = 6, 7, 8), σ₂ par Jacobi, r = 3, 4, tous les partages de taille ≤ ⌊2n/r⌋. | exhaustif ; σ₂ flottant | Aucune violation. Mais à ces tailles σ₂ ≥ 2 et la borne dépasse M : le test est peu discriminant. Le lemme est un fait d’algèbre linéaire que j’ai relu ; C9 (Heawood, r = 5 à 8) est plus probant. |
| T4 | Théorème 29 sur des formules adverses : clauses (v, v + N₀, v + 2N₀), dont les trois variables ont le même horaire ; formules à clauses de une et deux variables ; (r, Q, n) ∈ {(3, 2, 900), (4, 2, 1 600), (2, 3, 640), (2, 4, 1 600)}. | exact | Équilibre tenu ; h ≤ T + 2 dans les 5 cas, atteint dans 2. Le cas « +3 par clause » est donc réellement atteint. |
| T5 | Constantes : c_θ/κ² > 584, (ln Λ)⁴/Λ < 4,7, (3/2)·log₂ 3 ≥ 2,377, κ₁/2 + 4,505/256 = 3,98284 < 3,983, 7,5 ≤ 0,03·256, 1,505, 2√(2 log₂ 3/6) = 1,4537, constantes de la proposition 32 (5,2097 ; 6,8474 ; 9,872). | flottant | Toutes justes. Deux constats : l’hypothèse du théorème 26 est fausse à log₂ n = 10 pour θ ≈ 0,0539 (O3) ; la marge du théorème 28 est de 3·10⁻⁵ (O6). |
| T6 | Proposition 30, n = 3 à 11 | exact | r = 1 pour n = 3, 4, 5 (O4). |
| T7 | |Far_s|/N² sur le cube recopié, k = 40, s ∈ {1/4, 1/2, 3/4, 9/10} | exact | 1,0 ; 0,56 ; 1,1·10⁻³ ; 9,3·10⁻⁸ (O5). |

**L’expérience du rédacteur contrôle-t-elle ce qu’elle dit ?** Oui pour C1 à C12 et C14 : j’ai relu C13 en détail et les autres par leur description. Elle ne le fait qu’en partie pour C13 : la grille est en log₂ log₂ n, non en log₂ n (O3). Le compte rendu dit à juste titre que les énoncés cités, la proposition 32 et l’asymptotique ne sont pas contrôlés. C5 et C6 ne portaient que sur des distances de Hamming entières ; T1 étend la vérification aux métriques rationnelles.

## Ce qui résiste

J’ai attaqué sans succès :

- **Lemme 1** : le cas des ex æquo (deux étiquettes de même a) ne crée pas de cycle, parce que a_u ∉ B(d_u, R − 1). La diagonale est nulle sur U, puisque dist ≥ R.
- **Théorème 4, lemme 5, lemme 6, proposition 7, lemme 8, corollaire 9** : calculs refaits, y compris la loi π_r = k(r − k)/(r(r − 1)), l’identité ρ₂(m + 1, R) − ρ₂(m, R), Paley–Zygmund (E Z⁴ = pδ + 3p²δ(δ − 1), 9/104) et la constante 12 (m − R + 1 > m/2 ≥ Q/12).
- **Proposition 10, proposition 11 (i) à (iv), proposition 21** : le motif interdit au-delà de 3R − 2, le glouton |U|/(2Δ⁺ + 1) et l’exemple des deux groupes sont justes.
- **Lemme 13** : l’identité intégrale (valable même quand les fenêtres se chevauchent), Jensen, g ≥ 1 en β − ρ ≥ 0. Confirmé par T1 hors du cas entier.
- **Théorème 14** : la séparation presque sûre de a et d, l’indépendance de l’ordre des morceaux et la plage m_s = 1. Confirmé par T2 contre un majorant exhaustif.
- **Théorèmes 16 et 17** : déductions justes à partir des énoncés tels que je les ai relus (sens de la paire, échelle unique, λ fixé pour toutes les étiquettes, mesure de comptage). La base du logarithme est bien absorbée dans C_e.
- **Proposition 18** (renumérotation ⌊(R − 1)/b⌋ = ⌈R/b⌉ − 1, plafond sur ℚ), **proposition 19** (E cosh(ηY) ≤ cosh η), **proposition 20**.
- **Lemme 22** : B envoie 𝟙^⊥ dans 𝟙^⊥, sa norme y vaut σ₂, Cauchy–Schwarz. **Lemmes 23, 24, 25** : arrondis de q, q = 0, q ≥ n, g croissante sur ]0, 2/e].
- **Théorème 26**, étape par étape : c_θ = ¾·log₂ 3·θ ; Λ_ε ≤ 2Λ dans le cas R − 1 > m_s/4 ; c_θ/ε² > Λ ; la marge (3/32 − 2/32)·θ·ln Λ/Λ ≥ 1/n ; √Λ ≥ ln Λ.
- **Théorèmes 27 et 28** : chaque inégalité, sous les hypothèses énoncées (avec la réserve d’écriture de O6).
- **Théorème 29** : équilibre (N₀/r·⌈n/N₀⌉ ≤ 2n/r car N₀ ≤ n), glouton (3W/T < N₀), h ≤ 9,03·n/D, T₂ < 1,505·n/√ℓ, constante 3,983, et l’affirmation que la preuve du théorème 15 du cycle 89 n’emploie 12D² ≤ M que par D² ≤ n/64.
- **Propositions 30 (pour n ≥ 6) et 31** ; **proposition 32** pour l’arithmétique de (P2), (P3), (P7), (P8), (P9).
- **Corps** : aucune minoration n’emploie autre chose que le lemme 2 ou des sous-matrices identité ; le majorant et le plafond sont bien restreints à ℚ ou à 𝔽_p avec p impair ≥ R.

## Ce que je n’ai pas vérifié

- La preuve de Chang 2024, théorème 3 (je n’ai lu que la partie de la page HTML qui contient la définition 2 et l’énoncé), et la version longue de Lee 2005 pour Arora 2008 (je n’ai pas cherché à l’ouvrir). Leurs constantes restent non chiffrées.
- La référence en revue de Brito 2022 (CPC 31, 2022) : elle n’apparaît pas sur la page ar5iv.
- La proposition 32 en entier : je n’ai pas rejoué (P5) et (P6) du cycle 89 avec les nouvelles bornes, seulement les constantes modifiées.
- Miller 2013 et Calinescu 2005 (attributions sans emploi logique).
- Les remarques sur les explorateurs A, B, C (je n’ai pas ouvert les explorations, conformément à la consigne).
- La remarque 15 (preuve de C réparée) : relue rapidement, juste à ma lecture, non testée.

## Références

- Arora 2008 — S. Arora, J. R. Lee, A. Naor, « Euclidean distortion and the sparsest cut », J. Amer. Math. Soc. 21 (2008) ; arXiv:math/0508154 ; théorème 3.1 relu sur ar5iv.
- Chang 2024 — A. Chang, A. Naor, K. Ren, « Random zero sets with local growth guarantees », arXiv:2410.21931 v3 (11 mars 2025) ; définition 2 et théorème 3 relus sur arXiv HTML ; prépublication.
- Brito 2022 — G. Brito, I. Dumitriu, K. D. Harris, « Spectral gap in random bipartite biregular graphs and applications », arXiv:1804.07808 ; théorème 4 relu sur ar5iv.
- Mendel 2007 — M. Mendel, A. Naor, « Ramsey partitions and proximity data structures », J. Eur. Math. Soc. 9 (2007), 253–275 ; arXiv:cs/0511084 ; lemme 3.1 relu sur ar5iv.
- Lee 2005 — version longue citée par Arora 2008 [non lue].
- Miller 2013, Calinescu 2005 — attributions de la démonstration [non lues].
- Pièces du carnet : [énoncé](../../01_PROBLEM/cycle-0093/spec.md), [démonstration](../DRAFTS/CYC-0093.md), [compte rendu de l’expérience](../../07_EXPERIMENTS/RESULTS/CYC-0093-experience.md), [démonstration v2 du cycle 89](../DRAFTS/CYC-0089-v2.md), [errata](../DRAFTS/CYC-0089-v2-errata.md).
