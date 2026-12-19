---
aliases:
  - "Famille 349 · Le plus petit volume après l’équateur"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-349/README.md"
---

# Famille 349 · Le plus petit volume après l’équateur

Statut — Lecture ciblée du manuscrit et vérification du bilan de la quatrième coupe de CYC-0023.  
Relevé — 2026-11-28  
Mots-clés — Solomon–Yau, hypersurface minimale, produit de Clifford, stationnarité, glace, flux de coupe  
Concepts — borne, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Peut-il exister une hypersurface minimale fermée dont le volume se situe entre celui de l’équateur et le plus petit des volumes connus au-dessus de lui ?** Sur la sphère ronde, le plus petit produit de Clifford donne déjà une borne atteinte dans chaque dimension au moins deux. Si une immersion connexe non totalement géodésique passait sous cette borne, la preuve en tirerait un contre-exemple de volume encore plus petit que le plus petit contre-exemple.

**Quel est le premier volume possible après celui de l’équateur pour une hypersurface minimale fermée de la sphère ronde ?** Parmi les immersions minimales connexes dont l’image n’est pas totalement géodésique, le plus petit volume est celui du plus petit produit de Clifford de la dimension considérée.

**Comment le bilan d’une rive exclut-il les cinq flèches prescrites sur la quatrième coupe ?** Les contributions des liaisons intérieures s’annulent. Sur les huit liaisons du bord, cinq flèches orientées dans le même sens dépassent les quatre possibles à l’équilibre.

## En mots simples

On connaît une surface de référence et des exemples de volume plus grand. Il faudrait exclure toutes les surfaces dont le volume tomberait dans l’intervalle entre les deux. Si l’une d’elles existait, on pourrait en choisir une de volume minimal parmi les exceptions. Une déformation produirait alors une autre exception de volume strictement moindre.

## Quel volume peut avoir une hypersurface minimale ?

**Fait du manuscrit.** Dans la sphère ronde de rayon un, un équateur a le plus petit volume parmi les hypersurfaces minimales fermées. « Minimale » signifie ici que la courbure moyenne s’annule. Quel est le premier volume possible si l’on exclut l’équateur ? Pour tout entier $m\ge 2$, toute variété lisse $M$ de dimension $m$, compacte, sans bord et connexe, et toute immersion minimale lisse $F:M\to S^{m+1}$ dont l’image n’est pas totalement géodésique, M1 démontre

$$
\operatorname{Vol}(M,F^*g_{\rm round})\ \ge\ a_m
=\min_{1\le k<m}\operatorname{Vol}_m\!\left(S^k(\sqrt{k/m})\times S^{m-k}(\sqrt{(m-k)/m})\right).
$$

