---
aliases:
  - "Famille 261 · Localisation et délocalisation dans le modèle d’Anderson"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-261/README.md"
---

# Famille 261 · Localisation et délocalisation dans le modèle d’Anderson

Statut — Appui local à la projection d’un bloc d’égalités de CYC-0040
Relevé — 2026-11-28
Mots-clés — modèle d’Anderson, spectre, laplacien de graphe, complément de Schur, projection d’égalités
Concepts — modele, restriction, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Quand les énergies des sites sont tirées au hasard, comment savoir si le poids du spectre se concentre sur des énergies individuelles ou s’étale sur un intervalle ?** Sur le réseau carré, pour un désordre uniforme d’intensité positive fixée, le second manuscrit obtient une base de vecteurs propres. En dimension au moins trois, le premier trouve, à désordre uniforme assez faible, un intervalle ouvert de poids non nul sur lequel toutes les mesures spectrales ont une densité.

**Le modèle d’Anderson à potentiel uniforme a-t-il le même type spectral en dimensions deux et trois ?** En dimension deux, le texte obtient un type purement ponctuel à chaque désordre positif fixé. En dimension au moins trois, un faible désordre laisse un intervalle ouvert de spectre purement absolument continu.

**Que calcule le complément de Schur sur le bloc d’égalités de CYC-0040 ?** Il élimine la variable centrale de l’étoile et donne une forme sur les variables visibles. Son annulation décrit la projection des égalités déjà identifiées dans le bloc.

## En mots simples

Les énergies locales varient au hasard d’un site à l’autre dans un réseau infini. Pour savoir comment se répartit le poids spectral, les auteurs commencent par un réseau fini dont ils augmentent la taille. En dimension deux, ils contrôlent la décroissance de l’influence d’un site sur un site éloigné. En dimension supérieure, un faible amortissement révèle au contraire une réponse qui reste positive sur une grande partie des sites, dans un intervalle d’énergies.

## Ce qui a débloqué

- **Familles** — spectral, compacité et limite
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — analyse
- **Outil** — Maintenir positive la partie imaginaire de la résolvante sur de nombreux sites du tore. — ancrage : « Un faible amortissement placé sur ces sites y maintient la partie imaginaire diagonale de la résolvante au-dessus d’une constante strictement positive. »
- **Hypothèse qui rend l’outil applicable** — Fixer l’énergie et le couplage dans le régime du certificat de M1. — ancrage : « À énergie et couplage fixés dans le régime prescrit, avec une probabilité tendant vers un quand l’échelle augmente, les auteurs trouvent un ensemble d’au moins $N/2$ sites. »
- **Forme d’obstacle levé** — Passer du contrôle sur un réseau fini au type spectral du réseau infini. — ancrage : « C’est le certificat de volume fini utilisé pour passer à l’opérateur infini [M1, p. 6–7, proposition 2.1, et p. 91]. »
- **Ce que l’outil ne donne pas** — Le seuil de faible désordre de M1 dépend de la dimension et n’est pas chiffré.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les deux manuscrits annoncent

Sur un réseau infini, une particule peut passer d’un site à ses voisins. Chaque site porte aussi une énergie tirée au hasard, indépendamment des autres. Les deux prépublications d’OpenAI du 23 septembre 2026 étudient la répartition du poids spectral en fonction de l’énergie. Elles changent la dimension du réseau et obtiennent deux régimes différents.

**M1 · Un intervalle de spectre absolument continu.** Il existe un nombre fixé $0<e_2<1/100$ tel que, pour chaque dimension entière fixée $d\geq3$, il existe un seuil $\lambda_d>0$. Pour chaque intensité fixée $0<\lambda<\lambda_d$, avec des potentiels de site uniformes sur $[-\lambda,\lambda]$, le spectre contient presque sûrement un intervalle ouvert $I_d$ de poids non nul. Sur cet intervalle, toutes les mesures spectrales ont une densité par rapport à la mesure de Lebesgue. Pour $d=3$, l’intervalle est $(-6+e_2/2,-6+e_2)$. Pour $d\geq4$, il est $-2d+(1/200,1/100)$. L’intervalle reste le même lorsque $\lambda$ varie sous le seuil, mais l’événement de probabilité un peut dépendre de $\lambda$. Le manuscrit ne chiffre pas le seuil effectif. [M1, p. 3, théorème 1.1]. [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/paper.pdf)

La preuve passe par un tore fini de $N$ sites. À énergie et couplage fixés dans le régime prescrit, avec une probabilité tendant vers un quand l’échelle augmente, les auteurs trouvent un ensemble d’au moins $N/2$ sites. Un faible amortissement placé sur ces sites y maintient la partie imaginaire diagonale de la résolvante au-dessus d’une constante strictement positive. C’est le certificat de volume fini utilisé pour passer à l’opérateur infini [M1, p. 6–7, proposition 2.1, et p. 91].

**M2 · Une base de vecteurs propres en dimension deux.** Sur le réseau carré à quatre voisins, pour chaque $h>0$ fixé et des potentiels uniformes sur $[-h,h]$, le spectre est presque sûrement $[-4-h,4+h]$. On peut choisir une base orthonormée complète de vecteurs propres, et les valeurs propres sont denses dans cet intervalle. La distinction importe car un point d’accumulation peut appartenir au spectre sans être lui-même une valeur propre. L’événement de probabilité un peut dépendre de $h$ [M2, p. 1, théorème 1.1]. Pour chaque énergie intérieure $E$ fixée et $0<s<1/16$, le théorème 10.1 borne, sur tout tore assez grand et pour toute paire de sites, le moment d’ordre $s/2$ de la valeur absolue de l’entrée correspondante de la résolvante par une exponentielle décroissante de leur distance. Ses constantes dépendent de $h,E,s$. Une moyenne sur le potentiel d’un site permet ensuite de conclure sur le type spectral. La localisation dynamique reste hors de cet énoncé [M2, p. 67, théorème 10.1, et p. 75–77, §11]. [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf)

