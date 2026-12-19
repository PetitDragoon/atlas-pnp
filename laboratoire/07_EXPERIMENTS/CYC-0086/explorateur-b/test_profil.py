"""Contrôle de Profil : pi_a(anf(e)) = pi(e o tau_a), et pi = définition a_S = xor_{T sub S} F(1_T)."""
import random
from moteur import Profil
for n in (3, 4, 5):
    P = Profil(n); N = 1 << n
    for _ in range(300):
        e = random.getrandbits(N)
        a = random.randrange(N)
        et = 0
        for x in range(N):
            if (e >> (x ^ a)) & 1:
                et |= 1 << x
        direct = 0
        for i, S in enumerate(P.mons):
            s = 0
            T = S
            while True:
                s ^= (et >> T) & 1
                if T == 0: break
                T = (T - 1) & S
            direct |= s << i
        assert P.pi_a(a, P.anf(e)) == direct
        # pi ne dépend que de la restriction à la boule B(a,3) (vue locale)
        boule = [x for x in range(N) if bin(x ^ a).count('1') <= 3]
        e2 = e
        for x in range(N):
            if x not in boule and random.random() < 0.5:
                e2 ^= 1 << x
        assert P.pi_a(a, P.anf(e2)) == direct
print("Profil : 900 controles, translations et vue locale OK")
