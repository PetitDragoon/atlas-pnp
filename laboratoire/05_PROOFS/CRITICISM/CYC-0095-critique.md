# CYC-0095 · Critique : plancher en n^{2/3}, absorption à plusieurs lignes, schéma par horaires dans le modèle

Contradicteur du cycle (agent Claude Opus), 10 décembre 2026. Pièce attaquée : [démonstration CYC-0095](../DRAFTS/CYC-0095.md), contre l’[énoncé figé](../../01_PROBLEM/cycle-0095/spec.md). Expérience relue : `laboratoire/07_EXPERIMENTS/CYC-0095/experience.py`, sa sortie et le [compte rendu](../../07_EXPERIMENTS/RESULTS/CYC-0095-experience.md). Tests adverses : `laboratoire/07_EXPERIMENTS/CYC-0095/contradicteur/tests_contradicteur.py`, sortie `sortie_contradicteur.txt` (Python 3.14.8, 11 s, « SUCCÈS : aucun échec »).

## Questions et réponses

**Le plancher en n^{2/3} (théorème 13) tient-il ?** Oui, à mon avis. J’ai refait chaque étape de mon côté sans trouver d’erreur de raisonnement. Mes tests exacts sur de vrais schémas polynomiaux, et sur de grandes conceptions de dimensions, ne le prennent pas en défaut. Une seule constante est arrondie du mauvais côté (29,07 au lieu de 29,08) ; la borne finale θn^{2/3}/29,1 − 1 n’est pas touchée.

**Qu’est-ce qui doit changer ?** Surtout la portée des phrases, pas les preuves. Le théorème 13 vaut pour le coût de type produit seulement, et sur la famille 𝓕(λ₀), pas sur la 3-CNF aléatoire du théorème 8.3 de la source. Les chiffres de croisement pour θ de Fano ou de Petersen ne décrivent aucune famille infinie. La comparaison des petits cas au schéma par horaires ne vaut que pour les trois matrices M₀ essayées.

**Le modèle de l’énoncé est-il celui de la source ?** Oui, pour le type produit. Je l’ai relu sur la page HTML : degré ≤ R sur toutes les coordonnées, récupération exacte jusqu’au degré MR, condition (3) pour tout groupe autre que celui de la clause, coût par point qui contient 2^{ρ_t}, maximum sur les points.

## Ce que le carnet savait déjà

Je n’ai interrogé ni la mémoire ni la littérature du carnet : la consigne me limitait à l’énoncé, à la démonstration, à l’expérience et aux démonstrations CYC-0093 v2 (avec son errata) et CYC-0089 v2. Ce que ces entrées donnaient :

- **L’énoncé** : le modèle de Dias et Lima recopié, les lemmes 6.1 et 6.2, les théorèmes 8.1 et 8.3, la section 9 résumée ; la famille 𝓕(λ₀) ; le lemme de mélange et de coupe ; les planchers du schéma par horaires facturés en r·h·c.
- **CYC-0093 v2** : le lemme 22 (mélange et coupe), le lemme 23 (occurrences éloignées), le lemme 24 (h se simplifie), le théorème 14 (borne par le nombre d’horaires) et le théorème 29 (majoration 4n(log₂ log₂ n)²/√log₂ n pour n ≥ 2^{2^{16}}). J’ai relu leurs énoncés ; l’errata (réserves N1 à N4) ne touche aucun énoncé employé ici.
- **La démonstration elle-même** dit que le carnet croyait, au 9 décembre, que la chute de rang « ne dépasse pas » √n.

## Le théorème principal, refait pas à pas

Je reprends la preuve du théorème 13 sans le texte, puis je compare.

**Rang par blocs (lemme 3).** On range les colonnes v_1, …, v_k de N_F(t) par groupe. Le rang d’une matrice est au plus la somme des rangs de ses blocs de colonnes. Dans le bloc h, une ligne i dont la clause n’est pas dans h est la restriction de P_{o_i}(t) aux colonnes du bloc. Par (3), appliquée exactement comme écrite (h ≠ α_t(e_i)), P_{o_i}(t)|_{S_{t,h}} est dans 𝓡_{t,h} ; sa restriction aux colonnes est dans la projection, de dimension ≤ d_h. Il reste b_h lignes libres. Rang du bloc ≤ min(m_h, d_h + b_h). Cas limites vérifiés :
- occurrence non étrangère (v_i ∈ S_{t,h}, α_t(e_i) = h) : comptée dans m_h et dans b_h ; elle ne contribue pas à m_h − b_h. Juste ;
- groupe non mesuré : d_h = 0, le bloc a un rang ≤ b_h. Juste ;
- groupe qui contient des variables de la famille et reçoit des clauses de la famille : les lignes libres sont celles dont la clause est en h, que leur variable soit en h ou non. Juste ;
- un groupe sans colonne de la famille ne coûte rien (m_h = 0). Juste.

