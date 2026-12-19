"""Contrôle supplémentaire du format DENSE sur l'arbre exact du sélecteur figé."""

from dataclasses import asdict, dataclass
from math import comb
import json

from campagne import generer, transformer
from executer import fusion_dense, geometrie, table_feuille
from regle import selectionner
from temoin import parites


@dataclass
class Support:
    bord: int
    table: bytearray | None  # None accepte toute affectation de ce bord précis.

    def dense(self) -> bytearray:
        if self.table is None:
            return bytearray([1]) * (1 << self.bord.bit_count())
        return self.table


@dataclass
class Mesure:
    inspections: int = 0  # Affectations visitées par les feuilles et fusions exhaustives.
    cellules_table_max: int = 0
    fusions_deux_universels: int = 0
    fusions_mixtes: int = 0
    noeuds_compares: int = 0
    verdict: bool | None = None
    arret: str | None = None


def controler(clauses, plan, geo, *, comparer=False):
    if plan.format != "dense":
        raise ValueError("Ce contrôle concerne les plans DENSE.")
    actifs, reference = {}, {}
    mesure = Mesure()
    for i, (g, d) in enumerate(plan.noeuds):
        domaine, bord = geo.domaines[i], geo.bords[i]
        table = None
        if g == -1:
            table = table_feuille(clauses[d], geo, domaine, bord)
        else:
            gauche, droite = actifs.pop(g), actifs.pop(d)
            bords = gauche.bord, droite.bord, bord
            if gauche.table is None and droite.table is None:
                # Tout mot du parent s'étend à l'union. Les deux témoins
                # intérieurs se recollent car les variables communes sont au bord.
                mesure.fusions_deux_universels += 1
            else:
                mixte = gauche.table is None or droite.table is None
                # Un drapeau ne sera matérialisé que sur une petite union.
                plafond = 12 if mixte else 16
                if domaine.bit_count() > plafond:
                    mesure.arret = (f"hors plafond du test au nœud {i}, "
                                    f"union de {domaine.bit_count()} variables, plafond {plafond}")
                    return mesure
                mesure.fusions_mixtes += int(mixte)
                a, b = gauche.dense(), droite.dense()
                mesure.cellules_table_max = max(mesure.cellules_table_max, len(a), len(b))
                table = fusion_dense(a, b, bords, domaine)
        if table is not None:
            mesure.inspections += 1 << domaine.bit_count()
            mesure.cellules_table_max = max(mesure.cellules_table_max, len(table))
            if all(table):
                table = None
        support = Support(bord, table)
        actifs[i] = support
        if comparer:
            # Rejouer le moteur DENSE sans compression sur le même postordre.
            if g == -1:
                attendue = table_feuille(clauses[d], geo, domaine, bord)
            else:
                attendue = fusion_dense(reference.pop(g), reference.pop(d),
                                        (geo.bords[g], geo.bords[d], bord), domaine)
            assert support.dense() == attendue, ("désaccord de support", i)
            reference[i] = attendue
            mesure.noeuds_compares += 1
    mesure.verdict = plan.racine is None or bool(actifs[plan.racine].dense()[0])
    return mesure


def enfant_triplets(clauses, plan, geo):
    """Vérifier les deux enfants du premier bucket sur les triplets positifs."""
    pivot = plan.ordre[0]
    n = len(geo.noms)
    cible = comb(n - 1, 2)
    comptes = []
    for g, d in plan.noeuds:
        if g == -1:
            comptes.append((1, int(pivot in clauses[d])))
            continue
        compte = tuple(a + b for a, b in zip(comptes[g], comptes[d]))
        comptes.append(compte)
        if compte == (cible, cible):
            fils = max((g, d), key=lambda i: comptes[i][0])
            taille = comptes[fils][0]
            assert 2 * taille >= cible
            assert all(geo.bords[i] == geo.dedans[i] for i in (g, d))
            # Un mot tout à zéro échoue, un mot tout à un réussit. Chaque
            # clause contient le pivot et une paire distincte d'autres variables.
            largeur = geo.bords[fils].bit_count()
            assert comb(largeur - 1, 2) >= taille
            largeur_gauche = geo.bords[g].bit_count()
            if n >= 5:
                assert largeur_gauche == n
            return dict(clauses_enfant=taille, bord_enfant=largeur,
                        cellules_non_constantes=1 << largeur,
                        clauses_gauche=comptes[g][0], bord_gauche=largeur_gauche,
                        cellules_non_constantes_gauche=1 << largeur_gauche)
    raise AssertionError("Le premier bucket n'a pas été retrouvé.")


def campagne():
    for famille, tailles in (("parites", (4, 8, 12, 40, 64, 128)),
                             ("triplets_positifs", (8, 16))):
        for n in tailles:
            original = parites(n) if famille == "parites" else generer(famille, n)[0]
            for graine in (None, 406):
                clauses, _ = transformer(original, graine)
                plan = selectionner(clauses)
                geo = geometrie(clauses, plan)
                comparaison = n <= 12
                mesure = controler(clauses, plan, geo, comparer=comparaison)
                if famille == "parites":
                    assert mesure.verdict and mesure.cellules_table_max == 8
                    assert mesure.fusions_mixtes == 0
                if comparaison:
                    assert mesure.verdict and mesure.noeuds_compares == len(plan.noeuds)
                temoin = enfant_triplets(clauses, plan, geo) if famille == "triplets_positifs" else {}
                print(json.dumps(dict(famille=famille, n=n, graine=graine,
                                      noeuds=len(plan.noeuds),
                                      bord_max=max(b.bit_count() for b in geo.bords),
                                      **asdict(mesure), **temoin), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    campagne()
