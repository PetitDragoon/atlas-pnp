"""Repérer deux équations ternaires et une garde sans orienter leurs fils."""

from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "experiences"))
from essai_compteur_recable import paire
from essai_bloc_cache import chercher, controler_cible
from reperage_portes import candidats_portes
from espaces import balayer


def reperer(clauses):
    """Le candidat est construit et sa frontière vérifiée sur les occurrences brutes."""
    _, certificats, _ = balayer(clauses, set())
    positions = defaultdict(set)
    for i, c in enumerate(clauses):
        positions[tuple(sorted(set(c)))].add(i)
    resultat = {}
    for gauche, droite in combinations(certificats, 2):
        g, d = set(gauche.ports), set(droite.ports)
        if len(g & d) != 1:
            continue
        libres = g ^ d
        indices = set()
        for c in (*gauche.clauses, *droite.clauses):
            indices.update(positions[c])
        for c, places in positions.items():
            if len(c) != 2 or len({abs(z) for z in c}) != 2 or not places.isdisjoint(indices):
                continue
            for q, a in (c, c[::-1]):
                if abs(q) not in libres or abs(a) in g | d:
                    continue
                choix = frozenset(indices | places)
                dedans, dehors = set(), set()
                for i, clause in enumerate(clauses):
                    (dedans if i in choix else dehors).update(map(abs, clause))
                bord = dedans & dehors
                if bord != ((libres - {abs(q)}) | {abs(a)}):
                    continue
                diagnostic = dict(garde=abs(a), active=int(a < 0),
                                  parite=gauche.parite ^ droite.parite ^ int(q > 0),
                                  manquant=None)
                cle = (tuple(sorted(bord)), abs(a), diagnostic["active"], diagnostic["parite"])
                resultat.setdefault(choix, set()).add(cle)
    return resultat


def campagne():
    bilans = defaultdict(Counter)
    for graine in range(24):
        originale, recablee = paire(graine)
        for nom, montage in (("original", originale), ("recable", recablee)):
            formule, indices, ports, garde, active, parite = montage
            sorties = reperer(formule)
            ancien, _, _, _ = chercher(formule, candidats_portes)
            bord, diag = controler_cible(formule, indices, ports, garde, active, parite)
            cible = {frozenset(indices): {(tuple(bord), garde, active, parite)}}
            bilans[nom].update(presentations=1, exacts=int(sorties == cible),
                               blocs_annonces=len(sorties), cles_oracle=16,
                               exacts_anterieurs=int(ancien == {frozenset(indices): (bord, diag)}))
        clauses, indices, *_ = originale
        leurres = [c for i, c in enumerate(clauses) if i not in indices]
        sorties = reperer(leurres)
        bilans["decor_seul"].update(presentations=1, blocs_annonces=len(sorties))
    return bilans


if __name__ == "__main__":
    print(json.dumps(campagne(), indent=2, ensure_ascii=False))
