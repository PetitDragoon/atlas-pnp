"""Contrôle exact du noyau de Cauchy et de la récupération d'Hermite."""

import json
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod

L = 4
M = 4
GRID = tuple(range(-L, L))
CENTERS = (-3, -1, 1, 3)
ALPHA = 8
MULTIPLICITY = 12
PRECISION = 483
DEGREE_BOUND = M * (2 * L - 1)
ONE = [Q(1)]
ZERO = [Q(0)]
BITS = (0, 1)
DENOMINATOR = prod(-q for q in GRID if q)
CONTROL = -L - Q(1, 4 * L * factorial(2 * L))


def add(left, right):
    result = [Q(0)] * max(len(left), len(right))
    for polynomial in (left, right):
        for degree, value in enumerate(polynomial):
            result[degree] += value
    return result


def multiply(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def complement(polynomial):
    return add(ONE, [-value for value in polynomial])


def evaluate(polynomial, at):
    value = Q(0)
    for coefficient in reversed(polynomial):
        value = value * at + coefficient
    return value


def kernel_polynomial(offset):
    result = [Q(1, DENOMINATOR)]
    for q in GRID:
        if q != offset:
            result = multiply(result, [-q, 1])
    return result


def network_polynomial(is_no):
    """Somme analytique des tenseurs lignes, puis des deux bits colonnes."""
    kernels = {q: kernel_polynomial(q) for q in GRID}
    total = ZERO
    for i, j in product(BITS, repeat=2):
        columns = (i, j, i, j)
        rows = []
        for x in range(M):
            z = ZERO
            for y in range(M):
                if columns[y]:
                    z = add(z, kernels[y - x])
            rows.append(z)
        term = multiply(rows[0], complement(rows[1]))
        if is_no:
            term = multiply(term, add(
                multiply(complement(rows[2]), complement(rows[3])),
                multiply(rows[2], rows[3]),
            ))
        total = add(total, term)
    return total


def direct_value(at, is_no):
    """Évaluation scalaire indépendante sur les 16 x 16 mots X,Y."""
    weights = [[Q(prod(at - q for q in GRID if q != y - x), DENOMINATOR)
                for y in range(M)] for x in range(M)]
    total = Q(0)
    for columns in product(BITS, repeat=M):
        if columns[0] != columns[2] or columns[1] != columns[3]:
            continue
        z = [sum(w * bit for w, bit in zip(row, columns)) for row in weights]
        for rows in product(BITS, repeat=M):
            if not rows[0] or rows[1] or (is_no and rows[2] != rows[3]):
                continue
            total += prod(value if bit else 1 - value for bit, value in zip(rows, z))
    return total


def taylor_jet(polynomial, center):
    """Coefficients de F(t+alpha z) à l'ordre q-1, par Horner tronqué."""
    result = [Q(0)] * MULTIPLICITY
    for coefficient in reversed(polynomial):
        for k in range(MULTIPLICITY - 1, 0, -1):
            result[k] = center * result[k] + ALPHA * result[k - 1]
        result[0] = center * result[0] + coefficient
    return result


def hermite_contribution(jet, center):
    basis = ONE
    for neighbor in CENTERS:
        if neighbor == center:
            continue
        for _ in range(MULTIPLICITY):
            basis = multiply(basis, [Q(-neighbor, center - neighbor),
                                     Q(1, center - neighbor)])
    basis_jet = taylor_jet(basis, center)
    assert basis_jet[0] == 1
    quotient = []
    for k, coefficient in enumerate(jet):
        previous = sum(basis_jet[j] * quotient[k - j] for j in range(1, k + 1))
        quotient.append(coefficient - previous)
    return basis[0] * evaluate(quotient, Q(-center, ALPHA))


def sign(value):
    return '+' if value > 0 else '-' if value < 0 else '0'


def residue(value, bits):
    assert value.denominator % 2 == 1
    modulus = 2 ** bits
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def run(is_no):
    polynomial = network_polynomial(is_no)
    for at in (*range(-4, -4 + DEGREE_BOUND + 1), CONTROL):
        assert direct_value(at, is_no) == evaluate(polynomial, at)
    contributions = []
    lifted_total = Q(0)
    nodes = []
    for center in CENTERS:
        jet = taylor_jet(polynomial, center)
        lifted_jet = [residue(value, PRECISION) for value in jet]
        contribution = hermite_contribution(jet, center)
        lifted_total += hermite_contribution(lifted_jet, center)
        nonzero = [k for k, value in enumerate(jet) if value]
        assert nonzero == [k for k, value in enumerate(lifted_jet) if value]
        nodes.append({
            "t": center,
            "jet": list(map(str, jet)),
            "support_jet": nonzero,
            "signes_jet": "".join(map(sign, jet)),
            "contribution": str(contribution),
            "signe_contribution": sign(contribution),
        })
        contributions.append(contribution)
    recovered = sum(contributions)
    assert recovered == polynomial[0] == int(not is_no)
    assert residue(lifted_total, 3) == recovered
    return {
        "coefficients_en_T_croissants": list(map(str, polynomial)),
        "degre": max(k for k, coefficient in enumerate(polynomial) if coefficient),
        "noeuds": nodes,
        "support_contributions": [t for t, c in zip(CENTERS, contributions) if c],
        "signes_contributions": "".join(map(sign, contributions)),
        "somme_Hermite": str(recovered),
        "somme_Hermite_depuis_jets_mod_2_p_t_reduite_mod_8": residue(lifted_total, 3),
        "facteur_variables_absentes": 2 if is_no else 1,
        "compte_declare": str(recovered * (2 if is_no else 1)),
        "valeur_controle": str(evaluate(polynomial, CONTROL)),
    }


def main():
    yes = run(False)
    no = run(True)
    observations = {}
    weights = [[evaluate(kernel_polynomial(y - x), CONTROL)
                for y in range(M)] for x in range(M)]
    assert all(min(row) > 0 and sum(row) < 1 for row in weights)
    observations["controle_reel_poids_strictement_positifs"] = True
    observations["controle_reel_sommes_lignes_inferieures_a_un"] = True
    for field in ("support_jet", "signes_jet"):
        observations["collision_" + field] = (
            [n[field] for n in yes["noeuds"]] == [n[field] for n in no["noeuds"]]
        )
    for field in ("support_contributions", "signes_contributions"):
        observations["collision_" + field] = yes[field] == no[field]
    results = {
        "parametres": {"M": M, "L": L, "a": 2, "u": 1, "h": MULTIPLICITY,
                       "q_t": MULTIPLICITY, "alpha": ALPHA, "P_0": 3,
                       "p_t": PRECISION, "T_controle": str(CONTROL)},
        "verification_polynomiale": {"borne_degre": DEGREE_BOUND,
                                     "entiers_distincts": [-4, 24],
                                     "points_rationnels_supplementaires": 1},
        "OUI": yes, "NON": no, "comparaison": observations,
    }
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
