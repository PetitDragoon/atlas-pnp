---
aliases:
  - "Famille 295 · La conjecture de cohomologie de Kadison–Ringrose"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-295/README.md"
---

# Famille 295 · La conjecture de cohomologie de Kadison–Ringrose

Statut — Appui méthodologique ciblé sur les pivots du masque affine de CYC-0009.  
Relevé — 2026-11-28  
Mots-clés — cohomologie de Hochschild, algèbres de von Neumann, unitaires libres, lettres distinguées, masque affine  
Concepts — affine, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Comment retrouver, à partir d’une opération bornée compatible avec la multiplication, une opération bornée ayant un argument de moins dans la même algèbre ?** Pour les cocycles de degré au moins deux à valeurs dans l’algèbre elle-même, le manuscrit donne une primitive bornée. Dans le cas fini séparable traité d’abord, la rigidité d’une moyenne sur le dernier argument contrôle la norme de cette primitive.

**Pour quels coefficients les auteurs annulent-ils la cohomologie de Hochschild bornée en degré supérieur ?** L’algèbre de von Neumann complexe sert elle-même de bimodule de coefficients. Chaque cocycle borné de degré au moins deux a une primitive bornée.

**Quel bit encore libre contrôle chaque pivot affine du cycle 9 ?** Une fois la constante fixée par le pivot zéro, le pivot eᵢ ne dépend plus que de sa pente aᵢ. Chaque vecteur de valeurs aux pivots provient ainsi d’un seul masque.

## En mots simples

On connaît une opération à plusieurs entrées qui satisfait une règle de compatibilité. On cherche une opération plus courte qui redonne exactement la première et dont les valeurs restent dans la même algèbre. Dans un premier cas, on moyenne le dernier argument le long d’une marche aléatoire. La moyenne est entièrement déterminée par sa valeur sur l’identité. Des réductions permettent ensuite de traiter les autres parties de l’algèbre.

## Ce qui a débloqué

- **Familles** — probabilités, réduction
- **Sphère de départ** — analyse
- **Transformation** — Pour le cas fini séparable, ramener la recherche d’une primitive à la rigidité d’une application harmonique le long d’une marche sur les unitaires.
- **Sphère d’accueil** — analyse, probabilités
- **Outil** — Rigidité de la moyenne appliquée au dernier argument du cocycle. — ancrage : « Appliquée à la moyenne du dernier argument d’un cocycle séparément normal, cette rigidité donne une primitive de norme au plus égale à celle du cocycle. »
- **Hypothèse qui rend l’outil applicable** — L’application harmonique bornée doit être continue pour la norme traciale sur chaque boule de norme d’opérateur. — ancrage : « Une application linéaire bornée, harmonique pour cette marche et continue en norme tracialement définie $\|\cdot\|_2$ sur chaque boule de norme d’opérateur, est entièrement déterminée par sa valeur en l’identité, par $T(x)=T(1)x$. »
- **Forme d’obstacle levé** — Obtenir une primitive dans la même algèbre avec un contrôle de norme dans le cas fini séparable. — ancrage : « Appliquée à la moyenne du dernier argument d’un cocycle séparément normal, cette rigidité donne une primitive de norme au plus égale à celle du cocycle. »
- **Ce que l’outil ne donne pas** — L’existence d’une primitive ne chiffre pas le temps nécessaire pour la calculer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une algèbre de von Neumann est une algèbre d’opérateurs sur un espace de Hilbert. On y étudie des opérations à plusieurs arguments qui satisfont une identité de compatibilité avec la multiplication. La question est de savoir si chacune provient d’une opération bornée ayant un argument de moins et prenant encore ses valeurs dans la même algèbre.

M1, unique manuscrit de la famille, donne une réponse positive. Pour toute algèbre de von Neumann complexe $M$, tout entier $k\geq 2$ et toute application complexe $k$-linéaire bornée $f:M^k\to M$ telle que $df=0$, il existe une application $(k-1)$-linéaire bornée $g$ à valeurs dans $M$ telle que $dg=f$. Ici $d$ est la différentielle de Hochschild. L’égalité est exacte, et la borne s’entend pour la norme d’opérateur ordinaire. Le degré un relevait déjà du théorème des dérivations intérieures. Ni dimension finie ni prédual séparable ne sont requis dans l’énoncé final. Le degré $k$ compte des arguments. Le manuscrit ne fixe aucun encodage fini de $M$ ou de $f$ qui permettrait de chiffrer le temps de calcul de $g$. [M1, p. 1, théorème 1.1 et équation (1.1)] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf)

