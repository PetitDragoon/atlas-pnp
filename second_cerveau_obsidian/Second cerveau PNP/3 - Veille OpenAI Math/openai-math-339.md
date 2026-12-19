---
aliases:
  - "Famille 339 · Quand l’entropie des géodésiques impose la symétrie locale"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-339/README.md"
---

# Famille 339 · Quand l’entropie des géodésiques impose la symétrie locale

Statut — Appui local au critère d’arrêt du compteur de CYC-0035.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Katok, flot géodésique, rigidité, troncature en poids, quota signé  
Concepts — borne, comptage, transfert, restriction
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Quand les trajectoires typiques d’un espace courbé ont-elles autant de complexité que toutes ses trajectoires réunies ?** Sur une variété lisse, fermée et connexe de dimension au moins trois et à courbure strictement négative, le manuscrit donne un critère exact. Les deux entropies coïncident si et seulement si le tenseur de courbure est parallèle.

**Quand l’entropie de Liouville du flot géodésique atteint-elle son entropie topologique ?** Pour une variété riemannienne lisse fermée connexe de dimension au moins trois à courbure sectionnelle strictement négative, le manuscrit caractérise l’égalité par la symétrie locale.

**Pourquoi le compteur du cycle 35 peut-il écarter les termes de degré trois et plus ?** Quand chaque triple de ports est couvert à polarités cohérentes, trois valeurs interdites violent déjà une clause. Les degrés du polynôme de comptage ne peuvent que croître en poursuivant la lecture.

## En mots simples

On peut mesurer la diversité des trajectoires en les prenant toutes, ou en tirant au hasard leur point de départ et leur direction. La seconde mesure peut être plus petite. En courbure strictement négative, leur égalité impose une symétrie locale de l’espace dans les dimensions considérées. Pour le démontrer, il faut maîtriser des corrections de plus en plus fines le long des trajectoires. Comme leur poids minimal augmente avec leur rang, un calcul à poids limité ne fait intervenir qu’un nombre fini de corrections.

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — équations et dynamique (flot géodésique)
- **Transformation** — L’égalité des entropies impose des contraintes sur les directions stables et instables. Le contrôle de leur régularité permet d’identifier la métrique.
- **Sphère d’accueil** — géométrie et topologie (rigidité locale)
- **Outil** — Troncature des tours de jets par le poids des monômes (corollaire 3.7). — ancrage : « Sous un plafond $D$, seuls des niveaux $j\le D/\chi_*$ peuvent donc apporter une coordonnée et le degré ordinaire des monômes est lui aussi au plus $D/\chi_*$. »
- **Hypothèse qui rend l’outil applicable** — Le poids minimal d’une nouvelle coordonnée croît au moins linéairement avec le niveau. — ancrage : « Dans chacune des deux tours normalisées, une coordonnée indépendante nouvelle au niveau $j$ a un poids d’au moins $j\chi_*$, avec $\chi_*>0$ fixé. »
- **Forme d’obstacle levé** — À poids borné, il fallait ramener une suite sans dernier niveau à un calcul fini. — ancrage : « Chaque niveau étant de dimension finie, le calcul sous ce plafond porte sur un tableau fini. »
- **Ce que l’outil ne donne pas** — La troncature à plafond fixé ne suffit pas à obtenir la régularité lisse.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Sur une variété courbe, lançons une particule à vitesse unitaire et laissons-la suivre une géodésique. L’entropie topologique mesure la croissance de la complexité de toutes les trajectoires. L’entropie de Liouville mesure celle que voit un point de départ tiré selon le volume riemannien, dans une direction uniforme. La seconde est au plus égale à la première. Dans quel cas les trajectoires typiques atteignent-elles toute cette complexité ?

M1, unique manuscrit de la famille, donne une équivalence. Pour **toute** variété riemannienne lisse, fermée et connexe de dimension $n\ge 3$, dont **toutes** les courbures sectionnelles sont strictement négatives, le flot géodésique unitaire $\phi_t$ et la probabilité de Liouville normalisée $m_L$ vérifient

$$h_{m_L}(\phi_1)=h_{\mathrm{top}}(\phi_1)\quad\Longleftrightarrow\quad \nabla^g R_g=0.$$

À droite, le tenseur de courbure est parallèle. Cela équivaut ici à avoir pour revêtement universel un espace symétrique de rang un de type non compact, à un facteur d’échelle quelconque. La caractérisation inclut les géométries hyperboliques complexes et quaternioniques ainsi que celle de Cayley dans leurs dimensions respectives. Elle dépasse donc le cas de courbure sectionnelle constante. La dimension $n$ est celle de la variété de base. L’énoncé porte sur une métrique lisse, sans codage fini ni borne de temps en taille d’entrée. [M1, p. 1, théorème 1.1 ; pp. 2–3 et 63, stratégie et preuve dans les deux sens.] [Manuscrit d’OpenAI, version du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entropy-equality-and-local-symmetry-in-negative-curvature-September-23-2026/paper.pdf)

## Une étape de preuve réutilisable

