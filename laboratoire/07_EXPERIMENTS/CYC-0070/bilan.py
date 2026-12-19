"""Récapitule le dénominateur, les raccords de préparation et les sorties par groupe."""

from collections import Counter, defaultdict
import json
from pathlib import Path

from verifier_detours import lire_jsonl


def bilan(profils):
    groupes = defaultdict(Counter)
    for profil in profils:
        j = profil["jonctions_bits"]
        famille = ("commune" if profil["colonnes"][0] else "échangée",
                   "opposées" if j in (5,10) else "voisines")
        secteurs = profil["secteurs"]
        groupe = groupes[famille]
        groupe["profils"] += 1
        groupe["profils_avec_reste_de_preparation"] += any(s["classes_sans_ancre"] for s in secteurs)
        for s in secteurs:
            groupe.update({k:n for k,n in s.items() if k!="bits_fixes"})
    return {" / ".join(cle): dict(g) for cle,g in sorted(groupes.items())}


if __name__ == "__main__":
    chemin = Path(__file__).resolve().parents[1] / "RESULTS/CYC-0070-profils.jsonl"
    print(json.dumps(bilan(lire_jsonl(chemin)), indent=2, ensure_ascii=False))
