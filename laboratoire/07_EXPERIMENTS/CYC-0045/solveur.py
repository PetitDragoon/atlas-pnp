"""Résolution binaire sur des clauses anonymes, pour les motifs du cycle 45."""

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from itertools import product


def canon(litteraux):
    return tuple(sorted(set(litteraux), key=abs))


class Preuve:
    def __init__(self, clauses):
        self.lignes = [()] + list(map(canon, clauses))
        self.ids = {c: i for i, c in enumerate(self.lignes) if i}
        self.etapes = []
        self.essais = 0

    def res(self, i, j, pivot):
        self.essais += 1
        a, b = self.lignes[i], self.lignes[j]
        if not ((pivot in a and -pivot in b) or (-pivot in a and pivot in b)):
            raise ValueError("Pivot absent ou de même signe")
        c = canon(x for x in (*a, *b) if abs(x) != abs(pivot))
        if any(-x in c for x in c) or len(c) > 4:
            raise ValueError("Résolution hors du système fixé")
        if c not in self.ids:
            self.ids[c] = len(self.lignes)
            self.lignes.append(c)
            self.etapes.append({"parents": [i, j], "pivot": abs(pivot), "clause": list(c)})
        return self.ids[c]


@dataclass
class Cellule:
    gauche: int
    droite: int
    pivot: int  # valeur signée dans la moitié gauche


@dataclass
class Bloc:
    axes: tuple
    cases: dict
    porte: object = None
    interface: tuple = ()


def verifier_cycle(blocs):
    """Reconnaître aussi les cycles ayant subi des changements de polarité."""
    obligations = defaultdict(list)
    for bloc in blocs:
        u, v = bloc.interface
        obligations[(abs(u),abs(v))].append((u>0,v>0))
    adj = defaultdict(set)
    torsions = 0
    for (u,v), signes in obligations.items():
        if (len(signes)!=2 or signes[0][0]==signes[1][0]
                or signes[0][1]==signes[1][1] or u==v):
            raise ValueError("Deux obligations complémentaires attendues par arête")
        adj[u].add(v)
        adj[v].add(u)
        torsions += signes[0][0] == signes[0][1]
    if len(adj)<3 or any(len(v)!=2 for v in adj.values()):
        raise ValueError("Le graphe des interfaces doit être un cycle simple")
    atteints = set()
    pile = [next(iter(adj))]
    while pile:
        v = pile.pop()
        if v not in atteints:
            atteints.add(v)
            pile.extend(adj[v]-atteints)
    if len(atteints)!=len(adj) or torsions%2==0:
        raise ValueError("Cycle connexe de parité impaire attendu")
    return len(obligations)


