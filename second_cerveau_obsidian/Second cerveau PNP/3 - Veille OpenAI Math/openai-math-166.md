---
aliases:
  - "Famille 166 · Combien de distances différentes impose un ensemble de points ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-166/README.md"
---

# Famille 166 · Combien de distances différentes impose un ensemble de points ?

Statut — Prépublication de géométrie. Appui circonscrit à la vérification d’un mot absent dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — distances euclidiennes, conjecture d’Erdős, polynôme séparateur, distance de Hamming, omission unique  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Combien de longueurs différentes doit-on trouver parmi les paires d’un grand ensemble de points en dimension fixée ?** Pour $n$ points distincts en dimension fixée $d\ge3$, le nombre de longueurs est au moins $c_d n^{2/d}$, où $c_d>0$ dépend seulement de la dimension. Une grille montre que cet exposant est optimal.

**Comment séparer algébriquement un seul mot sur le cube pour certifier une réparation de support ?** La distance euclidienne au carré au mot cible est sa distance de Hamming. Un polynôme de cette distance peut valoir un en zéro et s’annuler pour toutes les distances entières de 1 à k.

**Pourquoi la minoration par Cauchy–Schwarz des collisions géométriques ne contrôle-t-elle pas le biais cubique recherché ?** Elle donne une borne inférieure sur la somme des carrés des masses. Le cycle demande une borne supérieure sur l’excès de collision de la loi des profils dans toute la boule.

## En mots simples

Plusieurs paires de points peuvent avoir la même longueur. Si les longueurs devenaient trop rares, ces répétitions forceraient de nombreuses rencontres entre des espaces associés aux paires. On en prélève une partie et on compte les conditions qu’elle impose à un polynôme. Les deux façons de compter donnent alors des bornes incompatibles. Les grilles montrent jusqu’où on pouvait espérer faire monter la borne.

## Résultat du manuscrit

Huit points forment 28 paires, mais plusieurs paires peuvent avoir la même longueur. Sur les huit sommets du cube unité, j’ai compté 12 paires à distance 1, 12 à distance $\sqrt 2$ et 4 à distance $\sqrt 3$. Le problème d’Erdős demande combien de longueurs différentes on est obligé de conserver quand le nombre de points augmente.

M1, unique manuscrit de la famille, énonce que pour chaque entier fixé $d\ge3$, il existe $c_d>0$ tel que, pour tout ensemble $P$ de $n\ge2$ points distincts de $\mathbb R^d$, l’ensemble $\Delta(P)$ des longueurs entre deux points différents vérifie $|\Delta(P)|\ge c_d n^{2/d}$. La constante dépend seulement de la dimension. La grille de côté $t$ compte $n=t^d$ points et ses distances au carré sont des entiers de 1 à $d(t-1)^2$. Elle montre que l’exposant est optimal. La borne porte sur toutes les paires du nuage prises ensemble. [M1, p. 1, théorème 1.1]

