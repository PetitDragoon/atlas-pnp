"""Rejouer la perte de précision sur les fichiers et tous les noyaux du petit témoin."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

from temoins import dimacs, formule, stricte
from relevement import specialise

ICI = Path(__file__).resolve().parent


def lire(texte):
    clauses, attentes = [], None
    for ligne in texte.splitlines():
        if ligne.startswith("p cnf "):
            n, attentes = map(int, ligne.split()[2:])
        elif ligne and not ligne.startswith("c"):
            *c, fin = map(int, ligne.split())
            assert fin == 0 and all(0 < abs(v) <= n for v in c)
            clauses.append(tuple(c))
    assert len(clauses) == attentes
    return n, tuple(clauses)


def fibres(n, clauses):
    motifs = []
    for c in clauses:
        pos = sum(1 << (i-1) for i in c if i > 0)
        neg = sum(1 << (-i-1) for i in c if i < 0)
        assert len(c) == len(set(map(abs, c)))
        motifs.append((pos|neg, neg))
    histogramme = Counter()
    for x in range(1 << n):
        v = 0
        for i, (masque, motif) in enumerate(motifs):
            if x & masque == motif:
                v |= 1 << i
        histogramme[v] += 1
    return histogramme


def sous_espaces(m):
    """Un noyau par base unique en forme échelonnée réduite binaire."""
    for dimension in range(m+1):
        for pivots in combinations(range(m), dimension):
            libres = [(i,j) for i,p in enumerate(pivots) for j in range(p+1,m) if j not in pivots]
            for code in range(1 << len(libres)):
                base = [1 << p for p in pivots]
                for k,(i,j) in enumerate(libres):
                    if code >> k & 1:
                        base[i] |= 1 << j
                espace = [0]
                for v in base:
                    espace.extend([w ^ v for w in espace])
                yield espace


def controle():
    cas = []
    for t in (0,1,2,3):
        for oui in (False,True):
            n,c = formule(t,oui)
            texte = dimacs(n,c)
            if t == 0 and oui:
                assert texte == (ICI/'unique.cnf').read_text()
            h = fibres(*lire(texte))
            assert all(v % (1 << t) == 0 for v in h.values())
            assert h[0] == ((1 << t) if oui else 0)
            cas.append(dict(t=t,oui=oui,n=n,m=len(c),compte=h[0],fibres_non_vides=len(h)))
    stricts=[]
    for oui,nom in ((False,'zero'),(True,'multiple')):
        f=ICI/f'triplets-{nom}.cnf'
        n,c=lire(f.read_text())
        assert all(len(set(map(abs,cl))) == len(cl) == 3 for cl in c)
        assert f.read_text() == dimacs(*stricte(*formule(1,oui)))
        h=fibres(n,c)
        assert all(v % 2 == 0 for v in h.values())
        assert h[0] == (1024 if oui else 0)
        stricts.append(dict(n=n,m=len(c),solutions=h[0],residu=h[0]%2,fibres=len(h),
                            sha256=sha256(f.read_bytes()).hexdigest()))
    n,c0=formule(1,False)
    _,c1=formule(1,True)
    h0,h1=fibres(n,c0),fibres(n,c1)
    egal_exact = nb = 0
    for espace in sous_espaces(len(c0)):
        z0,z1=(sum(h[v] for v in espace) for h in (h0,h1))
        assert z0%2 == z1%2 == 0
        egal_exact += z0==z1
        nb += 1
    assert nb == 29212
    releves=[]
    for c,h in ((c0,h0),(c1,h1)):
        for ell in (1,2,3,4,7):
            m=len(c)
            greffes=[(), (3,5,19), (2**m-1,),tuple(1<<i for i in range(m))]
            for lignes in greffes:
                attendu=sum(k for v,k in h.items() if all((v & l).bit_count()%2==0 for l in lignes))
                reste,bits=specialise(c,lignes,n,ell)
                assert reste == attendu%(1<<ell)
                releves.append(dict(cas_oui=c==c1,ell=ell,lignes=lignes,residu=reste,exact=attendu,
                                    bits_max_somme_des_coefficients_par_point=bits))
    return dict(petits=cas,stricts=stricts,noyaux=nb,noyaux_aux_comptes_exacts_egaux=egal_exact,
                controles_relevement=releves)


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archiver',action='store_true')
    args=p.parse_args()
    resultat=controle()
    texte=json.dumps(resultat,ensure_ascii=False,indent=2)+'\n'
    cible=ICI/'controles.json'
    if args.archiver:
        cible.write_text(texte)
    assert cible.read_text()==texte
    print(f"{resultat['noyaux']} noyaux, {len(resultat['controles_relevement'])} relèvements vérifiés.")
