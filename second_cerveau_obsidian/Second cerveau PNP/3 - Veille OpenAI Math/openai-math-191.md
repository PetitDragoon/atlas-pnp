---
aliases:
  - "Famille 191 · De l’aire des triangles aux directions d’un tore"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-191/README.md"
---

# Famille 191 · De l’aire des triangles aux directions d’un tore

Statut — Appui local éprouvé pour la construction de témoins du cycle 30

Relevé — 2026-11-28

Mots-clés — triangle de Heilbronn, parabole sur un corps fini, déterminant de Vandermonde, directions du tore

Concepts — borne, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Comment placer beaucoup de points dans un carré pour que même le plus petit de leurs triangles garde une aire assez grande ?** La construction associe aux points des étiquettes qui empêchent certains déterminants d’être petits. On retire ensuite un point de chaque paire ou triplet exceptionnel. Pour tout effectif assez grand, l’aire minimale obtenue gagne une puissance fixe sur l’inverse du carré de l’effectif. Les bornes comparées dans l’introduction laissent ouverte la valeur du meilleur exposant.

**Que garantit le placement des points pour le problème du triangle de Heilbronn ?** Pour tout $n$ assez grand, il existe un placement de $n$ points dans le carré unité où chacun des triangles a une aire au moins $c_1 n^{-2+\eta}$. Les constantes positives sont indépendantes de $n$.

**Comment choisir des directions de tore pour que deux couches survivantes reconnectent le plan ?** Dans $\mathbb F_p^2$, les pas $(s,s^2)$ et $(t,t^2)$ ont pour déterminant $st(t-s)$, non nul pour deux paramètres distincts non nuls. Les deux axes complètent ces directions. Changer ainsi l’attribution construit de nouvelles instances.

## En mots simples

Trois points presque alignés peuvent former un triangle très mince, même si tous les autres triangles sont grands. On choisit des étiquettes de sorte que trois étiquettes distinctes laissent une trace dans le calcul de l’aire. Cette trace exclut une partie des petites valeurs possibles. Un tirage fournit ensuite assez peu de paires ou de triplets indésirables pour qu’on puisse en enlever un point à chaque fois. Il reste le nombre voulu de points, avec la même garantie pour tous leurs triangles.

## Ce qui a débloqué

