---
aliases:
  - "Famille 109 · Multiplier deux entiers en moins de \\(n\\log n\\) pas"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-109/README.md"
---

# Famille 109 · Multiplier deux entiers en moins de \(n\log n\) pas

Statut — Prépublication. Appui théorique au coût du comptage périodique de CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — multiplication entière, rubans, convolution, matrice de transfert, exponentiation binaire  
Concepts — modele, borne, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment multiplier exactement deux entiers quand déplacer leurs chiffres sur des rubans prend lui aussi du temps ?** Le manuscrit regroupe les déplacements et les sommes de chiffres pour réduire le nombre d’appels récursifs par bit. Sur un nombre fixe de rubans, le coût du produit exact croît strictement moins vite que la longueur des entiers multipliée par son logarithme. Une erreur inférieure à une demi-unité par coefficient permet de retrouver tous les chiffres du produit par arrondi et propagation des retenues.

**Pourquoi les tailles de compteurs qui doublent permettent-elles d’améliorer le coût binaire du cercle périodique ?** L’exponentiation d’une même matrice produit une suite de précisions croissantes. En sommant les coûts de multiplication à leurs longueurs réelles, la borne se ramène à l’ordre du coût à la dernière précision.

**À quel endroit la périodicité du câblage intervient-elle ?** Elle permet de remplacer les blocs successifs par une puissance de la même matrice. Si la matrice dépend du bloc, cette opération et sa borne doivent être réexaminées.

## En mots simples

Sur un ruban, déplacer des chiffres éloignés prend du temps. Le calcul traite plusieurs échanges de blocs ensemble et partage aussi une partie du travail des additions. À chaque étape, il doit gagner assez pour que les déplacements ne consomment pas toute l’économie. Les calculs intermédiaires peuvent être approchés. Leur erreur reste assez petite pour que l’arrondi restitue le produit exact.

## Ce qui a débloqué

- **Familles** — décomposition, transformation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer le produit par une convolution des chiffres et ordonner le calcul des transformées pour réduire les déplacements facturés sur rubans (M1, § 1.2 et § 9).
- **Sphère d’accueil** — algèbre
- **Outil** — Deux réseaux linéaires traitent en bloc les échanges d’adresses et les opérations des transformées. — ancrage : « Deux réseaux linéaires accélèrent respectivement les échanges de blocs d’adresses et l’application simultanée d’opérations de somme et de différence dans les transformées. »
- **Hypothèse qui rend l’outil applicable** — L’erreur après remise à l’échelle reste sous le seuil d’arrondi de chaque coefficient. — ancrage : « Après remise à l’échelle, l’erreur sur chaque coefficient entier est strictement inférieure à \(1/2\). »
- **Forme d’obstacle levé** — Réduire le travail récursif rapporté au nombre de bits transportés. — ancrage : « Le coût récursif par bit croît ainsi d’un facteur strictement inférieur à \(m\). »
- **Ce que l’outil ne donne pas** — Le calcul par puissances d’une seule matrice exige que les blocs se répètent.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Combien de déplacements et d’opérations sur des bits faut-il pour multiplier deux entiers ? Dans l’unique manuscrit de la famille, OpenAI donne une machine de Turing déterministe, à alphabet fini et nombre fixe de rubans unidimensionnels. La même machine convient pour tout \(n\ge 1\) et tous les mots binaires \(x,y\) de longueur \(n\), zéros initiaux compris. Elle lit \(x\#y\) et écrit le produit exact sur \(2n\) bits, poids fort en tête. Son temps dans le pire cas est \(O(F(n))\), où

\[
F(n)=n(\lg n)^{1-\kappa},\qquad
\lg n=\max\{1,\lceil\log_2 n\rceil\},\qquad \kappa=2^{-182}.
\]

Le rapport \(F(n)/(n\log_2 n)\) tend vers zéro. La conjecture d’optimalité de Schönhage et Strassen échoue donc dans ce modèle. L’auteur signale des constantes et des seuils extrêmement grands et utilise la multiplication scolaire en dessous d’un seuil fixe. [M1, p. 3, théorème 1 et p. 67, fin du §9.8] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integer-multiplication-below-n-log-n-September-23-2026/paper.pdf)

