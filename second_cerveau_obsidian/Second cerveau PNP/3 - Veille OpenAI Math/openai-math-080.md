---
aliases:
  - "Famille 080 · Le seuil exact de régularité pour la convergence de Schrödinger"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-080/README.md"
---

# Famille 080 · Le seuil exact de régularité pour la convergence de Schrödinger

Statut — Appui à une étape établie de CYC-0017 et reprise dans CYC-0022  
Relevé — 2026-11-28  
Mots-clés — Schrödinger, régularisation gaussienne, arbre binaire, collision de profils, biais cubique  
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Peut-on retrouver la valeur initiale d’une onde en presque chaque point quand sa régularité atteint exactement le seuil nécessaire ?** Au seuil, les deux manuscrits retirent d’abord le lissage uniformément pour tous les temps strictement compris entre zéro et un. En presque chaque point, l’onde ainsi obtenue se prolonge continûment au temps zéro par la valeur moyenne limite de la donnée initiale. Le bilan des masses sur l’arbre utilise un exposant strictement supérieur à un grâce à l’estimation aux temps courts.

**Comment le déséquilibre d’un coefficient cubique borne-t-il l’excès de collision du profil entier ?** Sur l’arbre des préfixes, la variation du potentiel quadratique se décompose en carrés de déséquilibres. Pour k coordonnées de même loi et une probabilité q de valoir un, on obtient X au moins égal à k(1−2q)².

**Quand un coefficient isolé suffit-il à écarter le certificat de collision ?** Si k(1−2q)² dépasse 1/16, le seuil de C-169 échoue à cette taille. Appliquer le test exige la fréquence sous la loi de toute la boule de circuits.

## En mots simples

Les oscillations les plus rapides peuvent masquer la valeur initiale de l’onde. Il faut choisir les mêmes points de l’espace pour tous les instants considérés. On découpe le temps de la même façon pour toutes les fréquences. À chaque partage, on mesure la masse de la partie la moins chargée. Les termes intérieurs s’annulent quand on additionne les coûts, ce qui empêche leur accumulation au fil des partages.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — équations et dynamique
- **Transformation** — Ramener la sommation des bandes de fréquences à un bilan de masses sur un seul arbre du temps.
- **Sphère d’accueil** — analyse
- **Outil** — Un découpage binaire commun à toutes les bandes et un seul choix de mesure. — ancrage : « Toutes les bandes de fréquences utilisent un même découpage binaire du temps et une même mesure. »
- **Hypothèse qui rend l’outil applicable** — L’exposant du bilan des masses est strictement supérieur à un grâce à l’estimation sur les temps courts. — ancrage : « Le bilan des masses sur l’arbre utilise un exposant strictement supérieur à un grâce à l’estimation aux temps courts. »
- **Forme d’obstacle levé** — Il fallait sommer les coûts aux différents niveaux sans dépendre de la profondeur. — ancrage : « On borne ainsi la somme des puissances des masses des enfants les moins lourds, indépendamment de la profondeur. »
- **Ce que l’outil ne donne pas** — Le télescopage donne une condition sur le biais d’un coefficient. Il faut encore mesurer ce biais dans la population entière.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Le calcul de masse sur un arbre binaire commun fournit une autre démonstration du test de biais du laboratoire. Un déséquilibre assez grand sur un seul coefficient suffit à écarter le certificat de collision à la taille considérée. La fréquence de ce coefficient dans la boule de circuits au budget demandé reste à déterminer.

## Ce que démontrent les prépublications

Quand une onde libre évolue pendant un temps très court, retrouve-t-on sa valeur initiale en presque chaque point de l’espace ? Les hautes fréquences rendent la question délicate. L’exposant de Sobolev $s$ mesure la régularité imposée à la donnée initiale $f$ en pondérant son énergie aux hautes fréquences. L’entrée des deux théorèmes est une fonction sur l’espace continu, sans taille finie d’encodage spécifiée.

**M1, le plan.** Pour tout $f\in H^{1/3}(\mathbb R^2)$, il existe un ensemble $E_f$ de pleine mesure tel que, pour chaque $x\in E_f$, on peut d’abord retirer le lissage gaussien de paramètre $a>0$ en faisant tendre $a$ vers zéro. Cette limite existe uniformément pour les temps réels $0<t<1$. L’évolution obtenue se prolonge continûment en temps sur $[0,1)$ et vaut en zéro $f^*(x)$, la limite des moyennes de $f$ autour de $x$. Le même ensemble $E_f$ convient à tous ces temps. Le résultat maximal employé contrôle l’intégrale locale du supremum temporel, en norme $L^1$ [M1, p. 2, théorème 1.1 et formule (1.1) · p. 77, théorème 9.6]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf)