**Somme sur les points (lemme 4, étape 1).** det N_F vaut 1 en 0 (N_F(0) = I, variables distinctes), a un degré ≤ kR, et (T − t)^{k − rang N_F(t)} le divise (lemme 1, que j’ai refait par un changement de base constant). Les facteurs en des points distincts sont premiers entre eux. Donc Σ_t ch_F(t) ≤ kR **pour chaque tirage** ; on prend l’espérance : Σ_t D_t ≤ π·n·R. Le tirage ne retient qu’une occurrence par variable : les variables sont distinctes.

**Σ_t (q_t + 1) ≥ MR + 1 (fait 6).** Il vient de (b) seul : sinon f = Π_t (T − t)^{q_t+1} a un degré ≤ MR, des données de Hermite nulles, et f(0) ≠ 0 car 0 ∉ X ; Λ(f) = 0 ≠ f(0). L’étape 2 compare deux sommes sur X : si q_t + 1 ≤ 3D_t/π partout, Σ(q_t + 1) ≤ 3nR = MR. Contradiction. Le point t trouvé dépend de π ; π ne dépend que de S̄, ρ̄, n, θ, qui sont des maxima sur X. Juste.

**Indépendance et identité Σ_h E Z_h = −ρ_t.** Pour h fixé, X_h ne lit que les tirages des variables de S_{t,h}, Y_h ceux des variables hors de S_{t,h}. Les tirages des variables sont indépendants : X_h et Y_h aussi. Chaque occurrence retenue étrangère compte une fois dans X (groupe de sa variable) et une fois dans Y (groupe de sa clause) : Σ_h X_h = Σ_h Y_h pour chaque tirage. Donc Σ_h E Z_h = −Σ_h d_{t,h} = −ρ_t. Juste.

**Les deux inégalités probabilistes.** (i) Z₊ = (Z + |Z|)/2 et E|Z| ≥ max(|EZ|, E|Z − EZ| − |EZ|) ≥ ½E|Z − EZ| : E Z₊ ≥ ½EZ + ¼E|Z − EZ|. (ii) Pour W somme de termes indépendants, centrés, bornés par 1 : E W⁴ = Σ E ζ_i⁴ + 3Σ_{i≠j} E ζ_i² E ζ_j² ≤ σ² + 3σ⁴ ; Hölder (3/2, 3) donne σ² ≤ (E|W|)^{2/3}(E W⁴)^{1/3}, d’où E|W| ≥ σ²/√(1 + 3σ²) ≥ ½min(σ², σ). Les deux sont justes. Je les ai vérifiées en fractions sur 600 lois (T2) ; la marge minimale de (i) est 1/1152 > 0. L’indépendance est indispensable : W = ξ − ξ a une « variance formelle » Σ p(1 − p) > 0 et E|W| = 0.

**Groupes légers.** K = 2S̄/θ. Il y a n clauses, donc moins de n/K groupes ont plus de K clauses. Chacun a E X_h ≤ πS̄. Σ_h E X_h = (π/3)Φ_t ≥ π(θn − S̄) par le lemme C. Les groupes légers gardent ≥ π(θn/2 − S̄). Dans un groupe léger, E Y_h ≤ (π/3)·3|C_h| ≤ πK et σ_h² ≤ π(S̄ + K) ≤ 3πS̄/θ. Juste. J’ai aussi refait le lemme C (mélange, puis Cauchy–Schwarz sur les groupes) : Φ_t ≥ 3n − 3s_t − σ₂n ≥ 3θn − 3s_t.

**Choix de π et trois cas.** π = λθ/(3S̄) ne dépend pas du point. Cas 1 : π ≤ θ/3 ≤ ⅓. Cas 2 : π = x²θ/(3S̄) ≤ ½ exactement par la condition du cas. Constantes : A = 3θn/64, B = 9S̄ρ̄/(2θ), x = 192S̄ρ̄/(θ²n) ; cas 2 : A/x − B/x² = A²/(4B) = θ³n²/(8192·S̄ρ̄) ; cas 3 : S̄ρ̄² > θ³n²/24576. Je retrouve les trois valeurs (T4, 5 000 tirages, fractions). Dans le cas 2, x ≥ 1 force ρ̄ ≥ 1, donc E ≥ 1 et la division par E² est licite.

