<!-- Seconde recherche (phase 5, « recherche-c ») du cycle CYC-0083, faite par le bibliothécaire le 3 décembre 2026 avec les mots de l'explorateur C, transmis par la direction. Session Claude (Opus 5.5). Le rapport de C, les dépôts A et B et les notes de direction n'ont pas été lus. Pages, résumés et notices seulement ; aucun téléchargement. Non relu par la direction ni par l'audit. -->

# CYC-0083 · Seconde recherche avec les mots de C : colliers, plages, arcs additifs, preuves paramétrées

## Questions et réponses

**L'idée de C, ramener les symétries cycliques à des colliers à une ou deux plages et réfuter tout n par des gabarits de clauses, est-elle déjà publiée ?** Non, d'après cette recherche. Ni le carnet ni les sources consultées ne réduisent un problème de polymorphismes cycliques à des colliers à peu de plages, ni ne donnent une réfutation uniforme d'une telle famille de formules.

**La « règle des trois arcs » a-t-elle un nom ailleurs ?** Oui, sous la forme d'une inférence du bibliothécaire, non auditée. L'ensemble T des longueurs d'arcs où f vaut 1 correspond exactement à un semigroupe numérique symétrique de nombre de Frobenius n. Ces semigroupes existent à toute arité impaire. Les arcs seuls ne réfutent donc jamais rien : la réfutation doit passer par les ensembles à deux plages.

**Comment juger l'idée ?** Par un calcul court : restreindre les formules déjà certifiées aux matrices dont les colonnes forment au plus cinq blocs cycliques de même type, et voir si l'insatisfiabilité survit de 9 à 23 sans tuer la majorité à 7.

## L'idée de C, telle que transmise par la direction

Une fonction cyclique ne voit d'un ensemble X ⊆ Z_n que son collier (sa classe par rotation). Si les colonnes de la matrice sont rangées en au plus cinq blocs cycliques de même type, chaque ligne est un intervalle ou un ensemble à deux plages H(a, b, c, d) = 1^a 0^b 1^c 0^d. La contrainte devient alors une clause sur quelques variables de collier, dont les paramètres sont des sommes de longueurs de blocs : O(n⁴) clauses au lieu de 6ⁿ matrices. C propose des gabarits de démonstration paramétrés linéairement par les longueurs de blocs, la règle des trois arcs (T additif sous n, un élément de chaque paire {m, n − m}) et une preuve pour tout n par automate fini ou par k-induction.

`[Inférence]` Le décompte des plages est juste : une partie d'un mot cyclique à k ≤ 5 blocs forme au plus ⌊k/2⌋ = 2 plages. Une telle matrice n'emploie donc qu'au plus cinq des six colonnes de A. Le programme Y du test cyclique a constaté que des matrices à cinq symboles distincts sont nécessaires (`C2-cyclique/y/resultats.md`, essais intermédiaires) : la restriction garde ce minimum.

## Ce que le carnet savait déjà

Requêtes du 3 décembre 2026, depuis la racine du projet. L'index par le sens date du 3 décembre à 0 h 54 ; la fiche du test cyclique, plus récente, y manque (voir le dossier principal `CYC-0083-sources.md`).

