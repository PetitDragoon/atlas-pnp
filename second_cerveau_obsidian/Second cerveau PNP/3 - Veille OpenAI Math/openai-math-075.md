---
aliases:
  - "Famille 075 · Reconstruire presque partout une fonction par sa série de Fourier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-075/README.md"
---

# Famille 075 · Reconstruire presque partout une fonction par sa série de Fourier

Statut — Appui méthodologique à une identité de collision déjà établie au cycle 17. L’estimation asymptotique C-169 reste ouverte.

Relevé — 2026-11-28

Mots-clés — série de Fourier, convergence presque partout, convolution, caractères de Walsh, collisions de profils cubiques

Concepts — asymptotique, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment retrouver presque partout les valeurs d’une fonction périodique quand ses grands pics risquent de faire diverger les sommes de fréquences ?** Le manuscrit suppose que l’amplitude reste intégrable après une pondération logarithmique. Il découpe la fonction en couches de hauteur et contrôle à la fois leurs sommes maximales et la mesure des points écartés. Ces contrôles donnent la convergence de toute la suite.

**Comment les caractères de Walsh expriment-ils la probabilité de collision de deux empreintes indépendantes ?** La moyenne des caractères en Y+Y′ est l’indicatrice de l’égalité. Par indépendance, la collision est la moyenne des carrés des biais des caractères du profil.

**Quelle estimation manque pour obtenir la borne C-169 par cette identité ?** Il faut majorer la somme des carrés des biais sous la loi des fonctions distinctes de taille de circuit bornée aux longueurs prescrites.

## En mots simples

On reconstruit une fonction périodique en ajoutant ses fréquences par ordre de taille. Quelques pics très hauts peuvent perturber de nombreuses sommes successives. On regroupe les valeurs de la fonction par hauteur et on borne l’effet maximal de chaque couche sur les points conservés. Les poids des couches permettent d’additionner ces bornes, tandis que presque chaque point n’est écarté qu’un nombre fini de fois.

## Ce qui a débloqué

- **Familles** — spectral, décomposition
- **Sphère de départ** — analyse
- **Transformation** — Passer de la suite des sommes de fréquences aux maxima sur les couches de hauteur et à la mesure des points écartés.
- **Sphère d’accueil** — analyse
- **Outil** — Découper la fonction en couches de hauteur et sommer les estimations maximales avec la masse des couches. — ancrage : « Après découpage de $f$ en couches de hauteur, la première assure la sommabilité des maxima pondérés par la masse des couches. »
- **Hypothèse qui rend l’outil applicable** — Supposer que la valeur absolue de la fonction reste intégrable après la pondération logarithmique du théorème. — ancrage : « Le manuscrit suppose que l’amplitude reste intégrable après une pondération logarithmique. »
- **Forme d’obstacle levé** — Maîtriser les points écartés en assurant qu’un même point n’est presque jamais exclu une infinité de fois. — ancrage : « La seconde assure que presque tout point ne tombe dans les ensembles exclus qu’un nombre fini de fois. »
- **Ce que l’outil ne donne pas** — Le théorème porte sur la convergence presque partout de la suite.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Une fonction périodique peut être décrite par la contribution de chacune de ses fréquences. Si l’on garde les fréquences entières de $-N$ à $N$ et qu’on les additionne, retrouve-t-on la valeur de la fonction quand $N$ augmente ? L’unique manuscrit de la famille, signé OpenAI et daté du 23 septembre 2026, donne la condition suffisante suivante. Sur le cercle $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ muni de $d\mu=dx/(2\pi)$, pour toute fonction complexe $f$ telle que $\int_{\mathbb T}|f|\log(2+|f|)\,d\mu<\infty$, il existe un ensemble mesurable $N_f$ de mesure nulle tel que, pour tout $x\notin N_f$,

$$
S_N f(x)=\sum_{j=-N}^{N}\widehat f(j)e^{ijx}\longrightarrow f(x).
$$

La convergence porte sur la suite entière des entiers $N\ge0$. L’ensemble exceptionnel peut dépendre de $f$. L’entrée est une fonction sur le cercle, et $N$ est un seuil de fréquence. Le théorème ne donne pas de seuil calculable en fonction d’une précision demandée. [M1, p. 2, théorème 1.1]. [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf)

Pour montrer comment la condition intervient, le manuscrit ramène le cercle à la période $1$. Il considère une densité $\rho\ge0$ d’intégrale $1$ avec $\rho\le e^d$ presque partout, pour $d$ assez grand. Soient $h=\log\log d$ et $M\rho(x)$ le supremum des moyennes de $\rho$ sur les arcs contenant $x$. Sur $G_\rho=\{M\rho\le e^{4h}\}$, l’intégrale de $\sup_{N\ge0}|S_N\rho|$ est au plus $Cd$. Le complément de $G_\rho$ a mesure au plus $C(\log d)^{-4}$. Ces deux estimations jouent des rôles différents. Après découpage de $f$ en couches de hauteur, la première assure la sommabilité des maxima pondérés par la masse des couches. La seconde assure que presque tout point ne tombe dans les ensembles exclus qu’un nombre fini de fois. [M1, p. 70, théorème 10.1 et équation (10.1), et p. 74, équation (10.10) et fin de la preuve.]

## Fait du laboratoire

