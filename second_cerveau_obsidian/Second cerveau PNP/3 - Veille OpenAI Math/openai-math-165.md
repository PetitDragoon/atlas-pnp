---
aliases:
  - "Famille 165 · Combien de croisements un dessin de graphe doit-il contenir ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-165/README.md"
---

# Famille 165 · Combien de croisements un dessin de graphe doit-il contenir ?

Statut — Lecture ciblée de deux prépublications. Appui à une étape du cycle 9.  
Relevé — 2026-11-28  
Mots-clés — graphes complets, formule de Harary–Hill, formule de Zarankiewicz, différences rectangulaires, masque affine  
Concepts — borne, comptage, affine, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Combien de croisements restent inévitables si l’on peut déplacer librement les sommets et les arêtes d’un dessin ?** Pour un graphe complet ou complet biparti, les intersections signées imposent une borne à tout dessin. L’ordre des arêtes rend une évaluation polynomiale injective dans le premier cas et permet de borner des rangs de matrices par les croisements dans le second. On atteint cette borne en traçant les arêtes dans deux demi-plans pour le graphe complet, ou en plaçant les deux groupes de sommets sur deux axes pour le graphe biparti.

**Comment une différence rectangulaire élimine-t-elle les contributions d’un masque affine ?** Les contributions propres à une ligne ou à une colonne s’annulent dans la somme alternée des quatre coins. Sur le carré booléen en caractéristique deux, cette différence devient un XOR.

**Un grand nombre de croisements du graphe primal contraint-il le temps de résolution binaire ?** La clique du cycle 6 a un grand nombre de croisements et ses clauses binaires positives restent traitables en temps polynomial. Un transfert de borne demanderait un lien supplémentaire entre dessin et calcul.

## En mots simples

Un dessin donne un nombre de croisements que l’on sait atteindre. Pour savoir si l’on peut faire mieux, il faut une contrainte qui survive à tous les déplacements des arêtes. L’ordre dans lequel elles arrivent à chaque sommet impose des relations entre les croisements. Ces relations exigent un nombre minimal de croisements, même dans un dessin dont les trajets sont libres. Dans chacun des deux cas, un dessin réalise exactement ce minimum.

## Les deux résultats des manuscrits

Dessiner cinq sommets dans le plan et relier chaque paire oblige à croiser deux arêtes au moins une fois. Combien de croisements restent inévitables avec davantage de sommets ? Les deux manuscrits minimisent le **nombre de points de croisement**. Les sommets sont distincts, les arêtes sont des arcs simples qui évitent les autres sommets, et les intersections intérieures sont des croisements propres, doubles et en nombre fini. Deux arêtes qui se croisent trois fois comptent pour trois. Les positions et les trajets sont libres. [M1, p. 1, §1 et M2, p. 1, §1.]

**M1 — Relier chaque paire de sommets.** Pour tout entier \(n\ge3\), le graphe complet \(K_n\), à \(n\) sommets et \(\binom n2\) arêtes, a pour nombre de croisements ordinaire

\[
\operatorname{cr}(K_n)=
\frac14\left\lfloor\frac n2\right\rfloor
\left\lfloor\frac{n-1}2\right\rfloor
\left\lfloor\frac{n-2}2\right\rfloor
\left\lfloor\frac{n-3}2\right\rfloor .
\]

Les cas \(n=1,2\) donnent aussi zéro. Pour \(n=2s+1\ge5\), le manuscrit évalue un espace de polynômes de dimension \(\binom s2^2\) sur les paires **ordonnées** d’arêtes sans sommet commun dont le nombre signé de croisements est non nul. L’ordre des arêtes autour des sommets et l’identité d’intersection de deux cycles rendent l’évaluation injective. L’image est contenue dans son orthogonal pour une forme diagonale non dégénérée. Il faut donc au moins deux coordonnées par dimension. Chaque paire non ordonnée de ce support nécessite au moins un croisement. Pour \(n\) pair et supérieur à quatre, chaque croisement d’un dessin minimal normalisé survit à exactement \(n-4\) des \(n\) suppressions possibles d’un sommet. Enfin, un dessin qui place les sommets sur une droite et trace les arêtes dans les deux demi-plans atteint la borne. Cette preuve de la formule de Harary–Hill est indépendante de la formule bipartie. [M1, p. 2, théorème 1.1 ; p. 3, lemme 2.1 ; p. 8–9, lemme 4.2 et corollaire 4.4 ; p. 10, proposition 5.1.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf)

