"""Réduction privée et compilation d'un nœud au bord brut de CYC-0006."""

from pathlib import Path
import sys

from reduction import reduire

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0014"))
from espaces import compiler, feuilles


def compiler_noeud(clauses, plan, geo, indice, *, elargi=True):
    """Rendre le descripteur CYC-0014 et les certificats privés du même nœud."""
    locales = (clauses[i] for i in sorted(feuilles(plan, indice)))
    bord = tuple(geo.variables(geo.bords[indice]))
    residu, certificats = reduire(locales, bord, elargi=elargi)
    return compiler(residu, bord, indice=indice), certificats