def decouvrir(clauses):
    occ = defaultdict(list)
    for i, c in enumerate(clauses, 1):
        if len(c) != 3 or len({abs(x) for x in c}) != 3:
            raise ValueError("Trois variables distinctes attendues par axiome")
        for x in c:
            occ[abs(x)].append((i, x))
    adj = [[] for _ in range(len(clauses) + 1)]
    petits = 0
    for v, positions in occ.items():
        if len(positions) == 2 and positions[0][1] == -positions[1][1]:
            (i, _), (j, _) = positions
            adj[i].append((j, v))
            adj[j].append((i, v))
            petits += 1
    vus, segments = set(), []
    for debut in range(1, len(adj)):
        if debut in vus or len(adj[debut]) != 1:
            continue
        courant, precedent = debut, None
        sommets, aretes = [], []
        while True:
            if courant in vus:
                raise ValueError("Composante cyclique inattendue")
            vus.add(courant)
            sommets.append(courant)
            sorties = [(j, v) for j, v in adj[courant] if j != precedent]
            if not sorties:
                break
            if len(sorties) != 1:
                raise ValueError("Chemin attendu")
            (suivant, v), = sorties
            aretes.append(v)
            precedent, courant = courant, suivant
        if len(aretes) not in (1, 3):
            raise ValueError("Mauvaise longueur de chemin")
        segments.append((sommets, aretes))
    if len(vus) != len(clauses):
        raise ValueError("Axiomes hors motif")
    def autres(i, *exclus):
        return canon(x for x in clauses[i-1] if abs(x) not in exclus)
    def signe(i, v):
        return next(x for x in clauses[i-1] if abs(x) == v)
    def cellule(i, j, v):
        return Cellule(i, j, signe(i, v))
    chemins = [(s, e) for s, e in segments if len(e) == 3]
    blocs, proprietaire = [], {}
    compte = Counter(axiomes_lus=len(clauses), occurrences_lues=3*len(clauses),
                     variables_indexees=len(occ), variables_de_degre_deux=petits,
                     chemins_1=sum(len(e)==1 for _, e in segments), chemins_3=len(chemins))
    if not chemins:
        if len(segments) != 16:
            raise ValueError("Cube scindé complet attendu")
        (i, j), (v,) = segments[0]
        aa, bb = autres(i, v)
        cc, dd = autres(j, v)
        bloc = Bloc((abs(aa), abs(bb), abs(cc), abs(dd)), {})
        if len(set(bloc.axes)) != 4:
            raise ValueError("Quatre axes distincts attendus pour le cube")
        blocs.append(bloc)
        proprietaire = {abs(x): bloc for x in bloc.axes}
    else:
        for s, e in chemins:
            if any(len(occ[abs(x)]) == 4 for x in autres(s[0], e[0])):
                s, e = s[::-1], e[::-1]
            left, inner, outer, end = s
            z, y, u = e
            a, b = autres(left, z)
            c, = autres(inner, z, y)
            d, = autres(outer, u, y)
            face = canon(autres(end, u))
            if (len(face) != 2 or any(len(occ[abs(x)]) != 4 for x in face)
                    or len({abs(x) for x in (a,b,c,d)}) != 4):
                raise ValueError("Extrémités du bloc invalides")
            axes = (a,b,c,d)
            bloc = Bloc(axes, {}, (cellule(left, inner, z), signe(inner,y),
                                   cellule(outer, end, u)), face)
            if signe(outer,y) != -signe(inner,y):
                raise ValueError("Relais non opposés")
            for x in axes:
                if abs(x) in proprietaire or len(occ[abs(x)]) != 16:
                    raise ValueError("Variables privées non reconnues")
                proprietaire[abs(x)] = bloc
            blocs.append(bloc)
    for s, e in segments:
        if len(e) != 1:
            continue
        i, j = s
        v, = e
        l, r = autres(i,v), autres(j,v)
        bloc = proprietaire[abs(l[0])]
        a,b,c,d = bloc.axes
        if abs(a) not in {abs(x) for x in l}:
            i,j,l,r = j,i,r,l
        if {abs(x) for x in l} != {abs(a), abs(b)} or {abs(x) for x in r} != {abs(c), abs(d)}:
            raise ValueError("Demi-clauses incompatibles")
        coeff = tuple(1 if x in half else -1 for x,half in ((a,l),(b,l),(c,r),(d,r)))
        if coeff in bloc.cases:
            raise ValueError("Case dupliquée")
        bloc.cases[coeff] = cellule(i, j, v)
        compte["cases_signees_indexees"] += 1
    attendues = set(product((1,-1),repeat=4))
    for bloc in blocs:
        cible = attendues if not bloc.porte else attendues - {(1,1,1,1)}
        if bloc.cases.keys() != cible:
            raise ValueError("Tableau de signes incomplet")
    if chemins:
        compte["aretes_cycle_validees"] = verifier_cycle(blocs)
    return blocs, dict(compte)


def obligations(preuve, bloc, mode):
    a,b,c,d = bloc.axes
    rows = tuple(product((1,-1), repeat=2))
    def case(row, sc, sd):
        return bloc.cases[(*row,sc,sd)]
    def parent(cell):
        return preuve.res(cell.gauche, cell.droite, cell.pivot)
    def deux(ids, pivot):
        return preuve.res(ids[0],ids[1],pivot)
    if mode == "systematique":
        table = {k:parent(cell) for k,cell in bloc.cases.items()}
        if bloc.porte:
            special, y, bridge = bloc.porte
            spec4, pont4 = parent(special), parent(bridge)
        def conclure_ligne(r):
            aux = [deux([table[(*r,sc,sd)] for sd in (1,-1)], d) for sc in (1,-1)]
            return deux(aux,c)
    elif mode == "selective":
        # Une seule clause quaternaire, mêlant un pivot privé aux trois axes.
        ligne = (1,1)
        pos, neg = (case(ligne,-1,s) for s in (1,-1))
        t = preuve.res(pos.droite,neg.droite,d)
        t = preuve.res(t,pos.gauche,pos.pivot)
        amorce = preuve.res(t,neg.gauche,neg.pivot)
        def raccourcir(row, source, pivot):
            sorties = []
            for sd in (1,-1):
                z = case(row,-1,sd)
                t = preuve.res(source,z.gauche,pivot)
                sorties.append(preuve.res(t,z.droite,z.pivot))
            return deux(sorties,d)
        ac = raccourcir((1,-1), amorce, b)
        nc = deux([raccourcir((-1,j),ac,a) for j in (1,-1)], b)
        def conclure_ligne(r):
            pos,neg = (case(r,1,s) for s in (1,-1))
            t = preuve.res(preuve.res(nc,pos.droite,c),preuve.res(nc,neg.droite,c),d)
            return preuve.res(preuve.res(t,pos.gauche,pos.pivot),neg.gauche,neg.pivot)
    else:
        raise ValueError("Mode inconnu")
    lignes = {r:conclure_ligne(r) for r in rows if not bloc.porte or r!=(1,1)}
    na = preuve.res(lignes[-1,1],lignes[-1,-1],b)
    if not bloc.porte:
        pa = preuve.res(lignes[1,1],lignes[1,-1],b)
        return preuve.res(na,pa,a)
    nb = preuve.res(lignes[1,-1],lignes[-1,-1],a)
    def retire_ab(i):
        return preuve.res(preuve.res(i,na,a),nb,b)
    special, y, bridge = bloc.porte
    if mode == "systematique":
        bas = {(sc,sd):retire_ab(table[1,1,sc,sd]) for sc,sd in rows if (sc,sd)!=(1,1)}
        nc = preuve.res(bas[-1,1],bas[-1,-1],d)
        nd = preuve.res(bas[1,-1],bas[-1,-1],c)
        uy = preuve.res(retire_ab(spec4),nc,c)
        return preuve.res(preuve.res(pont4,uy,y),nd,d)
    cell = case((1,1),1,-1)
    nd = preuve.res(preuve.res(retire_ab(cell.gauche),cell.droite,cell.pivot),nc,c)
    uy = preuve.res(preuve.res(retire_ab(special.gauche),special.droite,special.pivot),nc,c)
    ub = preuve.res(preuve.res(bridge.gauche,uy,y),nd,d)
    return preuve.res(ub,bridge.droite,bridge.pivot)


