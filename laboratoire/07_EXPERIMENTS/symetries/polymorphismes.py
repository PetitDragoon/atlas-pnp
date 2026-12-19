"""Calculateur de symétries (polymorphismes) pour des contraintes booléennes.

Une relation est un ensemble de tuples de bits. Une opération f à n arguments est un polymorphisme
de R vers R' si, pour tous tuples t1..tn de R, le tuple obtenu en appliquant f coordonnée par
coordonnée appartient à R'. Avec R' = R, c'est la notion du théorème de Schaefer ; avec R ⊆ R'
distinctes, c'est celle des problèmes de contraintes à promesse.

Ce module ne démontre rien de général : il énumère exhaustivement, pour de petites arités.

    python3 -B laboratoire/07_EXPERIMENTS/symetries/polymorphismes.py        # auto-contrôle
"""
import itertools

# --- Relations usuelles ---------------------------------------------------------------------

def relation(arite, predicat):
    return frozenset(t for t in itertools.product((0, 1), repeat=arite) if predicat(t))


def clause(signes):
    """Clause : signes[i] = 1 pour un littéral positif, 0 pour un littéral négatif."""
    return relation(len(signes), lambda t: any(b == s for b, s in zip(t, signes)))


XOR = lambda k, b: relation(k, lambda t: sum(t) % 2 == b)
UN_PARMI = lambda k: relation(k, lambda t: sum(t) == 1)
PAS_TOUS_EGAUX = lambda k: relation(k, lambda t: 0 < sum(t) < k)
EGAL = relation(2, lambda t: t[0] == t[1])
DIFFERENT = relation(2, lambda t: t[0] != t[1])
CONST0, CONST1 = frozenset({(0,)}), frozenset({(1,)})

# --- Opérations -----------------------------------------------------------------------------

SCHAEFER = {
    "constante 0": (1, lambda x: 0),
    "constante 1": (1, lambda x: 1),
    "ET": (2, lambda x, y: x & y),
    "OU": (2, lambda x, y: x | y),
    "majorité": (3, lambda x, y, z: int(x + y + z >= 2)),
    "minorité": (3, lambda x, y, z: x ^ y ^ z),
}
CLASSE = {"constante 0": "0-valide", "constante 1": "1-valide", "ET": "Horn", "OU": "dual-Horn",
          "majorité": "bijonctif", "minorité": "affine"}


def preserve(f, n, depart, arrivee=None):
    """f, d'arité n, envoie-t-elle tout n-uplet de tuples de `depart` dans `arrivee` ?"""
    arrivee = depart if arrivee is None else arrivee
    return all(tuple(f(*col) for col in zip(*ts)) in arrivee for ts in itertools.product(depart, repeat=n))


def classes_schaefer(gabarit):
    """Opérations de Schaefer qui préservent TOUTES les relations du gabarit."""
    return [nom for nom, (n, f) in SCHAEFER.items() if all(preserve(f, n, r) for r in gabarit)]


def verdict_schaefer(gabarit):
    ops = classes_schaefer(gabarit)
    return ("polynomial : " + ", ".join(CLASSE[o] for o in ops)) if ops else "NP-complet (aucune des six symétries)"

# --- Polymorphismes d'un gabarit à promesse, par énumération ---------------------------------

def polymorphismes(paires, n):
    """Toutes les fonctions {0,1}^n -> {0,1} qui envoient chaque relation de départ dans sa relation d'arrivée.
    `paires` : liste de couples (R, R'). Énumération des 2^(2^n) tables : n ≤ 4 en pratique."""
    points = list(itertools.product((0, 1), repeat=n)); trouves = []
    for bits in itertools.product((0, 1), repeat=len(points)):
        table = dict(zip(points, bits)); f = lambda *x, t=table: t[x]
        if all(preserve(f, n, r, rp) for r, rp in paires):
            trouves.append(bits)
    return points, trouves


def decrire(points, bits):
    """Nom d'une fonction si elle appartient à une famille usuelle."""
    n = len(points[0]); v = dict(zip(points, bits))
    if len(set(bits)) == 1: return f"constante {bits[0]}"
    for i in range(n):
        if all(v[p] == p[i] for p in points): return f"projection {i + 1}"
        if all(v[p] == 1 - p[i] for p in points): return f"négation de la projection {i + 1}"
    if all(v[p] == min(p) for p in points): return "ET"
    if all(v[p] == max(p) for p in points): return "OU"
    if all(v[p] == sum(p) % 2 for p in points): return "parité"
    if n % 2 == 1 and all(v[p] == int(2 * sum(p) > n) for p in points): return "majorité"
    if n % 2 == 1 and all(v[p] == int(sum(b if i % 2 == 0 else -b for i, b in enumerate(p)) > 0) for p in points):
        return "seuil alterné"
    essentiels = [i for i in range(n) if any(v[p] != v[p[:i] + (1 - p[i],) + p[i + 1:]] for p in points)]
    return f"autre, {len(essentiels)} argument(s) essentiel(s)"


def resume_polymorphismes(paires, n):
    points, fs = polymorphismes(paires, n); compte = {}
    for bits in fs:
        nom = decrire(points, bits); nom = "projection" if nom.startswith("projection") else nom
        compte[nom] = compte.get(nom, 0) + 1
    return len(fs), dict(sorted(compte.items(), key=lambda kv: -kv[1]))

# --- Auto-contrôle sur des cas connus --------------------------------------------------------

def auto_controle():
    trois_sat = [clause(s) for s in itertools.product((0, 1), repeat=3)]
    deux_sat = [clause(s) for s in itertools.product((0, 1), repeat=2)]
    horn = [clause((0, 0, 1)), clause((0, 0)), clause((1,)), clause((0,))]
    attendus = [
        ("3-SAT", trois_sat, []), ("2-SAT", deux_sat, ["majorité"]),
        ("parités d'arité 3", [XOR(3, 0), XOR(3, 1)], ["minorité"]),
        ("clauses de Horn", horn, ["ET"]),
        ("un parmi trois", [UN_PARMI(3)], []), ("pas tous égaux", [PAS_TOUS_EGAUX(3)], []),
        ("égalité seule", [EGAL], list(SCHAEFER)),
    ]
    ok = True
    for nom, gabarit, attendu in attendus:
        obtenu = classes_schaefer(gabarit); bon = sorted(obtenu) == sorted(attendu); ok &= bon
        print(f"  {'OK ' if bon else 'ÉCART'} {nom:<20} {verdict_schaefer(gabarit)}")
    # Cas à promesse connu : « un parmi trois » contre « pas tous égaux » admet le seuil alterné, pas la parité.
    seuil = lambda x, y, z: int(x - y + z > 0); parite = lambda x, y, z: x ^ y ^ z
    a = preserve(seuil, 3, UN_PARMI(3), PAS_TOUS_EGAUX(3)); b = preserve(parite, 3, UN_PARMI(3), PAS_TOUS_EGAUX(3))
    print(f"  {'OK ' if a and not b else 'ÉCART'} promesse un-parmi-trois → pas-tous-égaux : seuil alterné {a}, parité {b}")
    total, familles = resume_polymorphismes([(UN_PARMI(3), PAS_TOUS_EGAUX(3))], 3)
    print(f"      polymorphismes ternaires de ce gabarit à promesse : {total} · {familles}")
    return ok and a and not b


if __name__ == "__main__":
    print("Auto-contrôle du calculateur de symétries")
    print("Résultat :", "conforme aux cas connus" if auto_controle() else "ÉCART — ne pas utiliser")
