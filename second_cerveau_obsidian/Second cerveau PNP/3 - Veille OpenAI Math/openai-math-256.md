---
aliases:
  - "Famille 256 · Équations sur les groupes et fermeture d’un cycle de parité"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-256/README.md"
---

# Famille 256 · Équations sur les groupes et fermeture d’un cycle de parité

Statut — Appui local au critère de décision de CYC-0033, par le lemme du cycle pondéré.  
Relevé — 2026-11-28  
Mots-clés — équations sur les groupes, conjecture de Howie, conjecture de Kervaire, cycle pondéré, parité  
Concepts — decision, transfert, affine, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Quand peut-on agrandir un groupe pour résoudre plusieurs équations à la fois tout en gardant distincts ses éléments ?** On compte dans chaque équation combien de fois chaque inconnue intervient, avec son signe. Si les lignes de nombres ainsi obtenues sont indépendantes sur les rationnels, le groupe défini en ajoutant les inconnues et les relations contient fidèlement le groupe de départ.

**Qu’impose la non-singularité à un système fini d’équations sur un groupe ?** La matrice des sommes d’exposants des inconnues a plein rang en lignes. Le manuscrit donne alors une solution simultanée dans un surgroupe du groupe des coefficients.

**Comment le cycle 33 décide-t-il la fermeture d’un cycle XOR pondéré par des bits ?** Propager les différences prescrites sur un tour restitue le bit initial exactement lorsque leur somme modulo deux est nulle. Une somme impaire interdit les deux choix initiaux.

## En mots simples

On peut avoir besoin de nouveaux éléments pour résoudre les équations. En les ajoutant, on risque de rendre égaux deux anciens éléments qui étaient distincts. Un tel effacement produirait une surface dont tous les bords sauf un portent une relation triviale. L’indépendance des comptes d’occurrences équilibre les deux orientations des disques et force le dernier bord à porter lui aussi une relation triviale.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Traduire l’annulation d’un coefficient en un diagramme planaire. — ancrage : « Dans la preuve, une relation qui tuerait un coefficient fournit une surface plane faite de disques et de bandes. »
- **Hypothèse qui rend l’outil applicable** — L’indépendance des lignes de sommes d’exposants impose l’équilibre des orientations. — ancrage : « Le rang plein équilibre, pour chaque type de disque, ses deux orientations. »
- **Forme d’obstacle levé** — Empêcher qu’un dernier bord efface un coefficient lorsque les autres bords sont triviaux. — ancrage : « Si les mots de tous ses bords sauf un valent l’identité, le dernier vaut aussi l’identité. »
- **Ce que l’outil ne donne pas** — L’existence du surgroupe ne chiffre pas le coût de sa construction.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que peut-on imposer à un groupe sans en perdre les éléments ?

On part d’un groupe de coefficients \(G\). Chaque équation est un mot qui mélange des coefficients et des inconnues, par exemple \(x^2g^{-1}=1\). On peut chercher les inconnues dans un groupe plus grand, à condition que deux éléments distincts de \(G\) y restent distincts. Cette liberté compte déjà pour l’exemple. Si \(G=\{1,g\}\) a deux éléments, les deux carrés y valent \(1\). Dans un groupe cyclique d’ordre quatre engendré par \(x\), on peut identifier \(g\) à \(x^2\) et l’équation est satisfaite.

**M1, le résultat général.** On donne \(m\) mots finis sur \(n\) inconnues, avec \(1\le m\le n\). Dans le mot \(i\), on compte les occurrences de \(x_j\) avec le signe de leur exposant, ce qui donne l’entier \(a_{ij}\). Pour tout groupe \(G\), si les \(m\) lignes de cette matrice sont indépendantes sur les rationnels, le groupe obtenu en adjoignant les inconnues et en imposant les \(m\) équations contient une copie fidèle de \(G\). Les images des inconnues y donnent une solution **simultanée**. Le théorème ne fixe aucune taille d’encodage de \(G\) ni aucune borne de temps de construction. Dans la preuve, une relation qui tuerait un coefficient fournit une surface plane faite de disques et de bandes. Si les mots de tous ses bords sauf un valent l’identité, le dernier vaut aussi l’identité. Le rang plein équilibre, pour chaque type de disque, ses deux orientations. [M1, p. 1, théorème 1 et p. 10–11, proposition 4.1] [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf)

