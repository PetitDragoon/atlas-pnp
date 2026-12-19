---
aliases:
  - "Famille 218 · Universalité du modèle d’Ising et reconstruction par parité"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-218/README.md"
---

# Famille 218 · Universalité du modèle d’Ising et reconstruction par parité

Statut — Lecture ciblée achevée. Appui local aux cycles 40 et 44.  
Relevé — 2026-11-28  
Mots-clés — modèle d’Ising, interfaces, désordre faible, SLE₃, changements de signe, fermeture d’un cycle  
Concepts — modele, asymptotique, affine, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment savoir si une faible variation aléatoire des liaisons change la loi de la courbe séparant deux régions de spins opposés ?** On fixe les liaisons avant de regarder la courbe. Pour un désordre indépendant, centré, borné et suffisamment faible, M1 compare les traversées à celles du modèle de référence. Au seuil critique, la loi conditionnelle de la courbe converge en probabilité sur les environnements vers la loi du modèle pur.

**Sous quel type de convergence le faible désordre des liaisons conserve-t-il la courbe critique d’Ising ?** Pour un désordre indépendant centré, borné et d’intensité suffisamment faible fixée, on considère la loi de la courbe conditionnellement aux liaisons. Quand le maillage s’affine au seuil critique, cette loi converge vers SLE₃ en probabilité sur les environnements.

**Quel circuit certifie que les états privés propagés sur une forêt sont incompatibles ?** Chaque arête restante ferme un circuit avec la forêt. Si la somme modulo deux de ses désaccords prescrits est impaire, une propagation revient avec le bit opposé. Si toutes ces sommes sont paires, les états propagés satisfont toutes les relations binaires.

## En mots simples

On impose des signes opposés sur deux arcs du bord et on suit la courbe qui les sépare. D’un échantillon à l’autre, les forces des liaisons changent, et elles restent fixes pendant qu’on observe la courbe. La difficulté est de savoir si ces variations se voient encore quand la maille devient très fine. Les comparaisons de traversées montrent que, pour un désordre assez faible, la probabilité d’un écart observable entre les lois tend vers zéro.

## Ce qui a débloqué

- **Familles** — probabilités, compacité et limite
- **Sphère de départ** — physique mathématique
- **Transformation** — Conditionner sur les liaisons et comparer les traversées avant d’identifier la loi de la courbe entière.
- **Sphère d’accueil** — probabilités
- **Outil** — Les estimations de traversée en milieu fixé se comparent à celles du modèle de référence. — ancrage : « Pour un désordre indépendant, centré, borné et suffisamment faible, M1 compare les traversées à celles du modèle de référence. »
- **Hypothèse qui rend l’outil applicable** — Les liaisons sont indépendantes, centrées, bornées et d’intensité suffisamment faible. — ancrage : « Pour un désordre indépendant centré, borné et d’intensité suffisamment faible fixée, on considère la loi de la courbe conditionnellement aux liaisons. »
- **Forme d’obstacle levé** — Il fallait contrôler la courbe pour un milieu tiré puis fixé. — ancrage : « On fixe les liaisons avant de regarder la courbe. »
- **Ce que l’outil ne donne pas** — La convergence du théorème est en probabilité sur les environnements.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les six manuscrits

Sur un quadrillage, chaque site porte un spin de signe + ou −. Si l’on impose des signes opposés sur deux arcs du bord, une courbe sépare les deux côtés. Lorsqu’on affine le quadrillage, certains changements microscopiques des interactions préservent la loi limite de cette courbe, appelée SLE₃ chordale. La famille étudie aussi les corrélations entre spins et l’information qu’une exploration révèle sur une région éloignée. Les tailles qui tendent vers une limite sont celles des réseaux ou des distances physiques mesurées en pas de réseau.

**M1 · Liaisons aléatoires de loi générale.** Les forces valent $1+\varepsilon\xi_e$, où les $\xi_e$ sont indépendantes, de même loi $\rho$ sur $[-1,1]$, de moyenne nulle et de variance positive. Pour chaque telle loi, il existe un seuil $\varepsilon_0(\rho)>0$. Pour toute intensité fixée entre zéro et le minimum de ce seuil et de 1, au seuil d’aimantation spontanée, la loi de la courbe orientée en environnement fixé converge vers SLE₃ **en probabilité sur les environnements**. Cela vaut pour tout domaine de Jordan borné, deux marques distinctes et toute approximation déterministe admissible dont le bord converge uniformément. La loi des liaisons peut être dissymétrique. [M1, p. 2–3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/general-weak-random-bond-ising.pdf)

**M2 · Le cas binaire.** Chaque liaison prend indépendamment les deux valeurs $1-\varepsilon$ et $1+\varepsilon$ à parts égales. Pour tout $\varepsilon>0$ fixé assez petit, le manuscrit obtient la même convergence de la loi de la courbe entière selon son orientation, à reparamétrage croissant près. La probabilité que la distance entre lois dépasse une tolérance fixée tend vers zéro lorsque le pas tend vers zéro. M2 identifie aussi l’inverse de température critique physique par son équation (1.9). C’est le cas symétrique étendu par M1. [M2, p. 4, théorème 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf)

