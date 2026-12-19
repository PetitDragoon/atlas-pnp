---
aliases:
  - "Deux oracles donnent deux réponses à P contre NP"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/02-relativisation.md"
---

# Deux oracles donnent deux réponses à P contre NP
Statut — Théorème publié en 1975
Relevé — 2026-11-27
Mots-clés — relativisation, oracle, Baker, Gill, Solovay, diagonalisation
Concepts — decision, barriere, modele, oracles
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment reconnaître l’étape d’une preuve qui dépend vraiment de la façon dont les réponses sont calculées ?** On donne aux deux machines accès aux réponses d’un même ensemble, en une opération par question. Selon l’ensemble choisi, les deux classes coïncident ou se séparent. Une preuve portant sur les machines ordinaires doit exploiter une étape qui cesse de valoir pour au moins un tel choix.

**Quels oracles illustrent la barrière de relativisation pour P contre NP ?** Baker, Gill et Solovay construisent deux ensembles décidables. Avec accès au premier, P et NP coïncident. Avec accès au second, les deux classes se séparent.

**Quelle étape d’une diagonalisation faut-il examiner pour dépasser cette barrière ?** Il faut suivre les simulations et trouver celle qui exploite une propriété du calcul ordinaire perdue en présence d’un oracle arbitraire. Sa validité dans le modèle ordinaire reste à démontrer.

## En mots simples

On compare ce qu’une machine peut décider rapidement et ce qu’elle peut vérifier rapidement avec un témoin. Dans les deux cas, on lui permet de consulter la même source de réponses instantanées. Avec une première source, les deux façons de calculer donnent accès aux mêmes problèmes. Avec une seconde, leurs possibilités diffèrent. Un raisonnement valable pour toutes les sources ne permet donc pas de trancher la question initiale.

## Ce qui manquait

Les deux oracles donnent des réponses opposées. Il manque donc une étape valide pour les machines ordinaires dont la justification dépende de ce que l’oracle permet d’ignorer.

- Familles : construction, contradiction · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes

## Résultat

Un oracle est un ensemble dont une machine peut interroger l’appartenance en une seule opération. On donne le même oracle à la machine déterministe et à la machine non déterministe. Baker, Gill et Solovay construisent un ensemble décidable A pour lequel Pᴬ = NPᴬ et un autre ensemble décidable B pour lequel Pᴮ ≠ NPᴮ. Les réponses de l’oracle peuvent coûter beaucoup de temps à calculer sur une machine ordinaire. [Article original, SIAM Journal on Computing, décembre 1975](https://doi.org/10.1137/0204037)

## Incidence sur une tentative de preuve

Une démonstration qui se transporte intégralement à tout oracle devrait donner la même réponse dans les deux constructions. Leur opposition impose donc d’identifier, dans une solution de P contre NP, une étape qui exploite une propriété perdue lorsqu’on ajoute un oracle arbitraire. On peut appliquer ce diagnostic à un argument de diagonalisation en suivant chaque simulation d’une machine par une autre. Une étape qui échoue avec un oracle arbitraire franchit ce premier filtre. Il reste à démontrer qu’elle est valide dans le modèle ordinaire.

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Fiche d'origine, qui fait foi : [`fiches/02-relativisation.md`](../../../fiches/02-relativisation.md)
