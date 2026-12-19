---
aliases:
  - "Famille 327 · Ce que les marches réversibles révèlent sur la géométrie d’un espace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-327/README.md"
---

# Famille 327 · Ce que les marches réversibles révèlent sur la géométrie d’un espace

Statut — Appui local au majorant du cycle 11 par couplage des tables avant et après masquage.
Relevé — 2026-11-28
Mots-clés — type de Markov, superréflexivité, marche réversible, couplage maximal, masque quadratique
Concepts — borne, uniforme, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Une borne sur les déplacements de toutes les marches réversibles force-t-elle l’existence d’une norme qui éloigne du bord le milieu de deux points séparés ?** Oui, si un même exposant strictement supérieur à un et une même constante conviennent à toutes les marches et à toutes les durées. Si le renormage échouait, les marches construites dans le manuscrit auraient une probabilité fixée de s’éloigner proportionnellement à leur durée.

**Qu’implique un type de Markov d’exposant strictement supérieur à un pour un espace de Banach réel ?** Le manuscrit obtient une norme équivalente uniformément convexe, donc la superréflexivité de l’espace.

**Comment maximiser l’accord entre une loi d’empreintes et la loi obtenue après masquage ?** On met sur chaque valeur commune la plus petite de ses deux masses avant d’apparier le reste. La probabilité d’accord vaut alors un moins leur distance de variation totale.

## En mots simples

On place les états d’une marche aléatoire dans un espace et on compare le déplacement après plusieurs pas à celui d’un seul pas. La même estimation doit tenir pour toutes les durées. Si aucune norme équivalente ne donnait la convexité voulue, on pourrait construire des marches qui ont une chance fixe de s’éloigner proportionnellement au nombre de pas. Pour un exposant supérieur à un, ces marches finiraient par violer l’estimation de départ.

## Ce qui a débloqué

- **Familles** — probabilités, contradiction
- **Sphère de départ** — analyse
- **Transformation** — Traduire l’échec du renormage en une famille de marches réversibles qui contredit l’estimation du déplacement.
- **Sphère d’accueil** — probabilités
- **Outil** — Regrouper les coefficients entre oscillations pour obtenir, avec une probabilité fixe, un déplacement de taille linéaire en la durée. — ancrage : « En regroupant les coefficients entre ces oscillations, on obtient, avec probabilité au moins $3/20$, une somme d’étiquettes de norme au moins $t/24$. »
- **Hypothèse qui rend l’outil applicable** — La constante de type reste fixe quand la durée, la dimension et le nombre d’états augmentent. — ancrage : « Le nombre d’états et la dimension peuvent dépendre de $t$, alors que $K$ est fixé. »
- **Forme d’obstacle levé** — Contredire une borne linéaire en la durée en élevant un déplacement linéaire à une puissance strictement supérieure à un. — ancrage : « Il faudrait donc $(3/20)(t/24)^p\le K^p t$ pour tout $t$, ce qui est impossible pour $p>1$. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux tables masquées, l’appariement donne un majorant qui dépend encore de deux effectifs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Peut-on reconnaître la géométrie d’un espace en observant les déplacements d’une marche aléatoire ? Dans un espace de Banach réel $X$, on associe un point $f(i)$ à chaque état $i$ d’une chaîne de Markov finie. La marche commence sous sa loi stationnaire $\pi$ et satisfait la réversibilité $\pi_i P_{ij}=\pi_j P_{ji}$. Le **type de Markov** d’exposant $p$ demande une constante $0<K<\infty$ telle que, pour toute chaîne de ce genre, toute application $f$ et tout entier $t\ge1$,

$$
\mathbb E\|f(Z_t)-f(Z_0)\|^p
\le K^p t\,\mathbb E\|f(Z_1)-f(Z_0)\|^p .
$$

