"""Vérification exhaustive du second remplacement, par les équations du cœur XOR."""
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

from affine40 import accepte, projeter_coeurs
from instances40 import anneau, chemin, dimacs, presenter
from oracle40 import support
from partage import decouvrir, lire_dimacs


def verifier(cas, sites, forme, graine, fichier):
    origine, ports, ys, _ = cas
    brutes, image, ordre = presenter(origine, graine)
    fichier.write_bytes(dimacs(brutes))
    brutes = tuple(lire_dimacs(fichier))
    p = tuple(image[v] for v in ports)
    if graine is not None:
        p = tuple(-l if i % 2 else l for i, l in enumerate(reversed(p)))
    d = decouvrir(brutes, p)
    coeur, = projeter_coeurs(d)
    assert coeur.forme == forme
    m = len(ys) if forme == "cycle" else len(ys)-1
    assert {ordre[i] for i in coeur.indices} == set(range(4*m))
    attendus = {abs(image[ys[j-1]]) for j in sites}
    assert set(coeur.etats) == attendus
    assert set(coeur.essentiels) == (attendus if len(sites) >= 2 else set())
    nb = max(1, len(sites)) if forme == "cycle" else max(0, len(sites)-1)
    assert len(coeur.equations) == nb
    etats = tuple(-v if i % 2 else v for i, v in enumerate(coeur.etats))
    obs = p + etats
    indices = set(coeur.indices)
    locales = tuple(brutes[i] for i in indices)
    contexte = tuple(c for i, c in enumerate(brutes) if i not in indices)
    lignes = support(locales, obs)
    dehors = support(contexte, obs)
    complet = support(brutes, obs)
    for mot in product((0, 1), repeat=len(obs)):
        valeurs = {abs(l): bit ^ int(l < 0) for l, bit in zip(obs, mot)}
        ok = accepte(coeur, valeurs)
        assert ok == (mot in lignes)
        assert (ok and mot in dehors) == (mot in complet)
    return 1 << len(obs)


def refus():
    f, p, _, _ = chemin(3)
    for nouvel_etat, nouveau_port in ((100, 101), (100, 2)):
        # Dans le premier cas la branche part du milieu. Dans le second un port est répété.
        depart = 6 if nouveau_port == 101 else 8
        autres = []
        for bits in product((0, 1), repeat=3):
            if sum(bits) % 2:
                autres.append(tuple(-v if b else v for v, b in zip((depart, nouveau_port, nouvel_etat),bits)))
        publics = (*p, nouveau_port) if nouveau_port not in p else p
        d = decouvrir(f + tuple(autres), publics)
        c, = projeter_coeurs(d)
        assert c.forme == "hors promesse"
        try:
            accepte(c, {})
        except ValueError:
            continue
        raise AssertionError("Un cœur hors promesse a été accepté.")


if __name__ == "__main__":
    couples = cas = 0
    with TemporaryDirectory() as tmp:
        fichier = Path(tmp)/"test.cnf"
        for forme in ("chemin", "cycle"):
            for s in range(4):
                for sites in combinations(range(1, 4), s):
                    source = chemin(4, sites) if forme == "chemin" else anneau(4, 3, sites)
                    for graine in (None, 4019):
                        couples += verifier(source, sites, forme, graine, fichier)
                        cas += 1
        for graine in (None, 4019):
            couples += verifier(chemin(4,(1,5)), (1,5), "chemin", graine, fichier)
            cas += 1
    refus()
    print(cas, "présentations.", couples, "affectations vérifiées à la fois sur le cœur et globalement. Deux refus vérifiés.")
