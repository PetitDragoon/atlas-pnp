# Route 3-SAT · Dossier I · Antériorité de la piste « mesures partagées, minrang et codage d’index »

Statut — Dossier de bibliothécaire rendu le 7 décembre 2026 au lead de la route « Accélérer 3-SAT », pour la [fiche de cadrage](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md). Agent Claude Opus, contexte neuf, web seul, aucun fichier du projet. Rapport reproduit tel que rendu ; les passages marqués « de mémoire » ou « déduction » ne sont pas vérifiés. Rien ici n’a le statut d’un résultat de cycle.  
Coût mesuré — 110 116 tokens, 31 appels d’outils, 4 min 04 s.

---

# Contrôle d'antériorité : rang minimal de I − M, M portée par le motif S_R

## Verdict
1. **Ce qui est publié.** Je n'ai trouvé aucune publication qui relie les « mesures » de l'algorithme d'OpenAI au minrang, au codage d'index ou à la rigidité. La seule borne inférieure publiée sur ces mesures est celle de Dias et Lima : une ligne de mesure, mineurs 2×2. Le cas de plusieurs lignes y est déclaré ouvert [lu].
2. **Ce qui s'applique tel quel.** Le cadre de Bar-Yossef, Birk, Jayram et Kol (minrang = longueur optimale d'un code d'index linéaire scalaire) et les bornes classiques (indépendance, plus grand sous-graphe acyclique, couverture par cliques) s'appliquent sans changement. Il faut seulement retirer les sommets à boucle libre (voir Q1). Le nombre d'indépendance donne aussitôt une borne inférieure isopérimétrique en |B|·exp(−Θ(R²/Q)). Cette déduction est la mienne, et je ne l'ai trouvée nulle part dans ce que j'ai lu.
3. **Ce qui reste ouvert.** La constante dans l'exposant n'est pas connue : de l'ordre de 1/8 pour la construction, de l'ordre de 1 pour la borne d'indépendance quand r = 2. Restent aussi ouverts les sous-ensembles B arbitraires, l'écart entre rang rationnel et rang entier, et le rapport avec les codes vectoriels et non linéaires.

---

## Q1. Minrang et codage d'index

- **Définition** [de mémoire, conforme au résumé lu] :
  - G est un graphe orienté sur [n], sans boucle.
  - Une matrice A sur un corps F *s'ajuste* à G si A_ii ≠ 0 pour tout i, et A_ij = 0 dès que i ≠ j et (i, j) n'est pas un arc.
  - minrk_F(G) est le plus petit rang d'une matrice qui s'ajuste à G.
  - Sur un corps, on peut renormaliser les lignes pour que A_ii = 1, donc A = I − M avec M nulle hors des arcs.
- **Théorème** (Bar-Yossef, Birk, Jayram, Kol, FOCS 2006 ; IEEE Trans. IT 2011) [résumé seulement] : minrk_F(G) est la longueur optimale d'un code d'index linéaire scalaire sur F. Ce minrang est aussi optimal parmi tous les codes pour les graphes acycliques, parfaits, les trous impairs et les anti-trous impairs. En général, la longueur optimale est au moins la taille du plus grand sous-graphe induit acyclique (MAIS).
- **Bornes classiques** [de mémoire] :
  - α(G) ≤ MAIS(G) ≤ minrk(G) ≤ nombre de couverture par cliques du complémentaire. Un ensemble indépendant donne un bloc identité, un ensemble acyclique un bloc triangulaire.
  - Haemers (1979) : la capacité de Shannon est au plus le minrang (version non orientée).
- **Écarts entre types de codes** :
  - Lubetzky et Stav, « Non-linear index coding outperforming the linear optimum », FOCS 2007 ; version longue arXiv:0806.1919 [lu]. Pour tout ε > 0 et n assez grand, il existe un graphe à n sommets où tout code linéaire a une longueur au moins n^{1−ε}, alors qu'un code non linéaire atteint n^ε. La construction étend la variante d'Alon de la construction de Frankl et Wilson.
  - Alon, Hassidim, Lubetzky, Stav, Weinstein, « Broadcasting with side information », FOCS 2008, p. 823–832, DOI 10.1109/FOCS.2008.41 [résumé seulement]. Les grands blocs, donc les codes vectoriels, peuvent battre strictement le codage bit par bit. Le papier montre aussi un phénomène de somme directe.
  - Blasiak, Kleinberg, Lubetzky, « Broadcasting with side information: bounding and approximating the broadcast rate », IEEE Trans. IT 59(9), 2013 [de mémoire, non trouvé par la recherche].

