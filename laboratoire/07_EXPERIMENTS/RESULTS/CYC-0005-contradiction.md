# CYC-0005 · Rejeu des deux témoins du contradicteur

Ce contrôle supplémentaire porte sur les témoins du rapport de phase 7. Il énumère les valeurs du séparateur en évaluant sa formule sur les bits de la table. À n=2 et a=b=0, le nombre minimal de portes non affines d’un séparateur est exactement deux. Le témoin en utilise deux. Aucune complétion alternative n’est possible, puisque la promesse couvre les seize tables. Les quatre points acceptés ne contiennent aucun plan affine et chaque ancre appartient à une droite acceptée. La codimension minimale vaut donc trois et le lemme impose au moins deux portes. La borne qui utilise uniquement la cardinalité M(2,0)=4 donne un. [Critique gelée](../../05_PROOFS/CRITICISM/CYC-0005.md)

```sh
python3 -B - <<'PY'
from itertools import combinations

def coefficients(t):
    f00, f01, f10, f11 = [(t >> i) & 1 for i in range(4)]
    return f00, f00 ^ f10, f00 ^ f01, f00 ^ f01 ^ f10 ^ f11

def separateur(t):
    d, p, q, h = coefficients(t)
    return (1 ^ h) & (1 ^ d ^ ((d ^ p) & (d ^ q)))

oui = {0, 15, 12, 10}
acceptes = {t for t in range(16) if separateur(t)}
assert acceptes == oui
plans = {tuple(sorted((u, v, w, u ^ v ^ w)))
         for u, v, w in combinations(acceptes, 3) if (u ^ v ^ w) in acceptes}
assert not plans
droite = {t for t in range(16) if coefficients(t)[0] == 0
          and coefficients(t)[1] == 0 and coefficients(t)[3] == 0}
assert droite == {0, 10} and droite <= acceptes
print("Tables acceptées, plans, droite à l’origine :", sorted(acceptes), len(plans), sorted(droite))

# Deux bits extérieurs. D=1, q=0. Le certificat proposé impose t=00.
def constant_un(_):
    return 1

ancre = 0
solutions = {t for t in range(4) if (t & 1) == 0 and (t >> 1) == 0}
ancrage_ok = ancre in solutions
sortie_ok = all(constant_un(t) == 1 for t in solutions)
codim = 2 - (len(solutions).bit_length() - 1)
assert (ancrage_ok, sortie_ok, codim, codim <= 1) == (True, True, 2, False)
print("Ancrage, sortie, codimension, rang autorisé :", ancrage_ok, sortie_ok, codim, codim <= 1)
PY
```

Le premier résultat donne les masques 0, 10, 12, 15, zéro plan et la droite {0,10}. Le second donne vrai, vrai, 2, faux. Un contrôleur doit comparer explicitement le rang calculé à q(D)+1 lorsqu’un tiers fournit V. Ces deux vérifications sont distinctes du contrôle symbolique de la preuve pour toute taille.
