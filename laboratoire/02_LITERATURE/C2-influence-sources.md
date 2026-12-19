<!-- Dossier du bibliothécaire (rôle Research), rendu le 3 décembre 2026, après le cycle 82. Session Claude (Opus 5.5). Pages lues en ligne (résumés arXiv, notices Crossref et éditeur) ; aucun texte intégral lu. Non relu par la direction ni par l'audit. -->

# C2 · Borner l'influence totale des symétries du cas nº 16 : sources dans toutes les branches

## Questions et réponses

**Un théorème connu borne-t-il l'influence totale de toutes les fonctions qui respectent une relation donnée, quel que soit le nombre d'entrées ?** Non, d'après les sources examinées. Les théorèmes trouvés vont dans l'autre sens : une influence totale bornée donne une junte (Friedgut), ou une symétrie entre coordonnées force une grande influence (Bourgain et Kalai). Les résultats de structure sur les ensembles indépendants des puissances tensorielles (Dinur, Friedgut et Regev) donnent une junte approchée, pas une borne de l'influence totale, et seulement pour des graphes, c'est-à-dire des relations binaires.

**Existe-t-il une recette connue pour fabriquer une suite de symétries d'influence non bornée ?** Deux recettes classiques ont été examinées. La composition itérée, qui multiplie les influences, est fermée pour le cas nº 16 : le treillis de Post la ramène aux majorités ou aux parités, toutes deux exclues. Il reste une voie ouverte. Une suite de symétries invariantes par un groupe transitif de leurs coordonnées aurait une influence totale au moins de l'ordre du logarithme de l'arité, par KKL. Elle réfuterait C2.

**Quelle source se rapproche le plus d'une coordonnée influente (H1) ?** Le septième article de la série de Bhangale, Khot et Minzer, écrit avec Liu (Bhangale 2024). Ses hypothèses sont remplies par le cas nº 16 : une loi de support plein sur A n'a aucun plongement abélien, ce que le dossier vérifie. Il donne une corrélation avec une fonction de bas degré, pas encore une coordonnée influente. Il faut aussi que la masse de l'ensemble où la symétrie vaut 0 reste minorée sous des lois biaisées.

## Statut et méthode

- Requêtes web limitées à des termes mathématiques et à des titres d'articles. Les identifiants ont été vérifiés sur la page arXiv, sur la notice Crossref (`api.crossref.org/works/<DOI>`) ou sur la page de l'éditeur. Un identifiant non vérifié n'est pas donné.
- Statut de lecture : **[résumé]** veut dire que seule la page de résumé a été lue ; **[cité]** veut dire que seule la notice bibliographique a été vérifiée, et que l'énoncé rapporté vient du carnet ou du résumé d'un autre travail. Aucun texte intégral n'a été lu pour ce dossier.
- Une page PDF (l'article de Dinur, Friedgut et Regev sur la page de Regev) a été mise en cache automatiquement par l'outil de lecture dans le dossier de session, hors du projet ; elle n'a pas été lue (texte illisible pour l'outil).
- Les constats marqués `[Inférence]` sont du bibliothécaire. Trois d'entre eux ont été contrôlés par deux petits programmes du dossier de travail de la session, hors du dépôt (§3). Aucun n'est audité.

## Ce que le carnet savait déjà

Requêtes lancées le 3 décembre 2026 depuis la racine du projet.

| Requête | Ce qu'elle a rendu |
|---|---|
| `mots_sens.py` « Comment borner l'influence totale de toutes les fonctions booléennes qui respectent une contrainte, quel que soit le nombre d'entrées ? » | La fiche du cycle 82 en tête (mots 1, sens 1), puis l'intervalle collectif par restrictions, le blocage du point d'appui, l'état de l'art des promesses, la masse des sources à contrôles multiples, la fiche de dépôt extérieur `veille-hirahara-2018`, les familles 075 et 357. |
| `mots_sens.py` « Existe-t-il une suite de fonctions équilibrées compatibles avec une relation dont l'influence totale grandit sans limite ? » | La fiche du cycle 82, la fiche de fond 16 (coupures affines), les familles 192, 357, 145, 218, 075, la fiche de fond 50. |
| `mots_sens.py` « Quand une fonction booléenne a-t-elle une coordonnée influente ou ne dépend-elle que de peu de coordonnées ? » | La résolution de la sensibilité par le spectre (Huang), la fiche du cycle 82, les familles 357, 132, 093, 186, 374, 106. |
| `mots_sens.py` « Largeur du seuil et sensibilité moyenne des propriétés croissantes symétriques » | La famille 186 en tête (mots 2, sens 1), puis les familles 127, 072, la fiche du cycle 82, la famille 055. |
| `memoire.py mots --court` « influence totale », « KKL », « junte », « sensibilité », « seuil abrupt », « polymorphisme influence » | « influence totale » : fiche du cycle 82, masse relative et somme signée, familles 127, 357, 186, 192, 223. « KKL » et « junte » : la seule fiche du cycle 82. « sensibilité » : la résolution de Huang, les familles 132, 127, la bibliothèque transversale. « seuil abrupt » : l'état de l'art des promesses. « polymorphisme influence » : fiche du cycle 82, blocage du point d'appui, état de l'art. |
| `grep -rn "Fournit" fiches` filtré sur influence, sensibilité, seuil, dominante, junte, coordonnée | Les lignes utiles : famille 186 (majorant de la largeur du seuil sous symétrie des sommets et croissance), famille 127 (I(sgn p) ≤ 8d√n), fiche du cycle 82 (seuil d'influence sous borne commune), résolution de Huang (degré maximal d'un sous-graphe induit du cube), lemme de forçage du cycle 79 (une ou deux coordonnées imposent la sortie). Aucune ligne « Fournit » ne parle de junte ni de coordonnée dominante. |

