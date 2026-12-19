"""Lance les estimations Monte-Carlo de descriptions.py (graine fixée)."""
from descriptions import monte_carlo
plan = [(4, j, 20000) for j in (3, 4, 5, 6, 7, 16, 64)] + \
       [(5, j, 20000) for j in (4, 5, 6, 16, 64)] + \
       [(8, j, 4000) for j in (16, 64, 256, 1024)] + \
       [(10, j, 2000) for j in (64, 256, 1024, 4096)]
for n, j, S in plan:
    r = monte_carlo(n, j, S)
    print(f"n={n} j={j} S={S} : toutes ess. {r['toutes']:.4f} | existe iness. {r['existe_iness']:.4f} | "
          f"x_n iness. {r['xn_iness']:.4f} | existe entrée hors cône {r['existe_hors_cone']:.4f} | "
          f"x_n hors cône {r['xn_hors_cone']:.4f} | cône moyen {r['cone_moyen']:.1f}", flush=True)
