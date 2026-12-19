---
aliases:
  - "Famille 330 · Un contre-exemple à l’approximation bornée et un certificat pour apparier des degrés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-330/README.md"
---

# Famille 330 · Un contre-exemple à l’approximation bornée et un certificat pour apparier des degrés

Statut — Appui local sur le prix minimal d’appariement de CYC-0048.  
Relevé — 2026-11-28  
Mots-clés — espace libre de Lipschitz, approximation de rang fini, mesure signée, test lipschitzien, appariement  
Concepts — uniforme, borne, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Peut-on approcher chaque partie compacte aussi précisément que voulu tout en limitant partout l’amplification des distances ?** Dans l’espace construit, chaque compact admet des approximations de rang fini à toute précision. À chaque plafond d’amplification correspond pourtant un bloc où au moins un point d’un ensemble fini reste mal approché.

**La propriété d’approximation d’un espace libre lipschitzien entraîne-t-elle une borne uniforme sur les normes des approximants ?** Le manuscrit construit un espace libre ayant la propriété d’approximation mais dépourvu de la propriété d’approximation bornée.

**Comment une fonction 1-lipschitzienne sur les degrés certifie-t-elle un coût minimal d’appariement ?** La différence de ses sommes sur les deux listes minore tout coût d’appariement. Sur les histogrammes du témoin, le meilleur choix des pentes ±1 atteint exactement le coût du tri.

## En mots simples

On cherche à remplacer une opération par une autre dont les valeurs sont contenues dans un espace de dimension finie. Sur chaque partie compacte, on peut rendre l’erreur aussi petite que voulu. La construction réserve un bloc à chaque plafond de déformation possible. Dans ce bloc, respecter le plafond oblige à mal approcher au moins un point marqué. Une fois les blocs réunis, toute borne commune échoue.

## Le résultat du manuscrit

Peut-on remplacer l’identité par une application linéaire dont l’image est de dimension finie et qui déforme aussi peu qu’on veut un ensemble compact donné ? Le manuscrit donne un espace où l’on peut le faire pour chaque compact et chaque précision, mais où le facteur d’amplification des applications nécessaires dépasse toute borne fixée à l’avance.

M1, unique manuscrit de la famille, travaille sur les réels. À un espace métrique de point de base $o$, il associe l’espace libre $\mathcal F(M)$, engendré puis complété par les évaluations $\delta_x(f)=f(x)$ des fonctions lipschitziennes qui s’annulent en $o$. Deux évaluations sont à distance $\|\delta_x-\delta_y\|=d(x,y)$. Le théorème construit un $M$ dénombrable, non borné, avec une boule fermée bornée non compacte, et $d(x,y)\ge1$ pour tous points distincts. Pour tout compact en norme $C\subseteq\mathcal F(M)$ et tout $\varepsilon>0$, il existe un opérateur linéaire borné de rang fini $T$ tel que $\sup_{u\in C}\|Tu-u\|<\varepsilon$ (propriété AP). Pour chaque réel fini $\lambda\ge1$, imposer en plus $\|T\|\le\lambda$ fait échouer cette garantie (échec de la $\lambda$-BAP). [M1, p. 1, théorème 1.1] [Manuscrit d’OpenAI du 26 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf)

Pour chaque entier $p\ge1$, les auteurs fixent un bloc infini dénombrable $M_p$, de séparation au moins un et de diamètre au plus $B_p=300p^2+150p+5$, puis un ensemble fini d’ancres $A_p$ contenant $o$. Tout opérateur de rang fini de norme au plus $p$ sur $\mathcal F(M_p)$ fait une erreur d’au moins $1/2$ sur **au moins une** évaluation d’ancre. L’ancre en défaut peut dépendre de l’opérateur. Le bloc possède pourtant la $2B_p$-BAP. Ainsi, pour $p=1$, le même bloc échoue à la borne 1 et admet la borne 910. En identifiant les points de base de tous les blocs, on les réunit en un espace qui se rétracte sur chacun sans augmenter les distances. Toute borne globale passerait donc à chacun. L’AP subsiste, car pour un compact et une précision donnés il suffit de conserver puis d’approximer un nombre fini de blocs. Le paramètre $p$ mesure une norme d’opérateur. L’énoncé ne spécifie aucune entrée informatique finie. [M1, p. 2, théorème 1.2, p. 5, proposition 2.1, p. 7–8, §2.3]

