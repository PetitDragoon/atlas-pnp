"""CYC-0083, calculateur (phase 6) : contrôle croisé indépendant des trois explorateurs.

Bibliothèque standard seulement. Rien n'est importé des programmes de a/, b/, c/.
Le couple : A = {00111, 01011, 01100, 01101, 10001, 10010} (colonnes), B = OU5.
f est une symétrie d'arité n si aucune matrice 5 x n à colonnes dans A n'a ses cinq
lignes dans f^{-1}(0). On traite f en boîte noire : seule son évaluation f(x) sert.

Contrôles :
  1. ¬MAJ_n (f(x) = 1 ssi |x| < n/2) pour tout n impair de 9 à 61 :
     - non idempotente : f(0...0) = 1 et f(1...1) = 0 ;
     - pliée et cyclique : exhaustif sur {0,1}^n pour n <= 21, 10^5 mots tirés au hasard au-delà ;
     - symétrie : exhaustif sur les 6^n matrices pour n = 9 et 11 (méthode du milieu :
       préfixe x suffixe, ensembles de suffixes codés en entiers) ; au-delà, 10^5 matrices à
       colonnes uniformes et 10^5 matrices à colonnes tirées selon q* = (1,1,3,0,2,2)/9,
       la loi qui met les cinq lignes au biais 4/9, donc au plus près d'une violation.
     - inégalité par colonne 2 a[1] + a[2] + a[3] <= 2 (argument exact pour tout n).
  2. MAJ_9 n'est pas une symétrie : nombre exact de matrices violées (exhaustif) et une matrice exhibée,
     dont on recalcule les lignes.
  3. MAJ_7 est une symétrie pliée, cyclique, idempotente : exhaustif sur les 6^7 matrices et sur {0,1}^7.
Usage : python3 -B controle_croise.py [graine]
"""
import itertools
import random
import sys
import time

A = ["00111", "01011", "01100", "01101", "10001", "10010"]
COL = [tuple(int(c) for c in s) for s in A]  # COL[t][r] : bit de la ligne r de la colonne t


def maj(n):
    return lambda x: 1 if 2 * bin(x).count("1") > n else 0


def non_maj(n):
    return lambda x: 1 if 2 * bin(x).count("1") < n else 0


def lignes(n, mot):
    """Les cinq lignes (entiers, position j au bit j) de la matrice dont la colonne j est A[mot[j]]."""
    return [sum(COL[t][r] << j for j, t in enumerate(mot)) for r in range(5)]


def plie_cyclique(n, f, exhaustif, rng, tirages=100_000):
    M = (1 << n) - 1
    xs = range(1 << n) if exhaustif else (rng.getrandbits(n) for _ in range(tirages))
    nb = 0
    for x in xs:
        fx = f(x)
        if f(x ^ M) != 1 - fx:
            return False, f"pliage faux en {x:0{n}b}"
        if f(((x << 1) | (x >> (n - 1))) & M) != fx:
            return False, f"rotation fausse en {x:0{n}b}"
        nb += 1
    return True, nb


def violations_exhaustif(n, f, exemple=False):
    """Nombre exact de matrices 5 x n (colonnes dans A) dont les cinq lignes sont dans f^{-1}(0).
    Matrice = préfixe (k colonnes) + suffixe (n - k colonnes) ; pour chaque préfixe et chaque ligne r,
    l'ensemble des suffixes qui donnent f = 0 sur la ligne r est une réunion de paquets (selon la
    valeur de la ligne r du suffixe), codée comme un entier dont le bit i représente le suffixe i."""
    k = n // 2
    m = n - k
    suffixes = list(itertools.product(range(6), repeat=m))
    paquets = [dict() for _ in range(5)]
    for i, s in enumerate(suffixes):
        for r, v in enumerate(lignes(m, s)):
            paquets[r][v] = paquets[r].get(v, 0) | (1 << i)
    tout = (1 << len(suffixes)) - 1
    total, ex = 0, None
    for p in itertools.product(range(6), repeat=k):
        lp = lignes(k, p)
        Z = tout
        for r in range(5):
            Zr = 0
            for v, b in paquets[r].items():
                if f(lp[r] | (v << k)) == 0:
                    Zr |= b
            Z &= Zr
            if not Z:
                break
        if Z:
            total += Z.bit_count()
            if exemple and ex is None:
                i = (Z & -Z).bit_length() - 1
                ex = p + suffixes[i]
    return total, ex


