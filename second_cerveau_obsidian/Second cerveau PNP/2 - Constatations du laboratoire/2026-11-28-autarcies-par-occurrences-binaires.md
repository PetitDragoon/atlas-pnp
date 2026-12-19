---
aliases:
  - "Retrouver les auxiliaires du tore et de l’anneau dans le DIMACS entier"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-autarcies-par-occurrences-binaires.md"
---

# Retrouver les auxiliaires du tore et de l’anneau dans le DIMACS entier

Statut — Contrôle expérimental reproduit après la clôture de CYC-0019  
Relevé — 2026-11-28  
Mots-clés — autarcie privée, occurrences binaires, DIMACS, tore, anneau dispersé, renommage signé, 899 clauses, 360 clauses  
Concepts — coupure, compression, verification, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment repérer, dans la formule entière, un groupe de variables qu’on peut fixer de façon à satisfaire toutes les clauses où il apparaît ?** Sur les deux formules étudiées, on retient les variables qui ne figurent dans aucune clause à deux littéraux. On vérifie ensuite qu’une même affectation de ce groupe satisfait chacune des clauses touchées par un littéral du groupe.

**Comment retrouver les variables d’une autarcie dans le DIMACS entier sans connaître le bord ?** Sur le tore et l’anneau étudiés, un parcours relève les noms actifs et retire ceux présents dans une clause binaire. Le seul groupe proposé contient respectivement 25 et 11 noms, puis un contrôle signé valide les occurrences touchées.

**Pourquoi les 188 essais infructueux du détecteur par littéral ne contredisent-ils pas ce repérage ?** Ces essais portaient sur le bloc de 269 clauses et ses quatre ports. Sur les 899 clauses du tore, le détecteur par littéral échoue encore après 296 essais, tandis que le critère binaire permet 250 retraits.

## En mots simples

On cherche des variables auxquelles on peut donner des valeurs une fois pour toutes. Les clauses où elles figurent doivent alors être satisfaites, quelles que soient les valeurs encore inconnues. Sur les deux exemples, toutes les autres variables apparaissent dans une règle à deux termes. Cela donne une seule liste à essayer, même si les variables ont changé de nom. On vérifie les signes dans chaque règle touchée avant de la retirer.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — logique et preuve
- **Transformation** — Lire la taille des clauses pour choisir le groupe, puis revenir aux signes pour vérifier le retrait.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Relever en un parcours les noms actifs absents des clauses binaires. — ancrage : « Sur les deux fichiers bruts, relever tous les noms qui apparaissent dans les clauses, puis écarter ceux rencontrés dans une clause binaire. »
- **Hypothèse qui rend l’outil applicable** — Dans les deux montages, les variables extérieures au groupe apparaissent toutes dans des binaires. — ancrage : « Dans ces montages, les portes OU/ET et la clique extérieure font apparaître tous les autres noms dans des binaires. »
- **Forme d’obstacle levé** — Retrouver le groupe dans la formule entière, sans indication de sa frontière. — ancrage : « La recherche ne reçoit ni découpage, ni bord, ni étiquette des auxiliaires. »
- **Ce que l’outil ne donne pas** — Le repérage a été vérifié sur deux entrées et leurs présentations renommées. Le groupe proposé doit encore passer le contrôle des signes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur les deux fichiers bruts, relever tous les noms qui apparaissent dans les clauses, puis écarter ceux rencontrés dans une clause binaire. Ces deux marques se calculent au cours du même parcours. Le résultat est proposé au vérificateur sur la formule entière. La recherche ne reçoit ni découpage, ni bord, ni étiquette des auxiliaires. Dans ces montages, les portes OU/ET et la clique extérieure font apparaître tous les autres noms dans des binaires. [Programme](../../../laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.py) · [Résultats détaillés](../../../laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.json)

| Sur le fichier entier | Tore | Anneau dispersé |
|---|---:|---:|
| Clauses / noms actifs | 899 / 67 | 360 / 39 |
| Clauses binaires / noms distincts y figurant | 643 / 42 | 244 / 28 |
| Noms du seul groupe proposé, numérotation canonique | 11 à 35 | 11 à 21 |
| Occurrences retirées / clauses restantes | 250 / 649 | 110 / 250 |

La vérification reprend les signes : l’affectation partielle doit rendre vrai au moins un de ses propres littéraux dans chaque clause touchée. Une permutation des noms transporte le groupe proposé. Inverser uniformément toutes les occurrences d’un nom préserve sa présence dans les clauses binaires et transporte la valeur du témoin. Les deux fichiers ont été relus sur disque avant et après deux transformations combinées, de graines 19 et 899. Les contrôles retrouvent les noms et les indices précis des clauses retirées malgré le mélange de leur ordre. [Tore brut](../../../laboratoire/07_EXPERIMENTS/CYC-0019/tore-5x5.cnf) · [Anneau brut](../../../laboratoire/07_EXPERIMENTS/CYC-0019/anneau-disperse.cnf)

L’échec à **188 groupes** concerne le détecteur par littéral appliqué au **bloc de 269 clauses**, avec ses quatre ports. En lui donnant les 899 clauses avec un bord vide, ce détecteur essaie 296 groupes et échoue aussi. Sur l’anneau, ses 75 groupes au bloc et ses 127 groupes sur l’ensemble du fichier conduisent au même retrait de 110 clauses. Le résultat d’unicité de CYC-0019 porte sur le domaine d’une autarcie privée du bloc. Le présent contrôle établit que, sur ces deux entrées complètes, le critère des occurrences binaires propose directement ce domaine. [Comparaison des deux méthodes dans le bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0019.md)

Pour rejouer les six présentations, exécuter `python3 -B laboratoire/07_EXPERIMENTS/CYC-0019/occurrences_binaires.py`. Pour obtenir le groupe et son témoin à partir d’un DIMACS seul, ajouter `--cnf` suivi du chemin du fichier.

## Liaisons

- résout : [[1 - Fiches de fond/53-autarcies-privees-et-parite|Retrouver les variables qui masquent une parité]] (retrouve depuis les DIMACS entiers les domaines des deux témoins de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-autarcies-par-occurrences-binaires.md`](../../../fiches/2026-11-28-autarcies-par-occurrences-binaires.md)
