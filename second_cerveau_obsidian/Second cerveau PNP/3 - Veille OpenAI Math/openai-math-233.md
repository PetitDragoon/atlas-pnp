---
aliases:
  - "Famille 233 · Limite conjointe de la hauteur et des amas de courants d’Ashkin–Teller"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-233/README.md"
---

# Famille 233 · Limite conjointe de la hauteur et des amas de courants d’Ashkin–Teller

Statut — Lecture ciblée. Appui local à la projection des deux attaches de CYC-0036.  
Relevé — 2026-11-28  
Mots-clés — modèle d’Ashkin–Teller, champ libre gaussien, amas de courant, signes indépendants, anneau gardé  
Concepts — modele, asymptotique, compression, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Comment savoir si deux trous proviennent du même amas quand la maille du réseau tend vers zéro ?** Une fois le réseau complémentaire et ses spins fixés, chaque composante libre reçoit un signe indépendant et équiprobable. Le produit de deux signes a donc une moyenne qui distingue une origine commune de deux origines distinctes. Cette identification intervient dans la convergence conjointe de la hauteur et des deux familles d’amas.

**À l’extrémité de Potts à quatre états, conserve-t-on le lien entre hauteur et amas ?** Oui. Au point critique fixé, sur des approximations admissibles d’un domaine de Jordan borné, les deux familles d’amas convergent vers des ensembles locaux emboîtés du même champ gaussien libre.

**Quand l’identification de deux attaches du cycle 36 peut-elle être réutilisée dans la projection ?** Une fois les égalités certifiées par les clauses, les configurations constantes sur chacune des classes se projettent sur les valeurs des attaches. Le lemme de projection intervient après cette reconnaissance.

## En mots simples

Le dessin de deux trous ne suffit pas à dire s’ils appartiennent au même amas. On donne à chaque composante libre un signe tiré à pile ou face. Deux trous issus de la même composante héritent du même signe, et le produit vaut toujours un. Pour des composantes distinctes, les signes sont indépendants et le produit vaut zéro en moyenne. Cette distinction permet de suivre le regroupement des trous lorsqu’on affine le réseau.

## Ce qui a débloqué

- **Familles** — décomposition, probabilités
- **Sphère de départ** — physique mathématique
- **Transformation** — Après conditionnement sur le réseau complémentaire, on ramène l’identification géométrique des amas à une corrélation de signes.
- **Sphère d’accueil** — probabilités
- **Outil** — Reconnaître un amas commun en moyennant le produit de deux signes relatifs. — ancrage : « Pour deux adresses fixées d’une même famille, le produit moyen de leurs signes relatifs vaut la probabilité qu’elles aient le même amas fournisseur, avec signe nul aux adresses invalides. »
- **Hypothèse qui rend l’outil applicable** — Fixer le complément exact et ses spins pour que les contraintes du courant deviennent des égalités par composante. — ancrage : « Une fois fixés $W$ et ses spins $s$, les contraintes sur les couleurs de $N$ se réduisent à des égalités le long de ses arêtes ouvertes. »
- **Forme d’obstacle levé** — Il fallait déterminer si deux trous marqués provenaient d’une même composante. — ancrage : « Cette factorisation sert à reconnaître si deux trous marqués proviennent du même amas. »
- **Ce que l’outil ne donne pas** — L’appariement des amas au-dessus d’un diamètre fixé dans chaque sens ne garantit pas une correspondance un à un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat de la famille

Sur un quadrillage plan, on tire ensemble deux réseaux d’arêtes ouvertes, l’un sur les sommets du quadrillage et l’autre sur les centres des cases. Un amas est une composante connexe d’arêtes et de sommets. Les couleurs des sommets et des cases définissent aussi une hauteur. Si l’on affine le quadrillage, quel objet décrit à la fois la hauteur et la géométrie de tous les amas, y compris ceux qui sont emboîtés dans d’autres ? L’unique manuscrit de la famille identifie leur loi commune. [M1, p. 4–7, § 2.1–2.4]