**Fait du manuscrit.** Pour passer de l’égalité d’entropies à la régularité des directions stables et instables, les auteurs organisent des coefficients de Taylor en niveaux successifs. Dans chacune des deux tours normalisées, une coordonnée indépendante nouvelle au niveau $j$ a un poids d’au moins $j\chi_*$, avec $\chi_*>0$ fixé. Les poids des facteurs d’un monôme s’ajoutent. Sous un plafond $D$, seuls des niveaux $j\le D/\chi_*$ peuvent donc apporter une coordonnée et le degré ordinaire des monômes est lui aussi au plus $D/\chi_*$. Chaque niveau étant de dimension finie, le calcul sous ce plafond porte sur un tableau fini. C’est une assertion à plafond fixé. Le passage ultérieur à une géométrie lisse demande d’autres estimations. [M1, pp. 13–14, corollaire 3.7 et preuve.]

**Fait du laboratoire.** CYC-0035 reçoit un cercle ordonné de lampes binaires dont aucune fenêtre de trois lampes consécutives n’est constante. Parmi les clauses supplémentaires, le compteur de quota reconnaît le cas où chaque triple de ports apparaît et où chaque port porte partout la même valeur interdite. Un mot viole alors une clause exactement quand au moins trois ports atteignent leur cible. Par état de bord, le compteur garde les trois nombres de préfixes qui en ont atteint zéro, une ou deux. [Preuve de CYC-0035, §§ 1 et 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Inférence de transfert.** L’opération commune consiste à conserver les termes de poids au plus fixé. Pour un même état de bord, représentons les préfixes par un polynôme dont le coefficient de $z^k$ compte ceux qui ont atteint $k$ cibles. À la lecture d’un bit autorisé, on multiplie par $z$ si la position atteint sa cible et par $1$ sinon, puis on additionne les contributions qui arrivent au même état. Une contribution de degré trois ou plus ne peut jamais revenir aux degrés zéro, un ou deux. On peut donc faire tout le transfert modulo $z^3$, puis additionner les trois coefficients après la fermeture du cercle. Cette traduction du raisonnement de positivité justifie le rejet précoce déjà pratiqué par les agents. La reconnaissance du bloc complet de clauses est l’hypothèse combinatoire supplémentaire qui rend ce rejet légitime. [Implémentation du compteur](../../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py)

**Calcul et contre-épreuve.** J’ai énuméré les $2^{16}$ mots du témoin à seize lampes. Parmi les 2 206 mots qui satisfont les fenêtres cycliques, respectivement 1, 24 et 180 ont zéro, un ou deux zéros sur les huit ports impairs. Le quota donne donc $1+24+180=205$, en accord avec la vérification directe des $\binom{8}{3}=56$ clauses positives. Quand on retire la seule clause sur les ports 1, 3 et 5, l’énumération directe donne **209**. Les quatre mots supplémentaires ont précisément ces trois ports à zéro. La troncature conserve encore les coefficients demandés, mais le nouveau problème admet aussi ces quatre mots de degré trois. [Témoin et résultat de référence, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Verdict.** L’argument de poids de M1 appuie l’explication du seuil d’arrêt dans CYC-0035. La preuve du quota et son coût sur la famille reconnue viennent du laboratoire. Le théorème de rigidité géométrique n’apporte ici aucune conclusion sur la complexité de SAT général.

**Portée des contrôles.** Lecture ciblée du texte paginé aux pp. 1–3, 7, 13–14 et 63 du PDF de 66 pages. Contrôle sur l’image de la p. 1 et sur les passages du corollaire et de sa preuve rendus à 200 dpi aux pp. 13–14. La contre-lecture a porté sur la stricte négativité, les deux sens de l’équivalence, le poids minimal positif et le besoin de tous les triples. Aucun résultat principal de cette famille n’apparaît sous son titre dans l’index Lean fourni. Aucune compilation Lean ni reproduction de la preuve géométrique complète n’a été effectuée. Le recalcul du témoin est celui du lecteur de cette fiche, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. Le tableau reprend les appuis décisifs parmi les 28 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/entropie-geodesique-et-symetrie-locale-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entropy-equality-and-local-symmetry-in-negative-curvature-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Rufus Bowen et David Ruelle, *The ergodic theory of Axiom A flows* | 1975 | Donne les estimations de Gibbs pour les boules dynamiques. (M1, p. 5, réf. 6) | à verser |
| A. N. Livšic, *Cohomology of dynamical systems* | 1972 | Transforme l’annulation des intégrales périodiques en une équation de cobord. (M1, p. 6, réf. 23) | à verser |
| Victor Guillemin, *A Jordan–Hölder decomposition for a certain class of infinite dimensional Lie algebras* | 1968 | Décompose l’algèbre des symétries formelles en facteurs. (M1, p. 3, réf. 14) | à verser |
| Yves Benoist, Patrick Foulon et François Labourie, *Flots d’Anosov à distributions stable et instable différentiables* | 1992 | Passe de la régularité des deux distributions à la rigidité du flot géodésique. (M1, p. 62, réf. 4) | à verser |
| Gérard Besson, Gilles Courtois et Sylvestre Gallot, *Entropies et rigidités des espaces localement symétriques de courbure strictement négative* | 1995 | Identifie la métrique dans le cas d’égalité pour l’entropie volumique. (M1, p. 63, réf. 5) | à verser |
| Yuping Ruan, *The Cayley hyperbolic space and volume entropy rigidity* | 2024 | Corrige l’estimation de déterminant et son cas d’égalité pour le plan hyperbolique de Cayley. (M1, p. 63, réf. 31) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-339/README.md`](../../../fiches/openai-math-339/README.md)