| Requête | Ce qu'elle a rendu |
|---|---|
| `mots_sens.py -k 10` « fonction invariante par rotation ne voit que le collier d'un ensemble, intervalles et ensembles à deux plages » | Familles OpenAI 150 (fonctions invariantes par translations sur un tore fini : constantes sur les classes), 082 (trace d'un produit de matrices de transfert qui compte des mots cycliques), 168, 204, 183, 293, 167, 251, 124 ; la fiche « biais cubique et paires ». Lues par leurs questions et réponses : rien sur les colliers ni sur les plages. |
| `mots_sens.py -k 10` « longueurs d'arcs additives contenant un élément de chaque paire m, n−m pour une fonction autoduale cyclique » | Familles 185 (matroïdes autoduaux), 314 (directions d'un tore), 033, 370, 294, 076, 240, 104, 068 ; la fiche « biais cubique et paires ». Rien sur les ensembles additifs de Z_n ni sur les semigroupes numériques. |
| `mots_sens.py -k 10` « preuve d'insatisfiabilité valable pour toutes les tailles par automate fini ou k-induction sur une famille paramétrée de formules » | Familles 247 (automate à préfixes, groupes périodiques), 197, 117, 207, 206, 286, 377 ; la fiche du cycle 82 ; l'état de l'art des promesses ; le dépôt extérieur `45ck-p-np-research`. Rien sur la k-induction ni sur les réfutations uniformes. |
| `mots_sens.py -k 10` « gabarits de clauses paramétrés linéairement par n, preuve uniforme pour une famille d'instances SAT » | Familles 178, 060, 235, 067, 380, 257 ; fiches de fond 28 (supports SAT par résolution), 32, 18 (audit formel) ; la fiche « deux lampes équilibrées ». Rien sur des gabarits paramétrés. |
| `memoire.py mots` « collier », « necklace », « plages », « k-induction », « automate », « matrice de transfert », « sum-free », « additif » | Correspondances de surface seulement : famille 368 (« collier » au sens géométrique), familles 129 et 134 (automates finis, hauteur d'étoile), 239 et 190 (matrices), familles où « additif » désigne autre chose. Rien sur le sujet. |
| `rg -i "necklace|collier|k-induction|run-length|two-run|sum-free"` dans `fiches/` et `laboratoire/02_LITERATURE/` ; `rg -i "intervalle|plage|arc|collier"` dans le test cyclique | Aucune occurrence pertinente. Le test cyclique parle d'orbites, de « triangles » (trois lignes dans une même orbite) et d'images par i ↦ a·i, jamais d'intervalles ni de plages. |

Ce que le carnet savait et qui touche l'idée : le germe de la confrontation du test cyclique (partition (X, Y, Z) et colonnes 00111, 01011, 01100 : f ne vaut pas 1 à la fois sur 1_X, 1_Y, 1_Z). La règle des trois arcs en est le cas où X, Y, Z sont des arcs consécutifs. Le carnet savait aussi que les noyaux sont minuscules et « presque périodiques » ; que des matrices à cinq symboles sont nécessaires ; et que la famille 082 compte les mots cycliques par la trace d'un produit de matrices de transfert. Il ne contenait ni la réduction aux colliers à deux plages, ni le lien avec les semigroupes numériques, ni de méthode de preuve uniforme en n.

## Recherche extérieure

| Requête (termes généraux) | Ce qu'elle a rendu |
|---|---|
| Moteur web : « symmetric numerical semigroup Frobenius number … number of symmetric numerical semigroups … Backelin » | Définition et caractérisations des semigroupes symétriques (genre (F+1)/2 ; irréductibles de nombre de Frobenius impair) ; dénombrement de Backelin (1990) pour tous les semigroupes de nombre de Frobenius f, de l'ordre de 2^{f/2}, sans décompte séparé des symétriques dans les extraits. |
| Moteur web : « uniform proofs of unsatisfiability for parameterized families of CNF formulas for all n, inductive proof » | Des familles explicites de formules minimalement insatisfiables prouvées par récurrence (k-CNF à peu d'occurrences, 2-CNF minimales), et la notion de famille uniforme en complexité des preuves. Rien sur une réfutation uniforme de formules de polymorphismes. |
| Crossref (notices) : semigroupes numériques (Rosales et García-Sánchez, Backelin, Kunz), méthode du cercle (Katona), anneaux paramétrés (Emerson et Namjoshi), k-induction (Sheeran, Singh et Stålmarck), model checking régulier (Bouajjani et al.), Walnut (Shallit), écart de complexité pour les familles uniformes (Riis) | Notices vérifiées ; voir la liste. Aucun texte intégral lu. |
| Dossier principal du cycle (rappel) | Stănică et Maitra (2008) : fonctions invariantes par rotation, nombre d'orbites par Burnside. Aucune contrainte de promesse, aucune étude par nombre de plages. |

## Ce que les sources disent de l'idée de C

### 1. La règle des trois arcs : les semigroupes numériques symétriques

`[Inférence]`, démonstration courte, non auditée. Soit f pliée, cyclique et symétrie du cas nº 16, d'arité n impaire. Soit T = {m ∈ [1, n − 1] : f vaut 1 sur un arc de longueur m}, bien défini par la cyclicité.
- Le pliage met exactement un élément de chaque paire {m, n − m} dans T : le complément d'un arc est un arc.
- Le germe, appliqué à trois arcs consécutifs de longueurs x, y, z, interdit x, y, z ∈ T simultanément. Donc x, y ∈ T et x + y < n entraînent x + y = n − z ∈ T.
- Posons S = {0} ∪ T ∪ [n + 1, ∞). S est stable par addition (x + y = n est impossible pour x, y ∈ T). C'est un **semigroupe numérique de nombre de Frobenius n**, et il est **symétrique** : x ∉ S entraîne n − x ∈ S. Réciproquement, tout semigroupe symétrique de nombre de Frobenius n donne un tel T.

Source pour la notion : **Rosales et García-Sánchez (2009)**, *Numerical Semigroups*, Springer, Developments in Mathematics 20, chapitre « Irreducible numerical semigroups », DOI 10.1007/978-1-4419-0160-6_4, ISBN 9781441901590. **[cité]** (notice Crossref ; définition relayée par le moteur de recherche). Origine en algèbre commutative : **Kunz (1970)**, « The value-semigroup of a one-dimensional Gorenstein ring », *Proc. Amer. Math. Soc.* 25(4), p. 748–751, DOI 10.1090/s0002-9939-1970-0265353-7 **[cité]** : un anneau local de dimension un, sous des hypothèses que je n'ai pas relues, est de Gorenstein si et seulement si son semigroupe des valeurs est symétrique. Dénombrement : **Backelin (1990)**, « On the number of semigroups of natural numbers », *Math. Scand.* 66, p. 197–215, DOI 10.7146/math.scand.a-12304 **[cité]**.

Conséquences `[Inférence]` :
- Ces semigroupes existent à toute arité impaire : ⟨2, n + 2⟩ (T = les longueurs paires) et le semigroupe de la majorité (T = ]n/2, n − 1]). **Les contraintes sur les arcs seuls ne réfutent donc rien** ; toute réfutation doit employer les ensembles à deux plages H(a, b, c, d).
- Contrôle par un petit programme du dossier de travail de la session, hors du dépôt. Les ensembles T qui vérifient la règle des trois arcs sont au nombre de 3, 6, 8, 7, 15, 20, 18, 36, 44 aux arités 9, 11, …, 25 : il y en a toujours au moins un, et le nombre n'est pas monotone. Ces nombres ne sont pas comparés ici à une table publiée.
- La règle des trois arcs ramène la partie « intervalles » du système de C à un objet classé et dénombré. La recherche porte alors sur les semigroupes symétriques de nombre de Frobenius n compatibles avec les contraintes à deux plages.
- La majorité correspond au semigroupe « ordinaire décalé » {0} ∪ ]n/2, n − 1] ∪ [n + 1, ∞). Elle cesse d'être une symétrie à 9 par une matrice à cinq symboles (123335566), qui relève de la restriction par blocs de C.

