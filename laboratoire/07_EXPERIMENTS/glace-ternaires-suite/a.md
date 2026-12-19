# A — Routage, compression et obstruction par dimension affine

## Résultat

Pour toute projection rationnelle signée réalisant le permanent générique d'ordre m≥2, le nombre t de sites à trois états satisfait t≥(m−1)²−1=m(m−2). Une suite t=o(m²) est donc impossible. La construction C intacte a 2m(m−1) sites ternaires au sens syntaxique. Un élagage de 2m états inatteignables, pour m≥2, donne un montage de même période avec exactement 2m(m−2) sites ternaires. L'encadrement détermine la croissance quadratique et laisse ouverte la constante optimale.

## Preuve de l'obstruction découverte en essayant de marquer les routages

Pour chaque site u de support de taille k_u=2 ou 3, placer ses états aux sommets du simplexe standard de dimension k_u−1. Chaque port porte une fonction affine de cette coordonnée, donnée par sa valeur 0 ou 1 aux sommets. Le bit se réfère à un sens fixé par arête, choisi identiquement aux deux extrémités. Le vecteur des exposants de toutes les variables des poids d'une affectation est la somme d'applications affines locales : l'état de poids scalaire apporte le vecteur nul, celui de poids Xij apporte le vecteur unité eij. Cette propriété utilise strictement la projection autorisée.

Former le graphe sur ces sites en reliant deux sites lorsque les deux fonctions de port d'une arête sont non constantes sur leurs listes d'états. Une concordance entre deux constantes est satisfaite, sinon le polynôme serait nul. Une concordance variable-constante restreint un seul site. Les sites singletons apportent leur monôme. Les autres contraintes sont internes aux composantes. Par distributivité, le polynôme global est le monôme des singletons multiplié par le produit des polynômes de composantes, chacune sommant librement toutes ses affectations admissibles avec leurs poids signés. Cette décomposition reste exacte s'il y a des variables répétées, des orientations multiples ou des annulations dans un facteur.

Le permanent d'ordre m≥2 est irréductible sur Q. En effet dans un produit de deux polynômes, les degrés minimal et maximal par ligne s'additionnent, ce qui impose aux facteurs l'homogénéité dans chaque ligne du permanent et attribue cette ligne à un unique facteur. De même pour les colonnes. Chaque variable intervient et oblige sa ligne et sa colonne à être attribuées au même facteur. Par conséquent le permanent, à un scalaire près, est porté par une seule composante K : il n'est pas monomial et les autres facteurs sont des constantes non nulles. Il est sans importance que leur constance résulte d'annulations.

Prenons un arbre couvrant de K. Si N est son nombre de sites, les égalités de concordance associées aux N−1 arêtes de l'arbre ont des parties linéaires indépendantes sur le produit des enveloppes affines des simplexes. En effet, dans toute relation linéaire entre ces parties, les coordonnées d'une feuille ne se rencontrent que sur son arête parente. Comme le bit de port y est non constant, le coefficient de cette arête est nul. Élaguer la feuille et poursuivre. La dimension affine du lieu admissible de K est donc au plus
  ∑_{u∈K}(k_u−1)−(N−1)=t_K+1.
Cette estimation demeure valable si les restrictions unaires bloquent certains états ou si des arêtes hors arbre imposent d'autres égalités. Elle vaut aussi pour N=1.

Les exposants des monômes de la composante sont l'image affine d'un sous-ensemble de ce lieu. Une annulation supprime des points dans cette image. Le support du permanent, porté par K à un scalaire près, a donc dimension affine au plus t_K+1. Sa dimension est (m−1)². Les sommes imposées dans chaque ligne et colonne donnent la borne supérieure. Pour chaque i,j<m, prendre deux permutations qui s'accordent sur les m−2 lignes restantes et échangent les appariements sur {i,m} vers {j,m}. Leur différence, restreinte au carré des indices <m, est le vecteur unité eij, au signe près. Cela fournit (m−1)² directions indépendantes et conclut sans aucune hypothèse de signe ou d'unicité.

## Compression vérifiable de C

Pour m≥2, le site A(1,j,0) reçoit obligatoirement 1 sur x depuis B(0,j,0). Son état vide ne concorde pas. Supprimer cet état des m premières cases de ligne. Le site B(i,1,n−1) envoie obligatoirement 1 sur y vers A(i,0,n−1), forcé à yv. Supprimer également son état vide pour les m colonnes. Les sites des deux listes sont distincts, initialement tous ternaires, et les retours comme les autres listes restent ceux de C. Les suppressions conservent individuellement toutes les configurations de poids non nul, donc tous les coefficients de C, égaux à 1 pour les permutations et 0 pour les autres monômes. Dans chaque étage il reste m(m−2) sites ternaires. Pour m=1 la construction intacte en a zéro. Pour m=2, l'élagage réalise déjà le permanent avec zéro site ternaire.

La situation des sites conservés peut être vérifiée avec une permutation arbitraire. Pour A(i,j,0) en 1<i<m, les trois états correspondent à σ(j)<i, σ(j)=i, σ(j)>i. Pour B(i,j,n−1) en 1<j<m, ils correspondent aux trois positions relatives entre σ⁻¹(i) et j. Chacun est atteint par au moins une permutation. La simple suppression d'états globalement inatteignables n'abaisse donc plus le compte.

## Réseau de permutations et coefficients

Dans le réseau à quatre fils dont les paires commutables sont successivement (01),(23),(02),(13),(01),(23), les 64 réglages engendrent les 24 permutations. Même en supposant un marquage idéal qui inscrirait ∏ᵢXiσ(i), huit coefficients vaudraient 4, seize vaudraient 2. L'identité a quatre antécédents, l'échange (12) seulement deux. Aucune normalisation scalaire globale ne suffit. Cette observation vise le comptage unitaire de ce réseau précis ; l'obstruction de dimension porte indépendamment sur tout choix de constantes rationnelles et tout marquage permis sur le tore.

Contrôle reproductible du calcul de multiplicité :

```python
from collections import Counter
from itertools import product

switches = [(0, 1), (2, 3), (0, 2), (1, 3), (0, 1), (2, 3)]
counts = Counter()
for bits in product((0, 1), repeat=6):
    wires = list(range(4))
    for active, (i, j) in zip(bits, switches):
        if active:
            wires[i], wires[j] = wires[j], wires[i]
    counts[tuple(wires)] += 1
assert Counter(counts.values()) == {2: 16, 4: 8}
assert counts[(0, 1, 2, 3)] == 4 and counts[(0, 2, 1, 3)] == 2
```
