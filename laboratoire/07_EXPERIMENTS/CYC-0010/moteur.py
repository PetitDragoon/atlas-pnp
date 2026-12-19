"""Support exact d'un bloc par lecture anticipée, ou refus avec témoin."""

from dataclasses import asdict, dataclass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0008"))
from fusion import Refus, Travail, conjonction, normaliser, projeter

Clause = tuple[int, ...]
Equation = tuple[tuple[int, ...], int]
Branche = tuple[Equation, ...]


@dataclass
class Descripteur:
    statut: str
    branches: tuple[Branche, ...]
    visibles: tuple[Clause, ...]
    stats: dict[str, int]
    motif: dict | None = None

    def accepte(self, vrais: set[int]) -> bool:
        """Évaluer un descripteur sur l'ensemble des noms de bord vrais."""
        if self.statut == "refus":
            raise ValueError("Le support de ce nœud est indéterminé.")
        for clause in self.visibles:
            if not any((abs(lit) in vrais) == (lit > 0) for lit in clause):
                return False
        return any(
            all(sum(nom in vrais for nom in noms) % 2 == rhs for noms, rhs in branche)
            for branche in self.branches
        )


def extraire_paquets(formule, bits):
    groupes = {}
    for clause in formule:
        noms = tuple(sorted(abs(lit) for lit in clause))
        # Une clause interdit le mot qui vaut un sur ses littéraux négatifs.
        parite_interdite = sum(lit < 0 for lit in clause) % 2
        groupes.setdefault((noms, parite_interdite), []).append(clause)

    lignes, residuelles = [], []
    for (noms, parite_interdite), clauses in sorted(groupes.items()):
        if len(clauses) == 1 << (len(noms) - 1):
            # Le bit zéro est le second membre. Les autres bits codent les noms.
            lignes.append(sum(bits[nom] for nom in noms) | (1 - parite_interdite))
        else:
            residuelles.extend(clauses)
    return lignes, residuelles


def projection_affine(lignes, oublies, stats, *, canonique=False):
    """Chaque pivot privé peut être satisfait par choix de cette variable."""
    pivots_prives, pivots_gardes = {}, {}
    for ligne in lignes:
        while ligne > 1:
            prives = ligne & oublies
            base = pivots_prives if prives else pivots_gardes
            pivot = (prives or ligne).bit_length() - 1
            if pivot not in base:
                base[pivot] = ligne
                break
            ligne ^= base[pivot]
            stats["xor_lignes"] += 1
        if ligne == 1:
            return None

    if canonique:
        # Éliminer les pivots inférieurs des lignes supérieures, dans cet ordre.
        pivots = sorted(pivots_gardes)
        for i, bas in enumerate(pivots):
            for haut in pivots[i + 1:]:
                if pivots_gardes[haut] & (1 << bas):
                    pivots_gardes[haut] ^= pivots_gardes[bas]
                    stats["xor_lignes"] += 1
    return tuple(pivots_gardes.values())


def decoder(lignes, noms):
    equations = []
    for ligne in lignes:
        masque = ligne >> 1
        termes = []
        while masque:
            bit = masque & -masque
            termes.append(noms[bit.bit_length() - 1])
            masque ^= bit
        equations.append((tuple(termes), ligne & 1))
    return tuple(sorted(equations))


def compiler(clauses_locales, bord, *, indice=-1) -> Descripteur:
    bord = set(bord)
    clauses = set()
    lectures = 0
    for brute in clauses_locales:
        lectures += 1
        if len(brute) > 3 or 0 in brute:
            raise ValueError("Une clause doit contenir au plus trois littéraux non nuls.")
        clause = normaliser(brute)
        if clause is not None:
            clauses.add(clause)

    stats = dict(clauses_lues=lectures, paquets=0, xor_lignes=0, clauses_mixtes=0,
                 variables_pures=0, paires_resolution=0)
    if () in clauses:
        return Descripteur("affine", (), (), stats)
    formule = conjonction(clauses)
    noms = sorted({abs(lit) for clause in formule for lit in clause})
    bits = {nom: 1 << (i + 1) for i, nom in enumerate(noms)}
    prives = set(noms) - bord
    masque_prive = sum(bits[nom] for nom in prives)
    lignes, residuelles = extraire_paquets(formule, bits)
    stats["paquets"] = len(lignes)

    while True:
        signes = {lit for clause in residuelles for lit in clause}
        variables_residuelles = {abs(lit) for lit in signes}
        masque_residuel = sum(bits[nom] for nom in variables_residuelles)
        lignes = projection_affine(lignes, masque_prive & ~masque_residuel, stats)
        if lignes is None:
            return Descripteur("affine", (), (), stats)
        masque_equations = 0
        for ligne in lignes:
            masque_equations |= ligne
        purs = {lit for lit in signes if abs(lit) in prives and -lit not in signes
                and not bits[abs(lit)] & masque_equations}
        if not purs:
            break
        stats["variables_pures"] += len(purs)
        residuelles = [clause for clause in residuelles if purs.isdisjoint(clause)]

    visibles = tuple(sorted(c for c in residuelles if all(abs(lit) in bord for lit in c)))
    mixtes = [c for c in residuelles if any(abs(lit) in prives for lit in c)]
    stats["clauses_mixtes"] = len(mixtes)
    if len(mixtes) > 1:
        travail = Travail()
        sortie = projeter(formule, prives, indice, travail)
        stats["paires_resolution"] = travail.paires
        if isinstance(sortie, Refus):
            motif = {"clauses_mixtes": len(mixtes), "resolution": asdict(sortie)}
            return Descripteur("refus", (), (), stats, motif)
        return Descripteur("cnf", ((),), sortie, stats)

    branches = set()
    for lit in mixtes[0] if mixtes else (None,):
        contraintes = lignes if lit is None else (*lignes, bits[abs(lit)] | int(lit > 0))
        projetee = projection_affine(contraintes, masque_prive, stats, canonique=True)
        if projetee is not None:
            branche = decoder(projetee, noms)
            if not branche:
                return Descripteur("affine", ((),), visibles, stats)
            branches.add(branche)
    return Descripteur("affine", tuple(sorted(branches)), visibles, stats)


def compiler_noeud(clauses, plan, geo, i) -> Descripteur:
    """Lire chaque occurrence du sous-arbre, sans compiler les descendants."""
    def feuilles():
        pile = [i]
        while pile:
            gauche, droite = plan.noeuds[pile.pop()]
            if gauche == -1:
                yield clauses[droite]
            else:
                pile.extend((droite, gauche))

    return compiler(feuilles(), geo.variables(geo.bords[i]), indice=i)
