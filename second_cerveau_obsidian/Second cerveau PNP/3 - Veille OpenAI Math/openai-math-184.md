---
aliases:
  - "Famille 184 · Colorier un graphe qui exclut un sous-graphe fixé"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-184/README.md"
---

# Famille 184 · Colorier un graphe qui exclut un sous-graphe fixé

Statut — Appui local à la construction d’un témoin de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — coloration par correspondance, clique interdite, ensemble indépendant, blocs de lampes, couplage  
Concepts — recherche, borne, transfert, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Combien de couleurs faut-il laisser à chaque sommet quand les incompatibilités de couleurs changent d’une arête à l’autre ?** Si chaque couleur interdit au plus une couleur à l’autre bout de l’arête, l’exclusion d’une clique fixée d’au moins quatre sommets permet de gagner un facteur logarithmique sur le degré maximal, pour un degré assez grand. Le second manuscrit obtient un gain logarithmique pour la taille d’un ensemble de sommets deux à deux non adjacents, en fonction du degré moyen.

**Quand peut-on attribuer gloutonnement des blocs distincts aux clauses du cercle ?** On retire successivement une clause qui a strictement plus de blocs candidats que de voisines encore présentes. Si toutes sont retirées, l’ordre inverse convient, car chaque voisine déjà réinsérée interdit au plus un bloc.

**Que signifie l’arrêt du retrait glouton sur les quatre clauses formant un graphe de conflits complet ?** Chaque clause a trois blocs candidats parmi les paires de lampes et trois voisines, ce qui bloque le premier retrait. L’énumération trouve pourtant 30 attributions injectives et 189 mots admissibles. L’arrêt du test laisse donc l’existence et le compte indécidés par ce test.

## En mots simples