def tirage_matrices(n, f, rng, loi, tirages=100_000):
    """Tire des matrices (colonnes i.i.d. selon `loi`) ; renvoie le nombre de violations et le
    plus petit nombre de lignes où f vaut 1 rencontré."""
    tables = [str.maketrans({str(t): str(COL[t][r]) for t in range(6)}) for r in range(5)]
    viol, mini = 0, 5
    for _ in range(tirages):
        mot = "".join(map(str, rng.choices(range(6), weights=loi, k=n)))
        uns = sum(f(int(mot.translate(tables[r]), 2)) for r in range(5))
        mini = min(mini, uns)
        if uns == 0:
            viol += 1
    return viol, mini


def main():
    graine = int(sys.argv[1]) if len(sys.argv) > 1 else 83
    rng = random.Random(graine)
    t0 = time.time()
    print(f"graine = {graine}")

    # inégalité par colonne, argument exact pour tout n
    ineg = all(2 * c[0] + c[1] + c[2] <= 2 for c in COL)
    print(f"inégalité 2 a[1] + a[2] + a[3] <= 2 pour les six colonnes : {ineg}"
          " (donc 2|r1| + |r2| + |r3| <= 2n : r1, r2, r3 ne sont pas tous de poids > n/2)")
    qstar = [1, 1, 3, 0, 2, 2]
    biais = [sum(qstar[t] * COL[t][r] for t in range(6)) for r in range(5)]
    print(f"q* = {qstar}/9 : poids moyens des lignes (x9) = {biais}")

    print("\n1. ¬MAJ_n")
    tout_ok = True
    for n in range(9, 62, 2):
        t = time.time()
        f = non_maj(n)
        M = (1 << n) - 1
        idem = (f(0), f(M))
        ok_pc, info = plie_cyclique(n, f, n <= 21, rng)
        if n <= 11:
            v, _ = violations_exhaustif(n, f)
            sym = f"exhaustif 6^{n} = {6 ** n} matrices, violations = {v}"
            ok_sym = v == 0
        else:
            vu, mu = tirage_matrices(n, f, rng, [1] * 6)
            vq, mq = tirage_matrices(n, f, rng, qstar)
            sym = (f"10^5 uniformes : violations = {vu} (min. lignes à 1 : {mu}) ; "
                   f"10^5 selon q* : violations = {vq} (min. lignes à 1 : {mq})")
            ok_sym = vu == 0 and vq == 0
        ok = idem == (1, 0) and ok_pc and ok_sym
        tout_ok &= ok
        pc = (f"pliée et cyclique ({'exhaustif' if n <= 21 else 'échantillon'}, {info} mots)"
              if ok_pc else f"ÉCHEC {info}")
        print(f"n = {n:2d} : f(0)={idem[0]}, f(1)={idem[1]} ; {pc} ; {sym} ; "
              f"{'OK' if ok else 'ÉCHEC'} [{time.time() - t:.1f} s]")
    print(f"¬MAJ_n, n impair de 9 à 61 : {'TOUT OK' if tout_ok else 'ÉCHEC'}")

    print("\n2. MAJ_9")
    t = time.time()
    f9 = maj(9)
    v, ex = violations_exhaustif(9, f9, exemple=True)
    L = lignes(9, ex)
    print(f"matrices violées (exhaustif sur 6^9) : {v} [{time.time() - t:.1f} s]")
    print("matrice exhibée, colonnes : " + " ".join(A[t] for t in ex))
    for r in range(5):
        mot = "".join(str((L[r] >> j) & 1) for j in range(9))
        print(f"  ligne {r + 1} : {mot}  poids {mot.count('1')}  MAJ = {f9(L[r])}")
    comptes = [ex.count(t) for t in range(6)]
    print(f"  effectifs des colonnes : {comptes}")
    ok9 = v > 0 and all(f9(x) == 0 for x in L)

    print("\n3. MAJ_7")
    t = time.time()
    f7 = maj(7)
    ok_pc7, info7 = plie_cyclique(7, f7, True, rng)
    v7, _ = violations_exhaustif(7, f7)
    ok7 = ok_pc7 and (f7(0), f7(127)) == (0, 1) and v7 == 0
    print(f"pliée et cyclique (exhaustif, {info7} mots) : {ok_pc7} ; f(0)={f7(0)}, f(1)={f7(127)} ; "
          f"matrices violées sur 6^7 = {6 ** 7} : {v7} [{time.time() - t:.1f} s]")
    print(f"\nBILAN : ¬MAJ {'OK' if tout_ok else 'ÉCHEC'} ; MAJ_9 non symétrie {'OK' if ok9 else 'ÉCHEC'} ; "
          f"MAJ_7 symétrie {'OK' if ok7 else 'ÉCHEC'} ; durée totale {time.time() - t0:.1f} s")
    sys.exit(0 if tout_ok and ok9 and ok7 else 1)


main()