**M3 · Les fluctuations de la corrélation.** Avec le désordre binaire de M2, on calcule d’abord la corrélation $C(r)$ de deux spins éloignés de $r$ pas, à bord libre, en volume infini et dans un environnement fixé. On moyenne ensuite sur les liaisons. Sous les estimations déterministes de référence précisées en section 2, pour chaque $\varepsilon>0$ fixé assez petit et au seuil physique, $\mathbb E[C(r)^2]/\mathbb E[C(r)]^2=(\log r)^{1/4+o(1)}$ quand l’entier $r$ tend vers l’infini. Le désordre reste donc visible dans cette mesure des fluctuations. M3 renvoie à M4 pour ses estimations de référence. [M3, p. 2, théorème 1.1, et p. 5, §2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/critical-relative-second-moment-weak-random-bond-ising.pdf)

**M4 · Corrélations intérieures avec interactions déterministes.** Pour un couplage $J>0$ et un potentiel fixé, de portée finie, sur des ensembles pairs de sites, invariant par translations et symétries du carré, il existe un intervalle de faibles intensités de chaque signe. À l’inverse de température construit sur cet intervalle, les corrélations renormalisées de $n$ spins et $m$ énergies centrées convergent vers celles du modèle pur, multipliées par $Z_\sigma^n Z_\epsilon^m$. Les facteurs ne dépendent ni du domaine ni des points. Cela vaut pour $n+m\ge1$, en des points intérieurs deux à deux distincts, dans un domaine de Jordan borné à bord $C^2$, avec bords libres, tous + ou tous −. [M4, p. 2–3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf)

**M5 · Courbe avec interactions déterministes.** Pour tout $J>0$ et tout potentiel de contours fixé, de portée finie et invariant par les translations et symétries du carré, il existe, à chaque intensité suffisamment petite en valeur absolue, un inverse de température commun à tous les domaines et bords. La courbe orientée converge en loi vers SLE₃ pour toute approximation uniforme admissible d’un domaine de Jordan borné à deux marques. Les contours extérieurs admissibles peuvent varier avec le pas. Ce résultat porte sur toute la courbe et admet des bords de Jordan non lisses. [M5, p. 2–3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf)

**M6 · Ce que l’exploration laisse connaître.** Dans le modèle critique à plus proches voisins, sans champ et à bord + dans le carré de référence, on fixe une bande de largeur positive et une cible située à distance positive. Pour toutes tolérances $\epsilon,\eta>0$, on peut choisir les niveaux et un nombre fini de barrières avant d’affiner le maillage. L’état exceptionnel a une probabilité au plus $\epsilon$. Pour chaque historique d’un bon état, fixer les spins de sa barrière change la loi de la cible d’au plus $\eta$ en variation totale et donne la même loi finale pour tout cet état. C’est un outil de comparaison conditionnelle. [M6, p. 2, théorème 1.2, et p. 39–40, théorème 9.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf)

## Du contour aux états partagés des cycles 40 et 44

**Fait des manuscrits.** Dans la preuve de M2 (p. 3–4, lemme 1.1) et de M5 (p. 6, lemme 1.2), on fixe un spin + loin du domaine, puis on change de signe chaque fois qu’un chemin traverse une arête du contour complété. Tout chemin fermé coupe ce contour un nombre pair de fois, car chaque sommet du contour dual a degré pair. Deux chemins vers le même site donnent donc le même spin. Cette reconstruction est exacte pour une configuration finie, avant tout passage à la limite.

