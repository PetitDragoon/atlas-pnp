---
aliases:
  - "Famille 093 · Des projections sous-gaussiennes aux collisions de profils cubiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-093/README.md"
---

# Famille 093 · Des projections sous-gaussiennes aux collisions de profils cubiques

Statut — Lecture ciblée d’une prépublication. Appui au calcul de CYC-0017 par un lemme de la preuve.  
Relevé — 2026-11-28  
Mots-clés — inégalité de Sobolev logarithmique, log-concavité, canal gaussien, biais de parité, collision  
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Quand le risque de grands écarts est faible dans chaque direction, comment contrôler aussi les fluctuations d’une fonction non linéaire sans perdre un facteur par dimension ?** Pour une loi centrée de densité log-concave, un même contrôle des queues dans toutes les directions borne l’entropie du carré de la fonction par la moyenne du carré de sa pente. La constante est indépendante de la dimension. Un contre-exemple conduirait à deux estimations incompatibles de l’information portée par une observation bruitée.

**Comment l’entropie d’un canal bruité donne-t-elle un critère pour les collisions cubiques ?** En observant le signe d’une parité choisie par un masque non nul uniforme, on obtient X au plus égal à 2(K−1)d(t)/t. Une entropie d(t) au plus égale à t/[32(K−1)] suffit au seuil 1/16.

**Pourquoi doit-on garder le masque parmi les observations du canal ?** La pente à bruit pur récupère la moyenne des carrés des biais conditionnels. Oublier le masque donne le carré de leur moyenne et permet aux signes contraires de se compenser.

## En mots simples

Dans chaque direction, on sait qu’un point pris au hasard a peu de chances de se projeter loin du centre. Une fonction qui dépend de plusieurs coordonnées à la fois peut varier d’une manière que ces projections ne montrent pas directement. Sous la condition de forme imposée à la densité, on peut pourtant borner ses fluctuations en mesurant sa pente. Pour le prouver, on suppose que la borne échoue et on ajoute du bruit aux observations. Deux façons de mesurer l’information qu’elles conservent donnent alors des résultats incompatibles.

## Ce qui a débloqué

- **Familles** — contradiction, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Transformer l’échec supposé de la borne d’entropie en deux estimations d’information pour une observation sous bruit.
- **Sphère d’accueil** — information
- **Outil** — Comparer la prédiction du champ sous bruit et l’information disponible le long des contre-exemples. — ancrage : « Dans la preuve par contradiction, la prédiction d’un champ après ajout de bruit conduit à deux estimations incompatibles d’une même quantité d’information. »
- **Hypothèse qui rend l’outil applicable** — La loi doit être centrée, avoir une densité log-concave et satisfaire une borne de queue uniforme sur ses projections linéaires. — ancrage : « Pour une loi centrée de densité log-concave, un même contrôle des queues dans toutes les directions borne l’entropie du carré de la fonction par la moyenne du carré de sa pente. »
- **Forme d’obstacle levé** — Il fallait passer des observations sur les droites à une estimation valable pour les fonctions non linéaires dans l’espace entier. — ancrage : « Si toutes les projections sur une droite d’un vecteur aléatoire ont des queues au moins aussi légères qu’une gaussienne à un facteur d’échelle près, peut-on contrôler les fluctuations d’une fonction non linéaire de ce vecteur ? »
- **Ce que l’outil ne donne pas** — Le profil discret du laboratoire permet d’appliquer l’identité de canal du lemme 2.4. Il sort des hypothèses de densité du théorème principal.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Si toutes les projections sur une droite d’un vecteur aléatoire ont des queues au moins aussi légères qu’une gaussienne à un facteur d’échelle près, peut-on contrôler les fluctuations d’une fonction non linéaire de ce vecteur ? M1, unique manuscrit de la famille, répond positivement pour une loi centrée dont la densité est log-concave. Cela inclut la loi uniforme sur un corps convexe. La même constante vaut en toute dimension [M1, p. 1, théorème 1.1]. [Prépublication du 23 septembre 2026, version étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/paper.pdf)

Précisément, il existe une constante absolue finie $C$ telle que, pour tout $n\geq1$, toute probabilité centrée $\mu$ à densité de Lebesgue log-concave sur $\mathbb R^n$, tout $a>0$ et $V$ de loi $\mu$,

$$
\sup_{\|\theta\|=1}\mathbb E\exp(\langle V,\theta\rangle^2/a^2)\leq2
\quad\Longrightarrow\quad
\operatorname{Ent}_\mu(f^2)\leq Ca^2\int\|\nabla f\|^2\,d\mu
\quad\text{pour toute } f\in C_c^\infty(\mathbb R^n).
$$

