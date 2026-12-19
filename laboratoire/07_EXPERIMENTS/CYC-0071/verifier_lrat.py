"""Contrôle une trace LRAT dont chaque ajout est justifié par propagation unitaire."""

def verifier_lrat(clauses, chemin):
    if not __debug__:
        raise RuntimeError("Le contrôle demande une exécution sans -O.")
    actives = dict(enumerate(clauses, start=1))
    ajouts = 0
    vide = False
    with chemin.open("rb") as trace:
        for ligne in trace:
            mots = ligne.split()
            if not mots or mots[0] in (b"c", b"s"):
                continue
            if mots[1] == b"d":
                assert mots[-1] == b"0"
                for numero in map(int, mots[2:-1]):
                    del actives[numero]
                continue
            valeurs = list(map(int, mots))
            numero = valeurs[0]
            fin = valeurs.index(0)
            clause = tuple(valeurs[1:fin])
            raisons = valeurs[fin + 1:-1]
            assert numero > 0 and numero not in actives and valeurs[-1] == 0
            assert raisons and all(k > 0 for k in raisons)
            vrais = {-v for v in clause}
            assert all(v not in vrais for v in clause)
            for i, k in enumerate(raisons):
                premise = actives[k]
                assert all(v not in vrais for v in premise)
                libres = [v for v in premise if -v not in vrais]
                if not libres:
                    assert i == len(raisons) - 1
                    break
                assert len(libres) == 1
                vrais.add(libres[0])
            else:
                raise ValueError("La justification ne se termine pas en contradiction")
            actives[numero] = clause
            ajouts += 1
            if not clause:
                vide = True
    assert vide
    return ajouts