**Fait du laboratoire.** CYC-0040 projette un segment de transitions XOR sur ses extrémités. CYC-0044 assemble des segments dont les états partagés doivent recevoir la même valeur dans tous les blocs. Sa préparation conserve une condition de fermeture pour chaque arête hors d’une forêt couvrante. Sur le cercle à douze ports, chacun des bits publics intervient un nombre impair de fois et 2 048 des 4 096 mots s’étendent. [Projection du segment, CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [Assemblage et mesures, CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Inférence de transfert.** Codons le spin du sommet $v$ par un bit $s_v$ et le franchissement d’une arête $uv$ par $d_{uv}=s_u\mathbin\oplus s_v$. Sur un chemin, additionner les $d$ modulo deux annule chaque état intérieur deux fois. Il reste la différence des deux extrémités, exactement la projection de CYC-0040. Pour CYC-0044, on choisit la valeur d’une racine par composante et on propage sur la forêt. Chaque arête restante ferme un circuit dont la somme doit être paire. Si elle est impaire, ce circuit certifie le refus. Si toutes ces sommes sont paires, les valeurs propagées donnent un témoin commun. Cette traduction s’applique à un graphe quelconque une fois ses relations d’égalité ou d’opposition identifiées.

**Contrôle fini.** En énumérant les 16 affectations des sommets d’un carré, on obtient huit mots distincts de désaccord sur ses quatre arêtes, tous de parité paire et chacun issu de deux affectations opposées. Le mot `0110` en a deux, le mot `0001` aucune. Sur la formule de fermeture publiée pour douze ports répétés treize fois, une seconde énumération donne 2 048 mots acceptés. Ce calcul contrôle la condition de parité. La découverte des blocs dans le DIMACS et le coût des algorithmes relèvent des travaux du laboratoire.

**Limite examinée.** Dans CYC-0044, une clause ternaire peut exclure `000` tout en admettant toutes les paires dans ses projections. Une telle relation sort de l’hypothèse de changements de signe prescrits. La variation totale de M6 autorise par ailleurs une erreur positive et un état exceptionnel. Elle ne certifie donc pas l’existence d’un prolongement pour chaque mot public. [Témoin ternaire de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Verdict.** La reconstruction des spins dans M2 et M5 fournit une preuve combinatoire réutilisable pour les segments de CYC-0040 et les fermetures de CYC-0044. Sa portée s’arrête aux relations affines à deux extrémités déjà identifiées.

**Vérifications.** Lecture ciblée des six textes paginés à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Les repères concordent avec les six PDF. Les pages de théorèmes ont été relues sur des rendus à 200 ppp (M1 p. 3, M2 p. 4, M3 p. 2, M4 p. 2, M5 p. 3, M6 p. 2), ainsi que les passages des deux lemmes de reconstruction. La contre-lecture a porté sur l’ordre des limites, les hypothèses de M3 et la différence entre une approximation de loi et un support exact. L’index de formalisation fourni ne contient aucune entrée identifiée pour ces six manuscrits. Lecture par un seul intervenant, sans compilation Lean locale, reproduction des preuves analytiques ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 36–37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-limits-for-general-weak-random-bond-Ising-models-October-5-2026/general-weak-random-bond-ising.pdf#page=36), [M2, p. 56–57](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf#page=56), [M3, p. 62–63](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Relative-Fluctuations-in-the-Weakly-Disordered-Planar-Ising-Model-October-5-2026/critical-relative-second-moment-weak-random-bond-ising.pdf#page=62), [M4, p. 51–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf#page=51), [M5, p. 74–76](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf#page=74), [M6, p. 42–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf#page=42), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 47 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-218-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, [*Quenched SLE3 Universality for the Weak Random-Bond Ising Model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf>) | 2026 | M1, p. 15, réf. [22]. Les estimations de traversée du modèle binaire sont transportées à la loi générale. | [[3 - Veille OpenAI Math/openai-math-218\|Fiche 218]] |
| OpenAI, [*SLE3 universality for weak finite-range Ising interactions*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/SLE3-universality-for-weak-finite-range-Ising-interactions-September-23-2026/paper.pdf>) | 2026 | M1, p. 31, réf. [23]. Le passage des tests dans les bandes aux barrières limites identifie la courbe. M2, p. 35, réf. [22]. La géométrie des passages forcés par un carré pivot est reprise du modèle déterministe. | [[3 - Veille OpenAI Math/openai-math-218\|Fiche 218]] |
| H. Duminil-Copin, A. Raoufi et V. Tassion, [*Sharp phase transition for the random-cluster and Potts models via decision trees*](<https://arxiv.org/abs/1705.03104v2>) | 2019 | M1, p. 13, réf. [9]. L’inégalité pour mesures monotones relie les influences aux arêtes interrogées à milieu fixé. M2, p. 42, réf. [10]. L’inégalité pour mesures monotones relie la variance d’un événement aux arêtes de l’arbre de décision. | à verser |
| D. Chelkak, H. Duminil-Copin, C. Hongler, A. Kemppainen et S. Smirnov, [*Convergence of Ising interfaces to Schramm’s SLE curves*](<https://arxiv.org/abs/1312.0533v2>) | 2014 | M1, p. 31, réf. [5]. La convergence de la courbe pure fournit la loi de référence sur un polygone fixé. | à verser |
| OpenAI, [*Conformal universality of bulk Ising correlations under weak interactions*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-universality-of-bulk-Ising-correlations-under-weak-interactions-September-23-2026/paper.pdf>) | 2026 | M3, p. 6, réf. [19]. Les estimations déterministes des lignes de champ sont les données de référence du calcul des moments. | [[3 - Veille OpenAI Math/openai-math-218\|Fiche 218]] |
| OpenAI, [*Buffered comparison and stopping-band resolution in critical Ising*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Buffered-comparison-and-stopping-band-resolution-in-critical-Ising-September-23-2026/paper.pdf>) | 2026 | M4, p. 10, réf. [28]. Les estimations à un bras et les bornes sur les produits sont reprises du compagnon. | [[3 - Veille OpenAI Math/openai-math-218\|Fiche 218]] |
| Stéphane Benoist et Clément Hongler, [*The scaling limit of critical Ising interfaces is CLE(3)*](<https://arxiv.org/abs/1604.06975v3>) | 2019 | M5, p. 13, réf. [4]. La convergence des grandes boucles du modèle pur fournit l’entrée géométrique. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-218/README.md`](../../../fiches/openai-math-218/README.md)
