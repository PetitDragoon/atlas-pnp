"""Programme X (C2-cyclique) : certification d'une absence produite par cegar_x.

1. verifier_cnf.py reconstruit le CNF depuis les matrices (contrôle indépendant du codage) ;
2. CaDiCaL (binaire en ligne de commande, nouvelle exécution) résout le CNF et écrit une trace LRAT textuelle ;
3. verifier_lrat_x (copie généralisée du contrôleur C++ du cycle 71) rejoue la trace ;
4. pour les petites traces, le contrôleur Python du dépôt (CYC-0071/verifier_lrat.py) la rejoue aussi.

    python3 -B certifier.py N
"""
import hashlib, importlib.util, pathlib, subprocess, sys, time

ICI = pathlib.Path(__file__).resolve().parent
DEPOT_PY = ICI.parent.parent / "CYC-0071" / "verifier_lrat.py"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for bloc in iter(lambda: fh.read(1 << 20), b""): h.update(bloc)
    return h.hexdigest()


def main(n):
    cnf, mat, lrat = ICI / f"n{n}.cnf", ICI / f"n{n}.matrices", ICI / f"n{n}.lrat"
    t = time.time()
    subprocess.run([sys.executable, "-B", str(ICI / "verifier_cnf.py"), str(n), str(cnf), str(mat)], check=True)
    t_cnf = time.time() - t
    t = time.time()
    # --factor=0 : pas de variables d'extension, pour une trace purement RUP
    r = subprocess.run(["cadical", "-q", "--lrat", "--no-binary", "--factor=0", str(cnf), str(lrat)],
                       capture_output=True, text=True)
    t_sol = time.time() - t
    assert r.returncode == 20, (r.returncode, r.stdout[-300:])
    t = time.time()
    v = subprocess.run([str(ICI / "verifier_lrat_x"), str(cnf), str(lrat)], capture_output=True, text=True)
    t_ver = time.time() - t
    assert v.returncode == 0, v.stderr
    print(f"arité {n} : CaDiCaL UNSAT en {t_sol:.1f} s ; contrôleur C++ : {v.stdout.strip()} ({t_ver:.1f} s)")
    if lrat.stat().st_size < 20_000_000:
        spec = importlib.util.spec_from_file_location("verifier_lrat_depot", DEPOT_PY)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        clauses = []
        with open(cnf) as fh:
            fh.readline()
            for l in fh: clauses.append(tuple(map(int, l.split()[:-1])))
        t = time.time()
        k = mod.verifier_lrat(clauses, lrat)
        print(f"arité {n} : contrôleur Python du dépôt : {k} ajouts vérifiés jusqu'à la clause vide ({time.time() - t:.1f} s)")
    for p in (cnf, mat, lrat):
        print(f"   {p.name} : {p.stat().st_size} octets, sha256 {sha(p)}")
    print(f"   temps : contrôle CNF {t_cnf:.1f} s, solveur {t_sol:.1f} s, contrôle LRAT {t_ver:.1f} s")


if __name__ == "__main__":
    main(int(sys.argv[1]))
