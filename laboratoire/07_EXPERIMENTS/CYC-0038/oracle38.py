"""Contrôler le cycle 0038 par affectations exhaustives ou par CaDiCaL."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from blocs import decouvrir, reference_28, remplacer
from instances import dimacs, presenter, variante
from interface import decider, lire_dimacs, tomographier
from oracle import enumerer, satisfaisable, verifier_presentation  # Oracle CYC-0036.


ICI = Path(__file__).resolve().parent
GRAINE = 38019
TRIPLETS = tuple(product((0, 1), repeat=3))


def recoder(mot, bord, noms_logiques, image):
    """Transporter les valeurs logiques dans l’ordre et le signe fournis."""
    signes = {image[p] if b else -image[p] for p, b in zip(noms_logiques, mot)}
    return tuple(int(p in signes) for p in bord)


def petits_contextes(graine):
    source, ports, attendus = variante(3, 3, "base")
    rng = Random(graine)
    exterieurs = tuple(range(1, 7)) + (13, 14)

    def literal():
        return rng.choice((-1, 1)) * rng.choice(exterieurs)

    u, v = literal(), literal()
    ajouts = [(u, u), (v, -v)]
    ajouts.extend((literal(), literal()) for _ in range(rng.randrange(1, 13)))
    ajouts.append(rng.choice(ajouts))
    return source + tuple(ajouts), ports, attendus


def controler(source, fichier, cas, graine, bord_inverse, grand=False):
    originale, publics, attendus = source
    n = len(publics)
    clauses, image, ordre = presenter(originale, graine)
    verifier_presentation(originale, clauses, image, ordre)
    fichier.write_bytes(dimacs(clauses))
    lues = tuple(lire_dimacs(fichier))
    assert lues == clauses
    if grand and graine is None:
        assert fichier.read_bytes() == (ICI / "cycle-12-copie-etat.cnf").read_bytes()

    ports = (tuple(-abs(image[p]) for p in reversed(publics)) if bord_inverse
             else tuple(image[p] for p in publics))
    # Seules les occurrences acquises et la liste publique atteignent la découverte.
    sortie = decouvrir(lues, ports)
    bord = tuple(p for p in ports if abs(p) in {abs(image[u]) for u in publics[:3]})
    candidats = {c.indices: c for c in sortie.candidats}
    assert len(candidats) == len(sortie.candidats) == len(attendus)
    residus = []
    lignes = []
    maximum = max(map(abs, image.values()))
    appels_sat = 0

    for domaine, origines in attendus:
        origines = set(origines)
        indices = tuple(i for i, o in enumerate(ordre, 1) if o in origines)
        bloc = candidats[indices]
        assert bloc.prives == {abs(image[v]) for v in domaine}
        assert bloc.ports == bord
        assert abs(bloc.garde) == abs(image[publics[0]])
        # L’oracle prend ses occurrences dans la vérité d’évaluation indépendante.
        locales = tuple(lues[i - 1] for i in indices)
        assert bloc.clauses == locales
        if grand:
            brut = {m for m in TRIPLETS if satisfaisable(locales, bord, m, maximum)}
            appels_sat += len(TRIPLETS)
        else:
            brut = enumerer(locales, bord)
        logique = {m for m in TRIPLETS if m[0] or m[1] == m[2]}
        if cas == "maillon_retire":
            logique.add((0, 1, 0))
        assert brut == {recoder(m, bord, publics[:3], image) for m in logique}
        exact, _ = reference_28(bloc)
        assert exact == brut
        if cas == "maillon_retire":
            try:
                tomographier(bloc)
            except ValueError as exc:
                assert "équilibre" in str(exc)
            else:
                raise AssertionError("Le maillon retiré doit faire refuser la tomographie.")
        else:
            assert tomographier(bloc)[0] == brut
        residus.append(remplacer(lues, bloc, exact))
        lignes.append(dict(indices=len(indices), prives=len(domaine), bord=bord,
                           indices_sha256=sha256(str(indices).encode()).hexdigest(),
                           support=sorted(brut), tomographie=cas != "maillon_retire"))

    if grand:
        mots = [m + (b,) + (0,) * (n-4) for m in TRIPLETS for b in (0, 1)]
        tables = []
        for formule in [lues, *residus]:
            tables.append({m for m in mots if satisfaisable(
                formule, ports, recoder(m, ports, publics, image), maximum)})
            appels_sat += len(mots)
    else:
        mots = tuple(product((0, 1), repeat=n))
        oracle = enumerer(lues, ports)
        assert all(enumerer(r, ports) == oracle for r in residus)
        tables = [{m for m in mots if recoder(m, ports, publics, image) in oracle}]

    assert all(t == tables[0] for t in tables)
    for m in mots:
        bits = recoder(m, ports, publics, image)
        for formule in [lues, *residus]:
            assert decider(formule, ports, bits).oui == (m in tables[0])
    if cas != "stress":
        def possible(m):
            if cas == "contexte_insatisfaisable":
                return False
            condition = m[0] or m[1] == m[2] or (cas == "maillon_retire" and m[1] > m[2])
            return sum(m) % 2 == 0 and condition
        assert tables[0] == {m for m in mots if possible(m)}

    return dict(cas=cas, n=n, graine=graine, bord_inverse=bord_inverse, ports=ports,
                occurrences=len(lues), dimacs_sha256=sha256(fichier.read_bytes()).hexdigest(),
                blocs=lignes, oui=len(tables[0]), non=len(mots)-len(tables[0]),
                appels_cadical=appels_sat)


def campagne(fichier):
    essais = []
    for cas in ("etat", "port_attache", "port_exterieur", "contexte_insatisfaisable",
                "jumeau", "pont", "maillon_retire"):
        # Le jumeau à trois ports permet d’énumérer les deux blocs simultanément.
        n = 3 if cas == "jumeau" else 4
        source = variante(n, 3, cas)
        for graine, inverse in ((None, False), (GRAINE, True)):
            essais.append(controler(source, fichier, cas, graine, inverse))

    source = variante(12, 289, "etat")
    for graine in (None, GRAINE):
        for inverse in (False, True):
            essais.append(controler(source, fichier, "etat", graine, inverse, grand=True))

    stress = []
    taille_base = len(variante(3, 3, "base")[0])
    for graine in range(38000, 38032):
        resultat = controler(petits_contextes(graine), fichier, "stress", graine, graine % 2)
        stress.append(dict(graine=graine, ajouts=resultat["occurrences"] - taille_base,
                           oui=resultat["oui"], non=resultat["non"]))
    return dict(essais=essais, stress_n3_k3=stress,
                appels_cadical=sum(e["appels_cadical"] for e in essais))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    with TemporaryDirectory() as rep:
        rapport = campagne(Path(rep) / "entree.cnf")
    contenu = json.dumps(rapport, ensure_ascii=False, indent=2) + "\n"
    archive = ICI / "oracle.json"
    if args.ecrire:
        archive.write_text(contenu, encoding="utf-8")
    assert archive.read_text(encoding="utf-8") == contenu
    print(f"{len(rapport['essais'])} essais nommés, {len(rapport['stress_n3_k3'])} "
          f"contextes binaires aléatoires, {rapport['appels_cadical']} appels CaDiCaL.")


if __name__ == "__main__":
    main()