**Énoncé.** Fixons $J>0$ et $U\leq J$ tels que $\sinh(2J)=e^{-2U}$. Soit $D$ un domaine plan borné délimité par une courbe de Jordan. On considère toute approximation par des polygones simples du réseau de pas $\delta$, dont les bords paramétrés convergent uniformément vers le bord de $D$ et dont les intérieurs contiennent à terme chaque compact de $D$. Lorsque $\delta\downarrow0$, la hauteur $H_\delta$ converge en loi vers $h/(\pi\sqrt g)$, où $h$ est le champ libre gaussien nul au bord, de covariance $2\pi(-\Delta_D)^{-1}$. La convergence a lieu dans $H^s_{\rm loc}(D)$ pour tout $s<-1$. Ici $g=(8/\pi)\arcsin(\sqrt{1+e^{4U}}/2)$ vérifie $4/3<g\leq4$. Le point de Potts à quatre états, $J=U=(\log 3)/4$, est inclus. Les paramètres sont fixés avant d’affiner le réseau. [M1, p. 4, (2.1) et p. 9, théorème 2.3]

Les deux familles d’amas convergent **conjointement** avec la hauteur. Un même champ $h$ détermine les deux collections limites à toutes les profondeurs. La composante qui relie le bord du réseau primal converge séparément, en distance de Hausdorff, vers l’ensemble du champ à deux valeurs $A_{-a,a}(h)$, où $a=\pi\sqrt g/2$. Dans chacune des deux collections, on peut apparier les amas au-dessus de tout diamètre positif dans les deux sens, sans exiger une bijection. L’échelle de l’énoncé est le pas du maillage d’un domaine fixé. [M1, p. 7–9, définition 2.1 et théorème 2.3] · [Manuscrit M1 d’OpenAI, 6 octobre 2026, version figée 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026/main.pdf)

## L’étape finie qui rejoint le cycle 36

**Dans le manuscrit.** Choisissons l’un des courants $N$ et considérons son complément exact $W$ sur l’autre réseau. Cet auxiliaire peut différer du second courant de l’échantillon. Une fois fixés $W$ et ses spins $s$, les contraintes sur les couleurs de $N$ se réduisent à des égalités le long de ses arêtes ouvertes. Chaque composante libre porte alors un signe équiprobable, indépendant de ceux des autres composantes. Une composante dont le signe est prescrit au bord garde ce signe. Cette factorisation sert à reconnaître si deux trous marqués proviennent du même amas. Pour deux adresses fixées d’une même famille, le produit moyen de leurs signes relatifs vaut la probabilité qu’elles aient le même amas fournisseur, avec signe nul aux adresses invalides. Un amas commun donne un produit de 1, deux amas distincts donnent un produit de moyenne nulle. [M1, p. 11–12, lemme 3.1 et p. 91, équation (9.1)]