Chaque sommet possède sa propre liste de couleurs. Deux voisins peuvent se gêner même en choisissant des couleurs de noms différents. La preuve regarde quelles entrées de ces listes se gênent encore et ajuste leurs poids par étapes. L’absence d’un groupe fixé de sommets tous voisins les uns des autres permet de contenir ces conflits. Il reste alors assez de choix pour finir la coloration.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Suivre des poids sur les sommets puis sur les entrées des listes, et contrôler les conflits dans les voisinages d’un graphe sans clique fixée.
- **Sphère d’accueil** — probabilités
- **Outil** — Des multiplicateurs de poids, des marches locales et un dédoublement des sommets. — ancrage : « M1 reprend les multiplicateurs de poids, les marches dans les voisinages et le dédoublement de sommets pour contrôler les conflits dans chaque liste. »
- **Hypothèse qui rend l’outil applicable** — Les incompatibilités sont appariées le long des arêtes et le graphe exclut une clique de taille fixée. La borne de coloration porte sur les grands degrés maximaux. — ancrage : « Si chaque couleur interdit au plus une couleur à l’autre bout de l’arête, l’exclusion d’une clique fixée d’au moins quatre sommets permet de gagner un facteur logarithmique sur le degré maximal, pour un degré assez grand. »
- **Forme d’obstacle levé** — Il fallait contrôler les conflits dans chaque liste alors que les incompatibilités dépendent de l’arête. — ancrage : « M1 reprend les multiplicateurs de poids, les marches dans les voisinages et le dédoublement de sommets pour contrôler les conflits dans chaque liste. »
- **Ce que l’outil ne donne pas** — Pour le grand ensemble indépendant de M2, le coût de la recherche par cette preuve reste ouvert.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 (p. 27–29) et M2 (p. 20–21), les étapes de preuve indiquées ci-dessous et l’argument d’optimalité qui suit le corollaire 1.2 de M1. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Correspondence-Coloring-Graphs-with-a-Forbidden-Clique-October-5-2026/correspondence-coloring-forbidden-clique.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Miklós Ajtai, Paul Erdős, János Komlós et Endre Szemerédi, [On Turán’s theorem for sparse graphs](https://doi.org/10.1007/BF02579451) | 1981 | M1 [1], §2 et M2 [1], §2.2. La récurrence passe aux voisinages, où la taille de clique interdite baisse d’une unité. | à verser |
| N. Alon, M. Krivelevich et B. Sudakov, [Coloring graphs with sparse neighborhoods](https://doi.org/10.1006/jctb.1999.1910) | 1999 | M1 [2], suite du corollaire 1.2. La preuve de la proposition 1.2 est citée pour la borne montrant que l’ordre obtenu est optimal si le graphe exclu contient un cycle. | à verser |
| Omer Angel et Yinon Spinka, [Pairwise optimal coupling of multiple random variables](https://arxiv.org/abs/1903.00632v2) | 2019 | M1 [5], §3 et M2 [4], §5.1. Le couplage simultané borne la probabilité de désaccord de deux lignes de la marche. | à verser |
| N. Bansal, A. Gupta et G. Guruganesh, [On the Lovász theta function for independent sets in sparse graphs](https://arxiv.org/abs/1504.04767) | 2018 | M1 [6], début du §4. La version longue expose les ajustements compensés de poids, l’entropie et l’énergie des arêtes repris pour colorier par tours. | à verser |
| Itai Benjamini, Hugo Duminil-Copin, Gady Kozma et Ariel Yadin, [Disorder, entropy and harmonic functions](https://doi.org/10.1214/14-AOP934) | 2015 | M1 [7], §1.1 et M2 [5], §4. Les accroissements d’entropie contrôlent les distances moyennes entre lois de marche. | à verser |
| B. Bollobás, *Chromatic number, girth and maximal degree* | 1978 | M1 [10], suite du corollaire 1.2. Les graphes de grande maille et de nombre chromatique élevé justifient l’optimalité en ordre pour les sous-graphes exclus contenant un cycle. | à verser |
| Z. Dvořák et L. Postle, [Correspondence coloring and its application to list-coloring planar graphs without cycles of lengths 4 to 8](https://doi.org/10.1016/j.jctb.2017.09.001) | 2018 | M1 [13], §1.1. Le modèle autorise une identification des couleurs différente sur chaque arête. | à verser |
| P. Erdős et L. Lovász, [Problems and results on 3-chromatic hypergraphs and some related questions](https://www.renyi.hu/~p_erdos/1975-34.pdf) | 1975 | M1 [14], §4.4. Le lemme local fait tenir simultanément les contraintes probabilistes de tous les sommets. | à verser |
| H. Finner, [A generalization of Hölder’s inequality and some probability inequalities](https://doi.org/10.1214/aop/1176989534) | 1992 | M1 [16], §4.2. L’inégalité de produit permet de contrôler les sommes quand une entrée aléatoire affecte plusieurs termes. | à verser |
| D. Gavinsky, S. Lovett, M. Saks et S. Srinivasan, [A tail bound for read-k families of functions](https://doi.org/10.1002/rsa.20532) | 2015 | M1 [17], §4.2. La concentration à participation bornée sert de modèle au lemme pondéré 4.3. | à verser |
| W. Hoeffding, [Probability inequalities for sums of bounded random variables](https://doi.org/10.1080/01621459.1963.10500830) | 1963 | M1 [18], §4.2. La majoration du moment exponentiel des variables bornées intervient dans la concentration. | à verser |
| OpenAI, [A logarithmic independence bound for clique-free graphs](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf) | 2026 | M1 [22], §§2–3. M2 fournit les multiplicateurs de poids, les marches dans les voisinages et le dédoublement que M1 adapte aux listes. | [[3 - Veille OpenAI Math/openai-math-184\|Fiche 184, M2]] |
| Ewan Davies, [Random independent sets and local sparsity](https://arxiv.org/abs/2609.04654v1) | 2026 | M2 [6], §2.1. Le potentiel extrémisé spécialise la différence entre entropie et masse des arêtes de la preuve du théorème 17. | à verser |
| Jon Kleinberg et Éva Tardos, [Approximation algorithms for classification problems with pairwise relationships: metric labeling and Markov random fields](https://doi.org/10.1145/585265.585268) | 2002 | M2 [11], §5.1. L’échantillonnage par rejet sur des propositions communes réalise conjointement toutes les lignes. | à verser |

## Résultat

**Verdict.** L’argument glouton qui termine M1 permet d’attribuer des blocs distincts aux clauses du cycle 37 dès qu’un ordre de retrait vérifiable existe. Le couplage de Hall du laboratoire couvre aussi les entrées où ce test s’arrête. Les deux bornes logarithmiques des manuscrits ne donnent pas le nombre de mots sur le cercle.

## Les deux résultats

**M1. Choisir une couleur pour chaque sommet.** Chaque sommet d’un graphe fini simple non orienté reçoit une liste de couleurs. Sur chaque arête, les couples de couleurs interdits forment un couplage. Une couleur choisie à une extrémité interdit donc au plus une couleur à l’autre. Les interdictions peuvent changer d’une arête à la suivante. Pour tout entier fixé $r\ge 4$, il existe $C_r>0$ et $\Delta_r\ge 3$ tels que tout graphe sans clique à $r$ sommets, de degré maximal $\Delta\ge\Delta_r$, admet une coloration pour **tout** système de listes d’au moins $\lceil C_r\Delta/\log\Delta\rceil$ couleurs et **tout** système de couplages. Le nombre de sommets est libre. Pour un graphe fini $F$ fixé, exclure $F$ comme sous-graphe, même non induit, exclut la clique de taille $\max(4,|V(F)|)$. Le corollaire donne ainsi la même forme de borne avec des constantes dépendant de $F$. Les logarithmes sont naturels. [M1, p. 2, théorème 1.1 et corollaire 1.2.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Correspondence-Coloring-Graphs-with-a-Forbidden-Clique-October-5-2026/correspondence-coloring-forbidden-clique.pdf)

**M2. Choisir de nombreux sommets deux à deux non adjacents.** Pour tout entier $r\ge4$, il existe $c_r>0$ tel que, dans tout graphe simple fini sans $K_r$ sur $n$ sommets de degré **moyen** $d=2|E|/n\ge2$, on peut en choisir au moins $c_r n\log(d)/d$. La constante vaut pour tous $n,d$ du domaine. La preuve pondère les sommets, borne la masse des triangles par celle des arêtes, puis choisit un sommet dont le retrait avec tous ses voisins coûte peu au potentiel. Le choix se répète sur le graphe restant. M1 reprend les multiplicateurs de poids, les marches dans les voisinages et le dédoublement de sommets pour contrôler les conflits dans chaque liste. M2 annonce une garantie d’existence et laisse ouvert le coût de trouver l’ensemble par sa preuve. [M2, p. 2, théorème 1.1, pp. 3–4 et 19–20, proposition 6.1 et conclusion. M1, pp. 3–4.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Logarithmic-Independence-Bound-for-Clique-Free-Graphs-September-25-2026/paper.pdf)

## Un certificat pour les blocs du cycle 37

**Fait du laboratoire.** Les $n\ge5$ lampes forment un cercle en ordre donné. Aucune fenêtre de trois lampes ne doit être constante. Chacune des $t$ clauses supplémentaires porte sur trois lampes distinctes et leurs supports sont disjoints. Les agents découpent le cercle en paires consécutives, avec un bloc de trois si $n$ est impair. Les deux orientations alternées de chaque bloc respectent les fenêtres quelle que soit l’orientation des autres blocs. Attribuer à chaque clause un bloc incident distinct permet d’y rendre vrai un de ses littéraux. Hall garantit cette attribution sur toute la famille et le laboratoire la construit par chemins augmentants. [Démonstration de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert de M1.** Prendre les clauses pour sommets et les blocs qu’elles touchent pour couleurs. Relier deux clauses qui touchent un même bloc. Sur leur arête, apparier uniquement les deux copies de chaque bloc commun. Une coloration de ces listes équivaut exactement à une attribution injective de blocs. À la fin de M1, chaque voisin déjà colorié interdit au plus une entrée [M1, p. 27, après (5.5)]. D’où le certificat suivant. Retirer successivement une clause ayant strictement plus de blocs candidats que de voisines encore présentes, en gardant ses candidats. Si toutes sont retirées, réinsérer dans l’ordre inverse. Au retour de chaque clause, au moins un de ses blocs reste libre. Cette étape élémentaire vaut à tout degré. Le graphe construit ici a au plus $t$ sommets et degré maximal au plus six, car chaque clause touche au plus trois blocs, de trois lampes au plus. Le régime de grand degré de M1 ne fournit aucune garantie supplémentaire sur ces listes de taille au plus trois.

**Essai et limite.** Avec six lampes et les clauses positives $(1,3,5)$ et $(2,4,6)$, chacune a trois candidats et une voisine. Attribuer le bloc $(1,2)$ à la première et $(3,4)$ à la seconde permet le mot `100101`, qui allume les lampes 1 et 4 et respecte la couture du cercle. Sur douze lampes, prendre les quatre clauses positives $(1,3,5)$, $(2,7,9)$, $(4,8,11)$ et $(6,10,12)$. Les six paires consécutives représentent les six arêtes d’un $K_4$ entre clauses. Chacune a trois candidats et trois voisines. Aucun premier retrait n’est autorisé. L’énumération des $3^4=81$ choix donne pourtant **30 attributions injectives**. L’énumération séparée des $2^{12}$ mots donne **189 modèles**. Une attribution sert à construire un modèle, et le nombre d’attributions ne mesure pas le nombre de modèles.

**Autre rapprochement testé.** Le graphe du cycle 32 relie deux violations lorsqu’un mot licite du cercle les réalise ensemble. Un ensemble indépendant à la M2 y désigne des violations deux à deux disjointes dont les effectifs s’additionnent. Les deux témoins du cycle ont le même graphe à huit sommets et six arêtes. Son degré moyen $12/8$ est inférieur au seuil de M2. Surtout, sur leurs vingt mots licites, l’intersection des violations 6, 7 et 8 vaut respectivement un et zéro. Les nombres de modèles sont zéro et un. Toute information tirée du seul graphe, même un ensemble indépendant maximal en cardinalité, reste identique sur les deux entrées. [Démonstration de CYC-0032, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

## Contrôles et statut formel

Lecture ciblée des textes paginés des deux PDF (29 et 21 pages). Les pages 2 des deux originaux et la page 27 de M1 ont été relues sur image pour contrôler le plafond, les deux notions de degré et la stricte inégalité de prolongement. Les essais sur les attributions et les mots ont été recalculés par énumération, y compris les deux témoins de CYC-0032. L’index officiel de la révision indique pour M2 la déclaration Lean `OAI.CliqueFreeLog.logarithmic_independence_bound`. Aucune entrée correspondante pour M1 n’y a été repérée. Aucun journal de compilation externe n’a été examiné et aucune preuve Lean n’a été recompilée ici. La contre-lecture et les calculs de cette fiche viennent du même lecteur. Un audit indépendant reste à faire. [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-184/README.md`](../../../fiches/openai-math-184/README.md)
