# Route 3-SAT · Dossier Z · Antériorité de la piste « zéros et interpolation de Barvinok »

Statut — Dossier de bibliothécaire rendu le 7 décembre 2026 au lead de la route « Accélérer 3-SAT », pour la [fiche de cadrage](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md). Agent Claude Opus, contexte neuf, web seul, aucun fichier du projet. Rapport reproduit tel que rendu ; les passages marqués « de mémoire » ou « déduction » ne sont pas vérifiés. Rien ici n’a le statut d’un résultat de cycle.  
Coût mesuré — 114 551 tokens, 35 appels d’outils, 4 min 57 s.

---

# Contrôle d'antériorité : interpolation de Barvinok et zéros de Z_F(z) pour les CNF

## Verdict
1. **L'outil est publié, mais seulement dans des régimes faciles.** Barvinok, puis Patel et Regts, ont traité Σ_x e^{λ f(x)} sur le cube booléen, en « haute température » (z proche de 1). Pour les CSP booléens à contraintes dures (k-CNF à occurrences bornées), on a des zones sans zéros et des algorithmes déterministes, dans le régime du lemme local.
2. **L'extension à des formules générales est fermée.** Ce que tu cherches demande une bande sans zéros d'épaisseur constante autour de [0,1]. Pour les familles où le comptage approché est NP-difficile (au-delà de pD² ≳ 1), une telle bande donnerait un algorithme quasi polynomial, sauf effondrement de classes. La décision de SAT par Z_F(2^{−n−1}) coûterait au moins e^{Ω(n)} coefficients.
3. **Une question reste ouverte** : les zéros de Lee–Yang de k-CNF dans tout le régime du lemme local. Liu et Yu (2026) disent ne l'obtenir que sur une grande sous-instance. Je n'ai trouvé aucun résultat publié sur les zéros de Fisher (variable z) de k-CNF ou de MAX-SAT.

## Q1. Antériorité directe

- **Barvinok, cube booléen** (arXiv 1503.07463) [lu : résumé]. Pour f polynomiale sur {−1,1}^n à N monômes, la moyenne de e^{λf} s'approche à ε relatif en temps N^{O(ln n − ln ε)}. Condition : |λ| < 1/(2L√deg f), où L majore une constante de type Lipschitz de f. Corollaire : approximation du maximum de f à coefficients ±1 et occurrences bornées. Le résumé ne cite pas SAT. Mais ton Z_F(z) en est un cas particulier : z = e^{λ}, f = −viol_F, sous une condition de petitesse sur |λ|, donc **z proche de 1 seulement** [déduction de ma part].
- **Barvinok–Regts, CPC 28 (2019) 696–719** (arXiv 1706.05423) [lu : résumé par la recherche]. Le cadre : vecteurs 0-1 solutions d'un système linéaire creux, au plus r variables par équation, au plus c équations par variable. Le poids est non nul si |w_i| ≤ α(r√c)^{−1}, avec un algorithme en (rc)^{O(ln n − ln ε)}. Les auteurs rappellent que décider si l'ensemble est vide est NP-difficile, donc tout espoir de calcul exact est exclu.
- **Patel–Regts, SICOMP 46(6) (2017) 1893–1919** [résumé seulement]. Calcul des coefficients en temps polynomial pour les polynômes de graphes à degré borné.
- **Bencs–Regts (2025)** [résumé seulement] propose un calcul plus simple de ces coefficients (arXiv 2507.03135, non ouvert).
- **Galvin, McKinley, Perkins, Sarantis, Tetali, CPC 33 (2024) 65–84** (arXiv 2211.00464) [lu : résumé par la recherche]. Les hypergraphes de degré maximal Δ ont un disque sans zéros presque aussi grand que celui de Shearer pour les graphes ; c'est optimal à des facteurs logarithmiques près. Leur conjecture sur les hypergraphes linéaires (rayon Ω(Δ^{−1/(k−1)})) est réfutée par S. Zhang (arXiv 2305.17822) : un zéro de module O(log Δ/Δ). Un ensemble indépendant d'hypergraphe correspond à une CNF monotone, donc c'est le cas le plus proche de ton idée, mais en variable d'**activité**, pas en z.
- **Liu, Wang, Yin, Yu, STOC 2025** (arXiv 2411.06857) [lu : résumé par la recherche]. Une « extension complexe des chaînes de Markov » donne une zone sans zéros pour le polynôme d'indépendance d'hypergraphe.
- **Liu–Yu (arXiv 2601.13796, janvier 2026)** [lu : résumé et début du texte HTML]. Ils obtiennent une bande de Lee–Yang sans zéros autour de [0,1] pour les q-colorations de k-hypergraphes, si k ≥ 50 et q ≥ 700 Δ^{5/(k−10)}. La variable est un champ externe sur une couleur, pas la température. Pour k-CNF, ils n'obtiennent l'absence de zéros que pour une grande sous-instance (projection).
- **Comptage approché de k-CNF dans le régime du lemme local** (algorithmes sans zéros, sauf mention contraire) :
  - Moitra (STOC 2017 ; JACM 66(2), 2019), déterministe, par programmation linéaire : k ≳ 60 log d + 60 log k + 300.
  - Feng–Guo–Yin–Zhang (STOC 2020 ; JACM 68(6), 2021) : k ≥ 20 log k + 20 log d + 60.
  - Jain–Pham–Vuong (FOCS 2021, arXiv 2011.12196) : d ≲ 2^{k/7} en sampling ; un autre texte du même groupe donne 2^{k/5.741}.
  - He–Wang–Yin (SODA 2023, arXiv 2212.14847), déterministe sans programmation linéaire : terme clé Δ^5, contre Δ^5.714 auparavant pour k-CNF.
  - Wang–Yin (arXiv 2307.14872) : pD^{2+o(1)} ≲ 1 pour les grands domaines.
  - **H. Liu, Wang, Yin, Y. Zhang, Zhou, « A counting Lovász Local Lemma »** (arXiv 2608.08616, août 2026) [lu : résumé] : comptage approché déterministe pour des paramètres locaux fixés, sous 4e·p·(D+1)² ≤ 1. Les auteurs le disent **optimal à constante près sous NP ≠ RP**. Le résumé ne parle ni de zéros ni de Barvinok.
  - Achlioptas (arXiv 2609.18712, septembre 2026) [lu : résumé] l'utilise comme sous-programme d'échantillonnage.
  - Mann–Waite (arXiv 2512.10134) [lu : résumé] obtiennent le comptage CNF par développement en amas ; le régime n'est pas indiqué dans le résumé.
