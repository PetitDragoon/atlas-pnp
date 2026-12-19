---
aliases:
  - "Méthode · Comment prouver qu’un polynôme n’est pas une projection d’un autre en cherchant des obstructions algébriques ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-methode-geometrie-de-la-complexite.md"
---

# Méthode · Comment prouver qu’un polynôme n’est pas une projection d’un autre en cherchant des obstructions algébriques ?

Statut — Fiche de méthode du 1er décembre 2026. Introduction de GCT VI lue dans le rendu HTML d’arXiv, résumés de Bürgisser–Ikenmeyer–Panova, Forbes–Shpilka–Volk et Grochow–Kumar–Saks–Saraf lus, par un agent. Le programme est une approche, pas un résultat.  
Relevé — 2026-12-01  
Mots-clés — géométrie de la complexité, GCT, Mulmuley, Sohoni, permanent contre déterminant, adhérence d’orbite, représentations de GL, obstructions d’occurrence, obstructions de multiplicité, flip, constantes de pléthysme, preuves naturelles algébriques, ensembles de test succincts, algébrisation, géométrisation, une séparation ramenée à une borne supérieure  
Concepts — transfert, borne, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses

**Comment prouver qu’un polynôme ne s’obtient pas comme projection d’un autre de taille raisonnable, en remplaçant la recherche d’une mesure par la recherche d’objets algébriques qui témoignent de l’impossibilité ?** On compare les ensembles de polynômes que chacun peut atteindre, rendus fermés et munis de leurs symétries. Si une représentation du groupe des symétries apparaît dans l’un et pas dans l’autre, ou y apparaît plus souvent, elle témoigne que le premier ensemble n’est pas contenu dans le second. Il faut alors construire explicitement ces témoins.

**Que propose le programme de Mulmuley et Sohoni, et que dit Mulmuley des barrières ?** Séparer l’adhérence d’orbite du permanent rembourré de celle du déterminant par des obstructions de représentation. Le « flip » de GCT VI ramène l’hypothèse négative, une borne inférieure, à une hypothèse positive : décider en temps polynomial la non-annulation de constantes structurelles, comme les constantes de pléthysme. Mulmuley affirme, en renvoyant à GCT X, que ce flip est « nonnaturalizable » et « nonrelativizable ».

**Quelle partie du programme est démontrée impossible ?** Les obstructions d’occurrence : Bürgisser, Ikenmeyer et Panova démontrent qu’une représentation qui apparaît dans l’un des anneaux de coordonnées et pas dans l’autre ne peut pas séparer ces adhérences d’orbites. Les obstructions de multiplicité restent ouvertes.

## En mots simples

On veut montrer qu’une formule difficile ne peut pas se déguiser en une formule facile de taille raisonnable. Au lieu de mesurer la difficulté, on regarde toutes les formules qu’on peut fabriquer à partir de chacune, avec toutes leurs symétries. Ces collections ont des signatures calculables, qui décrivent comment les symétries agissent sur elles. Une signature présente d’un côté et absente de l’autre prouverait l’impossibilité du déguisement. La difficulté se déplace : il faut savoir trouver ces signatures efficacement, ce qui est un problème d’algorithme plutôt que de borne inférieure.

## Ce qui a débloqué

- **Familles** — algébrisation, géométrisation
- **Sphère d’accueil** — algèbre (représentations du groupe linéaire), géométrie et topologie (adhérences d’orbites, géométrie algébrique)

| Problème | Sphère de départ | Sphère d’accueil | Fiche |
|---|---|---|---|
| Permanent contre déterminant (programme, non résolu) | complexité et algorithmes | algèbre, géométrie et topologie | cette fiche |
| VP ≠ VNP, annoncé en novembre 2026 par une autre voie, sans représentations | algèbre | géométrie et topologie (géométrie métrique) | [[2 - Constatations du laboratoire/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique\|résolution VP ≠ VNP]] |

- **Rapport aux barrières** — relativisation : échappe (Mulmuley, GCT VI, introduction : le flip est « nonrelativizable » ; affirmé par les auteurs) ; preuves naturelles : échappe (Mulmuley, GCT VI, introduction : le flip est « nonnaturalizable » et « crosses the natural proof barrier », en renvoyant à GCT X ; affirmé par les auteurs, discuté par Forbes–Shpilka–Volk et Grochow–Kumar–Saks–Saraf) ; algébrisation : non analysé

## Fonctionnement

1. Remplacer la question de complexité par une inclusion d’adhérences d’orbites : le permanent rembourré est-il dans l’adhérence de l’orbite du déterminant de taille donnée ?
2. Étudier les anneaux de coordonnées de ces adhérences comme représentations du groupe linéaire.
3. Chercher une obstruction : une représentation qui apparaît plus dans l’un que dans l’autre.
4. Flip : montrer que la non-annulation des constantes structurelles concernées se décide en temps polynomial, pour construire explicitement les obstructions.

## Hypothèses

- Le problème doit avoir une formulation par orbites sous un groupe de symétries, comme permanent et déterminant.
- Les constantes de représentation en jeu doivent être calculables ou au moins positivement décrites.

## Échecs connus et barrières

- **Obstructions d’occurrence : impossibilité démontrée** (Bürgisser, Ikenmeyer, Panova, JAMS 2019, arXiv 1604.06431, résumé). Elle ne touche pas les obstructions de multiplicité.
- **Preuves naturelles algébriques : barrière conditionnelle.** Forbes, Shpilka et Volk, puis Grochow, Kumar, Saks et Saraf montrent qu’une barrière des preuves naturelles algébriques équivaut à l’existence d’ensembles de test succincts pour VP. Ces travaux ne disent pas si le flip est naturel ; le rapprocher de la barrière serait une inférence.
- Les deux preuves annoncées de VP ≠ VNP n’utilisent ni représentations ni orbites ; OpenAI rappelle l’échec des obstructions d’occurrence en cas de grand rembourrage.

## Variantes et combinaisons

- Se combine avec les questions de positivité et de combinatoire des représentations (coefficients de Kronecker, pléthysmes).
- Voir aussi la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], autre transfert vers l’algèbre.

## Sources

- K. Mulmuley, « GCT VI: The flip via positivity », arXiv 0704.0229, version 4, résumé et introduction `[lu]` (rendu HTML, par un agent) ; chapitres suivants et GCT X non lus.
- P. Bürgisser, C. Ikenmeyer, G. Panova, arXiv 1604.06431 `[résumé seulement]`.
- M. Forbes, A. Shpilka, B. Volk, arXiv 1701.05328 ; J. Grochow, M. Kumar, M. Saks, S. Saraf, arXiv 1701.01717 `[résumé seulement]`.
- Carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), argument 6 ; [[1 - Fiches de fond/12-vp-vnp|fiche 12 du carnet]].

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique|Résolution · Le permanent exige-t-il un circuit arithmétique de taille superpolynomiale ?]] (compare la voie par représentations à la voie métrique de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-methode-geometrie-de-la-complexite.md`](../../../fiches/2026-12-01-methode-geometrie-de-la-complexite.md)
