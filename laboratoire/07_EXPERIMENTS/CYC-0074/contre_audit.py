"""Exécuter par Python avec NumPy. Le vérificateur reçoit les sorties de la réduction."""
import argparse
import hashlib
import itertools
import os
from pathlib import Path
import subprocess
import tempfile
from contextlib import contextmanager
from collections import Counter

from controle_incidence import check_plane, check_disks, check_contour, circle_geometry, count_cnf
from oracle_cercle import (annihilator, elimination_plan, events, exact_count,
                           interpolation_bound, period_for_bound, tensor_count)
from routage_contour import planarize, make_groups, circle

CASES={
    'K33': (3,[(1,2,3),(-1,2,-3),(1,-2,3)],False),
    'contradiction': (1,[(1,),(-1,)],False),
    'K32': (3,[(1,2,3),(-1,-2,-3)],False),
    'K32-ordre-fautif': (3,[(1,2,3),(-1,-2,-3)],True),
    'repetition-isolee': (2,[(1,1,-1)],False),
}


def brute(bits, formula):
    return all(any(bits[abs(x)-1]==(x>0) for x in cl) for cl in formula)


def crosscheck_oracles():
    # Petits mots bruts, signes mixtes et deux fenêtres à la fermeture.
    for invalid in [[[(0,True),(42,False),(43,True)]],
                    [[(0,True),(2,True),(2,True)]],
                    [[(0,True),(2,True),(4,False)],[(0,True),(3,True),(5,False)]]]:
        try:
            circle_geometry(6,invalid)
        except AssertionError:
            pass
        else:
            raise AssertionError(('Support invalide accepté',invalid))
    for n,clauses in [(5,[]),(6,[[(0,True),(2,False),(4,True)]]),
                      (8,[[(0,False),(5,True),(7,False)],[(1,True),(3,True),(6,False)]])]:
        expected=sum(all(len({b[i],b[(i+1)%n],b[(i+2)%n]})>1 for i in range(n))
                     and all(any(b[p]==v for p,v in cl) for cl in clauses)
                     for b in itertools.product(range(2),repeat=n))
        assert exact_count(n,clauses)==expected
        if clauses:
            line=events(n,clauses)
            assert tensor_count(line,elimination_plan(line),17)==expected%17


