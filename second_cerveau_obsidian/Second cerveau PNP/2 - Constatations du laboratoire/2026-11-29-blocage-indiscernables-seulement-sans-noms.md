---
aliases:
  - "Blocage · La paire indiscernable peut-elle viser autre chose que les procédés qui ignorent les noms ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md"
---

# Blocage · La paire indiscernable peut-elle viser autre chose que les procédés qui ignorent les noms ?

Statut — Blocage ouvert. Constat du cycle CYC-0080, clos au niveau 3, et d’une reconnaissance sur les cercles de lampes.  
Relevé — 2026-11-29  
Mots-clés — paire indiscernable, Weisfeiler–Leman, logique à comptage, ordre, étiquettes, symétrie, torsion globale, Immerman–Vardi, procédé symétrique, forme logique  
Concepts — barriere, modele, decision, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 3)

## Questions et réponses
**Comment empêcher l’ordre des entrées de révéler si un système a une solution ?** En l’absence d’ordre et d’étiquettes, on peut construire pour chaque niveau fixé deux systèmes de parités que les procédés de ce niveau confondent alors qu’un seul a une solution. Quand une couleur nomme les deux valeurs de chaque inconnue, le premier niveau suffit à les distinguer. Il faudrait trouver ce qui peut rester indiscernable pour un calcul rapide même quand il dispose d’un ordre.

**Que sait-on faire ?** Fabriquer deux systèmes de parités, l’un avec solution, l’autre sans, que tout procédé de niveau fixé confond, pourvu qu’ils soient donnés sans ordre ni étiquettes.

**Qu’est-ce que cela laisse hors d’atteinte ?** Les calculs ordinaires, qui lisent toujours leur entrée dans un ordre.

## En mots simples

Pour prouver qu’une famille de procédés ne peut pas répondre à une question, on fabrique deux objets que ces procédés confondent alors que les réponses diffèrent. Cela marche quand les objets sont donnés sans étiquettes : deux moitiés interchangeables cachent une torsion d’ensemble qu’aucun regard local ne voit. Dès qu’une marque nomme les moitiés, que ce soit un signe, une couleur ou un rang dans une liste, la torsion devient visible en regardant deux éléments à la fois. Or un calcul ordinaire reçoit son entrée dans un ordre : il dispose toujours de ces marques. La technique borne donc les procédés symétriques et ne dit rien des autres. Il manque une notion d’indiscernabilité qui résiste à la présence d’un ordre.

## Ce qui manquait

Deux entrées de verdicts opposés, confondues par une classe de procédés qui contienne les calculs en temps polynomial sur des entrées ordonnées. Sur de telles entrées, le théorème d’Immerman et Vardi identifie la logique du point fixe au temps polynomial : l’énoncé manquant est P ≠ NP lui-même.

## Témoin

- [C-477](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-477) : sans ordre, le premier niveau séparant est la largeur arborescente du graphe, qui grandit sans limite.
- [C-479](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-479) : un cercle reliant les valeurs de même étiquette ramène ce niveau à 2 ; un cercle sur les seules inconnues ne change rien.
- [C-478](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-478) : une couleur ou un signe rend la charge lisible dès le niveau 1.
- Sur les cercles de lampes, le niveau 2 distingue chacune des 191, 456 et 848 formules essayées à 6, 7 et 8 lampes. Reconnaissance non auditée. [Relevé](../../../laboratoire/07_EXPERIMENTS/logique/resultats.txt)

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une indiscernabilité de nature calculatoire, où l’on confond faute de temps et non faute de noms. Le carnet en porte déjà une : la conjecture de distinction des [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|tables masquées]], elle-même arrêtée par ses propres blocages. Les deux familles de blocages sont à lire ensemble.
- Un transfert d’une borne contre des procédés symétriques vers des procédés quelconques.
- Des procédés sans ordre plus forts que le comptage (rang, calcul sans choix), pour savoir jusqu’où la symétrie seule peut porter une borne. La [[3 - Veille OpenAI Math/openai-math-243|famille 243]] annonce un résultat de ce type.
- Familles : probabilités, logique · sphère de départ : logique et preuve · sphère visée : information (pseudo-aléa) ou complexité et algorithmes.

## Conditions de réexamen

- Un résultat publié transporte une borne obtenue pour des circuits ou des procédés symétriques à des circuits généraux.
- Une paire de verdicts opposés reste confondue après l’ajout d’un ordre, pour une classe de procédés précisée.
- La passe de relecture par une autre famille de modèles infirme C-477 ou C-479.

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 3).** « Deux entrées de verdicts opposés, confondues par une classe de procédés » (« Ce qui manquait ») et la ligne « Manque » laissent ambigu l'ordre des quantificateurs. Une paire fixée d'entrées ordonnées distinctes se sépare toujours, par exemple en testant l'égalité avec la première. Lire : pour chaque procédé de la classe, il existe une paire d'entrées de verdicts opposés, qui dépend de ce procédé (de son niveau ou de sa taille), que ce procédé confond. C'est la forme du témoin : pour chaque niveau fixé, deux systèmes que les procédés de ce niveau confondent.

## Pièces

[[2 - Constatations du laboratoire/2026-11-29-les-grilles-de-parites-et-la-forme-logique|Les grilles de parités]] · [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles|La forme logique sur les cercles]] · [Bilan du cycle 80](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0080.md)

## Autres questions

**Où cela s’arrête-t-il ?** Dès qu’une marque nomme les deux valeurs de chaque inconnue, le niveau 2 les sépare. Sur un objet ordonné, la logique voit tout ce qu’un calcul rapide voit.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-les-grilles-de-parites-et-la-forme-logique|Sans ordre, jusqu’où une logique confond-elle un système de parités sans solution et son jumeau ?]] (isole la limite de la technique établie dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles|Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ?]] (relie ce blocage au constat fait sur les objets ordonnés dans)
- éclaire : [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?]] (motive l’ouverture des formes cryptographie et pseudo-aléa recensées dans)
- compare : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?]] (rapproche l’indiscernabilité sans noms de l’indiscernabilité calculatoire conjecturée dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md`](../../../fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md)
