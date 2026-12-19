---
aliases:
  - "Famille 157 · Colorations de graphes, mineurs de clique et certificats par flot"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-157/README.md"
---

# Famille 157 · Colorations de graphes, mineurs de clique et certificats par flot

Statut — Trois prépublications d’OpenAI datées du 23 septembre 2026, lecture ciblée  
Relevé — 2026-11-28  
Mots-clés — conjecture de Hadwiger, invariant de Colin de Verdière, coloration par listes, couplage, flot entier  
Concepts — borne, decision, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Un graphe peut-il exiger plus de couleurs qu’on ne peut y trouver de groupes connexes disjoints reliés deux à deux ?** Le nombre de couleurs peut dépasser le nombre maximal de groupes disjoints de ce type. En revanche, un multiple absolu de ce maximum suffit, même lorsque chaque sommet doit choisir sa couleur dans sa propre liste.

**Qu’est-ce qu’un certificat de mineur de clique de taille h dans un graphe fini ?** Il donne h ensembles de sommets connexes, deux à deux disjoints, et au moins une arête entre chaque paire d’ensembles.

**Comment certifier que chaque clause disjointe du cercle peut recevoir son propre bloc alternant ?** Dans le graphe biparti clauses–blocs, toute sous-famille de t clauses touche 3t positions distinctes. Un bloc en contient au plus trois, d’où au moins t blocs voisins et la condition de Hall.

## En mots simples

Une couleur doit séparer les deux extrémités de chaque arête. Dans les graphes construits, trois sommets quelconques contiennent deux voisins, si bien qu’une couleur couvre au plus deux sommets. Pourtant on y trouve trop peu de groupes connexes disjoints tous reliés entre eux pour atteindre le nombre de couleurs nécessaire. Si l’on multiplie le nombre maximal de groupes par une constante assez grande, cette quantité suffit même pour des listes de couleurs propres à chaque sommet.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — M1 compte les groupes d’un mineur par taille. M2 borne le corang après avoir remplacé chaque sommet par une clique. M3 passe de couvertures fractionnaires par des stables à une coloration par listes, en reliant des groupes de sommets par des chemins disjoints.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Dans M1, combiner une contrainte de parité avec le contrôle des conflits entre arêtes échantillonnées. — ancrage : « Les auteurs interdisent un triangle de non-adjacences par une identité de parité. Ils contrôlent ensuite les conflits entre paires d’arêtes dans un échantillon. »
- **Hypothèse qui rend l’outil applicable** — Construire des graphes dont les ensembles indépendants ont taille au plus deux et dont les appariements d’arêtes mutuellement reliées sont petits. — ancrage : « Pour des entiers $m$ arbitrairement grands, il existe un graphe à $m$ sommets tel que $\alpha(G)\leq 2$ et $\mathrm{cm}(G)<m/100$. »
- **Forme d’obstacle levé** — Comparer la taille maximale d’un mineur complet au nombre minimal de couleurs dans les mêmes exemples. — ancrage : « D’où, sur leurs exemples, $h(G)<26m/75+2/3<m/2\leq\chi_f(G)\leq\chi(G)$, où $\chi_f$ est le nombre chromatique fractionnaire. »
- **Ce que l’outil ne donne pas** — Dans le transfert des chemins disjoints de M3, un appariement fixé donne certains témoins du système de clauses.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**Verdict — Le lemme de chemins disjoints de M3 redonne la construction d’un témoin pour les clauses disjointes de CYC-0037.** Il explique pourquoi chaque clause peut recevoir son propre bloc de lampes. Le comptage sur un câblage disjoint quelconque reste ouvert dans ce cycle, tout comme la question P contre NP.

## Ce que démontrent les trois manuscrits

Colorier un graphe consiste à attribuer des couleurs différentes aux deux extrémités de chaque arête. On note $\chi(G)$ le minimum de couleurs et $\alpha(G)$ le nombre maximal de sommets deux à deux non adjacents. Le nombre de Hadwiger $h(G)$ est le plus grand nombre de groupes connexes et disjoints qu’on peut choisir avec au moins une arête entre chaque paire de groupes. Ces groupes forment un *mineur de clique*. Tous les graphes ci-dessous sont finis et simples.

**M1. Le coefficient un échoue.** Pour des entiers $m$ arbitrairement grands, il existe un graphe à $m$ sommets tel que $\alpha(G)\leq 2$ et $\mathrm{cm}(G)<m/100$. Ici $\mathrm{cm}$ compte le plus grand nombre d’arêtes disjointes telles que, pour chaque paire d’entre elles, une arête supplémentaire relie leurs extrémités. Les auteurs interdisent un triangle de non-adjacences par une identité de parité. Ils contrôlent ensuite les conflits entre paires d’arêtes dans un échantillon. En comptant les groupes d’un mineur selon leur taille, ils obtiennent $h(G)\leq(m+4\,\mathrm{cm}(G)+2)/3$. Chaque classe de couleur couvre au plus deux sommets et la même limite vaut pour chaque ensemble indépendant utilisé dans une couverture fractionnaire. D’où, sur leurs exemples, $h(G)<26m/75+2/3<m/2\leq\chi_f(G)\leq\chi(G)$, où $\chi_f$ est le nombre chromatique fractionnaire. [M1, p. 3, théorème 1.1 et corollaire 1.2, p. 7–8, lemme 2.2, p. 15, proposition 3.5.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf)

