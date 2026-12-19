---
aliases:
  - "Famille 072 · Jusqu’où une application conforme peut-elle comprimer les longueurs ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-072/README.md"
---

# Famille 072 · Jusqu’où une application conforme peut-elle comprimer les longueurs ?

Statut — Lecture scientifique ciblée des deux prépublications d’OpenAI
Relevé — 2026-11-28
Mots-clés — conjecture de Brennan, spectre des moyennes intégrales, conjecture de Kraetzer, appariement par rang
Concepts — borne, uniforme, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**À quelle vitesse la moyenne de l’inverse du module de la dérivée peut-elle croître près du bord du disque ?** À la puissance moins un, l’exposant de croissance est strictement inférieur à un quart pour toute la classe des applications holomorphes injectives normalisées. M2 obtient l’écart en appariant les hauteurs des points critiques et en excluant l’égalité. L’écart n’est pas chiffré.

**Comment un appariement par rang certifie-t-il le signe du solde du panel du cycle 39 ?** Les douze types négatifs de poids huit se couplent à huit types de poids 208 et quatre de poids 120, tous positifs et distincts. Cela compense la totalité des 96 unités négatives.

**Quelle partie du problème reste ouverte après cette compensation discrète ?** L’appariement utilise les scores connus de cette famille. Le signe et la taille du solde global à des longueurs arbitrairement grandes restent à déterminer.

## En mots simples

Une application qui conserve les angles peut écraser les longueurs près du bord. Une moyenne qui donne plus de poids aux petites dérivées mesure cette compression. Si elle croissait trop vite, on pourrait construire une loi sur des applications pour lesquelles on compare les sommets et les cols d’un potentiel. Chaque col reçoit un sommet au moins aussi haut. En excluant le cas d’égalité, on abaisse strictement la borne sur la croissance de la moyenne.

## Ce qui a débloqué

- **Familles** — contradiction, combinatoire
- **Sphère de départ** — analyse
- **Transformation** — Passer d’une croissance supposée des moyennes à un comptage par hauteur des maxima et des selles d’un potentiel. M1 obtient la borne à la puissance moins deux et M2 traite séparément la puissance moins un.
- **Sphère d’accueil** — analyse
- **Outil** — Apparier les selles et les maxima classés par hauteur, puis exclure l’égalité dans le cas de la puissance moins un. — ancrage : « Son appariement strict, puis l’exclusion du cas d’égalité par le principe du minimum pour les fonctions harmoniques, donnent l’écart du théorème. »
- **Hypothèse qui rend l’outil applicable** — À chaque seuil, les maxima finis sont au moins aussi nombreux que les selles au-dessus du seuil. — ancrage : « À tout seuil $h>0$, parmi les points de hauteur au moins $h$, il y a au moins autant de maxima finis que de points selles. »
- **Forme d’obstacle levé** — Transformer une domination des effectifs à tous les seuils en un partenaire assez haut pour chaque selle. — ancrage : « En triant séparément les deux listes par hauteur décroissante, chaque selle reçoit le maximum de même rang, au moins aussi haut. »
- **Ce que l’outil ne donne pas** — La preuve de M2 donne un gain strict pour la puissance moins un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats de la famille

Une application conforme peut comprimer fortement les longueurs près du bord d’un domaine. Sur le disque unité $D$, on mesure cette compression en faisant la moyenne de $\lvert f'\rvert^t$ sur le cercle de rayon $r$. Pour $t<0$, les petites dérivées pèsent davantage. On note ici cette moyenne $M_t(f,r)$. Le spectre $B_S(t)$ prend, pour chaque application, l’exposant de croissance de cette moyenne lorsque $r$ tend vers 1, puis le supremum de ces exposants sur la classe $S$ des fonctions holomorphes injectives avec $f(0)=0$ et $f'(0)=1$. Les paramètres sont le rayon et la puissance. Les théorèmes portent sur des fonctions analytiques sans taille d’encodage prescrite. [M1, p. 2, définitions]

