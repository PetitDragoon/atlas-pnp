---
aliases:
  - "Famille 366 · Les fissures de Mumford–Shah dans le plan"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-366/README.md"
---

# Famille 366 · Les fissures de Mumford–Shah dans le plan

Statut — Appui de méthode au contrôle numérique de CYC-0034  
Relevé — 2026-11-28  
Mots-clés — segmentation d’image, fissure plane, gradient, somme par seuils, degré de basculement  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Quelles formes une fissure peut-elle prendre à l’intérieur d’une image plane si aucune modification locale ne diminue l’énergie ?** En grossissant la fissure, la preuve exclut une composante bornée qui pourrait être enlevée sans autre coût. La classification des formes restantes donne des arcs, des pointes et des jonctions de trois arcs à angles égaux.

**Comment décroît l’aire de la zone où le gradient d’un minimiseur plan de Mumford–Shah dépasse t ?** Pour le minimiseur absolu réduit et la donnée bornée de la fiche, elle est majorée localement, hors de la fissure, par une constante fois t⁻⁴.

**Comment les huit seuils de degrés redonnent-ils le solde du cycle 34 ?** Chaque degré j est compté à exactement j seuils. La somme pondérée cumulée vaut 10 496, soit 1 312 après moyenne sur les huit adresses.

## En mots simples

Dessiner un contour a un coût, mais permet à l’image reconstruite de changer brusquement d’un côté à l’autre. Pour savoir quels contours subsistent au meilleur coût, on les regarde à des échelles de plus en plus fines. Si un morceau restait isolé dans la forme limite étudiée, on pourrait le déplacer un peu sans changer sa longueur. L’effet de ces déplacements montre qu’on pourrait aussi le retirer et économiser sa longueur. Cela élimine la forme qui échappait encore au classement.

## Ce qui a débloqué

- **Familles** — variations, contradiction
- **Sphère de départ** — analyse
- **Transformation** — Grossir la fissure puis déplacer une composante isolée pour tester sa compatibilité avec la minimalité.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Faire varier la position du morceau compact et utiliser le minimum de l’interaction harmonique pour forcer sa constance. — ancrage : « La minimalité donne un minimum à une fonction d’interaction harmonique en la translation, ce qui la force à être constante. »
- **Hypothèse qui rend l’outil applicable** — Lorsque le complément de la fissure limite est connexe, une composante bornée fournirait un morceau isolé contenant un arc régulier. — ancrage : « Si le complément de la fissure limite est connexe, une éventuelle composante bornée s’enferme dans un morceau compact de longueur positive, séparé du reste et contenant un arc régulier. »
- **Forme d’obstacle levé** — Écarter le morceau de longueur positive dont la suppression ferait gagner de l’énergie. — ancrage : « On pourrait alors enlever le morceau et économiser sa longueur, en contradiction avec la minimalité. »
- **Ce que l’outil ne donne pas** — Le passage par les seuils vérifie un calcul fini dans le laboratoire. Le signe des poids empêche d’y appliquer la décroissance des aires du manuscrit.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Dans le modèle de segmentation de Mumford–Shah, une image reconstruite $u$ peut sauter à travers un ensemble $K$ de contours. L’énergie additionne trois coûts qui se concurrencent, la variation quadratique de $u$ hors des contours, leur longueur, et l’écart quadratique à l’image donnée $g$. La question est de savoir quelles formes peuvent effectivement prendre les contours lorsque toute modification dans une région intérieure augmente ou conserve l’énergie. Les données sont continues au sens du modèle mathématique, avec une image $g$ mesurable et essentiellement bornée. L’énoncé ne fixe ni un nombre de pixels ni une précision numérique. [M1, p. 2, équations (1.1)–(1.3)]

