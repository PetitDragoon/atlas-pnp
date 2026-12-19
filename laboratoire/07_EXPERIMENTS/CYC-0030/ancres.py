"""Contrôler sur la chaîne réelle les ancres, les sondes UP et les décomptes du masque."""

import argparse
from collections import Counter
from math import comb
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
for cycle in ("CYC-0028", "CYC-0021", "CYC-0019"):
    sys.path.insert(0, str(ICI.parent / cycle))
from tore import construire_tore
from masques import ternariser
from sonde import analyser
from propagation import Propagation


def modeles(n, ports):
    """Valeurs logiques directes des portes pour tous les mots de ports admissibles."""
    donnees, garde = ports[:-1], ports[-1]
    # Zéro ou une donnée fausse avec la garde vraie ; toutes vraies si la garde est fausse.
    absences = [None, *donnees]
    if n % 2 == 0:
        absences.append(garde)
    for absente in absences:
        vrais = set(ports) - {absente}
        precedent = donnees[0] in vrais
        for k, entree in enumerate(donnees[1:], 2):
            bit = entree in vrais
            ou, et, sortie = 2 * n + 2 * k - 3, 2 * n + 2 * k - 2, n + k
            if precedent or bit:
                vrais.add(ou)
            if precedent and bit:
                vrais.add(et)
            precedent ^= bit
            if precedent:
                vrais.add(sortie)
        yield vrais


def comptage_masque(zone, s, t):
    """Classer chaque ternaire réelle selon les deux commutateurs frais de sa zone."""
    binaires = [c for c in zone if len(c) == 2]
    assert len(binaires) == len({frozenset(c) for c in binaires})
    extremites = {lit for c in binaires for lit in c}
    masque = ternariser(zone, s, t)
    classes = Counter()
    for c in masque:
        signature = frozenset(l for l in c if abs(l) in {s, t})
        classes[signature] += 1
    assert classes == Counter({
        frozenset(): len(zone) - len(binaires), frozenset((s,)): len(binaires),
        frozenset((t,)): len(binaires), frozenset((-s, -t)): len(extremites),
    })
    privees = {next(l for l in c if abs(l) not in (s, t))
               for c in masque if -s in c and -t in c}
    assert privees == extremites
    return len(binaires), len(extremites), len(masque)


def verifier(n, p):
    f, indices, ports, reference = construire_tore(n, p, False)
    d, q = 4 * n - 2, p * p
    k = d + q + 1
    bloc = [f[i] for i in sorted(indices)]
    clique = [c for i, c in enumerate(f) if i not in indices]
    chaine = [c for c in bloc if all(abs(l) <= d for l in c)]
    arcs = [c for c in bloc if any(abs(l) > d for l in c)]
    noms_ports = set(ports)
    clique_ports = [c for c in clique if set(c) <= noms_ports]
    anciens = set(range(1, d + 1))
    assert len(chaine) == 9 * n - 8 and len(clique_ports) == comb(n + 1, 2)
    s = max(abs(l) for c in f for l in c) + 1
    liste = list(modeles(n, ports))
    assert len(liste) == n + 1 + int(n % 2 == 0)
    assert liste[0] == reference & anciens
    assert all(any((l > 0) == (abs(l) in vrais) for l in c)
               for vrais in liste for c in (*chaine, *clique_ports))
    # Les autres noms de clique peuvent être vrais, les deux points de chaque arc constants.
    assert all(min(c) > 0 for c in clique)
    noms_clique = {l for c in clique for l in c}
    assert noms_clique & set(range(1, d + q + 1)) == noms_ports
    ancres = {i if i in liste[0] else -i for i in anciens}
    histogramme = Counter()
    for a, source, cible in arcs:
        assert d < -source <= d + q and d < cible <= d + q and -source != cible
        histogramme[a] += 1
    assert histogramme == Counter({l: q for l in ancres})
    signes = [{i if i in vrais else -i for i in anciens} for vrais in liste]
    constantes = set.intersection(*signes)
    attendues = {2 * n + 2 * j - 3 for j in range(2, n + 1, 2)}
    if n % 2:
        attendues.add(ports[-1])
    assert constantes == attendues <= ancres

    # Sous-formule réelle du fichier, suffisante pour établir chaque conflit.
    brutes = chaine + clique_ports
    binaires = [c for c in brutes if len(c) == 2]
    masques = ternariser(chaine, s, s + 1) + ternariser(clique_ports, s + 2, s + 3)
    tour_un = Propagation(masques)
    assert all(tour_un.conflit((-l, -m)) for l, m in binaires)
    for reduite in (brutes, masques + binaires):
        up = Propagation(reduite)
        conflits = {l for i in anciens for l in (i, -i) if up.conflit((-l,))}
        assert conflits == constantes

    b, e, total_chaine = comptage_masque(chaine, s, s + 1)
    bc, ec, total_clique = comptage_masque(clique, s + 2, s + 3)
    assert (b, e, total_chaine) == (6 * n - 5, 6 * n - 4, 21 * n - 17)
    assert (bc, ec, total_clique) == (comb(k, 2), k, k * k)
    return dict(n=n, p=p, anciens=d, ancres_positives=sum(l > 0 for l in ancres),
                ancres_negatives=sum(l < 0 for l in ancres), mots_verifies=len(liste),
                anciens_forces_signes=sorted(constantes), masques_binaires_reapprises_UP=len(binaires),
                sondes_unitaires_par_presentation=2 * d, conflits_UP_par_presentation=len(constantes),
                binaires_chaine=b, extremes_signes_chaine=e, masque_chaine=total_chaine,
                binaires_clique=bc, extremes_signes_clique=ec, masque_clique=total_clique)


def non_unicite():
    f, indices, _, _ = construire_tore(3, 5, False)
    bloc = [f[i] for i in sorted(indices)]
    clique = [c for i, c in enumerate(f) if i not in indices]
    s = max(abs(l) for c in f for l in c) + 1
    h = tuple(range(11, 36))
    u, v, w = s + 4, s + 5, s + 6
    gardees = [(u, w), (v, -w), (u, v, h[0])]
    mesures = []
    for masque in (False, True):
        base = (ternariser(bloc, s, s + 1) + ternariser(clique, s + 2, s + 3)
                if masque else bloc + clique)
        resultat = analyser(base + gardees)
        certificats = {c.domaine: c for c in resultat.certificats}
        assert h in resultat.candidats and (u, v, w) in resultat.candidats
        assert len(certificats[h].indices) == 251
        cert = certificats[u, v, w]
        assert cert.indices == tuple(range(len(base) + 1, len(base) + 4))
        assert tuple(gardees) == cert.clauses
        mesures.append(dict(masque=masque, candidats=len(resultat.candidats),
                            certificats=len(certificats), domaine_gardes=[u, v, w],
                            vrais_gardes=list(cert.vrais), occurrences_gardes=list(cert.indices)))
    return mesures


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="archiver les mesures")
    args = parser.parse_args()
    releves = [verifier(n, next(p for p in (5, 7, 11) if p * p > 4 * n - 2))
               for n in range(3, 19)]
    bilan = dict(tailles=releves, gardes_unites_opposees=non_unicite())
    fichier = ICI / "ancres.json"
    if args.ecrire:
        fichier.write_text(json.dumps(bilan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        assert bilan == json.loads(fichier.read_text(encoding="utf-8"))
    print(len(releves), "tailles et deux présentations du témoin de non-unicité vérifiées")