**M1, unique manuscrit.** S’il existe au moins un $p>1$ pour lequel $X$ satisfait cette borne, alors $X$ admet une norme équivalente uniformément convexe. Pour cette nouvelle norme, deux points de la boule unité séparés d’au moins $\varepsilon>0$ ont leur milieu à une distance du bord minorée en fonction de $\varepsilon$ seul. Cette propriété de renormage définit la superréflexivité. La réciproque était connue. [M1, p. 1, équation (1) et théorème 1.1] [Manuscrit original, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nontrivial-Markov-Type-Forces-Superreflexivity-September-23-2026/paper.pdf)

La preuve part d’un espace qui échoue au renormage. Il fournit une norme sur les suites finies pour laquelle additionner des coefficients voisins est contractant et dont les tranches de dimension finie se plongent dans $X$ avec une distorsion arbitrairement proche de 1. Pour chaque durée $t$, les auteurs construisent une marche réversible à arêtes marquées. Les étiquettes de norme 1 changent de signe quand on inverse une arête. Des sommes partielles de coefficients oscillent entre deux niveaux distants de la longueur d’un mot réduit. En regroupant les coefficients entre ces oscillations, on obtient, avec probabilité au moins $3/20$, une somme d’étiquettes de norme au moins $t/24$. Un relèvement à un réseau fini permet d’appliquer le type de Markov aux sommes d’étiquettes. Il faudrait donc $(3/20)(t/24)^p\le K^p t$ pour tout $t$, ce qui est impossible pour $p>1$. Le nombre d’états et la dimension peuvent dépendre de $t$, alors que $K$ est fixé. [M1, p. 3–5, lemmes 2.1 et 2.3, proposition 2.2 et équation (8) ; p. 8–11, lemme 4.2 et preuve de la proposition 2.2]

## Une étape commune avec le cycle 11

