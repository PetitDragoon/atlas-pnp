---
aliases:
  - "Famille 089 · Plonger les distances des graphes planaires ou de largeur arborescente bornée dans $L_1$"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-089/README.md"
---

# Famille 089 · Plonger les distances des graphes planaires ou de largeur arborescente bornée dans $L_1$

Statut — Deux prépublications d’OpenAI du 23 septembre 2026, avec un transfert géométrique à une classe du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — distances de plus court chemin, distorsion, graphes planaires, largeur arborescente, coupes pondérées  
Concepts — borne, uniforme, coupure, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Comment représenter toutes les distances d’un graphe sans que leur déformation augmente avec le nombre de sommets ?** À chaque coupe on attribue un poids, puis on additionne les poids des coupes qui séparent les deux sommets. Pour un graphe planaire, une constante universelle suffit. Pour un graphe décomposé en sacs de taille bornée, la constante dépend seulement de la taille maximale des sacs.

**Comment borner la taille des sacs du graphe d’interaction reconnu après retrait de deux variables ?** Les sacs du graphe restant ont au plus trois sommets. Réintroduire les deux variables dans chaque sac donne une décomposition à cinq sommets par sac au plus, soumise à la borne de distorsion de M2.

**Pourquoi les distances exactes du graphe à dix lampes ne décident-elles pas les quotas ?** Les deux instances conservent le même graphe et les mêmes distances. Dans celle aux dix quotas exacts, leur somme exigerait trois fois un entier égal à dix, ce qui est impossible.

## En mots simples

On cherche à dessiner les sommets avec des coordonnées qui gardent à peu près toutes les distances de trajet. Une coupure contribue à la distance entre deux sommets quand elle les place de côtés opposés. Dans le plan, l’ordre autour du dessin guide le choix de coupures à différentes échelles. Quand le graphe se décompose en petits sacs disposés en arbre, on fait coïncider les choix là où les sacs se rencontrent. Il faut encore montrer que deux sommets éloignés dans cet arbre restent assez souvent séparés.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Remplacer les longueurs de trajet par des sommes de poids de coupes, avec un contrôle commun à toutes les paires.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Recoller les mesures de coupes sur les intersections de sacs, puis conserver une séparation entre sacs éloignés. — ancrage : « La preuve recolle des mesures de coupes qui coïncident sur les intersections de sacs voisins, puis établit une séparation même entre sommets de sacs éloignés. »
- **Hypothèse qui rend l’outil applicable** — Le graphe est fini, connexe, non orienté, à longueurs positives. Pour le recollement de M2, le nombre de sommets par sac est borné. — ancrage : « Pour tout entier $k\geq 2$, il existe une constante finie $C_k\geq 1$ valable pour tout graphe admettant une décomposition en arbre avec au plus $k$ sommets par sac, puis pour tout choix des longueurs. »
- **Forme d’obstacle levé** — Il fallait contrôler les trajets longs et courts par un même facteur, quelle que soit la profondeur de l’arbre. — ancrage : « La constante est indépendante de $n$, de la profondeur de l’arbre et des rapports de longueurs. »
- **Ce que l’outil ne donne pas** — Le corollaire commun aux deux manuscrits recolle ses morceaux par un seul sommet.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** M2 donne une borne de distorsion pour les graphes d’interaction reconnus par CYC-0024. Deux instances du cycle ont pourtant exactement les mêmes distances et des réponses SAT opposées. Aucun appui à une conclusion sur P contre NP n’est établi.

## Ce que démontrent les manuscrits

Soit un graphe fini, connexe et non orienté, à $n$ sommets, dont chaque arête a une longueur réelle strictement positive. La distance $d(u,v)$ est la longueur du plus court chemin entre $u$ et $v$. Les deux manuscrits cherchent des coordonnées réelles pour chaque sommet. Dans ces coordonnées, la distance est la somme des écarts absolus. Après un même changement d’échelle, une seule application $F$ doit satisfaire, **pour toutes les paires à la fois**,

$$
d(u,v)\ \leq\ \|F(u)-F(v)\|_1\ \leq\ C\,d(u,v).
$$

Une coupe $S$ partage les sommets en deux côtés. Elle contribue son poids $w_S\geq 0$ à la distance de $u$ à $v$ exactement quand elle les sépare. Sur un ensemble fini, les sommes de ces contributions sont précisément les distances représentables dans $L_1$. [M1, p. 2, équation (1) ; M2, p. 2, équation (1.2)]

**M1 — Graphes planaires.** Il existe une « finite universal constant » $C\geq 1$ qui convient à tout graphe planaire satisfaisant les hypothèses ci-dessus, quels que soient $n$, les longueurs et le nombre d’échelles de distance. La preuve utilise l’ordre circulaire fourni par le dessin planaire pour construire des coupes à plusieurs échelles. La moyenne de ces constructions donne un plongement en dimension finie. [M1, p. 2, théorème 1.1 ; p. 4–5, §1.3 ; p. 42, fin de la preuve] [Manuscrit M1, PDF figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf)

