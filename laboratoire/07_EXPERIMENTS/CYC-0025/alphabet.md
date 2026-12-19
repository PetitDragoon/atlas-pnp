# Complément · Toute augmentation impliquée sur les 71 noms du tore

28 novembre 2026. Ce résultat complémentaire porte sur la variante qui retient les sous-clauses minimales. Il utilise le DIMACS précis de 1 592 clauses et un certificat supplémentaire, établi après le dépôt du manuscrit. [DIMACS de référence](../CYC-0021/tore-ternaire.cnf) · [Algorithme](minimales.py) · [Vérification exécutable](alphabet.py) · [Valeurs certifiées](alphabet.json)

**Énoncé.** Soit F ce fichier et H ses 25 auxiliaires. Ajouter une liste finie quelconque de clauses de largeur au plus trois sur les mêmes 71 noms, chacune impliquée par F. Dans la vue obtenue par la variante, H figure toujours parmi les classes proposées. Le contrôle signé certifie H exactement lorsqu’il existe encore une autarcie sur ce domaine pour les occurrences brutes. La règle reçoit seulement le DIMACS résultant. Le nombre d’ajouts, leurs signes et leurs supports sont libres. D’autres classes peuvent être proposées. Une bijection signée transporte cet énoncé à l’alphabet renommé.

### Ce que certifient les sondes sur les noms hors de H

Écrire X pour les 46 noms hors de H. La formule de preuve G consiste en F, les deux unités et les 759 paires acquises par le calcul sur F. Toutes sont des conséquences de F. Pour chacune des 92 unités signées et des 4 140 binaires signées sur deux noms distincts de X, le programme vérifie exactement l’un de ces deux cas.

| Taille | Conflit par propagation sur G sous la négation | Un modèle vérifié de F falsifie la clause |
|---|---:|---:|
| Unité | 2 | 90 |
| Binaire | 964 | 3 176 |

Les deux unités impliquées sont 4 et 7. Les contre-modèles sont choisis parmi 327 valuations relues sur toutes les clauses de F. Il suffit que chaque sonde sans conflit ait un contre-modèle. On peut ainsi vérifier la couverture sans supposer que la liste contient tous les modèles. Les 964 binaires sont détectables dès qu’elles sont sondées sur G. Certaines ne coexistent dans aucune clause de F et deviennent éligibles seulement dans un fichier augmenté.

Dans F augmenté de clauses impliquées, la saturation acquiert au moins toutes les anciennes unités et paires. En effet, les anciennes sondes restent éligibles, et tout conflit par propagation reste un conflit en présence de clauses supplémentaires. Si une binaire sur X est impliquée et figure dans une nouvelle clause, elle est désormais éligible. Le certificat garantit son acquisition au plus tard après que toutes les clauses de G sont disponibles.

### Pourquoi toutes les lignes de la vue rencontrent H un nombre pair de fois

Toute affectation de X qui se prolonge en modèle de F se prolonge avec H tout vrai comme avec H tout faux. Les deux valeurs constantes satisfont toutes les anciennes occurrences touchées. De plus, le programme présente une affectation de X qui, à elle seule, satisfait chaque clause de F. Tous les choix sur H lui conviennent. Il s’ensuit qu’aucune clause non tautologique ne portant que sur H n’est impliquée. Une binaire mixte impliquée, d’un littéral de X et d’un littéral de H, a nécessairement pour premier littéral une **unité impliquée**. Sinon une valuation admise de X qui falsifie ce littéral se prolongerait avec le signe opposé sur H. Comme les ajouts sont impliqués, ces faits valent aussi après ajout.

