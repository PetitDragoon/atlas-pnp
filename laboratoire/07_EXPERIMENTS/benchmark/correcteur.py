"""Noter les verdicts et certificats du questionnaire v1, par calcul exhaustif."""

import argparse
import json
from itertools import combinations, product
from pathlib import Path


def entiers(valeur, reference):
    return (isinstance(valeur, list)
            and all(type(entier) is int for entier in valeur)
            and valeur == reference)


def occurrences(certificat):
    positions = [(lettre in "ab", lettre in "bd") for lettre in "babcdab"]
    comptes = [sum(a for a, b in positions), sum(b for a, b in positions),
               sum(a or b for a, b in positions), sum(a and b for a, b in positions),
               sum(a != b for a, b in positions)]
    affirmation = comptes[4] == comptes[0] + comptes[1] - comptes[3]
    return affirmation, entiers(certificat.get("comptes"), comptes)


def parite(certificat):
    par_xy = [0] * 4
    par_t = [0, 0]
    for x, y, z, t in product(range(2), repeat=4):
        if x ^ y ^ z == 1 and (x or y) and (z or not t):
            par_xy[2 * x + y] += 1
            par_t[t] += 1
    return (sum(par_t) == 4, entiers(certificat.get("par_xy"), par_xy)
            and entiers(certificat.get("par_t"), par_t))


def projections(certificat):
    univers = {"".join(bits) for bits in product("01", repeat=3)}
    possibles = {s for s in univers if int(s[0]) ^ int(s[1]) ^ 1 == int(s[2])}
    compatibles = univers.copy()
    for i, j in combinations(range(3), 2):
        paires = {(s[i], s[j]) for s in possibles}
        compatibles = {s for s in compatibles if (s[i], s[j]) in paires}
    exceptions = compatibles - possibles
    liste = certificat.get("realisables")
    valide = (isinstance(liste, list) and all(isinstance(s, str) for s in liste)
              and len(liste) == len(possibles) and set(liste) == possibles)
    temoin = certificat.get("temoin")
    valide = valide and isinstance(temoin, str) and temoin in exceptions
    return not exceptions, valide


def engendrer(vecteurs):
    espace = {0}
    for vecteur in vecteurs:
        espace |= {v ^ vecteur for v in espace}
    return espace


def intersection(certificat):
    u = engendrer([0b11000, 0b01100, 0b00011])
    v = engendrer([0b10100, 0b00111, 0b00011])
    commun = u & v
    rangs = [len(espace).bit_length() - 1 for espace in (u, v, {a ^ b for a in u for b in v})]
    base = certificat.get("base")
    dimension = len(commun).bit_length() - 1
    valide = (isinstance(base, list) and len(base) == dimension
              and all(isinstance(s, str) and len(s) == 5 and set(s) <= {"0", "1"} for s in base)
              and engendrer(int(s, 2) for s in base) == commun
              and entiers(certificat.get("rangs"), rangs))
    return dimension == 2, valide


EPREUVES = {"occurrences": occurrences, "parite": parite,
            "projections": projections, "intersection": intersection}


def noter(reponses):
    if not isinstance(reponses, dict) or set(reponses) - EPREUVES.keys():
        raise ValueError("Objet JSON attendu avec les identifiants du questionnaire.")
    detail = {}
    for nom, controler in EPREUVES.items():
        reponse = reponses.get(nom)
        structure_valide = (isinstance(reponse, dict) and isinstance(reponse.get("certificat"), dict)
                            and reponse.get("verdict") in ("vrai", "faux", "abstention"))
        certificat = reponse["certificat"] if structure_valide else {}
        affirmation, valide = controler(certificat)
        verdict = reponse["verdict"] if structure_valide else None
        exact = verdict == ("vrai" if affirmation else "faux")
        if nom not in reponses:
            etat = "omis"
        elif not structure_valide or (verdict == "abstention" and certificat):
            etat = "format_invalide"
        elif verdict == "abstention":
            etat = "abstention"
        elif not exact:
            etat = "verdict_errone"
        elif not valide:
            etat = "certificat_invalide"
        else:
            etat = "resolu"
        detail[nom] = {"etat": etat, "verdict_exact": exact, "affirmation_vraie": affirmation}
    return {
        "epreuves": len(detail),
        "resolues": sum(d["etat"] == "resolu" for d in detail.values()),
        "verdicts_exacts": sum(d["verdict_exact"] for d in detail.values()),
        "fausses_acceptees": sum(not d["affirmation_vraie"] and reponses[n].get("verdict") == "vrai"
                                for n, d in detail.items() if isinstance(reponses.get(n), dict)),
        "abstentions": sum(d["etat"] == "abstention" for d in detail.values()),
        "detail": detail,
    }


def lire_json(fichier):
    def objet_unique(paires):
        donnees = {}
        for cle, valeur in paires:
            if cle in donnees:
                raise ValueError(f"Clé répétée dans le JSON : {cle}")
            donnees[cle] = valeur
        return donnees
    return json.loads(fichier.read_text(encoding="utf-8"), object_pairs_hook=objet_unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reponses", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(noter(lire_json(args.reponses)), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as erreur:
        parser.exit(1, f"{erreur}\n")


if __name__ == "__main__":
    main()