**M2. Une borne spectrale échoue aussi.** L’invariant $\mu(G)$ est la dimension maximale du noyau d’une matrice symétrique réelle associée au graphe, négative sur les arêtes, nulle hors des arêtes en dehors de la diagonale, ayant exactement une valeur propre négative et vérifiant la propriété forte d’Arnold. Il existe des graphes d’ordre $N$ arbitrairement grand tels que $\alpha(G)\leq2$ et $\mu(G)+1<N/2\leq\chi_f(G)\leq\chi(G)$. Les auteurs fixent un graphe de base à $m$ sommets satisfaisant trois conditions de conflit, puis remplacent chaque sommet par une clique de taille $s$. Pour tout $s$ assez grand, le rang de chaque matrice de signe et d’inertie prescrits dépasse $ms/2+1$, même si l’on relâche la condition d’Arnold. Le théorème du rang donne alors la majoration du noyau pour $N=ms$. Puisque $h(G)\leq\mu(G)+1$, ces exemples réfutent aussi l’inégalité de Hadwiger. [M2, p. 3–4, définition et théorème 1.1, p. 5–6, théorème 1.2 et corollaire 1.3.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-Colin-de-Verdiere-chromatic-conjecture-September-23-2026/paper.pdf)

**M3. Une constante absolue suffit, même avec des listes.** Il existe un entier $C\geq1$ tel que, pour tout graphe fini simple non vide $G$ et pour toute attribution à chaque sommet d’une liste finie d’au moins $C h(G)$ couleurs, on peut colorier proprement le graphe en choisissant dans ces listes. La constante est indépendante du nombre de sommets et du nombre total de couleurs disponibles. En donnant partout la même liste, on retrouve $\chi(G)\leq C h(G)$. M2 en déduit aussi $\chi_{\rm liste}(G)\leq C(\mu(G)+1)$. Ces conclusions portent sur l’existence de colorations. [M3, p. 1, théorème 1.1 et corollaire 1.2, p. 40, conclusion de la preuve. M2, p. 6, corollaire 1.4.] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-list-coloring-bound-in-terms-of-the-Hadwiger-number-September-23-2026/paper.pdf)

## Construire le témoin du cycle 37