**Contre-exemple cherché.** J’ai construit de vrais schémas : formes polynomiales P_o résolues par le critère linéaire (lemme 27) contre des espaces 𝓡_{t,h} aléatoires de dimension ≤ 2, sur K4 et Fano, avec des points entiers, demis et négatifs, puis vérifié (3) en fractions. Sur 16 schémas et 68 592 familles de variables distinctes, prises chacune en tous les points : aucune violation du lemme 3 ni du lemme 4 ; le rapport Σ_t(k − rang)/(kR) atteint 1 (la borne est serrée) ; l’inégalité de l’étape 1 tient en espérance exacte pour π = ½ (T1). Sur 36 grandes conceptions de dimensions (n = 150 à 600, affectations au hasard, gloutonnes ou « équilibrées » comme dans la proposition 16), avec les lois marginales exactes de X_h − Y_h : Σ_h E Z_h = −ρ_t, D_t ≥ ¼ΣMAD_h − ρ_t/2, σ_h² ≥ (1 − π)E X_h, la borne des groupes légers, la minoration de l’étape 7 et celle de l’étape 8 tiennent toutes (T3). Je n’ai pas trouvé de contre-exemple.

**Compatibilités.** (i) Avec la majoration : θn^{2/3}/29,1 est très au-dessous de 4n(log₂ log₂ n)²/√log₂ n ; pas de conflit. (ii) Avec le modèle affaibli ℳ₁ à coût 2^{⌈√n⌉} : ℳ₁ retire exactement ce dont l’étape 1 se sert (les coefficients croisés polynomiaux) ; pas de conflit. (iii) Avec les petits cas : le plancher est négatif pour n < (29,1/θ)^{3/2} ; pas de conflit. (iv) Avec la source : elle dit que *sa technique* (contrainte (w + 1)s + q ≳ tw) ne peut dépasser 2^{Õ(√n)}, et que la conception de sa section 9 « amènerait » le schéma à 2^{Õ(√n)}. C’est un conditionnel. La source n’affirme pas que cette conception existe. Le théorème 13 ne contredit donc aucune affirmation de la source ; il tranche une question qu’elle laisse ouverte, sur 𝓕(λ₀).

**Verdict.** Le théorème 13 est démontré, pour le modèle de l’énoncé (type produit), sur 𝓕(λ₀), sur ℚ (la preuve vaut sur tout corps). Les objections O1 à O4 portent sur sa portée et sur une constante.

## Objections

**O1 · Constante arrondie du mauvais côté.** Gravité : mineure. Endroit : énoncé du théorème 13 (terme θn^{2/3}/29,07), cas 3 de l’étape 8 (« θn^{2/3}/24576^{1/3} = θn^{2/3}/29,07 »). Témoin : 24576^{1/3} = 29,0739… > 29,07 (T4, et C15 du rédacteur affiche 29,0739). La preuve donne E > θn^{2/3}/29,0739, ce qui est un peu moins que θn^{2/3}/29,07. L’autre constante est arrondie du bon côté (8192^{1/3} = 20,1587 < 20,16). La borne finale θn^{2/3}/29,1 − 1 reste vraie : T4 la contrôle pour n de 4 à 3 000 et de 10⁴ à 10^{18} [flottant]. Ce qui la lèverait : écrire 29,08 (ou 24576^{1/3}).

**O2 · Le théorème 13 ne vaut que pour le coût de type produit.** Gravité : moyenne (énoncé à restreindre). Endroit : titre de la démonstration (« pour tout schéma du modèle de Dias et Lima »), « Questions et réponses », réponse à la question 2. Raisonnement : la source a deux modèles de coût (section 5.2, relue). Le type « DP » facture max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))) ; seul le type « produit » ajoute 2^{ρ_t}. Le théorème 13 emploie ρ̄ ≤ E (cas 3 : E³ ≥ S̄ρ̄² ; cas 2 : S̄ρ̄ ≤ E²). Les théorèmes 11, 13, les propositions 17, 18 et le théorème 20 emploient tous ρ_t ≤ E. Aucun ne dit rien du type DP, où w_t ≤ ρ_t peut être bien plus petit. Le théorème 8.1 de la source, lui, couvre les deux types. L’énoncé du cycle déclare bien le type produit, et la « Portée » le redit ; mais le titre et les réponses disent « tout schéma du modèle ». Ce qui reste vrai pour le type DP : le corollaire 14, lu comme énoncé sur les paramètres (S̄, ρ̄, q̄), ne dépend pas du coût ; il exclut donc la conception de la section 9 (peu de lignes par groupe) dans les deux types. Ce qui la lèverait : écrire « de type produit » dans le titre, les réponses et l’énoncé du théorème 13 ; dire que le corollaire 14 vaut sur les paramètres.

