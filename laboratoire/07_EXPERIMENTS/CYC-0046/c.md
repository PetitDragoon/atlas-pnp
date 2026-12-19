# Consultation indépendante C · cycle 46

**Conclusion.** Sur le graphe entier de période quatre, le minimum vaut huit lectures avant fermeture. Pour exclure sept lectures, la seule réussite de la fermeture suffit. Un exemple à huit passe en outre les projections demandées. Les calculs utilisent les indices, les bits et les coordonnées du générateur du dépôt.

## 1. Obtenir une petite coupe à partir des lectures initiales

Considérons le flot qui affecte à chaque liaison une de ses extrémités comme queue, avec capacité deux par site. Une liaison prescrite dispose uniquement de sa queue prescrite. Il faut affecter les 256 liaisons. Si une affectation manque, le théorème de Hall avec capacités fournit un ensemble de sites S pour lequel plus de 2|S| liaisons ont toutes leurs queues permises dans S. Ces liaisons sont exactement les liaisons intérieures et les liaisons du bord prescrites sortantes. Si b est la taille du bord et O le nombre de sorties prescrites sur ce bord, la 4-régularité donne

    e(S) = 2|S| - b/2,       O > b/2.

En particulier b est pair et, pour au plus sept lectures initiales, b ≤ 12. Sur la rive complémentaire, les mêmes lectures sont entrantes.

## 2. Toutes les coupes de bord au plus douze ont une rive d’au plus six sites

Séparons les quatre types j du générateur en deux paires. Les types 0 et 1 forment seize cycles de longueur huit, les lignes R(y,k) à y et k fixés. Les types 2 et 3 forment seize autres cycles T(x,t), à x fixé. Sur un site A, t = y + (k mod 2) modulo quatre. Sur un site B, t = y + 1 − (k mod 2) modulo quatre. Les formules du générateur préservent t sur les types 2 et 3. En suivant successivement ces deux types d’un site A à un autre site A, k avance d’une unité, donc la fibre est bien un cycle de longueur huit. Les 32 cycles partitionnent les liaisons. Chaque site appartient à un cycle de chacune des deux familles.

R(y,k) et T(x,t) se rencontrent en exactement un site si t vaut y ou y+1, et en aucun sinon. Le graphe d’intersection des cycles est donc un cycle de huit classes alternantes de taille quatre, avec toutes les adjacences entre classes consécutives. Les quatre classes R sont indexées par y et les quatre classes T par t.

Un cycle portant les deux couleurs de la coupe contient au moins deux liaisons du bord. Il y a donc au plus six cycles bicolores. Après suppression de leurs sommets dans le graphe d’intersection, on peut avoir vidé au plus une classe entière. Les classes non vides occupent un chemin ou un cycle connexe et toutes les adjacences intermédiaires sont complètes. Ainsi tous les cycles monochromes ont la même couleur. Chaque site de l’autre couleur se trouve à l’intersection d’un cycle bicolore de chaque famille. Si leurs nombres sont a et c, cette rive compte au plus ac ≤ 9 sites car a+c ≤ 6.

Pour affiner cette borne, deux sites A distincts ont au plus un voisin B commun. Dans la même couche, les trois déplacements horizontaux (0,0), (d,0), (0,d) ont six différences ordonnées distinctes non nulles modulo quatre, et les voisins verticaux sont distincts. Dans deux couches successives, une seule couche de voisins peut être commune, avec un unique voisin vertical pour un des deux sites. Deux couches opposées n’ont aucune couche de voisins commune. Le graphe biparti simple est donc de maille au moins six.

Pour un ensemble de s sites, notons p ≤ q les tailles des deux parts et m le nombre de liaisons induites. En comptant les paires de voisins dans la petite part, on obtient

    somme sur les q sommets de binom(degré, 2) ≤ binom(p, 2).

En particulier m ≤ q + binom(p, 2) puisque d ≤ 1 + binom(d, 2). Pour p ≤ 3 on obtient m ≤ s. Pour s = 7, la condition b ≤ 12 exigerait m ≥ 8, ce qui est impossible. Pour s = 8, elle exigerait m ≥ 10. Il resterait p = q = 4, mais dix liaisons donnent une somme de paires d’au moins 8 (degrés équilibrés 2, 2, 3, 3), supérieure à binom(4,2) = 6. Pour s = 9, il faudrait m ≥ 12. Si p = 4 et q = 5, la borne donne m ≤ 11 et p ≤ 3 est déjà exclu. La rive considérée compte donc au plus six sites. Toute sous-partie de cette rive induit au plus autant de liaisons que de sites. En effet, une composante qui contient un cycle utilise déjà six sites, et une corde sur un cycle de longueur six donnerait un cycle de longueur inférieure.