- **Familles** — algébrisation, probabilités
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Coder l’aire par un déterminant issu d’un corps fini, puis échantillonner des points et éliminer les configurations exceptionnelles.
- **Sphère d’accueil** — algèbre
- **Outil** — La norme du déterminant est isolée dans un coefficient d’un développement en base entière. — ancrage : « Le manuscrit prend sa norme vers le corps premier puis l’isole dans un coefficient d’un développement en base entière. »
- **Hypothèse qui rend l’outil applicable** — Trois étiquettes distinctes assurent que le déterminant de départ est non nul. — ancrage : « Pour trois étiquettes distinctes $x,y,z$, le déterminant des colonnes $(1,t,t^2)$, avec $t=x,y,z$ dans cet ordre, vaut $(y-x)(z-x)(z-y)\ne0$. »
- **Forme d’obstacle levé** — Il fallait éliminer tous les petits triangles en gardant assez de points. — ancrage : « En retirant un indice de chacun, on peut garder $n_r$ points et minorer l’aire de chaque triangle. »
- **Ce que l’outil ne donne pas** — Le gain d’exposant est explicite, mais l’introduction laisse un écart entre les bornes inférieure et supérieure pour la meilleure aire minimale (M1, §1).
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 23–24) et les passages qui reprennent une construction, adaptent un résultat ou identifient le précédent d’une étape de preuve. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Adriano Barlotti, *Un’osservazione sulle k-calotte degli spazi lineari finiti di dimensione tre* | 1956 | [2], §5, lemme 5.1. Une partie affine d’une quadrique elliptique fournit des points sans trois points alignés. M1 assure en outre la taille de l’intersection avec une petite boîte. | à verser |
| F. A. Behrend, *On sets of integers which contain no three terms in arithmetical progression* | 1946 | [3], §1 et construction du §3. Le choix d’une grande base pour éviter les retenues précède l’isolement d’un coefficient du déterminant. | à verser |
| Paul Erdős, *Beweis eines Satzes von Tschebyschef* | 1932 | [7], lemme 3.2 et annexe A. La preuve binomiale de l’existence d’un premier dans un intervalle permet de choisir les modules et de couvrir tous les grands effectifs. | à verser |
| Martin Henk, *Successive minima and lattice points* | 2002 | [8], §2, lemme 2.1. Le théorème sur les minima successifs précède la borne de produit euclidienne, plus faible, que M1 redémontre. | à verser |
| Rudolf Lidl et Harald Niederreiter, *Introduction to Finite Fields and their Applications* | 1994 | [11], §3. Le chapitre 2 fournit les faits sur les corps finis utilisés pour les étiquettes et la norme du déterminant. | à verser |
| K. F. Roth, *On a problem of Heilbronn* | 1951 | [12], appendice cité en M1 §1. La parabole en corps fini attribuée à Erdős donne le déterminant non nul de trois étiquettes distinctes. | à verser |
| R. Salem et D. C. Spencer, *On sets of integers which contain no three terms in arithmetical progression* | 1942 | [15], §1 et construction du §3. Autre précédent du contrôle des retenues en grande base, adapté ici aux produits des trois colonnes. | à verser |
| Henry John Stephen Smith, *On systems of linear indeterminate equations and congruences* | 1861 | [17], §4. La réduction diagonale entière guide la réduction sur un anneau modulo une puissance de premier, y compris pour les matrices singulières. | à verser |
| János Komlós, János Pintz et Endre Szemerédi, *A lower bound for Heilbronn’s problem* | 1982 | [10], §§1 et 8. Précédent pour la sélection dans un échantillon de points à partir des mauvais triplets. M1 se contente de supprimer un indice par défaut et n’emploie pas leur lemme d’indépendance. | à verser |

## Le résultat du manuscrit

On place $n$ points dans le carré unité et on mesure l’aire du plus petit triangle formé par trois points distincts. Trois points alignés donnent une aire nulle. Quelle valeur peut-on garantir en choisissant au mieux le placement ? M1, unique manuscrit de la famille, démontre qu’il existe des constantes absolues $c_1,\eta>0$ et un entier $n_0\ge3$ tels que, **pour tout entier** $n\ge n_0$, **il existe** un placement dont **chaque** triangle a une aire au moins égale à $c_1 n^{-2+\eta}$. Pour $\varepsilon=\eta/2$, le rapport de cette borne à $n^{-2+\varepsilon}$ tend vers l’infini. Cela réfute la majoration conjecturée pour tout $\varepsilon>0$. Ici $n$ compte les points. [M1, p. 2, théorème 1.1 et (1.1)] [Manuscrit d’OpenAI du 25 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf)

La preuve part de la parabole sur un corps fini. Pour trois étiquettes distinctes $x,y,z$, le déterminant des colonnes $(1,t,t^2)$, avec $t=x,y,z$ dans cet ordre, vaut $(y-x)(z-x)(z-y)\ne0$. Le manuscrit prend sa norme vers le corps premier puis l’isole dans un coefficient d’un développement en base entière. Pour les colonnes précises de (3.8), cela exclut tout représentant du déterminant dans l’intervalle fermé $[-\tau,\tau]$ lorsque les étiquettes sont distinctes. Une autre congruence et un dénombrement traitent les triplets exceptionnels, y compris les déterminants nuls. Parmi $2n_r$ points échantillonnés, la preuve obtient un tirage avec moins de $n_r$ paires ou triplets indésirables. En retirant un indice de chacun, on peut garder $n_r$ points et minorer l’aire de chaque triangle. Un encadrement de $n_r$ permet ensuite de traiter tout effectif assez grand. Le gain explicite, recalculé avec les paramètres fixes de (3.1), vaut environ $3{,}18\times10^{-236}$ pour l’exposant $\eta$. [M1, p. 7, (3.1) et lemme 3.1 · p. 8, (3.4) · p. 9, lemme 3.3 · p. 17, proposition 6.3 · p. 21–23, §8, notamment (8.7)]

