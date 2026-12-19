"""Contrôle direct d'un état dont les tours bichromes de types 0,t sont tous bloqués."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
from reseau_glace import reseau

WITNESS = int(
    "395595355599995533595395599355533995533939333955933599939533955333599933"
    "939955355953555939955939953355939555599335339359339953335599359339953339"
    "335559999553559593559335553999593559933395993395393553395933395993553393", 16
)


def check():
    coords, edges = reseau(6)
    adjacency = [[] for _ in coords]
    outgoing = [[] for _ in coords]
    for e, (a, b) in enumerate(edges):
        adjacency[a].append((b, e))
        adjacency[b].append((a, e))
        v, w = (a, b) if WITNESS & (1 << e) else (b, a)
        outgoing[v].append((w, e))
        if e % 4 == 0:
            assert (v, w) == (a, b)
    assert WITNESS.bit_length() <= len(edges)
    assert all(len(incidences) == 2 for incidences in outgoing)

    counts = {}
    for t in (1, 2, 3):
        available = set(range(len(coords)))
        hidden = []
        while available:
            s = min(available)
            walk = [s]
            labels = set()
            available.remove(s)
            for u in walk:
                for v, e in adjacency[u]:
                    if e % 4 in (0, t):
                        labels.add(e)
                        if v in available:
                            available.remove(v)
                            walk.append(v)
            assert len(walk) == len(labels) == 12
            if 0 not in labels:
                # Les bits de type 0 valent tous 1. Un type t également à 1 suffit.
                assert any(WITNESS & (1 << e) for e in labels if e % 4 == t)
                hidden.append(labels)
        counts[t] = len(hidden)
    assert counts == {1: 35, 2: 35, 3: 35}

    # L'ordre dirigé fixe le sens ; le plus petit site fixe l'origine.
    histogram = Counter()
    examples = {}
    def search(s, u, seen, walk):
        for v, e in outgoing[u]:
            if e == 0:
                continue
            cycle = walk + (e,)
            if v == s:
                assert len(cycle) % 2 == 0 and len(cycle) >= 6
                assert any(f % 4 == 0 for f in cycle), ("mouvement interne", cycle)
                histogram[len(cycle)] += 1
                examples.setdefault(len(cycle), cycle)
            elif len(cycle) < 12 and v > s and v not in seen:
                search(s, v, seen | {v}, cycle)
    for s in range(len(coords)):
        search(s, s, {s}, ())
    assert histogram
    print("Tours bichromes cachés bloqués", counts)
    print("Cycles simples cachés dirigés par longueur", sorted(histogram.items()))
    print("Exemple", examples[min(histogram)])

if __name__ == "__main__":
    check()
