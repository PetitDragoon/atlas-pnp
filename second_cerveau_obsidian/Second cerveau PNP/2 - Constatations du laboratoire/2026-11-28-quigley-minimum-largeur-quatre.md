---
aliases:
  - "Une déduction à quatre lampes par règle cachée"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-quigley-minimum-largeur-quatre.md"
---

# Une déduction à quatre lampes par règle cachée

Statut — Minimum démontré sur une famille connexe de 3-SAT en résolution binaire de largeur au plus quatre  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, Quigley, résolution, largeur quatre, clause vide, auxiliaire, réfutation, borne inférieure  
Concepts — decision, verification, borne, recherche
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Combien de clauses à quatre littéraux faut-il vraiment utiliser pour établir une contradiction lorsque les mêmes déductions peuvent servir plusieurs fois ?** Dans la famille étudiée, il en faut une par bloc, soit deux par liaison. En isolant un bloc, on voit qu’il exige une clause portant sur quatre variables qui lui sont propres. Une preuve atteint ce nombre.

**Combien de clauses distinctes de largeur quatre faut-il pour réfuter le cercle de Quigley à k liaisons ?** En résolution binaire sans affaiblissement, avec largeur maximale quatre et k ≥ 3, le minimum est 2k. Une déduction large par bloc suffit pour faire ressortir les deux règles binaires de chaque liaison.

**Pourquoi partager des déductions entre blocs ne permet-il pas d’économiser une clause large ?** Isoler chaque bloc par restriction laisse un résidu contradictoire dont la clôture de largeur trois s’arrête à 186 clauses sans la clause vide. La réfutation doit donc avoir une clause large privée à chacun des 2k blocs disjoints en variables privées.

## En mots simples

La contradiction est répartie entre plusieurs blocs de règles. On peut fixer les valeurs en dehors d’un bloc pour que lui seul porte encore la contradiction. Dans ce bloc, toutes les déductions qui réunissent au plus trois conditions laissent la preuve inachevée. Il faut donc une déduction à quatre conditions propre à chaque bloc. Une preuve qui en emploie exactement une par bloc atteint le minimum.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — logique et preuve
- **Transformation** — Isoler chaque bloc par restriction pour établir le minimum, puis sélectionner dans chaque bloc une seule clause de largeur quatre.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Restreindre la formule en satisfaisant toutes les règles extérieures au bloc choisi. — ancrage : « Choisir un bloc et fixer toutes les autres lampes de manière à satisfaire les autres règles. »
- **Hypothèse qui rend l’outil applicable** — La réfutation emploie la résolution binaire sans affaiblissement, avec une largeur plafonnée à quatre. — ancrage : « Elle porte sur la résolution binaire sans affaiblissement, où toute étape a largeur au plus quatre. »
- **Forme d’obstacle levé** — Le partage entre blocs ne peut économiser la clause large dont chacun a besoin sur ses variables privées. — ancrage : « La réfutation doit donc avoir une clause large privée à chacun des 2k blocs disjoints en variables privées. »
- **Ce que l’outil ne donne pas** — Sur une autre formule, des résidus disjoints peuvent donner un minorant sans que celui-ci soit atteint.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Imaginons des lampes en cercle. Chaque liaison impose à deux voisines d’être dans le même état, sauf la dernière qui les veut opposées. Partir d’une lampe et faire le tour obligerait à la retrouver à la fois allumée et éteinte. La contradiction tient en une phrase. La difficulté vient de son écriture en 3-SAT. Chaque liaison est représentée par deux règles, et chacune est cachée dans 34 clauses de trois littéraux avec ses propres variables. Le fichier mélange le tout et renomme les lampes. Pour rendre la contradiction visible, une preuve classique doit temporairement réunir quatre littéraux dans une déduction. Combien de fois doit-elle le faire avec des clauses distinctes ? [Famille et construction](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0045.md)

## Le coût exact

