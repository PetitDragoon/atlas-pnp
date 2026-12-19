---
aliases:
  - "Famille 096 · Trois secteurs maximisent le moment gaussien"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-096/README.md"
---

# Famille 096 · Trois secteurs maximisent le moment gaussien

Statut — Appui local à l’interprétation des composantes du tore et réduction sur papier pour les deux lampes  
Relevé — 2026-11-28  
Mots-clés — partition gaussienne, hélice, laplacien, tore, approximation, jeux uniques  
Concepts — borne, transfert, decision, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Découper un nuage de points en davantage de régions peut-il augmenter indéfiniment la somme des carrés de leurs moments ?** Pour la loi gaussienne standard, la somme des carrés des longueurs des moments est bornée en toute dimension, quel que soit le nombre fini de régions. À partir de deux dimensions et de trois régions, trois secteurs de même angle atteignent cette borne. À partir de cinq cellules de masse positive, la comparaison de leurs masses et de leurs scores exclut tout dépassement.

**Comment une énergie de graphe nulle identifie-t-elle les composantes du tore ?** Avec un poids un sur chaque arête conservée, la somme réelle des carrés des différences est nulle exactement pour les étiquettes constantes sur chaque composante. L’indicatrice d’une composante en distingue deux.

**Que préserve la réduction de la coïncidence vers l’optimum d’une matrice ?** On ajoute les contraintes U=1 et V=1 à la formule des lampes. La réduction polynomiale de la famille sépare les deux cas par un écart constant, même si le témoin de coïncidence est très rare.

## En mots simples

Chaque région du nuage contribue un vecteur qui tient compte à la fois de sa masse et de la position de ses points. On cherche la plus grande somme des carrés des longueurs de ces vecteurs. Si deux régions peuvent être réunies sans perte, on peut poursuivre l’étude avec moins de régions. Les configurations restantes doivent satisfaire des contraintes sur les angles, les masses et les scores. Ces contraintes empêchent de dépasser la valeur de trois secteurs égaux dans un plan.

## Ce qui a débloqué

- **Familles** — optimisation, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Remplacer la partition extrémale par ses moments et étudier les conséquences d’une fusion de cellules, puis la concurrence entre leurs scores.
- **Sphère d’accueil** — algèbre, probabilités
- **Outil** — Fusionner deux cellules d’un maximum hypothétique pour imposer le signe de leur produit scalaire. — ancrage : « En fusionner deux fait varier l’objectif de $2\langle z_i,z_j\rangle$. Ce produit est donc strictement négatif pour $i\ne j$. »
- **Hypothèse qui rend l’outil applicable** — Choisir, parmi les maxima hypothétiques dépassant la borne, un cas ayant le moins possible de cellules de masse positive. — ancrage : « Dans un hypothétique maximum supérieur à cette borne, on minimise le nombre $m$ de cellules de masse positive. »
- **Forme d’obstacle levé** — Il restait à exclure les maxima ayant au moins cinq cellules actives après le traitement des petites dimensions. — ancrage : « À partir de cinq cellules de masse positive, la comparaison de leurs masses et de leurs scores exclut tout dépassement. »
- **Ce que l’outil ne donne pas** — L’application de complexité transporte la décision vers un problème d’approximation difficile. Elle ne fournit pas un algorithme pour décider l’instance de départ.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat du manuscrit

On découpe l’espace en régions. Dans chacune, on additionne les vecteurs position en les pondérant par leur probabilité gaussienne. Une région petite pèse donc peu, même si elle est éloignée de l’origine. Jusqu’où peut monter la somme des carrés des longueurs des vecteurs obtenus ?