**L’étape réutilisée.** À partir d’un opérateur supposé convenir, la preuve obtient, après perturbation, des mesures signées de masse un sur un même support fini. Soustraire deux de ces mesures annule les constantes. Une fonction qui varie d’au plus la distance entre deux points (un test 1-lipschitzien) transforme alors cette différence en un nombre contrôlable. Sur les graphes colorés du manuscrit, les auteurs construisent un test pour chaque arête orientée. La norme de l’opérateur en borne la valeur absolue par $2p$, alors que la moyenne des tests donnerait strictement plus de $11p$. Cette contradiction utilise les graphes et les ancres fixés avant l’opérateur. [M1, p. 13–14, lemmes 4.1–4.2, p. 18, lemme 6.1, p. 19, équations (6.2)–(6.3)]

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — analyse
- **Transformation** — Réunir en un espace des blocs qui mettent en défaut des plafonds de norme successifs.
- **Sphère d’accueil** — analyse
- **Outil** — Identifier les points de base pour que chaque bloc soit l’image d’une rétraction contractante. — ancrage : « En identifiant les points de base de tous les blocs, on les réunit en un espace qui se rétracte sur chacun sans augmenter les distances. »
- **Hypothèse qui rend l’outil applicable** — À chaque plafond entier, un ensemble fini de points du bloc correspondant témoigne d’une erreur. — ancrage : « Tout opérateur de rang fini de norme au plus $p$ sur $\mathcal F(M_p)$ fait une erreur d’au moins $1/2$ sur **au moins une** évaluation d’ancre. »
- **Forme d’obstacle levé** — Une approximation sur chaque compact peut subsister alors que toute borne commune d’amplification échoue. — ancrage : « Le manuscrit donne un espace où l’on peut le faire pour chaque compact et chaque précision, mais où le facteur d’amplification des applications nécessaires dépasse toute borne fixée à l’avance. »
- **Ce que l’outil ne donne pas** — Le certificat d’appariement extrait de la preuve suppose les degrés connus dans chaque classe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que le laboratoire a établi

