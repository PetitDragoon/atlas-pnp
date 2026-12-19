---
aliases:
  - "Famille 186 · Quand l’ajout d’arêtes fait basculer une propriété"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-186/README.md"
---

# Famille 186 · Quand l’ajout d’arêtes fait basculer une propriété

Statut — Lecture ciblée de deux prépublications. Application à un modèle de clauses aléatoires, sans conclusion nouvelle sur les cycles P/NP.  
Relevé — 2026-11-28  
Mots-clés — influence pivotale, seuil de probabilité, hypergraphe aléatoire, circuits booléens, clauses signées  
Concepts — uniforme, borne, modele, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**De combien faut-il augmenter la probabilité de présence des arêtes pour qu’une propriété rare devienne fréquente ?** Pour une propriété croissante et non constante qui ne dépend pas des noms des sommets, la largeur de la transition admet un majorant uniforme en la probabilité de tirage. L’exposant du logarithme dépend du nombre de sommets par arête. La position de la transition dépend encore de la propriété choisie.

**De quelles hypothèses dépend la borne de largeur du seuil pour les hypergraphes ?** Les arêtes de taille fixe $r\ge3$ sont indépendantes et de même densité $p$. Pour une propriété croissante non constante invariante par permutation des sommets, la largeur entre probabilités $\varepsilon$ et $1-\varepsilon$ est d’ordre au plus $(\ln n)^{-r/(r-1)}$ à $r,\varepsilon$ fixés.

**Quelles clauses permettent de traduire l’insatisfaisabilité en propriété d’un hypergraphe de triplets ?** Chaque triplet tiré porte une clause toute positive et une toute négative, ce qui interdit les deux réglages monochromes. L’insatisfaisabilité équivaut alors à l’absence de bicoloration propre. Des signes arbitraires sur un même triplet perdent cette traduction.

## En mots simples

On tire chaque arête séparément avec la même chance de la garder. On regarde si le graphe possède une propriété qui se conserve quand on ajoute des arêtes. Pour savoir à quelle vitesse sa probabilité augmente, on compte les arêtes dont le changement ferait basculer la réponse. En fixant les arêtes extérieures à un groupe de sommets, on peut encore échanger les noms des sommets du groupe. Cette liberté permet de borner la largeur du passage de rare à fréquent.

## Ce qui a débloqué