M1, l’unique manuscrit, donne la borne optimale commune à toutes les dimensions. Pour tous entiers $d,k\ge1$ et toute partition mesurable $(A_i)_{i=1}^k$ de $\mathbb R^d$, à un ensemble de mesure nulle près, posons $z_i=\int_{A_i}x\,d\gamma_d(x)$, où $\gamma_d$ est la gaussienne standard. Alors $\sum_i\|z_i\|^2\le9/(8\pi)$. Les masses sont libres et les cellules vides admises. Dès que $d\ge2$ et $k\ge3$, trois secteurs plans de $120^\circ$, prolongés dans les dimensions orthogonales, atteignent la borne. Le calcul de contrôle donne $3\sin^2(\pi/3)/(2\pi)=9/(8\pi)$ [M1, p. 1, théorème 1.1 et p. 2, §1.1]. [Manuscrit original, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/main.pdf)

Dans un hypothétique maximum supérieur à cette borne, on minimise le nombre $m$ de cellules de masse positive. En fusionner deux fait varier l’objectif de $2\langle z_i,z_j\rangle$. Ce produit est donc strictement négatif pour $i\ne j$. Comme $\sum_i z_i=0$, la matrice de Gram $Q=(\langle z_i,z_j\rangle)$ vérifie, pour tout $a\in\mathbb R^m$,

$$a^\top Q a=\sum_{i<j}(-\langle z_i,z_j\rangle)(a_i-a_j)^2.$$

Tous les poids sont positifs. L’énergie s’annule exactement sur les constantes, d’où le rang $m-1$. Pour $m\le4$, la borne antérieure en dimension trois suffit. À partir de cinq cellules, M1 combine des bornes inférieures sur leurs masses avec une borne sur la compétition entre deux scores pour exclure le dépassement [M1, p. 5–6, lemme 2.2 et (2.6), p. 6, lemme 3.1, p. 11, lemme 4.1, p. 16, fin de preuve].

## Une étape du cycle 30 · expliquer les lignes séparées