Dans le cas de type II₁ à prédual séparable et à état tracial normal fidèle, les auteurs construisent une marche aléatoire sur les unitaires. Une application linéaire bornée, harmonique pour cette marche et continue en norme tracialement définie $\|\cdot\|_2$ sur chaque boule de norme d’opérateur, est entièrement déterminée par sa valeur en l’identité, par $T(x)=T(1)x$. Appliquée à la moyenne du dernier argument d’un cocycle séparément normal, cette rigidité donne une primitive de norme au plus égale à celle du cocycle. La preuve passe ensuite au cas général par réduction aux cocycles séparément normaux, compacité et décomposition centrale, avec correction des arguments pris dans des composantes différentes. [M1, p. 3, proposition 1.2, p. 9, théorème 3.3, p. 21–26, propositions 5.2–5.3 et lemme 5.4]

## La lettre qui ne sert qu’une fois

**Fait du manuscrit.** Chaque produit $y_i$ est formé avec des coefficients unitaires d’une algèbre $B$ et des lettres $u_j$ ou $u_j^{-1}$. Les $u_j$ sont des unitaires de Haar et les algèbres qu’ils engendrent sont libres entre elles et avec $B$, au sens de la probabilité non commutative. Si chaque $y_i$ contient une lettre distinguée qui apparaît exactement une fois dans la liste entière des produits, alors, pour tout mot non trivial $w$ du groupe libre sur ces produits, $\tau(w(y_1,\ldots,y_r))=0$, où $\tau$ est la trace. La preuve isole les lettres distinguées et regroupe les autres dans l’algèbre des coefficients. Cette étape sert à construire les tests de moments de la marche. [M1, p. 5, lemmes 2.3 et 2.4]

**Fait du laboratoire.** CYC-0009 ajoute à une table booléenne $F$ à $n$ entrées un masque affine uniforme indépendant $H$. Les valeurs masquées aux $n+1$ adresses $0,e_1,\ldots,e_n$ sont uniformes conjointement, même après fixation de $F$. Le cycle s’en sert pour séparer les valeurs aux pivots de l’information que conserve le quotient par les masques affines. [Démonstration du cycle, « Le masque et le quotient »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md)

**Inférence de transfert.** On peut reprendre le geste du lemme 2.3 en isolant un tirage privé par observation. Écrivons $H(x)=b\oplus\bigoplus_i a_ix_i$, avec $b,a_1,\ldots,a_n$ indépendants et uniformes. Fixons $F$. Le pivot en $0$ fixe $b$ dès qu’on prescrit sa valeur masquée. Le pivot en $e_i$ dépend alors de son seul bit encore libre $a_i$. Chaque vecteur cible de $n+1$ valeurs détermine ainsi exactement un masque, donc a probabilité $2^{-(n+1)}$. Cela redonne l’étape locale par une bijection binaire. La justification non commutative requiert une traduction réelle : en signes scalaires, le carré de toute lettre vaut déjà $1$, alors que le mot carré est non trivial dans le groupe libre.