@contextmanager
def native_reader():
    with tempfile.TemporaryDirectory() as directory:
        exe=Path(directory)/'fenetres'
        subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',
                        str(Path(__file__).with_name('fenetres_flux.cpp')),'-o',str(exe)],check=True)
        with subprocess.Popen([str(exe)],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as proc:
            def check(n,clauses):
                proc.stdin.write(f'{n}\n'.encode('ascii'))
                proc.stdin.write(b'1'*n+b'\n')
                rows=[str(len(clauses))]
                for cl in clauses:
                    rows.append(' '.join(str(p+1 if sign else -p-1) for p,sign in cl))
                proc.stdin.write(('\n'.join(rows)+'\n').encode('ascii'))
                proc.stdin.flush()
                answer=proc.stdout.readline()
                assert answer in (b'P\n',b'N\n'), (answer,n)
                return answer==b'P\n'
            try:
                yield check
            finally:
                proc.stdin.close()
            print(proc.stdout.read().decode().strip(),flush=True)
            assert proc.wait()==0


def run(name,native):
    v,formula,bad=CASES[name]
    source={b:int(brute(b,formula)) for b in itertools.product(range(2),repeat=v)}
    plane=planarize(v,formula)
    check_plane(plane)
    check_disks(plane)
    if name=='K33':
        assert len(formula)==3 and all(set(map(abs,c))=={1,2,3} for c in formula)
        assert len(plane.disks)==1
    for b,nmodels in source.items():
        actual=count_cnf(plane.formula.values(),set(range(1,plane.variables+1)),
                         dict(enumerate(b,1)))
        assert actual==nmodels,(b,actual,nmodels)
    groups,t,order,links=make_groups(plane,bad)
    opposite=check_contour(plane,order,links,groups,bad)
    first,second=[circle(groups,t,d) for d in (6,12)]
    s,gs,slopes,free=interpolation_bound(first,second)
    marks=sorted((j,g) for cl in slopes for g,j,_ in cl)
    assert all(j<=jj and g<=gg for (j,g),(jj,gg) in zip(marks,marks[1:]))
    assert gs==4*len(order) and gs+s*6==first[0]
    # Les trois lectures imprimées de chaque clause de départ doivent désigner
    # ses véritables incidences au contour, avec inversion du signe sur H_b.
    for c,literals in plane.formula.items():
        triple=(literals+[literals[-1]]*2)[:3]
        actual=slopes[-c-1]
        assert all(g%4==2 for g,_,_ in actual)
        assert Counter((order[g//4],not sign) for g,_,sign in actual)==Counter(
            ((abs(x),c), x>0) for x in triple)
    big=name=='K33'
    period,mod=period_for_bound(1<<free) if big else (0,0)
    coeff=annihilator(s,mod)
    cache={}
    plan=None
    values=[]
    sizes=[]
    negative=None
    for k in range(1,len(coeff)+1):  # Une requête de contrôle après les 2s+1.
        n,clauses=circle(groups,t,6*k)
        assert n==gs+6*k*s
        for cl,predicted in zip(clauses,slopes,strict=True):
            assert cl==[((1+g+6*k*j)%n,sign) for g,j,sign in predicted]
        defect=circle_geometry(n,clauses,expand=(k==1 or (not big and k==len(coeff)-1)))
        assert native(n,clauses)==(defect is None)
        assert bool(defect)==bad,(name,k,defect)
        if defect and k==1:
            negative=defect
        if big:
            line=tuple((c,sg,d%period) for c,sg,d in events(n,clauses))
            if line not in cache:
                if plan is None:
                    plan=elimination_plan(line)
                cache[line]=tensor_count(line,plan,mod)
            val=cache[line]
            if k==1:
                full_first=tensor_count(events(n,clauses),plan)
                assert full_first%mod==val
                buf=full_first.to_bytes((full_first.bit_length()+7)//8,'big')
                print(f'  K33 premier oracle entier: {full_first.bit_length()} bits, '
                      f'SHA-256 {hashlib.sha256(buf).hexdigest()}.',flush=True)
        else:
            val=exact_count(n,clauses)
        values.append(val)
        sizes.append(n)
    recovered=sum(x*y for x,y in zip(coeff[1:],values[:-1],strict=True))
    residual=sum(x*y for x,y in zip(coeff,values,strict=True))
    if big:
        recovered%=mod
        residual%=mod
        assert (1<<free)<mod
    assert residual==0 and recovered==sum(source.values()),(name,recovered,residual)
    assert big or all(x>0 for x in values)
    digest=hashlib.sha256()
    for x in values:
        buf=x.to_bytes((x.bit_length()+7)//8 or 1,'big')
        digest.update(len(buf).to_bytes(4,'big')+buf)
    print(f'{name}: modèles={recovered}, croisements={len(plane.disks)}, CNF plane='
          f'{plane.variables}/{len(plane.formula)}, copies={len(order)}, égalités={len(links)}, '
          f'ordres opposés={opposite}, clauses finales={t}, s={s}, appels={len(coeff)-1}, '
          f'n={sizes[0]}..{sizes[-2]}, témoin supplémentaire n={sizes[-1]}.',flush=True)
    if big:
        print(f'  Comptes modulo {mod}, borne indépendante 2^{free}, période de U={period}, '
              f'{len(cache)} contractions distinctes, premiers résidus={values[:len(cache)]}.')
    else:
        print(f'  Entiers complets. Premier compte {values[0].bit_length()} bits, '
              f'dernier compte requis {values[-2].bit_length()} bits.')
    print('  Empreinte des valeurs, contrôle supplémentaire compris:',digest.hexdigest(),flush=True)
    if negative:
        print('  Première alternance fautive à k=1:',negative,flush=True)


def grid_fixture():
    # Témoin de l'algorithme à colonnes et hauteurs privées, plusieurs disques.
    formula=[(1,2),(-1,-2)]
    p=planarize(2,formula,grid=True)
    check_plane(p)
    check_disks(p)
    assert len(p.disks)>=2
    for bits in itertools.product(range(2), repeat=2):
        assert count_cnf(p.formula.values(),set(range(1,p.variables+1)),
                         dict(enumerate(bits,1)))==brute(bits,formula)
    g,t,order,links=make_groups(p)
    check_contour(p,order,links,g,False)
    n,c=circle(g,t,6)
    assert circle_geometry(n,c,expand=True) is None
    print(f'Grille auxiliaire: {len(p.disks)} croisements, premier cercle n={n}.',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cas',nargs='*',help='Par défaut tous les cas.')
    args=parser.parse_args()
    crosscheck_oracles()
    grid_fixture()
    with native_reader() as native:
        for name in args.cas or CASES:
            run(name,native)
