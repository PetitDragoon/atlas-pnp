---
aliases:
  - "Famille 343 · Quand plusieurs boules tiennent-elles dans une seule ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-343/README.md"
---

# Famille 343 · Quand plusieurs boules tiennent-elles dans une seule ?

Statut — Appui méthodologique local au cycle 48 pour contrôler un appariement de degrés  
Relevé — 2026-11-28  
Mots-clés — empilement symplectique, capacité, volume, réarrangement croissant, appariement par rang  
Concepts — decision, borne, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Comment savoir si plusieurs boules peuvent tenir sans se toucher à l’intérieur d’une autre, quand les déformations doivent préserver la structure qui couple position et impulsion ?** À partir de la dimension réelle six, le volume total doit être strictement inférieur à celui de la cible. Il faut aussi que les capacités de deux boules quelconques aient une somme strictement inférieure à la capacité cible. Ensemble, ces tests suffisent.

**Quelles contraintes décident l’empilement de boules fermées en dimension réelle au moins six ?** Si la dimension vaut 2n, il faut et il suffit que la somme des n-ièmes puissances des capacités soit inférieure à la n-ième puissance de la capacité cible et que la somme des capacités de chaque paire soit strictement inférieure à la capacité cible.

**Comment encadrer les degrés d’une liste après leur tri ?** Si chaque degré se situe entre une borne basse et une borne haute, trier les deux listes de bornes encadre chaque degré trié au même rang. On peut ainsi contrôler le coût d’un appariement par rang.

## En mots simples

On veut placer plusieurs boules dans une autre en les déformant sans perdre la structure qui mesure les aires. Avoir assez de volume au total ne garantit pas que deux grosses boules puissent se côtoyer. Même quand chaque paire passe le test, il faut encore trouver une place à chacune. La preuve réordonne les places disponibles sur des tranches et les assemble en couches disjointes. Cette construction établit la suffisance des deux tests à partir de la dimension six.

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — géométrie et topologie (empilement symplectique)
- **Transformation** — Réordonner les valeurs sur des tranches traduit un excédent moyen d’aire en une comparaison que des déformations hamiltoniennes peuvent réaliser.
- **Sphère d’accueil** — analyse (réarrangement sur des tranches), géométrie et topologie
- **Outil** — Réarrangement des fonctions convexes par tranches, suivi d’une réalisation hamiltonienne. — ancrage : « La preuve réordonne les valeurs de fonctions convexes sur des tranches, en conservant leur distribution, puis réalise la comparaison par des transformations hamiltoniennes. »
- **Hypothèse qui rend l’outil applicable** — L’excédent d’aire des modèles a une concavité et une positivité uniforme sur la région requise. — ancrage : « Dans les modèles utilisés, l’excédent est concave et uniformément positif hors d’une copie contractée du polytope. »
- **Forme d’obstacle levé** — Un excédent moyen devait se convertir en place disponible pour chaque boule. — ancrage : « Le passage difficile va d’un excédent d’aire positif **en moyenne** à assez de place pour loger chaque boule. »
- **Ce que l’outil ne donne pas** — Les deux tests ne décident pas tous les empilements en dimension quatre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

M1 est l’unique manuscrit de la famille. Il demande si l’on peut déformer plusieurs boules sans qu’elles se touchent, en préservant la forme symplectique qui couple les coordonnées de position et d’impulsion. La capacité d’une boule de rayon euclidien $r$ vaut $\pi r^2$. Pour tous entiers $n\ge 3$ et $k\ge 1$ et toutes capacités réelles strictement positives $R,R_1,\ldots,R_k$, les $k$ boules fermées de dimension $2n$ se plongent avec images disjointes dans l’intérieur de la boule de capacité $R$ si et seulement si

$$
\sum_{i=1}^k R_i^n<R^n
\qquad\text{et}\qquad
R_i+R_j<R\quad(1\le i<j\le k).
$$

Les plongements sont définis sur des voisinages des boules fermées. Le premier test compare les volumes, le second concerne chaque paire et disparaît pour $k=1$. À partir de la dimension réelle six, leur suffisance résout la conjecture A de Siegel et Yao. En dimension quatre, il existe des obstructions supplémentaires. Les données sont $n$, $k$ et $k+1$ réels. L’énoncé ne fixe ni encodage en bits ni temps de construction d’un plongement. **Contrôle à la frontière.** Pour $n=3$, $R=1$ et deux capacités $1/2$, la somme des cubes vaut $1/4$. La somme de la paire vaut exactement $1$, ce qui exclut l’empilement. [M1, p. 2, théorème 1.1, et p. 4, nécessité](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf)

Le passage difficile va d’un excédent d’aire positif **en moyenne** à assez de place pour loger chaque boule. Dans les modèles utilisés, l’excédent est concave et uniformément positif hors d’une copie contractée du polytope. La preuve réordonne les valeurs de fonctions convexes sur des tranches, en conservant leur distribution, puis réalise la comparaison par des transformations hamiltoniennes. Une surface à anse permet d’en tirer des couches disjointes. Le manuscrit traite séparément le cas d’une boule de capacité au moins égale à la moitié de la cible, nécessairement unique, avec une construction propre à la dimension six. [M1, p. 3–5, vue d’ensemble et lemme 2.1, p. 6, lemme 2.2, p. 12–13, lemme 3.3, et p. 41, assemblage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf)

## Ce que le réarrangement apporte au cycle 48