**Fait du laboratoire.** Les auxiliaires du tore sont indexés par le plan modulo un premier impair $p$. Sur chaque couche conservée, le cycle annule d’abord la coordonnée de l’ancre en sommant sur une orbite impaire dans $\mathbb F_2$. Il reste les égalités $b_z=b_{z+s}$, où $s$ est le pas de la couche. Les classes ainsi détectées sont les translatés de l’espace engendré par les pas. [Démonstration du cycle 30, §5 et §8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Transfert.** Après cette élimination, l’identité (2.6) donne une seconde lecture du certificat. On met un poids réel de un sur chaque arête conservée et on somme les carrés des différences aux extrémités. Une somme nulle impose l’égalité le long de chaque chemin. Réciproquement, l’indicatrice d’une composante a énergie nulle et la distingue des autres. On retrouve ainsi les mêmes classes pour les étiquettes binaires. Les carrés se somment dans les réels, après établissement des égalités binaires. Effectuer la somme des carrés modulo deux permettrait des annulations.

**Test.** Sur les 121 sommets du témoin $p=11$, le parcours avec les huit pas $(1,0),\ldots,(8,0)$ donne onze composantes de onze sommets. Rétablir $(0,1)$ et $(0,2)$ donne une composante de 121 sommets. Cela explique la scission puis la réunion rapportées par les agents. La découverte des couches depuis les clauses et la vérification signée du retrait reposent toujours sur le travail du cycle. [Bilan et témoin du tore](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

## Une conséquence de complexité pour le cycle 18

**Fait du manuscrit.** Étant donnée une matrice rationnelle symétrique explicite $A$ de taille $N\times N$, positive semi-définie et telle que $A\mathbf1=0$, on répartit les indices en $k$ groupes pour maximiser la somme des $A_{ij}$ dont les deux indices sont dans le même groupe. Pour tout $k\ge3$ fixé et tout facteur fixé $1\le\alpha<(8\pi/9)(1-1/k)$, produire une répartition déterministe de valeur au moins égale à l’optimum divisé par $\alpha$ est NP-difficile. Le seuil lui-même bénéficie d’une garantie en espérance par arrondi gaussien idéal. La preuve de dureté emploie aussi le théorème de faibles influences de Khot et Naor et la réduction externe de 3-SAT aux jeux uniques [M1, p. 18, théorème 6.1, p. 19, théorèmes 6.2–6.3, p. 23, remarque 6.8].

**Fait du laboratoire et transfert.** Dans le cycle 18, une 3-CNF $B$ possède deux lampes équilibrées $U,V$. Le double allumage est possible exactement quand $\varphi=B\land U\land V$ est satisfiable. En appliquant à cette formule la réduction de M1, on obtient en temps polynomial une matrice dont l’optimum sépare les deux réponses par un écart constant, même si le double allumage est très rare. [Énoncé des deux lampes](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Preuve et rareté de la coïncidence]]

Par exemple, fixons $k=3$, $\alpha=3/2$, $\varepsilon=\eta=1/100$ et les paramètres suivants selon M1. Si le double allumage existe, l’optimum vaut au moins $H=(2/3)(99/100)^2=3267/5000$. Sinon il vaut au plus $S=9/(8\pi)+1/50$. Le seuil rationnel $2/5$ sépare les valeurs qu’un tel algorithme rendrait, car $S<2/5<1089/2500=H/\alpha$. La première inégalité suit déjà de $\pi>3$. La dimension et la longueur binaire de la matrice sont polynomiales en la taille de $\varphi$ pour ces paramètres fixés. L’implication est une réduction vers une tâche difficile. L’existence d’un décideur polynomial pour les deux lampes reste ouverte [M1, p. 20–22, lemmes 6.4–6.6 et p. 23, (6.14)].

**Verdict.** Le lemme 2.2 explique une étape déjà close du cycle 30. La section 6 transporte la décision du cycle 18 vers un problème d’approximation à seuil explicite, sous les résultats externes cités par M1. Aucune de ces conclusions ne décide P contre NP.

**Contrôles et portée.** Lecture ciblée du texte paginé, relecture adverse des quantificateurs, des corps de scalaires et du sens de la réduction. Vérification visuelle des pages PDF 1, 5, 18 et 23 à 200 dpi. Recalcul de la valeur des secteurs, des deux bornes du test et des composantes du tore. L’index officiel associe la déclaration Lean OAI.GaussianPropeller.all_partitions au résultat gaussien. La compilation par un tiers et celle de la conséquence de complexité ne sont pas vérifiées ici. Je n’ai compilé aucune preuve Lean, construit aucune matrice de la réduction ni rejoué les certificats numériques de l’annexe A. Cette lecture a été menée par un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-Propeller-Bound-in-Every-Dimension-September-24-2026/main.pdf#page=26) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Khot et A. Naor, *Approximate kernel clustering* | 2009 | M1 [5] · Lemmes 2.1–2.2 et §6. La réduction aux centroïdes, l’arrondi gaussien, la borne de faibles influences et la réduction discrète interviennent à des étapes distinctes. | à verser |
| S. Heilman, A. Jagannath et A. Naor, *Solution of the Propeller Conjecture in ℝ³* | 2013 | M1 [4] · §2, p. 6. Le théorème en dimension trois exclut un maximum supérieur avec au plus quatre cellules non vides. | à verser |
| A. Ehrhard, *Symétrisation dans l’espace de Gauss* | 1983 | M1 [2] · §3, p. 8. L’inégalité gaussienne pour ensembles convexes contrôle les translatés d’une cellule dans la comparaison de scores. | à verser |
| C. Borell, *The Ehrhard inequality* | 2003 | M1 [1] · §3, p. 8. Le manuscrit emploie la formulation du théorème 1.1 pour ces ensembles convexes. | à verser |
| E. Mossel, R. O’Donnell et K. Oleszkiewicz, *Noise stability of functions with low influences: Invariance and optimality* | 2010 | M1 [8] · §6.2. Le principe d’invariance intervient dans la preuve du résultat de faibles influences importé de Khot et Naor. | à verser |
| OpenAI, *The Unique Games Theorem* | 2026 | M1 [9] · Théorème 6.3. Le manuscrit compagnon fournit la réduction aux jeux uniques avec ses deux garanties de valeur. La conclusion de dureté dépend de cet apport externe. | [[3 - Veille OpenAI Math/openai-math-102\|Famille 102]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-096/README.md`](../../../fiches/openai-math-096/README.md)