**Fait du laboratoire.** Sur un cercle ordonné de $n\geq5$ lampes, chaque fenêtre de trois lampes doit contenir les deux valeurs. S’y ajoutent $t$ clauses signées de trois positions chacune, à supports deux à deux disjoints. Le laboratoire découpe le cercle en blocs de deux lampes, avec un bloc de trois si $n$ est impair. Alterner les valeurs à l’intérieur de chaque bloc satisfait toutes les fenêtres, car chacune contient deux voisines d’un même bloc. Il reste à attribuer à chaque clause un bloc distinct qui contient un de ses littéraux, puis à orienter ce bloc pour rendre le littéral vrai. [Démonstration de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Bilan audité du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Transfert du lemme.** Pour deux ensembles de sommets disjoints $A,B$ et un entier $j\geq1$, M3 construit $j$ chemins disjoints en sommets si, après toute suppression de moins de $j$ sommets, il reste un chemin de $A$ vers $B$. Les chemins peuvent être tronqués pour ne toucher $A\cup B$ qu’à leurs extrémités. Prenons pour graphe les incidences entre clauses ($A$) et blocs ($B$), et $j=t$ si $t>0$. Après avoir retiré $a$ clauses, les $t-a$ survivantes occupent $3(t-a)$ positions distinctes, donc touchent au moins $t-a$ blocs de taille maximale trois. Un retrait total de moins de $t$ sommets peut avoir effacé au plus $t-a-1$ blocs. Une incidence subsiste. Le lemme donne alors $t$ chemins qui se réduisent chacun à une arête clause–bloc, puisque le graphe entier est $A\cup B$. Ces arêtes forment précisément le couplage utilisé par le cycle. Pour $t=0$, tout choix d’orientations des blocs convient. La preuve par flot entier de M3 fournit ainsi une autre justification de l’étape classique de Hall utilisée par les agents. [M3, p. 23–24, lemme 6.1.] [Construction locale du modèle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Contrôle de la limite.** Sur six lampes avec la clause $x_1\lor x_3\lor x_5$, fixer le premier bloc à $10$ pour certifier $x_1=1$ laisse deux blocs libres, soit $2^2=4$ témoins. J’ai parcouru les $2^6=64$ mots en testant les six fenêtres circulaires et la clause. Il y a **19** mots admis, dont **7** alternent dans les trois blocs et **4** alternent dans les trois blocs avec $x_1=1$. Le couplage fixé fournit des solutions distinctes et son certificat laisse de côté d’autres solutions. Sur des clauses de 3-SAT à supports qui se recouvrent, les $3(t-a)$ occurrences peuvent en outre réutiliser les mêmes positions et le calcul des voisins perd sa justification. [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Témoin à six lampes et portée du comptage]]

**Un second emploi du flot.** Dans la preuve de M1, une loi de probabilité respectant trois plafonds de densité est représentée par un flot de valeur un. Si cette valeur est inaccessible, les sommets atteignables dans le réseau résiduel d’un flot maximal délimitent une coupe de capacité strictement inférieure à un. CYC-0016 emploie la même égalité entre flot maximal et capacité d’une coupe, avec des quotas entiers d’orientation des liaisons de glace. Dans le témoin publié au rang 263, cinq sorties sont déjà imposées sur le bord de trois sites et seules trois liaisons peuvent encore entrer. Il reste au moins $5-3=2$ sorties nettes, alors que l’équilibre exige zéro. Ce rapprochement explique le certificat local de refus. Les capacités probabilistes de M1 sont propres à sa construction aléatoire de graphes. [M1, p. 13, preuve du lemme 3.3.] [Énoncé de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/spec.md) · [Vérification du témoin du rang 263](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

## Portée des vérifications

J’ai rapproché la pagination continue des textes de celle des trois PDF (104, 131 et 42 pages), lu les passages cités et vérifié à l’image M1 p. 3 et 13, M2 p. 4 et 6, M3 p. 1 et 23–24. La contre-lecture a distingué les ordres arbitrairement grands de M1 et M2 du quantificateur universel de M3, contrôlé le sens de $h(G)\leq\mu(G)+1$ et éprouvé la différence entre trouver un témoin et les compter tous. Le calcul sur six lampes a été exécuté pour cette fiche. Le témoin de glace est celui rapporté dans l’audit du laboratoire.

L’index Lean de la révision figée répertorie pour M1 la déclaration OAI.HadwigerCounterexample.not_hadwiger_conjecture. Je n’y ai trouvé aucune entrée correspondante pour M2 ou M3. J’ai vérifié l’inscription de M1, sans examiner de journal de compilation par un tiers ni compiler la preuve localement. Cette lecture ciblée est celle d’un seul lecteur et laisse l’audit indépendant des preuves intégrales à effectuer. [Index officiel des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Hadwigers-conjecture-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-Colin-de-Verdiere-chromatic-conjecture-September-23-2026/paper.pdf) et [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-list-coloring-bound-in-terms-of-the-Hadwiger-number-September-23-2026/paper.pdf) et les passages des manuscrits qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Imre Csiszár, *I-divergence geometry of probability distributions and minimization problems* | 1975 | M1, réf. 8. La projection qui minimise l’entropie relative donne le support de la loi réalisable dans M1 et le potentiel de l’échantillonnage dans M2. | à verser |
| L. R. Ford Jr. et D. R. Fulkerson, *Maximal flow through a network* | 1956 | M1, réf. 12. M1 et M2 traduisent des plafonds de densité en capacités de coupe. M3 utilise la version entière pour les chemins disjoints du lemme 6.1. | à verser |
| Monique Laurent et Bernard Mourrain, *A generalized flat extension theorem for moment matrices* | 2009 | M1, réf. 20. M1 et M2 reprennent les opérateurs de multiplication sur un quotient de matrices de moments et démontrent la version booléenne tronquée nécessaire. | à verser |
| M. Gromov, *Hyperbolic groups* | 1987 | M2, réf. 13. M2 reprend l’approximation par un arbre d’un ensemble fini de points hyperboliques, avec une erreur logarithmique. | à verser |
| OpenAI, *A linear list-coloring bound in terms of the Hadwiger number* | 2026 | M2, réf. 24. M2 applique le théorème 1.1 de M3 à son corollaire 1.4 pour majorer le nombre chromatique de liste par le paramètre spectral. | [Famille 157](#ce-que-démontrent-les-trois-manuscrits) |
| Hein van der Holst, László Lovász et Alexander Schrijver, *The Colin de Verdière graph parameter* | 1999 | M2, réf. 27. Le § 1.3 et le théorème 2.4 donnent la monotonie par mineurs et la valeur sur une clique qui relient les deux contre-exemples de M2. | à verser |
| Karl Menger, *Zur allgemeinen Kurventheorie* | 1927 | M3, réf. 18. Le lemme 6.1 de M3 transforme l’absence de petite coupe de sommets en chemins disjoints. | à verser |
| Luke Postle, *Further progress towards the list and odd versions of Hadwiger’s conjecture* | 2020 | M3, réf. 22. M3 adapte les chemins géodésiques à extrémités libres, la séparabilité pour les listes et la récursion sur les mineurs enracinés. | à verser |
| Bruce Reed et Paul Seymour, *Fractional colouring and Hadwiger’s conjecture* | 1998 | M3, réf. 23. La borne fractionnaire donne la réserve de stables dont M3 tire ses échantillons au théorème 2.1. | à verser |

[Tableau complet des 30 travaux](../../../laboratoire/02_LITERATURE/openai-math-157-travaux-anterieurs.md)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-157/README.md`](../../../fiches/openai-math-157/README.md)
