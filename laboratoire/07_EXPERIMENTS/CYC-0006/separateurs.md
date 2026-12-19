# CYC-0006 · Construire un ordre d’élimination à partir du graphe

Pour un graphe simple non orienté et un entier `k ≥ 0`, `ordre_secours(graphe, k)` renvoie une permutation de ses sommets de largeur au plus `5(k+1)-1`, ou `None`. Si la largeur arborescente est au plus `k`, la fonction renvoie toujours une permutation. Elle peut également en trouver une lorsque la largeur arborescente dépasse `k`. Le graphe d’entrée est un dictionnaire d’adjacence symétrique qui représente aussi les sommets isolés. Les égalités sont départagées par le rang des clés du dictionnaire. Renommer les sommets ou changer ce rang peut changer l’ordre obtenu. La borne vaut pour tous ces choix. [Implémentation Python](separateurs.py)

## Trouver une coupe

Écrivons `s=k+1`. Un appel manipule le sous-graphe induit sur un ensemble `U` avec un bord `B` de moins de `4s` sommets. La racine a un bord vide. Lorsque `|U| ≤ 4s`, un seul sac contient `U`. Sinon, on complète `B` par les premiers sommets de `U ∖ B` jusqu’à former `W` de taille `M=4s`. On cherche une coupe `X` de taille au plus `s` telle que chaque composante de `G[U]-X` contienne au plus `L=⌊2M/3⌋` marques de `W`.

**Existence.** Une décomposition de largeur au plus `k` du graphe entier se restreint à `U` en intersectant chaque sac avec `U`. Affectons chacune des `M` marques à un sac qui la contient. L’arbre des sacs pondérés possède un centroïde. En effet, tant qu’une branche porte strictement plus de la moitié du poids total, on se déplace dans cette branche. On ne peut reprendre l’arête en sens inverse et l’arbre est fini. Le sac d’arrivée `X₀` contient au plus `s` sommets. Les sacs d’un sommet hors de `X₀` se trouvent dans une seule branche et deux sommets adjacents ont un sac en commun. Toute composante hors de `X₀` a donc au plus `M/2` marques.

**Deux côtés suffisent.** Les marques restantes sont au nombre d’au moins `M-s=3s`. Si une composante en a entre `M/3` et `M/2`, on l’isole d’un côté. Sinon, on additionne les composantes successives de poids inférieur à `M/3` jusqu’à atteindre `M/3`. Dans les deux cas ce côté porte entre `M/3` et `2M/3` marques, et le complément en porte au plus `2M/3`. L’intégralité donne la borne `L` sur chacun des deux côtés.

**Recherche effective.** On énumère les répartitions des marques en deux côtés `A,D` de taille au plus `L` et un ensemble `Z` de taille au plus `s` à retirer. Le premier sommet hors de `Z` fixe l’orientation des deux côtés. Une arête directe entre les côtés exclut la répartition. Dans `G[U]-Z`, chaque sommet a une entrée et une sortie reliées par un arc de capacité 1, portée à `b+1` pour les terminaux `A ∪ D`, avec `b=s-|Z|`. Chaque arête non orientée donne deux arcs entre sorties et entrées de capacité `b+1`. Une source alimente `A` et un puits reçoit `D`, avec la même capacité. On augmente le flot entier sur des chemins résiduels jusqu’à atteindre `b+1` ou à épuiser ces chemins. Dans le second cas, les entrées accessibles dont la sortie est inaccessible donnent une coupe `Y` de capacité égale au flot. Comme ce flot est au plus `b`, tous ses arcs de coupe appartiennent à des sommets supprimables. On renvoie `X=Z ∪ Y`. Toute composante hors de `X` ne rencontre qu’un seul côté, d’où la borne `L`. La partition construite avec `Z=X₀ ∩ W` admet une coupe de taille au plus `b`, ce qui prouve la complétude de la recherche.