**Traduction pour notre objet** (déduction personnelle, élémentaire, à faire relire) :
- On note (u, w) ∈ S_R pour « dist(a_w, d_u) ≤ R − 1 ».
- La diagonale (u, u) appartient à S_R exactement quand dist(a_u, d_u) ≤ R − 1. Le coefficient diagonal de I − M est alors libre et peut valoir 0, ce qui sort de la définition de Haemers.
- On pose B′ = { u ∈ B : dist(a_u, d_u) ≥ R }. Alors

  **min rang(I − M) = minrk_F(G_R[B′]),**

  où G_R a un arc u → w (w ≠ u) si et seulement si dist(a_w, d_u) ≤ R − 1.
- Preuve :
  - On annule les lignes de u ∉ B′ ; leurs colonnes ne sont plus imposées que par des zéros ou des entrées libres. Cela donne « ≤ ».
  - La restriction à B′×B′ s'ajuste à G_R[B′]. Cela donne « ≥ ».
- Sur Q, l'hypothèse de lecture est donc juste, à cette réduction près. Pour des matrices M **entières**, la renormalisation des lignes n'est plus permise : rang entier et rang rationnel peuvent différer. Je n'ai rien trouvé là-dessus.

## Q2. Minrang de graphes de distance

- Golovnev et Haviv, « The (Generalized) Orthogonality Dimension of (Generalized) Kneser Graphs: Bounds and Applications », arXiv:2002.08580 ; CCC 2021 (LIPIcs.CCC.2021.8) et Theory of Computing 18 (2022) [lu : résumé arXiv ; lieux de publication relevés dans les résultats de recherche].
  - Ils construisent explicitement des graphes sans triangle à n sommets dont le complémentaire a une dimension d'orthogonalité sur F_2 d'au plus n^{1−δ}.
  - Ils répondent à Codenotti, Pudlák et Resta et réfutent leur conjecture des cycles alternés impairs sur tout corps fini.
  - La motivation déclarée est l'approche de la rigidité. Les graphes de Kneser généralisés « à seuil » relèvent bien de la distance d'ensembles, mais l'énoncé quantitatif n'est pas sur la page lue.
- Haviv, « Topological bounds on the dimension of orthogonal representations of graphs », arXiv:1811.11488 [résumé seulement] : la dimension d'orthogonalité réelle du complémentaire du graphe de Kneser K(d, s) vaut d − 2s + 2.
- Haviv, « On minrank and forbidden subgraphs », arXiv:1806.00638 [résumé seulement].
- Golovnev, Regev, Weinstein, « The minrank of random graphs », APPROX/RANDOM 2017 (LIPIcs 46:1–46:13) ; IEEE Trans. IT 64(11):6990–6995, 2018 ; arXiv:1607.04842 [résumé seulement]. Ils donnent des bornes serrées pour G(n, p) orienté dans tous les régimes de p. La borne inférieure égale la borne de couverture par cliques, ce qui règle le codage d'index linéaire pour les graphes aléatoires.
- **Aucun résultat trouvé** sur le minrang d'un graphe « distance de Hamming au plus R » sur [r]^Q, ni sur un motif biparti « horaire a contre horaire d » comme S_R.

## Q3. Rigidité

