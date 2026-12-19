---
aliases:
  - "Compter les solutions en réunissant deux sous-arbres de clauses"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/22-fusion-clauses-parites.md"
---

# Compter les solutions en réunissant deux sous-arbres de clauses

Statut — Confrontation de CYC-0002. Deux dérivations candidates et trois comptes finis contrôlés  
Relevé — 2026-11-27  
Mots-clés — clauses, parités, recollement, caractères, largeur de branche, CNF-XOR  
Concepts — comptage, compression, verification, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment réunir deux comptes partiels sans perdre de solution ni compter deux fois la même ?** Chaque côté classe ses choix selon les valeurs des formes linéaires communes. La règle proposée réunit les choix qui s’accordent sur ces valeurs. À ce stade, il restait à vérifier que chaque solution du parent était comptée exactement une fois.

**Quelle interface permet de fusionner deux comptes après élimination des parités ?** On classe les évaluations par leur restriction aux formes linéaires communes. Deux évaluations compatibles déterminent une évaluation du parent, et parcourir la somme des deux espaces de bord coûte au plus 4^w indices.

**Sous quelles conditions les rapports proposent-ils leur borne de comptage en 4^w ?** L’entrée explicite doit borner polynomialement son nombre de variables et fournir l’arbre de clauses. La largeur w est celle de cet arbre. Le développement en caractères demande en outre de contrôler les coefficients signés et leur normalisation.

## En mots simples

Deux morceaux d’un problème peuvent faire des choix différents sur ce qu’ils partagent. Pour réunir leurs comptes, on garde de chaque côté les valeurs sur lesquelles ils doivent s’accorder. Plusieurs paires de choix peuvent aboutir dans la même case du résultat. Il faut alors vérifier que chacune représente une solution distincte et que toutes les solutions sont présentes.

## Ce qui manquait

Lors de la confrontation, le calcul sur l’arbre fourni restait candidat. Les trois dénombrements donnaient des valeurs de référence, mais le passage des choix compatibles aux comptes du parent restait à auditer.

- Familles : local-global, algébrisation · sphère de départ : complexité et algorithmes · sphère visée : algèbre

## Résultat

Après élimination de Gauss, chaque littéral est une forme affine sur les bits libres. Une coupure de l’arbre sépare les parties linéaires en deux espaces. Leur intersection constitue l’interface de la coupure. Les trois rapports gelés proposent un comptage en temps déterministe au plus égal à 4^w fois un polynôme en la longueur de l’entrée, où w est la dimension maximale de ces interfaces. Ils supposent un arbre fourni et un encodage explicite dans lequel le nombre de variables est polynomial en la taille de l’entrée. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0002/spec.md)

**Deux familles de raisonnements.** A et B comptent les évaluations locales classées par leur restriction à l’interface. Deux évaluations compatibles définissent une unique évaluation du parent. B propose aussi de contrôler chaque case sur de petites instances par inclusion-exclusion. C change de représentation et développe chaque clause en caractères binaires. À une coupure, sa table conserve les fréquences que le reste de l’arbre peut annuler. Les deux méthodes utilisent la même géométrie des coupures. La démarche de C apporte une seconde façon de calculer les comptes, avec des coefficients signés et une normalisation à vérifier.

**Choix de la direction.** Retenir l’invariant de B pour la preuve candidate. Si les bords des enfants sont P et Q, leur somme a dimension au plus 2w. Parcourir les évaluations sur P+Q donne un indice pour chaque enfant et pour le parent. Le point à auditer est que toute affectation satisfaisante du parent est comptée exactement une fois, y compris si un même indice parent reçoit plusieurs contributions. À la racine, les d bits libres dont les clauses ne voient que r combinaisons indépendantes apportent un facteur 2^(d−r). Conserver la formule de C comme calcul de comparaison.

**Trois comptes finis reproduits.** La direction a énuméré les seize quadruplets binaires (u,v,t,s), avec t=u XOR v et s libre. Imposer u=v=1 donne deux solutions avec t=0 et zéro avec t=1. Remplacer ces contraintes unitaires par les deux clauses (u OU v OU t) et (NON u OU NON v OU t) donne quatre solutions. Ce contrôle établit les valeurs de référence. La comparaison de chaque table d’une implémentation avec un calcul indépendant reste à faire.

La cible formelle du cycle devra couvrir la correction du compte et le coût en opérations binaires sur les entrées spécifiées. La borne candidate dépend de la largeur de l’arbre fourni. La comparaison bibliographique avec les décompositions de codes reste ouverte. Les trois sources primaires de cette confrontation se consultent par `python3 -B laboratoire/labo.py lire CYC-0002 exploration-a`, en remplaçant le suffixe par `b` ou `c` pour les autres rapports.

## Liaisons

- prolonge : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (complète par une règle de fusion, qui conserve la dépendance collective, l’exemple de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/22-fusion-clauses-parites.md`](../../../fiches/22-fusion-clauses-parites.md)
