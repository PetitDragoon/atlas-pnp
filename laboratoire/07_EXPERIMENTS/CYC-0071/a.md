# Exploration A · CYC-0071 · 29 novembre 2026

## Objectif

Décider si tout extérieur de la fibre permet d’inverser le décagone dirigé \(C\) en ne retournant que des cycles cachés dirigés de longueur au plus huit. L’équipe A a reçu l’énoncé et la littérature. Le décagone historique est parcouru dans l’ordre \(C=(80,147,145,156,157,152,153,148,151,81)\).

## Résultats connus

La proposition 4.10 de Gioan permet de passer entre deux orientations d’un même graphe ayant les mêmes degrés entrants en retournant des cycles dirigés de longueur libre. La lecture fixée permet de supprimer la liaison 0 avant la comparaison. CYC-0056 donne pour \(C\) un extérieur de distance exactement quatre. Le théorème de Gioan laisse à justifier la longueur des cycles auxiliaires.

## Approche

Un raccord \(P\) est un chemin simple caché, arête-disjoint de \(C\), dont seuls les deux bouts appartiennent à \(C\). On demande que \(P\) ferme, avec chacun des deux arcs de \(C\), un cycle de longueur au plus huit. Si \(P\) est dirigé, un des deux cycles est dirigé. Son retournement inverse tout \(P\) et dirige le second. Le deuxième retournement restaure \(P\) et achève l’inversion de \(C\). En particulier, toute corde cachée appropriée fonctionne quelle que soit son orientation. Sur ce graphe de maille six, les deux arcs du décagone entre les bouts d’une corde ont chacun cinq arêtes.

L’énumération directe des chemins extérieurs de longueur au plus trois donne les résultats suivants. Aucun raccord plus long ne peut satisfaire la condition puisque les longueurs des deux cycles totalisent \(10+2|P|\).

| Plus court raccord | Supports | Garantie pour tout extérieur |
|---|---:|---|
| 1 | 2 389 | Exactement deux coups courts. |
| 2 | 2 026 | Deux coups courts après au plus un coup extérieur de longueur libre. |
| 3 | 376 | Deux coups courts après au plus deux coups extérieurs de longueur libre. |
| Aucun | 375 | La construction par un seul raccord ne s’applique pas. |

Les coups de préparation doivent ensuite être défaits. Le raccord historique est unique et a pour étiquettes (144,149).

## Dérivation

**Préparer un raccord de longueur \(q\).** Supprimer les arêtes de \(C\) en conservant provisoirement la liaison 0. L’orientation restante est eulérienne car \(C\) était dirigé. Si \(P\) n’est pas déjà dirigé, en supprimer provisoirement les arêtes laisse deux sommets impairs, ses deux bouts. Ils appartiennent à la même composante, car toute composante a un nombre pair de sommets impairs. Un chemin simple entre ces bouts dans le graphe résiduel, et \(P\), peuvent se rencontrer en d’autres sommets. Leur concaténation est un circuit fermé sans répétition d’arête. Orienter ce circuit selon son parcours et orienter le reste de manière eulérienne, composante par composante. On obtient un nouvel extérieur équilibré où \(P\) est dirigé. Au besoin, complémenter tout cet extérieur pour rétablir la lecture 0. Cette opération conserve la directivité de \(P\).

Le désaccord entre l’extérieur initial et celui qui vient d’être construit se décompose, dans l’orientation initiale, en cycles simples dirigés disjoints en arêtes. Aucun ne contient 0. Retourner seulement les cycles qui rencontrent \(P\) suffit pour lui donner son orientation finale. Il y en a au plus \(q-1\), puisque dans le cas non dirigé \(P\) porte déjà au moins une arête du sens final. On peut alors inverser les deux cycles courts du raccord puis défaire la préparation. Les cycles de préparation sont disjoints de \(C\), et les deux coups courts ont restauré l’état préparé sur tout l’extérieur. Cette preuve donne un trajet sous plafond huit si les cycles auxiliaires employés sont courts ou s’ils admettent eux-mêmes une simulation exacte dans chacun des états où il faut les retourner. Le lemme ne garantit pas cette dernière propriété.

