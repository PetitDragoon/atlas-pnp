"""Rejouer le détecteur de CYC-0028 sur des tores et deux couplages croissants."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ICI = Path(__file__).resolve().parent
for cycle in ("CYC-0028", "CYC-0021", "CYC-0019"):
    sys.path.insert(0, str(ICI.parent / cycle))
from tore import construire_tore
from anneaux import dimacs, noms
from masques import ternariser
from occurrences_binaires import anonymiser
from sonde import analyser, certifier, lire_dimacs

CAS = ((3, 5, 2), (4, 7, 8), (5, 11, 12))


def couplages(w):
    """Deux couplages parfaits d'un cycle, avec une seule arête d'inégalité."""
    a, b = [], []
    for i, x in enumerate(w):
        y = w[(i + 1) % len(w)]
        if i + 1 == len(w):
            y = -y
        systeme = a if i % 2 == 0 else b
        systeme.extend(((-x, y), (x, -y)))
    return a, b


def construire(n, p, t, masque):
    if n < 3:
        raise ValueError("La chaîne exige au moins trois entrées.")
    if t < 2 or t % 2:
        raise ValueError("Les deux couplages demandent un nombre pair de noms, au moins deux.")
    source, indices, _, _ = construire_tore(n, p, False)
    bloc = [c for i, c in enumerate(source) if i in indices]
    clique = [c for i, c in enumerate(source) if i not in indices]
    d, r = 4 * n - 2, p * p
    h = tuple(range(d + 1, d + r + 1))
    frais = max(noms(source)) + 1
    if masque:
        bloc = ternariser(bloc, frais, frais + 1)
        clique = ternariser(clique, frais + 2, frais + 3)
        frais += 4
    k = d + r + 1
    assert len(bloc) == d * r + (21 * n - 17 if masque else 9 * n - 8)
    assert len(clique) == (k * k if masque else k * (k - 1) // 2)
    u, v = frais, frais + 1
    w = tuple(range(frais + 2, frais + 2 + t))
    a, b = couplages(w)
    gardees = [(u, *c) for c in a] + [(v, *c) for c in b]
    pont = (u, v, h[0] if n == 3 else h[-1])
    return tuple([*bloc, *gardees, pont, *clique]), h, (u, v), len(bloc) + len(gardees) + 1


def essai(n, p, t, masque, graine):
    original, cible, gardes, i_pont = construire(n, p, t, masque)
    with TemporaryDirectory() as travail:
        chemin = Path(travail) / "entier.cnf"
        if graine is None:
            chemin.write_text(dimacs(original), encoding="ascii")
            image = {v: v for v in noms(original)}
            ordre = list(range(len(original)))
        else:
            image, ordre = anonymiser(original, graine, chemin)
        brutes = tuple(lire_dimacs(chemin))
        empreinte = sha256(chemin.read_bytes()).hexdigest()
    # Point d'entrée inchangé, sans noms, taille de domaine ni indices.
    resultat = analyser(brutes)
    domaine = tuple(sorted(abs(image[v]) for v in cible))
    assert domaine in resultat.candidats
    cert, = (c for c in resultat.certificats if c.domaine == domaine)
    fourni = certifier(brutes, domaine)
    assert fourni is not None and fourni.indices == cert.indices
    signes = {v if v in cert.vrais else -v for v in domaine}
    indices = tuple(i for i, c in enumerate(brutes, 1) if any(abs(l) in domaine for l in c))
    assert indices == cert.indices and tuple(brutes[i - 1] for i in indices) == cert.clauses
    assert all(signes.intersection(brutes[i - 1]) for i in indices)
    d, r = 4 * n - 2, p * p
    debut = (21 * n - 17 if masque else 9 * n - 8) + 1
    assert sorted(ordre[i - 1] + 1 for i in indices) == [*range(debut, debut + d * r), i_pont]
    anciennes = {i for i in range(1, d + 1) if image[i] in resultat.unites}
    forcees = {2 * n + 1 + 2 * (i - 2) for i in range(2, n + 1, 2)}
    if n % 2:
        forcees.add(n + 1)
    assert anciennes == forcees and not any(-image[i] in resultat.unites for i in range(1, d + 1))
    assert tuple(sorted(image[v] for v in gardes)) in resultat.paires
    fraction = Fraction(len(indices), len(brutes))
    return dict(n=n, p=p, W=t, clauses_A=t, clauses_B=t, presentation="masquée" if masque else "brute",
                graine=graine, sha256_dimacs=empreinte, noms=len(image), clauses=len(brutes),
                taille_domaine=len(domaine), retrouve=True, fourni_valide=True, retraits=len(indices),
                fraction=str(fraction), premieres_et_dernieres_occurrences_de_couches=[debut, debut+d*r-1],
                occurrence_canonique_pont=i_pont, indices_bruts=indices, domaine=domaine,
                vrais=cert.vrais, unites_forcees_chaine=sorted(anciennes), tours=resultat.tours,
                essais=resultat.essais, rang=resultat.rang, dimension=resultat.dimension,
                domaines_certifies=len(resultat.certificats))


def verifier_mesure(n, p, t, masque, graine, ecrire):
    resultat = essai(n, p, t, masque, graine)
    # Le suffixe 0 désigne la présentation canonique dans les reçus archivés.
    suffixe = "graine-0" if graine == 0 else str(graine or 0)
    ident = f"{n}-{p}-{t}-{'masque' if masque else 'brut'}-{suffixe}"
    sortie = ICI / f"mesure-{ident}.json"
    contenu = json.dumps(resultat, ensure_ascii=False, indent=2) + "\n"
    if ecrire:
        sortie.write_text(contenu, encoding="utf-8")
    else:
        assert sortie.read_text(encoding="utf-8") == contenu
    print(ident, resultat["retraits"], resultat["clauses"], resultat["essais"], flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tailles", type=int, nargs="*", metavar="N",
                        help="n p t pour un seul fichier, sinon rejouer la campagne")
    parser.add_argument("--masque", action="store_true")
    parser.add_argument("--graine", type=int)
    parser.add_argument("--ecrire", action="store_true", help="archiver le résultat au lieu de le comparer")
    args = parser.parse_args()
    if args.tailles:
        if len(args.tailles) != 3:
            parser.error("Fournir les trois paramètres n, p et t.")
        verifier_mesure(*args.tailles, args.masque, args.graine, args.ecrire)
    else:
        if args.masque or args.graine is not None:
            parser.error("Le choix d'une présentation demande un triplet n, p et t.")
        for n, p, t in CAS:
            for masque in (False, True):
                for graine in (None, 3007):
                    verifier_mesure(n, p, t, masque, graine, args.ecrire)


if __name__ == "__main__":
    main()
