"""Éprouver CYC-0028 sur les affectations de pas permises dans le texte de CYC-0019."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from croissance import anonymiser, construire, dimacs, lire_dimacs, noms, ternariser
from sonde import analyser, certifier, domaines_structurels, normaliser_formule, sous_clauses


ICI = Path(__file__).resolve().parent
CAS = ((3, 11, 4), (4, 13, 8))


def construire_directions(n, p, w, masque):
    """Remplacer uniquement les pas du générateur, avant d'appliquer le masque."""
    source, h, gardes, pont = construire(n, p, w, False)
    taille_chaine = 9 * n - 8
    taille_couche = p * p
    d = 4 * n - 2
    fin_bloc = taille_chaine + d * taille_couche
    forcees = {2 * n + 1 + 2 * (i - 2) for i in range(2, n + 1, 2)}
    if n % 2:
        forcees.add(n + 1)
    if max(len(forcees), d - len(forcees)) >= p:
        raise ValueError("Pas assez de directions sur un axe pour cette affectation.")
    bloc = list(source[:taille_chaine])
    pas = {}
    horizontal = vertical = 0
    for indice in range(d):
        origine = taille_chaine + indice * taille_couche
        ancre = source[origine][0]
        assert abs(ancre) == indice + 1
        if abs(ancre) in forcees:
            vertical += 1
            dx, dy = 0, vertical
        else:
            horizontal += 1
            dx, dy = horizontal, 0
        pas[ancre] = (dx, dy)
        for pos, depart in enumerate(h):
            x, y = divmod(pos, p)
            arrivee = h[((x + dx) % p) * p + (y + dy) % p]
            bloc.append((ancre, -depart, arrivee))
    assert {(1, 0), (0, 1)} <= set(pas.values())
    assert len(set(pas.values())) == d
    clique = source[pont:]
    if masque:
        frais = max(noms(source)) + 1
        bloc = ternariser(bloc, frais, frais + 1)
        clique = ternariser(clique, frais + 2, frais + 3)
    groupe_garde = source[fin_bloc:pont]
    assert groupe_garde[-1][:2] == gardes
    return tuple([*bloc, *groupe_garde, *clique]), h, gardes, pas


def comparer_detecteurs(brutes):
    """Entrée unique des deux règles. La variante réemploie toute la saturation."""
    brutes = tuple(tuple(c) for c in brutes)
    historique = analyser(brutes)
    formule = normaliser_formule(brutes)
    vue = set()
    for clause in formule:
        if historique.unites.intersection(clause):
            vue.add(clause)
        else:
            vue.update(sous_clauses(clause, historique.unites, historique.paires))
    rang, dimension, candidats = domaines_structurels(vue, noms(formule))
    certificats = tuple(c for d in candidats if (c := certifier(brutes, d)) is not None)
    return historique, (rang, dimension, candidats, certificats)


