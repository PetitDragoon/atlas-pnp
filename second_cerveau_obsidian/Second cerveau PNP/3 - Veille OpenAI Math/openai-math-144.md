---
aliases:
  - "Famille 144 · Un mouvement du tore dont une seule observable engendre tout le spectre centré"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-144/README.md"
---

# Famille 144 · Un mouvement du tore dont une seule observable engendre tout le spectre centré

Statut — Appui local à la vérification du trio de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — problème de Banach, spectre de Lebesgue simple, opérateur de Koopman, séparation des fréquences, coefficient constant, cercle de lampes  
Concepts — modele, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment choisir un mouvement réversible et une seule grandeur à mesurer pour retrouver toutes les observations de moyenne nulle à partir de ses valeurs successives ?** Sur le tore à trois dimensions, le manuscrit construit un mouvement lisse qui préserve le volume. Les observations passées et futures d’une seule fonction forment une base orthonormale de toutes les fonctions de carré intégrable et de moyenne nulle.

**Que signifie engendrer le spectre centré avec une seule observable de Koopman ?** Les itérés dans les deux sens de l’observable donnent une base orthonormale de l’espace des fonctions de carré intégrable et de moyenne nulle pour la transformation construite.

**Comment isoler le coefficient constant pour contrôler un recouvrement de règles sur les lampes ?** Choisir des fréquences suffisamment séparées pour que les exposants non nuls testés ne se compensent pas. Avec les coefficients constants du calcul fini, la moyenne extrait exactement le terme constant.

## En mots simples

On voudrait suivre une seule grandeur et pouvoir en déduire toute autre observation centrée. Chaque nouvelle observation doit apporter une direction distincte de celles déjà obtenues. Il faut encore que leur ensemble couvre tout l’espace à la limite. La construction ajuste les fréquences par étapes et revient sur chaque cible à approcher.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — équations et dynamique
- **Transformation** — Construire ensemble le mouvement et l’observation en contrôlant séparément l’orthogonalité et la densité de ses itérés.
- **Sphère d’accueil** — analyse
- **Outil** — Rétablir la densité spectrale constante à chaque étape préserve l’orthonormalité à la limite. — ancrage : « Elle rétablit une densité spectrale égale à un à chaque étape, ce qui assure l’orthonormalité à la limite. »
- **Hypothèse qui rend l’outil applicable** — Les transformations de départ permettent le calcul des fréquences d’une famille finie d’ondes. — ancrage : « La construction part de transformations où l’on sait calculer les fréquences d’un nombre fini d’ondes. »
- **Forme d’obstacle levé** — Il fallait aussi que les observations successives approchent chaque cible de l’espace centré. — ancrage : « La répétition des cibles d’une famille dense assure séparément que l’orbite engendre tout l’espace centré. »
- **Ce que l’outil ne donne pas** — La régularité du mouvement et celle de la grandeur observée obéissent à des garanties différentes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Peut-on choisir un mouvement réversible et une seule grandeur à observer de sorte que ses observations, à tous les temps entiers passés et futurs, forment une base orthonormale ? Toute observable de moyenne nulle et de carré intégrable pourrait alors être approchée, en moyenne quadratique, par des combinaisons finies de ces observations.

M1, unique manuscrit de la famille, construit un tel mouvement. Sur le tore à trois dimensions muni de son volume standard normalisé $\mu$, il existe un difféomorphisme $T$ de classe $C^\infty$ qui préserve ce volume et une fonction réelle $f\in L^2_0$ telle que les $f\circ T^n$, pour **tous** les $n\in\mathbb Z$, forment une base de **tout** l’espace complexe $L^2_0$. L’indice zéro désigne les fonctions de moyenne nulle. C’est le spectre de Lebesgue de multiplicité un pour l’opérateur $g\mapsto g\circ T$ sur cet espace. La régularité lisse porte sur $T$ et seule l’intégrabilité quadratique est exigée de $f$. Il s’agit de la version du problème de Banach en mesure de probabilité. L’énoncé est existentiel, sans taille d’entrée algorithmique. [M1, p. 1, théorème 1.1 et p. 2, discussion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-smooth-three-torus-diffeomorphism-with-simple-Lebesgue-spectrum-September-23-2026/paper.pdf)

La construction part de transformations où l’on sait calculer les fréquences d’un nombre fini d’ondes. Elle les modifie légèrement pour distinguer les groupes d’ondes qui portent des étiquettes différentes. Elle rétablit une densité spectrale égale à un à chaque étape, ce qui assure l’orthonormalité à la limite. La répétition des cibles d’une famille dense assure séparément que l’orbite engendre tout l’espace centré. [M1, p. 3, plan de construction, et p. 27–28, preuve du théorème 1.1.]

## Un lemme de la preuve et le trio de six lampes