### 2. Colliers et arcs en combinatoire extrémale

**Katona (1972)**, « A simple proof of the Erdős–Chao Ko–Rado theorem », *J. Combin. Theory Ser. B* 13(2), p. 183–184 (DOI de revue dans le registre bibliographique). **[cité]** (contenu classique, non relu). La méthode du cercle ne regarde, pour un ordre cyclique fixé, que les arcs, puis moyenne sur les ordres. `[Inférence]` Pour une fonction cyclique, l'ordre cyclique est fixé par l'invariance : c'est le pendant de l'observation de C. La méthode du cercle borne des familles d'arcs ; elle ne traite pas les ensembles à deux plages.

### 3. Preuves pour tout n

- **k-induction.** **Sheeran, Singh et Stålmarck (2000)**, « Checking Safety Properties Using Induction and a SAT-Solver », FMCAD 2000, LNCS 1954, p. 127–144, DOI 10.1007/3-540-40922-x_8 **[cité]**. La k-induction prouve un invariant d'un système de transitions fixe pour toutes les longueurs d'exécution. `[Inférence]` Pour l'appliquer, il faut un système de transitions indépendant de n, dont les états portent un nombre fini d'informations sur f. Or f change avec n : la famille de C n'est pas a priori de cette forme. Il faudrait que les clauses n'emploient que des colliers aux paramètres bornés, ou affines en n avec une partie bornée.
- **Anneaux paramétrés et seuils de coupure.** **Emerson et Namjoshi (1995)**, « Reasoning about rings », POPL 1995, p. 85–94, DOI 10.1145/199448.199468 ; version de revue **Emerson et Namjoshi (2003)**, *Int. J. Found. Comput. Sci.* 14(4), p. 527–549, DOI 10.1142/s0129054103001881. **[cité]** Pour des anneaux de processus identiques, certaines propriétés valent pour toute taille dès qu'elles valent jusqu'à une taille seuil. `[Inférence]` C'est le seul résultat trouvé qui ramène « tout n » à un nombre fini de tailles pour des objets invariants par rotation. Ses hypothèses (processus identiques, jeton, logique temporelle) ne se traduisent pas telles quelles en une contrainte de polymorphisme.
- **Model checking régulier.** **Bouajjani, Jonsson, Nilsson et Touili (2000)**, « Regular Model Checking », CAV 2000, LNCS 1855, p. 403–418, DOI 10.1007/10722167_31 **[cité]** : ensembles de configurations de toutes tailles représentés par des automates. Version arithmétique : **Shallit (2022)**, *The Logical Approach to Automatic Sequences: Exploring Combinatorics on Words with Walnut*, Cambridge University Press, DOI 10.1017/9781108775267, ISBN 9781108745246 **[cité]**. Walnut décide des énoncés du premier ordre sur des suites automatiques. `[Inférence]` Utile si les gabarits de C s'écrivent comme des formules de l'arithmétique de Presburger en (n, a, b, c, d). L'inconnue f reste une fonction : l'énoncé « aucune f » est du second ordre et ne relève pas directement de ces outils, sauf si l'on fixe a priori la forme de la réfutation (le gabarit).
- **Familles uniformes en complexité des preuves.** **Riis (2001)**, « A complexity gap for tree resolution », *Comput. Complexity* 10(3), p. 179–209, DOI 10.1007/s00037-001-8194-y **[cité]**. Pour les familles de formules traduites d'un énoncé du premier ordre, la résolution arborescente a des réfutations soit polynomiales, soit exponentielles. `[Inférence]` Cela donne un cadre où une famille de formules « uniforme en n » a un sens précis. Les formules du cas nº 16 mettent en jeu l'addition modulo n ; elles ne sont pas des traductions d'un énoncé du premier ordre purement relationnel, et le résultat ne s'applique pas sans ajustement.
- **Matrices de transfert sur les mots cycliques.** Déjà dans le carnet (famille 082) : la trace d'un produit de matrices de transfert compte les mots cycliques compatibles. `[Inférence]` C'est l'outil naturel pour « automate fini sur le mot cyclique des blocs ».