Le volume se mesure sur le domaine avec la métrique induite, ce qui compte chaque feuille d’un recouvrement. Le minimum à droite porte sur les $m-1$ choix entiers de $k$. Un produit de Clifford qui réalise ce minimum atteint la borne. Pour $m=2$, il n’y a qu’un choix. Les deux cercles de rayon $1/\sqrt 2$ donnent un tore d’aire $(2\pi/\sqrt 2)^2=2\pi^2$, supérieure à l’aire $4\pi$ de l’équateur. La donnée est une immersion géométrique en dimension arbitraire. L’énoncé ne fixe aucune taille d’encodage en bits. [M1, p. 1, théorème 1.1, unique manuscrit de la famille](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf#page=1)

**Comment la preuve exclut un volume intermédiaire.** Notons $\sigma_m$ le volume de l’équateur. Un point ayant $q$ antécédents force un volume au moins égal à $q\sigma_m$. Comme $a_m<2\sigma_m$, tout contre-exemple serait plongé. Par récurrence sur la dimension, la preuve obtient alors un contre-exemple de plus petit volume $H$ si la classe est non vide. Son indice, qui compte les directions indépendantes de décroissance au second ordre, dépasserait $m+3$. Cette direction supplémentaire permet de déformer une famille d’hypersurfaces. Un argument de min–max et de régularité produit un nouveau contre-exemple de volume au moins $\gamma_m>\sigma_m$ et strictement inférieur à $H$. C’est la contradiction recherchée. [M1, p. 3–5, lemme 2.1 et proposition 2.2, puis p. 29–30, proposition 6.7 et §7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf#page=30)

## Ce qui a débloqué

- **Familles** — contradiction, variations
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Choisir la plus petite exception ramène une inégalité valable pour toutes les immersions à une descente stricte du volume.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Le min–max appliqué à la famille déformée produit un contre-exemple plus petit. — ancrage : « Un argument de min–max et de régularité produit un nouveau contre-exemple de volume au moins $\gamma_m>\sigma_m$ et strictement inférieur à $H$. »
- **Hypothèse qui rend l’outil applicable** — Le plus petit contre-exemple disposerait d’une direction de décroissance supplémentaire. — ancrage : « Son indice, qui compte les directions indépendantes de décroissance au second ordre, dépasserait $m+3$. »
- **Forme d’obstacle levé** — Il faut exclure tout volume intermédiaire, même pour une immersion qui pourrait a priori avoir plusieurs feuilles. — ancrage : « Si une immersion connexe non totalement géodésique passait sous cette borne, la preuve en tirerait un contre-exemple de volume encore plus petit que le plus petit contre-exemple. »
- **Ce que l’outil ne donne pas** — Dans le transfert au réseau, le bilan s’applique une fois la rive choisie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une équation de la preuve retrouve le certificat de la glace

**Fait du manuscrit.** Dans le cas initial de sa récurrence sur les cônes, M1 représente un cône stationnaire de dimension un par des demi-droites de directions unitaires $u_j$, de poids entiers positifs $q_j$. La stationnarité à leur point commun impose $\sum_j q_j u_j=0$. Avec deux directions opposées $u$ et $-u$, cette équation exige deux poids égaux. L’équation d’équilibre seule vaut sans la petite densité qu’exige ensuite la classification des cônes. [M1, p. 28, preuve de la proposition 6.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf#page=28)

**Fait du laboratoire.** En période deux, chaque sommet du réseau de glace reçoit deux flèches et en émet deux. Sur les huit liaisons de bord de la quatrième coupe, cinq flèches prescrites dans le même sens passent la propagation et les six tranches historiques. Le laboratoire a classé exhaustivement ces échecs jusqu’à cinq lectures. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Classification de CYC-0023]]

**Inférence et test.** Additionnons les bilans des sommets du côté choisi de la coupe. Chaque liaison intérieure apparaît une fois entrante et une fois sortante. Sur le bord, codons chaque sortie par $+u$ et chaque entrée par $-u$, où $u$ est un même vecteur unitaire abstrait. On obtient exactement l’équation à deux directions du manuscrit, avec pour poids les nombres de sorties et d’entrées. Cinq sorties et trois liaisons libres donnent pour excédents possibles $2,4,6,8$, tous strictement positifs. La coupe rejette donc ces observations. Le choix de cinq liaisons parmi huit et des deux sens donne $2\binom85=112$ prescriptions. En les soumettant au programme du cycle, j’ai obtenu 112 acceptations du filtre historique et 112 rejets avec la quatrième coupe. [Programme de CYC-0023](../../../experiences/seuil_glace_periode_deux.py)

**Verdict.** L’équilibre des demi-droites fournit une reformulation exacte du certificat de CYC-0023 sur une coupe donnée. La loi des deux entrées et deux sorties justifie déjà ce certificat sur le graphe. Le calcul géométrique ne fournit ni la région à examiner, ni la classification exhaustive, ni une borne de complexité pour SAT.

**Portée des contrôles.** Lecture du texte paginé, vérification visuelle dans le PDF de l’énoncé p. 1, de l’équation des rayons p. 28 et des inégalités finales p. 30. La contre-lecture a porté sur les multiplicités, l’inégalité large du théorème et l’inégalité stricte de la descente. Le test informatique couvre les 112 prescriptions désignées. L’exhaustivité sur les autres masques reste celle du laboratoire. L’index Lean fourni ne contient aucune entrée Solomon–Yau. Cette lecture par un seul lecteur ne constitue ni une compilation locale ni un audit indépendant de la preuve géométrique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 31–32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Solomon-Yau-least-volume-theorem-September-23-2026/paper.pdf#page=31) et les passages où chaque travail intervient.

Le tableau retient 5 travaux décisifs. Le [relevé complet des 26 travaux](../../../laboratoire/02_LITERATURE/volume-hypersurfaces-minimales-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| William K. Allard, [*On the first variation of a varifold*](https://doi.org/10.2307/1970868) | 1972 | M1, réf. 1, p. 26–28. La compacité des varifolds fournit les cônes tangents et la régularité intérieure rend lisse un point de densité un. | à verser |
| Jianquan Ge et Fagui Li, [*Volume gap for minimal submanifolds in spheres*](https://arxiv.org/abs/2210.04654v3) | 2022 | M1, réf. 12, p. 4. La minoration par le nombre de feuilles permet de réduire l’étude aux plongements. | à verser |
| Fernando C. Marques et André Neves, [*Existence of infinitely many minimal hypersurfaces in positive Ricci curvature*](https://arxiv.org/abs/1311.6501v2) | 2017 | M1, réf. 17, p. 13,16. Le choix isopérimétrique et la discrétisation transforment le balayage continu en une suite de min–max. | à verser |
| Oscar Perdomo, [*On the average of the scalar curvature of minimal hypersurfaces of spheres with low stability index*](https://doi.org/10.1215/ijm/1258138398) | 2004 | M1, réf. 22, p. 2,10. L’argument conforme et spectral relie l’intégrale du carré de la seconde forme fondamentale à l’indice. | à verser |
| Jon T. Pitts, [*Existence and Regularity of Minimal Surfaces on Riemannian Manifolds*](https://www.jstor.org/stable/j.ctt7zv66w) | 1981 | M1, réf. 23, p. 16. Le théorème d’intégralité s’applique à la limite du min–max. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-349/README.md`](../../../fiches/openai-math-349/README.md)