**Manuscrit.** Fixons une liste finie de polynômes de Laurent en $n$ phases, dont les coefficients peuvent dépendre d’un angle $z$ et sont intégrables en $z$. Pour toute erreur $\eta>0$, il existe des entiers positifs $L_1,\ldots,L_n$ tels que remplacer les $n$ phases indépendantes par les angles $L_1z,\ldots,L_nz$ modulo un change chacune des moyennes de moins de $\eta$. Si $D$ borne les valeurs absolues des exposants, la preuve choisit $L_j>R+D\sum_{i<j}L_i$. Ainsi toute fréquence non constante testée a une valeur absolue supérieure au seuil $R$, choisi à partir des coefficients. La garantie porte sur la liste fixée. Avec des coefficients constants, toute fréquence entière non nulle a une moyenne exactement nulle, et le choix $R=0$ suffit. [M1, p. 16–17, lemme 4.2, équation (4.4) et preuve.]

**Laboratoire.** Dans CYC-0032, six lampes ordonnées en cercle doivent présenter les deux valeurs sur chaque suite de trois voisines. Vingt réglages respectent cette règle. Deux instances U et S ajoutent huit clauses et ont les mêmes comptes pour chaque clause violée et chaque paire de clauses violées. Le graphe de ces paires désigne un seul trio à compter, celui des clauses 6, 7 et 8. [Bilan de CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Présentation des deux instances]]

**Transfert et calcul.** Soit $A$ l’ensemble des mots autorisés par le cercle et $B$ l’ensemble des mots qui violent les trois clauses désignées, avant d’imposer le cercle. Codons un mot par $s(x)=\sum_{i=1}^n 2^{i-1}x_i$ et un ensemble $E$ par $P_E(t)=\sum_{x\in E}t^{s(x)}$. Le coefficient constant de $P_A(t)P_B(t^{-1})$ compte exactement $A\cap B$. En effet, dans une différence de deux mots, chaque exposant par coordonnée vaut $-1$, $0$ ou $1$. Les fréquences $1,2,4,\ldots$ satisfont l’inégalité du lemme pour $D=1$ et $R=0$. La dernière coordonnée différente empêche donc toute annulation accidentelle. Seules les paires de mots égaux contribuent au coefficient constant.

| Instance | Codes des mots qui violent les trois clauses | Codes également autorisés par le cercle | Coefficient constant |
|---|---|---|---:|
| U | 8, 12, 40, 44 | 44, soit le mot 001101 dans l’ordre des lampes | 1 |
| S | 40 | Aucun | 0 |

**Verdict.** La séparation des fréquences du lemme 4.2 fournit une vérification algébrique exacte du comptage qui départage U et S. Calculer ce coefficient exige encore de disposer du cercle et des clauses. La représentation développée atteint potentiellement le degré $2^n-1$, tandis que le compteur du cycle traite un trio fixé par un parcours du cercle avec un nombre linéaire d’additions. Ce rapprochement apporte un contrôle du résultat déjà acquis, sans gain de complexité établi. [Compteur du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py)

## Contrôles et portée

Lecture ciblée du texte paginé, notamment des pages PDF 1–3, 16–17 et 27–28. Les rendus à 200 ppp des pages 1, 16 et 17 ont servi à relire les quantificateurs du théorème et le sens strict des deux inégalités du lemme. La contre-lecture a distingué l’approximation pour des coefficients intégrables de l’égalité exacte utilisée ici pour des coefficients constants. À partir des clauses archivées, une énumération des 64 mots et un calcul entier des coefficients de chaque produit ont retrouvé les valeurs du tableau. La lecture et le calcul ont été réalisés par un seul lecteur. La preuve analytique complète reste hors de ce contrôle. Le titre est absent de l’index de formalisation fourni à la révision citée et aucune compilation Lean de M1 n’a été reproduite. [Clauses et résultats du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-smooth-three-torus-diffeomorphism-with-simple-Lebesgue-spectrum-September-23-2026/paper.pdf#page=29).

L’estimation de phase intervient dans la construction. Les références de la p. 29 servent ensuite à en déduire le mélange multiple, l’entropie nulle et la nullité des exposants.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Lars Hörmander, *The Analysis of Linear Partial Differential Operators I: Distribution Theory and Fourier Analysis* | 2003 | M1 [8], p. 6. Référence pour la phase stationnaire. M1 redémontre l’estimation unidimensionnelle à support compact du transport de densité. | à verser |
| Ricardo Mañé, *A proof of Pesin’s formula* | 1981 | M1 [9], p. 29. Dans les conséquences du théorème principal, la formule d’entropie et la conservation du volume imposent la nullité des exposants. | à verser |
| Ricardo Mañé, *Errata to A proof of Pesin’s formula* | 1983 | M1 [9, erratum], réf. 9. Correctif associé à la preuve de la formule utilisée p. 29. | à verser |
| OpenAI, *Rokhlin’s multiple-mixing problem for one transformation* | 2026 | M1 [11], p. 29. Une fois le mélange ordinaire établi, le théorème 1.1 du compagnon donne le mélange à tout ordre. | [[3 - Veille OpenAI Math/openai-math-145\|Famille 145]] |
| V. A. Rokhlin, *New progress in the theory of transformations with invariant measure* | 1960 | M1 [14], p. 29. La multiplicité spectrale finie entraîne une entropie métrique nulle. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-144/README.md`](../../../fiches/openai-math-144/README.md)
