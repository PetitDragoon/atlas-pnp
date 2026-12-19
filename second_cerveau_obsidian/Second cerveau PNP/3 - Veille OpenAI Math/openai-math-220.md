---
aliases:
  - "Famille 220 · Une marche qui s’échappe dans une direction avance-t-elle à vitesse positive ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-220/README.md"
---

# Famille 220 · Une marche qui s’échappe dans une direction avance-t-elle à vitesse positive ?

Statut — Appui ciblé à deux calculs de collisions de CYC-0017. Sa conjecture C-169 reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — marche en milieu aléatoire, loi zéro–un directionnelle, vitesse limite, indépendance, collision  
Concepts — modele, comptage, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment exclure qu’une marche s’éloigne indéfiniment dans une direction tout en y avançant à vitesse moyenne nulle ?** On découpe le trajet aux instants de régénération et on contrôle le temps moyen qui sépare deux de ces instants. En dimension au moins deux, si la fuite est presque sûre, que les lignes sont indépendantes de même loi et que toute probabilité de pas a une minoration positive commune, la vitesse limite a une projection strictement positive.

**Quand une probabilité positive de fuite dans une direction garantit-elle une vitesse positive dans cette direction ?** En dimension au moins trois, pour des lignes de transition indépendantes, de même loi et uniformément minorées par une constante positive, la loi du zéro-un donne d’abord la fuite presque sûre. M3 donne alors une vitesse limite déterministe de projection strictement positive dans la direction fixée.

**Quand peut-on factoriser les lectures d’empreintes de deux origines dans le modèle témoin du cycle 17 ?** Une fois les origines fixées, la factorisation vaut si leurs ensembles de cases lues sont disjoints, puisque les bits de la table témoin sont indépendants. Sur le cube à quatre coordonnées avec deux différences, les recouvrements portent la collision moyenne à $11/32$ pour une table partagée, contre $1/4$ pour deux tables indépendantes.

## En mots simples

Un chemin peut aller toujours plus loin tout en passant de plus en plus de temps dans certaines régions. Il faut donc contrôler le temps écoulé autant que la distance gagnée. La preuve découpe la marche en morceaux successifs et montre que leur durée moyenne reste finie. Quand les probabilités de pas satisfont les hypothèses, le chemin gagne ainsi une distance positive par unité de temps dans la direction de fuite.

## Ce qui a débloqué

- **Familles** — décomposition, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Découper le trajet aux régénérations pour passer de la fuite à une vitesse par unité de temps.
- **Sphère d’accueil** — probabilités
- **Outil** — La finitude du temps moyen de régénération permet de conclure sur la vitesse. — ancrage : « La preuve établit que le temps moyen entre deux régénérations est fini. »
- **Hypothèse qui rend l’outil applicable** — La fuite est presque sûre, les lignes de transition sont indépendantes de même loi et leurs entrées ont une minoration positive commune. — ancrage : « En dimension au moins deux, si la fuite est presque sûre, que les lignes sont indépendantes de même loi et que toute probabilité de pas a une minoration positive commune, la vitesse limite a une projection strictement positive. »
- **Forme d’obstacle levé** — Il fallait empêcher les temps d’attente d’annuler le gain de distance moyen. — ancrage : « Un chemin peut aller toujours plus loin tout en passant de plus en plus de temps dans certaines régions. »
- **Ce que l’outil ne donne pas** — La stricte positivité des entrées suffit à la loi du zéro-un de M2, tandis que M3 emploie une minoration commune pour la vitesse.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Trois résultats sur une marche en milieu aléatoire

À chaque site du réseau infini $\mathbb Z^d$, on tire une ligne de $2d$ probabilités qui indiquent vers quel voisin partir. En revenant sur ses pas, la marche retrouve la même ligne. On fixe une direction réelle $\ell$ avant le tirage. L’événement $A_\ell$ signifie que la position $X_n$, projetée sur $\ell$, finit par dépasser définitivement tout seuil. La probabilité $P_0$ moyenne sur le milieu et sur les pas de la marche partie de l’origine. Le paramètre $n$ compte les pas. Les théorèmes concernent la trajectoire infinie.