Pour tout cercle à k liaisons, k ≥ 3, **le minimum est 2k clauses distinctes de largeur quatre**. La preuve peut partager ses déductions et mélanger des lampes de plusieurs règles. La mesure compte les clauses dont dépend la conclusion. Elle porte sur la résolution binaire sans affaiblissement, où toute étape a largeur au plus quatre. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0045.md) · [Vérification mathématique indépendante](../../../laboratoire/07_EXPERIMENTS/CYC-0045/formalisation.md)

| Cercle | Clauses à trois dans le fichier | Clauses à quatre employées si l’on reconstruit tous les parents | Minimum atteint par sélection |
|---|---:|---:|---:|
| 3 liaisons | 204 | 102 | 6 |
| 8 liaisons | 544 | 272 | 16 |
| k liaisons | 68k | 34k | 2k |

**Comment en trouver assez.** Le programme relève les deux occurrences de certaines variables, qui relient des clauses deux à deux. Les chemins obtenus révèlent les limites des blocs et l’orientation des deux règles de chaque liaison. Dans chaque bloc, deux colonnes qui portent des signes opposés sur une même variable donnent une déduction à quatre. Elle mêle trois variables de la grille et un pivot privé. Une suite de résolutions plus étroites livre ensuite la règle binaire cachée. Les deux méthodes lisent les 204k occurrences de littéraux et indexent 30k cellules ordinaires. Sur trois liaisons, la voie sélective accomplit 287 résolutions, la systématique 251. La réduction porte sur les déductions larges. [Programmes, coûts et commandes](../../../laboratoire/07_EXPERIMENTS/CYC-0045/experience.md)

**Pourquoi une de moins serait impossible.** Choisir un bloc et fixer toutes les autres lampes de manière à satisfaire les autres règles. Ce qui reste de ce bloc est toujours contradictoire. Même en ajoutant *toutes* les conséquences de largeur trois qu’autorise la résolution, on s’arrête à 186 clauses sans produire la clause vide. Or, en fixant des variables, chaque clause large qui en contenait une disparaît ou se raccourcit. La preuve initiale contenait donc une clause de quatre variables entièrement privées au bloc choisi. On peut répéter le raisonnement pour chacun des 2k blocs. Leurs variables privées sont disjointes. [Résidu reproductible](../../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins/residu.cnf) · [Examen des preuves qui mêlent les blocs](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0045-critique.md)

## D’où vient le premier témoin

Le §3.4 de DeJesse, Lyudovyk et Pai donne un schéma qui met en défaut l’algorithme de Quigley v1. Le témoin choisi ici scinde les seize clauses signées sur quatre variables en 32 clauses ternaires. Sa clôture en largeur trois s’arrête à 160 triples. Une seule clause de largeur quatre suffit à terminer la preuve. Retirer la clause `19 15 -8` rend le fichier satisfaisable en allumant exactement les lampes 2, 4, 5, 6, 8 et 10. [Article critiqué](https://arxiv.org/abs/2406.08489v1) · [Contre-exemple publié, §3.4](https://arxiv.org/html/2510.22985v1#S3.SS4) · [Certificats](../../../laboratoire/07_EXPERIMENTS/CYC-0045/temoins) · [[2 - Constatations du laboratoire/2026-11-28-panorama-p-contre-np|Panorama de recherche du laboratoire]]

Le minorant fournit un critère réutilisable. Si une autre formule permet d’isoler, par des affectations partielles, r résidus qui échappent chacun à la largeur trois et dont les ensembles de variables libres sont disjoints, toute réfutation de largeur au plus quatre doit employer au moins r clauses quaternaires distinctes. L’égalité exige en plus une construction qui atteint r. La reconnaissance par comptage des occurrences s’appuie sur le câblage particulier de la présente famille. [Preuve du critère par restriction](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0045.md) · [[1 - Fiches de fond/28-supports-sat-par-resolution|Travail antérieur sur l’élimination par résolution]]

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-panorama-p-contre-np|Recherches sur P contre NP, corpus et chemins de preuve]] (quantifie sur une famille connexe l'obstruction de Quigley signalée dans)
- compare : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (compare la sélection des résolvantes à l'élimination employée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-quigley-minimum-largeur-quatre.md`](../../../fiches/2026-11-28-quigley-minimum-largeur-quatre.md)
