"""Simulation sur tout extérieur du décagone de CYC-0056 et preuve de couverture des puits."""

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile

from b_supports import ARETES, RACINE, circuits

DECAGONE = (80, 147, 145, 156, 157, 152, 153, 148, 151, 81)
PASSAGE = (1 << 144) | (1 << 149)
U56 = "ccccccccccccccc5acaa9aacaac699c9ccccccccccc5ccccccccccccccc9ccc5"


def masque(etiquettes):
    return sum(1 << e for e in etiquettes)


@dataclass(frozen=True)
class Cycle:
    ordre: tuple
    support: int
    alternes: int

    @classmethod
    def creer(cls, ordre):
        return cls(ordre, masque(ordre), masque(ordre[::2]))

    def dirige(self, mot):
        return (mot & self.support) in (self.alternes, self.support ^ self.alternes)


def donnees():
    courts = [Cycle.creer(c) for n in (6, 8) for _, c in circuits(n)]
    grand = Cycle.creer(DECAGONE)
    ordre_genere = next(c for _, c in circuits(10) if set(c) == set(DECAGONE))
    assert Cycle.creer(ordre_genere).dirige(grand.alternes)
    exterieurs = [c for c in courts if not (c.support & grand.support)]
    assert Counter(len(c.ordre) for c in exterieurs) == {6: 210, 8: 515}
    moities = [c for c in courts if (c.support & PASSAGE) == PASSAGE
               and c.support & ~(grand.support | PASSAGE) == 0]
    assert len(moities) == 2 and moities[0].support ^ moities[1].support == grand.support
    assert sorted(len(c.ordre) for c in moities) == [6, 8]
    return grand, exterieurs, moities


def gardes(cycles):
    """Une garde (r,b) représente les mots X tels que X&r=b, avec une suite suffisante."""
    dernier = {}
    for i, c in enumerate(cycles):
        if (c.support & PASSAGE).bit_count() != 1:
            continue
        for fin in (1 << 144, 1 << 149):
            avant = (fin ^ c.support) & PASSAGE
            for patron in (c.alternes, c.support ^ c.alternes):
                if (patron ^ avant) & PASSAGE & c.support == 0:
                    dernier[(PASSAGE | c.support, avant | patron)] = (i,)
    gardes_connues = dernier.copy()
    for _ in range(2):
        nouvelles = {}
        for (r, b), suite in dernier.items():
            for i, c in enumerate(cycles):
                if c.support & PASSAGE or not c.support & r:
                    continue
                avant = b ^ (c.support & r)
                for patron in (c.alternes, c.support ^ c.alternes):
                    if (avant ^ patron) & r & c.support:
                        continue
                    cle = r | c.support, avant | patron
                    if cle not in gardes_connues:
                        nouvelles.setdefault(cle, (i,) + suite)
        gardes_connues.update(nouvelles)
        dernier = nouvelles
    assert Counter(map(len, gardes_connues.values())) == {1: 16, 2: 1152, 3: 128498}
    # Contrôle en avant, sur des bits partiellement spécifiés. Chaque bit consulté est fixé.
    for (r, b), suite in gardes_connues.items():
        assert b & ~r == 0
        for i in suite:
            c = cycles[i]
            assert c.support & ~r == 0 and c.dirige(b)
            b ^= c.support
        assert (b & PASSAGE).bit_count() == 1
    return gardes_connues


def exclure(r, b):
    clause = []
    while r:
        bit = r & -r
        var = bit.bit_length()
        clause.append(-var if b & bit else var)
        r ^= bit
    return clause


def formule(cycles, gardes_connues):
    clauses = [[1]]
    for v in range(128):
        incidentes = [e + 1 for e, bouts in enumerate(ARETES) if v in bouts]
        assert len(incidentes) == 4
        for trois in combinations(incidentes, 3):
            clauses.extend((trois, tuple(-e for e in trois)))
    # L’autre sens du décagone a exactement les mêmes extérieurs admissibles.
    clauses.extend([e + 1 if i % 2 == 0 else -e - 1] for i, e in enumerate(DECAGONE))
    clauses.extend(exclure(PASSAGE, b) for b in (1 << 144, 1 << 149))
    for c in cycles:
        bit_fort = 1 << max(c.ordre)
        descend = c.alternes if bit_fort & c.alternes else c.support ^ c.alternes
        clauses.append(exclure(c.support, descend))
    clauses.extend(exclure(r, b) for r, b in gardes_connues)
    assert len(clauses) == 131428
    return clauses


def simuler(mot, grand, cycles, moities, gardes_connues):
    assert 0 <= mot < 1 << 256 and mot & 1 and grand.dirige(mot)
    assert all(sum((mot >> e) & 1 for e, ab in enumerate(ARETES) if v in ab) == 2 for v in range(128))
    courant = mot
    preparation = []
    while (courant & PASSAGE).bit_count() != 1:
        pas = next((c for c in cycles if c.dirige(courant) and courant ^ c.support < courant), None)
        if pas is None:
            suite = next(s for (r, b), s in gardes_connues.items() if courant & r == b)
            for i in suite:
                c = cycles[i]
                assert c.dirige(courant)
                preparation.append(c)
                courant ^= c.support
            break
        preparation.append(pas)
        courant ^= pas.support
    assert (courant & PASSAGE).bit_count() == 1
    premier, second = moities
    if not premier.dirige(courant):
        premier, second = second, premier
    retour = [premier, second, *reversed(preparation)]
    for c in retour:
        assert c.dirige(courant) and 0 not in c.ordre
        courant ^= c.support
    assert courant == mot ^ grand.support
    return [c.ordre for c in preparation + retour]


def prouver(clauses):
    from verifier_lrat import verifier_lrat
    solveur = RACINE / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
    with tempfile.TemporaryDirectory() as temp:
        cnf, preuve = (Path(temp) / nom for nom in ("puits.cnf", "puits.lrat"))
        with cnf.open("w") as f:
            f.write(f"p cnf 256 {len(clauses)}\n")
            for q in clauses:
                f.write(" ".join(map(str, q)) + " 0\n")
        resultat = subprocess.run([str(solveur), "-q", "--lrat", "--no-binary", "--checkproof=2",
                                   str(cnf), str(preuve)], capture_output=True, text=True)
        if resultat.returncode != 20:
            raise RuntimeError(f"Verdict inattendu de CaDiCaL : {resultat.returncode}")
        print("Puits sans passage et sans préparation certifiée : UNSAT.")
        print("Ajouts RUP contrôlés jusqu’à la clause vide :", verifier_lrat(clauses, preuve))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les certificats demandent une exécution de Python sans -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mot", help="orientation complète en hexadécimal")
    parser.add_argument("--prouver", action="store_true", help="générer et vérifier la preuve LRAT")
    args = parser.parse_args()
    grand, exterieurs, moities = donnees()
    conditions = gardes(exterieurs)
    if args.prouver:
        prouver(formule(exterieurs, conditions))
    if args.mot or not args.prouver:
        for cycle in simuler(int(args.mot or U56, 16), grand, exterieurs, moities, conditions):
            print(*cycle)