**M1 établit la plage optimale d’intégrabilité de Brennan.** Soit $W$ un domaine plan simplement connexe dont la frontière dans la sphère de Riemann contient au moins deux points. Pour toute bijection conforme $\phi:W\to D$ et tout $4/3<s<4$, l’intégrale de $\lvert\phi'\rvert^s$ sur $W$ est finie. Le domaine peut être non borné et son bord irrégulier. Le changement de variables $f=\phi^{-1}$ donne la puissance $t=2-s$ sur le disque, donc $-2<t<2/3$. La fonction de Koebe $f(z)=z/(1-z)^2$ fait diverger les intégrales aux deux extrémités. [M1, p. 2, équation (1.1) et théorème 1.1 · p. 3, corollaire 1.2]

Le résultat radial est uniforme. Pour tout $\varepsilon>0$, un même $C_\varepsilon<\infty$ donne $M_{-2}(f,r)\le C_\varepsilon(1-r)^{-1-\varepsilon}$ pour tout $f\in S$ et $1/2\le r<1$. L’exposant optimal est $B_S(-2)=1$, et plus généralement $B_S(t)=|t|-1$ pour tout $t\le-2$. Comme conséquence pour les espaces de Sobolev homogènes, la composition $u\mapsto u\circ\phi$ envoie continûment les fonctions de gradient dans $L^p(D)$ vers celles de gradient dans $L^q(W)$, où $q=ps/(p+s-2)$, pour $2<p<\infty$ et $4/3<s<4$. Pour $p=\infty$, on obtient $q=s$. [M1, p. 2, théorème 1.1 · p. 26, corollaire 7.1 · p. 29, corollaire 7.4] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf)

**M2 réfute la prédiction de Kraetzer à la puissance $-1$.** Il existe $0<\varepsilon<1/4$ et $C<\infty$ tels que $M_{-1}(f,r)\le C(1-r)^{-1/4+\varepsilon}$ pour tout $f\in S$ et $1/2\le r<1$. L’exposant est donc strictement inférieur à $1/4$, y compris sur la sous-classe des applications à image bornée où Kraetzer prédisait $1/4$. La preuve ne chiffre pas l’écart et laisse ouverte la valeur en $+1$. M2 construit sa propre preuve. Appliquée à M1, l’inégalité de Cauchy-Schwarz $M_{-1}\le\sqrt{M_{-2}}$ donne seulement un exposant $1/2+\varepsilon/2$. [M2, p. 1, équation (1) · p. 2, théorème 1.1 et §1.2] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf)

## Le mécanisme qui passe au calcul discret

**Dans les manuscrits.** En supposant que les moyennes croissent trop vite, les auteurs construisent une loi sur des applications du demi-plan. Pour presque toute application sous cette loi et presque toute cible, les points critiques d’un potentiel se comptent par hauteur. À tout seuil $h>0$, parmi les points de hauteur au moins $h$, il y a au moins autant de maxima finis que de points selles. Le pôle éventuel est exclu du compte. En triant séparément les deux listes par hauteur décroissante, chaque selle reçoit le maximum de même rang, au moins aussi haut. M2 écarte les égalités de valeurs critiques pour presque toute cible. Son appariement strict, puis l’exclusion du cas d’égalité par le principe du minimum pour les fonctions harmoniques, donnent l’écart du théorème. [M1, p. 5, §1.3 · p. 19, lemme 5.5 · p. 21–22, proposition 5.6 · M2, p. 9, lemme 5.1 · p. 11, proposition 5.3 · p. 14, lemme 7.1]

**Dans le laboratoire.** À $n=M=49$ (entrées et budget de portes), le cycle 39 regroupe les fonctions booléennes distinctes en classes de 256 selon les corrections possibles sur trois entrées. Chaque classe apporte un score signé au solde. Dans la famille recensée, tous les types ont la même multiplicité. Les scores bruts des types forts sont $-8$ pour 12 types, $+16$ pour 24, $+40$ pour 24, $+120$ pour 4 et $+208$ pour 8. Les types faibles contribuent zéro au solde étudié. [Rapport du cycle 39](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md) · [Relevé des profils forts à 49 entrées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt)

