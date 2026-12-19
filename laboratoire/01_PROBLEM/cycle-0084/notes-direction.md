# CYC-0084 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Test des corbeaux du 4 décembre 2026 ([fiche](../../../fiches/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md), [résultats](../../../memoire/evaluation/2026-12-03-corbeaux/resultats.md)). Pour le blocage « Critère faux à la seule longueur calculée », un juge GPT, à l'aveugle, a classé forts deux outils du catalogue. Un relecteur Claude a jugé leur traduction correcte. C'est une transformation : un rapport de comptages de tables calculables devient un problème d'isopérimétrie des arêtes dans le cube {0,1}^N des tables. La piste est ouverte par cette transformation, conformément à l'orientation du 1er décembre 2026.

## Méthode pressentie (hors de spec)

- Jukna 2012, p. 43 (PDF) : modifier la valeur d'une table en un point coûte au plus c₀·n portes.
- Arora 2009, p. 123 (PDF) : il y a au plus s^(3s) circuits de taille s.
- Inégalité isopérimétrique des arêtes du cube (Harper 1964, Bernstein 1967, Hart 1976) : un ensemble S de sommets de {0,1}^D induit au plus (|S|/2)·log₂|S| arêtes.

Si d ≥ c₀·n, chaque table de Eₘ₋d a ses N voisins dans Eₘ. On en tire N·|Eₘ₋d| ≤ |Eₘ|·log₂|Eₘ|, donc θₙ ≤ log₂|Eₘ|/N = O(2^(−(1−β)n)).

## Points à surveiller

- Le coût exact d'une modification ponctuelle dans B₂ avec les conventions de CYC-0011 (constantes gratuites) : vérifier qu'il est au plus d pour tout n ≥ 3.
- La concordance des définitions : Eⱼ porte sur les tables, et non sur le quotient.
- L'idée de C, si elle diffère : à garder à la confrontation.

## Plafond et priorité

Priorité : haute. La piste est courte, vérifiable et ferme une condition de réexamen de blocage. Plafond cumulé : 8 appels d'agents (C, bibliothécaire, A, B, démonstrateur, expérience, contradicteur, auditeur), avec la seconde recherche en plus si nécessaire. Progrès attendu : un majorant démontré de θₙ, avec une expérience finie. Pièce qui le constaterait : `demonstration`, puis `audit`.

## Plafond relevé (4 décembre 2026, phase 7)

Plafond porté de 8 à 9 appels. Motif : `labo.py deposer` refuse un dépôt `formalisation` de la direction (« une contribution indépendante est requise »), et le plafond initial n'avait pas compté de formaliseur parce que le cycle vise le niveau 3. Le neuvième appel est un formaliseur neuf qui documente la lacune (et, si c'est court, formalise une pièce autonome). Appels : bibliothécaire, C, A, B, seconde recherche, rédacteur, contradicteur, formaliseur, auditeur. Le contrôle d'antériorité du corbeau des recouvrements, lancé le même jour, n'appartient pas au cycle.
