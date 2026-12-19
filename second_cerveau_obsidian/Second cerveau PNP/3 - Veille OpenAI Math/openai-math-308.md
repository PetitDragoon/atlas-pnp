---
aliases:
  - "Famille 308 · Réaliser les complexes de Smith–Toda à toute hauteur"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-308/README.md"
---

# Famille 308 · Réaliser les complexes de Smith–Toda à toute hauteur

Statut — Appui de méthode à une étape déjà démontrée de CYC-0034.  
Relevé — 2026-11-28  
Mots-clés — spectre fini, homologie de Brown–Peterson, groupement par symétrie, moyenne sur un groupe fini  
Concepts — transfert, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Comment réaliser un quotient par autant de paramètres que l’on veut en attachant seulement un nombre fini de cellules ?** À chaque hauteur fixée, le premier manuscrit réalise ensemble les attachements nécessaires à un même nombre premier. Ce premier dépend de la hauteur. Le second manuscrit donne une construction à la hauteur quatre pour le premier 1009.

**Peut-on réaliser à toute hauteur le quotient de l’homologie de Brown–Peterson par ses premiers paramètres ?** Pour chaque hauteur n, le premier manuscrit donne un premier p et un spectre fini p-local réalisant le quotient par p, v₁, …, vₙ. Le second donne p = 1009 à la hauteur quatre.

**Pourquoi le cycle 34 peut-il moyenner sur les huit adresses sans changer le total ?** Les translations permutent la population considérée et parcourent les huit adresses d’un triple avec la même multiplicité. La somme sur la population est donc invariante par cette réindexation.

## En mots simples

On veut annuler plusieurs paramètres successifs, chacun dès sa première puissance. Écrire le quotient sur le papier ne suffit pas à construire les cellules qui le réalisent. Chaque étage exige une application et des compatibilités avec les étages précédents. Comme les données à réunir sont en nombre fini à hauteur fixée, on peut les réaliser ensemble pour un même nombre premier. Quand la hauteur change, ce nombre premier peut changer lui aussi.

## Ce qui a débloqué

- **Familles** — construction, compacité et limite
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire les attachements dans un ultraproduit puis réaliser leurs données finies au même premier. — ancrage : « Pour $n\geq1$, M1 construit une suite finie d’attachements dans un ultraproduit sur les premiers impairs. Les applications, les homotopies et les égalités nécessaires se réalisent simultanément à un même premier. »
- **Hypothèse qui rend l’outil applicable** — La hauteur est fixée avant de choisir le premier. — ancrage : « Le choix de $p$ dépend de la hauteur et M1 ne donne pas de borne explicite en fonction de $n$. »
- **Forme d’obstacle levé** — Il fallait réaliser la multiplication par le paramètre suivant par une application topologique à chaque étage. — ancrage : « L’obstacle consiste à construire, à chaque étage, une application qui agit sur l’homologie comme la multiplication par le paramètre suivant. »
- **Ce que l’outil ne donne pas** — L’existence à hauteur donnée ne borne pas le premier qui convient.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** La moyenne sur un groupe fini employée dans M2 redonne l’identité qui permet aux agents de compter les huit adresses d’un triple booléen. La difficulté du cycle, mesurer le poids signé des classes de fonctions à chaque degré de basculement, reste entière.

## Ce que réalisent les deux manuscrits

**M1 donne l’existence à toute hauteur.** On sait écrire un quotient algébrique où plusieurs paramètres valent zéro. Peut-on aussi le réaliser en attachant un nombre fini de cellules topologiques ? L’obstacle consiste à construire, à chaque étage, une application qui agit sur l’homologie comme la multiplication par le paramètre suivant. Pour tout entier $n\geq 0$, il existe un premier $p$ et un spectre fini $p$-local $X$ dont l’homologie de Brown–Peterson vérifie $BP_*X\cong BP_* /(p,v_1,\ldots,v_n)$. Chaque paramètre est annulé dès la première puissance. L’isomorphisme respecte la coaction canonique du quotient, qui enregistre les coopérations de Brown–Peterson, et le générateur est de degré zéro. Pour $n=0$, tout premier convient. Pour $n\geq1$, M1 construit une suite finie d’attachements dans un ultraproduit sur les premiers impairs. Les applications, les homotopies et les égalités nécessaires se réalisent simultanément à un même premier. Le choix de $p$ dépend de la hauteur et M1 ne donne pas de borne explicite en fonction de $n$. [M1, p. 2, théorème 1.1, p. 4–5, § 1.2, p. 52–53, preuve finale.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf)

**M2 donne un premier précis à la hauteur quatre.** Pour $p=1009$, il existe un spectre fini $p$-local $X$ réalisant $BP_* /(1009,v_1,v_2,v_3,v_4)$ avec la même coaction et le même degré du générateur. M2 le construit à partir de $V(3)$. Pour réaliser la multiplication par $v_4$, il faut éliminer les différentielles susceptibles de tuer cette classe dans la suite spectrale d’Adams–Novikov. Leur liste se réduit à quatre indices $k=1,2,p-1,p$. Pour le dernier, la disparition de la cible doit précéder la page de la différentielle. Avec $q=2p-2$ et $K=p(p-2)+1$, la longueur maximale de la différentielle entrante utilisée dans la preuve est $5+2K=2\,032\,133$, strictement inférieure à $qp+1=2\,034\,145$. La marge est de 2 012 pages. Le modèle final possède 32 cellules, une pour chaque sous-ensemble de cinq indices. Ce nombre mesure la taille du modèle topologique. Les manuscrits ne chiffrent aucun coût de calcul sur une formule booléenne. [M2, p. 3, théorème 1.1, p. 4, équation (1.1), p. 37, proposition 7.8 et équation (7.23), p. 38, § 7.5.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf)