**O3 · La famille n’est pas celle du plancher publié.** Gravité : moyenne (portée à préciser). Endroit : « Questions et réponses » (« dépasse l’ordre 2^{Ω(√n)} »), section 3.2, réponse à la question 2 ; et la formulation de la mission (« dépasse le plancher publié »). Raisonnement : le théorème 8.3 de la source porte sur la 3-CNF uniformément aléatoire à Δn clauses, Δ > 3, après la réduction à occurrences bornées F⋆ (cycles de Tovey) ou sur les feuilles de la sparsification. Le théorème 13 porte sur 𝓕(λ₀) : exactement n clauses, trois occurrences par variable, et Φ_t ≥ 3θn − 3s_t. La preuve emploie ces trois hypothèses (étape 6 : « moins de n/K groupes lourds » ; Σ_h E X_h = (π/3)Φ_t ; lemme C). Pour F⋆, la formule contient des cycles de 2-clauses, et l’analogue du lemme C n’est pas démontré. Le plancher en n^{2/3} n’est donc pas établi sur la famille du théorème 8.3 ; sur 𝓕(λ₀), la source n’avait que le théorème 8.1 (par la largeur d’arbre), qui donne aussi √n (corollaire 12′). Ce qui la lèverait : dire « sur 𝓕(λ₀) » partout où l’on compare au plancher publié ; ou démontrer une version du lemme C pour F⋆ et des degrés de variables bornés quelconques (les constantes de l’étape 6 changent, la structure de la preuve non).

**O4 · Les croisements pour Fano et Petersen ne décrivent aucune famille infinie.** Gravité : mineure. Endroit : énoncé du théorème 13 (« de n ≈ 1,2·10⁹ pour θ = 1 − √2/3, de n ≈ 4,9·10⁹ pour θ = ⅓ »), C15. Raisonnement : la matrice d’incidence B de 𝓕(λ₀) est la matrice de biadjacence d’un graphe biparti 3-régulier ; σ₂(B) est sa deuxième valeur propre. Par la borne d’Alon–Boppana (Nilli 1991), σ₂ ≥ 2√2 − o(1) quand n → ∞. Pour λ₀ < 2√2, 𝓕(λ₀) est donc finie, et θ ≤ 1 − 2√2/3 + o(1) ≈ 0,0572 pour toute suite infinie. T6 [flottant] trouve σ₂ ≈ 2,826 pour n = 800 (θ ≈ 0,058). Les seuils 1,2·10⁹ et 4,9·10⁹ évaluent une formule pour des θ qu’aucune grande formule n’atteint. Le seuil 1,15·10^{12} (λ₀ = 2√2 + 0,01) est le seul pertinent. Ce qui la lèverait : retirer ces deux valeurs ou les marquer « sans famille infinie », et citer la borne d’Alon–Boppana.

**O5 · « Le modèle fait strictement mieux que le schéma par horaires dix fois » : seulement contre trois M₀.** Gravité : moyenne (énoncé à restreindre). Endroit : « Questions et réponses » (troisième réponse), réponse à la question 4, tableau de la section 5, obligation L19. Raisonnement : la colonne « horaires » prend le meilleur de M₀ ∈ {zéro, identité permise, cliques gloutonnes}. La méthode le dit (« une autre M₀ pourrait faire mieux sur les instances de B ») ; les réponses ne le disent plus. Pour les instances A(k, Q, R), l’argument « quelle que soit M₀ » est donné et je l’ai relu : juste. Pour les douze instances de B, aucun minorant du schéma par horaires sur toutes les M₀ admissibles n’est calculé. L’explication proposée (« le schéma par horaires ne sait faire perdre sa variable que par M₀[u, u] ») porte sur les pertes ; elle ne borne pas ρ^min quand M₀ réalise une vraie absorption. Ce qui la lèverait : écrire « contre les trois M₀ essayées » ; ou calculer, instance par instance, un minorant de max_t ρ^min_t valable pour toute M₀ admissible (par exemple le minorant du lemme 4, restreint aux formes de la proposition 22, ou une énumération des supports).

**O6 · Proposition 10 : la conception aux points ajoutés n’est pas donnée.** Gravité : mineure. Endroit : proposition 10, « Dans le modèle », dernière phrase. Raisonnement : il faut ajouter des points pour que Σ(q_t + 1) ≥ MR + 1, et dire quels groupes on y met ; sinon (3) n’est pas vérifiée là, et la famille pourrait y être logée (le compte « exactement m points » en dépend). Témoin : T5 ajoute des points à un seul groupe {v_1, …, v_k, z} (aucune occurrence étrangère, (3) vide) ; la famille reste logée en exactement m points pour (k, d, R) = (3, 1, 2), (4, 2, 1), (5, 3, 2). Ce qui la lèverait : une phrase qui donne cette conception.

