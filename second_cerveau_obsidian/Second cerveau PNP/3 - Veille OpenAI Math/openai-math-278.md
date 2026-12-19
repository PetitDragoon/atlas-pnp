---
aliases:
  - "Famille 278 · Une densité électronique qu’aucun ensemble de Kohn–Sham ne reproduit"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-278/README.md"
---

# Famille 278 · Une densité électronique qu’aucun ensemble de Kohn–Sham ne reproduit

Statut — Prépublication lue. Appui méthodologique à un certificat de coupe de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — densité électronique, Kohn–Sham, potentiel local, principe de Pauli, mélange d’états, glace  
Concepts — modele, borne, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Comment montrer qu’une densité électronique reste impossible à reproduire même en mélangeant plusieurs états de plus basse énergie ?** Pour la molécule étudiée, trois électrons doivent se répartir entre des orbitales dont la première ne peut en accueillir que deux. Sur le plan médian, la densité décroît trop lentement pour provenir d’un potentiel de la classe étudiée.

**Quelle classe de potentiels d’électrons indépendants échoue à représenter la densité du contre-exemple ?** Les auteurs excluent tout potentiel réel local indépendant du spin de L^(3/2)(ℝ³)+L∞(ℝ³) pour leur molécule à trois électrons et deux noyaux de charges égales.

**Un mélange d’orientations valides peut-il dépasser les sept sorties de la coupe de CYC-0026 ?** Chaque orientation individuelle respecte cette capacité. La même borne vaut pour l’espérance du nombre de sorties dans tout mélange, alors que le motif en prescrit huit.

## En mots simples

Pour imiter une molécule, on remplace ses électrons en interaction par des électrons indépendants soumis à une même force locale. On peut même mélanger plusieurs états de plus basse énergie. Pourtant, la première orbitale ne peut accueillir que deux électrons sur les trois. Cette contrainte impose un potentiel dont les effets loin des noyaux sont incompatibles avec la densité observée sur leur plan médian.

## Ce qui a débloqué

- **Familles** — variations, spectral
- **Sphère de départ** — physique mathématique
- **Transformation** — Tester la densité sur le plan médian après avoir identifié le potentiel imposé par la minimisation à densité fixée.
- **Sphère d’accueil** — analyse
- **Outil** — Minimiser sur un angle impair pour construire les deux orbitales. — ancrage : « Une minimisation sur un angle impair fournit deux orbitales $g,h$ avec $g^2+h^2=n$. »
- **Hypothèse qui rend l’outil applicable** — À densité fixée, tout potentiel local contribue à l’énergie par la même intégrale pour les états comparés. — ancrage : « À densité fixée, l’énergie due à un potentiel local $v$ est toujours $\int vn$. »
- **Forme d’obstacle levé** — Il fallait contraindre tous les mélanges malgré la liberté de choisir leurs constituants. — ancrage : « Par le principe de Pauli, le poids des électrons dans cette orbitale, ses deux spins compris, est au plus deux dans tout ensemble. »
- **Ce que l’outil ne donne pas** — Le contre-exemple est établi pour une classe déterminée de potentiels.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une molécule, tous les mélanges permis

La densité indique où l’on trouve les électrons, après avoir additionné les contributions de leurs spins. Peut-on reproduire exactement cette densité en supprimant la répulsion entre électrons et en ajustant le potentiel qui agit sur chacun d’eux ? On autorise même un tirage au hasard entre plusieurs états de plus basse énergie du système de remplacement. L’unique manuscrit de la famille construit une molécule pour laquelle cette liberté échoue. [M1, p. 1, théorème 1.1.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Coulomb-Ground-State-Density-without-Kohn-Sham-Ensemble-Representation-September-25-2026/paper.pdf)

**Énoncé.** En dimension trois, avec $D=10^{200}$, il existe un entier positif fini $Z$ tel que les deux noyaux de charge $Z$ en $(0,0,\pm D/Z)$ et leurs trois électrons en interaction admettent un état fondamental absolu normalisé $\Psi$ dans le secteur $S_z=1/2$. Aucun potentiel scalaire local réel $v\in\mathcal V=L^{3/2}(\mathbb R^3)+L^\infty(\mathbb R^3)$, commun aux deux spins, n’admet d’ensemble fondamental sans interaction de même densité presque partout. Un ensemble peut avoir un rang quelconque et employer des états complexes. Le secteur indiqué sert à choisir $\Psi$ et ne restreint pas le concurrent. Les potentiels dépendant du spin, non locaux ou appartenant à des classes distributionnelles plus larges restent hors du théorème. [M1, p. 1–2, théorème 1.1 et portée.]

**Paramètres.** Le nombre d’électrons est fixé. Pour chaque $D$ assez grand fixé, la conclusion vaut pour tout entier $Z\ge Z_0(D)$. Pour la valeur particulière de $D$ ci-dessus, l’équation (7.10) choisit $Z=2+\lceil\sup_{0<t\le1}\mathbf1_{\mathcal B}(t)/t\rceil$. L’ensemble $\mathcal B$ contient les couplages qui échouent aux conditions spectrales ou variationnelles auxiliaires. Le lemme 7.4 montre que $\mathcal B$ évite un voisinage de zéro. Le choix est exact, sans valeur décimale ni majorant numérique effectif annoncé. Il n’y a ici ni entrée booléenne de longueur variable ni estimation de temps de calcul. [M1, p. 38, théorème 6.5, et p. 41, définition 7.3 et lemme 7.4.]