Dans tout domaine lipschitzien borné $\Omega\subset\mathbb R^2$, soit $(u,K)$ un minimiseur absolu réduit pour $g\in L^\infty(\Omega)$. Le contour $K$ est relativement fermé, de longueur finie. La réduction signifie que chaque disque intérieur centré sur $K$ en contient une longueur strictement positive. La minimalité compare le couple à tout concurrent admissible dont la modification est à support compact dans un ouvert intérieur. **Chaque point de $K$ est sur un arc, au bout d’un arc, ou au point de rencontre de trois arcs faisant deux à deux des angles de 120°.** Les arcs sont de classe $C^{1,\alpha}$ pour un $\alpha>0$. Tout ouvert $U$ dont l’adhérence est compacte dans $\Omega$ rencontre seulement un nombre fini de composantes connexes globales de $K$. Même une droite peut avoir une intersection à une infinité de composantes avec un tel $U$. [M1, p. 2, théorème 1.1 et p. 18, remarque 6.2]

Le pas géométrique porte sur les limites obtenues en grossissant le contour. Si le complément de la fissure limite est connexe, une éventuelle composante bornée s’enferme dans un morceau compact de longueur positive, séparé du reste et contenant un arc régulier. Une petite translation de ce morceau préserve sa longueur. La minimalité donne un minimum à une fonction d’interaction harmonique en la translation, ce qui la force à être constante. Des variations du saut sur l’arc, puis la borne de croissance de l’énergie, imposent un gradient nul. On pourrait alors enlever le morceau et économiser sa longueur, en contradiction avec la minimalité. Avec la classification antérieure rappelée par M1, les seules limites globales sont le vide, une droite, une demi-droite ou trois demi-droites à 120°. [M1, p. 10, lemme 4.1, p. 11–12, proposition 5.1, p. 14, lemme 5.4 et p. 17, corollaire 6.1]

Pour chaque ouvert intérieur $U$ comme ci-dessus, il existe une constante finie $C_U$ dépendant de $U$ et du minimiseur telle que, pour tout $t>0$, l’aire de $\{x\in U\setminus K:|\nabla u(x)|>t\}$ est au plus $C_Ut^{-4}$. Le corollaire utilise l’équivalence de De Lellis et Focardi après exclusion des points irréguliers. Intégrer ces aires pondérées par $p t^{p-1}$ donne l’intégrabilité locale de $|\nabla u|^p$ pour $0<p<4$. L’exposant critique se vérifie sur le profil de pointe $\sqrt r\sin(\theta/2)$, de gradient de norme $1/(2\sqrt r)$. Dans un disque de rayon $R$ autour de la pointe, l’aire au-dessus du seuil vaut donc $\pi/(16t^4)$ dès que $1/(4t^2)\le R$. À la puissance quatre, l’intégration radiale fait apparaître $\int_0^R dr/r$, qui diverge. [M1, p. 18, corollaire 6.3 et équation (6.1)] [Manuscrit unique de la famille, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf)

## Ce que le laboratoire compte

