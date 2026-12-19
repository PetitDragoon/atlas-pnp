---
aliases:
  - "Famille 359 · Courbure négative et coordonnées holomorphes bornées"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-359/README.md"
---

# Famille 359 · Courbure négative et coordonnées holomorphes bornées

Statut — Appui local au cycle CYC-0013 pour reconstruire un mot manquant à partir des marges déjà calculées.  
Relevé — 2026-11-28  
Mots-clés — courbure sectionnelle, métrique kählérienne, coordonnées bornées, propriété de Liouville, racines de l’unité, parité gardée  
Concepts — transfert, comptage, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Trois fonctions bornées peuvent-elles servir de coordonnées en tout point si la courbure reste entre deux bornes négatives ?** Le premier manuscrit construit un domaine où tout choix de trois fonctions holomorphes bornées perd son indépendance en au moins un point. Deux fonctions bornées non constantes y existent pourtant.

**La courbure négative pincée suffit-elle pour représenter un domaine kählérien de dimension trois par des coordonnées holomorphes bornées ?** Le premier manuscrit construit un domaine contractile complet à courbure négativement pincée où le jacobien de chaque application holomorphe bornée vers ℂ³ s’annule en au moins un point.

**Comment les marges révèlent-elles le bit d’un unique mot manquant ?** Pour une position i, la différence des polynômes de comptage du support attendu et du support observé vaut z élevé au bit manquant. Son coefficient de degré un rend ce bit, puis on vérifie le mot entier dans le support.

## En mots simples

Pour repérer une position dans le domaine, il faudrait trois mesures bornées qui distinguent localement toutes les directions à la fois. La courbure reste partout entre deux bornes négatives. Pourtant, quel que soit le choix des trois mesures holomorphes, il existe un point où elles perdent une direction. Le point en question peut changer avec le choix des mesures.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Sur la section centrale du domaine en disques, une moyenne du logarithme du jacobien met à l’épreuve l’existence de coordonnées bornées. M2 étudie une seule fonction. Il sépare les degrés de son développement par des moyennes sur des racines de l’unité, sous une borne de courbure d’un seul côté.
- **Sphère d’accueil** — analyse
- **Outil** — Comparer la valeur à l’origine du logarithme du jacobien à une moyenne dont le majorant tend vers moins l’infini. — ancrage : « Or les moyennes choisies dans la construction fixent la valeur à l’origine de toute partie réelle holomorphe, tandis que la moyenne du majorant tend vers $-\infty$. »
- **Hypothèse qui rend l’outil applicable** — L’hypothèse à contredire, un jacobien partout non nul, autorise le passage au logarithme sur la section centrale. — ancrage : « Si le jacobien ne s’annulait jamais, sa restriction à la section centrale aurait un logarithme holomorphe. »
- **Forme d’obstacle levé** — La courbure pincée permet encore que trois coordonnées bornées perdent leur indépendance quelque part, quel que soit leur choix. — ancrage : « Le premier manuscrit construit un domaine contractile complet à courbure négativement pincée où le jacobien de chaque application holomorphe bornée vers ℂ³ s’annule en au moins un point. »
- **Ce que l’outil ne donne pas** — Le second exemple élimine même les fonctions bornées non constantes, mais sa courbure n’a pas de borne inférieure finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux questions sur les fonctions bornées

Une fonction holomorphe bornée prend ses valeurs dans un disque de rayon fini. Pour représenter un domaine de dimension complexe trois par des coordonnées bornées, il en faut trois dont les différentielles soient indépendantes partout. Les deux manuscrits demandent ce que la courbure permet de garantir, pour un système de coordonnées dans M1, pour une seule fonction non constante dans M2.

**M1.** Il existe un domaine contractile $M\subset\mathbb C^3$, une métrique kählérienne lisse complète $g$ et deux constantes finies $0<A\le B$ tels qu’en tout point et sur tout plan tangent réel de dimension deux, la courbure vérifie $-B\le K_g\le -A<0$. Pour **chaque** application holomorphe bornée $F:M\to\mathbb C^3$, il existe **un point**, éventuellement différent selon $F$, où son déterminant jacobien s’annule. Cela exclut un biholomorphisme sur un domaine borné. Les deux coordonnées de la base fournissent pourtant deux fonctions bornées non constantes. [M1, p. 2, théorème 1.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf)

Le domaine est une famille de disques au-dessus de la boule unité de $\mathbb C^2$. Si le jacobien ne s’annulait jamais, sa restriction à la section centrale aurait un logarithme holomorphe. Les estimations de Cauchy majoreraient deux fois la partie réelle de ce logarithme par le potentiel construit sur la boule, augmenté d’une constante et du terme de bord $4\log(1/(1-|z|))$ au point $z$. Or les moyennes choisies dans la construction fixent la valeur à l’origine de toute partie réelle holomorphe, tandis que la moyenne du majorant tend vers $-\infty$. [M1, p. 5–6, propositions 2.1–2.2 et lemmes 2.3, 3.1]

**M2.** Pour **un certain** entier fini $m\ge2$, choisi suffisamment grand puis fixé, il existe un domaine $T\subset\mathbb C^m$ difféomorphe à $\mathbb R^{2m}$, muni d’une métrique kählérienne complète. Toutes ses courbures sectionnelles réelles sont au plus $-1$, leur infimum vaut $-\infty$, et toute fonction holomorphe bornée sur $T$ est constante. La preuve utilise des évaluations sur des cycles de racines de l’unité pour séparer les degrés de Taylor. Des estimations sur des disques conduisent ensuite à l’annulation d’une dérivée. La question de l’existence d’une fonction bornée non constante sous **deux** bornes négatives finies demeure ouverte dans ces travaux. Les dimensions indiquées décrivent les domaines construits. Aucun des deux théorèmes ne prend une formule booléenne en entrée. [M2, p. 3, théorème 1.1, p. 15, lemme 3.4, p. 57, fin de la preuve] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf)

