# CYC-0069 · Décider par orientations avant la déformation

Le [script exécutable avec Python](orientations.py) décide les clauses à la racine du réseau direct. Pour les deux entrées strictes, il retrouve les décisions et le comptage indépendant sur les 32 affectations donne 0 et 4. Sur deux familles connexes dont chaque variable apparaît une fois par signe, un seul parcours du graphe sépare les cycles satisfaisables des chemins contradictoires.

## Rejouer

Depuis la racine du dépôt, la première commande vérifie les expériences et la seconde décide un fichier DIMACS.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0069/orientations.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0069/orientations.py laboratoire/07_EXPERIMENTS/CYC-0069/strict-non.cnf
```

## Paramètre et correction

Une variable de la formule a un arbre d’égalités à ports externes. Une valeur commune sur ses occurrences s’étend de façon unique aux fils internes et à leurs subdivisions. Les listes de littéraux donnent donc directement les choix possibles sur les ports externes. Le script les lit dans le DIMACS et calcule sur cette représentation. Une variable déclarée inutilisée peut recevoir l’un ou l’autre bit.

Le programme supprime les clauses tautologiques et les répétitions internes de littéraux. Une clause vide impose NON. Il affecte ensuite chaque littéral pur à vrai et retire ses clauses, jusqu’à stabilisation. Ces retraits préservent l’existence puisque les variables fixées n’ont aucune occurrence de signe opposé dans le résidu. Ils peuvent modifier le nombre de solutions.

Dans le noyau stabilisé sans clause vide, B contient chaque variable dont une polarité apparaît dans au moins deux clauses. Le paramètre b est la taille de B. Chaque variable présente hors de B a au moins une occurrence de chaque signe par absence de littéraux purs, et au plus une de chaque signe par définition de B. Après affectation de B et nouvelle purge, les multiplicités des survivantes ont seulement décru. Elles sont donc à nouveau exactement une par signe.

On identifie chaque clause résiduelle à un sommet et chaque variable à une arête entre ses deux clauses. Les extrémités sont distinctes et les arêtes parallèles sont conservées. Orienter une arête vers une extrémité choisit le bit qui rend vrai le littéral de cette clause. Une solution est ainsi une orientation dans laquelle chaque sommet reçoit une arête. Pour une composante à n sommets et e arêtes, sommer les degrés entrants impose e ≥ n. Réciproquement, pour e ≥ n une composante connexe possède un cycle. L’orienter circulairement, y compris pour deux arêtes parallèles, puis orienter une forêt couvrante du cycle vers l’extérieur donne à chaque sommet le degré entrant requis. Le résidu vide réussit. Une branche répond OUI exactement quand toutes ses composantes passent ce test. L’entrée est satisfaisable exactement quand une branche répond OUI.

## Entrées strictes

| Entrée | Variables | Clauses | Fils subdivisés | b | Branches essayées | Décision | Solutions au cube |
|---|---:|---:|---:|---:|---:|---|---:|
| [strict-non.cnf](strict-non.cnf) | 5 | 8 | 66 | 5 | 32 | NON | 0 |
| [strict-oui.cnf](strict-oui.cnf) | 5 | 8 | 66 | 5 | 17 | OUI | 4 |

La comparaison porte sur chaque port dans l’ordre du fichier. Les incidences non signées coïncident. Les degrés des cinq variables sont 8, 4, 4, 4, 4. Le réseau avant subdivision comporte 24 fils de clauses et 9 fils internes aux arbres, d’où 66 fils après subdivision. Dans le premier fichier la variable 1 a quatre occurrences de chaque signe. Dans le second elle en a cinq positives et trois négatives. Chacune des quatre autres variables a deux occurrences de chaque signe. La purge initiale ne retire rien et b = 5 dans les deux cas. Le nombre de branches essayées pour OUI dépend de l’ordre d’énumération.

## Familles connexes de paramètre nul

Pour chaque arête entre deux sommets u et w, le générateur introduit une variable distincte, positive dans la clause de u et négative dans celle de w. Chaque variable apparaît alors une fois par signe et b = 0 pour chaque taille. Un cycle de k arêtes a k clauses de largeur deux. Un chemin de k arêtes a k+1 clauses, dont deux unitaires. Chaque construction est connexe, respecte m ≤ 5v et se décide en une branche.

| Famille | (v,m) | (n,e) dans l’unique composante | Décision | Nombre de solutions |
|---|---|---|---|---:|
| Cycle | (k,k) | (k,k) | OUI | 2 |
| Chemin | (k,k+1) | (k+1,k) | NON | 0 |

Les deux solutions du cycle sont ses deux orientations circulaires, puisque e = n impose exactement une arête entrante par sommet. Le script vérifie le test des composantes pour k = 3, 4, 8, 12, 64, 256, 1024. Il compte aussi directement sur les 2^k mots pour les quatre premières tailles.

## Composantes multiples et multiarêtes

Deux graphes à v = m = 4 ont chacun deux composantes sur les paires de sommets (0,1) et (2,3). Doubler chacune des deux arêtes donne les tailles (n,e) = (2,2) et (2,2). Le cube retrouve les quatre orientations satisfaisantes. Mettre une seule arête sur la première paire et trois arêtes parallèles sur la seconde donne (2,1) et (2,3). Le cube retrouve zéro solution. Le surplus de la seconde composante ne compense pas le déficit de la première. Dans les deux graphes, chaque variable est encore présente une fois par signe et b = 0.

Un contrôle complémentaire forme les 26 clauses non vides sans répétition ni tautologie sur trois variables. Pour les 17 902 sous-ensembles de zéro à quatre clauses, la décision coïncide avec la visite des huit affectations dans 16 241 cas OUI et 1 661 cas NON. Le script rejoue également la formule vide, la clause vide, une répétition de littéral et une tautologie en présence de variables inutilisées.

## Coûts et portée

Pour p ports après lecture et m clauses, la représentation du réseau initial et ses subdivisions demandent O(v+m+p) mots. Le script emploie directement la liste des ports et vérifie le nombre de fils sur la paire stricte. À largeur trois, la lecture, la normalisation et l’indexation des occurrences prennent un nombre polynomial d’opérations, et p ≤ 3m après normalisation. Chaque balayage de la purge parcourt au plus m+p entrées et chaque tour effectif retire au moins une variable. Pour chaque affectation de B, la restriction, la construction des composantes et leur parcours utilisent un espace O(v+m+p) mots. L’énumération des affectations garde une seule branche en mémoire. En incluant les balayages successifs, l’évaluation des branches et le coût binaire des indices, le temps sur la promesse vaut 2^b · poly(v+1), en espace polynomial. Le parcours exhaustif indépendant des 2^v affectations appartient uniquement au protocole de vérification.

Cette option intervient **avant la déformation**, quand on peut encore identifier les clauses et les arbres d’égalités. Sur b = o(v/√log(v+2)), elle donne une meilleure borne en exposant que la contraction de référence. La promesse entière autorise b = v. Alterner ses pas avec ceux de la contraction exacte conserve la garantie générale en 2^O(v/√log(v+2)) à facteur polynomial près. Les tenseurs créés par la déformation n’ont aucune obligation de conserver les deux occurrences et leurs polarités.
