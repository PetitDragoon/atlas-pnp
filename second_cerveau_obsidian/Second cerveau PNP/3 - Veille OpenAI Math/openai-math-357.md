---
aliases:
  - "Famille 357 · Des coordonnées autour de chaque point régulier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-357/README.md"
---

# Famille 357 · Des coordonnées autour de chaque point régulier

Statut — Appui de méthode au calcul spectral de CYC-0022, déjà établi dans ce cycle.  
Relevé — 2026-11-28  
Mots-clés — coordonnées bi-lipschitziennes, courbure de Ricci, opérateur d’Euler, cube booléen, influence totale  
Concepts — transfert, borne, uniforme
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Peut-on représenter tout un voisinage sur une seule carte en contrôlant les distances entre deux points quelconques quand tous les grossissements au centre deviennent plats ?** Dans un espace non effondré satisfaisant la condition de courbure et de dimension du manuscrit, on obtient une carte autour de chaque point régulier. La distorsion ne dépend que de la dimension, tandis que le rayon peut varier d’un point à l’autre.

**Qu’est-ce qui est uniforme dans les cartes autour des points réguliers d’un espace RCD non effondré ?** En dimension n fixée, la constante bi-lipschitzienne ne dépend que de n. Le rayon de la carte peut dépendre de l’espace et du point.

**Pourquoi le degré de chaque monôme intervient-il dans l’influence totale sur le cube ?** L’opérateur d’Euler multiplie un monôme de Walsh par son degré. Par orthogonalité, la somme des coefficients au carré pondérés par le degré est la somme des probabilités de basculement.

## En mots simples

Autour d’un point, chaque vue prise de suffisamment près ressemble à un morceau d’espace plat. Une carte doit pourtant situer deux points voisins l’un de l’autre, même quand tous deux sont loin du centre à l’échelle de leur séparation. La preuve suit les changements de coordonnées dans chaque direction à mesure que l’on change d’échelle. Les erreurs accumulées restent assez petites pour contrôler à la fois les distances agrandies et les distances raccourcies. La taille du voisinage couvert peut varier.

## Ce que démontre le manuscrit

À force de grossir l’espace autour d’un point, on peut voir apparaître un espace euclidien. Peut-on alors dessiner **tout un voisinage** sur une même carte, en contrôlant la distance entre deux points quelconques du voisinage ? M1, seul manuscrit de la famille, répond sous une hypothèse de courbure et de dimension. [M1, p. 1, théorème 1.1] [Manuscrit d’OpenAI, 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf)

Pour tout entier $n\ge 2$, il existe $L_n\ge 1$ qui convient pour tout réel $K$ et tout espace $\mathrm{RCD}(K,n)$ non effondré. La condition impose une borne inférieure de courbure de Ricci au sens synthétique, une énergie de Cheeger quadratique et, ici, une mesure de référence égale à la mesure de Hausdorff $\mathcal H_d^n$. Soit $p$ un point dont **toutes** les tangentes pointées au sens de Gromov–Hausdorff sont isométriques à l’espace euclidien pointé de dimension $n$. Il existe un voisinage ouvert $U$ de $p$, un ouvert $V$ de $\mathbb R^n$ et un homéomorphisme $F:U\to V$ tels que, pour tous $x,z\in U$,

$$
L_n^{-1}d(x,z)\le |F(x)-F(z)|\le L_n d(x,z).
$$

La distance $d$ est celle de l’espace ambiant. Le rayon disponible dépend de l’espace et du point. L’union des domaines de cartes contient tous les points réguliers et son complément est de mesure nulle. Cet ouvert peut aussi contenir des points singuliers. Le paramètre $n$ est une dimension géométrique. L’énoncé ne fixe ni encodage fini de l’espace ni coût de calcul d’une carte. [M1, p. 1, théorème 1.1 et corollaire 1.2 ; p. 2, première phrase ; p. 41, fin de la preuve]

## Ce qui a débloqué

- **Familles** — approximation, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Les différences de coordonnées se comparent à chaque échelle. La sommabilité des erreurs dans chaque direction permet de passer à une carte limite.
- **Sphère d’accueil** — analyse
- **Outil** — Un contrôle directionnel par des erreurs sommables règle les changements de coordonnées d’une échelle à l’autre. — ancrage : « Pour contrôler les différences de coordonnées à toutes les échelles, les auteurs bornent dans chaque direction l’effet d’une forme quadratique par des erreurs sommables [M1, p. 30, proposition 4.10]. »
- **Hypothèse qui rend l’outil applicable** — Le point est régulier au sens où toutes ses tangentes sont euclidiennes, dans le cadre non effondré du théorème. — ancrage : « Soit $p$ un point dont **toutes** les tangentes pointées au sens de Gromov–Hausdorff sont isométriques à l’espace euclidien pointé de dimension $n$. »
- **Forme d’obstacle levé** — Il faut contrôler les distances entre toutes les paires dans un voisinage, y compris loin du centre à l’échelle de leur séparation. — ancrage : « Une carte doit pourtant situer deux points voisins l’un de l’autre, même quand tous deux sont loin du centre à l’échelle de leur séparation. »
- **Ce que l’outil ne donne pas** — Le calcul par degrés sur le cube exprime l’influence une fois les coefficients connus.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Un passage de la preuve qui se transporte

