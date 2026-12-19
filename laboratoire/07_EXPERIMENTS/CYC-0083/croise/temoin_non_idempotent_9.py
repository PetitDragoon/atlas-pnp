"""CYC-0083, calculateur : contrôle, par le code de controle_croise.py (méthode exhaustive du milieu),
du témoin non idempotent d'arité 9 décrit par l'explorateur C, relu sur sa définition en mots :
f(x) = 1 si |x| <= 3, ou si |x| = 4 et x n'est pas une rotation de 100111000, ou si x est une
rotation de 111011000 ; f(x) = 0 sinon. Usage : python3 -B temoin_non_idempotent_9.py"""
import pathlib
src = (pathlib.Path(__file__).with_name("controle_croise.py")).read_text().rsplit("\nmain()", 1)[0]
exec(src)
n = 9; M = (1 << n) - 1
def rotations(s):
    return {int((s[i:] + s[:i])[::-1], 2) for i in range(n)}
R4, R5 = rotations("100111000"), rotations("111011000")
def f(x):
    w = bin(x).count("1")
    return 1 if (w <= 3 or (w == 4 and x not in R4) or x in R5) else 0
ok_pc, nb = plie_cyclique(n, f, True, None)
v, _ = violations_exhaustif(n, f)
print(f"f(0) = {f(0)}, f(1...1) = {f(M)} ; pliée et cyclique (exhaustif) : {ok_pc} ; "
      f"matrices violées sur 6^9 : {v}")
print("TEMOIN NON IDEMPOTENT VERIFIE" if ok_pc and v == 0 and (f(0), f(M)) == (1, 0) else "ECHEC")
