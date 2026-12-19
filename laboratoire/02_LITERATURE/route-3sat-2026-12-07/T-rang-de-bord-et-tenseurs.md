# Route 3-SAT · Dossier T · Antériorité de la piste « dégénérescences de tenseurs et rang de bord »

Statut — Dossier de bibliothécaire rendu le 7 décembre 2026 au lead de la route « Accélérer 3-SAT », pour la [fiche de cadrage](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md). Agent Claude Opus, contexte neuf, web seul, aucun fichier du projet. Rapport reproduit tel que rendu ; les passages marqués « de mémoire » ou « déduction » ne sont pas vérifiés. Rien ici n’a le statut d’un résultat de cycle.  
Coût mesuré — 129 403 tokens, 49 appels d’outils, 5 min 49 s.

---

# Contrôle d'antériorité : les déformations des contractions d'OpenAI et d'Anthropic lues comme des dégénérescences

## Verdict
1. **La lecture « dégénérescence » n'est pas publiée telle quelle.** Aucun texte ouvert ne lit la déformation de Cauchy et la récupération de Hermite d'OpenAI, ni le SWAP = I − 2·singulet d'Anthropic, comme une dégénérescence au sens de Bini ou comme une dimension de lien de bord. En revanche, **Majdoddin (arXiv:2610.41622, 30 oct. 2026) occupe déjà une grande partie du terrain.** Il range le rang de bord et le rang asymptotique parmi les « méthodes de rang un », pose un plancher d'aplatissement et prouve des limites pour une classe « rewrite-and-merge » qui contient la récursion d'Anthropic. Ses outils sont les fonctionnelles quantiques et un exposant au moins (log₂K)⁻³ par bit d'arête. [lu, résumé et sections 1 à 3]
2. **Théorèmes qui s'appliquent tels quels :**
   - le passage de la dégénérescence au calcul exact par interpolation (Bini 1980, BCS ch. 15) ;
   - les rangs d'aplatissement comme minorants semi-continus du rang de bord et du rang asymptotique ;
   - le modèle de calcul par réseau de tenseurs d'Austrin, Kaski et Kubjas, qui couvre les algorithmes de bas rang de bord et donne des planchers inconditionnels (permanent : Ω(2^{0,918n})) ;
   - les fonctionnelles quantiques et les théorèmes d'accélération par rang asymptotique d'Alman et Li (CCC 2026).
3. **Ce qui reste ouvert :**
   - un plancher pour toute la voie par contraction déformée, pas seulement pour la classe de Majdoddin (les configurations qui touchent trois groupes ou plus restent « la porte ouverte ») ;
   - un éventuel gain de bord sur la largeur.
   
   **Fait nouveau qui change le cadre.** OpenAI annonce ω = 9/4 sur tout corps (24 nov. 2026, non relu par des pairs). Si c'est juste, la conjecture du rang asymptotique de Strassen est fausse. C'est ma déduction : aucune source ouverte ne la formule.

## 1. Rang asymptotique et algorithmes exponentiels
- **Björklund et Kaski** [lu, notice arXiv], « The Asymptotic Rank Conjecture and the Set Cover Conjecture are not Both True », arXiv:2310.11926, 18 oct. 2023.
  - Énoncé : si la conjecture du rang asymptotique est vraie, la conjecture de la couverture d'ensembles est fausse.
  - Conjecture de la couverture d'ensembles : pour tout ε > 0, il existe k tel que k-Set Cover ne se résout pas en O((2−ε)^n |F| poly(n)).
  - La page abs ne précise pas le corps. Venue STOC 2024 : [de mémoire], non vérifiée.