**Transfert vérifié.** La hauteur devient la valeur absolue du score. En ordre décroissant, les douze types négatifs, tous de poids 8, ont pour partenaires huit types de poids 208 puis quatre de poids 120. Chaque partenaire est distinct. Tous les autres scores forts sont positifs. Cela certifie le signe du solde et explique la compensation entière des $12\times8=96$ unités négatives. La somme exacte redonne $24\times16+24\times40+4\times120+8\times208-96=3392$. Avec la multiplicité commune $m$ et le volume $V_{49}$ des fonctions réalisables, cela donne $3392m/(8V_{49})=424m/V_{49}$, valeur du cycle. Pour étendre le certificat au reste, il faudrait établir la domination des effectifs à chaque seuil en comptant les multiplicités réelles. Le théorème d’indice qui fournit cette domination pour les fonctions conformes porte sur des points critiques du plan. Les autres classes de circuits restent à mesurer.

**Verdict.** L’appariement par rang fournit un certificat discret de la compensation déjà établie sur cette famille du cycle 39. Le solde global à des tailles arbitrairement grandes demeure ouvert.

**Contrôles et portée.** Lecture ciblée des textes paginés et vérification sur les images à 200 dpi de passages des pages PDF 2, 3, 19, 21, 26 et 29 de M1 et 2, 11 et 14 de M2. La contre-lecture a distingué les deux extrémités ouvertes de l’intégrale d’aire, la perte arbitraire de M1 et le gain existentiel de M2. Les profils du relevé local ont été triés et additionnés à nouveau. L’index Lean fourni recense `OAI.Brennan.main_theorem`, `OAI.Brennan.Sharp.sharp_endpoints` et `OAI.StrictInverseFirstPower.main`. Ce constat documentaire ne vérifie ni les journaux de compilation ni chaque étape des preuves. Aucune compilation Lean locale et aucun audit indépendant n’ont été effectués pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=30), [M2, p. 14–15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=14) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Peter L. Duren, *Univalent Functions* | 1983 | Donne la compacité des familles normalisées et l’injectivité de la limite non constante. [M1, p. 7, réf. Dur83](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=7) Borne la dérivée et la distorsion des applications injectives du disque. [M2, p. 3, réf. Dur83](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=3) | à verser |
| Gerald B. Folland, *Real Analysis: Modern Techniques and Their Applications* | 1999 | Justifie le changement de variables avec multiplicité et l’échange des intégrales. [M1, p. 24, réf. Fol99](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=24) Représente une forme linéaire positive par une mesure sur les applications normalisées. [M2, p. 5, réf. Fol99](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=5) | à verser |
| Vladimir Gol’dshtein et Alexander Ukhlov, *Brennan’s conjecture for composition operators on Sobolev spaces* | 2013 | Convertit l’intégrabilité de la dérivée en borne de composition entre espaces de Sobolev. [M1, p. 29, réf. GU13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=29) | à verser |
| Heinz Hopf, *Über die Drehung der Tangenten und Sehnen ebener Kurven* | 1935 | Fixe le signe du nombre de tours du vecteur tangent d’une courbe fermée simple. [M1, p. 20, réf. Hop35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=20) Calcule l’indice du champ le long des courbes de niveau. [M2, p. 10, réf. Hop35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=10) | à verser |
| John M. Lee, *Introduction to Smooth Manifolds* | 2013 | Applique la formule de Green sur un anneau pour traiter le zéro de la fonction. [M1, p. 27, réf. Lee13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=27) | à verser |
| Yiannis N. Moschovakis, *Descriptive Set Theory* | 2009 | Permet d’énumérer mesurablement les branches locales de points critiques. [M1, p. 22, réf. Mos09](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=22) Justifie la mesurabilité de l’énumération des points critiques. [M2, p. 11, réf. Mos09](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=11) | à verser |
| James R. Munkres, *Topology* | 2014 | Sépare le plan en deux composantes au moyen d’une courbe simple fermée. [M1, p. 20, réf. Mun14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=20) | à verser |
| Arthur Sard, *The measure of the critical values of differentiable maps* | 1942 | Écarte un ensemble de cibles de mesure nulle formé des valeurs critiques. [M1, p. 19, réf. Sar42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Brennans-conjecture-and-sharp-inverse-square-integral-means-September-24-2026/paper.pdf#page=19) Montre que presque toute cible est une valeur régulière. [M2, p. 9, réf. Sar42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-inverse-first-power-bound-for-univalent-functions-September-24-2026/paper.pdf#page=9) | à verser |

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-masse-et-compensation-des-classes-fortes|Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ?]] (certifie par rang la compensation entre les types forts de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-072/README.md`](../../../fiches/openai-math-072/README.md)