Dans CYC-0048, chaque classe de 256 corrections d’une table comporte 128 positions paires et 128 impaires. Après le masque étudié, chacune porte un degré entier de 0 à 8, le nombre de basculements retenus vers la couche de coût suivante, avec zéro aux positions écartées. Apparier un degré $i$ à un degré $j$ coûte $|i-j|$. En triant les deux listes, le cycle obtient le coût minimal $W=\sum_{t=1}^8|p_t-q_t|$, où $p_t$ et $q_t$ comptent les degrés au moins égaux à $t$ de chaque côté. Le solde signé brut vaut $C=\sum_{t=1}^8(p_t-q_t)$. [Démonstration du cycle, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

## Transfert et vérification

**Inférence.** La droite finie des degrés $\{0,\ldots,8\}$, munie de la distance usuelle, suffit pour reprendre le test scalaire de M1. Les histogrammes pair et impair ont même masse 128, donc leur différence $\nu$ est une mesure signée de masse nulle. Pour toute fonction 1-lipschitzienne $f$, la somme $\sum_j f(j)\nu(j)$ minore le coût de **chaque** appariement. En effet, chaque paire $(i,j)$ contribue $f(i)-f(j)\le|i-j|$. On peut écrire un certificat qui atteint exactement le minimum. Posons $f(0)=0$ et prenons, du degré $t-1$ au degré $t$, l’incrément $\operatorname{sgn}(p_t-q_t)$, avec $\operatorname{sgn}(0)=0$. En sommant par seuil, on obtient

$$
\sum_{j=0}^8 f(j)\nu(j)
=\sum_{t=1}^8\bigl(f(t)-f(t-1)\bigr)(p_t-q_t)
=\sum_{t=1}^8|p_t-q_t|=W.
$$

Les neuf valeurs de $f$ et l’appariement trié certifient ainsi l’optimalité par deux vérifications élémentaires. Par exemple, pour le type $h=111$, les effectifs aux degrés 0, 1 et 2 sont $(104,16,8)$ du côté pair et $(96,24,8)$ du côté impair. Les autres cases sont vides. Le test vaut zéro au degré 0 et $-1$ ailleurs. Il donne $(-1)(16-24)=8$. Apparier les degrés identiques laisse exactement huit zéros à apparier à huit uns, pour un coût 8. Ici le solde brut est $-8$. [Histogrammes et prix publiés par le laboratoire](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt)

**Portée du contrôle.** Sur les six lignes d’histogrammes couvrant les 64 types du panel, j’ai recalculé le test, le coût trié et le maximum sur les $2^8$ choix de pentes extrêmes $-1,+1$. Les trois valeurs coïncident sur chaque ligne. Avec les multiplicités publiées, les prix totalisent 2 624 et les soldes 2 432, soit respectivement 328 et 304 après division par huit, avant le facteur commun de multiplicité normalisée. Le calcul part des histogrammes fournis. L’énumération des circuits et les histogrammes des classes résiduelles restent en dehors de ce contrôle. [Bilan de CYC-0048](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

**Verdict.** La famille fournit une seconde manière de certifier le prix minimal d’une classe dont les degrés sont connus. La difficulté ouverte de CYC-0048 consiste à maîtriser les classes restantes et leur poids dans l’ensemble des circuits.

**Lecture.** Vérification dans le texte paginé de l’ordre des choix, des hypothèses de rang et des deux bornes de norme, puis contre-lecture sur les images du PDF des pages 1, 2, 14 et 19 pour les théorèmes, le signe de la mesure et l’inégalité finale. Le catalogue Lean figé ne répertorie pas ce manuscrit. Aucune compilation locale. Ces contrôles de lecture et de calcul ont été menés par un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf) et les passages où le manuscrit emploie chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| F. Albiac, J. L. Ansorena, M. Cúth, M. Doucha, [*Lipschitz free p-spaces for 0 <p<1*](<https://arxiv.org/abs/1811.01265v2>) | 2020 | [M1, réf. 1, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=5) · Identifie les coefficients de l’espace libre sur un bloc discret borné. | à verser |
| M. Cúth et O. F. K. Kalenda, [*Lipschitz-free spaces over uniformly discrete metric spaces are 3-Schur*](<https://arxiv.org/abs/2604.01875v1>) | 2026 | [M1, réf. 6, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=5) · Borne ces coefficients et permet d’estimer les troncatures de rang fini. | à verser |
| R. F. Arens et J. Eells, Jr., [*On embedding uniform and topological spaces*](<https://doi.org/10.2140/pjm.1956.6.397>) | 1956 | [M1, réf. 2, p. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=1) · Fournit le modèle des molécules qui représente les différences d’évaluations. | à verser |
| G. Godefroy et N. J. Kalton, [*Lipschitz-free Banach spaces*](<https://doi.org/10.4064/sm159-1-6>) | 2003 | [M1, réf. 10, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=7) · Permet de linéariser les rétractions sur les blocs sans augmenter la norme. | à verser |
| N. J. Kalton, [*Spaces of Lipschitz and Hölder functions and their applications*](<https://kaltonmemorial.missouri.edu/assets/docs/collect2004.pdf>) | 2004 | [M1, réf. 12, p. 7–8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=7) · Linéarise les applications à valeurs vectorielles dans le critère d’approximation. | à verser |
| N. J. Kalton, [*The uniform structure of Banach spaces*](<https://doi.org/10.1007/s00208-011-0743-3>) | 2012 | [M1, réf. 13, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=8) · Traduit l’échec de la borne par le critère non linéaire des réseaux, pour la conséquence du § 2.4. | à verser |
| J. Friedman, [*A proof of Alon’s second eigenvalue conjecture and related problems*](<https://arxiv.org/abs/cs/0405020v1>) | 2004 | [M1, réf. 8, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=9) · Donne le modèle de multigraphe par permutations indépendantes employé pour choisir les blocs. | à verser |
| I. Benjamini et O. Schramm, [*Recurrence of distributional limits of finite planar graphs*](<https://doi.org/10.1214/EJP.v6-96>) | 2001 | [M1, réf. 4, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=9) · Fournit le point de vue des voisinages enracinés pour le choix déterministe d’une suite de graphes. | à verser |
| S. Ben-David, A. M. Childs, A. Gilyén, W. Kretschmer, S. Podder, D. Wang, [*Symmetries, graph properties, and quantum speedups*](<https://doi.org/10.1137/23M1573975>) | 2024 | [M1, réf. 3, p. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=17) · Précédent de la comparaison des longueurs de chemins sans retour utilisée pour orienter les tests. La cohérence nécessaire est démontrée dans M1. | à verser |
| E. J. McShane, [*Extension of range of functions*](<https://doi.org/10.1090/S0002-9904-1934-05978-0>) | 1934 | [M1, réf. 14, p. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-Bounded-Approximation-in-a-Lipschitz-Free-Space-over-a-Uniformly-Discrete-Metric-Space-September-26-2026/main.pdf#page=18) · Prolonge les valeurs scalaires du test d’une arête en conservant sa constante de Lipschitz. | [[3 - Veille OpenAI Math/openai-math-106\|Prolongement sur le tore]] |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-330/README.md`](../../../fiches/openai-math-330/README.md)
