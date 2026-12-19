---
aliases:
  - "Famille 083 · Une borne uniforme pour la transformée de Hilbert et un test pour les empreintes cubiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-083/README.md"
---

# Famille 083 · Une borne uniforme pour la transformée de Hilbert et un test pour les empreintes cubiques

Statut — Appui circonscrit au contrôle de distance entre deux lois du cycle 17.

Relevé — 2026-11-28

Mots-clés — transformée de Hilbert, champ lipschitzien, affinité de Hellinger, variation totale, empreinte cubique

Concepts — borne, uniforme, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment contrôler l’énergie d’une intégrale sur des segments quand la direction varie d’un point du plan à l’autre ?** On limite la longueur des segments en fonction de la vitesse à laquelle le champ de directions peut tourner. Pour des directions de constante de Lipschitz au plus un, le manuscrit donne une même borne d’énergie pour toutes les coupures intérieures, à rayon extérieur absolu fixé.

**Comment certifier une distance en variation totale au plus 1/8 avec des minorants de masses par profil ?** Pour K mots et des minorants b_y des probabilités, il suffit que la somme des racines de b_y divisée par √K atteigne √63/8. L’affinité de Hellinger avec la loi uniforme donne alors le certificat.

**Cette condition sur l’affinité de Hellinger prouve-t-elle la borne de collision C-169 ?** Elle contrôle la variation totale. Le seuil de collision porte sur la somme des carrés des probabilités et demande une estimation supplémentaire.

## En mots simples

Au point de départ, on fixe une direction et on compare les valeurs d’une fonction de part et d’autre du point. Au point voisin, la direction peut avoir tourné. Sur des segments assez courts, la variation du champ permet de contrôler le recouvrement des rectangles qui suivent ces directions. Il faut encore additionner les contributions de toutes les échelles. On obtient une même borne d’énergie même lorsque la distance minimale tend vers zéro.

## Ce qui a débloqué

- **Familles** — géométrisation, décomposition
- **Sphère de départ** — analyse
- **Transformation** — Passer des segments orientés à des rectangles où une proportion donnée des points suit leur direction, puis recombiner les bandes de fréquences.
- **Sphère d’accueil** — analyse
- **Outil** — Borne maximale des rectangles courts et contrôle de variation pour sommer les paquets. — ancrage : « Au théorème 1.2, une estimation maximale faible contrôle les rectangles courts sur lesquels une proportion prescrite des points suit la direction du rectangle. La preuve l’applique au choix des paquets, puis contrôle leurs sommes résiduelles par une estimation de variation des espérances conditionnelles. »
- **Hypothèse qui rend l’outil applicable** — Le rayon extérieur est adapté à la constante de Lipschitz du champ de directions. — ancrage : « Pour une constante de Lipschitz $L>0$, le changement d’échelle donne la même borne au rayon extérieur $a_*/L$. »
- **Forme d’obstacle levé** — Il fallait obtenir le même contrôle d’énergie quand la coupure intérieure se rapproche de zéro. — ancrage : « Pour des directions de constante de Lipschitz au plus un, le manuscrit donne une même borne d’énergie pour toutes les coupures intérieures, à rayon extérieur absolu fixé. »
- **Ce que l’outil ne donne pas** — Le contrôle de distance entre deux lois passe aux empreintes si leurs masses sont assez bien minorées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

En chaque point du plan, on choisit une direction unitaire. Si elle varie assez lentement d’un point à l’autre, jusqu’où peut-on comparer les valeurs d’une fonction de part et d’autre du point sans trop amplifier son énergie ? L’intégrale suit une droite, dans la direction fixée au point de départ. Les signes opposés des deux côtés viennent du poids $dt/t$.

M1, unique manuscrit de la famille, établit qu’il existe des constantes absolues $0<a_*<1/2$ et $C_*<\infty$ telles que, pour tout champ $v:\mathbb R^2\to S^1$ de constante de Lipschitz au plus un et toute fonction de Schwartz $f$,

$$
H^\epsilon_{v,a}f(x)=\int_{\epsilon<|t|<a}f(x-tv(x))\,\frac{dt}{t},
\qquad
\sup_{0<\epsilon<a_*}\|H^\epsilon_{v,a_*}f\|_2\le C_*\|f\|_2.
$$

Le supremum porte sur les normes déjà calculées. Le champ peut dépendre des deux coordonnées. Pour une constante de Lipschitz $L>0$, le changement d’échelle donne la même borne au rayon extérieur $a_*/L$. Un champ constant autorise tout rayon extérieur fini. La valeur principale symétrique satisfait la borne forte et donc la borne faible $(2,2)$ demandée par Stein. L’entrée est une fonction et un champ sur le plan. Le résultat mesure une norme d’opérateur, sans paramètre de taille en bits. [M1, p. 3, théorème 1.1 et changement d’échelle, p. 86, fin de preuve.] [Manuscrit original du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf)

Au théorème 1.2, une estimation maximale faible contrôle les rectangles courts sur lesquels une proportion prescrite des points suit la direction du rectangle. La preuve l’applique au choix des paquets, puis contrôle leurs sommes résiduelles par une estimation de variation des espérances conditionnelles. [M1, p. 6–7, 31 et 37–38.]

## L’étape réutilisable