## Le critère du laboratoire

Dans CYC-0030, une couche de clauses relie chaque site $z$ du tore $\mathbb F_p^2$ au site $z+s$ pour un pas $s$. Après simplification, le détecteur retrouve les $p^2$ auxiliaires ensemble exactement lorsque les pas des couches restantes engendrent le plan. Sur le témoin à $p=11$ et à trois entrées de chaîne, les huit pas survivants sont horizontaux. Le détecteur voit onze lignes de onze sites. Les deux pas verticaux appartiennent aux couches absorbées. La famille écrite autorise le choix des pas du générateur, sous réserve qu’ils soient distincts, non nuls et comprennent les deux vecteurs de base. [Critère et témoin de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md) · [Conditions du générateur](../../../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md)

## Transfert et essai sur les clauses

**Inférence.** La parabole fournit une attribution où deux couches quelconques suffisent. Fixer l’étiquette zéro dans le déterminant de M1 donne, pour $s,t$ distincts et non nuls, $\det((s,s^2),(t,t^2))=st(t-s)\ne0$ dans $\mathbb F_p$. Les $p-1$ pas ainsi obtenus ont des pentes distinctes et non nulles. Ajouter $(1,0)$ et $(0,1)$ donne $p+1$ directions deux à deux indépendantes. Pour un générateur ayant au plus $p+1$ couches, on peut donc inclure les deux axes et choisir tous les autres pas sur cette parabole. Toute paire qui survit certifie le rang deux, même si les deux axes ont disparu.

**Essai exécuté.** J’ai repris en mémoire le témoin brut $11\times11$ de CYC-0030. Aux ancres forcées 4 et 7 j’ai donné respectivement $(1,0)$ et $(0,1)$. Aux huit autres, dans l’ordre de leur numéro, j’ai attribué $(t,t^2\bmod 11)$ pour $1\le t\le8$. Les 45 paires de pas sur les dix couches ont un déterminant non nul. Parmi les huit survivantes, c’est donc le cas des 28 paires, contre zéro dans l’attribution adverse. Sur les 9 884 clauses de la nouvelle formule, le détecteur historique a retrouvé les **121 auxiliaires**. Les **1 211 indices** de son certificat coïncident exactement avec les occurrences qui touchent ces auxiliaires. [Générateur du témoin](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py) · [Détecteur exécuté](../../../laboratoire/07_EXPERIMENTS/CYC-0028/sonde.py)

**Verdict.** L’identité de Vandermonde utilisée dans M1 donne au cycle 30 un choix explicite de pas pour produire des exemples positifs résistants à la disparition de couches. L’attribution de départ avec huit pas horizontaux reste un témoin d’échec sur un fichier déjà fixé. Le transfert porte sur la construction des entrées et ne fournit aucune borne de complexité pour SAT général.

**Contrôles et portée.** Lecture ciblée du texte paginé de M1, vérification sur les images du PDF à 200 ppp des pages 2, 7, 8, 9 et 22, recalcul de l’exposant et contrôle des quantificateurs. Le rejeu concerne une présentation brute, avec vérification des indices sur ses propres clauses. La preuve complète des estimations de réseaux du manuscrit n’a pas été reproduite. L’index Lean fourni ne répertorie aucun résultat sous ce titre. Cette contre-lecture a été menée par le lecteur de la fiche et ne constitue pas un audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-191/README.md`](../../../fiches/openai-math-191/README.md)