## Pourquoi l’obstruction s’étend à tout ensemble

1. En coordonnées dilatées, la répulsion a pour coefficient $\lambda=1/Z$. Le principal canal de retrait d’un électron s’annule par symétrie sur le plan médian. Le premier terme non nul d’un canal complémentaire y paraît à l’ordre quatre en l’inverse de la distance. À couplage positif assez petit **fixé**, $\sqrt{n(p,0)}\ge c_\lambda e^{-kp}p^{\beta-4}$ pour tout rayon plan $p$ assez grand, avec $c_\lambda>0$, $k=\sqrt{2(E_2-E_3)}>0$ et $\beta=(2-2\lambda)/k-1$. Les $E_j$ sont les énergies fondamentales à $j$ électrons du système dilaté. [M1, p. 5, proposition 2.1, p. 9, proposition 3.1, et p. 15, lemme 3.4.]
2. Une minimisation sur un angle impair fournit deux orbitales $g,h$ avec $g^2+h^2=n$. L’orbitale $g$ est positive et vaut $\sqrt n$ sur le plan. Son potentiel formel est $V=\Delta g/(2g)$. Une inégalité de Poincaré pondérée donne un écart d’énergie $d>0$ hors de la première orbitale. Par le principe de Pauli, le poids des électrons dans cette orbitale, ses deux spins compris, est au plus deux dans tout ensemble. Sur un poids total de trois, il reste au moins une unité soumise à l’écart $d$. D’où $T[\Gamma]+\int Vn\ge d(3-2)=d$ pour tout ensemble de densité $n$ et d’énergie cinétique $T[\Gamma]$ finie. Le déterminant avec deux occupations de $g/\sqrt2$ et une de $h$ atteint la borne. [M1, p. 23, proposition 4.3, p. 27, proposition 4.6, et p. 30–31, proposition 5.1.]
3. À densité fixée, l’énergie due à un potentiel local $v$ est toujours $\int vn$. Si un ensemble fondamental représentait $n$, le déterminant précédent atteindrait donc lui aussi l’énergie fondamentale. Son équation impose $v=V+\mathrm{constante}$. Or l’appartenance de $V$ à $\mathcal V$ imposerait, par translation des équations orbitalaires à l’infini, une trace plane de $g$ de carré intégrable avec le poids $e^{2ap}$ pour un $a>k$. La borne du premier point force au contraire une intégrale au moins proportionnelle à $\int^\infty e^{2(a-k)p}p^{2\beta-7}\,dp=\infty$. La puissance vient du carré de l’amplitude et de la mesure plane $2\pi p\,dp$. La preuve distingue ainsi une densité que réalise un déterminant et une densité que ce déterminant réaliserait **à l’énergie fondamentale** d’un potentiel admissible. [M1, p. 31–32, proposition 5.2, et p. 37–38, théorème 6.4.]

Il en découle aussi que le minimum cinétique d’ensemble, vu comme fonction de la densité, n’a aucun sous-gradient dans $\mathcal V$ à la densité physique considérée. Aucun potentiel de cette classe ne représente la variation unilatérale de l’énergie de Hartree–échange–corrélation le long de **tous** les segments vers les densités du domaine commun d’énergie finie. [M1, p. 43, corollaire 8.1.]

## Transfert au certificat de glace du cycle 26

**Fait du laboratoire.** Pour toute période paire dès quatre, le motif étudié impose huit sorties d’une région de huit sites contenant neuf liaisons internes. Le bord a donc $4\times8-2\times9=14$ liaisons. Comme chaque site doit avoir deux entrées et deux sorties, exactement sept liaisons en sortent dans toute orientation valide. La coupe suffit au refus, alors que les contrôles locaux acceptent le motif. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence de transfert.** L’opération commune à la proposition 5.1 et au certificat de glace consiste à borner une occupation par une capacité, puis à additionner avec des poids positifs. Sur les huit liaisons prescrites, appelons $p_i$ la probabilité que la flèche $i$ pointe vers l’extérieur dans un mélange quelconque d’orientations valides. Chaque orientation satisfait au plus sept prescriptions. En prenant l’espérance, on obtient $\sum_{i=1}^{8}p_i\le7$, quelles que soient les dépendances entre les huit flèches. Cela donne un test sur des observations probabilistes, même si aucune flèche n’est annoncée avec certitude.