## Pourquoi la moyenne conserve le solde de CYC-0034

**Fait du manuscrit.** M2 permute $m=p-1$ facteurs identiques d’un produit de spectres. Le nombre $m!$ est inversible au premier $p$, ce qui permet de former le projecteur $e=(1/m!)\sum_{\sigma\in S_m}\sigma$. Dans la proposition 7.7, la projection sur la cellule supérieure a la même valeur après chaque permutation. La composer avec $e$ conserve donc sa valeur. Cette invariance porte précisément sur les facteurs permutés. [M2, p. 28, § 7, p. 36, proposition 7.7 et équation (7.21).]

**Fait du laboratoire.** Pour $n\geq4$ entrées, un budget $M\geq n$ et trois entrées fixées, CYC-0034 considère une population $B$ de fonctions de coût minimal $M$, stable par translation des entrées. Le solde $\Delta_I(B)$ observe une adresse, 111, et une face extérieure, l’origine. Une fonction contribue le signe de parité des huit valeurs de cette face si basculer le minterme à l’adresse 111 porte son coût minimal à $M+1$. Les translations changent les adresses et les faces tout en conservant les couches de coût. [Preuve de CYC-0034, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0034.md)

**Traduction et contrôle.** Prenons pour groupe les $2^n$ translations des entrées et pour observation la somme sur $B$. Cette somme est invariante par réindexation de $B$, donc elle conserve sa valeur après application du même projecteur de moyenne, ici sur les rationnels. Les huit translations des trois pivots parcourent les huit adresses et laissent le signe d’une face inchangé. Les translations extérieures parcourent indépendamment les faces. Ainsi une fonction qui a $j$ adresses de basculement contribue en moyenne $j\,w(F)/8$, où $w(F)$ est son signe moyen sur les faces. À $n=M=4$, les neuf sommes de poids du tableau local, multipliées par $j/8$, donnent successivement $0,-72,-32,72,504,480,216,0,144$. Le total vaut $1\,312$, soit $164/1\,703$ après division par les $13\,624$ fonctions de la boule. Si $B$ cesse d’être stable, la réindexation de la somme n’est plus justifiée. Pour une population stable, il reste encore à déterminer les neuf sommes de poids à la taille visée. [Table de CYC-0034](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md) · [Recompte à quatre entrées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md)

**Portée de la vérification.** Lecture ciblée des textes paginés, notamment M1 p. 2–5 et 52–53 et M2 p. 3–5, 14, 18–19, 28 et 36–38. Les images des deux théorèmes et les détails des pages 28 et 37 de M2 ont servi à vérifier les quantificateurs, le diviseur de la moyenne et l’inégalité stricte. Les contrôles arithmétiques portent sur les formules de M2 et sur le tableau publié du laboratoire. L’énumération des circuits n’a pas été relancée. La contre-lecture a porté sur le choix du premier et sur l’invariance de la population. Elle est celle d’un seul lecteur. L’index Lean fourni ne répertorie aucun des deux titres et aucune compilation locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf), ainsi que les passages où chacun emploie ces travaux.

La [liste complète des 29 travaux](../../../laboratoire/02_LITERATURE/complexes-de-smith-toda-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tobias Barthel, Tomer M. Schlank et Nathaniel Stapleton, [*Chromatic homotopy theory is asymptotically algebraic*](<https://www.ms.uky.edu/~njst237/papers/ultra.pdf>) | 2020 | [M1, réf. 2, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf#page=6). Justifie la construction d’ultraproduits catégoriques et le transport des données finies. | à verser |
| Jean-Pierre Serre, *Homologie singulière des espaces fibrés. applications* | 1951 | [M1, réf. 20, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf#page=6). Rend tout groupe stable de degré strictement positif nul après localisation en presque tout premier. | à verser |
| Niles Johnson et Justin Noel, [*For complex orientations preserving power operations, p-typicality is atypical*](<https://arxiv.org/abs/0910.3187v3>) | 2010 | [M1, réf. 8, p. 44–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf#page=44). Donne la formule du produit des facteurs d’Euler pour les opérations de puissance. | à verser |
| Daniel Quillen, [*On the formal group laws of unoriented and complex cobordism theory*](<https://doi.org/10.1090/S0002-9904-1969-12401-8>) | 1969 | [M1, réf. 17, p. 40–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Smith-Toda-Complexes-at-Varying-Primes-September-23-2026/paper.pdf#page=40). Projette le cobordisme complexe sur sa partie typique au premier choisi. [M2, réf. 18, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf#page=5). Donne la loi de groupe formel typique et sa projection en cobordisme. | à verser |
| J. P. May, *The cohomology of restricted Lie algebras and of Hopf algebras* | 1966 | [M2, réf. 14, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf#page=8). Donne la filtration de l’algèbre de Hopf employée pour démarrer le calcul de cohomologie. | à verser |
| Douglas C. Ravenel, [*Complex Cobordism and Stable Homotopy Groups of Spheres*](<https://www.sas.rochester.edu/mth/sites/doug-ravenel/mybooks/ravenel.pdf>) | 2004 | [M2, réf. 19, p. 4–8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf#page=4). Donne la résolution, les conventions de coordonnées et la filtration au premier impair. | à verser |
| Hirosi Toda, [*Extended p-th powers of complexes and applications to homotopy theory*](<https://www.jstage.jst.go.jp/article/pjab1945/44/4/44_4_198/_article/-char/ja/>) | 1968 | [M2, réf. 24, p. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-Smith-Toda-complex-V4-at-the-prime-1009-September-23-2026/paper.pdf#page=31). Fournit la réalisation de telles relations par les puissances cycliques étendues. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-308/README.md`](../../../fiches/openai-math-308/README.md)