**Contre-épreuve.** À $n=2$, j’ai énuméré les huit triplets $(b,a_1,a_2)$. Sur $0,e_1,e_2$, chacun des huit mots apparaît une fois. En ajoutant $e_1+e_2$, le XOR des quatre valeurs du masque vaut zéro pour les huit tirages. Le quatrième bit est donc imposé, et cette parité de la table masquée reste celle de $F$. L’étape des pivots ne borne pas l’avantage des circuits qui lisent le reste de la table. [Bilan et question asymptotique de CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Verdict.** Le mécanisme de la lettre distinguée aide à expliquer l’uniformité des pivots affines déjà établie par les agents. La question de l’indistinguabilité sur le quotient et celle de P contre NP restent ouvertes.

**Contrôles de lecture.** Le relevé des quantificateurs, la comparaison des formules et la contre-lecture ont été effectués par un seul lecteur. Sur le PDF de 28 pages, j’ai confronté au texte paginé des passages rendus à 200 ppp des pages 1, 5, 9 et 21 et suivi dans le texte les réductions des pages 23–26. Le calcul sur les huit masques a été exécuté séparément. L’index Lean fourni ne contient aucune entrée retrouvée sous le titre du manuscrit ou les noms de la conjecture. Cette lecture ne comporte ni compilation Lean ni audit indépendant de la démonstration.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| C. A. Akemann, [*The dual space of an operator algebra*](<https://doi.org/10.1090/S0002-9947-1967-0206732-8>) | 1967 | [M1, réf. Ake67](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=20) — Continuité en norme traciale sur les boules bornées, adaptée p. 20. | à verser |
| B. Blackadar, *Operator Algebras: Theory of C∗-Algebras and von Neumann Algebras* (ISBN 9783540285175) | 2006 | [M1, réf. Bla06](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=23) — Décomposition centrale, trace à valeurs dans le centre et états traciaux sur les morceaux, p. 23–25. | à verser |
| E. Christensen, E. G. Effros, A. M. Sinclair, [*Completely bounded multilinear maps and C∗-algebraic cohomology*](<https://doi.org/10.1007/BF01388706>) | 1987 | [M1, réf. CES87](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=3) — Annulation sur la composante proprement infinie dans la réduction initiale, p. 3. | à verser |
| E. Christensen, F. Pop, A. M. Sinclair, R. R. Smith, [*Hochschild cohomology of factors with property Γ*](<https://doi.org/10.4007/annals.2003.158.635>) | 2003 | [M1, réf. CPSS03](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=23) — Réduction par compacité à des sous-algèbres séparables avec borne uniforme des primitives, p. 23. | à verser |
| J. Dixmier, [*Formes linéaires sur un anneau d’opérateurs*](<https://doi.org/10.24033/bsmf.1436>) | 1953 | [M1, réf. Dix53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=23) — Espérance conditionnelle normale qui préserve la trace sur chaque sous-algèbre, p. 23. | à verser |
| H. Furstenberg, [*Noncommuting random products*](<https://doi.org/10.1090/S0002-9947-1963-0163345-0>) | 1963 | [M1, réf. Fur63](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=9) — Passage d’une fonction harmonique à une martingale le long des produits aléatoires, p. 9. | à verser |
| Uffe Haagerup, [*An example of a non nuclear C∗-algebra, which has the metric approximation property*](<https://doi.org/10.1007/BF01410082>) | 1979 | [M1, réf. Haa79](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=13) — Contrôle de norme par la longueur des mots libres, p. 13. | à verser |
| B. E. Johnson, R. V. Kadison, J. R. Ringrose, [*Cohomology of operator algebras. III: Reduction to normal cohomology*](<https://doi.org/10.24033/bsmf.1731>) | 1972 | [M1, réf. JKR72](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=3) — Remplacement du cocycle borné par un représentant séparément normal, p. 3. | à verser |
| R. V. Kadison et J. R. Ringrose, [*Cohomology of operator algebras. I: Type I von Neumann algebras*](<https://doi.org/10.1007/BF02392032>) | 1971 | [M1, réf. KR71a](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=3) — Annulation sur la composante de type un, p. 3. | à verser |
| F. Pop et R. R. Smith, [*Vanishing of second cohomology for tensor products of type II1 von Neumann algebras*](<https://doi.org/10.1016/j.jfa.2010.01.013>) | 2010 | [M1, réf. PS10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=24) — Principe de bornes uniformes sous décomposition centrale, adapté aux entrées mixtes par une homotopie explicite, p. 24. | à verser |
| S. Popa, [*Free-independent sequences in type II1 factors and related problems*](<https://www.numdam.org/item/AST_1995__232__187_0/>) | 1995 | [M1, réf. Pop95](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=4) — Construction de suites libres dans un facteur, reprise pour les exigences finies, p. 4. | à verser |
| S. Popa, [*Independence properties in subalgebras of ultraproduct II1 factors*](<https://arxiv.org/abs/1308.3982>) | 2014 | [M1, réf. Pop14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=4) — Indépendance relative dans l’ultrapuissance pour construire les unitaires libres, p. 4–5. | à verser |
| H. Umegaki, [*Conditional expectation in an operator algebra*](<https://doi.org/10.2748/tmj/1178245177>) | 1954 | [M1, réf. Ume54](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Vanishing-of-higher-bounded-Hochschild-cohomology-September-23-2026/paper.pdf#page=23) — Bimodularité et préservation de la trace par l’espérance de la réduction séparable, p. 23. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-295/README.md`](../../../fiches/openai-math-295/README.md)
