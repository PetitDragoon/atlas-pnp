#!/usr/bin/env python3
"""CYC-0086 A : controle exhaustif (classes minimales des tables) de
  F + F_{v,theta} = dF/dv * (alpha Z + beta' Y + c_theta),  c_theta = gamma + a beta' + b alpha + alpha beta'
et de la version du bibliothecaire (constante gamma), plus le contre-exemple ET4."""
import sys, pickle
from enum_min import setup, apply
from analyze import profile_fn

def gates(prog, xs, FULL, override=None):
    w = list(xs)
    for i, (t, u, v) in enumerate(prog):
        tt = override[1] if override and override[0] == i else t
        w.append(apply(tt, w[u], w[v], FULL))
    return w

def run(path):
    D = pickle.load(open(path, 'rb')); n = D['n']
    N, FULL, xs = setup(n)
    ok = bad = okb = badb = 0
    for k, R in D['res'].items():
        for F, progs in R.items():
            for prog in progs:
                w = gates(prog, xs, FULL)
                for i, (t, u, v) in enumerate(prog):
                    if t[0] != 'E': continue
                    _, a, b, c = t
                    # derivee de la sortie par rapport a la valeur de la porte i
                    w0 = list(w[:n + i]) + [0]; w1 = list(w[:n + i]) + [FULL]
                    for (tt, uu, vv) in prog[i + 1:]:
                        w0.append(apply(tt, w0[uu], w0[vv], FULL)); w1.append(apply(tt, w1[uu], w1[vv], FULL))
                    dF = w0[-1] ^ w1[-1]
                    Y, Z = w[u], w[v]
                    for th in range(1, 8):
                        al, be, ga = (th >> 2) & 1, (th >> 1) & 1, th & 1
                        F2 = gates(prog, xs, FULL, (i, ('E', a ^ al, b ^ be, c ^ ga)))[-1]
                        cth = ga ^ (a & be) ^ (b & al) ^ (al & be)
                        pred = dF & ((Z if al else 0) ^ (Y if be else 0) ^ (FULL if cth else 0))
                        predb = dF & ((Z if al else 0) ^ (Y if be else 0) ^ (FULL if ga else 0))
                        if (F ^ F2) == pred: ok += 1
                        else: bad += 1
                        if (F ^ F2) == predb: okb += 1
                        else: badb += 1
    print(f"{path}: formule corrigee {ok} ok / {bad} faux ; formule a constante gamma {okb} ok / {badb} faux")

def contre_exemple():
    n = 4; N, FULL, xs = setup(n); pi, d = profile_fn(n)
    E = lambda a, b, c: ('E', a, b, c)
    prog = [(E(0, 0, 0), 0, 1), (E(0, 0, 0), 4, 2), (E(0, 0, 0), 5, 3)]  # ((x1 x2) x3) x4
    F = gates(prog, xs, FULL)[-1]
    F2 = gates(prog, xs, FULL, (0, E(0, 0, 1)))[-1]
    print("ET4 : theta=(0,0,1) a la porte x1x2 : delta =", bin(pi(F) ^ pi(F2)), "(non nul)" if pi(F) ^ pi(F2) else "(nul)")

if __name__ == '__main__':
    contre_exemple()
    for p in sys.argv[1:]: run(p)
