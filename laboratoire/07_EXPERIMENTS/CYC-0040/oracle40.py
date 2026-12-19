"""Oracle exhaustif de substitution conditionnelle sur de petites instances."""
import argparse
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from instances40 import anneau, chemin, dimacs, presenter
from partage import Bloc, Decoupage, decouvrir, essentielles, lire_dimacs, projection, remplacer

ICI = Path(__file__).resolve().parent
GRAINE = 4073


def support(clauses, observables):
    """Énumérer toutes les affectations, même lorsque des observables sont libres."""
    noms = sorted({abs(l) for c in clauses for l in c} | {abs(l) for l in observables})
    bits = {v: 1 << i for i, v in enumerate(noms)}
    masques = [
        (sum(bits[v] for v in set(c) if v > 0), sum(bits[-v] for v in set(c) if v < 0))
        for c in clauses
    ]
    lecture = [(bits[abs(l)], l < 0) for l in observables]
    mots = set()
    for valeur in range(1 << len(noms)):
        if all((valeur & positifs) or (~valeur & negatifs) for positifs, negatifs in masques):
            mots.add(tuple(int(bool(valeur & bit) ^ inverse) for bit, inverse in lecture))
    return mots


def compter(mots, arite):
    return {"oui": len(mots), "non": (1 << arite) - len(mots)}


def inverser(mot, position):
    return mot[:position] + (1 - mot[position],) + mot[position + 1:]


def dependances(mots, observables, etats):
    return {abs(l) for j, l in enumerate(observables) if abs(l) in etats
            and any(inverser(m, j) not in mots for m in mots)}


def melanger_lecture(litteraux):
    """Renverser l’ordre et changer la polarité de lecture d’une coordonnée sur deux."""
    return tuple(l if i % 2 else -l for i, l in enumerate(reversed(litteraux)))


def controler_presentation(instance, sites, redondant, graine, fichier):
    source, ports, ys, indices = instance
    presente, image, ordre = presenter(source, graine)
    fichier.write_bytes(dimacs(presente))
    brutes = tuple(tuple(c) for c in lire_dimacs(fichier))
    assert brutes == tuple(presente)
    image_ports = tuple(image[v] for v in ports)
    ports_entree = image_ports if graine is None else melanger_lecture(image_ports)
    d = decouvrir(brutes, ports_entree)
    assert len(d.blocs) == 1
    b = d.blocs[0]
    assert b.projectable and {ordre[i] for i in b.indices} == set(indices)
    frontiere = tuple(sorted(set(sites) | ({redondant} if redondant is not None else set())))
    etats = tuple(image[ys[j-1]] for j in frontiere)
    assert set(b.etats) == set(map(abs, etats))
    locales = tuple(brutes[i] for i in b.indices)
    resultat = projection(d, 0)
    remplacee = remplacer(d, 0)

    # Ces deux états restent observables dans les quatre instances, liaison ou non.
    communs = image_ports + tuple(image[y] for y in ys[:2])
    interface = image_ports + etats
    repere = tuple(dict.fromkeys((*communs, *etats)))
    avant = support(brutes, repere)
    apres = support(remplacee, repere)
    assert avant == apres
    local = support(locales, interface)
    assert support(resultat.relation, interface) == local
    attendus = {abs(image[ys[j-1]]) for j in sites}
    assert dependances(local, interface, set(b.etats)) == attendus == resultat.etats_essentiels

    def restreindre(coordonnees):
        positions = [repere.index(l) for l in coordonnees]
        return {tuple(m[i] for i in positions) for m in avant}

    publics, commun, decouverts = map(restreindre, (image_ports, communs, interface))
    # Vérification directe avec appels séparés et observations signées réordonnées.
    lecture = ports_entree + (etats if graine is None else melanger_lecture(etats))
    assert support(brutes, lecture) == support(remplacee, lecture)
    assert support(brutes, communs) == support(remplacee, communs) == commun
    assert support(brutes, interface) == support(remplacee, interface) == decouverts

    oublis = []
    lignes = set(b.indices)
    contextuelles = tuple(c for i, c in enumerate(brutes) if i not in lignes)
    frais = max(map(abs, (l for c in brutes for l in c))) + 1
    for j in frontiere:
        v = abs(image[ys[j-1]])
        # Dédoubler le nom exclusivement dans les occurrences du bloc.
        coupe = tuple(tuple((frais if l > 0 else -frais) if abs(l) == v else l
                            for l in c) for c in locales)
        mutiles = support(contextuelles + coupe, repere)
        assert avant <= mutiles
        nouveaux = sorted(mutiles - avant)
        nouveaux_publics = sorted({m[:len(ports)] for m in mutiles} - publics)
        if j in sites:
            assert nouveaux, (sites, j)
        else:
            assert not nouveaux
        oublis.append(dict(site=j, nouveaux_conditionnels=len(nouveaux),
                           temoin_conditionnel=nouveaux[0] if nouveaux else None,
                           nouveaux_publics=len(nouveaux_publics),
                           temoin_public=nouveaux_publics[0] if nouveaux_publics else None))
    sites_repere = list(dict.fromkeys((1, 2, *frontiere)))
    mesures = dict(public=compter(publics, len(image_ports)),
                   ports_y1_y2=compter(commun, len(communs)),
                   ports_frontiere_decouverte=compter(decouverts, len(interface)),
                   bloc_seul_ports_frontiere=compter(local, len(interface)),
                   frontiere_sites=frontiere, essentiels_sites=sorted(sites),
                   ordre_temoins="ports d’origine puis états des sites indiqués",
                   sites_ordres_temoins=sites_repere, oublis=oublis)
    return (publics, commun, decouverts, local, avant), mesures, sha256(fichier.read_bytes()).hexdigest()