**M1 · Une dépendance de portée finie.** En dimension $d\ge3$, supposons la loi des lignes stationnaire et ergodique. Toutes les probabilités de pas sont presque sûrement minorées par une même constante déterministe $\kappa>0$. Il existe un entier $R\ge0$ tel que les lignes de deux ensembles déterministes, même infinis, soient indépendantes dès que leur distance en norme maximale dépasse strictement $R$. Alors $P_0(A_\ell)\in\{0,1\}$ pour toute direction non nulle fixée. Dans la preuve, deux chemins disjoints peuvent lire des lignes corrélées. Le lemme 2.1 repère exactement les lignes qui interviennent dans le poids d’un chemin marqué. Au-delà de la distance $R$, l’espérance du produit de ce poids et d’une observation positive se factorise. [M1, p. 1–2, théorème 1.1, et p. 5, lemme 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-directional-zero-one-law-for-finite-range-dependent-random-environments-October-5-2026/directional-zero-one-finite-range.pdf)

**M2 · Des probabilités de pas arbitrairement petites.** En dimension $d\ge3$, si les lignes des différents sites sont indépendantes et de même loi, il suffit que chacune de leurs entrées soit presque sûrement strictement positive pour conclure que $P_0(A_\ell)\in\{0,1\}$ pour chaque $\ell\ne0$ fixé. Les entrées d’une même ligne peuvent dépendre les unes des autres. Le poids d’un chemin prescrit ne dépend que des sites *d’où il est parti*. Deux chemins dont ces ensembles sont disjoints ont donc le même poids joint en milieu partagé qu’en milieux indépendants. Pour exclure la fuite de probabilité positive dans deux sens opposés, la preuve obtient sous cette hypothèse deux bornes incompatibles sur le nombre moyen d’échelles où des morceaux de trajectoires se rencontrent. [M2, p. 2, théorème 1.1, p. 5, lemme 2.1, et p. 32–33, conclusion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-directional-zero-one-law-under-strict-ellipticity-September-23-2026/paper.pdf)

**M3 · De la fuite à la vitesse.** En dimension $d\ge2$, pour des lignes indépendantes de même loi $\nu$ dont toutes les entrées sont uniformément minorées par $\kappa>0$, si $P_0(A_\ell)=1$ pour un vecteur unitaire fixé, alors $X_n/n$ converge presque sûrement vers un vecteur déterministe $v(\nu)$ avec $v(\nu)\cdot\ell>0$. La preuve établit que le temps moyen entre deux régénérations est fini. En dimension $d\ge3$, M2 permet de remplacer la prémisse par $P_0(A_\ell)>0$ sous les autres hypothèses de M3. La conclusion sur la vitesse exige ici à la fois l’indépendance des lignes et leur minoration uniforme. [M3, p. 3, théorème 1.1, p. 5, corollaire 1.2, et p. 57, fin de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Directional-transience-implies-ballisticity-September-23-2026/paper.pdf)

## Deux empreintes partagent-elles la même table ?