Deux raccourcis sont vérifiables directement. Une couche de parcours en largeur de taille au plus `s` convient lorsque les couches précédentes et suivantes ont chacune au plus `L` marques. Les arêtes relient deux niveaux identiques ou consécutifs dans chaque composante. Les parcours de composantes disjointes sont simplement concaténés. À l’entrée du grand graphe, on enlève aussi successivement les sommets de degré au plus `k`. S’il reste un sous-graphe de degré minimum `>k`, on peut renvoyer `None`. En effet, toute décomposition de largeur `k` d’un sous-graphe non vide donne un sommet de degré au plus `k`. Pour le voir, élaguer les sacs feuilles inclus dans leur parent, puis prendre un sommet privé d’un sac feuille restant. Ce sac contient tous ses voisins. Si l’arbre se réduit à un sac, tout sommet convient.

## Former les sacs et garantir le progrès

Le sac local `P=W ∪ X` contient au plus `5s` sommets. Pour chaque composante non vide `C` de `G[U]-P`, son fils porte `U_C=C ∪ B_C`, avec `B_C=N_{G[U]}(C) ∩ P`. Tous les voisins de `C` dans `W ∖ X` se trouvent dans la même composante de `G[U]-X`. Par conséquent,

`|B_C| ≤ L + |X| ≤ floor(8s/3) + s ≤ 4s − 1.`

Chaque fils commence donc avec un bord assez petit. Comme `W` contient au moins un sommet de `U ∖ B`, chaque appel interne retire au moins un sommet intérieur des sous-problèmes suivants. Les intérieurs des fils sont disjoints. Chaque feuille non vide consomme également un sommet intérieur. Il y a au plus `n` appels lorsque `n>0`. Le graphe vide donne la permutation vide.

Relions la racine de chaque décomposition fille au sac `P`. Les arêtes entre `C` et `P` ont leurs deux extrémités dans `U_C`, et la racine fille contient `B_C`. Tout sommet commun à plusieurs fils est dans le sac parent et dans la racine de chacun des fils concernés. Ces observations donnent par induction la couverture des arêtes et la connexité des sacs de chaque sommet.

La pile Python traite les sacs en préordre et consigne les sommets de `P ∖ B` à chaque visite. Elle renverse ensuite la liste. Chaque sommet apparaît une fois et les intérieurs de tous les fils sont éliminés avant les sommets nouveaux du parent. Les arêtes de remplissage qu’une élimination intérieure laisse vers le reste ont leurs deux extrémités dans le bord du fils, contenu dans `P`. Au moment d’éliminer un sommet nouveau de `P`, tous ses voisins encore présents sont dans `P`. Sa largeur est donc au plus `5s-1`. La pile explicite évite une limite de profondeur de récursion en Python.

## Coût et vérification du certificat

Pour `n` sommets et `m` arêtes, un appel essaie au plus `3^(4s)` répartitions et effectue au plus `s+1` augmentations par réseau. Le réseau a `O(n+m+1)` sommets et arcs. Les tris et les sélections de minima du code sont polynomiaux. Une enveloppe volontairement large pour tout le calcul est `O(3^(4s)(s+1)(n+m+1)^3)` opérations sur indices et capacités. Au plus `n` sous-problèmes sont en pile et un seul réseau est actif. Lorsque `k` est en `O(log N)`, pour une formule codée sur `N` bits, le temps, le nombre de bits des entiers manipulés et la mémoire sont polynomiaux en `N`. Cette borne asymptotique peut avoir un exposant élevé.

Le certificat positif est l’ordre lui-même. Vérifier qu’il s’agit d’une permutation, puis rendre mutuellement adjacents tous les voisins encore présents de chaque sommet avant sa suppression. Le maximum des degrés ainsi mesurés est la largeur certifiée. Pour le refus, on peut rejouer la fonction sur le même graphe ordonné avec le même `k`, en temps polynomial dans le régime logarithmique. Un sous-graphe explicite de degré minimum `>k`, lorsqu’il motive le refus, fournit une vérification encore plus courte.

