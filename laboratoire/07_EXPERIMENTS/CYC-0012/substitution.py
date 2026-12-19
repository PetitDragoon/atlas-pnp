"""Compilation locale après substitution des profils affines privés."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0010"))
from masquage import condenser, feuilles
from moteur import (
    Descripteur, compiler as compiler_historique, conjonction, extraire_paquets,
    normaliser, projection_affine,
)


def substitutions(bits, base, bord):
    """Une forme affine est un masque de paramètres avec sa constante au bit 0."""
    profils = {bit: bit for bit in bits.values()}
    for ligne in base:
        pivot = 1 << (ligne.bit_length() - 1)
        profils[pivot] = ligne ^ pivot

    fixes, copies, representants = {}, {}, {}
    # L'ordre privilégie chaque nom visible avant tous les noms privés.
    for nom in sorted(bits, key=lambda n: (n not in bord, n)):
        profil = profils[bits[nom]]
        coefficients = profil >> 1
        decalage = profil & 1
        if not coefficients:
            if nom not in bord:
                fixes[nom] = decalage
            continue
        rep, origine = representants.setdefault(coefficients, (nom, decalage))
        if nom != rep and nom not in bord:
            copies[nom] = -rep if origine != decalage else rep
    return fixes, copies


def reecrire(formule, fixes, copies):
    clauses = []
    for clause in formule:
        lits = []
        for lit in clause:
            nom = abs(lit)
            if nom in fixes:
                if fixes[nom] == (lit > 0):
                    break
            else:
                image = copies.get(nom, nom)
                lits.append(image if lit > 0 else -image)
        else:
            reduite = normaliser(lits)
            if reduite is not None:
                clauses.append(reduite)
    return conjonction(clauses)


def paquets_retirables(lignes, residuelles, bits, bord):
    """Repérer les équations ayant chacune une coordonnée privée exclusive."""
    vus = 0
    exclus = sum(bits[n] for n in bits if n in bord)
    for clause in residuelles:
        for lit in clause:
            exclus |= bits[abs(lit)]
    for ligne in lignes:
        exclus |= vus & ligne
        vus |= ligne
    eligibles = vus & ~exclus & ~1
    return {ligne for ligne in lignes if ligne & eligibles}


def equation_de_clause(clause, bits):
    parite_interdite = sum(lit < 0 for lit in clause) % 2
    return sum(bits[abs(lit)] for lit in clause) | (1 - parite_interdite)


def compiler(clauses, bord, *, indice=-1) -> Descripteur:
    """Projeter les clauses sur le bord d'origine, ou rendre le refus historique."""
    bord = set(bord)
    stats = dict(tours=0, substitutions=0, constantes=0, retraits=0,
                 condensations=0, xor_profils=0, evaluations_condensation=0,
                 clauses_brutes=0)
    normalisees = set()
    for brute in clauses:
        brute = tuple(brute)
        stats["clauses_brutes"] += 1
        if len(brute) > 3 or 0 in brute:
            raise ValueError("Une clause doit contenir au plus trois littéraux non nuls.")
        clause = normaliser(brute)
        if clause is not None:
            normalisees.add(clause)
    formule = conjonction(normalisees)

    while True:
        stats["tours"] += 1
        if () in formule:
            break
        noms = sorted({abs(lit) for clause in formule for lit in clause})
        bits = {nom: 1 << i for i, nom in enumerate(noms, 1)}
        lignes, residuelles = extraire_paquets(formule, bits)
        travail = {"xor_lignes": 0}
        base = projection_affine(lignes, 0, travail, canonique=True)
        stats["xor_profils"] += travail["xor_lignes"]
        if base is None:
            formule = ((),)
            break

        fixes, copies = substitutions(bits, base, bord)
        if fixes or copies:
            stats["constantes"] += len(fixes)
            stats["substitutions"] += len(fixes) + len(copies)
            formule = reecrire(formule, fixes, copies)
            continue

        retraits = paquets_retirables(lignes, residuelles, bits, bord)
        if retraits:
            stats["retraits"] += len(retraits)
            formule = tuple(c for c in formule if equation_de_clause(c, bits) not in retraits)
            continue

        reduites, compte, evaluations = condenser(formule, bord)
        stats["evaluations_condensation"] += evaluations
        if not compte:
            break
        stats["condensations"] += compte
        # Les clauses générées sont ordonnées par nom absolu dans condenser.
        formule = conjonction(tuple(sorted(c)) for c in reduites)

    sortie = compiler_historique(formule, bord, indice=indice)
    sortie.stats.update(stats)
    return sortie


def compiler_noeud(clauses, plan, geo, i) -> Descripteur:
    """Relire les feuilles du nœud du plan brut et conserver sa frontière."""
    locales = (clauses[j] for j in sorted(feuilles(plan, i)))
    return compiler(locales, geo.variables(geo.bords[i]), indice=i)
