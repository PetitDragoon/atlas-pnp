---
aliases:
  - "Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ?"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md"
---

# Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ?

Statut — Cadrage exploratoire interne, sans cycle ni niveau de validation. Démonstration à contre-auditer, antériorité ouverte.  
Relevé — 2026-12-15  
Mots-clés — SAT, DNNF, lecture unique, read-k, traces, compilation, arbre de preuve, portes partagées, répétitions, conflits de lecture, recollement, rang, information négative, largeur arborescente  
Concepts — decision, transfert, coupure, recollement, borne  
Format — 2026-12-15, Codex

## Questions et réponses

**Comment prouver qu’un même calcul intermédiaire ne peut servir à deux solutions différentes ?** Échanger les deux sous-calculs à la même porte. Si les deux morceaux exigent des choix incompatibles et que le circuit ne relit rien qui révèle le conflit, il accepterait un mot impossible.

**Combien coûte la décision si les deux côtés de chaque ET lisent des entrées disjointes ?** Pour la table de toutes les permissions sur les triplets de n variables, toute compilation de ce type à portes binaires demande au moins deux puissance n portes. Le partage entre branches est autorisé.

**Pourquoi tester un raccourci sur les réponses positives les plus petites peut-il tromper ?** Sur ces entrées, chaque triplet n’autorise qu’un seul motif. Un petit circuit sait en profiter. Il peut aussi manquer une entrée qui autorise tous les motifs.

## En mots simples

Un témoin choisit une valeur pour chaque variable. Quand on sépare un calcul, certaines valeurs doivent être les mêmes des deux côtés. Une machine qui peut relire des informations ou utiliser les réponses négatives a des moyens supplémentaires de contrôler cette coïncidence. On chiffre ci-dessous ce qu’exige une preuve qui utilise peu de ces possibilités.

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Par les mots, « DNNF » a renvoyé le [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|blocage sur le recollement]], « conjonction décomposable » n’avait pas de concordance exacte et « recollement blocs » a retrouvé la [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|fiche 64]]. Par le sens, « Quand peut-on recoller les morceaux de deux calculs qui donnent la même réponse sans vérifier de nouveau la cohérence des choix ? » a retrouvé notamment 26, 22, le blocage et 64. « Quand une conjonction sur des ensembles de variables disjoints exige-t-elle une représentation de taille exponentielle, malgré le partage des portes ? » a retrouvé les fiches de coupures, 14 et 16, et le cadrage sur les copies. Le cycle 40 impose une même affectation sur les états partagés. Ici on échange les preuves au lieu de compiler les états.

Les antécédents à distinguer sont les rectangles à partitions variables pour la compilation (Bova 2016), les lectures bornées des implicants minimaux (Jukna 2022), et les arbres de calcul des polynômes d’homomorphismes en arithmétique monotone (Komarath 2022). Ce dernier cadre compte des monômes. Une fonction booléenne peut accepter plusieurs fois un même témoin. Aucune priorité revendiquée pour la spécialisation ou pour la borne avec conflits.

## 1. Modèle et coût d’une trace

Reprendre la [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|fonction de décision]] \(F_{n,k}\), permissions à 1 et \(n\ge4\). Une DNNF est ici un DAG de ET et OU binaires, à littéraux signés et constantes, où les deux entrées de chaque ET dépendent syntaxiquement d’ensembles disjoints de bits de permission. Aucune obligation de rendre les alternatives des OU disjointes ni d’utiliser un arbre commun. On étudie aussi les mêmes circuits sans la condition aux ET, en forme normale négative (NNF).

Pour chaque x, l’entrée \(D_x\) permet le seul motif \(x|_T\) sur chaque support T. Ce sont les OUI minimaux. Une trace acceptante déplie le DAG en arbre en gardant un fils vrai par OU et les deux fils par ET. Chaque bit à 1 de \(D_x\) apparaît positivement dans la trace, car le retirer rendrait l’entrée négative. Une preuve partagée est dépliée à chaque utilisation.

