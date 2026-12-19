---
aliases:
  - "Du comptage de solutions à une borne pour un langage de temps exponentiel"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/08-comptage-bornes.md"
---

# Du comptage de solutions à une borne pour un langage de temps exponentiel

Statut — Corollaire annoncé dans une prépublication du 25 octobre 2026. L’examen indépendant du résultat algorithmique est documenté le 19 novembre.
Relevé — 2026-11-27
Mots-clés — 3-SAT, densité bornée, E^NP, circuits booléens, borne superlinéaire, ETH
Concepts — comptage, borne, transfert, modele, verification, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment un gain de temps pour compter les solutions d’une formule peut-il imposer une limite sur la taille d’un circuit ?** Le transfert produit des formules dont le nombre de clauses reste proportionnel au nombre de variables. À cette densité, le manuscrit utilise son exposant de temps le plus fin et annonce un langage pour lequel le nombre de portes dépasse une borne superlinéaire à une infinité de longueurs.

**À quelle classe appartient le langage difficile issu du comptage de 3-SAT à densité bornée ?** Le manuscrit obtient un langage de E^NP dont les circuits booléens binaires exigent plus de c n √(log n) portes à une infinité de longueurs, pour une constante c positive.

**Quel contrôle du coût intervient dans le transfert de 3-SAT vers les circuits ?** La réduction doit conserver un nombre de clauses proportionnel au nombre de variables. Le corollaire utilise la borne fine d’exposant O(n/√log n) pour cette densité.

## En mots simples

On dispose d’une façon de compter les solutions qui est particulièrement rapide quand le nombre de clauses reste proportionnel au nombre de variables. Pour en tirer une limite sur les circuits, il faut que les formules produites conservent cette proportion. Le gain de temps impose alors, pour un langage donné, un nombre de portes qui croît plus vite que le nombre d’entrées le long d’une infinité de tailles. La borne annoncée reste inférieure au carré du nombre d’entrées.

## Ce qui a débloqué

- **Familles** — réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On passe d’une borne de temps pour le comptage à densité bornée à une borne inférieure sur le nombre de portes binaires.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — La réduction locale applique l’exposant de comptage propre aux formules de densité bornée pour obtenir la borne de circuits. — ancrage : « Pour reproduire le corollaire précis, il faut aussi examiner la démonstration de cette borne de temps plus fine et la réduction locale qui la transfère aux circuits. »
- **Hypothèse qui rend l’outil applicable** — Les formules produites doivent avoir un nombre de clauses proportionnel au nombre de variables. — ancrage : « Le nombre de clauses de la formule produite reste proportionnel au nombre de variables. »
- **Forme d’obstacle levé** — Il fallait établir qu’à une infinité de longueurs une fonction d’appartenance exige plus qu’un nombre linéaire de portes. — ancrage : « Le manuscrit obtient un langage de E^NP dont les circuits booléens binaires exigent plus de c n √(log n) portes à une infinité de longueurs, pour une constante c positive. »
- **Ce que l’outil ne donne pas** — La borne annoncée pour un langage de E^NP reste sous le seuil quadratique.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## La conséquence quantitative

Soit C_L(n) le nombre minimal de portes nécessaires pour décider l’appartenance au langage L sur toutes les entrées de longueur n. On autorise toutes les portes booléennes à deux entrées au plus et la réutilisation de leurs sorties. Le manuscrit d’OpenAI déduit de son algorithme pour 3-SAT à densité bornée qu’il existe un langage L de E^NP et une constante c > 0 tels que C_L(n) > c n √(log n) pour une infinité de n. E^NP autorise un calcul déterministe en temps 2^O(n) avec oracle NP. [Manuscrit, corollaire sur les circuits](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex)

## Le maillon à examiner

Le nombre de clauses de la formule produite reste proportionnel au nombre de variables. La réduction exploite alors l’exposant O(n/√log n) annoncé pour cette densité. La fiche 11 décrit le résultat de comptage et sa formalisation. Pour reproduire le corollaire précis, il faut aussi examiner la démonstration de cette borne de temps plus fine et la réduction locale qui la transfère aux circuits. [Démonstration du transfert](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-circuits.tex) · [Portée de la formalisation Lean](https://github.com/openai/math/blob/main/lean/docs/378.md)

## Distance à une séparation

La borne croît plus vite que n et reste inférieure à n². Pour la voie non uniforme vers P ≠ NP, il faudrait dépasser tout polynôme pour un même langage appartenant à NP. Le groupe animé par Impagliazzo, Paturi et Williams organise l’examen indépendant des annonces algorithmiques. [Point de l’UC San Diego, 19 novembre 2026](https://today.ucsd.edu/story/computer-scientists-facilitating-an-independent-review-of-a-high-profile-open-ai-and-anthropic-resul)

## Liaisons

- éclaire : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (illustre une autre application du lien entre algorithmes et bornes présenté dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/08-comptage-bornes.md`](../../../fiches/08-comptage-bornes.md)
