"""Contrôles de portée du lemme, de la lecture et de l'obstacle géométrique."""

from collections import deque
from b_supports import ARETES, VOISINS, circuits
from historique import Cycle, DECAGONE, masque


def transformations():
    numeros = {frozenset(ext): e for e, ext in enumerate(ARETES)}
    images = set()
    for transposer in (False, True):
        for signe in (1, -1):
            def image_site(v):
                cellule, couleur = divmod(v, 2)
                k, c = divmod(cellule, 16)
                y, x = divmod(c, 4)
                if transposer:
                    x, y = y, x
                c1 = (signe*x) % 4 + 4*((signe*y) % 4) + 16*((signe*k) % 4)
                return 2*c1 + (couleur if signe == 1 else 1-couleur)
            image = [numeros[frozenset((image_site(a), image_site(b)))] for a,b in ARETES]
            assert len(set(image)) == 256 and image[0] == 0
            for e,(a,b) in enumerate(ARETES):
                v,w = ARETES[image[e]]
                # Si les classes sont échangées, inverser aussi toutes les flèches.
                assert (image_site(a), image_site(b)) == ((v,w) if signe==1 else (w,v))
            images.add(frozenset(image[e] for e in DECAGONE))
    assert len(images) == 4
    return images


def verifier():
    images = transformations()
    hist = frozenset(DECAGONE)
    sans_paire = (1,12,13,8,9,4,7,193,192,3)
    u = int("3333333333333339333333333333333a333333333333333a36653666555366c3",16)
    courts = [Cycle.creer(c) for n in (6,8) for _,c in circuits(n)]
    dix = {frozenset(c): sites for sites,c in circuits(10)}
    assert len(dix) == 5166 and images <= dix.keys()
    avec_corde = {c for c,sites in dix.items()
                  if any(e and e not in c and a in sites and b in sites for e,(a,b) in enumerate(ARETES))}
    assert len(avec_corde)==2389 and not images & avec_corde
    petits = {c.support for c in courts}
    assert all((masque(sans_paire)^m) not in petits for m in petits)
    assert frozenset(sans_paire) in dix and 0 not in sans_paire and Cycle.creer(sans_paire).dirige(u)
    assert u & 1 and all(sum((u>>e)&1 for e,ab in enumerate(ARETES) if v in ab)==2 for v in range(128))

    # La boule du support se mesure dans le graphe caché non orienté.
    distance = {v: 0 for v in dix[hist]}
    file = deque(distance)
    while file:
        v=file.popleft()
        for w,e in VOISINS[v]:
            if e and w not in distance:
                distance[w]=distance[v]+1
                file.append(w)
    def rayon(c):
        return max(distance[v] for e in c.ordre for v in ARETES[e])
    local = [c for c in courts if rayon(c)<=2]
    assert len(local)==149 and sum(h<=2 for h in distance.values())==68
    mot = int("cccccccccc55c6a399acaacaaaa33369cccccccccc65ca66caccaccccaaa6635",16)
    grand=Cycle.creer(DECAGONE)
    assert mot&1 and grand.dirige(mot)
    assert all(sum((mot>>e)&1 for e,ab in enumerate(ARETES) if v in ab)==2 for v in range(128))
    assert all(not c.dirige(mot) for c in local)
    aux=Cycle.creer((150,149,211,208,194,193,196,199))
    assert aux.support in petits and rayon(aux)==3 and aux.dirige(mot)
    passage=(1<<144)|(1<<149)
    moities=[c for c in courts if c.support&passage==passage and not c.support&~(grand.support|passage)]
    assert len(moities)==2
    if not moities[0].dirige(mot^aux.support):
        moities.reverse()
    courant=mot
    for c in [aux,*moities,aux]:
        assert c.dirige(courant) and rayon(c)<=3
        courant ^= c.support
    assert courant==mot^grand.support
    print("Supports certifiés par corde cachée ou image marquée du décagone de 0056 :",len(images|avec_corde))
    print("Exemple historique de rayon spatial minimal trois : 149 cycles de rayon deux, aucun dirigé.")
    print("Support sans paire :",sans_paire,"Mot :",f"{u:064x}")


if __name__=="__main__":
    verifier()