- Alman et Williams, « Probabilistic rank and matrix rigidity », STOC 2017 ; arXiv:1611.05558 [lu]. Pour la matrice de Walsh–Hadamard H_n de taille 2^n, changer 2^{εn} entrées par ligne suffit à faire tomber le rang à 2^{n(1 − Ω(ε²/log(1/ε)))}, sur tout corps. Le compromis degré contre fraction est donc du même type que exp(−R²/Q).
- Dvir et Edelman, « Matrix rigidity and the Croot–Lev–Pach lemma », Theory of Computing 15(8):1–7, 2019 ; arXiv:1708.01646 [résumé seulement]. Les matrices M(x, y) = f(x + y) sur un corps fini ne sont pas rigides.
- Dvir et Liu, « Fourier and circulant matrices are not rigid », CCC 2019 ; Theory of Computing 16(20):1–48, 2020 ; arXiv:1902.07334 [résumé seulement]. Pour tout groupe abélien G, les matrices M_{xy} = f(x − y) ne sont pas rigides sur C, ni sur F_q quand pgcd(q, |G|) = 1.
- Alman, « Kronecker products, low-depth circuits, and matrix rigidity », STOC 2021 ; arXiv:2102.11992 [lu]. Les matrices V_f[x, y] = f(x ∧ y) et les produits de Kronecker de matrices q×q fixées ne sont pas Valiant-rigides. Il obtient des circuits de profondeur d de taille O(d·N^{1+0,96/d}). Les bornes chiffrées ne figurent pas dans le résumé.
- Kivva, « Improved upper bounds for the rigidity of Kronecker products », MFCS 2021, DOI 10.4230/LIPIcs.MFCS.2021.68 ; arXiv:2103.05631 [résumé seulement]. L'exposant passe d'exponentiel en d à environ d^{3/2}/ε², et à environ d/ε² pour des tailles comparables.
- Alman et Li, « Kronecker powers, orthogonal vectors, and the asymptotic spectrum », FOCS 2025 ; arXiv:2509.14489 [lu]. Circuits de profondeur 2 pour la matrice de disjonction en O(N^{1,2495}), et une borne inférieure conditionnelle à SETH.
- Alman, « Superlogarithmic-rank matrix rigidity for the Walsh–Hadamard transform », arXiv:2608.06592, août 2026 [lu]. Changer au plus 1 % des entrées de la matrice de Walsh–Hadamard de taille N ne fait pas descendre son rang sur F_3 à ⌊log²N/80⌋ ou moins. C'est une borne *inférieure*, mais à rang polylogarithmique : très loin du régime N^{1−c}.
- **Optimalité du compromis** : rien de lu ne prouve que exp(−R²/Q) est optimal, ni ne l'améliore, pour la rigidité de Walsh–Hadamard en général. Pour notre motif, la borne isopérimétrique (Q4) donne l'optimalité à une constante près dans l'exposant (déduction personnelle).
- **Nom du problème** [de mémoire] : « I à rang ρ d'une matrice de support prescrit » est exactement « minrang du graphe des supports ». C'est le point de vue de Codenotti, Pudlák et Resta, « Some structural properties of low-rank matrices related to computational complexity », Theoret. Comput. Sci. 235(1):89–107, 2000 [notice DBLP vue dans les résultats, texte non lu]. Formulation de complétion : « rang minimal d'une matrice partielle ». Pour les motifs de signes, on parle de « minimum rank of a sign pattern ».

## Q4. Outils de borne inférieure

**(a) Smolensky**, STOC 1987, p. 77–82, DOI 10.1145/28395.28404 [référence lue sur des notices]. Énoncé [de mémoire, revérifié par le calcul] : sur un corps de caractéristique ≠ 2, en codage ±1, si un polynôme p de degré d coïncide avec la parité x_1⋯x_Q sur S ⊆ {±1}^Q, alors |S| ≤ Σ_{i ≤ (Q+d)/2} C(Q, i). Le principe de la preuve :
- pour |T| > (Q+d)/2, on a x_T = parité·x_{T^c}, donc x_T = p·x_{T^c} sur S, de degré < (Q+d)/2 ;
- toute fonction sur S est donc de degré au plus (Q+d)/2, et |S| est borné par la dimension de cet espace.

L'énoncé de la demande est correct. Cet outil borne les constructions de la forme f(W) avec f polynôme, pas une matrice M arbitraire.

**(b) Isopérimétrie de Hamming** [de mémoire].
- Harper (1966) : les boules de Hamming minimisent le bord dans {0,1}^Q.
- Pour un produit quelconque (donc [r]^Q uniforme), l'inégalité de Marton (« Bounding d̄-distance by informational divergence », Ann. Probab. 24(2):857–866, 1996 [notice lue, énoncé non lu]) donne

  d(A, D) ≤ √((Q/2)·ln(1/μ(A))) + √((Q/2)·ln(1/μ(D))),

  d'où **μ(A)·μ(D) ≤ exp(−R²/Q)** si d(A, D) ≥ R.
