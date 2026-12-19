"""Famille de parité gardée avec une autarcie privée. Aucun rôle fourni au moteur."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0012"))
from campagne import emballer, feuilles, geometrie, localiser, portes_ou_et, sat, selectionner
from substitution import compiler_noeud as compiler_12


def noms_de(clauses):
    return {abs(lit) for clause in clauses for lit in clause}


def construire(n, renomme):
    clauses, indices, bord, modele = portes_ou_et(n, False)
    initiales = tuple(clauses[i] for i in sorted(indices))
    anciens = noms_de(initiales)
    h, k = max(anciens) + 1, max(anciens) + 2
    nouvelles = []
    for v in sorted(anciens):
        lit = v if v in modele else -v
        nouvelles.extend(((h, k, lit), (-h, -k, lit)))
    return emballer((*initiales, *nouvelles), bord, (modele & anciens) | {h, k}, renomme)


def autarcie(clauses, bord):
    """Essayer les paires privées et conserver celle qui satisfait le plus de clauses."""
    occurrences = defaultdict(set)
    for i, clause in enumerate(clauses):
        for nom in {abs(lit) for lit in clause} - bord:
            occurrences[nom].add(i)
    meilleure = None
    essais = 0
    for u, v in combinations(sorted(occurrences), 2):
        indices = occurrences[u] | occurrences[v]
        for a, b in product((False, True), repeat=2):
            essais += 1
            vrais = {u if a else -u, v if b else -v}
            if all(any(lit in vrais for lit in clauses[i]) for i in indices):
                if meilleure is None or len(indices) > len(meilleure[0]):
                    meilleure = (indices, (u, v), (a, b))
                break
    assert meilleure is not None
    indices, paire, valeurs = meilleure
    return [c for i, c in enumerate(clauses) if i not in indices], paire, valeurs, essais


def verifier_motif(descripteur, indice):
    assert descripteur.statut == "refus"
    r = descripteur.motif["resolution"]
    p = r["pivot"]
    c, d = set(r["positive"]), set(r["negative"])
    assert r["noeud"] == indice and p in c and -p in d
    resolvante = (c - {p}) | (d - {-p})
    assert set(r["resolvante"]) == resolvante and len(resolvante) > 3
    assert all(-lit not in resolvante for lit in resolvante)
    return r


def mesurer(n, renomme):
    from espaces import compiler, compiler_noeud

    clauses, indices, noms_bord, modele = construire(n, renomme)
    assert all(any((lit > 0) == (abs(lit) in modele) for lit in c) for c in clauses)
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    indice = localiser(plan, indices)
    assert feuilles(plan, indice) == indices
    locales = [clauses[i] for i in sorted(indices)]
    exterieures = [c for i, c in enumerate(clauses) if i not in indices]
    bord = set(geo.variables(geo.bords[indice]))
    assert bord == set(noms_bord) == noms_de(locales) & noms_de(exterieures)
    prives = noms_de(locales) - bord
    assert set(plan.ordre[:len(prives)]) == prives
    assert len(noms_de(exterieures)) == len(noms_de(locales)) + 1 == 4 * n + 1
    assert len(locales) == 17 * n - 12
    r12 = compiler_12(clauses, plan, geo, indice)
    r14 = compiler_noeud(clauses, plan, geo, indice)
    assert r14.stats["tables"] == r14.stats["retenus"] == 0
    motif = verifier_motif(r14, indice)
    assert verifier_motif(r12, indice) == motif
    assert r12.stats["clauses_mixtes"] == len(locales)
    assert not any(r12.stats[k] for k in ("paquets", "substitutions", "condensations",
                                          "retraits", "constantes", "variables_pures"))
    racine = compiler_noeud(clauses, plan, geo, plan.racine)
    assert not geo.bords[plan.racine]
    if racine.statut == "refus":
        verifier_motif(racine, plan.racine)
    else:
        assert racine.accepte(set())

    reduites, paire, valeurs, essais = autarcie(locales, bord)
    # La paire du générateur possède deux incidences par ancien nom. Ce contrôle
    # postérieur ne participe pas à la recherche d'autarcie.
    comptes = Counter(abs(lit) for c in locales for lit in c)
    anciens = noms_de(reduites)
    assert len(anciens) == 4 * n - 2 and len(reduites) == 9 * n - 8
    assert set(paire) == {v for v, c in comptes.items() if c == 2 * len(anciens)}
    assert valeurs[0] != valeurs[1]
    repare = compiler(reduites, bord)
    attendu = {((tuple(sorted(noms_bord[:-1])), 0),), (((noms_bord[-1],), 1),)}
    assert repare.statut == "affine" and set(repare.branches) == attendu and not repare.visibles
    assert repare.stats["retenus"] == n - 1

    appels = Counter()

    def oracle(formule, hypothese, usage):
        appels[usage] += 1
        return sat(formule, hypothese.copy())

    admis = 0
    if n <= 8:
        for bits in product((False, True), repeat=n + 1):
            cle = dict(zip(noms_bord, bits))
            vrais = {v for v, b in cle.items() if b}
            verdict = oracle(locales, cle, "support_local")
            assert verdict == (bits[-1] or sum(bits[:-1]) % 2 == 0) == repare.accepte(vrais)
            admis += verdict
    if n <= 5:
        a, b = paire
        for valeurs_paire in product((False, True), repeat=2):
            assert oracle(locales, dict(zip(paire, valeurs_paire)), "quatre_valeurs_paire")
        for v in anciens:
            for bit in (False, True):
                assert oracle(locales, {a: False, b: True, v: bit}, "liberte_nom_ancien")
        assert oracle(clauses, {}, "racine")
        assert not oracle(locales, {abs(l): l < 0 for l in motif["resolvante"]},
                          "resolvante_bloc")
    tous_k = []
    if n == 3:
        for k in range(len(prives) + 1):
            controle = compiler(locales, bord, k=k)
            assert controle.stats["tables"] == 0 and controle.statut == "refus"
            tous_k.append(k)
    return dict(n=n, presentation="R" if renomme else "I", clauses=len(clauses),
                methode=plan.methode, noeud=indice, feuilles=len(locales), bord=sorted(bord),
                statut_12=r12.statut, statut_14=r14.statut, stats_bloc=r14.stats,
                motif_bloc=motif, racine=racine.statut, indice_racine=plan.racine,
                motif_racine=racine.motif, modele_global_verifie=True,
                autarcie=dict(paire=paire, valeurs=valeurs, affectations_essayees=essais,
                              clauses_supprimees=len(locales) - len(reduites),
                              retenus_apres=repare.stats["retenus"], branches=repare.branches),
                appels_dpll=dict(appels), admis_oracle=admis, k_controles=tous_k)


def dimacs(clauses):
    lignes = [f"p cnf {max(noms_de(clauses))} {len(clauses)}"]
    lignes.extend(" ".join(map(str, (*c, 0))) for c in clauses)
    return "\n".join(lignes) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--tailles", nargs="+", type=int, default=range(3, 17))
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    mesures = [mesurer(n, r) for n in args.tailles for r in (False, True)]
    contenu = json.dumps(mesures, ensure_ascii=False, indent=2) + "\n"
    cnf = dimacs(construire(3, False)[0])
    if args.ecrire:
        (ICI / "adversaire.json").write_text(contenu, encoding="utf-8")
        (ICI / "adversaire-3-donnees.cnf").write_text(cnf, encoding="ascii")
    else:
        print(contenu, end="")


if __name__ == "__main__":
    main()