**M2 — Relier chaque sommet du premier groupe à chaque sommet du second.** Pour tous entiers \(m,n\ge1\), le graphe complet biparti \(K_{m,n}\) possède \(m+n\) sommets, \(mn\) arêtes et vérifie

\[
d_r=\left\lfloor r/2\right\rfloor\left\lfloor(r-1)/2\right\rfloor,\qquad
\operatorname{cr}(K_{m,n})=d_m d_n .
\]

Le minimum est zéro dès qu’un groupe a au plus deux sommets. Pour la borne supérieure, on répartit chaque groupe aussi également que possible sur les deux demi-axes d’une droite, les deux droites étant perpendiculaires. Deux sommets de chaque côté d’un quadrant forment un quadrilatère dont les diagonales se croisent une fois. En position générique, additionner ces comptes dans les quatre quadrants donne exactement le produit annoncé. [M2, p. 1, théorème 1.1 ; p. 11–12, §5.1.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf)

M2 établit aussi une borne valable hors de la géométrie. Dans un espace réel de dimension \(N\), soient \(m\ge1\) paires de sous-espaces \((U_i,V_i)\) avec \(U_i\cap V_i=\{0\}\) pour tout \(i\). Alors \(\sum_{i,j}\dim(U_i\cap V_j)\le\lfloor m^2/4\rfloor N\), et la constante est atteinte. Appliqué aux graphes de matrices réelles \(X_i,Y_i\) de taille \(d\times d\), le lemme donne \(\sum_{i\ne j}\operatorname{rang}(X_i-Y_j)\ge2d_m d\) dès que toutes les différences \(X_i-Y_i\) sont inversibles. La somme compte les couples ordonnés. [M2, p. 3, lemme 2.1 ; p. 5, remarque 2.2 et corollaire 2.3.]