**Mélange.** Si un mot ne permet, sur chaque T, que des motifs pris parmi \(x|_T,y|_T\), ses seules solutions possibles sont x et y. En effet, si z diffère de chacun, un support contenant une différence avec x et une avec y écarte z. On complète le support au besoin. Cette étape utilise tous les supports de taille k, avec \(k\ge2\).

## 2. Borne avec recoupements, pour k=2 et k=3

Soit S le nombre de portes d’une NNF exacte. Considérer un ensemble X de mots x avec, pour chacun, une trace choisie où au plus r supports T ont leur bit positif utilisé plusieurs fois. Les répétitions se comptent par support, sans plafonner leur multiplicité. La trace peut être différente pour chaque mot. Poser

\[
w_0=\min\{w\in\{k,\ldots,n\}:\ \binom wk+(n-w)\binom{w-1}{k-1}\ge\binom nk-r\},\qquad s=n-w_0 .
\]

On suppose \(w_0>k\). Si r est nul, \(w_0=n\) pour les deux arités. Pour k=3 cela reste vrai jusqu’à \(r=n-3\) inclus.

**Trouver une porte dans chaque trace.** Retirer de l’arbre de la trace toutes les feuilles sauf les lectures positives uniques. Conserver le sous-arbre minimal qui les relie et supprimer les sommets de degré deux. Il reste un arbre de degré au plus trois. Pour chaque variable originale i apparaissant sur au moins une feuille retenue, prendre le sous-arbre minimal reliant toutes les feuilles qui la mentionnent. Une feuille porte les k variables du support. À un sommet interne, les variables présentes dans au moins deux des trois bras sont exactement celles dont le sous-arbre passe par ce sommet. Soit w le nombre maximal de sous-arbres passant par un sommet.

Enraciner l’arbre. Pour chaque variable présente, son sous-arbre a un unique sommet le plus proche de la racine. Ordonner les variables par profondeur décroissante de ce sommet, avec les absentes d’abord. Pour une variable i, tout sous-arbre qui rencontre le sien et arrive après dans l’ordre passe par son sommet le plus haut. Cela résulte du chemin de la racine au point de rencontre. Il y a donc au plus w−1 voisins ultérieurs. Compter chaque support retenu à sa première variable. Les n−w premières variables donnent au plus \((n-w)\binom{w-1}{k-1}\) supports, les w dernières au plus \(\binom wk\). Il en reste au moins \(\binom nk-r\), donc \(w\ge w_0\).

Le plafond combinatoire à w fixé est atteint. Fixer un noyau de w−1 variables et, pour chaque variable extérieure, former un groupe de feuilles avec tous les supports qui la réunissent à k−1 membres du noyau. Ajouter une seule fois les supports internes au noyau. Relier les groupes par un arbre binaire, chaque groupe restant un sous-arbre. Hors de son groupe, une variable extérieure ne contribue à aucun recoupement. La largeur est donc au plus w et le nombre de supports est exactement le plafond par l’identité de Pascal. Cette optimalité concerne les arbres de supports. Elle ne construit pas un circuit de décision optimal.

Puisque \(w_0>k\), on atteint w à une porte ET de la trace, avec les deux fils et le contexte comme bras. Garder une telle occurrence. Pour chaque variable parmi les w, au moins deux bras contiennent une lecture positive unique sur un support qui la mentionne.

**Prix des lectures négatives.** Grouper les x par porte choisie du DAG. Pour chaque x, marquer les littéraux négatifs de sa trace qui pourraient contredire un littéral positif de l’autre partie lors du remplacement d’un des deux fils de la porte par le même fils d’une autre trace du groupe. Les deux sens d’échange et les deux fils comptent. Il est toujours licite de marquer toutes les lectures négatives. Pour chaque littéral marqué \(\neg z_{T,a}\), choisir une coordonnée i de T avec \(x_i\ne a_i\). On peut réutiliser un choix qui convient à plusieurs littéraux. Noter t une borne sur le nombre de coordonnées distinctes ainsi choisies par trace. Une DNNF permet \(t=0\), puisque les variables dans un fils sont disjointes de celles de l’autre fils et de tout contexte de la porte dans une trace, par décomposabilité à chaque ET ancêtre.

