# Critique indépendante de la démonstration CYC-0042

28 novembre 2026. Pièces soumises au contradicteur : [énoncé figé](../../01_PROBLEM/cycle-0042/spec.md) et [démonstration agrégée](../../05_PROOFS/DRAFTS/CYC-0042.md). L’examen a porté sur la projection principale, la borne inférieure, le cas frontière et la portée algébrique.

## 1. Le raccord du tore pourrait omettre une arête ou faire se recouvrir deux retours

**Vérification.** À la sortie de la colonne $i$, le mot des ports dirigés du retour intégral est
`v (ys)^{i-1} yv (xs)^{i-1} xv (xv)^{n-4}`. Le site de départ est $A(i,0,n-1)$. À l’étage pair $n-2$, $y$ augmente l’ordonnée. À l’étage impair $n-3$, $x$ diminue l’abscisse. Les $n-4$ descentes restantes sont en nombre pair, commencent en couche paire, finissent en couche impaire et aboutissent à $B(0,i,0)$. Elles alternent les abscisses 0 et 1. Pour deux indices distincts, les premiers tronçons ont des abscisses distinctes et les suivants des ordonnées distinctes. Les sites intérieurs appartiennent tous aux couches $1,\ldots,n-2$. La longueur de chaque retour est $4i+2n-7$ arêtes, soit $6m^2+3m$ arêtes pour leur réunion lorsque $n=2m+4$.

Le contrôle sur le générateur réel lit les arêtes et suit ce mot directement. Il vérifie aussi le trajet d’une ligne $j$ qui transfère à la colonne $i$, décrit par `(xs)^{i-1} xv (ys)^{j-1} y`. Voici les résultats en laissant chaque ligne choisir librement sa colonne puis en testant la variation du degré entrant à tous les sites des arêtes renversées.

| Ordre | Arêtes des retours | Sites des retours | Applications essayées | Applications admises |
|---:|---:|---:|---:|---:|
| 1 | 9 | 10 | 1 | 1 |
| 2 | 30 | 32 | 4 | 2 |
| 3 | 63 | 66 | 27 | 6 |
| 4 | 108 | 112 | 256 | 24 |
| 5 | 165 | 170 | 3 125 | 120 |

Dans chaque cas on retrouve précisément les permutations. Ce test cherche les collisions ou les pertes de flux au raccord. L’argument qui exclut un chemin supplémentaire vient des tables locales : en ligne, seule la réception par $x$ peut déclencher un départ ; en colonne, la sortie vaut la somme entière de deux arrivées dont la valeur simultanée 1 est interdite. La colonne ne peut pas créer spontanément un segment. Tous les retours portent leur paire forcée et le fond impose l’orientation de référence. Même si les trajets recollés forment plusieurs cycles de permutation, aucun n’admet un choix binaire supplémentaire, puisque chacun utilise un retour forcé.

## 2. Les poids signés ou identifiés pourraient annuler des monômes et contourner la borne inférieure

**Vérification.** L’argument « une puissance de deux d’orientations » serait insuffisant : des orientations peuvent acquérir un poids négatif ou le même monôme après projection. La preuve agrégée utilise la factorisation des composantes de parité. Dans $K[X_{11},\ldots,X_{mm}]$, après **toutes** les substitutions, chaque composante apporte une somme de zéro, un ou deux monômes à coefficients dans $K$. Les répétitions de variables peuvent former des puissances ; les signes peuvent supprimer un monôme, rendre un facteur constant, voire le rendre nul. Le permanent générique est non nul, ce qui exclut le facteur nul dans une projection censée le donner. Chaque unité de cet anneau est un scalaire non nul.

L’irréductibilité intervient ensuite sur le produit déjà spécialisé. Pour le degré en une ligne, le produit des composantes homogènes extrêmes de deux facteurs non nuls est non nul, par intégrité. Les degrés minimal et maximal du produit coïncidant et valant 1, chaque facteur est homogène pour cette ligne, avec partage des degrés 1 et 0. La même propriété pour les colonnes force toutes les lignes et toutes les colonnes dans le même facteur : chaque variable apparaît et sa ligne et sa colonne doivent donc appartenir au même facteur. L’autre facteur est constant. Ainsi une somme d’au plus deux monômes, multipliée par un scalaire, devrait donner les $m!$ monômes distincts du permanent. L’objection échoue pour $m\ge3$, en toute caractéristique et à toute période.

**Condition de réexamen.** La cible doit rester le permanent générique et chaque entrée locale reçoit une variable ou un scalaire. Si les variables **cibles** sont identifiées entre elles, la question obtenue change. Par exemple la matrice d’ordre 2 dont les quatre entrées valent $Y$ a pour permanent $2Y^2$, nul en caractéristique 2. Si des entrées locales pouvaient recevoir des polynômes arbitraires, un site forcé pourrait recevoir tout le permanent. Ces cas délimitent précisément l’énoncé établi.

## 3. Le cycle à deux états pourrait dégénérer en période 2