À gauche de l’inégalité de conclusion, l’entropie d’une fonction positive $g$ vaut $\int g\log g\,d\mu-(\int g\,d\mu)\log(\int g\,d\mu)$, avec $0\log0=0$. À droite figure la moyenne du carré de la pente euclidienne de $f$. Dans la preuve par contradiction, la prédiction d’un champ après ajout de bruit conduit à deux estimations incompatibles d’une même quantité d’information. La limite le long des contre-exemples est prise à temps et plafond de covariance fixés, avant de choisir ces deux paramètres assez grands [M1, p. 3–5, stratégie et figure 1, p. 63–64, fin de la preuve].

## Le lemme qui s’applique au cycle

**Dans M1.** Le lemme 2.4 exige seulement un signal $S$ de second moment fini, une information auxiliaire $U$ et un bruit gaussien standard $G$ indépendant du couple. Posons $Z_t=\sqrt t\,S+G$ et $d(t)=\mathbb E_U H(\mathcal L(Z_t\mid U)\mid\gamma)$, où $H$ est l’entropie relative et $\gamma$ la loi du bruit. Pour $t\geq0$,

$$
d(t)=\tfrac12\int_0^t\mathbb E\|\mathbb E[S\mid Z_v,U]\|^2\,dv .
$$

L’intégrande croît au sens large. Le manuscrit démontre cette forme conditionnelle d’une identité de canal gaussien attribuée à Guo, Shamai et Verdú [M1, p. 9, lemme 2.4, équation (2.8)].