Écrire \(B(n,j)=\sum_{i=0}^{\min(j,n)}\binom ni\). Alors

\[
\boxed{|X|\le S\,B(n,s)\,B(n,t)^2.}
\]

**Preuve.** Dans chaque groupe, extraire gloutonnement un ensemble Y à distances de Hamming strictement supérieures à s. Chaque extraction enlève au plus \(B(n,s)\) mots. Prendre x et y distincts dans Y. Au sommet choisi chez x, une différence avec y appartient aux w variables couvertes au moins deux fois. Au moins un fils contient une lecture positive unique sur un support qui voit cette différence. Remplacer ce fils par le fils correspondant chez y. Le calcul perd cette lecture de x. Chez y également, une différence avec x est couverte par au moins deux bras, dont au moins un reste hors du fils transféré. Le mélange perd donc une lecture de y. Les différences utilisées peuvent être distinctes.

Si aucun littéral ne contredit un autre, mettre à 1 exactement les bits lus positivement dans la trace obtenue. La trace accepte ce mot. Ni x ni y ne convient, et le lemme de mélange exclut toute autre solution. Il faut donc un conflit entre les littéraux des deux parties.

Soit \(p_x(y)\) le produit des indicatrices \( [y_i=x_i] \) sur les coordonnées choisies chez x. Le conflit impose \(p_x(y)p_y(x)=0\), car le bit positif de l’autre trace a précisément le motif interdit par la lecture négative. Sur la diagonale, le produit vaut 1. La matrice \(A=(p_x(y))_{x,y\in Y}\) a rang au plus \(B(n,t)\) sur les réels par développement en monômes multilinéaires de degré au plus t. Le produit terme à terme de A avec sa transposée vaut l’identité, et son rang est au plus le carré du rang de A, en multipliant deux développements en matrices de rang un. Donc \(|Y|\le B(n,t)^2\). Sommer sur les portes donne la borne.

Pour toutes les \(2^n\) entrées minimales, si \(r=o(n^k)\) et \(t=o(n)\), alors \(S\ge2^{n-o(n)}\). En effet, la différence entre le nombre total de supports et le plafond pour \(w_0=n-s\) vaut \(\binom{s+1}2\) en arité deux et \((w_0-1)\binom{s+1}2+\binom{s+1}3\) en arité trois. Cette différence est au plus r, donc \(s=o(n)\). La somme binomiale à un rayon sous-linéaire vaut \(2^{o(n)}\).

## 3. Contrôles adverses

**La même borne pour deux et trois.** Une DNNF a r et t nuls et exige au moins \(2^n\) portes dans les deux cas. Il en va de même d’un circuit monotone ayant pour chaque x une trace sans répétition positive. La majoration par énumération est \(O(n^k 2^n)\). Le paramètre n est le nombre de variables originales, l’entrée a \(2^k\binom nk\) bits. Pourtant 2-SAT se décide en temps polynomial. Le coût de compilation peut être très supérieur à celui de la décision.

**Une branche peu coûteuse avec négations.** Pour k=3, essayer les quatre valeurs des deux premiers bits. Pour chaque autre position v, exiger que pour le triplet des deux premiers avec v, exactement une des deux valeurs de v soit permise sous ce choix. En déduire le bit puis vérifier toutes les autres permissions nécessaires. C’est une condition suffisante. On peut en faire une NNF de taille \(O(n^3)\). Pour chaque v, utiliser le OU des deux alternatives « valeur b permise et valeur opposée interdite ». Dans les autres triplets, tester que le motif choisi est permis et que ses bits hors des deux premiers sont imposés par l’interdiction de leurs opposés sur les triplets de départ. Avec l’unicité déjà exigée, ces tests négatifs suffisent.