Cette construction reprend le principe du séparateur de marques et de l’énumération des trois classes dans *Graph Minors*, avec `4s` marques et des fils créés après retrait de tout le sac. Les constantes et le coût ci-dessus correspondent à cette implémentation. [Robertson et Seymour, Graph Minors II](https://www.sciencedirect.com/science/article/pii/0196677486900234) · [Graph Minors XIII](https://www.sciencedirect.com/science/article/pii/S0095895685710064) · [Bodlaender et al., § 2.1](https://research-portal.uu.nl/files/20863775/ALGORITHM.pdf)

## Essais reproductibles

Depuis le dossier de cette fiche, exécuter `python3 -B -m doctest -v separateurs.md`. Le contrôle de largeur ci-dessous construit les arêtes de remplissage indépendamment du constructeur.

    >>> from itertools import combinations
    >>> from separateurs import ordre_secours, _coupe_entre, _coupe_par_couches, _separateur
    >>> def graphe(n, aretes):
    ...     adj = {v: set() for v in range(n)}
    ...     for u, v in aretes:
    ...         adj[u].add(v)
    ...         adj[v].add(u)
    ...     return adj
    >>> def largeur(g, ordre):
    ...     assert ordre is not None and len(ordre) == len(g) and set(ordre) == set(g)
    ...     adj = {v: set(voisins) for v, voisins in g.items()}
    ...     maximum = 0
    ...     for v in ordre:
    ...         voisins = adj.pop(v)
    ...         maximum = max(maximum, len(voisins))
    ...         for u in voisins:
    ...             adj[u].remove(v)
    ...         for a, b in combinations(voisins, 2):
    ...             adj[a].add(b)
    ...             adj[b].add(a)
    ...     return maximum
    >>> ordre_secours({}, 0), ordre_secours({"isolé": []}, 10**50)
    ([], ['isolé'])

Le graphe biparti complet `K₁₄,₂` place ses douze premières marques sur la grande rive. Le raccourci par couche échoue. La coupe exige les deux sommets non marqués de la petite rive. L’ordre calculé atteint une largeur de 13, pour une borne de 14.

    >>> biparti = graphe(16, ((u, v) for u in range(14) for v in (14, 15)))
    >>> adj = list(biparti.values())
    >>> domaine, marques = set(biparti), set(range(12))
    >>> _coupe_par_couches(adj, domaine, marques, 3) is None
    True
    >>> sorted(_separateur(adj, domaine, marques, 3))
    [14, 15]
    >>> largeur(biparti, ordre_secours(biparti, 2))
    13

Un chemin triangulé par toutes les arêtes de distance deux passe avec largeur 2. Sur la clique à dix sommets, le cœur atteste le refus pour `k=1`. Sur la clique à cinq sommets, on exerce directement la recherche exhaustive avec quatre marques et un budget de coupe 1. Les trois marques au moins qui restent sont toujours connectées et dépassent `L=2`.

    >>> triangule = graphe(20, ((v-d, v) for v in range(20) for d in (1, 2) if v >= d))
    >>> largeur(triangule, ordre_secours(triangule, 2))
    2
    >>> clique = graphe(10, combinations(range(10), 2))
    >>> ordre_secours(clique, 1) is None
    True
    >>> cinq = graphe(5, combinations(range(5), 2))
    >>> _separateur(list(cinq.values()), set(cinq), set(range(4)), 1) is None
    True

Enfin, on compare la min-coupe à toutes les suppressions admissibles sur les 1 024 graphes simples étiquetés à cinq sommets, pour dix paires de terminaux et trois budgets. Le contrôle de connectivité vérifie également chaque coupe renvoyée.

    >>> def separe(g, a, b, retires):
    ...     vus = {a}
    ...     a_traiter = [a]
    ...     while a_traiter:
    ...         nouveaux = g[a_traiter.pop()] - vus - retires
    ...         vus.update(nouveaux)
    ...         a_traiter.extend(nouveaux)
    ...     return b not in vus
    >>> paires = list(combinations(range(5), 2))
    >>> controles = 0
    >>> for masque in range(1 << len(paires)):
    ...     g = graphe(5, (e for i, e in enumerate(paires) if masque & (1 << i)))
    ...     for a, b in paires:
    ...         candidats = set(g) - {a, b}
    ...         for budget in range(3):
    ...             coupe = _coupe_entre(list(g.values()), set(g), {a}, {b}, budget)
    ...             possible = any(separe(g, a, b, set(x)) for q in range(budget + 1)
    ...                            for x in combinations(candidats, q))
    ...             assert (coupe is not None) == possible
    ...             if possible:
    ...                 assert coupe <= candidats and len(coupe) <= budget
    ...                 assert separe(g, a, b, coupe)
    ...             controles += 1
    >>> controles
    30720