**O7 · Proposition 16 : « l’argument par familles aléatoires » est celui à probabilité uniforme.** Gravité : mineure. Endroit : proposition 16 et sa phrase de conclusion ; section 3.3 « Deux façons de dire ce qui arrête » ; section 6. Raisonnement : la preuve emploie E X_h = E Y_h, qui vient de ce que chaque variable est retenue avec la même probabilité π. Avec des probabilités π_v qui dépendent de la variable (familles toujours produit, mais adaptées aux groupes), l’égalité tombe, et rien ne dit que le profil résiste. La démonstration le signale pour les familles « non aléatoires », pas pour les familles produit non uniformes. Ce qui la lèverait : écrire « par familles produit à probabilité uniforme » ; classer les familles produit non uniformes parmi les pistes ouvertes.

**O8 · Corollaire 14 : « √n groupes, donc S̄ ≈ √n ».** Gravité : mineure. Endroit : corollaire 14. Raisonnement : √n groupes donnent S̄ ≥ √n, pas S̄ ≈ √n. L’argument correct est plus simple : la conception de la section 9 aurait un coût 2^{Õ(√n)}, donc s_t, ρ_t et q_t (pour q_t < n/2) sont tous Õ(√n), ce que le théorème 13 interdit pour n grand. Ce qui la lèverait : remplacer la phrase par ce renvoi.

**O9 · L’expérience ne contrôle pas les étapes 6 et 7 sur une conception concrète, ni le lemme 4 sur un schéma à espaces non coordonnés.** Gravité : mineure. Endroit : compte rendu de l’expérience, C6, C6bis, C14. Raisonnement : C6 tire des dimensions sur K4 et Fano, où l’hypothèse S̄ ≤ θn/4 ne peut pas tenir (θn/4 < 1) ; les groupes légers et la minoration de l’étape 7 n’y sont pas en jeu. C6bis teste l’étape 1 sur un seul témoin, qui est un schéma « par perte » (espaces engendrés par des vecteurs de base). C14 ne contrôle que l’arithmétique, à partir de la minoration de l’étape 7 supposée. Les contrôles disent ce qu’ils font, mais le tableau les présente comme servant les « étapes 1, 3, 4, 5 » sans dire ces limites. Ce qui la lèverait : ajouter des contrôles du type T1 (vrais schémas, espaces aléatoires) et T3 (grandes conceptions, lois marginales exactes) ; mes deux tests passent.

## Énoncés cités : comparaison aux sources

Source relue : Dias 2026, arXiv:2611.00517v1, version HTML, le 10 décembre 2026, à travers un outil de lecture de page (qui résume ; je n’ai pas vu le TeX). Les formules à racines carrées du théorème 8.1 ne m’ont été rendues qu’approximativement (« environ √((τ + 1)/2) − 1 »).