Sur chaque \(D_x\), une trace de cette branche lit chaque permission positive une fois et seulement \(n-2\) interdictions distinctes, éventuellement répétées. La branche échoue sur le mot tout à 1, pourtant OUI. En la mettant en OU avec un décideur exact quelconque, les traces faciles sont disponibles sur tous les minimaux, indépendamment du coût de ce décideur. Une borne sur les seuls minimaux doit donc payer les conflits négatifs ou contrôler d’autres entrées.

## 4. Portée et contrôles

Le minorant DNNF se transporte à tout remplacement d’une permission par une fonction non constante de bits privés disjoints. Une restriction redonne F à inversions près et ne détruit pas la décomposabilité. Les paramètres r et t des traces particulières dépendent du calcul et du codage. Ils ne constituent pas à eux seuls un invariant du temps de décision.

Le [programme de contrôle](../../../experiences/invariant_reutilisation_et_traces.py) optimise par programmation dynamique tous les arbres binaires pour chacune des 2 124 familles non vides de supports de n=4 ou 5 et k=2 ou 3, configurations étiquetées comprises. Pour n=5 et k=3, la largeur minimale vaut 5 après retrait de zéro, un ou deux triplets. Avec trois retraits bien choisis, elle tombe à 4. Il vérifie le mélange sur toutes les paires de mots à n=4 à 7, les \(8^4\) entrées qui permettent exactement un motif par triplet à n=4, et la branche sur des entrées aléatoires avec et sans témoin ajouté. À n=5, les 32 minimaux passent. Sur 1 000 entrées avec témoin ajouté, seules 138 passent. Il s’agit d’un test à graine fixée. Le programme ne vérifie pas formellement la démonstration sur les DAG.

## 5. Épreuve suivante réalisée sur des témoins uniques

Sur \(n=3b+1\) variables, prendre b groupes de quatre avec un seul nom commun à tous et trois noms privés par groupe. Choisir x. Pour chacun des quatre triplets de chaque groupe, autoriser les quatre motifs de même parité que la projection de x. Tous les autres triplets sont libres. Il y a exactement un témoin. En ordonnant les quatre lignes par la position omise, la matrice locale sur le corps à deux éléments est \(I+J\), J toute à un. Son carré est l’identité car \(J^2=4J=0\). Chaque groupe livre donc ses quatre bits en temps constant. Sur des seconds membres arbitraires il suffit en plus de vérifier la cohérence du bit commun.

Pour la règle qui complète une équation de trois bits dès que deux sont connus, le nombre minimal de valeurs correctes à fournir est exactement **b+1**. Sans valeur privée initiale dans un groupe, même le centre connu n’y déclenche rien. Avec exactement une valeur privée par groupe et aucune autre, aucune équation ne démarre. Donner le centre et une valeur privée par groupe suffit. Dès deux groupes, aucune paire initiale ne suffit. Cela concerne cette propagation locale, avec des valeurs justes fournies au départ. Le calcul linéaire explique pourquoi le seuil ne donne aucune borne de temps pour la décision générale.

Le programme a parcouru tous les sous-ensembles de départ et tous les mots x pour b de 1 à 5. À n=16, les 65 536 seconds membres produits sont distincts et le minimum est six. Sur cette famille, le mélange de la section 1 échoue pour les entrées élargies. Deux témoins qui s’accordent au centre et diffèrent sur deux groupes permettent de choisir un groupe de chacun. Pour reprendre l’échange de traces, il faut maîtriser ces témoins supplémentaires.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|Combien de fois faut-il réutiliser un fil pour décider SAT ?]] (prolonge la comparaison des coûts sur les mêmes permissions de)
- compare : [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?]] (compare le prix de la compilation décomposable au traitement direct étudié dans)
- s'appuie sur : [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Comment décider avec de nombreux états partagés entre blocs ?]] (reprend l’exigence d’un témoin commun aux blocs de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md`](../../../fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md)