- **Instances aléatoires.**
  - Galanis–Goldberg–Guo–Yang (ICALP 2020 ; SICOMP 2021, DOI 10.1137/20M1351527) [résumé seulement] : la méthode de Moitra pour k-SAT aléatoire à densité α ≲ 2^{k/300}.
  - Montanari–Shah (cs/0607073) [résumé seulement] : approximation déterministe du log du nombre d'affectations « bonnes » à température finie, par décroissance des corrélations, sans zéros.
- **Analogue le plus proche en variable de température** : Bencs, Huang, Lee, Liu, Regts (arXiv 2507.15616, 2025) [lu : résumé]. Algorithmes déterministes quasi polynomiaux par localisation des zéros pour les verres de spin en champ moyen, dans tout le régime réplica-symétrique pour SK. Rien d'équivalent trouvé pour k-SAT.

## Q2. Où sont les zéros ?

- Aucun article trouvé sur les zéros de Fisher de Z_F(z) pour k-SAT ou MAX-SAT, aléatoire ou structuré (requêtes ci-dessous).
- **Ce qui est forcé** (déductions élémentaires, non publiées à ma connaissance) :
  - Z_F(0) = #SAT, donc **une F insatisfaisable a un zéro en 0**, de multiplicité égale au minimum de clauses violées. Aucune région sans zéros ne contient 0 pour ces formules.
  - Les coefficients de Z_F sont positifs, donc pas de zéro sur ]0,∞[. En revanche, rien n'interdit des zéros à distance arbitrairement petite de l'axe.
- **Difficulté près des zéros, cas des graphes** :
  - Bezáková–Galanis–Goldberg–Štefankovič (STOC 2018, arXiv 1711.00282) [lu : résumé par la recherche] : approcher le polynôme d'indépendance est #P-difficile pour λ complexe hors de la cardioïde Λ_Δ (et hors de R≥0). Pour λ < −λ*, même décider du signe de Z_G(λ) est #P-difficile.
  - Liu–Sinclair–Srivastava (ITCS 2019, arXiv 1807.06577) [lu : résumé par la recherche] : pas de zéro de Fisher d'Ising sans champ dans un voisinage complexe de toute la région de décroissance des corrélations. Une publication JMP (DOI 10.1063/1.5082552) est probable mais non vérifiée.
  - Regts (PTRF 186 (2023) 621–641, arXiv 2111.04809) [lu : résumé par la recherche] : absence de zéros ⇒ mélange spatial fort, pour le modèle hard-core. La réciproque échoue : il faut un mélange « très fort » (Peters–Reppekus–Regts, arXiv 2603.17858, 2026).
- **Conséquence que je tire (pas un théorème publié)** : pour les CNF monotones avec d ≥ 5·2^{k/2}, le comptage approché à z = 0 est NP-difficile (voir Q4). Donc, sauf effondrement de classes, il n'existe pas de bande uniforme d'épaisseur constante autour de [0,1] pour toute cette famille. Les zéros doivent s'approcher de [0,1] pour certaines instances. Je n'ai trouvé aucune borne quantitative publiée (exponentielle ou polynomiale) sur cette distance.

## Q3. Exact contre approché, décision

- **Ton argument** : F satisfaisable ⇒ Z_F(z) ≥ 1 ; sinon Z_F(z) ≤ 2^n z ; donc un facteur 2 en z = 2^{−n−1} décide SAT. Il est correct.
  - Je ne l'ai trouvé énoncé nulle part sous cette forme. Il relève du folklore « basse température = optimisation » ; Barvinok exploite le même principe pour approcher max f.
  - Barvinok–Regts écrivent explicitement que la NP-difficulté de la décision interdit tout espoir de calcul exact.
- **Coût par la méthode de Barvinok** [résumé seulement, d'après une synthèse citant le lemme 2.2.3 du livre] :
  - zéro-libre dans un disque de rayon > 1 : O(log(n/ε)) coefficients suffisent ;
  - zéro-libre dans une bande d'épaisseur δ autour de [0,1] : k = O(e^{Θ(1/δ)} log(n/ε)) coefficients.
- **Application à la décision** [mon calcul] :
  - En variable z, le zéro en 0 (cas insatisfaisable) est à distance 2^{−n−1} du point cible. Il faut δ ≲ 2^{−n}, d'où e^{2^n} coefficients : pire que la force brute.
  - En variable logarithmique β = −ln z, le zéro part à l'infini. Mais le segment [0, (n+1)ln 2] est de longueur ~n. Après remise à l'échelle, une bande d'épaisseur absolue δ donne une épaisseur relative δ/n, donc e^{O(n/δ)} coefficients. Pour rester quasi polynomial, il faudrait n/δ = O(log log n), c'est-à-dire une bande d'épaisseur ≳ n/log log n : contredit dès qu'un zéro de Fisher est à distance O(1) de l'axe.
- **Approximation vers exact** [de mémoire] :
  - Stockmeyer (1983) : le comptage approché est dans BPP^NP.
  - Toda (1991) : PH ⊆ P^{#P}.
  - Une réduction générique de l'exact à l'approché effondrerait donc PH. L'intégralité ne sert que si l'erreur relative est < 1/(2·#SAT), soit une précision ε exponentiellement petite, donc log(1/ε) = Θ(n) termes et un coût exponentiel.

## Q4. Résultats qui ferment

- **k-CNF à occurrences bornées (d)** :
  - Bezáková–Galanis–Goldberg–Guo–Štefankovič (ICALP 2016 ; SICOMP, arXiv 1510.09193) [résumé seulement, constante lue chez Moitra] : NP-difficile d'approcher, même à un facteur exponentiel, le nombre d'ensembles indépendants d'hypergraphe (CNF monotone) si d ≥ 5·2^{k/2}.
  - Seuil couramment cité : k ≥ 2 log d + 2 log k est nécessaire sauf si NP = RP [lu : citation dans 2307.14872].
  - Côté algorithmes, la frontière est désormais atteinte à constante près : pD² ≲ 1/(4e) (Liu, Wang, Yin, Zhang, Zhou 2026).
- **Spins sur graphes** [de mémoire, non ouverts dans cette session] :
  - Sly (FOCS 2010) : difficulté juste au-delà du seuil d'unicité pour le hard-core.
  - Sly–Sun (Ann. Probab. 2014) : antiferromagnétiques à deux spins, partout au-delà de l'unicité.
  - Galanis–Štefankovič–Vigoda (CPC 2016) : Ising antiferromagnétique et hard-core.
  - Pour les hypergraphes, la difficulté apparaît même dans le régime d'unicité (BGGGS 2016) [lu : résumé].
- **Ce que ça donne pour ton idée** : au-delà de pD² ≈ 1, aucune bande sans zéros d'épaisseur constante ne peut exister uniformément sur la famille (sauf NP = RP, à vérifier pour la variante quasi polynomiale). En deçà, les algorithmes existent déjà sans passer par les zéros.

## Q5. Questions ouvertes repérées

- Liu–Yu (2026) : obtenir l'absence de zéros pour l'instance k-CNF d'origine, sans projection. Combler l'écart entre q ≳ Δ^{5/(k−2.5)} (méthode par les zéros) et Δ^{(2+o(1))/(k−2)} (Wang–Yin) [lu : texte partiel].
- Barvinok (2019, cité dans 2411.06857) : déduire l'absence de zéros de l'analyse d'une chaîne de Markov à mélange rapide [résumé seulement].
- Bencs et al. (2025) : une zone sans zéros en champ externe, et pas seulement en température, pour les verres de spin [résumé seulement].
- Je n'ai trouvé aucune question ouverte sur les **zéros de Fisher de k-SAT ou MAX-SAT**. Cette direction semble inexplorée, mais Q2 et Q4 bornent ce qu'elle peut donner.

## Non vérifié
- Sly 2010, Sly–Sun 2014, Galanis–Štefankovič–Vigoda 2016, Stockmeyer 1983, Toda 1991, Shearer 1985 : donnés de mémoire, pages non ouvertes.
- La constante 5·2^{k/2} est lue dans la citation de Moitra, pas dans l'article source.
- Le lemme 2.2.3 du livre de Barvinok (dépendance e^{Θ(1/δ)}) est connu par une synthèse secondaire, non par le livre.
- Les venues : FOCS 2021 pour Jain–Pham–Vuong, publication JMP pour Liu–Sinclair–Srivastava.
- Le texte intégral de 2608.08616 (énoncé exact de la difficulté) n'a pas été lu.
- Les calculs de coût en Q3 et la déduction de Q2 sont de moi, pas publiés.

## Références
- Barvinok A., 2016 (paru en 2017), *Combinatorics and Complexity of Partition Functions*, Algorithms and Combinatorics 30, Springer. DOI 10.1007/978-3-319-51829-9 ; ISBN 978-3-319-51828-2. Payant. [résumé seulement]
- Barvinok A., 2017, « Computing the partition function of a polynomial on the Boolean cube », dans *A Journey Through Discrete Mathematics*, Springer. arXiv 1503.07463 ; DOI 10.1007/978-3-319-44479-6_7. Gratuit sur arXiv. [lu : résumé]
- Barvinok A., Regts G., 2019, « Weighted counting of solutions to sparse systems of equations », CPC 28, 696–719. arXiv 1706.05423. Gratuit sur arXiv. [lu : résumé par la recherche]
- Patel V., Regts G., 2017, SICOMP 46(6), 1893–1919. DOI 10.1137/16M1101003 ; arXiv 1607.01167. Gratuit sur arXiv. [résumé seulement]
- Galvin D., McKinley G., Perkins W., Sarantis M., Tetali P., 2024, « On the zeroes of hypergraph independence polynomials », CPC 33, 65–84. DOI 10.1017/S0963548323000330 ; arXiv 2211.00464. Gratuit. [lu : résumé par la recherche]
- Zhang S., 2023, « Hypergraph independence polynomials with a zero close to the origin », CPC. arXiv 2305.17822. Gratuit. [résumé seulement]
- Liu J., Wang C., Yin Y., Yu Y., 2025, « Phase transitions via complex extensions of Markov chains », STOC 2025. arXiv 2411.06857. Gratuit. [lu : résumé par la recherche]
- Liu J., Yu Y., 2026, « Zero-free regions and concentration inequalities for hypergraph colorings in the local lemma regime ». arXiv 2601.13796. Gratuit. [lu : résumé et texte partiel]
- Moitra A., 2019, « Approximate counting, the Lovász local lemma, and inference in graphical models », JACM 66(2) ; STOC 2017. DOI 10.1145/3268930 ; arXiv 1610.04317. Gratuit sur arXiv. [résumé seulement]
- Feng W., Guo H., Yin Y., Zhang C., 2021, « Fast sampling and counting k-SAT solutions in the local lemma regime », JACM 68(6) ; STOC 2020. DOI 10.1145/3469832 ; arXiv 1911.01319. Gratuit sur arXiv. [résumé seulement]
- Jain V., Pham H. T., Vuong T. D., 2021, « Towards the sampling Lovász local lemma », FOCS 2021, 173–183. arXiv 2011.12196. Gratuit. [résumé seulement]
- He K., Wang C., Yin Y., 2023, « Deterministic counting Lovász local lemma beyond linear programming », SODA 2023, 3388–3425. arXiv 2212.14847. Gratuit. [résumé seulement]
- Wang C., Yin Y., 2023/2024, « A sampling Lovász local lemma for large domain sizes ». arXiv 2307.14872. Gratuit. [lu : résumé]
- Liu H., Wang C., Yin Y., Zhang Y., Zhou C., 2026, « A counting Lovász Local Lemma ». arXiv 2608.08616. Gratuit. [lu : résumé]
- Achlioptas D., 2026, « A sampling Lovász Local Lemma ». arXiv 2609.18712. Gratuit. [lu : résumé]
- Mann R. L., Waite G., 2025, « Approximate counting in local lemma regimes ». arXiv 2512.10134. Gratuit. [lu : résumé]
- Bezáková I., Galanis A., Goldberg L. A., Guo H., Štefankovič D., 2016/2019, « Approximation via correlation decay when strong spatial mixing fails », ICALP 2016 ; SICOMP. arXiv 1510.09193. Gratuit sur arXiv. [lu : résumé]
- Bezáková I., Galanis A., Goldberg L. A., Štefankovič D., 2018, « Inapproximability of the independent set polynomial in the complex plane », STOC 2018 ; SICOMP. arXiv 1711.00282. Gratuit sur arXiv. [lu : résumé par la recherche]
- Liu J., Sinclair A., Srivastava P., 2019, « Fisher zeros and correlation decay in the Ising model », ITCS 2019, LIPIcs 55:1–55:8. DOI 10.4230/LIPIcs.ITCS.2019.55 ; arXiv 1807.06577. Gratuit. [lu : résumé par la recherche]
- Regts G., 2023, « Absence of zeros implies strong spatial mixing », PTRF 186, 621–641. DOI 10.1007/s00440-023-01190-z ; arXiv 2111.04809. Gratuit sur arXiv. [lu : résumé par la recherche]
- Yao P., Yin Y., Zhang X., 2022, « Polynomial-time approximation of zero-free partition functions ». arXiv 2201.12772. Gratuit. [lu : résumé]
- Bencs F., Huang B., Lee D. Z., Liu K., Regts G., 2025, « On zeros and algorithms for disordered systems: mean-field spin glasses ». arXiv 2507.15616. Gratuit. [lu : résumé]
- Galanis A., Goldberg L. A., Guo H., Yang K., 2021, « Counting solutions to random CNF formulas », SICOMP ; ICALP 2020. DOI 10.1137/20M1351527 ; arXiv 1911.07020. Gratuit sur arXiv. [résumé seulement]
- Montanari A., Shah D., 2007, « Counting good truth assignments of random k-SAT formulae ». arXiv cs/0607073. Gratuit. [résumé seulement]
- De mémoire, non ouverts : Sly 2010 (FOCS) ; Sly–Sun 2014 (Ann. Probab. 42) ; Galanis–Štefankovič–Vigoda 2016 (CPC 25) ; Stockmeyer 1983 (STOC) ; Toda 1991 (SICOMP 20) ; Shearer 1985 (Combinatorica 5).

**Requêtes sans résultat direct** : zéros de Fisher de k-SAT aléatoire ou de MAX-SAT ; zone sans zéros de k-CNF en variable de température ; argument de décision par Z_F(2^{−n−1}).

## Compteurs
- Recherches lancées : 24.
- Pages ouvertes (WebFetch) : 10, dont 9 résumés arXiv et 1 texte HTML partiel.
- Aucun PDF ouvert, aucun fichier local lu, aucun code exécuté.