| Énoncé | Source (relu) | Énoncé du cycle et usage | Écart |
|---|---|---|---|
| Déf. 5.1 (a) | P_o(T) ∈ ℚ[T]^n de degré ≤ R, P_o(0) = e_v ; c_o = (P_o)_v | Identique. Le théorème 13 emploie le degré des coefficients croisés (lemme 4) | Aucun |
| Déf. 5.1 (b) | Λ linéaire sur les données de Hermite, Λ(f) = f(0) pour tout f de degré ≤ MR | Identique ; fait 6 | Aucun |
| Déf. 5.1 (c), condition (3) | Pour toute clause e, tout v ∈ I_e, tout groupe h ≠ α_t(e) : P_{e,v}(t)|_{S_{t,h}} ∈ 𝓡_{t,h}. Le graphe d’interaction I_t est construit ensuite ; il n’entre pas dans (3) | Identique ; lemme 3 l’emploie tel quel | Aucun |
| Sect. 5.2, coût | κ(t) ≥ max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))) (type DP) ; en plus κ(t) ≥ 2^{ρ_t} (type produit), ρ_t = Σ_h dim 𝓡_{t,h} ; temps T si max_t κ(t) ≤ T ; le nombre de points n’est pas facturé | Type produit, 2^{w_t} omis car w_t ≤ ρ_t ; maximum sur les points | Fidèle pour le type produit. Le type DP n’est pas couvert (O2) |
| Lemme 6.1 | Si v ∈ S_{t,h}, h ≠ α_t(e), h non mesuré, alors o perd sa variable ; si o ne la perd pas, h est mesuré **et adjacent à α_t(e) dans I_t** | Seule la première moitié est recopiée et employée ; redémontrée en une ligne | La seconde moitié n’est pas employée ; sans effet |
| Lemme 6.2 | Il existe t ∈ X avec |Z_t| ≤ q_t ; preuve par G = Π c_o | Identique ; retrouvé comme cas du lemme 5 | Aucun |
| Th. 8.1 | Tout schéma, de type DP ou produit, coûte au moins 2 à la puissance min(≈ √((τ + 1)/2) − 1, (τ + 1)/2, ⌊n/2⌋), τ la largeur d’arbre primale | Recopié ; employé seulement au corollaire 12′ | La forme exacte de la racine n’a pas pu être relue mot à mot par moi ; le corollaire 12′ n’est pas porteur (le théorème 11 le remplace sans source) |
| Th. 8.3 | 3-CNF uniforme, m = Δn, Δ > 3, avec forte probabilité ; (a) sur la formule à occurrences bornées F⋆ (cycles de Tovey), (b) sur les feuilles de la sparsification | Résumé « sur une 3-CNF aléatoire » | L’énoncé du cycle omet F⋆ et les feuilles ; sans effet sur les preuves, mais voir O3 |
| Sect. 9 | La technique « ne peut dépasser » 2^{Õ(√n)}, sa seule contrainte étant (w + 1)s + q ≳ tw ; une conception (≈ √n groupes, largeur O(√n), ordre O(√n), O(1) ou polylog lignes par groupe) « amènerait » le schéma à 2^{Õ(√n)} : conditionnel, présenté comme un ingrédient nouveau à trouver ; une paire étrangère dans un groupe à une ligne n’est absorbée que si le mineur c·c′ − p·p′ s’annule, donc en ≤ 2R points ; l’extension à plusieurs lignes est dite ouverte | Fidèle | Aucun. La démonstration ne prête pas aux auteurs l’affirmation que la conception existe |
| CYC-0093 v2, lemme 22, lemmes 23, 24, théorèmes 14, 29 | Énoncés relus dans la pièce ; audités avec réserves N1 à N4 (errata), aucune sur ces énoncés | Employés aux propositions 21 et 26 | Le théorème 29 suppose n ≥ 2^{2^{16}} et ℚ : repris tel quel. Aucun écart |

Ce que vaut chaque source : Dias 2026 est une prépublication ; ses énoncés sont relus, ses preuves non (sauf celles des lemmes 6.1 et 6.2, redémontrés dans la pièce). Brito 2022 (publié) n’est employé que pour l’existence d’une suite infinie dans 𝓕(λ₀) avec λ₀ > 2√2 ; je ne l’ai pas relu. Hoeffding 1963 (publié, classique) sert seulement à la proposition 16, qui n’est pas un résultat porteur. Le manuscrit d’OpenAI n’est repris qu’à travers l’énoncé ; je ne l’ai pas relu.

## Hypothèses réellement employées et portée

| Résultat | Hypothèses qui servent, et où | Si on en retire une |
|---|---|---|
| Lemmes 1 à 5, fait 6 | (a) : degré ≤ R de toutes les coordonnées et P_o(0) = e_v (lemme 2) ; (3) (lemme 3) ; (b) exacte jusqu’au degré MR et 0 ∉ X (lemme 5, fait 6) ; points distincts | Récupération non exacte (ou exacte seulement jusqu’à un degré plus bas) : le fait 6 tombe, l’étape 2 aussi. Coefficients croisés non polynomiaux (ℳ₁) : le lemme 4 tombe, et le coût 2^{⌈√n⌉} devient possible (proposition 15, relue : juste). Autre corps : rien ne change. Points non entiers : rien ne change (T1 emploie des demis et des négatifs) |
| Corollaire 8, proposition 10 | Lemme 4 ; variables distinctes | Occurrences d’une même variable : aucune borne (remarque 9, juste) |
| Théorème 11 | Lemmes 6.1, 6.2 ; coût avec ρ_t ; lemme C | Type DP : ne s’applique pas (O2) |
| Théorème 13 | Lemme 4 (étape 1) ; lemme 3 sous la forme fine ; fait 6 (étape 2) ; indépendance des tirages (étapes 3 et 5) ; exactement n clauses (étape 6, groupes lourds) ; au plus trois occurrences par clause et par variable (E Y_h ≤ πK, σ_h² ≤ 3πS̄/θ, π/3 par occurrence) ; lemme C (Φ_t ≥ 3θn − 3s_t) ; coût : s_t, ρ_t, q_t ≤ E | Clauses plus larges ou variables à plus de trois occurrences : la preuve passe avec d’autres constantes, si une coupe du type du lemme C vaut ; non écrit. Sans expansion (lemme C) : rien. Autre famille (3-CNF aléatoire via F⋆) : non démontré (O3). Type DP : rien (O2) |
| Propositions 17, 18, théorème 20 | Lemme 4 ou 5, fait 6, lemme C ; le théorème 20 emploie la définition de schéma statique et le lemme de Turán | Mêmes remarques ; relus ligne à ligne, justes |
| Propositions 22 à 26 | Construction du manuscrit telle que recopiée dans l’énoncé ; acquis du cycle 93 | La proposition 26 (i) suppose des horaires de variables équilibrés et r ≥ 4/θ ; juste |
| Lemmes 27, 28 | Algèbre linéaire (alternative de Fredholm, poids de Lagrange non nuls car 0 ∉ X) | Justes ; relus |