**Six distances exactes pour un même support et un même sens.** Pour chaque \(d=2,3,4,5,6,7\), le [vérificateur](a_verifier.py) donne une orientation complète \(X_d\), le sens du décagone et les \(d\) cycles courts étiquetés. Il vérifie les quotas, la lecture, la directivité à chaque pas et l’égalité finale avec \(X_d\mathbin{\triangle} C\). Soit \(r=\lfloor\(d-1\)/2\rfloor\). Les boules fermées de rayons \(r,d-1-r\) autour des deux extrémités sont disjointes après examen exhaustif des 903 mouvements possibles. Par réversibilité, ceci exclut tout trajet de longueur au plus \(d-1\).

| Distance | Taille de la boule de gauche | Taille de la boule de droite |
|---:|---:|---:|
| 2 | 1 | 92 |
| 3 | 80 | 75 |
| 4 | 86 | 4 074 |
| 5 | 3 610 | 2 767 |
| 6 | 3 220 | 79 395 |
| 7 | 69 595 | 81 390 |

Le témoin de distance sept vaut `63ccc9665965635c3aa66a5366a3a63a3a65a359c3c955663a93a33a65933a35` en hexadécimal, bit \(x_e=1\) pour A vers B sur la liaison \(e\). Le décagone possède le même sens dans les six témoins.

## Hypothèses

L’énumération porte sur le graphe exact `reseau(4)` et retire 0 dès l’énumération des chemins et des mouvements. La construction eulérienne provisoire inclut 0 pour préserver la parité, et la supprime du désaccord en imposant la même orientation finale sur cette liaison. La preuve des deux coups suppose des cycles simples et un raccord dirigé dans l’état courant.

## Points de rupture

Pour \(X_3\), les 41 755 états accessibles en trois coups courts au plus en préservant \(C\) arête par arête laissent tous les bits 144 et 149 égaux, donc le raccord non dirigé. Les trois coups du trajet exact retournent pourtant \(C\). Ainsi, rechercher seulement une préparation extérieure de profondeur trois perd déjà une solution de profondeur trois. Pour \(X_7\), tout chemin exact a au moins sept coups, même quand les changements extérieurs sont arbitraires. Ni l’une ni l’autre de ces constatations ne sépare des composantes. La simulation de tous les extérieurs du support historique demeure ouverte dans cette exploration.

## Références

[Gioan, proposition 4.10 et traduction locale](../../01_PROBLEM/cycle-0053/litterature.md) · [Construction de distance quatre](../CYC-0056/a.md) · [Énoncé](../../01_PROBLEM/cycle-0071/spec.md) · [Énumération, six chemins et certificat métrique](a_verifier.py).

## Prochaine expérience

Sur les extérieurs restants, chercher une condition garantissant que le cycle extérieur qui prépare le raccord est lui-même simulable sous plafond huit, ou autoriser les mouvements qui modifient immédiatement \(C\) comme pour \(X_3\). Pour une longueur supérieure à dix, le lemme du raccord reste valide lorsque les deux sous-cycles sont courts ou déjà simulables dans les deux états requis. Aucune telle décomposition de tous les cycles plus longs n’est établie ici.

## Confiance argumentée

Les dénombrements et les distances se rejouent depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/a_verifier.py`. Les prolongements fournis par un solveur ont uniquement servi à découvrir les témoins. La vérification utilise le générateur du projet et la bibliothèque standard de Python. Le vérificateur a pour empreinte SHA-256 `7c7cb24dc08ff57db53a4f496cf04794298ebbd2b2266a8c79a1b9b0f52fc308`. La preuve des deux coups sous corde et celle de la préparation à longueur libre sont combinatoires. La conclusion universelle sous plafond huit sur les extérieurs du décagone historique reste indéterminée.