- Pour r = 2, deux boules de rayon (Q − R)/2 centrées en 0 et en 1^Q atteignent ce produit à un facteur polynomial près.

**Application** (déduction personnelle, à faire relire) :
- Si A et D sont deux ensembles de mots à distance au moins R, l'ensemble A×D est indépendant dans G_R, boucles comprises, et inclus dans B′.
- Donc min rang ≥ max |A|·|D|. Pour B = ([2]×[2])^Q, cela donne au moins |B|·exp(−R²/Q)/poly(Q), à comparer à la majoration 2|B|·exp(−R²/(8Q)).
- Par Marton, cet argument d'indépendance ne peut pas dépasser |B|·exp(−R²/Q). Fermer l'écart de constante demande un autre outil (MAIS, Haemers, ou un argument de rang).

## Q5. Antériorité directe

- **Dias et Lima**, arXiv:2611.00517 (31 octobre 2026), avec une version HTML [lu, en entier sauf l'annexe C] :
  - Section 9 : un groupe mesuré de dimension 1 absorbe deux occurrences étrangères (e, v), (e′, v′) avec v ≠ v′ en t seulement si le mineur c_{e,v}(t)·c_{e′,v′}(t) − p_{e,v,v′}(t)·p_{e′,v′,v}(t) s'annule. Ce polynôme vaut 1 en T = 0, donc chaque paire est absorbée en au plus 2R points.
  - Ils déclarent ouvert le passage à des groupes à plusieurs lignes de mesure.
  - L'annexe B porte sur les constantes (K₀ ≈ 16 077, seuil log₂(n + m) > 1,03×10⁹), pas sur le rang.
  - Le papier ne mentionne ni codage d'index, ni minrang, ni Haemers, ni rigidité, ni rang de I − M.
- Strassle et Subercaseaux, arXiv:2611.11832 [lu] : simulation de NTIME[t] en temps déterministe 2^{O(t log log t/√log t)}. Rien sur le rang.
- ethdiscussion.blog [lu] : 5 billets du 26 octobre au 12 novembre 2026, par Paturi et Zane. Rien sur ces sujets.
- Billet de Fortnow du 28 octobre 2026, « The Exponential Time Refutation » [lu] : rien sur mesures, rang ou rigidité. Il cite les exposés plus simples d'O'Donnell et de Kintali. Les 14 commentaires n'étaient pas visibles.
- Kintali, « A simplified proof of ETH is False » [résumé seulement, via des agrégateurs] : présentée comme de l'algèbre linéaire élémentaire et de l'interpolation. Je n'ai pas ouvert le PDF.
- Exposé d'O'Donnell : introuvable.
- arXiv depuis novembre 2026 : une recherche ciblée n'a rien rendu.

## Q6. Verdict (trois lignes)
1. La reformulation en minrang (codage d'index linéaire scalaire sur le graphe G_R restreint à B′) n'est publiée nulle part pour cet objet, à ma connaissance.
2. Le théorème de Bar-Yossef, Birk, Jayram et Kol, la chaîne α ≤ MAIS ≤ minrang ≤ couverture, et l'isopérimétrie de Harper et Marton s'appliquent tels quels. Ensemble, ils encadrent le minrang entre |B|·e^{−R²/Q}/poly et 2|B|·e^{−R²/(8Q)} pour r = 2.
3. Restent ouverts la constante exacte de l'exposant, le cas r > 2 et les B arbitraires, le rang entier, les codes vectoriels et non linéaires, et le cas multi-lignes de Dias et Lima.

## Non vérifié
- La définition exacte et les pages de Bar-Yossef, Birk, Jayram et Kol (IEEE Trans. IT 57(3):1479–1494, 2011, de mémoire).
- Haemers 1979 (IEEE Trans. IT 25:231–232, de mémoire).
- L'article de Blasiak, Kleinberg et Lubetzky.
- Le texte de Codenotti, Pudlák et Resta.
- Les énoncés exacts de Harper et de Marton.
- Les bornes chiffrées d'Alman 2021 et de Kivva.
- Le contenu des PDF de Kintali et d'O'Donnell, et les commentaires du billet de Fortnow.
- Les deux déductions marquées « personnelles » : la réduction à B′ et la borne par A×D.

## Références
| Travail | Publication et identifiants | Accès | Lecture |
|---|---|---|---|
| Bar-Yossef, Birk, Jayram, Kol 2011, « Index coding with side information » | IEEE Trans. IT ; FOCS 2006 | payant (IEEE) ; PDF libre sur la page de Birk | résumé seulement |
| Lubetzky, Stav 2009, « Non-linear index coding outperforming the linear optimum » | FOCS 2007 ; arXiv:0806.1919 | gratuit | lu (résumé) |
| Alon, Hasidim, Lubetzky, Stav, Weinstein 2008, « Broadcasting with side information » | FOCS 2008, p. 823–832, DOI 10.1109/FOCS.2008.41 ; arXiv:0806.3246 | gratuit (arXiv) | résumé seulement |
| Blasiak, Kleinberg, Lubetzky 2013 | IEEE Trans. IT 59(9) | payant | de mémoire |
| Haemers 1979 | IEEE Trans. IT 25 | payant | de mémoire |
| Golovnev, Haviv 2021 | CCC 2021, LIPIcs.CCC.2021.8 ; ToC 18 (2022) ; arXiv:2002.08580 | gratuit | lu (résumé) |
| Haviv 2018, « Topological bounds… » | arXiv:1811.11488 | gratuit | résumé seulement |
| Haviv, « On minrank and forbidden subgraphs » | arXiv:1806.00638 | gratuit | résumé seulement |
| Golovnev, Regev, Weinstein 2018 | IEEE Trans. IT 64(11):6990–6995 ; APPROX/RANDOM 2017 ; arXiv:1607.04842 | gratuit (arXiv) | résumé seulement |
| Codenotti, Pudlák, Resta 2000 | TCS 235(1):89–107 | payant | notice seulement |
| Alman, Williams 2017 | STOC 2017 ; arXiv:1611.05558 | gratuit | lu (résumé) |
| Dvir, Edelman 2019 | ToC 15(8):1–7 ; arXiv:1708.01646 | gratuit | résumé seulement |
| Dvir, Liu 2020 | ToC 16(20):1–48 ; CCC 2019 ; arXiv:1902.07334 | gratuit | résumé seulement |
| Alman 2021 | STOC 2021 ; arXiv:2102.11992 | gratuit | lu (résumé) |
| Kivva 2021 | MFCS 2021, DOI 10.4230/LIPIcs.MFCS.2021.68 ; arXiv:2103.05631 | gratuit | résumé seulement |
| Alman, Li 2025 | FOCS 2025 ; arXiv:2509.14489 | gratuit | lu (résumé) |
| Alman 2026, « Superlogarithmic-rank matrix rigidity for the WHT » | arXiv:2608.06592 | gratuit | lu (résumé) |
| Smolensky 1987 | STOC 1987, p. 77–82, DOI 10.1145/28395.28404 | payant (ACM) | notice seulement ; énoncé de mémoire |
| Harper 1966 | J. Combin. Theory 1 | payant | de mémoire |
| Marton 1996 | Ann. Probab. 24(2):857–866, DOI 10.1214/aop/1039639365 | gratuit (Project Euclid) | notice seulement |
| Dias, Lima 2026 | arXiv:2611.00517 (HTML v1) | gratuit | lu (texte, sauf l'annexe C) |
| Strassle, Subercaseaux 2026 | arXiv:2611.11832 | gratuit | lu (résumé) |
| Fortnow, billet du 28 octobre 2026 | blog.computationalcomplexity.org/2026/10/ | gratuit | lu (billet, sans les commentaires) |
| ethdiscussion.blog (Paturi, Zane) | ethdiscussion.blog | gratuit | lu (page d'accueil) |
| Kintali 2026, « A simplified proof of ETH is False » | shivakintali.github.io/papers/ETH.pdf | gratuit | non ouvert (PDF) |

## Compteurs
- Pages ouvertes : 12. L'une était une erreur d'identifiant : arXiv:1611.04641 n'est pas Alman et Williams.
- Recherches lancées : 15.