**Ce que les résultats ne disent pas.** Rien d’un algorithme réel qui ne suit pas le modèle : ni de la forme parité ni de la contraction du manuscrit, qui sortent de (a) ou de (b) ; ni d’une évaluation qui ne paierait pas 2^{ρ_t} (type DP) ; ni de l’hypothèse du temps exponentiel ; ni de P contre NP. Le théorème 13 n’est pas un plancher sur la 3-CNF aléatoire. Les petits cas (n ≤ 10) ne disent rien d’asymptotique ; la démonstration le dit.

## Tests adverses

Programme : `laboratoire/07_EXPERIMENTS/CYC-0095/contradicteur/tests_contradicteur.py` (bibliothèque standard, fractions exactes sauf T4 en partie et T6). Sortie : `sortie_contradicteur.txt`. Commande, depuis ce dossier : `python3 -B tests_contradicteur.py`. Durée mesurée : environ 11 s. Graines fixes. Aucun code tiers, aucun programme du rédacteur ni des explorateurs n’a été exécuté.

| Test | Ce qu’il fait | Résultat |
|---|---|---|
| T1 | 16 vrais schémas (K4, Fano ; R = 1, 2 ; points 1, 2, 3, −1, ½) : espaces 𝓡_{t,h} aléatoires de dimension ≤ 2, formes P_o résolues par le système linéaire du lemme 27 avec une solution aléatoire, (3) vérifiée en fractions. Toutes les familles de variables distinctes (68 592), en tous les points | Lemme 3 : 0 violation ; chute réelle > chute garantie dans 44 855 cas (la forme fine n’est pas serrée en général). Lemme 4 : 0 violation, rapport maximal Σ_t(k − rang)/(kR) = 1. Étape 1 en espérance exacte (π = ½) : tient pour les 16 schémas |
| T2 | 600 lois exactes de sommes de Bernoulli signées | E W⁴ ≤ σ² + 3σ⁴, E\|W\| ≥ σ²/√(1 + 3σ²), E\|W\| ≥ ½min(σ², σ), E Z₊ ≥ ½EZ + ¼E\|Z − EZ\| (marge minimale 1/1152) : aucun échec |
| T3 | 36 conceptions de dimensions sur des formules (3, 3)-régulières aléatoires, n = 150 à 600, groupes de taille 2 à 5, affectations au hasard, gloutonnes ou équilibrées, dimensions 0 à 3 ; θ effectif tel que Φ_t = 3θn − 3S̄ ; λ et π choisis comme à l’étape 8 ; lois marginales exactes de X_h − Y_h par convolution | Σ_h E Z_h = −ρ_t ; D_t ≥ ¼ΣMAD_h − ρ_t/2 ; σ_h² ≥ (1 − π)E X_h ; σ_h² ≤ 3πS̄/θ dans les groupes légers ; Σ_léger E X_h ≥ π(θn/2 − S̄) ; minorations des étapes 7 et 8 : aucun échec |
| T4 | 5 000 tirages exacts de (θ, n, S̄, ρ̄), cas 1 : 1 123, cas 2 : 797, cas 3 : 3 080 ; borne finale [flottant] | Identités et conclusions des trois cas : justes. 24576^{1/3} = 29,0739 (O1). Borne finale ≥ θn^{2/3}/29,1 − 1 pour n ≥ 4 : juste |
| T5 | Proposition 10, (k, d, R) = (3, 1, 2), (4, 2, 1), (5, 3, 2), complétée par des points de récupération à un seul groupe | Logée en exactement m points ; aucun point ajouté ne loge la famille (O6) |
| T6 | [flottant] σ₂ de formules (3, 3)-régulières aléatoires, n = 50, 200, 800 | σ₂ ≈ 2,775 ; 2,794 ; 2,826 → 2√2 (O4) |

