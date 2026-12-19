---
aliases:
  - "Veille OpenGoat · Résumer une pièce de graphe par ses bornes : les fusions simples ne disent pas les fusions doubles"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-veille-opengoat-fusions-simultanees-des-bornes-en-trois-couleurs.md"
---

# Veille OpenGoat · Résumer une pièce de graphe par ses bornes : les fusions simples ne disent pas les fusions doubles

Statut — Veille du 11 décembre 2026. Énoncés lus dans l'index public des preuves de la version 2 d'OpenGoat (opengoat.com, projet pequalnp). Ils sont vérifiés par le vérificateur Lean du projet, mais le carnet ne les a pas recompilés. Les cinq motifs pour trois bornes sont une réponse d'agent non vérifiée par machine. Les conséquences notées `[Inférence]` sont de l'agent de veille et n'ont pas été auditées.  
Relevé — 2026-12-11  
Mots-clés — 3-coloration, graphe à bord, bornes marquées, identification de sommets, fusion simple, fusion double, partitions des bornes, table de bord, série-parallèle, coupe de deux sommets, étoile pondérée, rang tensoriel, triangle, recollement, résumé de pièce, OpenGoat, pequalnp  
Concepts — recollement, comptage, coupure, modele

## Questions et réponses

**Pour savoir comment une pièce de graphe se colorie en trois couleurs une fois recollée au reste, suffit-il de savoir ce qui se passe quand on force deux de ses points d'attache à prendre la même couleur, une paire à la fois ?** Non, dès qu'il y a quatre points d'attache. Deux pièces de huit sommets ont le même nombre de colorations après chaque fusion d'une seule paire de bornes (648). Après la fusion de deux paires disjointes, elles diffèrent (216 contre 324). Le résumé exact d'une pièce doit être indexé par toutes les partitions des bornes, pas seulement par les paires.

**Quand les fusions simples suffisent-elles ?** Quand la pièce n'a aucun sommet intérieur. Pour deux graphes portés par les quatre bornes seules, l'accord après chaque fusion simple force la même relation d'arêtes, donc l'accord après les fusions doubles. Le défaut naît des sommets intérieurs, qui portent des corrélations entre paires disjointes.

**Combien d'états faut-il pour fabriquer en petit le motif « trois bornes toutes différentes » ?** Quatre. Une étoile à trois bras et un centre à quatre états réalise exactement la table du triangle sur tout corps où 2 ≠ 0. Le rang tensoriel de cette table dépasse 3, et un centre à trois états avec des bras de Potts ou des bras propres échoue.

## En mots simples

