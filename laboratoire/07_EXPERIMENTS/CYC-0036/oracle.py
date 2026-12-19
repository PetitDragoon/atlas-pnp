"""Rejouer le certificat et contrôler les projections par énumération et par CaDiCaL."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

from interface import (
    compiler, decider, huit_reglages, lire_dimacs, localiser, noms_binaires,
    reference_binaire, tomographier,
)
from cycle_xor import construire, dimacs, presenter

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0025"))
from oracle_cadical import modele_sat


def mots(n):
    return product((0, 1), repeat=n)


def empreinte_indices(indices):
    return sha256(" ".join(map(str, indices)).encode("ascii")).hexdigest()


def verifier_presentation(originale, clauses, image, ordre):
    assert sorted(ordre) == list(range(len(originale)))
    for clause, i in zip(clauses, ordre):
        attendue = [image[abs(l)] if l > 0 else -image[-l] for l in originale[i]]
        assert sorted(clause) == sorted(attendue)


def historique():
    ancienne = tuple(lire_dimacs(ICI.parent / "CYC-0033/cycle-12.cnf"))
    attachee = tuple(lire_dimacs(ICI / "cycle-12-deux-egalites.cnf"))
    assert len(ancienne) == 915 and attachee[:-4] == ancienne
    rapports = []
    for formule in (ancienne, attachee):
        for graine in (None, 3611):
            clauses, image, ordre = presenter(formule, graine)
            verifier_presentation(formule, clauses, image, ordre)
            domaine = noms_binaires(clauses)
            certificat = reference_binaire(clauses)  # Seul argument de la découverte.
            restrictions = [tuple(l for l in c if abs(l) in domaine) for c in clauses]
            touches = tuple(i for i, r in enumerate(restrictions, 1) if r)
            ports = sorted(p for p in range(1, 13) if abs(image[p]) in domaine)
            rapport = dict(occurrences=len(clauses), graine=graine, domaine=len(domaine),
                           ports_logiques_dans_domaine=ports, occurrences_touchees=len(touches),
                           certifie=certificat is not None,
                           indices_base_un_sha256=empreinte_indices(touches),
                           dimacs_sha256=sha256(dimacs(clauses)).hexdigest())
            if len(clauses) == 915:
                attendus = tuple(i for i, origine in enumerate(ordre, 1) if origine >= 48)
                assert certificat is not None and set(certificat.domaine) == domaine
                assert set(certificat.vrais) <= domaine
                assert certificat.indices == touches == attendus
                assert certificat.clauses == tuple(clauses[i - 1] for i in attendus)
                signes = set(certificat.vrais) | {-v for v in domaine - set(certificat.vrais)}
                assert all(signes.intersection(restrictions[i - 1]) for i in attendus)
                assert len(attendus) == 867 and len(domaine) == 578 and not ports
                rapport.update(indices_revalides=len(attendus), reste=len(clauses) - len(attendus))
            else:
                assert certificat is None and len(domaine) == 580 and ports == [2, 3]
                unites = {r[0] for r in restrictions if len(r) == 1}
                assert unites == {s * image[p] for s in (-1, 1) for p in (2, 3)}
                assert len(touches) == 879
                rapport["unites_contradictoires"] = [
                    [i, r[0]] for i, r in enumerate(restrictions, 1) if len(r) == 1]
            rapports.append(rapport)
    return rapports


def enumerer(formule, ports):
    """Énumérer toutes les affectations, en conservant uniquement les bits demandés."""
    noms = sorted({abs(l) for c in formule for l in c} | set(map(abs, ports)))
    poids = {v: 1 << i for i, v in enumerate(noms)}
    masques = [(sum(poids[l] for l in set(c) if l > 0),
                sum(poids[-l] for l in set(c) if l < 0)) for c in formule]
    table = set()
    for affectation in range(1 << len(noms)):
        if all((affectation & pos) or (~affectation & neg) for pos, neg in masques):
            table.add(tuple(int(bool(affectation & poids[abs(p)]) == (p > 0)) for p in ports))
    return table


def satisfaisable(clauses, ports, mot, maximum):
    hypotheses = [l if bit else -l for l, bit in zip(ports, mot)]
    return modele_sat(clauses, hypotheses, maximum) is not None


def attacher(n, k):
    ancienne, ports, prives = construire(n, k)
    egalites = []
    for a, p in ((prives[0], ports[1]), (prives[2], ports[2])):
        egalites.extend(((-a, p), (a, -p)))
    return ancienne + tuple(egalites), ports, prives


def eprouver(n, k, graine, cadical):
    originale, noms_publics, prives = attacher(n, k)
    if cadical:
        archive = tuple(lire_dimacs(ICI / "cycle-12-deux-egalites.cnf"))
        assert originale == archive
        originale = archive
    clauses, image, ordre = presenter(originale, graine)
    verifier_presentation(originale, clauses, image, ordre)
    significations = {abs(image[p]): (i, image[p]) for i, p in enumerate(noms_publics)}
    ports = (noms_publics if graine is None
             else tuple(-abs(image[p]) for p in reversed(noms_publics)))

    def recoder(mot, bord):
        valeurs = []
        for p in bord:
            i, canonique = significations[abs(p)]
            valeurs.append(mot[i] ^ int(p != canonique))
        return tuple(valeurs)

    bloc = localiser(clauses, ports)
    assert bloc.prives == {abs(image[v]) for v in prives}
    attendus = tuple(i for i, origine in enumerate(ordre, 1) if origine >= 4 * n)
    assert bloc.indices == attendus
    bord_attendu = tuple(p for p in ports if significations[abs(p)][0] < 3)
    assert bloc.ports == bord_attendu
    if graine is not None:
        assert all(p < 0 for p in bord_attendu)
        assert tuple(significations[-p][0] for p in bord_attendu) == (2, 1, 0)
    # Les deux entrées oracle sont extraites par l'évaluateur d'après la permutation d'origine.
    bloc_oracle = tuple(clauses[i - 1] for i in attendus)
    maximum = max(map(abs, image.values()))
    if cadical:
        support = {m for m in mots(3) if satisfaisable(bloc_oracle, bord_attendu, m, maximum)}
    else:
        support = enumerer(bloc_oracle, bord_attendu)
    theorique = {recoder(m, bord_attendu) for m in mots(3) if m[0] or m[1] == m[2]}
    assert support == theorique
    support_tomo, _ = tomographier(bloc)
    support_huit, _ = huit_reglages(bloc)
    assert support == support_tomo == support_huit
    influents, relation = compiler(bloc, support_tomo)
    assert influents == bord_attendu and enumerer(relation, bord_attendu) == support
    temoins = []
    for i in range(3):
        oui, non = next((m, m[:i] + (1 - m[i],) + m[i + 1:])
                        for m in sorted(support) if m[:i] + (1 - m[i],) + m[i + 1:] not in support)
        temoins.append(dict(litteral=bord_attendu[i], oui=oui, non=non))

    residu = bloc.contexte + relation
    exterieurs = None
    if cadical:
        echantillon = [m + (b,) + (0,) * (n - 4) for m in mots(3) for b in (0, 1)]
    else:
        # Tous les ports et auxiliaires du XOR demeurent libres dans cette comparaison.
        hors_bloc = tuple(image[v] for v in range(1, 2 * n + 1))
        extensions = enumerer(clauses, hors_bloc)
        assert extensions == enumerer(residu, hors_bloc)
        exterieurs = len(extensions)
        echantillon = list(mots(n))
    if not cadical:
        globaux = {recoder(m[:n], ports) for m in extensions}
    compte = dict(oui=0, non_impair=0, non_pair_interface=0)
    for mot in echantillon:
        fourni = recoder(mot, ports)
        oui = (satisfaisable(clauses, ports, fourni, maximum) if cadical else fourni in globaux)
        assert oui == decider(residu, ports, fourni).oui
        assert oui == (sum(mot) % 2 == 0 and bool(mot[0] or mot[1] == mot[2]))
        categorie = "oui" if oui else ("non_impair" if sum(mot) % 2 else "non_pair_interface")
        compte[categorie] += 1
    return dict(n=n, k=k, graine=graine, oracle="CaDiCaL" if cadical else "énumération",
                bord_fourni=ports, interface=bord_attendu, bloc=len(attendus), support=sorted(support),
                temoins_influence=temoins, affectations_exterieures_extensibles=exterieurs,
                decisions=compte)


def eprouver_rupture():
    clauses, ports, _ = attacher(4, 3)
    attendue = (1, -9, 11)  # Première implication privée lorsque x₁ vaut zéro.
    assert clauses.count(attendue) == 1
    modifiee = tuple(c for c in clauses if c != attendue)
    bloc = localiser(modifiee, ports)
    support = enumerer(bloc.clauses, bloc.ports)
    assert support == huit_reglages(bloc)[0] and len(support) == 7
    assert (0, 1, 0) in support and (0, 0, 1) not in support
    try:
        tomographier(bloc)
    except ValueError as erreur:
        assert "équilibre" in str(erreur)
    else:
        raise AssertionError("La tomographie a accepté la tranche déséquilibrée.")
    return dict(occurrence_supprimee=attendue, support=sorted(support),
                reglage_recupere=[0, 1, 0], tomographie="refus de la tranche déséquilibrée")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="enregistrer le rapport calculé")
    args = parser.parse_args()
    rapport = dict(historique=historique(), familles=[
        eprouver(n, k, graine, n == 12) for n, k in ((3, 3), (4, 3), (3, 5), (12, 289))
        for graine in (None, 3611)], mutation=eprouver_rupture())
    contenu = json.dumps(rapport, ensure_ascii=False, indent=2) + "\n"
    archive = ICI / "oracle.json"
    if args.ecrire:
        archive.write_text(contenu, encoding="utf-8")
    assert archive.read_text(encoding="utf-8") == contenu
    print("Deux certificats de 867 occurrences revérifiés ; six énumérations, "
          "48 décisions CaDiCaL et une mutation contrôlées.")


if __name__ == "__main__":
    main()