**Fait du laboratoire.** Pour une classe de fonctions booléennes représentée par 256 corrections sur trois entrées fixées, le cycle répartit les positions en deux listes de 128 degrés entre 0 et 8. Le degré compte les basculements qui atteignent la couche de coût suivante, avec zéro aux positions écartées. Pour minimiser la somme $W$ des écarts absolus entre partenaires, le cycle trie chaque liste et apparie les valeurs de même rang. Sa preuve compte, pour chacun des huit seuils, les paires obligées de le traverser. [Démonstration de CYC-0048, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

**Inférence de transfert.** Le lemme 2.2 de M1 utilise la préservation de l’ordre point par point par le réarrangement croissant. Cet argument donne un contrôle du prix quand un degré est encore incertain. Si les valeurs d’une liste $x$ sont encadrées position par position entre $l$ et $u$, leurs valeurs triées au rang $s$ vérifient $l_{(s)}\le x_{(s)}\le u_{(s)}$. En effet, augmenter des valeurs ne peut augmenter le nombre d’entrées sous un seuil donné. Face à un degré connu $y_{(s)}$ de l’autre liste, la distance de celui-ci à l’intervalle donne un minorant de l’écart, et la distance à l’extrémité la plus éloignée en donne un majorant. Il suffit de sommer sur les rangs. La justification finie utilise la mesure de comptage et fonctionne aussi avec des ex æquo.

**Vérification sur une classe publiée.** Pour le type $h=111$ en notation décimale, les degrés 0, 1 et 2 ont respectivement les effectifs $(104,16,8)$ du côté pair et $(96,24,8)$ du côté impair. Au premier seuil, 24 positions paires et 32 impaires restent en jeu. Au deuxième seuil, il en reste huit de chaque côté. On retrouve $W=|24-32|+|8-8|=8$. Masquons expérimentalement un zéro pair, avec pour seule information que sa valeur est 0 ou 1. Un seul rang peut changer après tri, le 104ᵉ. À ce rang le partenaire impair vaut 1. Les deux complétions donnent respectivement 8 et 7, donc l’encadrement certifié est $[7,8]$. Le masquage est un test de cette fiche. Les histogrammes de départ viennent du cycle. [Mesures de CYC-0048, ligne des 124 sources](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt)

**Verdict.** L’argument d’ordre aide à contrôler le prix d’un appariement libre à partir de degrés partiellement renseignés. L’optimalité du tri est déjà démontrée par le cycle 48. Le réarrangement ne fournit ni les degrés absents, ni le poids des classes résiduelles nécessaire à la borne globale. [Bilan du cycle 48](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

**Portée de la lecture.** Les repères cités du texte paginé ont été relus, et les énoncés des pages PDF 2 et 6 contrôlés sur images. La contre-lecture a porté sur la dimension minimale, les inégalités strictes, les ex æquo et le passage du continu au fini. Les calculs sur les deux demi-capacités et sur les histogrammes ont été refaits en Python. Le titre est absent de l’index Lean fourni pour cette révision. Cette lecture ciblée par un seul lecteur ne comporte ni compilation Lean ni audit indépendant de la preuve géométrique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Ball-Packings-in-Higher-Dimensions-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. Burns et V. Guillemin, *Potential functions and actions of tori on Kähler manifolds* | 2004 | Identifie le potentiel réduit par transformation partielle de Legendre. (M1, p. 37, réf. 4) | à verser |
| D. Burns, V. Guillemin et E. Lerman, *Kähler cuts* | 2002 | Identifie le quotient holomorphe qui réalise la coupure kählérienne. (M1, p. 33, réf. 5) | à verser |
| W. Fulton, *Intersection Theory* | 1998 | Construit la déformation au cône normal utilisée pour transférer les empilements. (M1, p. 20, réf. 11) | à verser |
| W. Fulton, R. MacPherson, F. Sottile et B. Sturmfels, *Intersection theory on spherical varieties* | 1995 | Permet de tester le degré des courbes sur les cycles effectifs invariants. (M1, p. 35, réf. 12) | à verser |
| M. Gromov, *Pseudo holomorphic curves in symplectic manifolds* | 1985 | Impose la contrainte de capacité pour chaque paire de boules. (M1, p. 4, réf. 13) | à verser |
| Robin Hartshorne, *Algebraic Geometry* | 1977 | Justifie l’amplitude relative au voisinage de la fibre centrale. (M1, p. 35, réf. 14) | à verser |
| R. Lazarsfeld, *Positivity in Algebraic Geometry I: Classical Setting: Line Bundles and Linear Series* | 2004 | Fournit les critères de positivité des fibrés employés dans le relèvement projectif. (M1, p. 35, réf. 15) | à verser |
| E. Lerman, *Symplectic cuts* | 1995 | Construit la coupure symplectique et sa réduction lisse. (M1, p. 23, réf. 16) | à verser |
| J. Moser, *On the volume elements on a manifold* | 1965 | Transporte les formes par isotopie en maintenant les sous-variétés prescrites. (M1, p. 17, réf. 18) | à verser |
| F. Schlenk, *On symplectic folding* | 1999 | Fournit le mécanisme de relèvement hamiltonien dans la suspension. (M1, p. 15, réf. 20) | à verser |
| F. Schlenk, *Packing symplectic manifolds by hand* | 2005 | Donne le précédent de contrôle de l’aire radiale dans le plongement plan. (M1, p. 16, réf. 22) | à verser |
| K. Siegel et Y. Yao, *On symplectic packing problems in higher dimensions* | 2025 | Précise la normalisation de capacité de l’obstruction pour deux boules. (M1, p. 4, réf. 23) | à verser |
| The Stacks Project Authors, *The stacks project* | 2026 | Justifie la génération par sections sur la courbe et l’amplitude relative. (M1, p. 36, réf. 24) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-343/README.md`](../../../fiches/openai-math-343/README.md)