**Dans M1.** Pour contrôler un quatrième moment, les auteurs comparent la loi de trois indices soumis à une contrainte additive avec la loi de trois tirages indépendants. Un écart sur un seul événement force un déficit d’affinité entre les lois. L’étape s’applique à deux probabilités quelconques $P,U$ sur un ensemble fini. En notant $H(P,U)=\sum_y\sqrt{P(y)U(y)}$, Cauchy–Schwarz appliquée à $|P-U|=|\sqrt P-\sqrt U|(\sqrt P+\sqrt U)$ donne

$$
\operatorname{TV}(P,U)=\tfrac12\sum_y|P(y)-U(y)|
\ \le\ \sqrt{1-H(P,U)^2}.
$$

La suite de leur preuve utilise des fréquences réelles espacées d’au moins $\Delta>0$ et une probabilité dont la transformée de Fourier a son support dans $(-\Delta/4,\Delta/4)$. Le gain obtenu avec constante un peut alors être répété à plusieurs niveaux. La comparaison de deux lois ci-dessus intervient avant l’utilisation de l’ordre des fréquences. [M1, p. 48–49, proposition 4.1, p. 49–50, preuve du lemme 4.2, notamment (4.7).]

**Au laboratoire.** CYC-0017 tire uniformément une fonction distincte parmi celles réalisables avec au plus $m$ portes sur $n$ entrées. Il compare la loi $P$ d’une empreinte cubique de $k=\lfloor(n-2)/2\rfloor$ bits à l’uniforme $U$ sur $K=2^k$ mots. Le cycle vise une variation totale d’au plus $1/8$ par un critère suffisant sur les collisions, $X=K\sum_yP(y)^2-1\le 1/16$. À $n=m=4$, hors calendrier, le recensement donne 8 360 empreintes nulles sur 13 624 fonctions. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Recensement et portée](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Transfert et calcul.** La même affinité donne un deuxième certificat pour l’étape de variation totale. Si l’on dispose de minorants certifiés $0\le b_y\le P(y)$ par mot, alors $K^{-1/2}\sum_y\sqrt{b_y}\ge\sqrt{63}/8$ suffit pour conclure $\operatorname{TV}(P,U)\le1/8$. Le sens du test permet d’attribuer zéro aux mots dont la masse est inconnue. Au contrôle à quatre entrées, il reste un seul bit. Avec $p=8360/13624=1045/1703$, on a $H=(\sqrt p+\sqrt{1-p})/\sqrt2$. La majoration de M1 donne $\operatorname{TV}\le 0{,}11438$ (arrondi par excès). Le calcul direct donne $|p-1/2|=387/3406$, soit environ $0{,}11362$. Les deux calculs passent le seuil $0{,}125$.

**Verdict.** Le lemme de comparaison fournit un certificat applicable aux fréquences d’empreintes, vérifié ici sur le contrôle fini de CYC-0017. Aux grandes longueurs, il reste à minorer suffisamment les probabilités rapportées à la boule entière. Le test porte sur la variation totale et laisse ouverte la borne de collision C-169. La conclusion analytique sur le champ de directions ne fournit pas ces effectifs.

**Contrôles de lecture.** Lecture ciblée du texte paginé, notamment p. 1–6, 48–52 et 85–86. Comparaison avec les pages PDF 3, 48 et 49 rendues à 200 dpi pour les troncatures, le sens des inégalités et la normalisation de l’affinité. Recalcul numérique à partir des effectifs publiés par les agents, sans réexécution de leur énumérateur. Le titre est absent de l’index Lean fourni à la révision indiquée. Aucune compilation locale ni vérification indépendante de la preuve de 87 pages.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages de preuve qui y renvoient. [M1, p. 87](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=87). Le tableau retient les étapes décisives. [Liste complète des 16 travaux](../../../laboratoire/02_LITERATURE/transformee-directions-lipschitziennes-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael Lacey et Xiaochun Li, *[On a Lipschitz variant of the Kakeya maximal function](<https://arxiv.org/abs/math/0601213>)* | 2006 | [P. 6–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=6) et 31 : borne maximale faible des rectangles courts dont une fraction prescrite suit le champ. | à verser |
| Dominique Lépingle, *La variation d’ordre p des semi-martingales* | 1976 | [P. 5–6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=5) et 38 : borne de variation des espérances conditionnelles, utilisée à l’exposant trois. | à verser |
| Pavel Zorin-Kranich, *[Weighted Lépingle inequality](<https://arxiv.org/abs/1908.05937>)* | 2020 | [P. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=6) et 38 : énoncé appliqué de cette inégalité, au carré intégrable et avec poids constant. | à verser |
| Roger L. Jones, Andreas Seeger et James Wright, *Strong variational and jump inequalities in harmonic analysis* | 2008 | [P. 37–38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=37) : comparaison entre troncatures lisses en fréquence et espérances conditionnelles. | à verser |
| Francesco Di Plinio, Shaoming Guo, Christoph Thiele et Pavel Zorin-Kranich, *Square functions for bi-Lipschitz maps and directional operators* | 2018 | [P. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-uniform-Hilbert-transform-estimate-for-Lipschitz-directions-September-25-2026/main.pdf#page=12) : réduction du problème complet aux bandes de fréquences, adaptée aux deux extrémités de troncature. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-083/README.md`](../../../fiches/openai-math-083/README.md)