**M2 — Largeur arborescente bornée.** Pour tout entier $k\geq 2$, il existe une constante finie $C_k\geq 1$ valable pour tout graphe admettant une décomposition en arbre avec au plus $k$ sommets par sac, puis pour tout choix des longueurs. La largeur est donc au plus $k-1$. La constante est indépendante de $n$, de la profondeur de l’arbre et des rapports de longueurs. La preuve recolle des mesures de coupes qui coïncident sur les intersections de sacs voisins, puis établit une séparation même entre sommets de sacs éloignés. Elle ne chiffre pas la dépendance de $C_k$ en $k$. Pour des longueurs **rationnelles** positives et tout $\varepsilon>0$ fixé, le manuscrit déduit d’algorithmes antérieurs un plongement de distorsion au plus $(2+\varepsilon)C_k$ en temps paramétré par $k$, polynomial en la taille de l’entrée à $k$ fixé. [M2, p. 2, théorème 1.1 ; p. 3, §1.1 ; p. 7, lemme 2.2 ; p. 28, §7] [Manuscrit M2, PDF figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/paper.pdf)

**Conséquence commune.** Sur ces graphes, pour des capacités et demandes non négatives, les demandes entre paires étant non toutes nulles, soit $\lambda_*>0$ le plus grand multiplicateur commun des demandes acheminables par flot fractionnaire. Soit $\phi_*$ le minimum du rapport entre capacité traversée et demande séparée, sur les coupes séparant une demande positive. Alors $\lambda_*\leq\phi_*\leq C\lambda_*$, avec la constante de la classe. M1 combine aussi les deux théorèmes par une réduction à des morceaux recollés en un seul sommet. Il obtient ces garanties pour chaque famille presque plongeable de Lee et Sidiropoulos à paramètres fixés. Le recollement le long de cliques plus grandes reste ouvert dans cet argument. [M1, p. 3, §1.1 et p. 43, corollaire 10.1 ; M2, p. 2, §1.1]

## Confrontation avec le laboratoire

**Fait local.** Dans CYC-0024, deux variables sont voisines si elles figurent dans un même quota. Le solveur décide une composante lorsqu’il peut retirer au plus deux variables et obtenir un graphe de largeur arborescente au plus deux. Il fixe les variables retirées, puis conserve dans chaque table les réglages qui admettent un prolongement satisfaisant. [Énoncé et preuve de CYC-0024](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0024.md)

**Transfert vérifiable.** Les sacs du graphe restant ont au plus trois sommets. Réintroduire les deux variables retirées dans chaque sac couvre aussi leurs arêtes et porte la taille des sacs à **cinq au plus**. M2 s’applique donc avec $k=5$ au graphe connexe initial, pour toute pondération strictement positive. La limite se voit sur les dix lampes du cycle. Avec des arêtes de longueur un, les deux systèmes ci-dessous ont les mêmes dix trios consécutifs, les mêmes vingt arêtes et la même matrice de distances. J’ai énuméré leurs $2^{10}=1\,024$ réglages. [Deux systèmes étudiés par le laboratoire](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0024-audit.md)

| Quota imposé dans chacun des dix trios | Réglages satisfaisants |
|---|---:|
| Au moins une lampe allumée | 443 |
| Exactement une lampe allumée | 0 |

Le zéro se vérifie aussi à la main. En additionnant les dix quotas exacts, chaque lampe est comptée trois fois. Il faudrait donc $3\sum_{i=1}^{10}x_i=10$ avec $x_i\in\{0,1\}$. **Un même plongement convient aux deux instances.** Pour en tirer une décision, il faudrait encore encoder les quotas et montrer comment lire la satisfaisabilité dans cet encodage, en temps polynomial. [[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure|Fiche du cycle sur les deux voisines]]

