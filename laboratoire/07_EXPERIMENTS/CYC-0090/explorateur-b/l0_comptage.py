"""L0 : compter les termes elementaires a un scalaire pres, par la definition
de l'enonce et par la parametrisation rapide, et comparer a la formule des
etats stabilisateurs 2^n prod_{k=1}^n (2^k+1) (reels : 2^n prod_{k=0}^{n-1}(2^k+1))."""
import time
from stab import (stabilizer_states, stabilizer_states_by_definition,
                  expected_count)

for n in range(1, 5):
    for real in (False, True):
        t = time.time()
        fast = set(stabilizer_states(n, real))
        if n <= 4:
            slow = stabilizer_states_by_definition(n, real)
            same = (fast == slow)
        else:
            slow, same = None, "non teste"
        print(f"n={n} {'reel ' if real else 'compl'} : parametrise {len(fast)}, "
              f"definition {len(slow) if slow is not None else '-'}, "
              f"formule {expected_count(n, real)}, ensembles egaux : {same}, "
              f"{time.time() - t:.1f} s", flush=True)