**Dans M1.** Pour contrôler les différences de coordonnées à toutes les échelles, les auteurs bornent dans chaque direction l’effet d’une forme quadratique par des erreurs sommables [M1, p. 30, proposition 4.10]. La preuve immédiatement précédente analyse une fonction harmonique limite $w$ sur une boule euclidienne. L’équation (4.45) impose que $(X\cdot\nabla-1)w$ soit affine, où $X$ est le vecteur position. Or cet opérateur multiplie chaque terme homogène de degré $j$ de la série de Taylor par $j-1$. Tous les termes de degré au moins deux doivent donc s’annuler. L’orthogonalité de $w$ aux fonctions affines contredit alors sa norme égale à un. [M1, p. 30, fin de la preuve du lemme 4.9]

**Dans le laboratoire.** Pour une fonction booléenne $f$ de $n\ge4$ entrées, le cycle 22 prend la parité de ses quatre restrictions aux deux premiers bits et code le résultat par un signe $h$ sur les $d=n-2$ autres bits. L’influence totale de cette parité est le nombre moyen de directions dans lesquelles une bascule change le signe. L’équipe B l’exprime comme un premier moment spectral. Pour obtenir le biais cubique, elle moyenne ensuite cette quantité sur les **fonctions distinctes** réalisables dans le budget de portes. [Calcul de l’équipe B](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0022.md) · [Bilan de CYC-0022](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Transfert vérifiable.** On peut reprendre exactement l’action de $X\cdot\nabla$ par degré. Écrivons les coordonnées du cube comme des signes $s_i\in\{-1,1\}$ et prolongeons $h$ par son unique polynôme multilinéaire réel $P(s)=\sum_S a_S\prod_{i\in S}s_i$. Pour chaque monôme, $N=s\cdot\nabla$ multiplie par $|S|$. De plus, si $s^{(i)}$ s’obtient en retournant le signe $i$, la multilinéarité donne $s_i\partial_i P(s)=(h(s)-h(s^{(i)}))/2$. Multiplions par $h(s)$, puis moyennons uniformément sur les sommets. L’orthogonalité des monômes en signes donne d’un côté, et le comptage des bascules de l’autre,

$$
\sum_S |S|a_S^2=\mathbb E_s[h(s)NP(s)]
=\sum_{i=1}^d\Pr_s[h(s)\ne h(s^{(i)})].
$$

**Contrôle fini.** Sur trois signes, prenons $h=-1$ lorsque les deux premiers valent $-1$, et $h=1$ ailleurs. L’énumération des huit sommets donne $P=(1+s_1+s_2-s_1s_2)/2$. Le membre spectral vaut $(1+1+2)/4=1$. Les trois probabilités de bascule valent respectivement $1/2$, $1/2$ et $0$, soit également $1$.

**Verdict.** Le calcul par degrés de M1 fournit une seconde dérivation de l’identité d’influence de CYC-0022. Il manque toujours une estimation de la répartition des degrés dans la boule de fonctions de petit circuit. Le théorème géométrique ne donne pas ces poids.

**Portée de la lecture.** Lecture ciblée du texte paginé, en particulier des pages PDF 1–4, 30, 32 et 39–41. Vérification sur les images originales des pages 1 et 30 de l’encadrement bilatéral, de l’équation (4.45) et du sens de l’estimation (4.46). Contre-lecture des quantificateurs et calcul exact sur huit sommets par le même lecteur. La lecture ne constitue pas un audit indépendant des 43 pages. Aucune compilation Lean effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 41–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bi-Lipschitz-Coordinates-at-Regular-Points-of-Noncollapsed-RCD-Spaces-September-25-2026/paper.pdf#page=41) et les passages où chaque travail intervient.

Le tableau retient 3 travaux décisifs. Le [relevé complet des 20 travaux](../../../laboratoire/02_LITERATURE/coordonnees-points-reguliers-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jeff Cheeger, Wenshuai Jiang et Aaron Naber, [*Rectifiability of singular sets of noncollapsed limit spaces with Ricci curvature bounded below*](https://arxiv.org/abs/1805.07988v1) | 2021 | M1, réf. 7, p. 7,10. La normalisation par les matrices de Gram de la chaleur et le télescopage quadratique servent à comparer les échelles. | à verser |
| Guido De Philippis et Nicola Gigli, [*Non-collapsed spaces with Ricci curvature bounded from below*](https://arxiv.org/abs/1708.02060v3) | 2018 | M1, réf. 12, p. 2,21. La convergence des volumes, la rigidité et l’identité de trace donnent les contrôles propres à la dimension non effondrée. | à verser |
| Allen Hatcher, [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf) | 2002 | M1, réf. 19, p. 41. L’invariance du domaine assure que l’image de la carte injective est ouverte. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-357/README.md`](../../../fiches/openai-math-357/README.md)