**Dans le laboratoire.** CYC-0036 fixe la garde $x_1$ d’un anneau pour savoir quels couples d’attaches $(x_2,x_3)$ se prolongent. Dans la famille étudiée, il y a $k\geq3$ couples privés $(a_i,b_i)$, avec $k$ impair, $a_i=b_i$, $x_2=a_1$ et $x_3=a_2$. Garde à 0, les implications $a_i\Rightarrow a_{i+1}$ font le tour de l’anneau et imposent une valeur commune. Garde à 1, les $k$ couples sont libres entre eux. Le laboratoire vérifie cette structure sur les clauses par l’équilibre du graphe d’implications dans chaque tranche. [Démonstration de CYC-0036, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md) · [Bilan et portée du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Traduction et test.** À garde fixée, prenons la loi uniforme sur les prolongements du bloc seul. Une fois les égalités démontrées, la bijection entre prolongements et choix d’un bit par classe libre donne exactement les signes indépendants du lemme 3.1. Un bit $x$ est représenté par $(-1)^x$. Le produit des signes des deux attaches vaut donc toujours 1 dans la première tranche et a une moyenne nulle dans la seconde. Dans celle-ci, l’existence de deux classes libres assure aussi que les quatre couples se prolongent. On retrouve ainsi les six triplets de la relation $x_1\lor(x_2=x_3)$.

Pour $k=3$, j’ai énuméré les six bits privés, conservé les affectations satisfaisant les contraintes et compté les prolongements de chaque paire. La dernière ligne retire seulement l’implication $a_1\Rightarrow a_2$ dans la tranche contrainte.

| Tranche | 00 | 01 | 10 | 11 | Moyenne de $(-1)^{x_2+x_3}$ |
|---|---:|---:|---:|---:|---:|
| Garde à 0 | 1 | 0 | 0 | 1 | 1 |
| Garde à 1 | 2 | 2 | 2 | 2 | 0 |
| Garde à 0, implication retirée | 1 | 0 | 2 | 1 | 0 |

La dernière ligne conserve une moyenne nulle alors que 01 est impossible. Les implications restantes imposent $a_2\leq a_3\leq a_1$. Le cas 10 admet deux choix pour $a_3$, ce qui explique l’annulation. La preuve que les classes sont libres est donc indispensable pour reconstruire le support à partir de leurs signes.

**Verdict.** Le lemme fini de M1 fournit une seconde dérivation de la projection des attaches une fois les égalités certifiées dans CYC-0036. La découverte de ces égalités dans les clauses et la borne de coût restent celles du cycle. La limite gaussienne ne donne ici aucune conclusion supplémentaire sur P contre NP.

**Contrôles effectués.** Lecture ciblée du PDF de 105 pages et de son texte paginé, avec comparaison visuelle des pages 9, 11 et 91. La contre-lecture a porté sur la normalisation de $H_\delta$ par rapport à $2H_\delta$, l’exposant strict $s<-1$, le conditionnement des signes et la liberté effective des classes. L’énumération ci-dessus concerne le bloc avant la contrainte de parité extérieure. L’index Lean fourni ne contient aucune entrée identifiable pour M1. Aucune compilation Lean ni reproduction intégrale de la preuve de convergence n’a été effectuée. Ces vérifications ont été faites par le lecteur de cette fiche, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1, p. 103–105](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-scaling-limit-of-critical-Ashkin-Teller-currents-October-6-2026/main.pdf#page=103)) et les passages qui emploient chaque travail. Les 29 travaux figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/limite-courants-ashkin-teller-travaux-anterieurs.md). Le tableau ci-dessous reprend les appuis décisifs. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Juhan Aru, Avelio Sepúlveda et Wendelin Werner, [*On bounded-type thin local sets of the two-dimensional Gaussian free field*](<https://arxiv.org/abs/1603.03362v3>) | 2019 | M1 [6], p. 71. Identifie par unicité l’ensemble local obtenu en réunissant les composantes explorées. | à verser |
| Juhan Aru, Titus Lupu et Avelio Sepúlveda, [*Excursion decomposition of the 2D continuum GFF*](<https://arxiv.org/abs/2304.03150v2>) | 2023 | M1 [9], p. 83. Identifie les supports et les signes des excursions dans le champ continu. | à verser |
| Hugo Duminil-Copin, Marcin Lis et Wei Qian, [*Conformal invariance of double random currents I: Identification of the limit*](<https://arxiv.org/abs/2107.12985v3>) | 2025 | M1 [15], p. 4. Guide l’exploration récursive des amas et le contrôle de la minceur des ensembles limites. | à verser |
| Hugo Duminil-Copin, Karol Kajetan Kozlowski, Piet Lammers et Ioan Manolescu, [*Gaussian free field convergence of the six-vertex model with −1 ≤ Δ ≤ −1/2*](<https://arxiv.org/abs/2603.06268v1>) | 2026 | M1 [16], p. 102. Fixe la normalisation par l’énergie du test capacitaire et donne une représentation spectrale des hauteurs. | à verser |
| Antoine Jego, Titus Lupu et Wei Qian, [*Conformally invariant fields out of Brownian loop soups*](<https://arxiv.org/abs/2307.10740v2>) | 2023 | M1 [25], p. 83. Donne la convergence jointe des amas de boucles et de leurs mesures d’occupation. | à verser |
| Marcin Lis, [*On boundary correlations in planar Ashkin–Teller models*](<https://arxiv.org/abs/2009.12131v2>) | 2022 | M1 [26], p. 5. Développe la loi du courant en arêtes paires et impaires. | à verser |
| Titus Lupu, [*From loop clusters and random interlacement to the free field*](<https://arxiv.org/abs/1402.0298v7>) | 2016 | M1 [28], p. 82. Couple le champ au système de boucles par les signes des amas. | à verser |
| OpenAI, [*The Gaussian free field limit of integer Lipschitz heights with two-arc boundary data*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-integer-Lipschitz-heights-with-two-arc-boundary-data-October-6-2026/paper.pdf>) | 2026 | M1 [30], p. 57. Identifie les moments du champ en faisant se rapprocher leurs points d’évaluation. | [[3 - Veille OpenAI Math/openai-math-232\|Famille 232, M2]] |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-233/README.md`](../../../fiches/openai-math-233/README.md)