Le produit se ramène à une convolution des chiffres. Deux réseaux linéaires accélèrent respectivement les échanges de blocs d’adresses et l’application simultanée d’opérations de somme et de différence dans les transformées. Pour \(W\) flux et un paramètre multiplié par \(m\), ils utilisent \(s<Wm\) appels récursifs, chacun sur un flux qui ne porte qu’une fraction \(1/W\) du volume. Le coût récursif par bit croît ainsi d’un facteur strictement inférieur à \(m\). Après remise à l’échelle, l’erreur sur chaque coefficient entier est strictement inférieure à \(1/2\). L’arrondi retrouve tous les coefficients, puis la propagation des retenues donne les bits du produit. [M1, p. 4, §1.2, p. 5, figure 1, p. 63, inégalité (44), et p. 64, §9.7.2]

## Ce que compte le laboratoire

Le cycle CYC-0037 étudie un cercle de lampes où trois voisines consécutives ne peuvent être toutes égales. Dans son exemple périodique, les \(n=6t\) lampes forment \(t\ge1\) blocs identiques. Dans chaque bloc, une clause exige qu’au moins une des lampes en positions 1, 3 et 5 soit allumée. Une matrice fixe \(B\) de taille \(4\times4\) compte les parcours selon les deux bits à l’entrée et à la sortie du bloc. La somme des quatre éléments diagonaux de \(B^t\) compte les mots qui se referment sur le cercle. Après reconnaissance de la structure, le laboratoire donne la borne prudente \(O(M(n)\log(t+1))\), où \(M(n)\) facture le produit de deux entiers de \(O(n)\) bits. [Démonstration du cycle, §1 et paragraphe sur le coût binaire](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

## Transfert au coût des multiplications

**Inférence.** Le théorème 1 donne une valeur explicite au coût \(M(n)\). Un second argument du manuscrit affine la somme des coûts. Dans la preuve de son corollaire sur la division exacte et la racine carrée entière, les étapes de Newton travaillent à des précisions qui doublent. Leur somme est de l’ordre de la dernière précision, donc la somme des coûts \(F\) est de l’ordre du dernier coût. Le même raisonnement s’applique ici aux longueurs exactes des compteurs. [M1, p. 5–6, corollaire 2, et p. 68, preuve du corollaire 2]

Lire \(t\) en binaire du bit fort au bit faible. Si le préfixe lu vaut \(e\), le bit suivant \(b\) fait passer de \(B^e\) à \((B^e)^2 B^b\). Une entrée de \(B^e\) compte au plus \(2^{6e}\) parcours depuis un état donné, donc tient sur \(6e+1\) bits. Chaque étape demande un nombre constant de produits et d’additions en dimension quatre. On utilise la largeur de l’étape, en complétant les opérandes par des zéros pour chaque produit. En remontant depuis la fin, les préfixes valent \(\lfloor t/2^j\rfloor\) et leur somme est inférieure à \(2t\). Le nombre total de bits facturés avant application du facteur logarithmique est donc \(O(t)\). Par croissance de \(\lg\), le calcul de la trace, copies et additions comprises, coûte **\(O(n(\lg n)^{1-\kappa})\)** pas sur rubans après reconnaissance du bloc. Le facteur \(\log(t+1)\) du majorant prudent disparaît parce que les premières étapes manipulent de petits compteurs.

**Limite.** Si les clauses varient d’un bloc à l’autre, la matrice peut changer à chaque bloc. La preuve par puissance d’une même matrice utilise la périodicité. La lecture et la reconnaissance de l’entrée sont à facturer séparément, et le comptage pour tout câblage à supports disjoints reste ouvert dans le cycle. [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Vérifications et verdict

En recalculant les puissances de la matrice publiée, j’obtiens pour \(t=1,2,3,8\) les traces \(19,\ 271,\ 4\,381,\ 5\,123\,696\,419\). L’énumération directe des \(2^6,\ 2^{12},\ 2^{18}\) mots retrouve les trois premiers comptes, y compris le cas \(t=3\) qui exige une multiplication après la mise au carré. Ces contrôles en arithmétique entière ordinaire éprouvent l’interprétation des compteurs. Ils ne mesurent pas la vitesse de la machine de M1.

Lecture ciblée du texte paginé et contre-lecture sur les images PDF à 200 dpi des p. 3, 4, 63, 67 et 68 pour les quantificateurs, le gain récursif, la marge d’arrondi et la somme des coûts. L’index officiel mentionne la déclaration Lean `OAI.Computability.IntegerMultiplication.sub_nlogn_integer_multiplication`, sous le comparateur `NearSquareRootMultiplication`. Cette entrée seule ne certifie ni la valeur précise de \(\kappa\) dans la déclaration ni une compilation du théorème lu ici. Aucune compilation locale, reproduction intégrale de la machine ou revue indépendante de cette fiche n’a été effectuée. [Index officiel de la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** La famille 109 affine la borne binaire d’un comptage déjà établi sur le cercle périodique de CYC-0037. La déduction porte sur cette étape arithmétique et laisse ouverte la question de P contre NP.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux. [M1, p. 72–73](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integer-multiplication-below-n-log-n-September-23-2026/paper.pdf#page=72)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Agarwal et Cooley, *New algorithms for digital convolution* | 1977 | M1, réf. 1, p. 56 · Décompose par restes chinois une convolution cyclique en convolution multidimensionnelle. | à verser |
| Alon, *The Shannon capacity of a union* | 1998 | M1, réf. 2, p. 14 · Représentation de graphes d’intersection sur des corps distincts, spécialisée pour construire les étiquettes du réseau. | à verser |
| Bar-Yossef et al., *Index coding with side information* | 2006 | M1, réf. 3, p. 7 · Décodage linéaire par soustraction des coordonnées voisines connues, antécédent du montage sur deux corps. | à verser |
| Bluestein, *A linear filtering approach to the computation of discrete Fourier transform* | 1970 | M1, réf. 4, p. 6, § 9 · Convertit une transformée en convolution avant le calcul sur rubans. | à verser |
| Brent, *Fast multiple-precision evaluation of elementary functions* | 1976 | M1, réf. 5, p. 67–68 · Réductions de la division et de la racine carrée à des multiplications de précision croissante. | à verser |
| Buhrman et al., *Computing with a full memory: Catalytic space* | 2014 | M1, réf. 6, p. 12 · Restaure les registres de travail après un calcul sur des valeurs initiales arbitraires. | à verser |
| Frankl et Wilson, *Intersection theorems with geometric consequences* | 1981 | M1, réf. 9, p. 7, 14 · Famille d’ensembles avec contraintes d’intersection à l’origine des représentations utilisées pour les étiquettes. | à verser |
| Grigor’ev, *Additive complexity in directed computations* | 1982 | M1, réf. 12, p. 20 · Factorisation triangulaire d’une matrice, redémontrée dans l’ordre requis par les rubans. | à verser |
| Harvey et van der Hoeven, *Integer multiplication in time O(n log n)* | 2021 | M1, réf. 15, p. 6, 38, 44 et § 9 · Rééchantillonnage gaussien, transformées polynomiales et multiplication auxiliaire sur rubans. | à verser |
| Harvey et van der Hoeven, *Integer multiplication is at least as hard as matrix transposition* | 2025 | M1, réf. 16, p. 69 · Déduit du multiplicateur un algorithme de transposition avec le coût des paramètres et des déplacements. | à verser |
| Nussbaumer, *Fast polynomial transform algorithms for digital convolution* | 1980 | M1, réf. 20, p. 38 · Papillons et racines polynomiales employés dans la convolution. | à verser |
| Nussbaumer et Quandalle, *Computation of convolutions and discrete Fourier transforms by polynomial transforms* | 1978 | M1, réf. 21, p. 38 · Construction des transformées polynomiales pour les convolutions des blocs. | à verser |
| Rosser et Schoenfeld, *Approximate formulas for some functions of prime numbers* | 1962 | M1, réf. 23, p. 55 · Estimations explicites sur les nombres premiers utilisées pour garantir un intervalle suffisamment peuplé. | à verser |
| Dutt et Rokhlin, *Fast Fourier transforms for nonequispaced data* | 1993 | M1, réf. 8, p. 6 · Antécédent du rééchantillonnage gaussien. Les bornes quantitatives de M1 viennent du travail de Harvey et van der Hoeven. | à verser |

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (raffine le coût binaire du comptage pour le cercle périodique de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-109/README.md`](../../../fiches/openai-math-109/README.md)