Fiches lues en entier : `fiches/2026-12-02-influence-bornee-suffit-pour-le-cas-16.md` (avec ses corrections), `fiches/openai-math-186/README.md`, `fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`, `fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md`. Lues pour leurs questions et réponses et leur résultat principal : familles 127, 192, 357 et 132, la résolution de la sensibilité, le lemme de forçage, l'intervalle collectif.

Ce que le carnet savait :

- Le théorème 9 du cycle 82 : une borne uniforme K de l'influence totale uniforme suffit, et K ≥ 393/128 (famille F_{k,1}). La majorité n'est pas une symétrie aux arités impaires ≥ 9. La loi q* = (1, 1, 3, 0, 2, 2)/9 sur A donne cinq lignes de biais 4/9. L'outil d'invariance de Mossel ne s'applique pas, car la corrélation maximale entre une ligne et les quatre autres vaut 1.
- Famille 186 (OpenAI 2026, deux manuscrits) : pour une propriété d'hypergraphe invariante par permutation des sommets, Var_p(f) ≤ C_r I_p(f)/(ln n)^{r/(r−1)}. C'est une **minoration** de l'influence totale sous symétrie. Elle va dans le sens d'un contre-exemple à C2, pas d'une borne.
- Famille 127 : I(sgn p) ≤ 8d√n. Si toutes les symétries étaient des seuils polynomiaux de degré borné, (H2) suivrait. On ignore si c'est le cas.
- Famille 192 et 132 : séparations entre mesures de complexité, sans borne d'influence utilisable ici.
- Blocage du point d'appui : affectations fixantes minimales 3, 3, 4, 4, 5 aux arités 5 à 9 ; les témoins se comportent comme des votes.

Ce que le carnet ignorait : la littérature sur les ensembles indépendants des puissances tensorielles et sa version pour les hypergraphes, les polymorphismes approchés, les corrélations k-aires parfaites sans plongement abélien, et le lien avec l'agrégation de jugements.

## 1. Le blocage, dans la langue des sources

- **Symétrie.** f : {0,1}ⁿ → {0,1} pliée (f(¬x) = ¬f(x)) et idempotente. Pour toute matrice 5 × n dont chaque colonne est dans A = {00111, 01011, 01100, 01101, 10001, 10010}, les cinq valeurs de f sur les lignes ne sont pas toutes nulles.
- **Ensemble indépendant.** Soit Z = f⁻¹(0). La condition dit que Z ne contient jamais les cinq lignes d'une telle matrice. Z est donc un **ensemble indépendant de la puissance tensorielle n-ième de l'hypergraphe à cinq places de relation A**. C'est le langage de Dinur, Friedgut et Regev (graphes) et de Filmus, Golubev et Lifshitz (hypergraphes). Le pliage impose μ_{1/2}(Z) = 1/2.
- **Version probabiliste.** Pour toute loi q sur A, en tirant les colonnes indépendamment selon q : Pr[les cinq lignes sont dans Z] = 0. Chaque ligne suit une loi produit biaisée μ_{p_i}, où p_i est la fréquence du 1 dans la ligne i sous q. C'est le cadre des « corrélations de fonctions » de Mossel et de Bhangale, Khot et Minzer.
- **Cibles.** C2 : I[f] ≤ K pour toutes les symétries. À défaut, (H1) une coordonnée d'influence au moins δ, (H2) I[f] = o(n), (H3) un nombre borné de coordonnées influentes.

## 2. Sources par branche

### 2.1 Influences sur le cube : KKL, Friedgut, Talagrand, Bourgain et Kalai

**Kahn, Kalai et Linial (1988)**, « The influence of variables on Boolean functions », FOCS 1988, p. 68–80, DOI 10.1109/SFCS.1988.21923 (Crossref). **[cité]** ; énoncé lu par l'audit du cycle 82 dans le livre d'O'Donnell (édition de 2014), p. 267.
- Énoncé : toute fonction booléenne de variance v a une coordonnée d'influence au moins c·v·(log n)/n, c universelle.
- Traduction : s'applique à toute symétrie (loi uniforme, v = 1/4).
- Apport : c'est le maillon du théorème 9. `[Inférence]` Il donne aussi l'outil de contre-exemple du §3.4 : une symétrie dont toutes les coordonnées ont la même influence a I[f] ≥ (c/4)·log n.
- Première implication manquante : aucune ; l'outil est complet, il manque l'hypothèse C2.
- Accès : payant (IEEE) ; énoncé gratuit dans le livre d'O'Donnell.