**Fait du laboratoire.** CYC-0017 tire uniformément une fonction booléenne $F$ parmi les fonctions *distinctes* sur $n$ entrées réalisables avec au plus $m$ portes. On additionne modulo deux ses quatre valeurs obtenues en faisant varier les deux premières entrées, les autres étant fixées en $t$. Cela donne une table $h(t)$. À une origine uniforme $t$, le cycle observe le mot des $k$ premières différences de $h$ entre $t$ et ses voisins. Pour un mot $y$, soit $q_F(y)$ sa probabilité conditionnellement à $F$, et $p_y=\mathbb E_F q_F(y)$ sa fréquence après tirage de $F$. Le cycle cherche à borner $X=2^k\sum_y p_y^2-1$ par $1/16$ à des tailles arbitrairement grandes, aux budgets prescrits. [Démonstration de CYC-0017, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md) · [Bilan et portée de C-169](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Transfert du second moment.** Dans la preuve du corollaire 4.8 de M3 (p. 31), un même test est appliqué à deux marches indépendantes conditionnellement au milieu partagé. L’espérance conditionnelle du produit est le carré de la moyenne conditionnelle du test. Le manuscrit pondère la loi du milieu proportionnellement au carré de la probabilité de ne jamais redescendre sous le niveau de départ, puis étudie des suites d’échelles gaussiennes. Pour transposer l’opération au cycle, on fixe $F$ et on tire deux origines indépendantes. Elles donnent toutes deux $y$ avec probabilité $q_F(y)^2$. Si on tire aussi deux fonctions indépendantes, cette probabilité devient $p_y^2$. L’excès de collisions dû au partage de la fonction est donc exactement

$$
\sum_y \mathbb E_F[q_F(y)^2]-\sum_y p_y^2=\sum_y \operatorname{Var}_F(q_F(y))\ge0.
$$

Multipliée par $2^k$, cette identité retrouve l’écart entre les deux énergies du cycle. La convergence gaussienne de M3 dépend de sa marche et ne fournit aucune valeur de ces variances pour les petits circuits.

**Transfert de l’indépendance et contrôle fini.** Le cycle utilise aussi un modèle témoin où toutes les valeurs de la table $h$ sont des bits indépendants et équitables. Pour $k=2$, les différences $h(t)\oplus h(t+e_i)$ ne lisent que les trois cases $t,t+e_1,t+e_2$ du cube binaire, avec addition modulo deux. Comme dans le lemme 2.1 de M2, fixer d’abord les deux origines permet de factoriser quand les cases lues sont disjointes. Sur le cube à quatre coordonnées, les 16 déplacements possibles des origines donnent une collision certaine au déplacement nul, de probabilité $1/2$ en $e_1,e_2,e_1+e_2$, et de probabilité $1/4$ aux 12 autres déplacements. La moyenne est $(1+3/2+12/4)/16=11/32$. J’ai énuméré les $65\,536$ tables à 16 cases et sommé, pour chacune, les carrés des quatre effectifs d’empreintes. Les $5\,767\,168$ collisions sur $65\,536\times16^2$ paires ordonnées redonnent $11/32$. Avec deux tables indépendantes, les quatre mots sont équiprobables et la collision vaut $1/4$. Ce test retrouve l’énergie moyenne $4(11/32)-1=3/8$ du modèle témoin. La loi issue du budget de portes ne garantit pas l’indépendance des valeurs lues dans des cases disjointes.

**Verdict.** Les arguments de factorisation et de second moment retrouvent deux étapes précises de CYC-0017. Borner les collisions pour la population réelle des fonctions de petit circuit demeure l’obligation ouverte.

**Contrôles et portée.** Lecture ciblée des trois textes paginés et de leurs conclusions, puis contre-lecture des hypothèses et des formules sur les pages PDF rendues à 200 ppp (M1 et M2, p. 2 et 5, M3, p. 3, 5 et 31). L’index officiel de la révision 3344da59991ed94f9ba711217b29c1d760badfa6 répertorie pour M3 la déclaration Lean « OAI.DirectionalTransience.directional_transience_implies_ballisticity ». Je n’y ai retrouvé aucune entrée aux titres de M1 et M2. La consultation de l’index ne vérifie aucune compilation, et le calcul fini ci-dessus est la seule reproduction effectuée. Lecture par un seul intervenant, sans audit indépendant des démonstrations.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 34–35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-directional-zero-one-law-for-finite-range-dependent-random-environments-October-5-2026/directional-zero-one-finite-range.pdf#page=34), [M2, p. 33–34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-directional-zero-one-law-under-strict-ellipticity-September-23-2026/paper.pdf#page=33), [M3, p. 57–58](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Directional-transience-implies-ballisticity-September-23-2026/paper.pdf#page=57), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 24 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-220-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Francis Comets et Ofer Zeitouni, [*A law of large numbers for random walks in random mixing environments*](<https://doi.org/10.1214/aop/1079021467>) | 2004 | M1, p. 4, réf. [4]. Un tirage indépendant du milieu force une suite prescrite de pas. | à verser |
| OpenAI, [*A directional zero–one law under strict ellipticity*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-directional-zero-one-law-under-strict-ellipticity-September-23-2026/paper.pdf>) | 2026 | M1, p. 26, réf. [12]. Le compagnon fournit l’argument de martingale pour les probabilités conditionnelles des extrémités. | [[3 - Veille OpenAI Math/openai-math-220\|Fiche 220]] |
| Alain-Sol Sznitman et Martin Zerner, *A law of large numbers for random walks in random environment* | 1999 | M2, p. 5, réf. [15]. Les régénérations décomposent le chemin en morceaux indépendants après translation. | à verser |
| Jean Ville, *Étude critique de la notion de collectif* | 1939 | M1, p. 26, réf. [17]. L’inégalité maximale borne la probabilité de franchissement par une martingale positive. | à verser |
| Erwin Bolthausen et Alain-Sol Sznitman, *On the static and dynamic points of view for certain random walks in random environment* | 2002 | M3, p. 31, réf. [5]. Le contrôle des intersections fournit le principe de comparaison des deux milieux. | à verser |
| Alain-Sol Sznitman, *An effective criterion for ballistic behavior of random walks in random environment* | 2002 | M3, p. 11, réf. [21]. Les estimations spatiales sont reliées aux queues des temps de régénération. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-220/README.md`](../../../fiches/openai-math-220/README.md)
