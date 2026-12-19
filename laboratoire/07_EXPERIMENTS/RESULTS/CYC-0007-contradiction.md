# CYC-0007 · Contrôles adverses et contrôle du simplexe

## Calcul indépendant du nombre de blocs sur neuf sommets

Depuis la racine, lancer `python3 -B laboratoire/07_EXPERIMENTS/simplexe_gap_mcsp.py`. Pour n=3 et a=b=2, le calcul donne M=152, κ=2, B₅=0 et B₇=1. Il vérifie les 511 sous-ensembles non vides du simplexe de neuf sommets. Parmi eux, 129 ont leur enveloppe incluse dans E₂. Pour chaque sous-ensemble de r sommets, le programme vérifie directement la cardinalité 2^(r−1) de l’enveloppe. [Programme](../simplexe_gap_mcsp.py)

Le calcul de E₂ autorise toutes les tables de taille zéro ou un, puis toutes les portes binaires sur les sources et le fil issu d’une première porte. Aucune table réalisable avec deux portes n’échappe à cette énumération, puisque l’unique sortie intermédiaire est une table de E₁. Le tableau des minima parcourt les ensembles dans l’ordre de leur masque. Pour choisir un bloc, il parcourt tous les sous-masques admissibles et prend un plus le minimum déjà connu sur le complément. Cette vérification finie illustre le corollaire sur le simplexe. L’argument asymptotique utilise la preuve de dimension et la construction des indicatrices d’adresse.

## Confondre le coût d’une fibre et le nombre de positions variables

Sur n=2, a=b=0, le séparateur à deux produits coupe les quatre ancres en deux droites acceptées. On a q=2, v=1, κ=2, N=4 et M=4. En substituant v à q dans la borne de volume, on obtiendrait 8 ≤ 4. Le relevé des fils montre pourquoi la substitution échoue. Un fil constant sur les ancres peut varier sur d’autres tables et son équation peut couper une fibre dans l’espace ambiant. [Données de rejeu](CYC-0007-fibres.json) · [Script](../fibres_gap_mcsp.py)

## Circuit à trois produits du contradicteur

Le contradicteur a soumis un séparateur dont un produit alimente deux consommateurs. Une entrée choisie au second produit contient ce premier produit. Pour contrôler que la simulation affine reste exacte quand le code varie, le rejeu compare sur les seize tables les fibres réelles et les ensembles décrits par les équations substituées. Les coefficients c,u,w,d de la table désignent la constante, les deux coefficients linéaires et le coefficient quadratique. Le code est composé des signaux u, c⊕p et 1⊕d.

```sh
python3 -B - <<'PY'
from itertools import product

def coefficients(t):
    a, b, c, d = ((t >> i) & 1 for i in range(4))
    return a, a ^ c, a ^ b, a ^ b ^ c ^ d

def circuit(t):
    c, u, w, d = coefficients(t)
    p = u & w
    r = (c ^ p) & (u ^ w)
    sortie = (1 ^ d) & (1 ^ p ^ r)
    return (u, c ^ p, 1 ^ d), (p, r, sortie)

def satisfait(t, code):
    c, u, w, d = coefficients(t)
    i, j, k = code
    return ((u, c ^ (i & w), 1 ^ d) == code
            and k & (1 ^ (i & w) ^ (j & (u ^ w))) == 1)

oui = {0, 10, 12, 15}
assert {t for t in range(16) if circuit(t)[1][-1]} == oui
assert {circuit(t)[1] for t in oui} == {(0, 0, 1)}
fibres = {}
for code in product(range(2), repeat=3):
    directs = {t for t in oui if circuit(t)[0] == code}
    assert directs == {t for t in range(16) if satisfait(t, code)}
    if directs:
        fibres[''.join(map(str, code))] = sorted(directs)
assert fibres == {'001': [0, 10], '011': [15], '101': [12]}
print(fibres)

# Le produit redondant p'=p·p laisse le premier p alimenter le calcul de r.
for t in range(16):
    p, r, ref = circuit(t)[1]
    _, _, _, d = coefficients(t)
    assert ((1 ^ d) & (1 ^ (p & p) ^ r)) == ref

# À n=1, les sorties intérieures sans porte sont 0, 1 et la projection.
oui1 = {(0, 0), (1, 1), (0, 1)}
acceptees1 = {(a, b) for a, b in product(range(2), repeat=2) if 1 ^ (a & (1 ^ b))}
assert acceptees1 == oui1
assert {a for a, b in oui1} == {1 ^ b for a, b in oui1} == {0, 1}

# Les deux triplets de la critique engendrent des plans qui contiennent zéro.
from functools import reduce
from operator import xor
premier, second = {1, 2, 3}, {4, 8, 12}
assert premier.isdisjoint(second)
assert reduce(xor, premier) == reduce(xor, second) == 0
PY
```

Le rejeu retrouve trois fibres occupées pour κ=2. Les deux premiers produits ont leurs deux entrées variables sur les quatre ancres, tandis que leurs sorties y sont nulles. La sortie du troisième produit y vaut toujours un. Une prétendue borne κ ≤ 2ʷ où w compterait les portes non affines **à sortie variable** donnerait 2 ≤ 1. L’exemple distingue la variation des deux entrées, effectivement démontrée, de la variation de la sortie. [Critique](../../05_PROOFS/CRITICISM/CYC-0007.md)

La variante à quatre produits conserve la sortie et le nouveau produit a deux entrées identiques, constamment nulles sur Y. À n=1 et a=b=0, le séparateur à un produit atteint q=v=1. Les trois ancres engendrent les quatre points du plan, et deux blocs suffisent. Le minorant de volume passe ainsi de 0 à 1. Le coût n−1 d’une indicatrice d’adresse utilisé dans le corollaire asymptotique s’applique à partir de n=2.