- **Familles** — spectral, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Passer de la largeur du seuil à l’influence totale, en estimant les coefficients de la fonction après restriction à un bloc de sommets (M2, §§2–4 et M1, §§2–4).
- **Sphère d’accueil** — analyse
- **Outil** — Fixer les arêtes extérieures à un bloc et exploiter les permutations qui restent disponibles. — ancrage : « Une fois fixées les arêtes entièrement extérieures au bloc, les permutations internes au bloc conservent la propriété restreinte. »
- **Hypothèse qui rend l’outil applicable** — La loi est un produit de même densité. Pour passer de l’influence à une largeur, la propriété doit en outre être symétrique, croissante et non constante. — ancrage : « Les arêtes de taille fixe $r\ge3$ sont indépendantes et de même densité $p$. Pour une propriété croissante non constante invariante par permutation des sommets, la largeur entre probabilités $\varepsilon$ et $1-\varepsilon$ est d’ordre au plus $(\ln n)^{-r/(r-1)}$ à $r,\varepsilon$ fixés. »
- **Forme d’obstacle levé** — Il fallait mesurer l’intervalle de densités sur lequel change la probabilité de la propriété. — ancrage : « La largeur $p_{1-\varepsilon}-p_\varepsilon$ mesure de combien on doit augmenter $p$ pour passer d’une propriété rare à une propriété fréquente. »
- **Ce que l’outil ne donne pas** — Une estimation de largeur ne situe pas la transition d’une propriété donnée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 (p. 8) et de M2 (p. 10), ainsi que les renvois des deux preuves, de l’estimation des faibles degrés à l’intégration de l’influence. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/hypergraph-influences.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Aline Bonami, [Étude des coefficients de Fourier des fonctions de Lᵖ(G)](https://doi.org/10.5802/aif.357) | 1970 | M2 [1], §2 et M1 [2], §2. Le passage de l’inégalité à deux points au produit contrôle la masse des faibles degrés. | à verser |
| W. Beckner, *Inequalities in Fourier analysis* | 1975 | M1 [1], §2. Antécédent hypercontractif de l’estimation de norme employée dans le lemme sur les faibles degrés. | à verser |
| Jean Bourgain et Gil Kalai, [Influences of variables and threshold intervals under group symmetries](https://doi.org/10.1007/s000390050015) | 1997 | M2 [3], introduction et M1 [4], contexte. Les restrictions et les symétries des coefficients précèdent l’argument par bloc de sommets. | à verser |
| Ehud Friedgut et Gil Kalai, [Every monotone graph property has a sharp threshold](https://doi.org/10.1090/S0002-9939-96-03732-X) | 1996 | M2 [5] et M1 [5], §4. Le lemme 2.2 relie la dérivée de la probabilité et la somme des influences pour les familles croissantes. | à verser |
| Jeff Kahn, Gil Kalai et Nathan Linial, [The influence of variables on Boolean functions](https://doi.org/10.1109/SFCS.1988.21923) | 1988 | M2 [6], §2. L’argument hypercontractif d’influence sert de point de départ à l’estimation sur une loi biaisée. | à verser |
| Esty Kelman, Guy Kindler, Noam Lifshitz, Dor Minzer et Muli Safra, [Towards a proof of the Fourier–entropy conjecture?](https://arxiv.org/abs/1911.10579v2) | 2020 | M2 [7], §3. Le lemme 2.7 de la prépublication donne l’identité de restriction dont M2 redémontre la forme biaisée. | à verser |
| G. A. Margulis, *Probabilistic characteristics of graphs with large connectivity* | 1974 | M1 [8], §4. Source de l’identité qui exprime la dérivée par les influences pivotales avant intégration. | à verser |
| OpenAI, [A Sharp Threshold Bound for Monotone Graph Properties](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf) | 2026 | M1 [9], §§2–3. M1 reprend de M2 la restriction à un bloc et l’estimation de faible degré, puis adapte le calcul des supports aux hyperarêtes. | [[3 - Veille OpenAI Math/openai-math-186\|Fiche 186, M2]] |
| Lucio Russo, [On the critical percolation probabilities](https://doi.org/10.1007/BF00535742) | 1981 | M1 et M2 [10], §4. Le lemme 3 justifie le passage de la variance et des influences à la largeur du seuil. | à verser |

## Résultat

**Verdict.** La borne de seuil s’applique à des triplets tirés indépendamment lorsque chaque triplet impose la même paire de clauses opposées. Les deux manuscrits ne bornent ni le biais cubique des petits circuits ni le temps de décision sur les formules du laboratoire.

## Ce que démontrent les manuscrits

Sur $n$ sommets, on tire chaque arête possible indépendamment avec la même probabilité $p$. Une propriété $f$ vaut 0 ou 1 et sa valeur est conservée sous toute permutation des sommets. Une arête est *pivotale* si, les autres arêtes étant fixées, sa présence change la réponse. L’influence totale $I_p(f)$ additionne ces probabilités, sans facteur $p(1-p)$. Pour une propriété croissante non constante, $p_a$ est la première valeur de $p$ pour laquelle sa probabilité atteint $a$. La largeur $p_{1-\varepsilon}-p_\varepsilon$ mesure de combien on doit augmenter $p$ pour passer d’une propriété rare à une propriété fréquente. [M1, p. 1, introduction et théorème 1.1]

**M2 · Graphes simples.** L’entrée comporte $\binom n2$ bits. Pour tout entier $n\ge2$ et tout $0<p<1$, on a $\operatorname{Var}_p(f)\le 2^{17}I_p(f)/(\ln n)^2$, y compris pour une propriété non monotone. Si la propriété est croissante et non constante, pour tout $0<\varepsilon<1/2$, la largeur est au plus $2^{19}\ln(1/(2\varepsilon))/(\ln n)^2$. La monotonie intervient lorsque la dérivée de la probabilité est identifiée à l’influence totale. Cette borne sur la largeur laisse ouverte la position du seuil pour la propriété choisie. [M2, p. 1, théorème 1.1] [M2, p. 2, théorème 1.2] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Sharp-Threshold-Bound-for-Monotone-Graph-Properties-September-25-2026/paper.pdf)

**M1 · Hypergraphes simples.** Chaque arête réunit exactement $r$ sommets distincts. Pour tout entier fixé $r\ge3$, il existe une constante finie $C_r$ telle que, pour tout $n\ge r$, tout $0<p<1$ et toute propriété sur les $\binom nr$ bits d’arêtes, on a

$$
\operatorname{Var}_p(f)\le \frac{C_r I_p(f)}{(\ln n)^{r/(r-1)}}.
$$

La constante dépend seulement de $r$. Pour une propriété croissante non constante et tout $0<\varepsilon<1/2$, la largeur est au plus $2C_r\ln((1-\varepsilon)/\varepsilon)/(\ln n)^{r/(r-1)}$. M1 reprend la restriction de M2 à un bloc de sommets. Une fois fixées les arêtes entièrement extérieures au bloc, les permutations internes au bloc conservent la propriété restreinte. L’extension du calcul des degrés aux hyperarêtes donne l’exposant $3/2$ pour les triplets. [M1, p. 1, théorème 1.1] [M1, p. 5, lemme 3.2] [M1, p. 7, corollaire 4.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-influence-bound-for-hypergraph-properties-October-5-2026/hypergraph-influences.pdf)

## Petits circuits · Quelle loi porte l’influence ?

**Fait du laboratoire.** Le cycle 22 tire uniformément une *fonction distincte* de $n$ entrées calculable avec au plus $M$ portes. Il demande si le coefficient de $x_1x_2x_3$ vaut 1 avec une fréquence proche de $1/2$ au budget prescrit, à des longueurs arbitrairement grandes. Ce coefficient est la parité de huit valeurs de la table. Le cycle 27 demande un solde signé entre deux orientations du passage de $M$ à $M+1$ portes sous la transformation $F\mapsto F\oplus x_1x_2x_3$. [Énoncé de CYC-0022](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [Bilan de CYC-0027](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md)

**Contrôle de transfert.** À quatre entrées et au plus une porte, j’ai énuméré les 70 fonctions distinctes. Chacune dépend d’au plus deux entrées, donc aucune n’a le coefficient cubique considéré. Parmi les $2^{16}=65\,536$ tables à bits indépendants et équitables, exactement $32\,768$ l’ont. Retourner une des huit cases apparie les deux classes. Même au repère de 52 entrées et 104 portes, le cycle 22 majore la taille de la boule par $2^{1943}$, tandis que des bits de table indépendants de biais commun $0<p<1$ donnent une probabilité positive à chacune des $2^{2^{52}}$ tables. En outre, au cycle 27 le changement de fonction retourne $2^{n-3}$ cases à la fois, et le solde distingue les deux sens du passage. L’influence des manuscrits compte les basculements d’une seule arête dans les deux sens réunis. Le contrôle à quatre entrées est hors du calendrier du cycle 22. [Majorant à 104 portes](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md) · [Relevé fini de CYC-0022](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

## Ajout de clauses · Un transfert exact et sa limite

**Fait du laboratoire.** Dans le cycle 29, chaque fenêtre de trois variables d’un cercle porte une clause toute positive et sa clause toute négative. Ensemble, elles interdisent les deux affectations constantes. Le solveur retrouve le cercle et décide la formule en $O(2^t\,\mathrm{poly}(L))$ pour $t$ clauses signées supplémentaires et une entrée de longueur $L$. Il traite chaque entrée promise, y compris les ajouts adverses. [Démonstration de CYC-0029](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md)

**Inférence de transfert.** Prenons les mêmes paires de clauses et tirons indépendamment chaque triplet possible avec probabilité $p$, sans cercle imposé. Une formule est insatisfaisable exactement quand on ne peut colorier ses variables de deux couleurs en évitant tout triplet monochrome. Cette propriété croît par ajout d’arêtes et respecte toute permutation des sommets. Dès $n\ge5$, elle est non constante, donc M1 borne la largeur de son seuil. À cinq variables, les dix triplets réunis sont insatisfaisables car une couleur occupe au moins trois places. Dès qu’un triplet manque, on peut lui attribuer une couleur et donner l’autre aux deux variables restantes. La probabilité d’insatisfaisabilité est donc exactement $p^{10}$. Pour $\varepsilon=1/4$, la largeur vaut $(3/4)^{1/10}-(1/4)^{1/10}\simeq0{,}1011$.

Dans CYC-0029, le cercle est garanti, les ajouts peuvent porter des signes différents sur le même support et aucune loi de tirage n’est imposée. Identifier une clause signée à son seul triplet perd la contrainte qu’elle impose. Même dans le modèle aléatoire où M1 s’applique, la largeur calculée mesure une variation de probabilité et ne fournit pas le coût de résolution d’une formule donnée.

**Portée des contrôles.** Lecture des textes paginés de M1 (8 pages) et M2 (10 pages), puis contre-lecture des hypothèses de symétrie, de la loi produit et du sens des inégalités. Les deux théorèmes principaux de M2, sa figure 1 et les énoncés de M1 aux pages 1 et 7 ont été relus sur des extraits des PDF rendus à 200 dpi. Pour le test à cinq variables, j’ai aussi énuméré les $2^{10}$ choix de triplets et les 32 affectations. Les deux titres sont absents de l’index Lean fourni à la révision citée. Cette lecture individuelle et ces calculs finis n’incluent ni compilation Lean ni audit indépendant des démonstrations.

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-186/README.md`](../../../fiches/openai-math-186/README.md)