* Une clause normalisée contenant trois noms de H est exclue par la fibre où H est libre. Une clause extérieure ne touche pas H.
* Si la clause contient un seul nom de H, sa partie P sur X est déjà impliquée. En fixant H à la constante qui falsifie son littéral, on voit que tout modèle de F satisfait P. P est une unité ou une binaire. Elle est acquise quand la clause est présente. Le littéral de H seul ne peut être acquis. Toute paire acquise qui le contient inclut une unité extérieure impliquée, elle-même acquise. Les sous-clauses minimales retenues sont donc toutes extérieures.
* S’il y a deux noms de H, seule une ternaire avec un troisième nom extérieur est possible. Sa paire interne à H ne peut être impliquée. Une paire mixte acquise est éliminée par l’unité extérieure. Il reste soit l’unité extérieure, soit la ternaire entière. Dans les deux cas, la ligne rencontre H en zéro ou deux noms.

Cela vaut aussi pour les clauses originelles, elles-mêmes impliquées par F. Les tautologies et répétitions sont normalisées pour la découverte. Ainsi l’indicatrice de H appartient toujours au noyau.

### Pourquoi ces 25 noms constituent toujours une classe entière

Dans F, les deux couches des anciens noms 1 et 2 sont des ternaires (v, −h, h′). Elles subsistent **entières** dans la vue. Les littéraux 1 et 2 ne sont pas des unités impliquées, ce qui exclut les paires mixtes impliquées. La paire interne et les unités sur H sont exclues par la fibre libre. Les deux couches gardent donc toutes leurs équations dᵥ + dₕ + dₕ′ = 0. Chacune se partage en cinq cycles de longueur cinq. Sur un cycle, la somme des équations annule deux fois chaque coordonnée intérieure et impose dᵥ = 0. Les deux couches réunies relient les 25 noms. Leurs coordonnées sont donc identiques dans tout vecteur du noyau.

Le vecteur indicateur de H déjà construit vaut un sur ces 25 noms et zéro partout ailleurs. Il prouve que leur forme coordonnée est non nulle et qu’aucun nom extérieur ne peut être dans la même classe. H franchit ainsi le filtre de la classe et celui de son indicatrice, même si le reste du noyau change.

Dans les occurrences originales et ajoutées non tautologiques, les restrictions sur H comportent au plus deux noms. Dans une 3-CNF brute, une tautologie touchant H conserve une paire complémentaire ou se restreint à une unité lorsque la paire complémentaire est extérieure. Les 25 noms sont actifs dans les restrictions des anciennes couches. Dès lors, le vérificateur par 2-SAT est exact sur ce domaine. Il conserve les indices bruts, y compris les doublons.

**Portée locale.** La garantie de découverte porte sur le fichier entier. Un ajout impliqué par le seul fichier entier pourrait modifier un bloc auquel on décide de l’attribuer. Par exemple, ajouter l’unité 4 au bloc l’oblige à garder la garde vraie et réduit sa projection de 12 mots à 8. Pour conserver la parité locale historique, il suffit que les ajouts affectés au bloc soient impliqués par ce bloc, comme dans le catalogue des 75 ajouts. Sur le témoin adverse de 1 597 clauses, quatre noms nouveaux étendent l’alphabet, et la cinquième clause est impliquée par cette extension. Cette entrée sort de l’hypothèse des 71 noms.

**Corollaire pour des noms initialement libres.** On peut aussi introduire des noms frais si **chaque** nouvelle clause est déjà impliquée par F pour toute valuation de ces noms. Pour une nouvelle clause normalisée, falsifier ses littéraux frais indépendamment montre que sa partie ancienne est impliquée par F. Si elle touche à la fois H et un nom frais, cette partie ancienne a au plus deux littéraux. La fibre libre exclut une partie ancienne purement dans H. Il reste un littéral de H et un littéral extérieur x déjà forcé, donc acquis comme unité. Une paire formée du littéral de H et du littéral frais n’est pas impliquée puisque leurs valeurs sont libres sur la fibre. La clause ne contribue alors que l’unité x. Les clauses sans H, y compris celles qui contiennent des noms frais, laissent son indicatrice orthogonale. Les deux couches stables et les restrictions brutes donnent la même conclusion. Le gadget adverse exige des relations entre ses noms frais. Seule la cinquième clause est impliquée par la formule déjà étendue par les quatre premières.

Rejeu depuis la racine du projet.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.json
```