**Dans M1.** Pour transporter des rangs le long d’une transition, les auteurs doivent faire coïncider deux listes tirées selon des lois finies $\mu,\mu'$. Ils placent sur chaque paire identique $(a,a)$ la masse $\min(\mu(a),\mu'(a))$, puis apparient les masses restantes. La probabilité d’accord est exactement $1-\operatorname{TV}(\mu,\mu')$, où $\operatorname{TV}$ est la demi-somme des écarts absolus entre les masses. Aucun couplage ne peut placer davantage sur la diagonale. [M1, p. 5–6, lemme 3.1 et preuve de la proposition 3.2]

**Dans le laboratoire.** Le cycle 11 tire uniformément une table booléenne distincte dans $E_m$, ensemble des fonctions sur $n$ bits réalisables avec au plus $m$ portes binaires. Il ajoute un masque quadratique homogène uniforme $H$ par XOR et compare, après suppression de la partie affine, les deux lois obtenues. L’avantage $B_n$ est le plus grand écart de probabilités d’acceptation parmi les tests du budget $n2^n$. [Énoncé du cycle 11](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md) · [Rapport du cycle 11](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Traduction.** Pour un masque fixé, remplacer les deux lois de listes de M1 par les uniformes sur $E_m$ et $E_m\oplus H$. Ces ensembles ont le même cardinal, donc leur masse d’accord maximale vaut $|E_m\cap(E_m\oplus H)|/|E_m|$. Si $q=\binom n2$ et $m\ge2q$, toute table de $E_{m-2q}$ appartient à cette intersection, car ajouter $H$ coûte au plus $2q$ portes et l’opération est involutive. Deux tables appariées à l’identique le restent après projection et donnent la même réponse à tout test. En moyennant sur $H$, on retrouve $B_n\le1-|E_{m-2q}|/|E_m|$. Le passage transféré est le couplage maximal dans la preuve de M1. Le dénombrement des tables et le coût du masque viennent du laboratoire. [Audit du cycle 11, section « Projection, couplage et croissance »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011-audit.md)

**Contrôle fini refait pour cette fiche.** Sur trois variables, j’ai énuméré les sorties possibles des seize portes binaires sur les fils disponibles, en conservant une seule copie de chaque table. Pour le budget de deux portes, la seconde peut lire la première. Après projection par l’affine interpolée aux quatre pivots, j’ai comparé les effectifs avant et après chacun des huit masques, puis calculé la masse commune des deux lois, le masque étant tiré uniformément.

| Budget $m$ | Tables distinctes | Masse commune après projection et moyenne | Variation totale |
|---:|---:|---:|---:|
| 1 | 38 | $152/304$ | $1/2$ |
| 2 | 152 | $1056/1216$ | $5/38$ |

Les dénominateurs valent $8|E_m|$. Par exemple, la seconde ligne donne $1-1056/1216=5/38$. Ces deux calibrations recoupent l’audit. Elles exercent la formule de masse commune à petite taille, hors de l’hypothèse $m\ge2q=6$ du majorant par le budget réduit.

**Verdict.** Le couplage de M1 retrouve une étape déjà établie du cycle 11. La taille relative de $E_{m-2q}$ dans $E_m$ aux grandes longueurs et le second avantage du cycle restent ouverts. Le théorème sur les espaces de Banach ne les estime pas.

**Portée des contrôles.** Lecture du texte paginé de M1, vérification sur les images originales des pages 1, 5 et 6, contre-lecture des quantificateurs, des inégalités et du calcul sur les tables. L’index officiel associe au théorème la déclaration Lean <code>OAI.MarkovSuperreflexivity.hasNontrivialMarkovType_iff_hasEquivalentUCNorm</code>. J’ai vérifié son inscription au catalogue. Je n’ai ni contrôlé un reçu de compilation tiers ni recompilé la preuve. La lecture et le calcul de cette fiche ont été effectués par un seul lecteur, sans audit indépendant de la fiche. [Index officiel des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nontrivial-Markov-Type-Forces-Superreflexivity-September-23-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| K. Ball, *Markov chains, Riesz transforms and Lipschitz maps* | 1992 | [1] · L’inégalité de type pour les chaînes réversibles est la propriété que la marche construite dans la preuve doit contredire. | à verser |
| A. Brunel et L. Sucheston, *On B-convex Banach spaces* | 1973 | [3] · L’annexe A reprend la construction d’un modèle de suites et les subdivisions pour obtenir la norme ordonnée. | à verser |
| A. Brunel et L. Sucheston, *On J-convexity and some ergodic super-properties of Banach spaces* | 1975 | [4] · L’annexe A cite aussi ce travail pour le passage aux suites dont les subdivisions contrôlent la norme. | à verser |
| A. Brunel et L. Sucheston, *Equal signs additive sequences in Banach spaces* | 1976 | [5] · L’additivité pour les coefficients voisins de même signe fournit le modèle de la norme utilisée au lemme 2.1. | à verser |
| P. Enflo, *Banach spaces which can be given an equivalent uniformly convex norm* | 1972 | [6] · La caractérisation (2) permet de partir d’un espace non réflexif finiment représentable lorsque le renormage échoue. | à verser |
| R. C. James, *Super-reflexive Banach spaces* | 1972 | [7] · Le manuscrit cite également ce travail pour la caractérisation (2) de la superréflexivité par représentation finie. | à verser |
| A. Naor, Y. Peres, O. Schramm, S. Sheffield, *Markov chains in smooth Banach spaces and Gromov-hyperbolic metric spaces* | 2006 | [13] · Pour la réciproque connue, la régularité uniforme de type puissance fournit l’inégalité de déplacement de la marche. | à verser |
| M. I. Ostrovskii, *Connections between metric characterizations of superreflexivity and the Radon–Nikodym property for dual Banach spaces* | 2015 | [14] · Le théorème 2.2 énonce la représentation finie d’une base additive pour les coefficients de même signe, reprise dans l’annexe A. | à verser |
| M. I. Ostrovskii et B. Randrianantoanina, *A new approach to low-distortion embeddings of finite metric spaces into non-superreflexive Banach spaces* | 2017 | [15] · Le §1 cite la formulation par représentation finie qui sous-tend la réduction au modèle ordonné. La preuve requise est donnée en annexe A. | à verser |
| G. Pisier, *Martingales with values in uniformly convex spaces* | 1975 | [16] · Le renormage de type puissance donne, avec la réf. 13, la réciproque du résultat principal. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-327/README.md`](../../../fiches/openai-math-327/README.md)