### 4. Non retrouvé

Aucune source consultée ne fait l'un des trois pas suivants :
- réduire l'existence de polymorphismes cycliques d'un gabarit booléen aux valeurs sur les colliers à au plus deux plages ;
- étudier les fonctions autoduales invariantes par rotation par le nombre de plages de leurs entrées ;
- réfuter uniformement en n une famille de formules de polymorphismes par des gabarits affines en n.

La partie « règle des trois arcs » est retrouvée, par inférence, dans la théorie des semigroupes numériques symétriques. Le cœur de l'idée (la restriction par blocs, les gabarits pour tout n) ne l'est pas.

Verdict — non retrouvée après la seconde recherche

Test — Restreindre, pour chaque arité impaire de 7 à 23, la formule du test cyclique aux seules matrices dont les colonnes forment au plus cinq blocs cycliques de même type (variables : colliers à une ou deux plages, O(n⁴) clauses). L'idée vaut d'être poursuivie si la restriction reste insatisfiable de 9 à 23, avec certificat contrôlé et provenance recalculée, tandis que la majorité la satisfait à 7. Il faut ensuite qu'au moins deux arités consécutives du reste (25, 29) soient réfutées par des noyaux dont les paramètres (a, b, c, d) sont affines en n. Elle échoue telle quelle si la restriction est satisfiable à une arité où la formule complète ne l'est pas. Un modèle de la restriction donne alors l'ensemble de collier à éliminer par des matrices à six blocs ou plus. Contrôle préalable gratuit : les contraintes sur les arcs seuls doivent rester satisfiables à toute arité, puisqu'elles décrivent les semigroupes numériques symétriques ; si un programme les trouve insatisfiables, il est faux.

## Références

- K. Asimi, L. Barto, et les autres travaux du dossier principal : voir `CYC-0083-sources.md`.
- J. Backelin (1990), *Math. Scand.* 66, p. 197–215, DOI 10.7146/math.scand.a-12304 **[cité]**.
- A. Bouajjani, B. Jonsson, M. Nilsson, T. Touili (2000), CAV 2000, DOI 10.1007/10722167_31 **[cité]**.
- E. A. Emerson, K. S. Namjoshi (1995), POPL 1995, DOI 10.1145/199448.199468 ; (2003), *IJFCS* 14(4), DOI 10.1142/s0129054103001881 **[cité]**.
- G. O. H. Katona (1972), *J. Combin. Theory Ser. B* 13(2) (DOI de revue dans le registre bibliographique) **[cité]**.
- E. Kunz (1970), *Proc. Amer. Math. Soc.* 25(4), DOI 10.1090/s0002-9939-1970-0265353-7 **[cité]**.
- S. Riis (2001), *Comput. Complexity* 10(3), DOI 10.1007/s00037-001-8194-y **[cité]**.
- J. C. Rosales, P. A. García-Sánchez (2009), *Numerical Semigroups*, Springer, DOI 10.1007/978-1-4419-0160-6_4 (chapitre), ISBN 9781441901590 **[cité]**.
- J. Shallit (2022), *The Logical Approach to Automatic Sequences*, Cambridge University Press, DOI 10.1017/9781108775267 **[cité]**.
- M. Sheeran, S. Singh, G. Stålmarck (2000), FMCAD 2000, DOI 10.1007/3-540-40922-x_8 **[cité]**.
- P. Stănică, S. Maitra (2008), *Discrete Appl. Math.* 156(10), DOI 10.1016/j.dam.2007.04.029 **[cité]**.
