"""Estimations Monte-Carlo de la variante non dégénérée mu'_j (graine fixée),
et comparaison de n*mu'(x_n hors cône) avec n^3/j."""
from descriptions import monte_carlo_nd
plan = [(4, j, 20000) for j in (3, 4, 5, 6, 7, 64)] + [(5, j, 20000) for j in (4, 5, 6, 64)] + \
       [(8, j, 4000) for j in (64, 256, 1024, 4096)] + [(10, j, 2000) for j in (256, 1024, 4096, 16384)]
for n, j, S in plan:
    r = monte_carlo_nd(n, j, S)
    print(f"n={n} j={j} S={S} : toutes ess. {r['toutes']:.4f} | existe iness. {r['existe_iness']:.4f} | "
          f"constante {r['const']:.4f} | x_n iness. {r['xn_iness']:.4f} | existe entrée hors cône {r['existe_hors_cone']:.4f} | "
          f"x_n hors cône {r['xn_hors_cone']:.4f} (n^2/j = {n*n/j:.4f}) | cône moyen {r['cone_moyen']:.1f}", flush=True)