**Test d’égalité.** En période quatre, le flot a produit une orientation après chacun des huit retraits unitaires. J’ai recalculé ces huit orientations sur les 128 sites et 256 liaisons et vérifié la règle des deux entrées sur chaque site. Chaque orientation réussit les sept prescriptions conservées et échoue uniquement sur celle retirée. En mélangeant ces témoins à poids $1/8$, chaque flèche sort avec probabilité $7/8$. La plus grande probabilité minimale simultanée sur ces huit flèches est donc exactement $7/8$ en période quatre. La borne supérieure s’applique à toutes les périodes du motif. L’atteinte de l’égalité a été contrôlée ici en période quatre seulement. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Fiche du motif]] · [Mesures de référence](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

**Verdict.** Appui local à CYC-0026 pour étendre une obstruction de capacité aux marges d’un mélange. Le choix de la région et la capacité sept proviennent de la preuve de glace. L’inégalité ne décide pas si des marges arbitraires proviennent d’orientations valides et ne fournit aucune borne de complexité pour SAT.

**Contrôles et portée.** Lecture ciblée du texte paginé des huit sections de M1. Les pages PDF 1, 9, 31, 38, 41 et 43 ont été relues en image à 200 ppp pour vérifier exposants, quantificateurs, sens de la borne, choix de la charge et portée fonctionnelle. Le calcul de $7/8$ utilise le flot du laboratoire et une moyenne exacte. La charge et les estimations spectrales de M1 n’ont pas été reproduites numériquement. Aucune déclaration correspondant à M1 n’a été repérée dans l’index Lean fourni et aucune compilation locale n’a été effectuée. Cette contre-lecture est celle du rédacteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 43–45](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Coulomb-Ground-State-Density-without-Kohn-Sham-Ensemble-Representation-September-25-2026/paper.pdf>).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Agmon, *Lectures on Exponential Decay of Solutions of Second-Order Elliptic Equations: Bounds on Eigenfunctions of N-Body Schrödinger Operators* | 1982 | M1, réf. [1], p. 37. Pondérer exponentiellement les fonctions dans l’estimation de la queue sur le plan. | à verser |
| S. Fournais et T. Ø. Sørensen, [*Estimates on derivatives of Coulombic wave functions and their electron densities*](<https://arxiv.org/abs/1803.03495v1>) | 2021 | M1, réf. [5], p. 12. Dériver en parallèle dans les directions de translation sans perdre le contrôle près des singularités. | à verser |
| R. L. Frank et R. Seiringer, [*Non-linear ground state representations and sharp Hardy inequalities*](<https://doi.org/10.1016/j.jfa.2008.05.015>) | 2008 | M1, réf. [6], p. 27,31. Réécrire la forme quadratique au moyen de l’état fondamental positif. | à verser |
| P. Gori-Giorgi, T. Gál et E. J. Baerends, [*Asymptotic behaviour of the electron density and the Kohn–Sham potential in case of a Kohn–Sham HOMO nodal plane*](<https://arxiv.org/abs/1109.2204v2>) | 2016 | M1, réf. [8], p. 9. Identifier le canal secondaire sur le plan nodal. Le manuscrit établit lui-même les estimations uniformes. | à verser |
| T. Kato, *Perturbation Theory for Linear Operators* (ISBN 978-3-642-66282-9) | 1995 | M1, réf. [10], p. 7,32. Continuer les projections spectrales isolées et extraire l’équation propre de l’égalité des énergies. | à verser |
| D. Kumar et A. A. Ramabathiran, [*A direct approach to computing the non-interacting kinetic energy functional*](<https://arxiv.org/abs/2507.00321v2>) | 2025 | M1, réf. [12], p. 3. Paramétrer deux orbitales réelles par un angle à densité fixée. | à verser |
| M. Levy, [*Universal variational functionals of electron densities, first-order density matrices, and natural spin-orbitals and solution of the v-representability problem*](<https://doi.org/10.1073/pnas.76.12.6062>) | 1979 | M1, réf. [13], p. 1. Distinguer la recherche d’états à densité prescrite de la minimisation dans un potentiel. | à verser |
| E. H. Lieb, [*Density functionals for Coulomb systems*](<https://doi.org/10.1002/qua.560240302>) | 1983 | M1, réf. [14], p. 1. Poser la recherche contrainte pour les densités coulombiennes. | à verser |
| B. Simon, [*Semiclassical analysis of low lying eigenvalues. I. Non-degenerate minima: asymptotic expansions*](<https://www.numdam.org/item/AIHPA_1983__38_3_295_0/>) | 1983 | M1, réf. [16], p. 27. Localiser la forme pondérée avec deux fonctions de coupure et contrôler le reste. | à verser |
| L. Simon, [*Lectures on PDE*](<https://math.stanford.edu/~lms/lecs-on-pde.pdf>) | 2015 | M1, réf. [17], p. 22,35. Obtenir la régularité locale et la compacité des angles bornés. | à verser |
| Y. Yuan, [*Lecture 7: Calderón–Zygmund estimate*](<https://sites.math.washington.edu/~yuan/class/M583ES19/lec7Calderon-Zygmund.pdf>) | 2019 | M1, réf. [22], p. 22. Améliorer successivement l’intégrabilité des dérivées par des estimations elliptiques intérieures. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-278/README.md`](../../../fiches/openai-math-278/README.md)