**M2, les dimensions supérieures.** Pour chaque entier fixé $d\ge3$ et toute fonction complexe $f\in H^{d/(2(d+1))}(\mathbb R^d)$, le théorème donne le même ordre de limites sur un ensemble de pleine mesure de points de Lebesgue de $f$. Pour chaque tel $x$, la convergence lorsque $a\downarrow0$ est uniforme sur $0<t<1$, et la limite se prolonge continûment par $f^*(x)$ en zéro. L’égalité au seuil vaut, par exemple, pour $s=3/8$ en dimension trois. M2 reprend de M1 des lemmes sur les profils d’information et l’arbre du temps. Il démontre les estimations de projection et de courbure nécessaires en dimension supérieure. Les auteurs rappellent que le contre-exemple antérieur de Bourgain impose $s\ge d/(2(d+1))$ pour $d\ge2$ [M2, p. 2, définition de $s_n$ · p. 3, théorème 1.1 et §1.1 · p. 4, §1.2]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf)

## Le calcul commun aux manuscrits

Toutes les bandes de fréquences utilisent un même découpage binaire du temps et une même mesure. Un intervalle de masse $a+b$ a deux enfants de masses $a\ge b\ge0$. Pour $\alpha=3/2-1/p>1$, où $p>2$ vient de l’estimation sur les temps courts, les auteurs utilisent

$$
(a+b)^\alpha-a^\alpha-b^\alpha\ \ge\ (2^\alpha-2)b^\alpha.
$$

En additionnant sur les parents, la contribution d’un intervalle intérieur s’annule avec celle du même intervalle compté comme enfant. On borne ainsi la somme des puissances des masses des enfants les moins lourds, indépendamment de la profondeur. Au cas limite $p=2$, le facteur $2^\alpha-2$ s’annule [M1, p. 76, lemme 9.4 · p. 77, (9.15) et remarque 9.5 · M2, p. 91, (8.9) et (8.11)].

## Le test du laboratoire et sa traduction

**Fait du laboratoire.** CYC-0017 tire indépendamment, avec remise, deux fonctions uniformes parmi les fonctions booléennes distinctes de $n$ variables calculables avec au plus $m$ portes binaires. Chaque fonction donne un mot $Y$ formé de $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques. Le cycle cherche à borner $X=2^k\Pr[Y(F)=Y(G)]-1$ par $1/16$. Les coordonnées sont de même loi par permutation des variables concernées. En notant $q$ la probabilité qu’une coordonnée vaille un, le laboratoire a déjà établi $X\ge k(1-2q)^2$. Cette implication motive CYC-0022. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Énoncé de CYC-0022](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md)

**Inférence de transfert.** Remplaçons les intervalles temporels par les préfixes du mot $Y$. La masse $p_u$ d’un préfixe $u$ est sa probabilité dans la boule entière et vérifie $p_u=p_{u0}+p_{u1}$. On reprend le télescopage du manuscrit avec le potentiel quadratique normalisé qu’impose le comptage des collisions. À la profondeur $j$, posons $Z_j=2^j\sum_{|u|=j}p_u^2-1$. Alors $Z_0=0$, $Z_k=X$, et l’identité élémentaire $2(a^2+b^2)-(a+b)^2=(a-b)^2$ donne

$$
Z_{j+1}-Z_j=2^j\sum_{|u|=j}(p_{u0}-p_{u1})^2
\ \ge\ \left(\sum_{|u|=j}(p_{u0}-p_{u1})\right)^2=(1-2q)^2 .
$$

L’inégalité est celle de Cauchy–Schwarz sur les $2^j$ préfixes. En sommant de $j=0$ à $k-1$, on retrouve la borne du laboratoire et la condition nécessaire $|q-1/2|\le1/(8\sqrt{k})$. Une connaissance partielle des comptes permet aussi de rejeter le certificat dès que $Z_j>1/16$. La traduction utilise l’additivité des masses sur le même arbre. Les théorèmes de Schrödinger ne fournissent aucune des masses de la boule de circuits.