def experience(nom, instance, sites, dossier, redondant=None):
    tables, verifs, empreintes = None, None, {}
    for graine in (None, GRAINE):
        designation = "origine" if graine is None else f"signee_{graine}"
        fichier = dossier / f"{nom}-{designation}.cnf"
        obtenues, mesures, empreinte = controler_presentation(instance, sites, redondant, graine, fichier)
        empreintes[designation] = empreinte
        if graine is None:
            tables, verifs = obtenues, mesures
            if nom == "chemin3-12":
                assert fichier.read_bytes() == (ICI / "chemin-deux-liaisons.cnf").read_bytes()
        else:
            assert tables == obtenues and verifs == mesures
    return dict(cas=nom, sha256_dimacs=empreintes, **verifs), tables[0]


def verifier_krom():
    """Tester aussi des blocs désignés directement, indépendamment de la découverte."""
    unites = tuple((l,) for l in (-3, -2, -1, 1, 2, 3))
    binaires = tuple((a*i, b*j) for i, j in combinations((1, 2, 3), 2)
                     for a, b in product((-1, 1), repeat=2))
    clauses = ((),) + unites + binaires
    n = vides = actives = 0
    for taille in range(4):
        for f in combinations(clauses, taille):
            bruts = support(f, (1, 2, 3))
            influences = dependances(bruts, (1, 2, 3), {1, 2, 3})
            assert essentielles(f, {1, 2, 3})[0] == influences
            bloc = Bloc(tuple(range(len(f))), (1,), (2,), frozenset({3}), None, True)
            r = projection(Decoupage(f, frozenset(), (bloc,), publics=(1,)), 0)
            table = support(f, (1, 2))
            assert r.etats_essentiels == dependances(table, (1, 2), {2})
            assert support(r.relation, (1, 2)) == table
            n += 1
            vides += () in f
            actives += 2 in r.etats_essentiels
    return dict(formules=n, contenant_clause_vide=vides, avec_etat_essentiel_apres_projection=actives,
                famille="Sous-ensembles de taille 0 à 3 des 19 clauses canoniques de largeur ≤2 sur 3 variables.")


def executer():
    mesures = []
    with TemporaryDirectory() as tmp:
        dossier = Path(tmp)
        for famille in ("chemin3", "anneau4"):
            tables = {}
            for sites in ((), (1,), (2,), (1, 2)):
                instance = chemin(3, sites) if famille == "chemin3" else anneau(4, 3, sites)
                suffixe = "".join(map(str, sites)) or "sans"
                ligne, tables[sites] = experience(f"{famille}-{suffixe}", instance, sites, dossier)
                mesures.append(ligne)
            assert tables[()] == tables[(1,)] == tables[(2,)]
            assert tables[(1, 2)] < tables[()]
            if famille == "chemin3":
                mots = set(product((0, 1), repeat=4))
                assert tables[()] == {m for m in mots if m[-2] or m[-1]}
                assert tables[(1, 2)] == {m for m in tables[()] if not m[1]}
            else:
                mots = set(product((0, 1), repeat=4))
                assert tables[()] == {m for m in mots if sum(m) % 2 == 0 and (m[0] or m[1] == m[2])}
                assert tables[(1, 2)] == {m for m in tables[()] if m[0] == (m[1] ^ m[2])}
        supplementaires = [
            ("chemin3-redondant", chemin(3, (1,), 2), (1,), 2),
            ("chemin4-123", chemin(4, (1, 2, 3)), (1, 2, 3), None),
            ("chemin5-1234", chemin(5, (1, 2, 3, 4)), (1, 2, 3, 4), None),
            ("chemin4-13", chemin(4, (1, 3)), (1, 3), None),
        ]
        for nom, instance, sites, redondant in supplementaires:
            ligne, _ = experience(nom, instance, sites, dossier, redondant)
            mesures.append(ligne)
    return dict(presentations=2*len(mesures), cas=mesures, influence_krom=verifier_krom())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ecrire", action="store_true", help="écrire les résultats déterministes")
    args = p.parse_args()
    # L'incidence brute attribue ces clauses au bloc. Seules les vraies ternaires
    # doivent participer au choix d'une garde pour la projection binaire.
    for clause in ((3, 3, 4), (-3, 3, 4)):
        f = ((1, 2, 3), clause)
        d = decouvrir(f, (1,))
        b, = d.blocs
        assert b.projectable and b.indices == (0, 1) and b.garde == 1
        assert support(f, (1,)) == support(projection(d, 0).relation, (1,))
    vide = decouvrir(((1,), (-1,)), ())
    assert projection(vide, 0).relation == ((),)
    resultats = executer()
    contenu = json.dumps(resultats, ensure_ascii=False, indent=2) + "\n"
    sortie = ICI / "oracle.json"
    if args.ecrire:
        sortie.write_text(contenu)
    assert sortie.read_text() == contenu
    print(resultats["presentations"], "présentations exhaustives,", resultats["influence_krom"]["formules"],
          "formules Krom synthétiques.")


if __name__ == "__main__":
    main()