La preuve suppose une suite de nuages où le nombre de longueurs devient négligeable devant $n^{2/d}$. Elle sélectionne des paires dont les directions permettent l’interpolation à chaque extrémité. Les longueurs répétées donnent alors de nombreuses intersections entre sous-espaces affines. Un échantillon doit à la fois imposer moins de conditions polynomiales que la famille entière et rencontrer trop de voisins de chaque sous-espace pour qu’un polynôme les sépare. Les deux estimations de rang se contredisent. [M1, p. 3–5 et 13, proposition 2.6] [Manuscrit du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire les longueurs répétées en intersections de sous-espaces affines et comparer deux estimations de rang.
- **Sphère d’accueil** — algèbre
- **Outil** — Échantillonner des sous-espaces et comparer les conditions imposées aux polynômes par l’échantillon et ses voisins. — ancrage : « Un échantillon doit à la fois imposer moins de conditions polynomiales que la famille entière et rencontrer trop de voisins de chaque sous-espace pour qu’un polynôme les sépare. »
- **Hypothèse qui rend l’outil applicable** — Le nuage est composé de points distincts en dimension réelle fixée au moins égale à trois. — ancrage : « M1, unique manuscrit de la famille, énonce que pour chaque entier fixé $d\ge3$, il existe $c_d>0$ tel que, pour tout ensemble $P$ de $n\ge2$ points distincts de $\mathbb R^d$, l’ensemble $\Delta(P)$ des longueurs entre deux points différents vérifie $|\Delta(P)|\ge c_d n^{2/d}$. »
- **Forme d’obstacle levé** — Exclure les nuages où trop de longueurs se répètent en opposant deux bornes de rang. — ancrage : « Un échantillon doit à la fois imposer moins de conditions polynomiales que la famille entière et rencontrer trop de voisins de chaque sous-espace pour qu’un polynôme les sépare. Les deux estimations de rang se contredisent. »
- **Ce que l’outil ne donne pas** — Une majoration des fréquences dans une population de circuits à partir du comptage géométrique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf) et les renvois dans sa démonstration. Les 21 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-166-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sam Bardwell-Evans et Adam Sheffer, *A reduction for the distinct distances problem in ℝᵈ* | 2019 | [M1 réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf#page=11) · P. 11, identification des sous-espaces affines associés aux paires avant la section générique. | à verser |
| Marc Chardin, *Une majoration de la fonction de Hilbert et ses conséquences pour l’interpolation algébrique* | 1989 | [M1 réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf#page=17) · P. 17, majoration de la fonction de Hilbert des composantes. | à verser |
| Larry Guth et Nets Hawk Katz, *On the Erdős distinct distances problem in the plane* | 2015 | [M1 réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf#page=2) · P. 2 et 67, cas plan initial de la récurrence et borne sur les droites riches. L’annexe B reprend le partitionnement et la réduction de degré. | à verser |
| Jonathan Tidor, Hung-Hsun Hans Yu et Dmitrii Zakharov, *The Erdős distinct distances problem in ℝ³* | 2026 | [M1 réf. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf#page=2) · P. 2, 32, 62 et 75, familles de mouvements rigides, analyse des courbes projetées et stratégie des variétés réglées adaptées à la dimension fixée. | à verser |
| Miguel N. Walsh, *The polynomial method over varieties* | 2020 | [M1 réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026/paper.pdf#page=75) · Annexe A, p. 75, intersections complètes approchées et degrés partiels, avec preuve des formes utilisées. | à verser |

## Un certificat pour le mot absent de CYC-0013

**Fait du manuscrit.** Sur tout nuage réel fini $P$, le lemme 3.1 construit, pour chaque $z\in P$, un polynôme $s_z$ de degré au plus $2|\Delta(P)|$ qui vaut 1 en $z$ et 0 en chaque autre point du nuage. On multiplie les facteurs $1-\|x-z\|^2/\rho^2$ pour les distances positives $\rho\in\Delta(P)$. En $z$ chaque facteur vaut 1. En tout autre point, l’un des facteurs s’annule. [M1, p. 15, lemme 3.1]

**Fait du laboratoire.** Les agents reçoivent une formule et ses ports visibles. Ils calculent le support $R$ des mots qui admettent une extension, chaque mot compté une seule fois. Pour un modèle de parité gardée $T$, ils cherchent un mot $z$ tel que le rétablir dans $R$ redonne exactement $T$. Le détecteur compare des diagrammes binaires et vérifie l’égalité après réparation. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Preuve et coût de la comparaison](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Transfert.** Prenons pour nuage le cube entier des $k$ ports. La distance euclidienne au carré y est le nombre $h(x,z)$ de bits différents. Le séparateur du manuscrit s’écrit donc

$$
s_z(x)=\prod_{j=1}^{k}\left(1-\frac{h(x,z)}{j}\right).
$$

Une fois un candidat $z\in T$ proposé, l’omission unique équivaut à l’identité $\mathbf{1}_T(x)-\mathbf{1}_R(x)=s_z(x)$ pour **tout** mot $x$ du cube. Elle contrôle aussi les intrus, pour lesquels le membre de gauche vaut $-1$. Les marges déjà calculées par les agents proposent le candidat sous l’hypothèse d’un trou. Si $m_i(U)$ compte les 1 moins les 0 au port $i$ dans $U$, alors $m_i(T)-m_i(R)=2z_i-1$ sous cette hypothèse. Cette étape de localisation vient des comptages du cycle. Le lemme donne l’expression algébrique du contrôle final.

**Essai et contre-épreuve.** J’ai projeté par énumération les 19 premières clauses du témoin historique sur les ports 1 à 4. On retrouve 12 mots et les marges $(0,0,0,4)$. Pour chacune des 12 omissions possibles, le produit ci-dessus coïncide avec la différence des indicatrices sur les 16 mots du cube. Par exemple, retirer 1010 donne les marges $(-1,1,-1,5)$. Les distances au carré entre mots admis prennent toujours les quatre valeurs 1, 2, 3, 4 après ce retrait. La liste des longueurs seule laisse donc passer l’omission. Autre test, retirer 0000 et 1011 et ajouter l’intrus 0010 donne 11 mots et les mêmes marges $(-1,1,1,3)$ que le retrait isolé de 1001. L’identité échoue en 0010, où ses deux membres valent $-1$ et 0. [Bloc de clauses utilisé](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Essais d’origine du laboratoire](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

## Autre rapprochement et portée

Dans M1, si $s_\rho$ compte les paires sélectionnées de longueur $\rho$, le graphe des coïncidences a $2\sum_\rho s_\rho^2$ arêtes. Le facteur 2 compte les deux appariements des extrémités. Cauchy–Schwarz **minore** ce nombre. Dans CYC-0017, les agents comptent aussi les collisions par carrés d’effectifs. Pour deux tirages indépendants avec remise et $K$ empreintes possibles de probabilités $p_y$, ils cherchent à **majorer** $X=K\sum_y p_y^2-1$ par $1/16$ aux longueurs prescrites. La minoration donne seulement $X\ge0$. Les contraintes géométriques sur les paires de points du manuscrit ne fournissent aucune borne supérieure sur les fréquences des empreintes de circuits. [M1, p. 10, équation (2.4)] [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

**Verdict.** Le séparateur du lemme 3.1 donne un certificat algébrique exact pour l’étape de réparation déjà établie dans CYC-0013. Vérifier ce certificat sur le cube par énumération coûte $2^k$ évaluations. Aucun gain sur les diagrammes du cycle ni sur leur construction depuis les clauses n’est établi.

**Contrôles de lecture.** Lecture ciblée du texte paginé d’un PDF de 103 pages, avec vérification visuelle à 200 dpi du théorème p. 1, du comptage p. 10 et du séparateur p. 15. Le test sur quatre ports a utilisé les valeurs rationnelles exactes. L’index Lean fourni pour cette révision ne répertorie pas ce manuscrit. La démonstration géométrique complète et ses annexes n’ont pas fait l’objet d’un audit indépendant dans cette lecture. Aucune compilation Lean locale.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-166/README.md`](../../../fiches/openai-math-166/README.md)
