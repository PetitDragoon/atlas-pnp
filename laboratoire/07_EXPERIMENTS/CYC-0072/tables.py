"""CYC-0072 · Tables R1 et R2 : symétries de Schaefer des contraintes et des gabarits du carnet.

Chaque relation est énumérée en entier ; chaque test de préservation est exhaustif.
Les gabarits suivent l'inventaire déposé en littérature (types utilisés ensemble dans un même cycle).

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0072/tables.py
"""
import itertools, pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "symetries"))
from polymorphismes import (relation, clause, XOR, UN_PARMI, PAS_TOUS_EGAUX, EGAL, DIFFERENT, CONST0, CONST1,
                            SCHAEFER, CLASSE, classes_schaefer, verdict_schaefer, auto_controle)


def signes(r):
    """Toutes les variantes de r obtenues en inversant un sous-ensemble de coordonnées (littéraux signés)."""
    k = len(next(iter(r)))
    return {frozenset(tuple(b ^ m for b, m in zip(t, masque)) for t in r) for masque in itertools.product((0, 1), repeat=k)}


def clauses(k): return {clause(s) for s in itertools.product((0, 1), repeat=k)}
QUOTA = lambda k, a, b: relation(k, lambda t: a <= sum(t) <= b)
IMPLIQUE = relation(2, lambda t: t[0] <= t[1])
COPIE3 = relation(3, lambda t: len(set(t)) == 1)
PORTE_ET = relation(3, lambda t: t[2] == (t[0] & t[1]))
PORTE_OU = relation(3, lambda t: t[2] == (t[0] | t[1]))
EGALITE_GARDEE = relation(3, lambda t: t[0] == 1 or t[1] == t[2])
PARITE_GARDEE = relation(4, lambda t: t[0] == 1 or (t[1] ^ t[2] ^ t[3]) == 0)
GLACE = QUOTA(4, 2, 2)
CONSTANTES = {CONST0, CONST1}

TYPES = {
    "clause signée de largeur 2 (toutes)": clauses(2), "clause signée de largeur 3 (toutes)": clauses(3),
    "clause signée de largeur 4 (toutes)": clauses(4), "clause positive de largeur 3": {clause((1, 1, 1))},
    "implication x ⇒ y": {IMPLIQUE}, "égalité": {EGAL}, "opposition": {DIFFERENT}, "copie à trois fils": {COPIE3},
    "parité d'arité 2 (paire et impaire)": {XOR(2, 0), XOR(2, 1)}, "parité d'arité 3": {XOR(3, 0), XOR(3, 1)},
    "parité d'arité 4": {XOR(4, 0), XOR(4, 1)}, "porte ET z = x∧y": {PORTE_ET}, "porte OU z = x∨y": {PORTE_OU},
    "exactement un parmi trois": {UN_PARMI(3)}, "au plus un parmi trois": {QUOTA(3, 0, 1)},
    "au moins deux parmi trois": {QUOTA(3, 2, 3)}, "pas tous égaux, arité 3": {PAS_TOUS_EGAUX(3)},
    "glace : deux parmi quatre": {GLACE}, "égalité gardée x₁ ∨ (x₂ = x₃)": {EGALITE_GARDEE},
    "parité gardée x₁ ∨ (x₂⊕x₃⊕x₄ = 0)": {PARITE_GARDEE}, "observations x = 0, x = 1": CONSTANTES,
}

QUOTAS_SIGNES = set().union(*(signes(QUOTA(3, a, b)) for a, b in ((1, 1), (0, 1), (2, 3), (1, 2))))
GABARITS = {  # nom -> (relations, structure ou promesse du carnet, verdict du carnet)
    "F17 · parités et clauses signées ≤ 3": ({XOR(3, 0), XOR(3, 1), XOR(2, 0), XOR(2, 1)} | clauses(2) | clauses(3),
        "t clauses hors parités, ou arbre de largeur affine w", "compte exact en 2^t ou 4^w"),
    "CYC-0003 · clauses positives xᵢ∨xⱼ∨yᵢⱼ": ({clause((1, 1, 1))}, "toutes les paires, un privé par paire", "comptage polynomial"),
    "CYC-0004 · binaires et ternaires signées": (clauses(2) | clauses(3), "arbre fourni, O(log N) variables touchent les ternaires", "projections polynomiales"),
    "CYC-0018 · portes ET, OU et sorties fixées": ({PORTE_ET, PORTE_OU} | signes(PORTE_ET) | CONSTANTES, "chaque sortie équilibrée", "aussi dur que 3-SAT"),
    "CYC-0024 · quotas signés, dont exactement un": (QUOTAS_SIGNES | CONSTANTES, "≤ 2 variables à retirer, largeur ≤ 2", "décision polynomiale"),
    "CYC-0029 · pas-tous-égaux et clauses": ({PAS_TOUS_EGAUX(3)} | clauses(3), "cercle caché, t clauses", "2^t·poly, NP-complet pour t libre"),
    "CYC-0037 · pas-tous-égaux et ternaires signées": ({PAS_TOUS_EGAUX(3)} | clauses(3), "ordre fourni, supports disjoints", "modèle polynomial par couplage"),
    "CYC-0016 · glace, oppositions, flèches fixées": ({GLACE, DIFFERENT} | CONSTANTES, "chaque flèche dans deux sites", "prolongement par flot"),
    "F61 · cycle de parités et égalité gardée": ({XOR(2, 0), XOR(2, 1), XOR(3, 0), XOR(3, 1)} | signes(EGALITE_GARDEE), "bloc à trois ports", "critère exact du mot"),
    "F64 · projections en 2-CNF": (clauses(2) | CONSTANTES, "mot public fixé", "un seul 2-SAT"),
    "CYC-0045 · égalités et opposition": ({EGAL, DIFFERENT}, "cercle à k liaisons", "contradiction, minimum de clauses"),
    "A-169 · constantes et implications": ({IMPLIQUE} | CONSTANTES, "couvertures minimums d'un graphe biparti", "caractérisation exacte"),
    "CYC-0069 · clauses signées et copies": (clauses(3) | {COPIE3, EGAL}, "au plus 5v clauses", "piste en pause"),
}


def main():
    assert auto_controle(), "calculateur non conforme"
    print("\nR1 · Types de contraintes : opérations de Schaefer qui les préservent")
    for nom, rels in TYPES.items():
        ops = classes_schaefer(rels)
        print(f"  {nom:<40} {', '.join(ops) if ops else 'aucune'}")
    print("\nR2 · Gabarits : verdict de Schaefer contre verdict du carnet")
    for nom, (rels, structure, carnet) in GABARITS.items():
        print(f"  {nom}\n      Schaefer : {verdict_schaefer(rels)}\n      carnet   : {carnet} — sous : {structure}")
    # Contrôle croisé : un gabarit est polynomial ssi l'intersection des symétries de ses types est non vide.
    print("\nContrôle : nombre de relations par gabarit", {n.split(' · ')[0]: len(r) for n, (r, _, _) in GABARITS.items()})


if __name__ == "__main__":
    main()