**M2, l’antécédent à une inconnue.** Pour tout groupe \(A\) et tout mot \(w\) en une inconnue \(t\) et des coefficients de \(A\), si la somme \(d\) des exposants de \(t\) vaut \(+1\) ou \(-1\), l’application de \(A\) dans le quotient de \(A*\langle t\rangle\) par la clôture normale de \(w\) est injective. Le corollaire garantit la non-trivialité du quotient pour **tout** \(d\) dès que \(A\) est non trivial. Pour \(d\notin\{-1,1\}\), le quotient se surjecte sur \(\mathbb Z/d\mathbb Z\), avec \(\mathbb Z\) pour \(d=0\). M1 étend l’injectivité au cas \(d\ne0\) et aux systèmes de rang plein. Il reprend la lecture des bords par des cycles pondérés que M2 emploie déjà pour une seule équation. [M2, p. 2, théorème 1.1 et corollaire 1.2, et p. 10, équation (17)] [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/The-Kervaire-Theorem-for-Groups-September-24-2026.pdf)

## Quelle étape du laboratoire retrouve-t-on ?

**Fait du manuscrit.** Un déplacement \(T\) avance d’une case sur un cercle de longueur \(a\ge1\) et applique au passage un poids unitaire \(Q_i\). Un tour entier applique, depuis la première case, \(C=Q_a\cdots Q_1\). Le lemme donne \(\ell(T)=(a-1)/2+\tau(h(C))\), où \(h\) mesure l’angle en tours dans \([0,1[\), avec \(h(1)=0\), et \(\tau\) est la trace de l’algèbre des coefficients. Pour des poids complexes scalaires, \(\ell(T)\) est la somme des angles des valeurs propres de \(T\), avec multiplicité. [M1, p. 8, formule (3.3) et p. 9–10, lemme 3.2]

**Fait du laboratoire.** Dans CYC-0033, le mot fourni fixe les \(n\ge3\) bits publics \(x_i\). Les états privés doivent vérifier \(y_{i+1}=y_i\mathbin{\mathrm{XOR}}x_i\), avec retour à \(y_1\). Les \(k\ge3\) couples privés supplémentaires, pour \(k\) impair, peuvent tous être mis à zéro. La décision dépend donc de la fermeture du cycle des états. [Énoncé de CYC-0033](../../../laboratoire/01_PROBLEM/cycle-0033/spec.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

**Inférence de transfert.** Écrivons \(s_i=(-1)^{y_i}\) et \(Q_i=(-1)^{x_i}\). L’équation locale devient \(s_{i+1}=Q_i s_i\). Après un tour elle exige \(s_1=C s_1\). Comme \(s_1\) vaut \(+1\) ou \(-1\), les deux états initiaux conviennent lorsque \(C=+1\), et aucun lorsque \(C=-1\). Avec \(a=n\), la phase du lemme vaut donc \((n-1)/2\) pour les mots de parité paire et \(n/2\) pour les mots de parité impaire. Cela retrouve le critère OUI/NON pour tout cycle de la famille dont les transitions sont données. Une multiplication des signes suffit, en un passage sur le mot. Le lemme ne découvre pas ces transitions dans des clauses arbitraires. Il ne compare pas non plus les coûts de préparation et de résolution mesurés dans CYC-0033.

**Essai sur les clauses.** Pour \(n=k=3\), le générateur du laboratoire produit 21 clauses. J’ai énuméré les 512 affectations privées pour chacun des huit mots. Les mots admis sont 000, 011, 101 et 110, avec respectivement 4, 4, 16 et 16 prolongements complets. Les quatre autres en ont zéro. J’ai aussi sommé en arithmétique rationnelle les angles des trois racines de \(C\). Pour \(C=+1\), ils valent \(0,1/3,2/3\), de somme \(1\). Pour \(C=-1\), ils valent \(1/6,1/2,5/6\), de somme \(3/2\). La phase distingue exactement les deux verdicts. Les effectifs 4 et 16 montrent ce qu’elle laisse indéterminé parmi les mots admis. [Générateur utilisé](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle_xor.py)

**Verdict.** La formule du cycle pondéré fournit une seconde dérivation de la condition de fermeture du cycle XOR de CYC-0033. La portée de cet appui se limite à cette étape de décision déjà établie.

**Contrôles de lecture.** Les repères renvoient aux pages PDF. J’ai confronté les textes paginés aux rendus à 200 ppp de M1, p. 1 et 9, et de M2, p. 2 et 10. La contre-lecture a porté sur le rang sur \(\mathbb Q\), les trois cas \(d=\pm1\), \(d=0\) et \(|d|>1\), l’ordre du produit et la phase à l’identité. L’index de formalisation fourni à la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie aucun des deux titres. Le contrôle numérique porte sur la petite instance indiquée. Cette lecture individuelle ne comprend ni compilation Lean ni audit indépendant des démonstrations.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonsingular-systems-of-equations-over-arbitrary-groups-October-5-2026/nonsingular-systems-over-arbitrary-groups.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kervaire-Theorem-for-Groups-September-24-2026/The-Kervaire-Theorem-for-Groups-September-24-2026.pdf). Les numéros entre crochets renvoient aux références de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. Borel, *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts* | 1953 | Le calcul de la cohomologie unitaire donne les générateurs primitifs servant au calcul du degré. (M1 [2] · M1, p. 4–5) | à verser |
| Lvzhou Chen, *The Kervaire conjecture and the minimal complexity of surfaces* | 2026 | L’interprétation des relations par des surfaces guide le passage du disque aux bandes de coefficients. (M1 [3], M2 [2]) | à verser |
| Murray Gerstenhaber et Oscar S. Rothaus, *The solution of sets of equations in groups* | 1962 | Le calcul de degré des applications de mots fournit la stratégie compacte adaptée aux plans fixés. (M1 [4], M2 [3]) | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | La dualité fournit la classe d’incidence dans M1. La présentation du groupe fondamental justifie la réalisation topologique de M2. (M1 [5], M2 [4]) | à verser |
| James Howie, *The solution of length three equations over groups* | 1983 | Les diagrammes relatifs étiquetés donnent le modèle de la surface découpée aux coins. (M2 [5] · M2, p. 7) | à verser |
| Vaughan F. R. Jones, *Von Neumann algebras* | 2009 | Le calcul fonctionnel et la trace de l’algèbre du groupe définissent la phase spectrale. (M1 [7], M2 [6]) | à verser |
| J. McCleary, *A User’s Guide to Spectral Sequences* | 2001 | La suite spectrale multiplicative calcule la cohomologie utilisée dans l’argument de degré. (M1 [10]) | à verser |
| OpenAI, *The Kervaire theorem for groups* | 2026 | La construction de M2 fournit à M1 les bandes planes découpées sur le disque troué. (M1 [13] · M1, p. 13) | [[3 - Veille OpenAI Math/openai-math-256\|Fiche de famille]] |
| Anton Klyachko et Andreas Thom, *New topological methods to solve equations over groups* | 2017 | L’homotopie qui enlève les coefficients intervient dans le calcul du degré. (M2 [9]) | à verser |
| Anton A. Klyachko et Denis E. Lurye, *Relative hyperbolicity and similar properties of one-generator one-relator relative presentations with powered unimodular relator* | 2012 | Les obstructions de diagrammes et leurs comptes de caractéristique d’Euler précèdent l’estimation de la surface. (M2 [12]) | à verser |
| John W. Milnor, *Topology from the Differentiable Viewpoint* | 1965 | L’invariance par homotopie du degré modulo deux transporte la parité de la fibre régulière. (M2 [14] · M2, p. 7) | à verser |
| R. C. Thompson, *Proof of a conjectured exponential formula* | 1986 | La formule exponentielle fournit une seconde justification de l’inégalité de phase pour les matrices finies. (M1 [16]) | à verser |
| Jorge Antezana, Gabriel Larotonda et Alejandro Varela, *Thompson-type formulae* | 2012 | La remarque 2.2 de M2 reprend la version matricielle de la formule exponentielle et distingue l’extension aux facteurs plongeables. (M1 [1], M2 [1]) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-256/README.md`](../../../fiches/openai-math-256/README.md)