**Deux autres rapprochements précisent la portée.** CYC-0002 compte exactement en $O(4^w\,\mathrm{poly}(N))$, où $N$ est la longueur binaire de l’entrée, arbre de clauses fourni, et $w$ une dimension d’intersection d’espaces sur $\mathbb F_2$. La taille des sacs de M2 ne fournit aucune borne sur ce $w$. CYC-0003 montre d’ailleurs que la liste des clés positives peut être exponentielle sur tout arbre alors que le compte global reste polynomial sur sa famille. [Bilan de CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md) · [Bilan de CYC-0003](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

Dans la glace de CYC-0023, l’objet commun est vraiment une coupe. Sur l’hypercube $Q_4$ de période deux, j’ai vérifié sur les 120 paires de sommets que les quatre coupes de coordonnées reproduisent exactement la distance à arêtes unitaires. Mais le rejet local utilise une donnée supplémentaire, **le sens des flèches**. Sur le bord de huit liaisons d’une moitié coordonnée, l’équilibre impose quatre entrées et quatre sorties. Cinq lectures dans le même sens violent ce quota, d’où $2\binom85=112$ prescriptions sur ce bord. La borne de distorsion ne donne pas ce bilan d’orientation. [Preuve de CYC-0023](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md)

## Portée des contrôles

Les repères des textes paginés `M1.txt` et `M2.txt` concordent avec les 45 et 30 pages des PDF. Après relevé des quantificateurs et des constantes, j’ai relu sur des extraits rendus à 200 dpi les pages PDF 2, 3, 42 et 43 de M1, puis 2, 3, 7 et 28 de M2. La contre-lecture a porté sur les deux sens de l’encadrement, le décalage entre largeur et taille des sacs, les hypothèses de l’algorithme et la distinction entre flot fractionnaire et orientation exacte. Ces contrôles et les calculs finis ci-dessus constituent une lecture ciblée par un seul lecteur. Les preuves intégrales n’ont pas fait l’objet d’un audit indépendant pour cette fiche.

L’index officiel `formalization.yaml` recense les déclarations Lean `OAI.PlanarL1.planar_graph_metrics_embed_L1` et `OAI.BoundedTreewidthL1.main_theorem`. Il atteste que les deux résultats principaux sont répertoriés comme formalisés. Aucun journal de compilation par un tiers n’a été examiné et aucune compilation locale n’a été reproduite.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 43–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Planar-Graph-Metrics-Embed-into-L1-with-Constant-Distortion-September-23-2026/paper.pdf#page=43), [M2, p. 28–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/L1-Embeddings-of-Graphs-of-Bounded-Treewidth-September-23-2026/paper.pdf#page=28) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Anastasios Sidiropoulos, *Non-positive curvature and the planar embedding conjecture* | 2013 | M1 [19] · M1, §3. La construction reprend l’évolution de coupes monotones entre échelles, en conservant les zones d’accord des cartes. | à verser |
| Eden Chlamtáč, Robert Krauthgamer et Prasad Raghavendra, *Approximating sparsest cut in graphs of bounded treewidth* | 2010 | M2 [6] · M2, lemme 2.2 et théorème 2.3. Le recollement préserve les marginales sur les sacs et le théorème de flot symétrique contrôle la séparation à distance. | à verser |
| Arnold Filtser, Tobias Friedrich, Davis Issac, Nikhil Kumar, Hung Le, Nadym Mallek et Ziena Zeif, *Optimal padded decomposition for bounded treewidth graphs* | 2025 | M2 [9] · M2, théorème 4.1. Une partition aléatoire laisse une petite boule autour d’un sommet dans une même partie avec probabilité minorée. | à verser |
| Anupam Gupta, Ilan Newman, Yuri Rabinovich et Alistair Sinclair, *Cuts, trees and ℓ1-embeddings of graphs* | 2004 | M2 [10] · M1, §1.1 et corollaire 10.1, et M2, §1.1. L’égalité entre distorsion maximale et écart flot-coupe transmet la borne aux flots. | à verser |
| James R. Lee et Anastasios Sidiropoulos, *On the geometry of graphs with a forbidden minor* | 2009 | M2 [14] · M1, corollaire 10.1. La réduction aléatoire aux morceaux planaires ou de largeur bornée et les lemmes de composition permettent de les réunir par un sommet. | à verser |
| OpenAI, *L1 Embeddings of Graphs of Bounded Treewidth* | 2026 | M1 [17] · M1, corollaire 10.1. Le théorème 1.1 de M2 contrôle les morceaux de largeur bornée. | [Famille 089](#questions-et-réponses) |
| Neil Robertson et P. D. Seymour, *Graph minors. V. Excluding a planar graph* | 1986 | M2 [18] · M2, p. 2. Exclure un mineur planaire fixé borne la largeur et permet d’appliquer le théorème à cette classe. | à verser |
| Anupam Gupta, Kunal Talwar et David Witmer, *Sparsest cut on bounded treewidth graphs: Algorithms and hardness results* | 2013 | M2 [11] · M2, §1.1. L’algorithme du §3.3.1 approxime la distorsion minimale pour les longueurs rationnelles. | à verser |
| Vincent Cohen-Addad, Tobias Mömke et Victor Verdugo, *A 2-approximation for the bounded treewidth sparsest cut problem in FPT time* | 2024 | M2 [7] · M2, §1.1. L’algorithme paramétré donne le temps de calcul annoncé pour l’approximation du plongement. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-089/README.md`](../../../fiches/openai-math-089/README.md)