Le cycle 17 considère toutes les fonctions booléennes sur $n$ entrées réalisables avec au plus $m$ portes binaires. Chaque fonction compte une fois, quel que soit le nombre de circuits qui la réalisent. Deux tirages indépendants et uniformes avec remise peuvent donc donner la même fonction. Le profil $Y$ retient les $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques des monômes $x_1x_2x_i$ avec $3\le i\le k+2$. Pour deux profils ainsi tirés, $Y,Y'$, le cycle mesure $X=2^k\Pr(Y=Y')-1$. Il connaît l’identité qui exprime $X$ comme une somme de carrés de biais de parité. Pour chaque $c\ge1$ et $0<\beta\le1/4$ fixés, C-169 demande $X\le1/16$ à des longueurs $n$ arbitrairement grandes, avec $m=\lfloor 2^{\beta n}/(cn)\rfloor-n-1\ge n$. [Énoncé du cycle 17](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Démonstration du laboratoire, § 1 et 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

## Transfert et contrôle numérique

Dans la preuve du lemme de compression, M1 calcule la probabilité qu’une somme indépendante avec bruit prenne une valeur précise. L’équation (4.21) exprime cette masse, divisée par la masse du bruit en zéro, par une intégrale d’un produit de caractères moyennés. L’indépendance autorise le produit. Le manuscrit utilise ensuite un **minorant** de cette masse pour trouver une région où les phases s’accordent. [M1, p. 6–7, lemme 3.1, et p. 23, équations (4.20)–(4.22).]

**Inférence.** L’opération qui passe au cycle 17 est l’extraction de la probabilité d’une valeur d’une somme par les caractères du groupe. Sur le groupe fini $\mathbb F_2^k$, une collision signifie $Y+Y'=0$. En moyennant les signes $(-1)^{s\cdot z}$ sur les $2^k$ vecteurs $s$, on obtient exactement l’indicatrice de $z=0$ (le produit scalaire est pris modulo deux). Pour $b_s=\mathbb E[(-1)^{s\cdot Y}]$, l’indépendance des deux tirages donne donc

$$
2^k\Pr(Y=Y')=\sum_{s\in\mathbb F_2^k} b_s^2,
\qquad X=\sum_{s\ne0}b_s^2.
$$

Cette traduction laisse les coordonnées d’un même profil entièrement libres de dépendre les unes des autres. Elle retrouve la décomposition du laboratoire sans importer les hypothèses sur le bruit du lemme 3.1. Pour $n=m=4$, le cycle dénombre 8 360 profils égaux à zéro et 5 264 égaux à un. Il y a un seul caractère non constant. Son biais vaut $(8\,360-5\,264)/13\,624=387/1\,703$. Son carré donne $149\,769/2\,900\,209<1/16$, exactement comme le calcul direct à partir des $8\,360^2+5\,264^2=97\,599\,296$ paires ordonnées en collision. C’est un contrôle hors du calendrier de C-169. [Rapport du cycle 17 et effectifs](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Verdict.** La formule de convolution éclaire le calcul exact des collisions du cycle 17. Pour atteindre C-169, il faudrait majorer la somme des carrés pour la loi effective des profils de petits circuits aux longueurs prescrites. Le minorant de masse sur les entiers et la convergence presque partout sur le cercle n’apportent pas cette estimation.

## Vérifications et portée

Le PDF compte 76 pages et le texte paginé fourni possède 76 repères consécutifs. Lecture ciblée du plan, de l’énoncé, du passage par convolution et de la sommation finale. Les rendus des pages PDF 2, 23 et 70 ont servi à contrôler les quantificateurs, la normalisation et le sens des inégalités. Les deux expressions de $X$ ont été recalculées en arithmétique rationnelle à partir des effectifs du laboratoire. La contre-lecture a porté sur l’indépendance des tirages et sur le sens de la borne recherchée. Le relevé laisse les estimations intermédiaires du manuscrit et l’énumération des circuits sans reproduction indépendante.

L’index officiel associe le résultat à la déclaration Lean `OAI.FourierLLogL.paperMain` dans `OAI/Analysis/FourierLLogL/PaperMain.lean`. La lecture de cette entrée atteste le référencement de la formalisation. Aucun journal de compilation tiers n’a été examiné et aucune compilation locale n’a été effectuée. La fiche est une lecture à un seul intervenant. [Index officiel à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 75–76](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=75) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mei-Chu Chang, *A polynomial bound in Freiman’s theorem* | 2002 | Repère les grandes fréquences par un ensemble dissocié. [M1, p. 28, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=28) | à verser |
| Thomas M. Cover et Joy A. Thomas, *Elements of Information Theory* | 2006 | Donne les règles de chaîne et de contraction de l’entropie relative. [M1, p. 5, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=5) | à verser |
| Jean Ginibre, *General formulation of Griffiths’ inequalities* | 1970 | Contrôle les corrélations positives lors de la mise à jour des poids de phase. [M1, p. 25, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=25) | à verser |
| Tuomas Hytönen, *On Petermichl’s dyadic shift and the Hilbert transform* | 2008 | Identifie le noyau issu des moyennes de décalages dyadiques. [M1, p. 72, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=72) | à verser |
| James R. Lee, *Covering the large spectrum and generalized Riesz products* | 2017 | Donne la formulation entropique par produits positifs du contrôle du grand spectre. [M1, p. 28, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=28) | à verser |
| Stefanie Petermichl, *Dyadic shifts and a logarithmic estimate for Hankel operators with matrix symbol* | 2000 | Représente le noyau singulier par moyennes d’opérateurs dyadiques. [M1, p. 3, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=3) | à verser |
| Elias M. Stein, *On limits of sequences of operators* | 1961 | Déduit la borne maximale faible de la convergence presque partout dans l’espace de départ. [M1, p. 75, réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=75) | à verser |
| Jean Ville, *Étude critique de la notion de collectif* | 1939 | Borne le maximum d’une martingale positive à partir du premier temps de dépassement. [M1, p. 55, réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-Fourier-convergence-in-L-log-L-September-23-2026/paper.pdf#page=55) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-075/README.md`](../../../fiches/openai-math-075/README.md)