**Friedgut (1998)**, « Boolean functions with low average sensitivity depend on few coordinates », *Combinatorica* 18(1), p. 27–35, DOI 10.1007/PL00009809 (Crossref). **[cité]**
- Énoncé (d'après le titre et le carnet) : une influence totale au plus K entraîne la proximité d'une junte de taille exp(O(K/ε)).
- Apport : sens réciproque de ce qu'il faut. Sous C2, les symétries sont proches de juntes bornées. `[Inférence]` Une junte approchée donne (H1) : si f est à distance ε d'une junte g équilibrée sur J coordonnées, chaque influence de f diffère de celle de g d'au plus 2ε, et g a une coordonnée d'influence au moins 1/|J|.
- Première implication manquante : établir la proximité d'une junte sans passer par C2 (§2.3).
- Accès : payant (Springer).

**Talagrand (1994)**, « On Russo's approximate zero-one law », *Annals of Probability* 22(3), p. 1576–1587, DOI 10.1214/aop/1176988612 (Crossref). **[cité]**
- Énoncé connu sous son nom (non relu ici) : Σᵢ Infᵢ/log(1/Infᵢ) ≥ c·Var, sous toute loi μ_p.
- Apport : une variante de KKL sous loi biaisée. `[Inférence]` Utile si l'on remplace C2 par sa version sous μ_p, p proche de 4/9 (§3.2), puisque le corollaire 3.8 de Banakh et Michno accepte μ_p.
- Accès : payant (Project Euclid) ; l'énoncé n'a pas été vérifié sur le texte.

**Bourgain et Kalai (1997)**, « Influences of variables and threshold intervals under group symmetries », *GAFA* 7(3), p. 438–461, DOI 10.1007/s000390050015 (Crossref). **[cité]**, et **Kelman, Kindler, Lifshitz, Minzer et Safra (2019)**, « Towards a proof of the Fourier–entropy conjecture? », arXiv 1911.10579 (v2, 7 mai 2020). **[résumé]**
- Énoncé (résumé de Kelman et al.) : KKL et la junte de Friedgut caractérisent les fonctions d'influence totale o(log n). Bourgain et Kalai franchissent cette barrière pour des fonctions invariantes par de grands sous-groupes de S_n ; Kelman et al. améliorent quantitativement leur minoration de l'influence totale des fonctions transitivement symétriques.
- Traduction : une symétrie du cas nº 16 invariante par un groupe transitif de ses coordonnées (par exemple cyclique).
- Apport : **contre-exemple à C2** si de telles symétries existent à une infinité d'arités. Déjà KKL suffit pour un ordre log n (§3.4).
- Première implication manquante : l'existence de symétries cycliques, ou plus généralement transitives, à une infinité d'arités. Aucune source lue ne la traite pour le cas nº 16. Austrin, Håstad et Martinsson signalent des symétries bloc-symétriques (7, 8), dont le groupe n'est pas transitif.
- Accès : Bourgain et Kalai payant ; Kelman et al. gratuit (arXiv).

### 2.2 Seuils abrupts

**Friedgut et Kalai (1996)**, « Every monotone graph property has a sharp threshold », *Proc. AMS* 124(10), p. 2993–3002, DOI 10.1090/S0002-9939-96-03732-X (Crossref). **[cité]** Énoncé connu par la famille 186 : la dérivée de μ_p(f) est l'influence totale biaisée pour une famille croissante (formule de Russo 1981 et Margulis 1974, références non vérifiées ici), et la symétrie force un seuil étroit.
- Traduction : les symétries du cas nº 16 ne sont pas croissantes en général (195 non unates sur 1 046 à l'arité 5). Pour une fonction quelconque, la dérivée de μ_p(f) reste majorée par l'influence totale biaisée, à un facteur p(1−p) près, mais n'est plus égale.
- Apport : `[Inférence]` **une piste pour un contre-exemple, et une condition pour (H1)**. Une symétrie dont μ_p(f) passe brusquement d'une valeur proche de 0 à 1/2 entre p = 4/9 et p = 1/2 a une grande influence biaisée pour un p de cet intervalle. C'est aussi le cas qui échappe à l'argument du §4 (voir la condition (M)). Banakh et Michno (2026, résumé de la v2) nomment la présence de seuils abrupts comme l'un des deux phénomènes qui signalent la dureté ou la facilité.
- Première implication manquante : passer d'une grande influence sous μ_p, p ≠ 1/2, à une grande influence uniforme. Rien de général ne le permet sans monotonie.
- Accès : payant (AMS) ; Banakh et Michno gratuit (arXiv 2604.22742).

**OpenAI (2026)**, familles 186 et 127 du carnet. Voir « Ce que le carnet savait déjà ». La famille 186 minore la variance par l'influence sous symétrie des sommets : sens du contre-exemple. La famille 127 donne (H2) pour des seuils polynomiaux de degré borné, si l'on savait que les symétries en sont.

### 2.3 Puissances tensorielles de graphes et d'hypergraphes, combinatoire extrémale

**Alon, Dinur, Friedgut et Sudakov (2004)**, « Graph products, Fourier analysis and spectral techniques », *GAFA* 14(5), p. 913–940, DOI 10.1007/s00039-004-0478-3 (Crossref). **[cité]**
**Dinur, Friedgut et Regev (2008)**, « Independent sets in graph powers are almost contained in juntas », *GAFA* 18(1), p. 77–97, DOI 10.1007/s00039-008-0651-1 (Crossref). **[cité]** ; énoncé d'après la notice : pour un graphe G connexe non biparti, tout ensemble indépendant de G^n est presque contenu, pour la mesure stationnaire de la marche aléatoire, dans une junte de co-dimension bornée ; un travail antérieur des mêmes auteurs en tirait une coordonnée influente.
**Dinur et Friedgut (2009)**, « Intersecting families are essentially contained in juntas », *Combinatorics, Probability and Computing* 18(1-2), p. 107–122, DOI 10.1017/S0963548308009309 (Crossref). **[cité]**
- Traduction : Z = f⁻¹(0) est un ensemble indépendant de la puissance tensorielle (§1). Mais ces théorèmes portent sur des **graphes**, donc des relations binaires. Ici la relation a cinq places, et aucune de ses projections sur deux lignes n'interdit de paire : les supports des dix paires de lignes de A contiennent au moins trois des quatre mots de {0,1}² (programme du §3). Les familles intersectantes sont le cas « deux lignes disjointes » ; leurs auteurs supposent la monotonie.
- Apport : **(H1) par la junte approchée**, si un analogue existait pour la relation A. Rien pour C2 ni (H2) : une junte approchée ne borne pas l'influence totale (la fonction peut osciller hors de la junte).
- Première implication manquante : un théorème « ensemble indépendant ⇒ presque contenu dans une junte » pour des **hypergraphes** à corrélation parfaite. Non trouvé.
- Accès : payant (Springer, Cambridge) ; version de l'auteur de Dinur, Friedgut et Regev en ligne sur la page de Regev.

**Filmus, Golubev et Lifshitz (2021)**, « High dimensional Hoffman bound and applications in extremal combinatorics », *Algebraic Combinatorics* 4(6), p. 1005–1026, DOI 10.5802/alco.190 ; arXiv 1911.02297. **[résumé]**
- Énoncé (résumé) : ils posent le problème de majorer les ensembles indépendants des puissances tensorielles d'hypergraphes, y ramènent des problèmes de Turán, et généralisent la borne de Hoffman aux hypergraphes ; la borne est exacte dès qu'elle l'est pour l'hypergraphe de départ.
- Traduction : exactement le cadre de Z. `[Inférence]` À n = 1, sous une loi q, les seuls ensembles indépendants de l'hypergraphe A sur {0,1} sont {0} et {1} (A ne contient ni 00000 ni 11111).
- Apport : une **borne de mesure** sur Z, pas une borne d'influence. Le résumé ne mentionne ni stabilité ni junte.
- Première implication manquante : une version « stabilité » de la borne de Hoffman pour hypergraphes, qui concentrerait le spectre des ensembles presque extrémaux sur les bas degrés, comme chez Alon, Dinur, Friedgut et Sudakov. Il faudrait en plus que Z soit presque extrémal sous la loi choisie, ce qui n'a pas été vérifié.
- Accès : gratuit (revue en accès libre, arXiv).

### 2.4 Polymorphismes approchés, agrégation, théorème d'Arrow

**Kalai (2002)**, « A Fourier-theoretic perspective on the Condorcet paradox and Arrow's theorem », *Advances in Applied Mathematics* 29(3), p. 412–426 (DOI vérifié sur Crossref, donné au registre). **[cité]**
**Mossel (2009)**, « A quantitative Arrow theorem », arXiv 0903.2574 (v4, 5 octobre 2009 ; revue non vérifiée). **[résumé]**
**Keller (2010)**, « A tight quantitative version of Arrow's impossibility theorem », arXiv 1003.3956. **[résumé]**
- Énoncé (résumés) : une règle d'agrégation à trois options, indépendante des options non pertinentes, non dégénérée et loin d'une dictature, produit un résultat non transitif avec une probabilité minorée indépendamment du nombre de votants (Mossel) ; la dépendance devient polynomiale, C·ε³ (Keller).
- Traduction : c'est le modèle historique du cas nº 16. Une règle pliée qui préserve une relation (NAE₃ pour Arrow) doit avoir une coordonnée influente. Les preuves passent par la stabilité au bruit à corrélation ρ < 1 ; ici ρ = 1 (fiche du cycle 82).
- Apport : rien directement ; c'est la forme de (H1) qu'on voudrait, dans un cadre où l'invariance s'applique.
- Accès : Kalai payant (Elsevier) ; Mossel et Keller gratuits (arXiv).

**Chase, Filmus, Minzer, Mossel et Saurabh (2021)**, « Approximate polymorphisms », arXiv 2106.00093 (version de conférence STOC 2022 non vérifiée). **[résumé]**
**Alekseev et Filmus (2025)**, « Approximate polymorphisms of predicates », arXiv 2506.12155 (v2, 30 novembre 2025, corrige la preuve du théorème 1.6). **[résumé]**
- Énoncé (résumé d'Alekseev et Filmus) : pour un prédicat P ⊆ {0,1}^m et une loi μ de support plein sur P, des fonctions qui préservent P pour la plupart des entrées sont proches d'un polymorphisme généralisé exact de P.
- Traduction : un seul prédicat, pas une promesse (A, OU₅). Les symétries du cas nº 16 ne préservent pas A ; elles envoient A dans OU₅.
- Apport : rien pour C2. La méthode, qui ramène l'approché à l'exact sous une loi de support plein, est celle qu'il faudrait pour une promesse.
- Première implication manquante : une version pour un couple (A, B) avec A ≠ B.
- Accès : gratuit (arXiv).

**Dokow et Holzman (2010)**, « Aggregation of binary evaluations », *Journal of Economic Theory* 145(2), p. 495–511, DOI 10.1016/j.jet.2007.10.004 (Crossref). **[résumé]** (notice RePEc). **Szegedy et Xu (2015)**, « Impossibility theorems and the universal algebraic toolkit », arXiv 1506.01315. **[résumé]**
- Énoncé (résumés) : Dokow et Holzman caractérisent les ensembles d'évaluations binaires pour lesquels l'analogue du théorème d'Arrow vaut ; Szegedy et Xu relient l'agrégation de jugements à l'algèbre universelle des problèmes de contraintes et classent les domaines sous idempotence et « supportivité ».
- Traduction : agréger des évaluations dans A, c'est appliquer un polymorphisme idempotent de A. Le cas nº 16 relâche la sortie vers OU₅.
- Apport : rien pour C2. Ces travaux classent l'existence de règles non dictatoriales, pas leur influence.
- Accès : Dokow et Holzman payant (version de l'auteur annoncée sur sa page, non ouverte) ; Szegedy et Xu gratuit.

### 2.5 Corrélations k-aires parfaites : la série de Bhangale, Khot et Minzer

**Mossel (2010)**, « Gaussian bounds for noise correlation of functions », *GAFA* 19(6), p. 1713–1756, DOI 10.1007/s00039-010-0047-x (Crossref) ; arXiv math/0703683. **[résumé]** Bornes sur l'espérance de produits de fonctions de faibles influences sur des espaces corrélés, par un principe d'invariance. Le cycle 82 a établi que la condition de corrélation ρ < 1 échoue pour le cas nº 16.

**Bhangale, Khot et Minzer (2022)**, « On approximability of satisfiable k-CSPs: I », ECCC TR22-061 (30 avril 2022) ; version de revue dans *Computational Complexity* (2025) d'après une notice, non vérifiée. **[résumé]** Leur lemme analytique principal généralise le lemme de Mossel (GAFA 2010) à une classe de prédicats à trois places et à complétude parfaite ; ils proposent une généralisation plus large comme hypothèse.

**Bhangale, Khot, Liu et Minzer (2024)**, « On approximability of satisfiable k-CSPs: VII », arXiv 2411.15136. **[résumé]**
- Énoncé (résumé) : soit μ une loi sur Σ₁ × … × Σ_k dont chaque atome a une probabilité au moins α, et qui n'admet **aucun plongement abélien**. Si des fonctions 1-bornées vérifient |E[f₁(x₁)⋯f_k(x_k)]| ≥ ε sous μ^{⊗n}, alors il existe L de degré au plus d, ‖L‖₂ ≤ 1, avec |⟨f₁, L⟩| ≥ δ ; d et δ ne dépendent que de k, α, ε.
- Traduction et hypothèses : voir §4. `[Inférence vérifiée]` Toute loi q de support plein sur A, et chacune de ses marges sur 2 à 5 lignes, est sans plongement abélien (§3.1).
- Apport : une **corrélation de bas degré uniforme**, étape vers (H1), sous la condition (M) du §4.
- Accès : gratuit (arXiv, ECCC).

### 2.6 Algèbre universelle : clones, minions, composition

**Barto, Bulín, Krokhin et Opršal (2021)**, « Algebraic approach to promise constraint satisfaction », *J. ACM* 68(4), DOI 10.1145/3457606 (Crossref). **[cité]** Cadre des minions et des homomorphismes de minions. **Brakensiek, Guruswami, Wrochna et Živný (2020)**, « The power of the combined basic LP and affine relaxation for promise CSPs », *SIAM J. Comput.* 49(6), p. 1232–1248, arXiv 1907.04383. **[cité]**
**Böhler, Creignou, Reith et Vollmer (2003)**, « Playing with Boolean blocks, part I: Post's lattice with applications to complexity theory », *SIGACT News* 34(4), p. 38–52 (référence relevée dans les citations d'autres travaux, DOI non trouvé). **[cité]** Les générateurs des clones voisins du clone des fonctions autoduales qui préservent les constantes ont été lus sur la page « Post's lattice » de Wikipédia (consultée le 3 décembre 2026) : DP = [maj, x+y+z], DM = [maj], AP = [x+y+z].
- Apport : **ferme la voie de contre-exemple par composition** (§3.3).
- Accès : J. ACM payant ; SIAM payant (arXiv gratuit) ; SIGACT News payant.

**Brakensiek, Guruswami et Sandeep (2021)**, « Conditional dichotomy of Boolean ordered promise CSPs », arXiv 2102.11854, *TheoretiCS* 2 (2023). **[cité]** (carnet et Banakh et Michno). Pour des symétries croissantes, la somme des valeurs de Shapley vaut au plus 1 : c'est l'analogue exact de C2 sous la loi de Shapley, et il repose entièrement sur la monotonie.

### 2.7 Sensibilité

**Huang (2019)**, « Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture », arXiv 1907.00847. **[cité]** (fiche du carnet). `[Inférence]` L'influence totale est au plus la sensibilité maximale s(f). Une borne uniforme de s(f) donnerait C2, mais s(f) ≥ √deg f (Huang) et une fonction de degré d dépend d'au plus d·2^{d−1} coordonnées (Nisan et Szegedy 1994, cité par la famille 192) : s(f) borné équivaut à une junte de taille bornée. Les affectations fixantes croissantes du point d'appui (3, 3, 4, 4, 5) l'excluent probablement. **Apport : rien.**

### 2.8 Physique statistique

Aucune source trouvée sur des fonctions contraintes d'influence bornée. Les objets de percolation (croisements) ont une influence totale qui croît avec la taille, et la famille 223 du carnet porte sur les interfaces d'amas, sans contrainte du type « préserver une relation ». **Apport : rien.**

## 3. Constats du bibliothécaire

### 3.1 Aucun plongement abélien `[Inférence vérifiée]`

Un plongement abélien d'une loi de support S ⊆ {0,1}⁵ est une famille d'applications σᵢ : {0,1} → G, non toutes constantes, avec Σᵢ σᵢ(aᵢ) constant sur S. Sur {0,1}, σᵢ(b) = cᵢ + b·gᵢ. Pour S = A : les mots 01100 et 01101 forcent g₅ = 0 ; 00111 et 01011 forcent g₂ = g₃ ; 10001 et 10010 forcent g₄ = g₅ = 0 ; 00111 et 01100 forcent alors g₃ = 2g₃, donc g₃ = g₂ = 0 ; enfin 10001 et 00111 donnent g₁ = 0. Aucun plongement, dans aucun groupe abélien. Un programme le confirme pour les 26 marges sur 2 à 5 lignes, dans ℤ/m pour m ≤ 12. **Mais** le support de q* (sans 01101) admet le plongement 3x₁ + 2x₂ + 2x₃ + x₄ + x₅ = 4 : pour appliquer Bhangale 2024, il faut une loi de support plein, pas q*.

### 3.2 La loi uniforme n'est la marge d'aucune loi utile `[Inférence vérifiée]`

Si q est une loi sur A dont les cinq lignes ont la fréquence 1/2, alors q = (0, 0, 0, 1/2, 0, 1/2) : support {01101, 10010}, deux mots complémentaires. Sous cette loi, les lignes sont x, ¬x, ¬x, x, ¬x, et la contrainte est vide pour une fonction pliée. Calcul à la main à partir des cinq équations de marge, confirmé sur la grille de pas 1/12. Conséquence : **toute loi de support plein sur A donne des lignes biaisées**. La contrainte du cas nº 16 agit sur μ_p(Z) pour p ≠ 1/2, alors que C2 porte sur la loi uniforme. Une variante de C2 sous μ_p, p = 4/9 par exemple, suffirait aussi au théorème 9 (corollaire 3.8 de Banakh et Michno pour p ∈ (λ, 1−λ), et KKL sous loi biaisée, Talagrand 1994). Elle serait peut-être plus naturelle.

### 3.3 La composition ne peut pas produire d'influence non bornée `[Inférence]`

Recette classique : si g est équilibrée, I[f∘(g, …, g)] = I[f]·I[g] (calcul élémentaire). Itérer une g d'influence > 1 fait diverger l'influence, comme pour la majorité récursive. Pour l'appliquer, il faudrait une relation A' avec A ⊆ A' ⊆ OU₅ et un polymorphisme g de A', idempotent, autodual et qui n'est pas une projection. Alors g ∈ Pol(A', A') ⊆ Pol(A, OU₅) et ses composées aussi. D'après le treillis de Post, une telle g engendre un clone qui contient maj ou x+y+z. Mais la majorité n'est pas une symétrie aux arités impaires ≥ 9 (cycle 82, C-486). Et si toutes les parités impaires étaient des symétries, l'application qui envoie une combinaison affine entière sur la parité de ses coefficients impairs serait un homomorphisme de minions vers Pol(A, OU₅), donc AIP résoudrait le cas, ce qu'Austrin, Håstad et Martinsson excluent (§8.1, annexe A.1). Contrôle direct : la clôture de A par maj₃ et par la minorité contient 00000, donc aucun A' n'est clos par l'une ou l'autre. La même conclusion vaut pour A' = A et pour la composition extérieure par Pol(OU₅). **Une suite d'influence non bornée, si elle existe, n'est pas une composée.**

### 3.4 Symétrie transitive ⇒ influence en log n `[Inférence]`

Si un groupe transitif de permutations des coordonnées laisse f invariante, toutes les influences sont égales. KKL donne alors I[f] ≥ (c/4)·log n. Par contraposée, sous C2, aucune symétrie d'arité n > exp(4K/c) n'est transitivement symétrique. Plus faiblement, sous C2, la coordonnée influente du théorème 9 a une orbite d'au plus K/δ₀ coordonnées, où δ₀ = 9K⁻²9⁻ᴷ. C'est un **test calculable** : chercher des symétries cycliques aux arités 10 à 13.

## 4. Meilleur antécédent, traduction, première implication manquante

**Pour C2 lui-même, aucun antécédent.** Aucune source ne borne l'influence totale d'une classe de fonctions définie par la préservation d'une relation, sans monotonie. Le cadre le plus proche est celui des ensembles indépendants de puissances tensorielles (§2.3). Il donne des juntes approchées pour des graphes, et seulement une borne de mesure pour les hypergraphes.

**Pour (H1), le théorème connu le plus général dont le cas nº 16 vérifie les hypothèses** est Bhangale, Khot, Liu et Minzer, arXiv 2411.15136 (résumé seulement).

- **Source et hypothèses.** Une loi μ sur Σ₁ × … × Σ_k, atomes de probabilité au moins α, sans plongement abélien ; des fonctions 1-bornées ; |E[∏ fᵢ]| ≥ ε.
- **Traduction.** k = |S| lignes d'une partie S de {1, …, 5}, Σᵢ = {0,1}. μ est la marge sur S d'une loi q de support plein sur A, de masse minimale α (§3.1 : hypothèse remplie). g = 1_Z, mᵢ = μ_{pᵢ}(Z), hᵢ = g − mᵢ, fonctions 1-bornées.
- **Déduction** `[Inférence]`. En développant ∏ᵢ (mᵢ + hᵢ(xⁱ)), la contrainte E[∏ g(xⁱ)] = 0 et la nullité des E[hᵢ] donnent une partie S d'au moins deux lignes avec |E[∏_{i∈S} hᵢ(xⁱ)]| ≥ (m₁⋯m₅)/26. Le théorème donne alors une ligne i et une fonction de degré au plus d corrélée à hᵢ. Comme hᵢ est centrée, cela minore son poids de Fourier biaisé aux degrés 1 à d : Σ_{1≤|T|≤d} ĥᵢ(T)² ≥ δ² sous μ_{pᵢ}. Appelons (H0) cette propriété : **aucune symétrie n'est sensible au bruit**.
- **Ce qui manque, dans l'ordre :**
  1. **Condition (M)** : une minoration uniforme des masses mᵢ = μ_{pᵢ}(f⁻¹(0)) pour une loi q fixée. Sans elle, δ dépend de f. Une symétrie dont μ_p(f) a un seuil abrupt entre pᵢ et 1/2 l'enfreint (§2.2). C'est **la première implication manquante**, et c'est aussi le profil d'un éventuel contre-exemple à C2.
  2. Passer d'un poids de bas degré minoré à une coordonnée influente. Ce n'est pas vrai en général (la majorité a un poids de degré 1 proche de 2/π et des influences qui tendent vers 0). Il faudrait un lemme de comptage « faibles influences ⇒ espérance proche du cas gaussien » valable à corrélation parfaite. Bhangale, Khot et Minzer (2022) le démontrent pour une classe de prédicats à trois places et le proposent comme hypothèse plus générale ; aucune version à cinq places n'a été trouvée.
  3. (H2) et (H3) restent hors de portée de cette voie.

**Pour un contre-exemple à C2**, l'outil le plus général est KKL, avec la minoration de Bourgain et Kalai sous symétrie de groupe (§2.1, §3.4). Première implication manquante : exhiber des symétries transitivement symétriques à une infinité d'arités, ou des symétries à seuil abrupt en p ∈ [4/9, 1/2] dont l'influence uniforme croît.

## 5. Sources examinées sans résultat

| Source ou branche | Pourquoi elle ne s'applique pas |
|---|---|
| Friedgut 1998, Talagrand 1994 | Vont de l'influence bornée vers la junte, pas l'inverse. |
| Dinur 2009 (familles intersectantes) | Familles croissantes, relation binaire. |
| Chase 2021, Alekseev 2025 | Un seul prédicat, pas un couple à promesse ; concluent à la proximité d'un polymorphisme exact, pas à une borne d'influence. |
| Dokow 2010, Szegedy 2015 | Classent l'existence de règles non dictatoriales, pas leur influence. |
| Kalai 2002, Mossel 2009, Keller 2010, Mossel 2010 | Supposent une corrélation ρ < 1 entre une ligne et les autres ; ici ρ = 1. |
| Brakensiek 2021 (Shapley) | Somme des valeurs de Shapley ≤ 1 seulement pour des fonctions croissantes. |
| Huang 2019, Nisan 1994 | Une sensibilité maximale bornée équivaut à une junte bornée, probablement exclue par le point d'appui. |
| OpenAI 2026, familles 186, 127, 192, 132 du carnet | 186 minore l'influence sous symétrie ; 127 suppose un seuil polynomial de degré borné ; 192 et 132 séparent des mesures sans borne d'influence. |
| Recherche web « polymorphisms bounded total influence non-monotone » (3 décembre 2026) | Ne rend que Banakh et Michno 2026, Brakensiek, Guruswami et Sandeep, et des travaux déjà au dossier du cycle 82. |
| Physique statistique | Aucune source trouvée sur des fonctions contraintes d'influence bornée. |

## 6. Ce qui reste sans source

- Une borne de l'influence totale, uniforme en l'arité, pour une classe de fonctions non monotones définie par une relation : **aucune source**.
- Une version « junte approchée » de Dinur, Friedgut et Regev pour des hypergraphes à corrélation parfaite : **non trouvée**.
- Un lemme de comptage à faibles influences pour des lois à cinq places sans plongement abélien : proposé comme hypothèse par Bhangale, Khot et Minzer (2022, résumé), **non trouvé démontré**.
- (H3) sans C2 : **aucune source**, en dehors du cas unate de Banakh et Michno (proposition 5.17, d'après le dossier du cycle 82).
- L'existence de symétries cycliques du cas nº 16 aux grandes arités : question de calcul, sans source.

## Lectures à ajouter à `lectures-necessaires.md` (proposition, non écrite)

Le texte intégral de Bhangale, Khot, Liu et Minzer (arXiv 2411.15136) et de Bhangale, Khot et Minzer I (ECCC TR22-061), pour l'énoncé exact et l'hypothèse proposée ; Dinur, Friedgut et Regev (version de l'auteur), pour l'argument spectral ; Filmus, Golubev et Lifshitz (arXiv 1911.02297), pour une éventuelle stabilité.

## Sources

- J. Kahn, G. Kalai, N. Linial, « The influence of variables on Boolean functions », FOCS 1988, p. 68–80, DOI 10.1109/SFCS.1988.21923 **[cité]**.
- E. Friedgut, « Boolean functions with low average sensitivity depend on few coordinates », *Combinatorica* 18 (1998), p. 27–35, DOI 10.1007/PL00009809 **[cité]**.
- M. Talagrand, « On Russo's approximate zero-one law », *Ann. Probab.* 22 (1994), p. 1576–1587, DOI 10.1214/aop/1176988612 **[cité]**.
- J. Bourgain, G. Kalai, « Influences of variables and threshold intervals under group symmetries », *GAFA* 7 (1997), p. 438–461, DOI 10.1007/s000390050015 **[cité]**.
- E. Kelman, G. Kindler, N. Lifshitz, D. Minzer, M. Safra, « Towards a proof of the Fourier–entropy conjecture? », [arXiv 1911.10579](https://arxiv.org/abs/1911.10579) **[résumé]**.
- E. Friedgut, G. Kalai, « Every monotone graph property has a sharp threshold », *Proc. AMS* 124 (1996), p. 2993–3002, DOI 10.1090/S0002-9939-96-03732-X **[cité]**.
- L. Russo (1981) et G. A. Margulis (1974), formule de la dérivée de μ_p par les influences, d'après la famille 186 **[cité, non vérifié ici]**.
- N. Alon, I. Dinur, E. Friedgut, B. Sudakov, « Graph products, Fourier analysis and spectral techniques », *GAFA* 14 (2004), p. 913–940, DOI 10.1007/s00039-004-0478-3 **[cité]**.
- I. Dinur, E. Friedgut, O. Regev, « Independent sets in graph powers are almost contained in juntas », *GAFA* 18 (2008), p. 77–97, DOI 10.1007/s00039-008-0651-1 **[cité]**.
- I. Dinur, E. Friedgut, « Intersecting families are essentially contained in juntas », *CPC* 18 (2009), p. 107–122, DOI 10.1017/S0963548308009309 **[cité]**.
- Y. Filmus, K. Golubev, N. Lifshitz, « High dimensional Hoffman bound and applications in extremal combinatorics », *Algebraic Combinatorics* 4 (2021), p. 1005–1026, DOI 10.5802/alco.190, [arXiv 1911.02297](https://arxiv.org/abs/1911.02297) **[résumé]**.
- G. Kalai, « A Fourier-theoretic perspective on the Condorcet paradox and Arrow's theorem », *Adv. Appl. Math.* 29 (2002), p. 412–426 **[cité]**.
- E. Mossel, « A quantitative Arrow theorem », [arXiv 0903.2574](https://arxiv.org/abs/0903.2574) **[résumé]**.
- N. Keller, « A tight quantitative version of Arrow's impossibility theorem », [arXiv 1003.3956](https://arxiv.org/abs/1003.3956) **[résumé]**.
- E. Mossel, « Gaussian bounds for noise correlation of functions », *GAFA* 19 (2010), p. 1713–1756, DOI 10.1007/s00039-010-0047-x, [arXiv math/0703683](https://arxiv.org/abs/math/0703683) **[résumé]**.
- G. Chase, Y. Filmus, D. Minzer, E. Mossel, N. Saurabh, « Approximate polymorphisms », [arXiv 2106.00093](https://arxiv.org/abs/2106.00093) **[résumé]**.
- Y. Alekseev, Y. Filmus, « Approximate polymorphisms of predicates », [arXiv 2506.12155](https://arxiv.org/abs/2506.12155) **[résumé]**.
- E. Dokow, R. Holzman, « Aggregation of binary evaluations », *J. Econ. Theory* 145 (2010), p. 495–511, DOI 10.1016/j.jet.2007.10.004 **[résumé]**.
- M. Szegedy, Y. Xu, « Impossibility theorems and the universal algebraic toolkit », [arXiv 1506.01315](https://arxiv.org/abs/1506.01315) **[résumé]**.
- A. Bhangale, S. Khot, D. Minzer, « On approximability of satisfiable k-CSPs: I », [ECCC TR22-061](https://eccc.weizmann.ac.il/report/2022/061/) **[résumé]**.
- A. Bhangale, S. Khot, Y. P. Liu, D. Minzer, « On approximability of satisfiable k-CSPs: VII », [arXiv 2411.15136](https://arxiv.org/abs/2411.15136) **[résumé]**.
- L. Barto, J. Bulín, A. Krokhin, J. Opršal, « Algebraic approach to promise constraint satisfaction », *J. ACM* 68(4) (2021), DOI 10.1145/3457606 **[cité]**.
- J. Brakensiek, V. Guruswami, M. Wrochna, S. Živný, « The power of the combined basic LP and affine relaxation for promise CSPs », *SIAM J. Comput.* 49(6) (2020), [arXiv 1907.04383](https://arxiv.org/abs/1907.04383) **[cité]**.
- J. Brakensiek, V. Guruswami, S. Sandeep, « Conditional dichotomy of Boolean ordered promise CSPs », [arXiv 2102.11854](https://arxiv.org/abs/2102.11854) **[cité]**.
- E. Böhler, N. Creignou, S. Reith, H. Vollmer, « Playing with Boolean blocks, part I », *SIGACT News* 34(4) (2003), p. 38–52 **[cité]** ; page « Post's lattice » de Wikipédia, consultée le 3 décembre 2026.
- D. Banakh, K. Michno, « Boolean PCSPs through the lens of Fourier Analysis », [arXiv 2604.22742](https://arxiv.org/abs/2604.22742) v2 **[résumé ; lu en partie au cycle 82]**.
- P. Austrin, J. Håstad, B. Martinsson, « On the usefulness of promises », [arXiv 2511.21450](https://arxiv.org/abs/2511.21450) **[lu en partie au cycle 82]**.
- R. O'Donnell, *Analysis of Boolean Functions* (Cambridge University Press, édition de 2014), [arXiv 2105.10386](https://arxiv.org/abs/2105.10386) **[cité ; p. 267 lue par l'audit du cycle 82]**.
- H. Huang, « Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture », [arXiv 1907.00847](https://arxiv.org/abs/1907.00847) **[cité]** ; N. Nisan, M. Szegedy, « On the degree of Boolean functions as real polynomials » (1994) **[cité, via la famille 192]**.
- OpenAI (2026), manuscrits des familles [127](../../fiches/openai-math-127/README.md) et [186](../../fiches/openai-math-186/README.md) du carnet **[lus par le carnet]**.

## Corrections

- **3 décembre 2026, direction, d'après le [relevé du lemme 3.6 sous loi biaisée](C2-lemme-3-6-sous-loi-biaisee.md) (non audité).** L'inférence du §3.2 et de l'apport de Talagrand, selon laquelle une variante de C2 sous μ_{4/9} « suffirait au théorème 9 », est incomplète. Banakh et Michno admettent bien μ_p pour tout p ∈ (0,1) (proposition 3.7, p. 18), et la preuve du lemme 3.6 n'emploie pas p = 1/2. Mais la borne I^{(4/9)}[f] ≤ K ne suffit qu'à deux conditions : (1) une variance minorée sous μ_{4/9}, c'est-à-dire μ_{4/9}(f) ≤ 1 − η pour toute symétrie, avec η > 0 fixé, que personne n'a établie (même lacune que le point d de l'audit du cycle 82 pour la loi de Shapley) ; (2) le même p pour toutes les symétries et leurs mineurs, ce qui évite l'écueil que la source nomme p. 28.
