"""Détection locale d'une parité sur trois ports, puis compilation CYC-0012."""

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0012"))
from substitution import Descripteur, compiler as compiler_historique
from substitution import conjonction, feuilles, normaliser


@dataclass(frozen=True)
class Certificat:
    interieur: tuple[int, ...]
    ports: tuple[int, ...]
    parite: int
    clauses: tuple[tuple[int, ...], ...]


def interieurs(voisins, bord, k, stats):
    """Ouvrir une branche par décision sur le plus petit voisin indécis."""
    for racine in sorted(voisins.keys() - bord):
        if k == 0:
            return
        pile = [({racine}, set(), voisins[racine])]
        while pile:
            interieur, ports, indecis = pile.pop()
            stats["etats"] += 1
            if len(indecis) > k - len(interieur) + 3 - len(ports):
                continue
            if not indecis:
                if len(ports) == 3:
                    yield tuple(sorted(interieur)), tuple(sorted(ports))
                continue
            nom = min(indecis)
            reste = indecis - {nom}
            if len(ports) < 3:
                pile.append((interieur, ports | {nom}, reste))
            if len(interieur) < k and nom > racine and nom not in bord:
                prochain = interieur | {nom}
                pile.append((prochain, ports, reste | (voisins[nom] - prochain - ports)))


def parite_projetee(interieur, ports, clauses, stats):
    """Compter chaque affectation complète testée, jusqu'au premier témoin par mot."""
    bits = {nom: 1 << i for i, nom in enumerate((*ports, *interieur))}
    masques = []
    for clause in clauses:
        positifs = sum(bits[lit] for lit in clause if lit > 0)
        negatifs = sum(bits[-lit] for lit in clause if lit < 0)
        masques.append((positifs, negatifs))

    admis = []
    for mot in range(8):
        for extension in range(1 << len(interieur)):
            valeur = mot | (extension << 3)
            stats["affectations"] += 1
            if all(valeur & pos or ~valeur & neg for pos, neg in masques):
                admis.append(mot)
                break
    if admis == [0, 3, 5, 6]:
        return 0
    if admis == [1, 2, 4, 7]:
        return 1
    return None


def balayer(clauses, bord, *, k=None):
    """Rendre (formule réécrite, certificats disjoints, compteurs du balayage)."""
    normalisees = set()
    for brute in clauses:
        brute = tuple(brute)
        if len(brute) > 3 or 0 in brute:
            raise ValueError("Une clause doit contenir au plus trois littéraux non nuls.")
        clause = normaliser(brute)
        if clause is not None:
            normalisees.add(clause)
    formule = conjonction(normalisees)
    voisins = defaultdict(set)
    incidences = defaultdict(set)
    for clause in formule:
        noms = set(map(abs, clause))
        for nom in noms:
            voisins[nom].update(noms - {nom})
            incidences[nom].add(clause)

    if k is None:
        k = max(2, len(voisins)).bit_length() - 1
    if not isinstance(k, int) or k < 0:
        raise ValueError("La limite k doit être un entier positif ou nul.")
    stats = dict(k=k, etats=0, tables=0, affectations=0,
                 candidats_positifs=0, retenus=0)
    candidats = []
    for interieur, ports in interieurs(voisins, set(bord), k, stats):
        groupe = set().union(*(incidences[nom] for nom in interieur))
        stats["tables"] += 1
        parite = parite_projetee(interieur, ports, groupe, stats)
        if parite is not None:
            candidats.append(Certificat(interieur, ports, parite, tuple(sorted(groupe))))

    stats["candidats_positifs"] = len(candidats)
    candidats.sort(key=lambda cert: (len(cert.interieur), cert.interieur))
    prises, ajouts, retenus = set(), set(), []
    for cert in candidats:
        if not prises.isdisjoint(cert.clauses):
            continue
        prises.update(cert.clauses)
        retenus.append(cert)
        for mot in range(8):
            if mot.bit_count() % 2 != cert.parite:
                clause = (-nom if mot & (1 << i) else nom
                          for i, nom in enumerate(cert.ports))
                ajouts.add(tuple(sorted(clause)))
    stats["retenus"] = len(retenus)
    return conjonction((set(formule) - prises) | ajouts), tuple(retenus), stats


def compiler(clauses, bord, *, k=None, indice=-1) -> Descripteur:
    """Conserver le bord brut et appeler le compilateur historique une seule fois."""
    bord = set(bord)
    formule, _, stats = balayer(clauses, bord, k=k)
    sortie = compiler_historique(formule, bord, indice=indice)
    sortie.stats.update(stats)
    return sortie


def compiler_noeud(clauses, plan, geo, i, *, k=None) -> Descripteur:
    locales = (clauses[j] for j in sorted(feuilles(plan, i)))
    return compiler(locales, geo.variables(geo.bords[i]), k=k, indice=i)