**L’expérience du rédacteur contrôle-t-elle ce qu’elle dit ?** Pour l’essentiel, oui. J’ai relu C5, C6, C6bis, C14, C15 et la méthode de C11 ; leurs sorties correspondent aux affirmations. Trois limites : C6 et C6bis ne mettent pas en jeu les étapes 6 et 7, ni un schéma à espaces non coordonnés (O9) ; C15 évalue des seuils pour des θ sans famille infinie (O4) ; C11 compare le modèle au schéma par horaires pour trois M₀ seulement (O5). Je n’ai pas rejoué C11 de mon côté.

## Ce qui résiste

- **Le théorème 13** (plancher θn^{2/3}/29,1 − 1 sur 𝓕(λ₀), type produit) : refait étape par étape, constantes retrouvées, aucun contre-exemple sur de vrais schémas ni sur de grandes conceptions. C’est le point le plus fort du cycle.
- **Le corollaire 14**, lu sur les paramètres : la conception de la section 9 de la source est impossible sur 𝓕(λ₀) pour n grand, quel que soit le type de coût.
- **Les lemmes 1 à 5 et le fait 6**, avec la forme fine du lemme 3 (plus forte que celle de la carte).
- **Le corollaire 8 et la proposition 10** : ⌊kR/(k − d)⌋ points, borne atteinte par une vraie absorption pour d ≥ 1 (sous O6).
- **Le théorème 11** (√(2θn/3) − 1, sans source) et le **lemme 12** (tw + 1 ≥ γ₀n/(12 + γ₀)).
- **Les propositions 17 et 18 et le théorème 20** (planchers par classe) : relus, constantes vérifiées à la main.
- **Les propositions 22 à 25** (le schéma par horaires est un schéma du modèle, de degré R_s − 1, statique ; ρ_t ≤ Σ_g min(|S_{t,g}|, h·c) ≤ min(n, r·h·c)) et la **proposition 26 (i)** (les planchers acquis portent sur r·h·c, pas sur ρ_t).
- **Le lemme 27** (critère linéaire et son dual) et le **lemme 28** (schémas par perte).
- **La proposition 15** (modèle affaibli à coût 2^{⌈√n⌉}) et la **proposition 21** (majoration, à partir du théorème 29 du cycle 93).

## Ce que je n’ai pas vérifié

- La preuve des théorèmes 8.1 et 8.3 de la source, et le texte exact (TeX) de ses formules ; je n’ai lu la page qu’à travers un outil qui résume.
- La proposition 26 (ii) au-delà de sa structure : elle s’appuie sur le lemme 1 et le théorème 14 du cycle 93, que je n’ai pas refaits.
- Les petits cas de C11 : je n’ai rejoué ni le minorant par programmation dynamique, ni l’optimum des schémas par perte, ni les témoins de B.
- La proposition 16 au-delà de sa preuve écrite (Hoeffding non relu ; C13 du rédacteur en flottants).
- Brito 2022 (existence de la famille pour λ₀ > 2√2) et la borne d’Alon–Boppana : cités, non relus.
- Le manuscrit d’OpenAI : seulement à travers l’énoncé.
- Une version du lemme C pour F⋆ (O3) : non tentée.

## Références

- Dias 2026 — F. Dias, Y. Lima, « Limits and Constants of OpenAI’s Claimed ETH Refutation », arXiv:2611.00517v1 (31 octobre 2026). Définition 5.1, section 5.2, lemmes 6.1 et 6.2, théorèmes 8.1 et 8.3, section 9 : relus sur la version HTML le 10 décembre 2026, à travers un outil de lecture. Prépublication.
- Brito 2022 — G. Brito, I. Dumitriu, K. D. Harris, « Spectral gap in random bipartite biregular graphs and applications », Combinatorics, Probability and Computing 31 (2022) ; arXiv:1804.07808. Non relu ; cité par la démonstration.
- Hoeffding 1963 — W. Hoeffding, « Probability inequalities for sums of bounded random variables », Journal of the American Statistical Association 58 (1963). Non relu.
- Nilli 1991 — A. Nilli, « On the second eigenvalue of a graph », Discrete Mathematics 91 (1991), 207–210 ; doi:10.1016/0012-365X(91)90112-F. Borne d’Alon–Boppana, citée de mémoire, non relue (O4).
- Carnet : [CYC-0095](../DRAFTS/CYC-0095.md), [CYC-0093 v2](../DRAFTS/CYC-0093-v2.md) et son [errata](../DRAFTS/CYC-0093-v2-errata.md), [CYC-0089 v2](../DRAFTS/CYC-0089-v2.md), l’[énoncé du cycle](../../01_PROBLEM/cycle-0095/spec.md).