**Au laboratoire.** CYC-0017 tire uniformément une fonction distincte parmi celles calculables avec au plus $m$ portes sur $n\geq4$ entrées. Son profil $Y$ contient $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques. Avec $K=2^k$ et deux profils indépendants de même loi $Y,Y'$, l’excès de collision au-dessus de l’uniforme est $X=K\Pr[Y=Y']-1$. Le cycle démontre que $X$ est la somme, sur les $K-1$ parités non vides du profil, des carrés de leurs biais. [Démonstration de C-170, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Inférence de transfert.** Tirons un masque $U$ uniformément parmi les $K-1$ vecteurs binaires non nuls, indépendamment de $Y$. Prenons pour signal le signe $S=(-1)^{U\cdot Y}$, où le produit scalaire est calculé modulo deux. Sachant $U=u$, la moyenne de ce signe est le biais $b_u$ de la parité choisie. À $v=0$, l’observation est du bruit pur. Quand $v$ décroît vers zéro, les deux densités gaussiennes conditionnelles aux signes $+1$ et $-1$ tendent vers la même densité. Leur formule de Bayes donne donc $\mathbb E[S\mid Z_v,U]\to b_U$ presque sûrement, en utilisant le même $G$. Ces moyennes étant bornées par un, le lemme donne

$$
2(K-1)d'(0+)=\sum_{u\ne0}b_u^2=X,\qquad
X\leq 2(K-1)d(t)/t\quad(t>0).
$$

Cela fournit un critère suffisant concret pour le seuil du cycle. Il suffirait de majorer $d(t)$ par $t/[32(K-1)]$ à une intensité positive pour obtenir $X\leq1/16$. Conserver le masque parmi les observations est essentiel. En l’oubliant, la pente ferait intervenir le carré du biais moyen, où des signes contraires peuvent se compenser.

## Contrôle et portée

À $n=m=4$, hors calendrier asymptotique, il n’y a qu’une parité. Les deux fibres comptent 8 360 et 5 264 fonctions. Leur biais vaut $387/1703$. La formule donne exactement $2d'(0+)=149769/2900209<1/16$, la collision du cycle. J’ai aussi intégré numériquement la densité du mélange par rapport à $\gamma$, $r_t(z)=e^{-t/2}(\cosh(\sqrt t\,z)+(387/1703)\sinh(\sqrt t\,z))$, en utilisant $d(t)=\int r_t\log r_t\,d\gamma$. Pour $t=0{,}01$ puis $0{,}001$, $2d(t)/t$ vaut environ $0{,}056113$ puis $0{,}052090$. Les quadratures de Simpson sur $[-12,12]$ avec 4 000 et 8 000 subdivisions concordent aux décimales affichées. Les effectifs proviennent de l’expérience du laboratoire. [Données de CYC-0017](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Verdict.** Le lemme 2.4 reformule exactement le calcul des collisions et fournit une condition suffisante à intensité positive. La loi du profil a un support fini, hors des hypothèses de densité du théorème 1.1. Pour la boule entière au budget prescrit, il reste à contrôler l’entropie du canal à des longueurs arbitrairement grandes. Le transfert ne fournit ni cette estimation ni un gain de coût mesuré. [Question C-169 et décision du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

Lecture par un seul intervenant. J’ai repéré les énoncés dans le texte paginé des 65 pages, relu en image à 200 ppp les pages PDF 1, 9, 22 et 64, et distingué le lemme 2.4 du lemme 4.2, qui exige deux densités lisses strictement positives dont la loi de référence est log-concave. J’ai vérifié les facteurs, les conditions d’indépendance et le sens du majorant. Ce contrôle ciblé laisse l’audit indépendant de la preuve ouvert. L’index Lean fourni ne recense aucune entrée au titre de M1. Aucune compilation locale effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 64–65](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-dimension-free-logarithmic-Sobolev-inequality-for-subgaussian-log-concave-measures-September-23-2026/paper.pdf#page=64) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dominique Bakry et Michel Émery, *Diffusions hypercontractives* | 1985 | M1 [2] · Lemme 2.1, p. 6. Le critère de courbure sous forme anisotrope borne l’entropie pour les lois conditionnées par une observation gaussienne. | à verser |
| Michel Ledoux, *Concentration of measure and logarithmic Sobolev inequalities* | 1999 | M1 [14] · §2, p. 7. L’argument de moments exponentiels passe d’une inégalité entropique à la concentration. | à verser |
| Jeff Viaclovsky, *Differential analysis, MIT 18.156: Lecture notes* | 2004 | M1 [20] · §§2–3, p. 8 et 14. Les estimations du potentiel newtonien et la régularité elliptique font passer de solutions faibles à des fonctions lisses. | à verser |
| Dongning Guo, Shlomo Shamai (Shitz) et Sergio Verdú, *Mutual information and minimum mean-square error in Gaussian channels* | 2005 | M1 [9] · Lemme 2.4, p. 9. L’identité du canal gaussien relie information et erreur de prédiction. M1 établit la version intégrée avec information auxiliaire. | à verser |
| Felix Otto et Cédric Villani, *Generalization of an inequality by Talagrand and links with the logarithmic Sobolev inequality* | 2000 | M1 [17] · §2, p. 10. Le théorème 1 transforme la borne d’entropie en inégalité de transport quadratique avec la constante indiquée. | à verser |
| Bo’az Klartag et Eli Putterman, *Spectral monotonicity under Gaussian convolution* | 2023 | M1 [13] · Lemme 3.2. La monotonie sous convolution contrôle la constante lors de la régularisation des contre-exemples. | à verser |
| Young-Heon Kim et Emanuel Milman, *A generalization of Caffarelli’s contraction theorem via (reverse) heat flow* | 2012 | M1 [11] · Lemme 3.2. Le transport par le flot de chaleur intervient dans la contraction utilisée pour la régularisation. | à verser |
| O. S. Rothaus, *Hypercontractivity and the Bakry–Emery criterion for compact Lie groups* | 1986 | M1 [18] · §3, p. 12. Le critère d’existence d’un extrémiseur et son équation logarithmique guident l’argument qui contrôle ici les pertes d’entropie en queue. | à verser |
| Ronen Eldan, Frederic Koehler et Ofer Zeitouni, *A spectral condition for spectral gap: fast mixing in high-temperature Ising models* | 2022 | M1 [7] · §4, p. 22. Le contrôle qui préserve une fonction dans la localisation stochastique guide le choix de la projection. | à verser |
| Yuansi Chen et Ronen Eldan, *Localization schemes: A framework for proving mixing bounds for Markov chains* | 2025 | M1 [6] · §4, p. 22. La dérive d’entropie écrite comme différence de moyennes fournit le modèle du calcul sous localisation. | à verser |
| Kiyosi Itô, *Multiple Wiener integral* | 1951 | M1 [10] · §5, p. 31 et 34. La correspondance avec les intégrales multiples représente les polynômes orthogonaux dans la diffusion. | à verser |
| Huzihiro Araki et Shigeru Yamagami, *An inequality for Hilbert–Schmidt norm* | 1981 | M1 [1] · §6, p. 40. L’inégalité sur les racines carrées de matrices borne l’écart en norme quadratique. M1 donne une preuve en dimension finie. | à verser |
| Salman Beigi, *Sandwiched Rényi divergence satisfies data processing inequality* | 2013 | M1 [3] · §6, p. 42. L’interpolation pondérée des normes matricielles est reprise pour l’application de corrélation positive. | à verser |
| Joel A. Tropp, *Second-order matrix concentration inequalities* | 2018 | M1 [19] · §6.3, p. 48. L’intégration par parties de moments de traces gaussiens majore les moments matriciels. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-093/README.md`](../../../fiches/openai-math-093/README.md)