## 3. Une telle rive détecte l’obstruction, même après des cascades

Soit S la petite rive. Utilisons les sorties si ce sont les sorties prescrites qui dépassent b/2, et les entrées sinon. Les deux règles de fermeture sont échangées par renversement de toutes les flèches. Écrivons la preuve pour les sorties.

Au point fixe d’une fermeture réussie, chaque site incident à une liaison inconnue a au plus une sortie connue. Une deuxième sortie aurait fixé toutes les liaisons incidentes. La capacité sortante résiduelle c(v) = 2 − nombre de sorties connues en v est donc au moins un sur tout site incident à une liaison intérieure inconnue, et au moins zéro partout. Si U est l’ensemble de ces sites et H le nombre de liaisons intérieures inconnues, la propriété de la petite rive donne H ≤ |U| ≤ somme des c(v) sur S.

Or soit O' le nombre de sorties connues sur le bord à ce même point fixe. En comptant les queues déjà fixées dans S,

    somme des c(v) = 2|S| − (e(S) − H) − O' = H + b/2 − O'.

Puisque O' ≥ O > b/2, cette somme est strictement inférieure à H, contradiction. Cette preuve autorise un nombre quelconque de déductions et utilise uniquement la taille du bord obtenue à partir de la prescription initiale.

La preuve n’emploie aucun quotient du graphe par translation ou permutation d’axes. Le choix de la rive et l’échange entrées/sorties se justifient par l’identité entre sorties d’une rive et entrées de l’autre et par la symétrie exacte de la règle locale.

## 4. Certificat à huit lectures

Les trois chemins (0,1,32,33), (0,7,38,33), (0,25,56,33) ont ensemble huit sites S et neuf liaisons intérieures. Le bord comprend les quatorze indices

    3, 5, 12, 18, 30, 48, 53, 65, 66, 76, 78, 112, 113, 131.

La prescription ci-dessous fixe huit sorties de S. Les seize extrémités de ces liaisons sont distinctes. La fermeture du dépôt a rendu exactement cette prescription.

    {3: 1, 5: 0, 12: 0, 48: 0, 65: 1, 76: 1, 112: 1, 131: 0}

Le maximum de sorties sur ce bord est sept. Pour les contrôles de projection, les paires ci-dessous donnent les entrées et sorties déjà prescrites. Chaque tranche axiale a 32 liaisons de bord.

| Rive | tranche 0 | tranche 1 | tranche 2 | tranche 3 |
|---|---|---|---|---|
| x | (0,2) | (2,0) | (0,0) | (0,0) |
| y | (0,0) | (0,0) | (0,0) | (0,0) |
| k | (0,1) | (0,1) | (1,0) | (1,0) |

Pour h = 0, le bord compte 64 liaisons et la paire vaut (0,4). Sur chaque coupe les deux comptes restent en deçà de la moitié du bord. Le contrôle de flot a donné 255 unités sur 256. Depuis la source du réseau résiduel, les sites atteints sont précisément 0, 1, 7, 25, 32, 33, 38 et 56.

Le calcul de flot peut être reproduit depuis la racine du dépôt avec le code Python suivant. Chaque augmentation ajoute une unité du fait de l’arc source–liaison.

```python
from collections import deque
from experiences.reseau_glace import reseau

coord, edges = reseau(4)
reads = {3: 1, 5: 0, 12: 0, 48: 0, 65: 1, 76: 1, 112: 1, 131: 0}
source = len(edges) + len(coord)
sink = source + 1
residual = [{} for _ in range(sink + 1)]

def arc(u, v, capacity):
    residual[u][v] = capacity
    residual[v][u] = 0

for i, ends in enumerate(edges):
    arc(source, i, 1)
    tails = (ends[1 - reads[i]],) if i in reads else ends
    for v in tails:
        arc(i, len(edges) + v, 1)
for v in range(len(coord)):
    arc(len(edges) + v, sink, 2)

flow = 0
while True:
    parent = {source: None}
    queue = deque([source])
    while queue and sink not in parent:
        u = queue.popleft()
        for v, capacity in residual[u].items():
            if capacity and v not in parent:
                parent[v] = u
                queue.append(v)
    if sink not in parent:
        break
    v = sink
    while v != source:
        u = parent[v]
        residual[u][v] -= 1
        residual[v][u] += 1
        v = u
    flow += 1

assert flow == 255
assert {i - len(edges) for i in parent if len(edges) <= i < source} == {
    0, 1, 7, 25, 32, 33, 38, 56,
}
```

Les calculs ne reposent que sur l’énoncé, le générateur et la règle de fermeture. La construction du témoin cherche trois chemins de longueur trois à intérieurs disjoints, puis une sortie du bord par site de leur réunion, avec des extrémités extérieures distinctes.
