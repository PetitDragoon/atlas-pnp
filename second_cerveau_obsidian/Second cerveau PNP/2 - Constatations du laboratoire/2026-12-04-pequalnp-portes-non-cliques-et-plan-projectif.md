---
aliases:
  - "Ce que pequalnp.com apporte le 4 décembre 2026 : portes NON et cliques, plan projectif, somme nulle"
origine: "laboratoire"
releve: "2026-12-04"
source: "fiches/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif.md"
---

# Ce que pequalnp.com apporte le 4 décembre 2026 : portes NON et cliques, plan projectif, somme nulle

Statut — Veille. Énoncés Lean lus dans le dépôt public de pequalnp (version aab021b), en lecture seule ; rien n'a été compilé ni exécuté, conformément à la règle de confiance envers le Lean d'OpenAI et d'Anthropic. Les conséquences notées `[Inférence]` sont de la direction, non auditées.  
Relevé — 2026-12-04  
Mots-clés — pequalnp.com, OpenGoat, circuits à négations limitées, portes NON, clique, circuits monotones, plan projectif d'ordre 3, ensemble à différences {0, 1, 3, 9} mod 13, dernière porte, Cauchy–Davenport, somme nulle, combinatoire additive dans Mathlib  
Concepts — borne, transfert, meta, verification

## Questions et réponses

**Que coûte une porte NON à un circuit qui détecte une clique ?** D'après le lemme L115547 de pequalnp : un circuit à deux entrées par porte, de taille s, avec T portes NON, qui reconnaît les k-cliques sur v sommets, donne un circuit **sans** NON de taille s + 3T qui reconnaît les k-cliques sur v/2^T sommets. Chaque porte NON se paie donc par la moitié des sommets.

**Que dit le lemme sur le plan projectif d'ordre 3 ?** R_meta_18958_5 est une étape d'un argument de borne inférieure monotone, pas une borne complète. La fonction visée a 26 variables : 13 points et 13 droites du plan projectif d'ordre 3, donné par l'ensemble à différences {0, 1, 3, 9} modulo 13. Elle vaut 1 dès qu'un point et une droite incidents sont allumés ensemble. Le lemme montre que, dans un circuit monotone d'au plus 62 portes, deux portes distinctes strictement au-dessus de cette fonction n'ont jamais pour intersection la fonction elle-même. Les deux hypothèses du lemme couvrent les cas « les deux portes dépendent de toutes les variables » et « l'une en ignore une ».

**Quel lien avec nos travaux ?** Le lemme de somme nulle L_gct_117 est prouvé avec le Cauchy–Davenport de Mathlib. Mathlib a donc un dossier de combinatoire additive, où l'inégalité de Plünnecke–Ruzsa de notre cycle 84 figure peut-être (`[Inférence]`, non vérifié).

## En mots simples

Leur flotte a ramené trois coquillages. Le premier dit combien coûte une porte NON quand on cherche une clique : chaque NON qu'on retire oblige à regarder un graphe deux fois plus petit. Le deuxième est une marche d'un escalier : il montre qu'une certaine fonction, tirée d'une petite figure de géométrie finie, ne peut pas être le ET de deux portes plus larges dans un petit circuit sans NON. Le troisième est un petit théorème d'arithmétique modulaire. Aucun ne franchit une barrière connue. Ce sont des méthodes à ranger au chantier.