- **Pratt** [lu].
  - **Correction du titre** : « A stronger connection between the asymptotic rank conjecture and the **set cover** conjecture », et non « … and matrix multiplication ». arXiv:2311.02774, 5 nov. 2023.
  - DOI STOC 2024 : 10.1145/3618260.3649620. Je l'ai vu dans une notice OpenAlex citée par la recherche, sans ouvrir la notice [résumé seulement].
  - Énoncé : sous la conjecture du rang asymptotique, pour tout ε > 0, Set Cover à ensembles de taille bornée sur un univers de taille n se résout en temps (3/2^{2/3} + ε)^n, par un algorithme randomisé.
  - Réciproque : si la conjecture de la couverture d'ensembles tient, une famille explicite T_n a un rang asymptotique supérieur à N^{1,08}.
- **Björklund, Curticapean, Husfeldt, Kaski, Pratt** [résumé seulement, extraits de recherche], « Fast Deterministic Chromatic Number under the Asymptotic Rank Conjecture », arXiv:2404.04987. Premier titre : « Chromatic number in 1.9999^n time? ». Acceptation à SODA 2025 selon les extraits.
  - Énoncé : sous la conjecture du rang asymptotique en caractéristique 0, un algorithme déterministe calcule le nombre chromatique en O(1,99982^n).
  - Contraposée : si le nombre chromatique exige un temps proche de 2^n, on obtient des tenseurs explicites de rang superlinéaire.
- **Kaski et Michałek** [résumé seulement], « A Universal Sequence of Tensors for the Asymptotic Rank Conjecture », arXiv:2404.06427, ITCS 2025, LIPIcs vol. 325, art. 64, DOI 10.4230/LIPIcs.ITCS.2025.64.
  - Ils construisent une suite explicite U_d de tenseurs 0-1 telle que σ(U_d) = σ(d), où σ(d) est le pire exposant au format d×d×d.
  - σ(T_d) = 1 si et seulement si la conjecture du rang asymptotique tient pour d.
  - La limite de σ(d) existe.
- **2025–2026, rang asymptotique et k-SAT ou #SAT.** Aucun lien direct trouvé avant octobre 2026. Les travaux voisins :
  - **Alman et Li**, « Asymptotic Rank Speedup Theorems, Revisited », arXiv:2605.21738, CCC 2026 [lu, notice]. On extrait des termes supplémentaires d'une borne de rang de bord pour améliorer le rang asymptotique. Le rang asymptotique de cw_2 est inférieur à 3,931, contre un rang de bord de 4. Ils introduisent un « calcul de Strassen » qui transforme des données de dégénérescence en bornes. Ni SAT ni le comptage ne sont mentionnés.
  - **Alman, Li, Pratt**, « The edge of the asymptotic spectrum of tensors », arXiv:2604.01386, FOCS 2026 [lu, notice].
  - **Chen, Mao, Zhang**, arXiv:2612.05587, 3 déc. 2026 [lu, notice]. Ils réfutent la conjecture de la couverture d'ensembles **sans rang asymptotique** : sparsification de décision, combinée à un algorithme sous-exponentiel pour le 3-SAT creux. L'implication de Björklund et Kaski devient donc sans objet.

## 2. De la dégénérescence au calcul exact ; dimension de lien de bord
- **Lemme d'interpolation.**
  - Énoncé [de mémoire, BCS ch. 15] : si t ⊴_q ⟨r⟩, c'est-à-dire t(ε) = ε^q·t + O(ε^{q+1}) avec un rang en ε au plus r, alors R(t) ≤ C(q+2, 2)·r.
  - Une version par interpolation donne R(t) ≤ (q+1)²·r [résumé seulement, survol « Tensor Rank and Complexity », arXiv:2004.01492].
  - Pour les puissances [résumé seulement, arXiv:2611.34814] : la k-ième puissance est un polynôme en t de degré au plus kD. On interpole en kD+1 points, d'où rang M_{n^k} ≤ (kD+1)·r^k. Le surcoût est donc polynomial dans l'ordre d'erreur, et c'est le mécanisme qu'on cherche à rapprocher de « T ≠ 0 puis T = 0 ».
  - Bini, « Relations between exact and approximate bilinear algorithms. Applications », Calcolo 17(1), 1980, p. 87-97, DOI 10.1007/BF02575865 [résumé seulement, notice]. Énoncé exact non lu.
  - Bini, Capovani, Lotti, Romani 1979 (Inform. Process. Lett.) : [de mémoire], non ouvert.