def evaluer(cas):
    n, p, w, masque, graine = cas
    source, h, gardes, pas = construire_directions(n, p, w, masque)
    with TemporaryDirectory() as tmp:
        fichier = Path(tmp) / "directions.cnf"
        if graine is None:
            fichier.write_text(dimacs(source), encoding="ascii")
            image = {v: v for v in noms(source)}
            ordre = list(range(len(source)))
        else:
            image, ordre = anonymiser(source, graine, fichier)
        brutes = tuple(lire_dimacs(fichier))
        empreinte = sha256(fichier.read_bytes()).hexdigest()
    historique, (rang, dimension, candidats, certificats) = comparer_detecteurs(brutes)

    # Les coordonnées, signes, directions et indices ne sont ouverts qu'ici.
    domaine = tuple(sorted(abs(image[v]) for v in h))
    interieur = set(domaine)
    droites = {tuple(sorted(abs(image[v]) for v in h[y::p])) for y in range(p)}
    candidats_incidents = {c for c in historique.candidats if interieur.intersection(c)}
    assert candidats_incidents == droites and domaine not in historique.candidats
    assert all(interieur.isdisjoint(c.domaine) for c in historique.certificats)
    assert {c for c in candidats if interieur.intersection(c)} == {domaine}
    retrouve, = (c for c in certificats if c.domaine == domaine)
    fourni = certifier(brutes, domaine)
    assert retrouve == fourni
    assert set(retrouve.vrais) == {image[v] for v in h if image[v] > 0}
    if graine is not None:
        assert 0 < len(retrouve.vrais) < len(h)
    indices = tuple(i for i, c in enumerate(brutes, 1)
                    if any(abs(lit) in interieur for lit in c))
    assert retrouve.indices == indices and retrouve.clauses == tuple(brutes[i - 1] for i in indices)
    signes = set(retrouve.vrais) | {-v for v in interieur.difference(retrouve.vrais)}
    assert all(signes.intersection(c) for c in retrouve.clauses)
    d, r = 4 * n - 2, p * p
    premiere = (21 * n - 17 if masque else 9 * n - 8) + 1
    pont = premiere + d * r + 2 * w
    assert sorted(ordre[i - 1] + 1 for i in indices) == [*range(premiere, premiere + d * r), pont]
    assert tuple(sorted(image[v] for v in gardes)) in historique.paires
    assert {a for a, (_, dy) in pas.items() if dy} == {
        a for a in pas if (image[abs(a)] if a > 0 else -image[abs(a)]) in historique.unites
    }
    m = d + r + 1
    denominateur = (premiere - 1) + d * r + 2 * w + 1
    denominateur += m * m if masque else m * (m - 1) // 2
    assert len(indices) == d * r + 1 and len(brutes) == denominateur
    return dict(n=n, p=p, alphabet_garde=w, occurrences_A=w, occurrences_B=w,
                masque=masque, graine=graine, sha256_dimacs=empreinte,
                pas_par_ancre_signee=[[a, *pas[a]] for a in sorted(pas, key=abs)],
                essais_saturation=historique.essais, tours=historique.tours,
                historique=dict(rang=historique.rang, dimension=historique.dimension,
                                candidats_total=len(historique.candidats), H_decouvert=False,
                                candidats_incidents_H=len(droites), tailles=sorted(map(len, droites)),
                                droites_paralleles_verifiees=True, certificats_incidents_H=0),
                variante=dict(rang=rang, dimension=dimension, candidats_total=len(candidats),
                              H_decouvert=True, H_certifie=True, taille_H=len(domaine)),
                fourni_valide=bool(fourni), retraits=len(indices), clauses=len(brutes),
                fraction_reduite=str(Fraction(len(indices), len(brutes))),
                intervalle_canonique_arcs=[premiere, premiere + d * r - 1],
                indice_canonique_pont=pont,
                sha256_indices_bruts=sha256(json.dumps(indices).encode("ascii")).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--ecrire", action="store_true", help="archiver les mesures")
    mode.add_argument("--cnf", type=Path, help="appliquer la variante à un DIMACS entier de largeur ≤ 3")
    mode.add_argument("--emettre-temoin", action="store_true",
                      help="écrire sur la sortie standard le DIMACS brut canonique pour n=3, p=11")
    parser.add_argument("--processus", type=int, default=2)
    args = parser.parse_args()
    if args.cnf:
        brutes = tuple(lire_dimacs(args.cnf))
        historique, (rang, dimension, candidats, certificats) = comparer_detecteurs(brutes)
        bilan = dict(tours=historique.tours, essais=historique.essais, rang=rang, dimension=dimension,
                     candidats=candidats, certificats=[asdict(c) for c in certificats])
        print(json.dumps(bilan, ensure_ascii=False, indent=2))
        return
    if args.emettre_temoin:
        source, _, _, _ = construire_directions(*CAS[0], False)
        print(dimacs(source), end="")
        return
    cas = [(n, p, w, masque, graine) for n, p, w in CAS
           for masque in (False, True) for graine in (None, 3019)]
    with ProcessPoolExecutor(max_workers=args.processus) as pool:
        mesures = list(pool.map(evaluer, cas))
    contenu = json.dumps(mesures, ensure_ascii=False, indent=2) + "\n"
    sortie = ICI / "directions.json"
    if args.ecrire:
        sortie.write_text(contenu, encoding="utf-8")
    else:
        assert json.loads(sortie.read_text(encoding="utf-8")) == json.loads(contenu)
    for m in mesures:
        print(m["n"], m["p"], m["masque"], m["graine"], m["retraits"], m["clauses"])


if __name__ == "__main__":
    main()
