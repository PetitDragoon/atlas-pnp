# Un intervalle de triplets pour les supports non constants

Cette variante issue de l'exploration C conserve le bord trié et des plages de triplets consécutifs dans l'ordre lexicographique de **ce bord**. Un intervalle se note par ses deux triplets extrêmes, exprimés chacun par trois indices locaux. À une fusion, le prototype décode les intervalles de chaque enfant dans ses propres coordonnées, supprime les triplets dont une variable sort du bord, puis trie, dédoublonne et recode dans les coordonnées du parent. La suppression est exacte parce que les variables intérieures peuvent toutes valoir un. Le format s'applique à des triplets positifs distincts ; la règle signée du cycle couvre une classe plus large. [Prototype et rejeu](intervalles.py)

Sur un arbre quelconque, il peut y avoir jusqu'à C(b,3) intervalles pour b variables de bord. La procédure ci-dessus en traite toujours un nombre polynomial. Pour la formule **complète** de triplets positifs sur l'arbre de CYC-0006, il y a au plus **un** intervalle par nœud. En effet, son graphe est une clique et l'ordre de pivots retenu est l'ordre croissant des noms. Le sélecteur garde le premier ordre si sa largeur passe le seuil. Au-delà du seuil, la clique elle-même est le cœur qui fait conserver cet ordre. Le groupe d'un pivot reçoit ses feuilles brutes triées avant les facteurs antérieurs. Un groupe antérieur complet a déjà éliminé son pivot : ses nouvelles clauses sont toutes satisfaites par ce pivot et les groupes encore antérieurs étaient universels, par induction. Il transmet donc le descripteur vrai.

Dans tout sous-arbre partiel du groupe, les feuilles brutes du pivot forment une tranche consécutive de sa liste triée. Les triplets ayant le même premier élément sont eux-mêmes consécutifs parmi tous les triplets. La projection ne conserve que les triplets entièrement visibles. Restreindre l'ordre global aux triplets dont les variables restent dans le bord préserve l’ordre lexicographique ; l'intersection d'une tranche avec cette sous-suite est encore une tranche, éventuellement vide. Le rangement des feuilles, des littéraux et le choix de nouveaux identifiants peuvent changer les triplets extrêmes. L'argument continue à valoir pour la famille complète sur les noms effectivement fournis.

| Variables | Nœuds de l'arbre | Supports non constants, chacun à une plage | Clauses décodées au total des fusions |
|---:|---:|---:|---:|
| 5 | 19 | 16 | 23 |
| 8 | 111 | 105 | 213 |
| 16 | 1 119 | 1 105 | 3 325 |
| 24 | 4 047 | 4 025 | 14 469 |
| 32 | 9 919 | 9 889 | 39 741 |
| 48 | 34 591 | 34 545 | 159 153 |

Les résultats ont été comparés nœud par nœud à la CNF signée, sur la présentation d'origine puis après renommage espacé et permutation. L'espace des coordonnées du bord s'ajoute au stockage des deux extrêmes. Le compteur de la dernière colonne mesure les triplets lus après décodage ; un intervalle court à écrire peut demander plusieurs centaines de lectures lors de sa prochaine fusion.

Le script vérifie aussi la délimitation du résultat sur un arbre choisi à la main. Sur quatre variables, un enfant contenant 123 et 134, avec 124 et 234 à l'extérieur, a besoin de deux plages dans l'ordre du bord. Stocker une seule plage ajouterait la clause 124 et rejetterait à tort l'affectation dont seul le bit 3 vaut un.
