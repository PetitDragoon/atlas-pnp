"""Régénérer un témoin par support sans corde cachée. Écrit deux colonnes sur stdout."""
from contextlib import redirect_stdout
import sys

from b_deux_pas import contraintes, literaux, modele_sat
from b_supports import catalogue, circuits, masque
from b_trois_pas import index_paires, mauvais_etats


def quatre_pas(x, cible, bits, paires):
    y = x ^ cible
    premiers = [m for m, sens in bits.items() if x & m in sens]
    derniers = [n for n, sens in bits.items() if y & n in sens]
    for m in premiers:
        suivant = x ^ m
        for n in derniers:
            for j, k in paires.get(cible ^ m ^ n, ()):
                if suivant & j in bits[j]:
                    yield m, j, k, n
                if suivant & k in bits[k]:
                    yield m, k, j, n


def chercher(decagone, courts, bits, paires, base):
    cible = masque(decagone)
    clauses, _ = mauvais_etats(cible, courts, paires, decagone)
    # Chaque mot résiduel est un candidat qui exclut déjà deux et trois pas.
    while True:
        solution = modele_sat(base + clauses, literaux(decagone), 256)
        if solution is None:
            return None
        x = sum(1 << (l - 1) for l in solution if l > 0)
        chemins = list(quatre_pas(x, cible, bits, paires))
        if not chemins:
            return x
        interdites = set()
        for chemin in chemins:
            for omis in range(4):
                # Trois pas légaux, vus en partant de la bonne extrémité,
                # suffisent : le quatrième relie deux états de mêmes quotas.
                requis = {e for i, m in enumerate(chemin) if i != omis
                          for e in courts[m] if not cible >> e & 1}
                interdites.add(tuple(sorted((e + 1) * (-1 if x >> e & 1 else 1)
                                            for e in requis)))
        clauses.extend(sorted(interdites))


def principal():
    courts = {masque(c): c for n in (6, 8) for _, c in circuits(n)}
    bits = {m: (masque(c[::2]), masque(c[1::2])) for m, c in courts.items()}
    paires = index_paires(courts)
    with redirect_stdout(sys.stderr):
        decagones = [c for classe, _, c, _ in catalogue() if classe != "cachee"]
    base = contraintes()
    for decagone in decagones:
        temoin = chercher(decagone, courts, bits, paires, base)
        assert temoin is not None, decagone
        print(",".join(map(str, decagone)), f"{temoin:064x}", sep="\t", flush=True)


if __name__ == "__main__":
    principal()