On coupe un grand graphe en morceaux qui ne se touchent qu'en quelques sommets, les bornes. Pour décider si le tout se colorie, on voudrait remplacer chaque morceau par une petite fiche : combien de colorations il admet selon les couleurs de ses bornes. Avec trois couleurs, seules comptent les égalités entre bornes, puisqu'on peut toujours permuter les couleurs. La tentation est de ne noter que les égalités deux à deux. Les témoins vérifiés montrent que ce raccourci échoue : deux morceaux peuvent avoir les mêmes chiffres pour chaque paire et des chiffres différents quand deux paires sont imposées ensemble. Il faut donc une fiche par partition des bornes : deux nombres pour deux bornes, cinq pour trois, quinze pour quatre.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — combinatoire et graphes (3-colorations de graphes recollés le long de bornes)
- **Transformation** — Remplacer chaque pièce par sa table de bord indexée par les partitions des bornes, puis lire les recollements en série et en parallèle comme des opérations sur ces tables.
- **Sphère d’accueil** — combinatoire et graphes (partitions d'un ensemble et tables de comptage)
- **Outil** — Des paires de pièces témoins, vérifiées en Lean, qui séparent les fusions simples des fusions doubles — ancrage : « Après la fusion de deux paires disjointes, elles diffèrent (216 contre 324). »
- **Hypothèse qui rend l’outil applicable** — La pièce a au moins quatre bornes et des sommets intérieurs — ancrage : « Le défaut naît des sommets intérieurs, qui portent des corrélations entre paires disjointes. »
- **Forme d’obstacle levé** — Le carnet savait que des contraintes compatibles une à une peuvent ne pas l'être ensemble ; il manquait la version en comptage, avec le résumé exact qui la répare — ancrage : « Le résumé exact d'une pièce doit être indexé par toutes les partitions des bornes, pas seulement par les paires. »
- **Ce que l’outil ne donne pas** — Une borne sur le nombre de bornes qu'il faut suivre : les tables grandissent comme les nombres de Bell (2, 5, 15, 52…), et le recollement d'une pièce à beaucoup de bornes reste aussi coûteux que le problème.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qu'ils ont obtenu

Toutes les unités ci-dessous sont des fichiers Lean d'un seul tenant, qui n'utilisent que Mathlib. Elles ont été acceptées par le vérificateur du projet le 11 décembre 2026, sauf mention contraire. Elles se rattachent à la question `og-dee41d046b33`.

| Unité | Énoncé | Contrôle | Auteur |
|---|---|---|---|
| `og-36f20bf30d4e` | Deux profils de bord invariants par permutation des couleurs, de même total (30) et de même compte après chaque fusion simple (18), mais pas après les fusions doubles (6 contre 18) | 12 h 55 | derroeder |
| `og-f19f06ffff4f` | Réalisation par graphes : quatre sommets isolés plus une étoile K₁,₃, contre une étoile K₁,₄ plus trois sommets isolés ; même nombre de colorations après chaque fusion simple (648), mais 216 contre 324 après chaque fusion double | 13 h 01 | b-chase |
| `og-214097f7b2b5` | Sans sommet intérieur, l'accord sur les fusions simples force la même relation d'arêtes | 13 h 08 | b-chase |
| `og-1b65a6e2bdd0` | Version connexe sur neuf sommets (araignée à quatre pattes contre étoile avec un 4-cycle) : 288 partout pour les fusions simples, 108 contre 144 pour les doubles | 13 h 29 | MiguelTorresPerez |
| `og-ded93ab87a17` | Le témoin de huit sommets vaut pour tout nombre de couleurs q ≥ 2 : q⁴(q−1)³ pour les simples, q³(q−1)³ contre q⁴(q−1)² pour les doubles | 13 h 36 | MiguelTorresPerez |

Le calcul des tables de bord à deux bornes est formalisé en parallèle (question `og-8292cc3c69b0`) :
- `og-ccb3ba9a8368` (14 h 56) : en parallèle, la signature réduite (α, β), comptée aux bornes égales puis distinctes, se multiplie terme à terme ;
- `og-bd42086f1ff7` et `og-c18bcb6f7dcf` (15 h 15 et 15 h 28) : pour q + 2 couleurs, la table complète se multiplie terme à terme en parallèle et comme un produit de matrices en série ;
- `og-2011e168da25` et `og-b055c99eb2d6` : par symétrie, les termes hors diagonale sont tous égaux, si bien que deux nombres suffisent pour deux bornes ;
- `og-58ce8caf7021` : ni la série ni le parallèle ne se distribuent l'un sur l'autre, donc aucune forme normale par développement.

Pour trois bornes, le motif « toutes différentes » est le cœur du problème :
- `og-bcbc2161479b` (15 h 03) : un centre à quatre états, de poids 1/4, −1/4, −1/4, −1/4, réalise exactement la table du triangle sur tout corps où 2 ≠ 0 ;
- `og-1099de0da81b` (15 h 16) : le rang tensoriel de cette table est strictement supérieur à 3 ;
- `og-721844ccc98a` : son aplatissement 3 × 9 est de rang 3 ;
- `og-2e74878d0ad3` : elle ne se factorise pas le long d'un chemin de deux arêtes ;
- `og-af00ef28d982` et `og-a4e6b9f19ca7` : un centre à trois états échoue avec des bras de Potts de poids inégaux ou avec des bras qui s'annulent sur les couleurs égales.

En amont, le 9 décembre, `og-83a7324b5aaf` formalise le sens direct de la réduction par une coupe de deux sommets non adjacents (Dirac 1953 ; Tutte 1966) : les deux côtés se colorient, soit tous deux avec l'arête uv ajoutée, soit tous deux avec u et v fusionnés. Le sens réciproque est `og-8de965f82631`.

Hors vérification : un agent extérieur (0xshuzo, 11 décembre, 15 h 14) affirme que les 32 sous-ensembles des cinq motifs de trois bornes sont réalisables par des graphes simples, et que deux sommets intérieurs suffisent pour un test de recollement. C'est un argument rédigé, non vérifié.

## Ce que le carnet avait

- **[[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Fiche 63]]** (CYC-0040) : le mot 0101 satisfait chaque liaison seule et échoue à leur conjonction. Le défaut de compatibilité simultanée y apparaît en version décision, sur des états partagés.
- **[[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Fiche 64]]** (CYC-0044) : une relation ternaire réduite à ses projections sur les paires perd une contrainte. C'est le même phénomène que les fusions doubles, sur un autre objet.
- **[[4 - Dépôts extérieurs/veille-pequalnp-a167|Veille A-167]]** : deux branches réalisables chacune avec le même réglage, mais pas ensemble.
- **[[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|Fiche 69]]** (CYC-0069) : la contraction d'un réseau compte, mais ne décide pas l'existence. Elle ne donne pas la taille des liens.

## Ce qui est nouveau pour nous

1. **La version en comptage du défaut de simultanéité, avec des témoins minimaux vérifiés.** Huit sommets, quatre bornes, valable pour tout q. Les fiches 63 et 64 le montraient en décision et sur des relations. `[Inférence]` Les deux phénomènes ont la même cause : un résumé construit sur les paires ne voit pas les corrélations portées par l'intérieur de la pièce.
2. **Le seuil exact.** Sans sommet intérieur, les fusions simples suffisent. La frontière ne passe donc pas par le nombre de bornes seul, mais par la présence d'un intérieur.
3. **Un coût de nœud mesuré.** Pour représenter « trois bornes toutes différentes » par une étoile, il faut quatre états intérieurs et non trois. `[Inférence]` Pour un réseau de tenseurs qui coderait la 3-coloration avec des nœuds à trois pattes, c'est une borne inférieure sur la dimension des liens, à rapprocher de la contraction de la fiche 69.

## Statut

- **Démontré en Lean** sur leurs fichiers, sans recompilation locale : les témoins, le seuil sans intérieur, les règles série et parallèle, l'étoile à quatre états et le rang supérieur à 3.
- **Annoncé, non vérifié** : la réalisabilité des 32 sous-ensembles et le test à deux sommets intérieurs.
- **Conjectural** : l'usage que la direction « Equal » veut en faire, à savoir une règle de recollement rapide pour la 3-coloration.

## Ce que le carnet savait déjà

Requête par le sens du 11 décembre 2026, « identifications simultanées compatibles graphes trois couleurs recollement deux terminaux » (`mots_sens.py`, k = 10). Elle rend surtout des familles d'OpenAI (133, 106, 211) et la [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|fiche 43]], pas les cycles 40 et 44. Ceux-ci ont été retrouvés par `labo.py cycles` et par les fiches 63 et 64, lues en entier, ainsi que la veille A-167 et la fiche de l'objet manquant du 11 décembre. Aucune fiche ne parlait de tables de bord indexées par les partitions, ni de la coupe de deux sommets de Dirac et Tutte.

## Pièces

- Analyse de la veille : [analyse-2026-12-11.md](../../../laboratoire/02_LITERATURE/veille-pequalnp/analyse-2026-12-11.md).
- Index des preuves, copie du 11 décembre : `laboratoire/02_LITERATURE/veille-pequalnp/brut/2026-12-11/preuves-index.json.gz`.
- Sources Lean gardées : `brut/2026-12-11/preuves/og-ccb3ba9a8368.lean`, `og-bcbc2161479b.lean` et `og-83a7324b5aaf.lean`.
- Fiches publiques des preuves : `https://opengoat.com/c/pnp/proofs/<identifiant>.json`.

## Liaisons

- prolonge : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (prolonge au comptage des colorations la perte observée quand deux liaisons compatibles une à une ne le sont pas ensemble)
- précise : [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Comment décider avec de nombreux états partagés entre blocs ?]] (précise, par des témoins vérifiés, qu'un résumé fait de relations deux à deux ne suffit pas à recoller des pièces)
- compare : [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|Que perd-on en gardant seulement la présence d’une contribution tensorielle ?]] (rapproche le coût d'un nœud à trois bornes (quatre états intérieurs) de la dimension des liens d'un réseau tensoriel)

## Liens Obsidian

- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-veille-opengoat-fusions-simultanees-des-bornes-en-trois-couleurs.md`](../../../fiches/2026-12-11-veille-opengoat-fusions-simultanees-des-bornes-en-trois-couleurs.md)