**Contrôle numérique.** À $n=52$, $m=3$, la boule entière du laboratoire compte respectivement $585\,888\,416$, $1\,220\,800$ et $333\,200$ fonctions dont le mot complet de 50 bits a le poids zéro, un et deux. Par symétrie, un bit fixé vaut un pour $(1\,220\,800+2\times333\,200)/50=37\,744$ des $587\,442\,416$ fonctions. Ainsi $Z_1=(1-2\times37\,744/587\,442\,416)^2\simeq0{,}999743>1/16$. Le premier bit suffit ici à rejeter le certificat. À la même dimension, le budget du calendrier pour $(c,\beta)=(1,1/4)$ est $m=104$, avec $k=25$ et une condition nécessaire $19/40\le q\le21/40$. Les effectifs à trois portes laissent ouverts ce cas et la question aux longueurs arbitrairement grandes. [Effectifs du contrôle à trois portes](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-contradiction.md) · [Bilan au budget prescrit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Vérifications et limites de lecture.** Lecture ciblée des introductions et des passages sur l’arbre dans les deux textes paginés. Les numéros de pages du PDF sont continus de 1 à 83 pour M1 et de 1 à 96 pour M2. Contrôle sur les pages rendues à 200 dpi de M1 (2, 77) et de M2 (3, 91), avec contre-lecture de l’ordre des limites, du signe et du domaine des exposants. Recalcul rationnel à partir des effectifs publiés et vérification de la formule sur les 255 quadruplets non nuls d’effectifs dans $\{0,1,2,3\}^4$. Les énumérations de circuits et les preuves analytiques complètes n’ont pas été reproduites. Aucun des deux manuscrits repéré dans l’index Lean fourni, aucune compilation locale. Cette lecture et sa contre-passe ont été faites par un lecteur unique, sans audit indépendant. Révision du corpus 3344da59991ed94f9ba711217b29c1d760badfa6.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 81–83](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf#page=81) · [M2, p. 94–96](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=94). Le tableau retient les étapes décisives. [Liste complète des 22 travaux](../../../laboratoire/02_LITERATURE/convergence-ponctuelle-schrodinger-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Xiumin Du et Ruixiang Zhang, *[Sharp L2 estimates of the Schrödinger maximal function in higher dimensions](<https://arxiv.org/abs/1805.02775>)* | 2019 | [M1, p. 8–11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf#page=8) et [M2, p. 47](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=47) : estimation fractale des ondes sur une réunion de cubes à occupation contrôlée. | à verser |
| Weikun He, *[Orthogonal projections of discretized sets](<https://arxiv.org/abs/1710.00795>)* | 2020 | [M1, p. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf#page=19) et [M2, p. 6–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=6) et 60 : borne uniforme sur les projections de grands sous-ensembles discrets. | à verser |
| Larry Guth et Nets Hawk Katz, *[On the Erdős distinct distances problem in the plane](<https://annals.math.princeton.edu/2015/181-1/p02>)* | 2015 | [M1, p. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf#page=25) et [M2, p. 64](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=64) et 78 : partition d’un ensemble fini de points en cellules à effectifs bornés. | à verser |
| M. Christ et A. Kiselev, *[Maximal functions associated to filtrations](<https://doi.org/10.1006/jfan.2000.3687>)* | 2001 | [M1, p. 62](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf#page=62) : découpage binaire de l’énergie d’entrée, adapté aux estimations de type faible sur des sous-mesures. | à verser |
| OpenAI, *[Endpoint convergence for the planar Schrödinger equation](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-convergence-for-the-planar-Schrodinger-equation-September-24-2026/paper.pdf>)* | 2026 | [M2, p. 54–63](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=54) et 90 : lemmes sur les profils d’information et arbre du temps commun aux fréquences. | [[3 - Veille OpenAI Math/openai-math-080\|Fiche 080]] |
| Shalender Singh et Vishnu Priya Singh Parmar, *[Repairing the refined-decoupling proof of the 5/4 planar pinned Falconer theorem](<https://arxiv.org/abs/2608.28711>)* | 2026 | [M2, p. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Endpoint-pointwise-convergence-for-the-Schrodinger-equation-in-higher-dimensions-September-24-2026/paper.pdf#page=4) et 8–9 : contre-exemple entre support et tube compté et schéma de réparation plan, adapté en dimension supérieure. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-080/README.md`](../../../fiches/openai-math-080/README.md)