- **Christandl, Lucia, Vrana, Werner** [lu, notice], SciPost Phys. 9, 042 (2020), DOI 10.21468/SciPostPhys.9.3.042, arXiv:1809.08185.
  - Ils introduisent les dégénérescences pour obtenir des représentations de dimension de lien effective plus petite. La dimension de lien de bord est le plus petit D tel que l'état soit dans l'adhérence des états de dimension D. L'ensemble n'est pas fermé dès que le graphe a un cycle.
  - Exemple d'écart [résumé seulement, extraits] : l'état W invariant par translation a une dimension de lien de bord 2, quelle que soit la taille. Une représentation exacte invariante par translation exige une dimension croissante, par l'inégalité de Wielandt quantique.
  - État RVB sur le kagome : PEPS de dimensions (2, 2, 3) contre 3.
  - Je n'ai trouvé aucun « gain maximal connu » énoncé.
- **Christandl, Gesmundo, Stilck França, Werner**, « Optimization at the boundary of the tensor network variety », Phys. Rev. B 103, 195139 (2021), arXiv:2006.16963 [résumé seulement]. C'est une classe d'ansatz variationnelle au bord, avec des tests numériques. Pas de théorème d'écart.

## 3. Contraction de réseaux pour #SAT
- **Markov et Shi** [résumé seulement]. Le coût de contraction est T^{O(1)}·exp(O(tw)), où tw est la largeur d'arbre du graphe de lignes. SICOMP 38(3), 2008, p. 963-981 [de mémoire], arXiv:quant-ph/0511069.
- **O'Gorman**, « Parameterization of tensor network contraction », TQC 2019, LIPIcs 135, 10:1-10:19 [résumé seulement] : arbres de contraction.
- **Biamonte, Morton, Turner**, J. Stat. Phys. 160(5), 2015, p. 1389-1404, DOI 10.1007/s10955-015-1276-z [résumé seulement] : #SAT équivaut à une contraction ; le cas facile est celui d'un nombre borné de tenseurs COPY.
- **Dudek, Dueñas-Osorio, Vardi**, arXiv:1908.04381, titre complet « … through Graph Decompositions » [résumé seulement] : ordre de contraction équivalent à une décomposition en carving ; outil TensorOrder.
- **Kourtis, Chamon, Mucciolo, Ruckenstein**, « Fast counting with tensor networks », SciPost Phys. 7, 060 (2019) [résumé seulement] : temps sous-exponentiel pour #CSP sur des graphes à séparateurs sous-linéaires.
- **Antériorité clé, Austrin, Kaski, Kubjas**, « Tensor network complexity of multilinear maps », arXiv:1712.09630 [lu, notice]. ITCS 2019 [de mémoire].
  - Les réseaux de tenseurs **capturent les algorithmes de bas rang de bord**.
  - Ils les battent parfois : le comptage des 3t-cliques reste rapide alors que le tenseur a un rang de bord n^{3t}.
  - Planchers inconditionnels dans ce modèle : Ω(n^{bw(P)}) pour les homomorphismes, Ω(2^{0,918n}) pour le permanent.
- **Conclusion sur la question 3.** Avant octobre 2026, aucun gain par déformation ou par rang de bord sur la contraction d'un problème de comptage NP-difficile n'a été trouvé. Le rang de bord n'intervient qu'à travers ω, via l'algorithme de Nešetřil et Poljak.