Pour \(n=2s+1\ge3\), l’interpolation sur deux triangles transforme chaque ordre local d’arêtes en une matrice inversible de taille \(s^2\). La même application annule les termes de ligne plus colonne et les diagonales, et associe une matrice de rang un à chaque entrée élémentaire hors diagonale. Après cette transformation, les blocs des intersections signées s’écrivent \(X_i-Y_j\). Chaque rang hors diagonale est majoré par le nombre de croisements des deux étoiles correspondantes. Dans la somme des nombres de croisements entre étoiles, chaque point est compté exactement deux fois. La borne sur la somme des rangs impose donc \(d_md_n\) croisements. Pour \(n>2\) pair, supprimer tour à tour un sommet de la seconde classe conserve chaque croisement exactement \(n-2\) fois. [M2, p. 8, lemme 3.2 ; p. 9–10, lemmes 4.1–4.2 ; p. 12–13, §5.2–5.3.]

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Dans M1, évaluer des polynômes sur les paires d’arêtes d’intersection signée non nulle. Dans M2, transformer les intersections signées en différences de matrices dont le rang minore le nombre de croisements des étoiles.
- **Sphère d’accueil** — algèbre
- **Outil** — Détecter les intersections signées par une évaluation polynomiale injective dans M1 et par des rangs de différences de matrices dans M2. — ancrage : « L’ordre des arêtes rend une évaluation polynomiale injective dans le premier cas et permet de borner des rangs de matrices par les croisements dans le second. »
- **Hypothèse qui rend l’outil applicable** — Le dessin se fait dans le plan, avec des arcs simples et un nombre fini de croisements propres et doubles. — ancrage : « Les sommets sont distincts, les arêtes sont des arcs simples qui évitent les autres sommets, et les intersections intérieures sont des croisements propres, doubles et en nombre fini. »
- **Forme d’obstacle levé** — Passer d’un dessin particulier à une borne valable pour tout dessin des mêmes graphes. — ancrage : « Pour un graphe complet ou complet biparti, les intersections signées imposent une borne à tout dessin. »
- **Ce que l’outil ne donne pas** — Une borne de temps de calcul déduite du nombre de croisements.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf) et les renvois dans leurs démonstrations.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jean-Paul Berrut et Lloyd N. Trefethen, *Barycentric Lagrange interpolation* | 2004 | [M1 réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=2) · P. 2 et 5, poids d’interpolation qui détectent les ordres locaux sur un nombre pair de nœuds. [M2 réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf#page=10) · P. 10, poids barycentriques appliqués au détecteur d’ordre. | à verser |
| J. Blažek et M. Koman, *A minimal problem concerning complete plane graphs* | 1964 | [M1 réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=9) · P. 9, construction de dessins en livre dont dérive le dessin à deux pages qui atteint la borne. | à verser |
| E. Damiani, O. D’Antona et P. Salemi, *An upper bound to the crossing number of the complete graph drawn on the pages of a book* | 1994 | [M1 réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=9) · P. 9, second antécédent des dessins en livre employés pour la borne supérieure. | à verser |
| E. de Klerk, D. V. Pasechnik et G. Salazar, *Improved lower bounds on book crossing numbers of complete graphs* | 2012 | [M1 réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=9) · P. 9, la construction par somme des indices des extrémités donne le dessin atteignant le minimum. | à verser |
| Radoslav Fulek, Michael J. Pelsmajer, Marcus Schaefer et Daniel Štefankovič, *Adjacent crossings do matter* | 2012 | [M1 réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=11) · Annexe A, p. 11, suppression des croisements entre arêtes adjacentes pour le nombre ordinaire de croisements. [M2 réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf#page=13) · Annexe A, p. 13, normalisation des croisements adjacents, détaillée pour les arcs continus. | à verser |
| OpenAI, *The crossing number of complete bipartite graphs* | 2026 | [M1 réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-graphs-September-23-2026/paper.pdf#page=3) · P. 3, 5 et 11, identité d’intersection, interpolation sur deux triangles et normalisation reprises ou adaptées de M2. La formule bipartie ne sert pas de prémisse. | [fiche de la famille 165](#les-deux-résultats-des-manuscrits) |
| Daniel J. Kleitman, *The crossing number of K5,n* | 1970 | [M2 réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf#page=13) · P. 13, compter les croisements qui subsistent à la suppression d’un sommet dans le cas pair. | à verser |
| D. R. Woodall, *Cyclic-order graphs and Zarankiewicz’s crossing-number conjecture* | 1993 | [M2 réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf#page=11) · P. 11 et 13, dessin sur deux axes et passage au cas pair par suppressions successives. | à verser |
| Casimir Zarankiewicz, *On a problem of P. Turan concerning graphs* | 1955 | [M2 réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-crossing-number-of-complete-bipartite-graphs-September-23-2026/paper.pdf#page=1) · P. 1 et §5.1, le dessin équilibré sur les axes fournit la borne supérieure. La preuve de minimalité est celle de M2. | à verser |

## Ce que le laboratoire peut reprendre

**Fait du laboratoire.** Le cycle 9 compare une table de vérité masquée par une fonction affine à une table aléatoire uniforme. À 44 variables, pour les paramètres qui autorisent une porte binaire au plus avant masquage, le rapport donne deux tests. Le premier lit les quatre adresses d’une face du cube booléen, le deuxième les huit adresses de deux faces parallèles. [Bilan du cycle 9, section « Contre-exemple à une longueur admissible »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Transfert du lemme 3.2 de M2.** La preuve y utilise une opération précise sur quatre entrées d’un tableau. La différence \(H_{00}-H_{01}-H_{10}+H_{11}\) élimine toute contribution \(H_{ij}=r_i+c_j\). L’identité subsiste dans \(\mathbf F_2\), où la soustraction devient un XOR. Sur une face à deux coordonnées libres, un masque affine est exactement de cette forme. Les quatre lectures et trois XOR éliminent donc le masque et préservent le coefficient de \(x_1x_2\) de la restriction. La fonction \(x_1x_2\) donne par exemple \(0,0,0,1\) et un test égal à un, pour tout masque affine. Sur deux faces parallèles, le XOR des deux tests annule aussi ce coefficient si la fonction est de degré au plus deux. C’est le cas de toute fonction d’une seule porte binaire. Huit lectures et sept XOR donnent alors toujours zéro. Cette traduction utilise l’identité additive élémentaire de la preuve. Les demi-signes et le détecteur de rang réel de M2 restent propres à son argument géométrique. [M2, p. 8, preuve du lemme 3.2.] [Démonstration du cycle 9](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md)

**Recalcul du témoin.** J’ai énuméré les fonctions distinctes écrites \(a+b x_i+c x_j+e x_i x_j\) pour les \(\binom{44}{2}=946\) paires et les seize choix de coefficients binaires, en dédoublonnant les formes affines. Sur 9 550 fonctions, huit donnent un XOR impair sur la face \(x_1,x_2\) et aucune sur le cube \(x_1,x_2,x_3\), les autres entrées étant fixées à zéro. Sur une table uniforme, chacun de ces XOR vaut un avec probabilité \(1/2\). On retrouve les deux écarts du cycle, \(1/2-8/9550=4767/9550\) et \(1/2\). Ce calcul établit le transfert pour le test fini. Aux budgets croissants, une fonction peut contenir des termes cubiques et l’annulation sur huit adresses cesse d’être garantie.

**Portée de M1 pour la clique du cycle 6.** Le graphe qui relie les variables de chaque clause de la clique binaire positive est littéralement \(K_n\). Sur l’exemple à 40 variables et 780 clauses, M1 donne 32 490 croisements au minimum. Le cycle 6 traite pourtant cette famille en temps polynomial par résolution binaire, avec au plus 38 clauses stockées dans un support lors de l’essai cité. La formule chiffre donc la difficulté du dessin. Le temps de résolution requiert une autre mesure. [Bilan du cycle 6, « Les trois épreuves »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0006.md)

## Vérifications et verdict

J’ai confronté les extraits paginés aux deux PDF, notamment aux rendus à 200 dpi de M1 p. 2 et 9 et de M2 p. 1, 3, 5 et 8. La contre-lecture a porté sur les planchers, les deux sens des bornes de rang et de dimension, les multiplicités ordonnées et le passage des réels aux bits. Un comptage direct des quadruplets alternés envoyés dans le même demi-plan retrouve la formule de M1 pour \(3\le n\le14\), ainsi que les 32 490 croisements à \(n=40\). Le compte par quadrants coïncide avec M2 pour les 196 couples \(1\le m,n\le14\), dont un croisement pour \(K_{3,3}\) et huit pour \(K_{4,5}\). Ces essais vérifient les constructions qui atteignent les bornes. La minimalité en toute taille repose sur les démonstrations des manuscrits.

Le fichier `formalization.yaml` de la révision `3344da59991ed94f9ba711217b29c1d760badfa6` répertorie les déclarations Lean `OAI.Paper170.complete_graph_crossing_number` et `OAI.Zarankiewicz.mainTarget_proof`. J’ai vérifié les deux entrées de cet index. La compilation par un tiers n’a pas été contrôlée et aucune compilation locale ni aucun audit indépendant des preuves n’a été effectué pour cette fiche.

**Verdict.** Le lemme rectangulaire de M2 redonne l’annulation du masque dans deux tests déjà établis du cycle 9. M1 évalue exactement le nombre de croisements de la clique du cycle 6. La question asymptotique du cycle 9 et P contre NP restent ouvertes.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-165/README.md`](../../../fiches/openai-math-165/README.md)