Le cycle 34 fixe trois entrées d’une fonction booléenne $F$ de coût minimal $M$. Son degré $j(F)$ compte, parmi les huit adresses sur ces entrées, celles dont le basculement fait passer ce coût de $M$ à $M+1$. Le cycle attribue à $F$ un poids signé $w(F)$, la moyenne des signes de parité des faces associées au triple. À quatre entrées, pour $M=4$ et un seuil de deux entrées capables de forcer la sortie, la population étudiée $D$ contient toute la couche de coût exactement quatre, soit 10 624 fonctions. La boule de coût au plus quatre compte 13 624 fonctions. Le rapport exprime le solde par minterme comme un huitième de la somme des $j(F)w(F)$. [Rapport de CYC-0034, tableau des neuf degrés](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

## Transfert et contrôle

La dernière ligne de la preuve du corollaire 6.3 utilise une opération qui vaut aussi sur la population finie du cycle, sommer une grandeur en cumulant ses dépassements de seuil. Ici $j(F)=\sum_{k=1}^8\mathbf 1_{j(F)\ge k}$. En multipliant terme à terme par $w(F)$, puis en échangeant deux sommes finies, on conserve chaque signe. Le solde du cycle devient un huitième de la somme des huit quantités $T_k=\sum_{F\in D,\,j(F)\ge k}w(F)$.

En cumulant la colonne des poids du rapport depuis le degré huit, on obtient, dans l’ordre des seuils 1 à 8, **1 696, 2 272, 2 400, 2 208, 1 200, 432, 144, 144**. Leur somme est 10 496. La division par huit retrouve **1 312**, et la division supplémentaire par la taille de la boule retrouve **164/1 703**. Le deuxième cumul dépasse le premier car les fonctions de degré un ont un poids total de $-576$. Ce détail montre pourquoi une décroissance des aires positives comme celle de M1 ne fournit aucune borne sur ces cumuls signés. [Recompte archivé à quatre entrées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md)

**Verdict.** La décomposition par seuils permet de vérifier le solde déjà obtenu dans CYC-0034. Établir son comportement aux tailles visées demanderait encore un contrôle des poids signés des fonctions de circuit à ces tailles.

**Portée de la lecture.** Le texte paginé des 20 pages a servi à repérer les étapes de preuve. Les pages PDF 2, 11 et 18 ont été relues sur image pour les hypothèses, le sens des inégalités et l’exposant critique. Les huit cumuls ont été recalculés sur les données publiées du cycle, sans réénumérer les circuits. Une contre-lecture par le même lecteur a porté sur la distinction entre composantes globales et intersections, entre intégrabilité faible et forte, et sur les deux dénominateurs du calcul discret. L’index de formalisation fourni ne contient aucune entrée repérée pour ce manuscrit. Cette fiche ne comporte ni compilation Lean locale ni audit indépendant de la preuve.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient ces travaux. [M1, bibliographie p. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=18).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Luigi Ambrosio, Nicola Fusco et Diego Pallara, *Functions of Bounded Variation and Free Discontinuity Problems* | 2000 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 4 et 6–7. Les formules de trace et de saut permettent de recoller un concurrent intérieur avec la donnée extérieure. | à verser |
| Alexis Bonnet, *On the regularity of edges in image segmentation* | 1996 | [M1, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 3. La classification des limites dont la fissure est connexe fournit les profils déjà connus. | à verser |
| Alexis Bonnet et Guy David, *Cracktip is a global Mumford–Shah minimizer* | 2001 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 3. La minimalité globale du profil de pointe et la classification avec reste borné font partie des résultats de classification repris. | à verser |
| Michele Carriero et Antonio Leaci, *Existence theorem for a Dirichlet problem with free discontinuity set* | 1990 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 3. Le problème de Dirichlet à discontinuités libres relie minimiseur faible et contour fermé, pour obtenir la rectifiabilité. | à verser |
| Guy David et Jean-Christophe Léger, *Monotonicity and separation for the Mumford–Shah problem* | 2002 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 3. Si la fissure sépare le plan, la classification réduit les possibilités à la droite et à la jonction triple. | à verser |
| Ennio De Giorgi, Michele Carriero et Antonio Leaci, *Existence theorem for a minimum problem with free discontinuity set* | 1989 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 3. L’existence et la fermeture essentielle relient la formulation faible à celle du contour fermé. | à verser |
| Camillo De Lellis et Matteo Focardi, *The Regularity Theory for the Mumford–Shah Functional on the Plane* | 2025 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 5, 8–10 et 18. La compacité des grossissements, la régularité des profils et l’équivalence avec la borne faible de puissance quatre donnent les conclusions locales. | à verser |
| Francesco Deangelis, *Solution of the Mumford–Shah conjecture* | 2026 | [M1, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026/Interior-regularity-of-planar-Mumford-Shah-minimizers-September-24-2026.pdf#page=19) · P. 11. Les translations compactes et la variation indépendante des sauts sont aussi utilisées dans cette autre preuve. Le manuscrit en déduit une interaction harmonique par des translations finies. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-366/README.md`](../../../fiches/openai-math-366/README.md)