## Une identité de M1 pour le bloc de CYC-0040

**Fait du manuscrit.** M1 associe à une matrice un graphe dont les arêtes portent des poids positifs ou nuls. L’énergie $D$ additionne les carrés des différences entre valeurs voisines, pondérés par ces poids. Quand son noyau est constitué des constantes et qu’au moins un sommet est conservé, le complément de Schur donne, pour chaque valeur imposée aux sommets conservés, le minimum de $D$ sur les valeurs des autres sommets [M1, p. 10, §2.3, identité précédant (6)].

**Fait du laboratoire.** Dans le fichier à 9 variables et 19 clauses de CYC-0040, six clauses imposent $t=u$, $t=y_1$ et $t=y_2$. Le cycle élimine le bit privé $t$ tout en gardant le port $u$ et les états partagés $y_1,y_2$. Le reste du fichier relie ces états aux ports par des contraintes XOR. [Rapport CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [Fichier DIMACS à deux liaisons](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf)

**Inférence et test.** Prenons l’étoile de centre $t$ et de feuilles $a=u$, $b=y_1$, $c=y_2$, avec des poids égaux à un. Appliquer l’identité de M1 élimine son centre. Le minimum sur les réels est atteint en $t=(a+b+c)/3$ et vaut

$$
\min_{t\in\mathbb R}\big[(t-a)^2+(t-b)^2+(t-c)^2\big]
=\frac{(a-b)^2+(a-c)^2+(b-c)^2}{3}.
$$

Sur les huit triplets de bits, le minimum vaut zéro pour $000$ et $111$, et $2/3$ pour les six autres. Dans les deux cas de minimum nul, le centre prend lui-même la valeur du bit commun. La condition « minimum nul » exprime donc exactement l’existence d’un prolongement booléen du bloc. J’ai remplacé les six clauses par ce test et énuméré les prolongements dans les treize clauses restantes. Sur les 64 affectations des quatre ports et des deux états partagés, l’énumération du DIMACS initial et ce calcul donnent les mêmes six OUI et les mêmes 58 NON.

**Verdict.** Le complément de Schur fournit une dérivation exacte de la projection d’égalités déjà obtenue dans CYC-0040. Le transfert utilise la forme quadratique finie de M1. Il suppose les égalités identifiées et ne traite ni leur découverte, ni les clauses XOR du contexte. Les théorèmes spectraux eux-mêmes ne fournissent ici ni décision de SAT général ni gain de complexité mesuré.

## Portée du contrôle

Lecture ciblée des deux textes paginés et des conclusions de preuve, avec contre-lecture des quantificateurs et des intervalles. Vérification visuelle à 200 dpi de M1 p. 3, 7 et 10, et de M2 p. 1 et 67. Le calcul local a été refait en arithmétique rationnelle et comparé par énumération exhaustive. L’index de formalisation fourni pour la révision 3344da59991ed94f9ba711217b29c1d760badfa6 ne référence aucun des deux manuscrits. Aucune compilation Lean locale ni vérification intégrale des estimations spectrales. Cette fiche est la lecture d’un seul intervenant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Absolutely-Continuous-Spectrum-for-Weak-Disorder-Anderson-Models-in-Dimensions-at-Least-Three-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026/paper.pdf). Le tableau retient les étapes décisives. La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/famille-261-spectre-aleatoire-sur-reseau-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Elgart et Abel Klein, *Eigensystem multiscale analysis for Anderson localization in energy intervals* | 2019 | La localisation au bord du spectre, à désordre fixé, donne avec M1 les deux types spectraux du corollaire. (M1 [9] · M1, p. 6) | à verser |
| Michael Aizenman et Simone Warzel, *Resonant delocalization for random Schrödinger operators on tree graphs* | 2013 | Le principe de pureté par moyenne spectrale conditionnelle intervient dans le passage à l’intervalle absolument continu. (M1 [4] · M1, p. 90) | à verser |
| Barry Simon et Tom Wolff, *Singular continuous spectrum under rank one perturbations and localization for random Hamiltonians* | 1986 | La moyenne de rang un relie une colonne de résolvante de carré sommable au spectre ponctuel. (M1 [23] · M1, p. 85 et M2, §11) | à verser |
| Sidney Golden, *Lower Bounds for the Helmholtz Function* | 1965 | L’inégalité exponentielle de trace permet de faire un pas conditionnel dans l’estimation de martingale. (M1 [16] · M1, p. 45) | à verser |
| Franz Wegner, *Bounds on the density of states in disordered systems* | 1981 | La moyenne en un site donne la borne sur le nombre de valeurs propres dans une fenêtre finie. (M1 [28] · M1, p. 88) | à verser |
| A. Benedek, A. P. Calderón et R. Panzone, *Convolution operators on Banach space valued functions* | 1962 | La décomposition à valeurs dans un espace de Hilbert donne la borne d’intégrale faible pour la résolvante. (M2 [6] · M2, p. 8) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-261/README.md`](../../../fiches/openai-math-261/README.md)