## Ce qui manquait

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes (complexité des circuits : négations, monotonie)
- **Sphère d'accueil** — combinatoire des graphes (clique), géométrie finie (plan projectif), combinatoire additive (ℤ/pℤ)
- **Outil** — Élimination des portes NON au prix d'une restriction à la moitié des sommets (L115547) ; analyse de la dernière porte ET d'un circuit monotone pour une fonction d'incidence (R_meta_18958_5) ; Cauchy–Davenport itéré (L_gct_117). — ancrage : énoncés Lean `PEqualNP.MetaComplexity.L115547`, `PEqualNP.Outside.R_meta_18958_5`, `PEqualNP.Outside.L_gct_117` (version aab021b)
- **Hypothèse qui rend l'outil applicable** — Portes à deux entrées et fonction de clique codée sur les arêtes (L115547) ; au plus 62 portes et fonction d'incidence d'un plan projectif (R_meta_18958_5) ; p premier, 0 ∉ S (L_gct_117).
- **Forme d'obstacle levé** — `[Inférence]` Combiné aux bornes monotones de la clique (Razborov 1985 ; Alon 1987, avec Boppana), L115547 donne une borne pour les circuits qui ont peu de NON. Pour T portes NON, la borne monotone sur v/2^T sommets, moins 3T, minore la taille. Elle reste non triviale tant que v/2^T est assez grand devant k.
- **Ce que l'outil ne donne pas** — Une borne pour les circuits généraux : dès que T dépasse environ log₂ v, il ne reste rien. R_meta_18958_5 n'est qu'une étape conditionnelle, non une borne de taille.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé (`[Inférence]` les bornes monotones ne sont pas visées par la barrière, et L115547 ne s'étend qu'à peu de négations) ; algébrisation : sans objet.

## Résultat

| Lemme | Énoncé, en mots | Usage possible au carnet |
|---|---|---|
| L115547 (MetaComplexity) | Taille s, T portes NON, k-clique sur v sommets ⇒ circuit monotone de taille s + 3T pour la k-clique sur v/2^T sommets | Transport d'une borne monotone aux circuits à négations limitées ; à rapprocher de la [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation\|fiche sur la clique monotone]] |
| R_meta_18958_5 | Fonction d'incidence du plan projectif d'ordre 3 (26 variables) : dans un circuit monotone d'au plus 62 portes, pas de ET de deux portes strictement au-dessus qui la donne exactement | Méthode de la dernière porte, déjà vue dans la [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites\|fiche du 28 novembre]] |
| L_gct_117 | p premier, 0 ∉ S ⊆ ℤ/pℤ, aucune somme nulle d'au plus g éléments de S ⇒ g·\|S\| + 1 ≤ p (preuve par Cauchy–Davenport) | Signale la combinatoire additive dans Mathlib, utile à une formalisation de la seconde preuve du [[2 - Constatations du laboratoire/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero\|cycle 84]] |
| Autres arrivées | 12 317 fichiers « Outside » produits en série, une nouvelle version de leur outillage d'attribution du crédit (« reemit » v6) | Une ligne par gabarit dans le [relevé de veille](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-04-f1b367d-aab021b.md) |

## Ce que le carnet savait déjà

- Requêtes par les mots : « portes NON monotone clique » ; « plan projectif » ; « Cauchy-Davenport somme nulle » ; « circuit monotone borne inférieure ».
- Requête par le sens : « Combien de portes de négation faut-il pour qu'un petit circuit détecte une clique ? »
- Ce qu'elles ont rendu :
  - la [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|fiche sur la clique monotone]], qui donne les bornes de Razborov et d'Alon–Boppana, sans rien sur les négations limitées ;
  - la [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|fiche pequalnp du 28 novembre]], sur la dernière porte et la fonction d'arête ;
  - la [[1 - Fiches de fond/27-gap-mcsp-portes-non-affines|fiche 27]], sur Gap-MCSP et les portes NON affines.
- Rien sur les plans projectifs en complexité, ni sur Cauchy–Davenport.

## Pièces

[Relevé de veille du 4 décembre](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-04-f1b367d-aab021b.md) · dépôt public de pequalnp, fichiers `lean/PEqualNP/MetaComplexity/L115547.lean`, `lean/PEqualNP/Outside/R_meta_18958_5.lean`, `lean/PEqualNP/Outside/L_gct_117.lean` à la version aab021b

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ?]] (prolonge la borne monotone de la clique aux circuits qui ont peu de portes NON (lemme L115547 de pequalnp))
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités]] (prolonge la veille du 28 novembre sur la méthode de la dernière porte)
- éclaire : [[2 - Constatations du laboratoire/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero|La masse garantie par C-133 tend vers zéro : le passage au cube (cycle 84)]] (éclaire la formalisation de la seconde preuve du cycle 84 : la combinatoire additive est dans Mathlib)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif.md`](../../../fiches/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif.md)