def refuter(clauses, mode):
    blocs, mesure = decouvrir(clauses)
    preuve = Preuve(clauses)
    fins = [obligations(preuve,b,mode) for b in blocs]
    if len(fins)==1 and not blocs[0].porte:
        root = fins[0]
    else:
        graphe = defaultdict(list)
        for i in fins:
            u,v = preuve.lignes[i]
            graphe[-u].append((v,i)); graphe[-v].append((u,i))
        depart = min(map(abs,graphe))
        mesure["arcs_d_implication_lus"] = 0
        def unite(s):
            pred = {s:None}
            file = deque([s])
            while file and -s not in pred:
                v = file.popleft()
                for w,i in graphe[v]:
                    mesure["arcs_d_implication_lus"] += 1
                    if w not in pred:
                        pred[w] = (v,i); file.append(w)
            if -s not in pred:
                raise ValueError("Aucun chemin contradictoire pour ce sélecteur")
            chemin, v = [], -s
            while v!=s:
                v,i = pred[v]
                chemin.append((v,i))
            chemin.reverse()
            t = chemin[0][1]
            for v,i in chemin[1:]:
                t = preuve.res(t,i,v)
            return t
        root = preuve.res(unite(depart),unite(-depart),depart)
    mesure.update(blocs=len(blocs), resolutions_tentees=preuve.essais,
                  resolutions_stockees=len(preuve.etapes))
    return {"steps":preuve.etapes,"root":root}, mesure


def chercher_modele(n, clauses):
    """Recherche complète destinée aux petits témoins OUI, sans plan de construction."""
    essais = 0

    def chercher(restantes, valeurs):
        nonlocal essais
        essais += 1
        while restantes:
            clause = min(restantes, key=len)
            if not clause:
                return None
            if len(clause) > 1:
                x = clause[0]
                for lit in (x,-x):
                    trouve = chercher([*restantes,(lit,)],valeurs.copy())
                    if trouve is not None:
                        return trouve
                return None
            lit, = clause
            valeurs[abs(lit)] = lit
            restantes = [tuple(x for x in c if x != -lit) for c in restantes if lit not in c]
        return [valeurs.get(v,-v) for v in range(1,n+1)]

    modele = chercher([canon(c) for c in clauses],{})
    if modele is None:
        raise ValueError("Aucun modèle sur ce témoin")
    return {"model":modele}, {"noeuds_recherche_modele":essais}


if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path
    from verifier import lire_dimacs

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("systematique","selective","modele"))
    parser.add_argument("entree",type=Path)
    parser.add_argument("certificat",type=Path)
    args = parser.parse_args()
    n, formule = lire_dimacs(args.entree)
    if args.mode == "modele":
        certificat, mesures = chercher_modele(n,formule)
    else:
        certificat, mesures = refuter(formule,args.mode)
    args.certificat.write_text(json.dumps(certificat,ensure_ascii=False)+"\n")
    print(json.dumps(mesures,ensure_ascii=False))