## 4. Antériorité directe, fin 2026
- **Dias et Lima**, arXiv:2611.00517, 31 oct. 2026 [lu, notice]. Ils prouvent des limites de coût pour le schéma d'interpolation par produit de clauses (de l'ordre de 2^{Ω(√tw)}). Ils ne parlent ni de rang de bord, ni de dégénérescence, ni de conjecture du rang asymptotique.
- **Majdoddin**, arXiv:2610.41622 [lu, sections 1 à 3 ; le reste et la section 5 des problèmes ouverts n'ont pas été lus].
  - Définition 2.2 : les algorithmes par rang de bord ou par rang asymptotique sont des « méthodes de rang un », et leur coût est au moins le rang de bord, ou le rang asymptotique, du tenseur décomposé.
  - Proposition 2.4(b) : plancher d'aplatissement ⌊K²/4⌋/C(K,2) par bit d'arête, qui tend vers 1/2. Il vaut pour le rang, le rang de bord et le rang asymptotique.
  - Pour K = 3, le tenseur cible est celui de la multiplication matricielle, et l'exposant vaut ω/3. Atteindre le plancher revient à ω = 2.
  - Algorithmes en grille : exposant au moins 1/log₂K, donc aucun gain pour le 3-SAT général sous environ 2^6000 variables.
  - Deux fusions homogènes équilibrées : exposant au moins (log₂K)⁻³, ce qui exclut 2^{n^{1−c}}. La preuve passe par les fonctionnelles quantiques de Christandl, Vrana et Zuiddam.
  - Les « Signed Network Sums » battent toute méthode de rang un et tout arbre de contraction sur K₄ : N^{23/6} si ω = 2, contre N⁴.
  - Les termes « dégénérescence », « Bini » et « conjecture du rang asymptotique » n'apparaissent pas.
- **Vandenbroek** (alphaXiv, 1er nov. 2026, sans identifiant arXiv) [lu, notice] : constantes explicites, exposant (C+1+o(1))M/√(log²M). Pas de rang de bord.
- **Strassle et Subercaseaux**, arXiv:2611.11832 [lu, notice] : NTIME[t] ⊆ DTIME[2^{O(t log log t/√log t)}]. Rien sur le mécanisme.
- **Zhou**, arXiv:2611.38525 [lu, notice] : géométrie spectrale asymptotique, qui « retrouve » VP ≠ VNP et la réfutation de l'ETH. Ne cite pas les algorithmes et ne parle pas de bord.
- **Fortnow**, 28 oct. 2026, « The Exponential Time Refutation » [lu] : rien sur le mécanisme. Il cite O'Donnell et Kintali.
- **ethdiscussion.blog** [lu] : cinq billets, rien sur le rang ou le bord. O'Donnell y réécrit la preuve comme un calcul de permanent creux, en 2^{O(n(log log n)²/√log n)} [résumé seulement, sa note est un PDF non ouvert]. Je n'ai trouvé aucun exposé intitulé « Some ETH is False » : c'est le nom du fichier `some_eth_false_exposition`.
- **Statut de la conjecture du rang asymptotique.**
  - OpenAI, « The matrix multiplication exponent is nine fourths », 24-25 nov. 2026 [lu, notice alphaXiv]. Annonce : ω = 9/4 sur tout corps, et au moins ⌈n^{9/4}/2⌉ multiplications ou divisions non scalaires dans les circuits arithmétiques formels. Le Lean ne couvre que les circuits sans division. Pas de relecture indépendante de la borne inférieure. Shpilka (ECCC TR26-281) et Doğan, Lysikov, Sakabe, Walter (arXiv:2611.09716) n'exposent que la borne supérieure.
  - Ma déduction [non publiée] : la conjecture du rang asymptotique entraîne ω = 2. Donc, si 9/4 tient, **la conjecture est fausse**, et la voie de Björklund et Kaski devient vide.
  - Toujours ma déduction : pour K = 3, l'exposant de Majdoddin vaudrait ω/3 = 3/4, au-dessus du plancher d'aplatissement.

## 5. Bornes inférieures et barrières
- **Meilleures bornes de rang de bord explicites.**
  - Landsberg et Michałek, « Towards finding hay in a haystack », Theory of Computing 21, art. 13 (2025), arXiv:1912.11927 [résumé seulement] : au moins 2,02m dans C^m⊗C^m⊗C^m, par la méthode de substitution de bord.
  - Buczyńska et Buczyński, « Apolarity, border rank and multigraded Hilbert scheme », Duke Math. J. 170(16), 2021, p. 3659-3702, DOI 10.1215/00127094-2021-0048 [lu, notice] : apolarité de bord.
- **Barrières.**
  - Efremenko, Garg, Oliveira, Wigderson, ITCS 2018, DOI 10.4230/LIPIcs.ITCS.2018.1, arXiv:1710.09502 [résumé seulement] : les méthodes de rang (aplatissements) ne dépassent pas O_d(n^{⌊d/2⌋}) pour le rang d'un tenseur d'ordre d, ni au-delà de 8n en ordre 3.
  - Garg, Makam, Oliveira, Wigderson, arXiv:1904.04299 [résumé seulement] : barrières au relèvement des petits degrés vers les grands, en caractéristique 0. Venue FOCS 2019 ou ICALP 2019 selon les sources : incertaine.
- **Analyse (la mienne, non publiée).** Pour le réseau d'une formule, le tenseur est d'ordre n et de côté 2. La barrière plafonne alors les planchers par aplatissement vers 2^{n/2}, ce qui est bien au-dessus de la cible 2^{Θ(n/√log n)}. La barrière ne bloque donc pas l'ordre de grandeur. Le vrai obstacle est ailleurs : la sortie est un scalaire, donc tout plancher doit porter sur le modèle de calcul (dimensions de lien, classe de fusions), comme chez Austrin, Kaski, Kubjas ou chez Majdoddin, et non sur le rang d'un tenseur fixé. Pour le rang asymptotique, les fonctionnelles quantiques restent l'outil qui contourne en partie les aplatissements, et c'est celui qu'utilise Majdoddin.

## 6. Verdict en trois lignes
- **Publié ?** Non pour la lecture « dégénérescence de Bini » ou « dimension de lien de bord » de ces déformations. Oui en partie pour le cadre « rang, rang de bord, rang asymptotique, plancher d'aplatissement, fonctionnelles quantiques, limites », sur la récursion d'Anthropic (Majdoddin 2610.41622).
- **Théorèmes qui s'appliquent :** interpolation de Bini et BCS, semi-continuité des aplatissements, modèle d'Austrin, Kaski et Kubjas, théorèmes d'accélération d'Alman et Li, fonctionnelles quantiques.
- **Ce qui reste ouvert :** les fusions à trois groupes ou plus ; un écart de bord pour les réseaux de formules ; un plancher pour la déformation de Cauchy et Hermite d'OpenAI. Le statut de la conjecture du rang asymptotique dépend de la vérification de ω = 9/4.

## Non vérifié
- Énoncé exact de Bini 1980 et de BCS ch. 15 : constantes C(q+2, 2) et (q+1)², données de mémoire et par extrait.
- Venues STOC 2024 de Björklund et Kaski et de Pratt ; SODA 2025 pour l'article sur le nombre chromatique ; ITCS 2019 pour Austrin, Kaski, Kubjas ; volume et pages de SICOMP pour Markov et Shi.
- Exemple de l'état W : vu dans des extraits de recherche seulement.
- Non ouverts (PDF ou introuvables) : la note d'O'Donnell, les diapositives de Sellke, la note de Kintali, les dépôts OpenAI et Anthropic, les 31 commentaires d'ethdiscussion.
- Non lus : les sections 4 et 5 de Majdoddin.
- La réfutation de la conjecture du rang asymptotique par ω = 9/4 est ma déduction, pas une affirmation publiée trouvée.

## Références
| Travail | Publication et identifiants | Accès | Statut de lecture |
|---|---|---|---|
| Björklund, Kaski 2023 | arXiv:2310.11926 | gratuit | lu (notice) |
| Pratt 2023 | arXiv:2311.02774 ; STOC 2024, DOI 10.1145/3618260.3649620 | arXiv gratuit, ACM payant | lu (notice) |
| Björklund, Curticapean, Husfeldt, Kaski, Pratt 2024 | arXiv:2404.04987 | gratuit | résumé seulement |
| Kaski, Michałek 2024 | arXiv:2404.06427 ; ITCS 2025, LIPIcs 325:64 | gratuit | résumé seulement |
| Alman, Li 2026 | arXiv:2605.21738 ; CCC 2026 | gratuit | lu (notice) |
| Alman, Li, Pratt 2026 | arXiv:2604.01386 ; FOCS 2026 | gratuit | lu (notice) |
| Chen, Mao, Zhang 2026 | arXiv:2612.05587 | gratuit | lu (notice) |
| Bini 1980 | Calcolo 17(1):87-97, DOI 10.1007/BF02575865 | payant | résumé seulement |
| Christandl, Lucia, Vrana, Werner 2020 | SciPost Phys. 9, 042, arXiv:1809.08185 | gratuit | lu (notice) |
| Christandl, Gesmundo, Stilck França, Werner 2021 | Phys. Rev. B 103, 195139, arXiv:2006.16963 | arXiv gratuit | résumé seulement |
| Markov, Shi 2008 | SICOMP, arXiv:quant-ph/0511069 | arXiv gratuit | résumé seulement |
| O'Gorman 2019 | TQC 2019, LIPIcs 135:10, DOI 10.4230/LIPIcs.TQC.2019.10 | gratuit | résumé seulement |
| Biamonte, Morton, Turner 2015 | J. Stat. Phys. 160:1389-1404, DOI 10.1007/s10955-015-1276-z, arXiv:1405.7375 | arXiv gratuit | résumé seulement |
| Dudek, Dueñas-Osorio, Vardi 2019 | arXiv:1908.04381 | gratuit | résumé seulement |
| Kourtis et coauteurs 2019 | SciPost Phys. 7, 060, arXiv:1805.00475 | gratuit | résumé seulement |
| Austrin, Kaski, Kubjas 2017 | arXiv:1712.09630 | gratuit | lu (notice) |
| Dias, Lima 2026 | arXiv:2611.00517 | gratuit | lu (notice) |
| Majdoddin 2026 | arXiv:2610.41622 | gratuit | lu (environ la moitié du HTML) |
| Vandenbroek 2026 | alphaXiv 2611.subexponential-sat-tensor-contraction | gratuit | lu (notice) |
| Strassle, Subercaseaux 2026 | arXiv:2611.11832 | gratuit | lu (notice) |
| Zhou 2026 | arXiv:2611.38525 | gratuit | lu (notice) |
| Vrana, Zuiddam 2026 | arXiv:2611.34664 | gratuit | lu (notice) |
| Doğan, Lysikov, Sakabe, Walter 2026 | arXiv:2611.09716 | gratuit | lu (notice) |
| OpenAI 2026, ω = 9/4 | dépôt GitHub openai/math ; alphaXiv | gratuit | lu (notice) |
| Fortnow, billets du 28 oct. et du 29 nov. 2026 | blog.computationalcomplexity.org | gratuit | lus |
| ethdiscussion.blog | billets d'oct. et nov. 2026 | gratuit | lu |
| Landsberg, Michałek | ToC 21:13 (2025), arXiv:1912.11927 | gratuit | résumé seulement |
| Buczyńska, Buczyński 2021 | Duke 170(16), arXiv:1910.01944 | arXiv gratuit | lu (notice) |
| Efremenko, Garg, Oliveira, Wigderson 2018 | ITCS 2018, arXiv:1710.09502 | gratuit | résumé seulement |
| Garg, Makam, Oliveira, Wigderson 2019 | arXiv:1904.04299 | gratuit | résumé seulement |

## Nombre d'appels
22 pages ouvertes, 26 recherches. Je n'ai ouvert aucun fichier local, exécuté aucun code ni téléchargé aucun PDF.