**Vérification.** En couche 0 et ordonnée 0, les quatre sites successifs sont $A(0),B(0),A(1),B(1)$, puis à nouveau $A(0)$. Les ports $s$ et $x$ y sont distincts, même modulo 2. Les autres ports restent dans la référence. Aux deux extrémités de chaque arête du cycle, les deux choix locaux doivent coïncider. Sur $2^4$ affectations locales, seules 0000 et 1111 satisfont les quatre arêtes. Les poids placés sur les deux premiers sites multiplient donc $X_{11}X_{22}$ dans un cas et $X_{12}X_{21}$ dans l’autre. Un seul état autorisé en tout site donnerait au plus une orientation, donc un seul monôme. Le seuil 2 pour $m=2$ est atteint et optimal.

## 4. Portée algébrique et verdict

L’obstruction à deux états est inconditionnelle dans le modèle de projection énoncé. Elle reste valide en caractéristique deux ; à l’inverse, le seul argument de dureté qui passe par le permanent en caractéristique zéro ne donne pas cette dureté en caractéristique deux. La représentation VNP utilise une somme de taille exponentielle indexée par un nombre polynomial de bits et un circuit sous la somme de taille et de degré polynomiaux. Le résultat de VNP-complétude annoncé sur les rationnels utilise le théorème de Valiant cité dans la démonstration. L’énoncé construit bien les six poids locaux par site du graphe Ih imposé ; aucune conclusion sur le modèle à seuls poids de liaison ni sur la décision de 3SAT ne s’en déduit.

**Verdict du contradicteur.** Aucune objection bloquante. La projection en période $2m+4$ respecte le plafond de trois états et donne le coefficient 1 sur le tore entier. Les minima 1, 2, 3 pour les trois régimes d’ordre résistent aux contre-exemples examinés.

## Programme de contrôle des retours et du cycle minimal

Extraire le bloc et l’exécuter depuis la racine avec la bibliothèque standard de Python et le générateur du projet.

```sh
awk '/^```python$/{f=1;next} /^```$/{f=0} f' laboratoire/07_EXPERIMENTS/CYC-0042/critique.md | python3 -B
```

```python
from collections import Counter
from itertools import product
from experiences.reseau_glace import reseau


def controle(m):
    n = 2 * m + 4
    coords, edges = reseau(n)
    ports = ('s', 'x', 'y', 'v')
    ids = {(s % 2, *p): s for s, p in enumerate(coords)}
    succ = {}
    for e, (a, b) in enumerate(edges):
        p = next((ports[q + 1] for q in range(3) if coords[a][q] != coords[b][q]), 's')
        u, v = (a, b) if p in ('s', 'v') else (b, a)
        assert (u, p) not in succ
        succ[u, p] = v, e

    def walk(u, word):
        sites, trace = [u], []
        for p in word:
            u, e = succ[u, p]
            sites.append(u)
            trace.append(e)
        return sites, trace

    forced_sites = set()
    forced_edges = set()
    for i in range(1, m + 1):
        word = 'v' + ('ys' * (i - 1)) + 'yv' + ('xs' * (i - 1)) + 'xv' + 'xv' * (n - 4)
        sites, trace = walk(ids[0, i, 0, n - 1], word)
        assert sites[-1] == ids[1, 0, i, 0]
        assert len(set(sites)) == len(sites) and forced_sites.isdisjoint(sites)
        assert all(coords[s][2] not in (0, n - 1) for s in sites[1:-1])
        forced_sites.update(sites)
        forced_edges.update(trace)

    paths = {}
    for j, i in product(range(1, m + 1), repeat=2):
        sites, trace = walk(ids[1, 0, j, 0], 'xs' * (i - 1) + 'xv' + 'ys' * (j - 1) + 'y')
        assert sites[-1] == ids[0, i, 0, n - 1]
        assert forced_sites.isdisjoint(sites[1:-1])
        paths[j, i] = trace

    accepted = []
    for f in product(range(1, m + 1), repeat=m):
        rev = forced_edges.copy()
        for j, i in enumerate(f, start=1):
            rev.update(paths[j, i])
        change = Counter()
        for e in rev:
            a, b = edges[e]
            u, v = (a, b) if e % 4 in (0, 3) else (b, a)
            change[u] += 1
            change[v] -= 1
        if all(v == 0 for v in change.values()):
            accepted.append(f)
    assert set(accepted) == {f for f in product(range(1, m + 1), repeat=m) if len(set(f)) == m}
    print(m, len(forced_edges), len(forced_sites), m ** m, len(accepted))


for m in range(1, 6):
    controle(m)


def cas_deux():
    coords, edges = reseau(2)
    trace = [e for e, (a, b) in enumerate(edges)
             if coords[a][1:] == (0, 0) and e % 4 in (0, 1)]
    sites = sorted({s for e in trace for s in edges[e]})
    assert len(trace) == len(sites) == 4
    totals = Counter()
    for bits in product((0, 1), repeat=4):
        choice = dict(zip(sites, bits))
        if all(choice[edges[e][0]] == choice[edges[e][1]] for e in trace):
            totals[tuple(bits[:2])] += 1
    assert totals == {(0, 0): 1, (1, 1): 1}
    print('m=2, n=2', sorted(totals.items()))


cas_deux()
```
