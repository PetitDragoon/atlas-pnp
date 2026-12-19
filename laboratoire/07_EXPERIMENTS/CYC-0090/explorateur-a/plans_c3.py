"""Trois bits : toutes les écritures de C_3 en deux termes, et nombre de
directions élémentaires dans chaque plan obtenu.

Si un plan vect(u, v) contenant C_3 contient trois directions
élémentaires w1, w2, w3, alors C_3 (x) C_3, qui est dans le carré
symétrique du plan (dimension 3), est combinaison de w1(x)w1, w2(x)w2,
w3(x)w3 et R(3,2) <= 3.  On teste aussi C_2 sur deux bits (témoin)."""
from stab import stabilizer_states, to_gauss, to_modp, P, I
from certif import Certifier, gmod, proj_key, rank_exact


def clause(k):
    return [(0, 0) if x == 0 else (1, 0) for x in range(1 << k)]


def directions_in_plane(cert, u, v):
    """Indices des termes dans vect(u, v) (exact sur Q(i))."""
    out = []
    gu, gv = to_gauss(cert.states[u]), to_gauss(cert.states[v])
    for j, s in enumerate(cert.states):
        if rank_exact([gu, gv, to_gauss(s)]) == 2:
            out.append(j)
    return out


def fmt(st):
    tab = {-1: "0", 0: "1", 1: "i", 2: "-1", 3: "-i"}
    return "(" + ",".join(tab[e] for e in st) + ")"


if __name__ == "__main__":
    for k in (2, 3):
        cert = Certifier(k)
        c = clause(k)
        n_mod, ex = cert.rank_le2(c)
        planes = set()
        print(f"k={k} : {len(cert.states)} termes ; écritures de C_{k} en deux termes "
              f"(paires exactes) : {len(ex)}")
        for pair in ex:
            if len(pair) != 2:
                print("  rang 1 ?!", pair)
                continue
            dirs = tuple(directions_in_plane(cert, *pair))
            if dirs in planes:
                continue
            planes.add(dirs)
            print(f"  plan {fmt(cert.states[pair[0]])} , {fmt(cert.states[pair[1]])} : "
                  f"{len(dirs)} directions élémentaires : " + " ".join(fmt(cert.states[j]) for j in dirs))
        print(f"  nombre de plans distincts contenant C_{k} et engendrés par deux termes : {len(planes)}")
        print(f"  maximum de directions élémentaires dans un tel plan : {max(len(d) for d in planes)}")