## Ce qui se transporte au cycle du mot manquant

**Fait du laboratoire.** CYC-0013 reçoit les clauses et un bord désigné. Il compte les mots distincts du bord admettant au moins un prolongement. Pour une garde et au moins trois bits de données, il utilise les effectifs des tranches de chaque bit pour identifier la garde d’une parité, même après une omission. Il essaie les deux phases, trouve un mot de désaccord dans les diagrammes et vérifie que remettre ce mot restitue exactement le modèle candidat. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence de transfert.** Le lemme 3.4 de M2 extrait les termes de degré $h$ modulo $N$ par une moyenne pondérée en $N$ racines de l’unité, pour $0\le h<N$ et des points d’évaluation à l’intérieur de la boule d’holomorphie. Fixons ici $N=2,\ h=1$. Pour un ensemble fini de mots $U$, formons en pensée le polynôme $G_{U,i}(z)=\sum_{x\in U}z^{x_i}$ du bit $i$. Son degré vaut au plus un, si bien que $(G_{U,i}(1)-G_{U,i}(-1))/2$ est exactement l’effectif des mots dont ce bit vaut un. Les deux évaluations sont déjà accessibles par le cardinal et la marge signée du cycle.

Si le support observé $R$ est le modèle candidat $T$ privé d’un seul mot $y$, alors $G_{T,i}-G_{R,i}=z^{y_i}$. Extraire le coefficient impair de cette différence rend directement $y_i$, pour chaque position. Par exemple, sur les mots ordonnés (garde, trois données), prenons la garde 0 active avec parité paire et retirons $0101$. Les effectifs de la tranche 1 passent de $(8,6,6,6)$ à $(8,5,6,5)$. Leur différence redonne $0101$. Une énumération des douze omissions possibles sur ce modèle a retrouvé les douze mots.

**Verdict.** Le filtre de M2 permet de proposer le mot à rétablir à partir des comptes de CYC-0013. La vérification exacte de $R\cup\{y\}=T$ reste nécessaire sur une entrée quelconque. Le calcul suppose les comptes projetés disponibles et ne borne pas le coût de leur construction depuis les clauses. Aucun gain asymptotique ou résultat sur P contre NP n’en découle.

## Portée des vérifications

Lecture ciblée des passages cités dans les textes paginés, puis contrôle visuel des PDF M1 aux pages 2 et 6 et M2 aux pages 3 et 15. La contre-lecture a porté sur l’ordre des quantificateurs du jacobien, le sens des bornes de courbure et le signe de l’extraction à deux points. Le test fini a été exécuté pour cette fiche. Le catalogue Lean fourni associe à M1 la déclaration « OAI.PinchedHartogs.main_theorem ». Aucune entrée correspondante à M2 n’y a été repérée. Cette lecture du catalogue ne vérifie pas une compilation tierce. Les preuves de courbure n’ont pas été reproduites intégralement, aucune compilation Lean ni aucun audit indépendant de la fiche n’ont été effectués.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf#page=35) · [M2, bibliographie p. 57](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Eugenio Calabi, *Métriques kählériennes et fibrés holomorphes* | 1979 | [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf#page=35) · M1, p. 22, et M2, p. 19. Le potentiel radial sur un fibré en droites sert à construire la métrique. | à verser |
| Hans Grauert, *On Levi’s problem and the imbedding of real-analytic manifolds* | 1958 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf#page=35) · M1, p. 2. L’exhaustion strictement plurisousharmonique permet aussi de conclure que le domaine est de Stein. | à verser |
| J. Ryll et P. Wojtaszczyk, *On homogeneous polynomials on a complex ball* | 1983 | [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-negatively-pinched-Kahler-threefold-without-bounded-holomorphic-coordinates-September-25-2026/paper.pdf#page=35) · M1, p. 7. La distance projective et l’estimation de puissances séparées servent à placer les pics polynomiaux. | à verser |
| Pavel Bleher, Bernard Shiffman et Steve Zelditch, *Universality and scaling of correlations between zeros on complex manifolds* | 2000 | [M2, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57) · M2, p. 10–11. Les densités de zéros à un et deux points servent à construire des grilles par choix aléatoire. | à verser |
| David Eisenbud et Joe Harris, *The Geometry of Schemes* | 2000 | [M2, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57) · M2, p. 11. Le nombre d’intersections transverses des hypersurfaces fixe la taille de chaque grille. | à verser |
| Andrew D. Hwang et Michael A. Singer, *A momentum construction for circle-invariant Kähler metrics* | 2002 | [M2, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57) · M2, p. 19. La variable de moment dans la fibre sert au changement de variables du potentiel radial. | à verser |
| Toshiaki Iitaka et Toshikazu Ebisuzaki, *Random phase vector for calculating the trace of a large matrix* | 2004 | [M2, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57) · M2, p. 13. Le calcul du second moment de phases indépendantes aide à choisir une phase qui sépare les coefficients. | à verser |
| Harish Seshadri, *Negative sectional curvature and the product complex structure* | 2006 | [M2, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=57) · M2, p. 47. Le potentiel radial exponentiel donne le profil spatial initial de la construction. | à verser |
| Joel A. Tropp, *ACM 204: Matrix analysis* | 2022 | [M2, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-sided-negative-sectional-curvature-and-the-holomorphic-Liouville-property-September-25-2026/paper.pdf#page=58) · M2, p. 18. L’estimation des trois droites propage la petitesse des coefficients depuis le haut d’une bande. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-359/README.md`](../../../fiches/openai-math-359/README.md)
