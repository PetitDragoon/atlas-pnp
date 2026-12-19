---
aliases:
  - "Une petite borne ciblée suffirait-elle à séparer P et NP ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/07-magnification.md"
---

# Une petite borne ciblée suffirait-elle à séparer P et NP ?

Statut — Implication démontrée, hypothèse de départ ouverte. Article publié en 2021.
Relevé — 2026-11-27
Mots-clés — Gap-MCSP, magnification, table de vérité, promesse, seuil strict, seuil de Gap-MCSP, anti-checker, localité
Concepts — borne, meta, compression, transfert, barriere, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Quelle difficulté faut-il établir pour distinguer, à partir de leurs tables, les fonctions qui ont de petits circuits de celles qui en exigent de grands ?** Le circuit qui fait la distinction lit la table entière. Aux deux seuils indiqués dans la fiche, il faudrait exclure une taille égale à la longueur de la table élevée à une puissance strictement supérieure à un, avec le même gain d’exposant pour tous les paramètres assez petits. Une telle borne exclurait les circuits polynomiaux pour au moins un langage de NP.

**Quelle borne extérieure pour Gap-MCSP suffirait à la magnification vers NP hors de P/poly ?** Pour N = 2ⁿ bits de table, il faut exclure des circuits de taille N^(1+ε), avec un même ε positif pour tout β assez petit, aux seuils 2^(βn)/(cn) et 2^(βn) du théorème.

**Pourquoi tester une technique de minoration avec des portes-oracles locales ?** Certaines constructions de magnification admettent de petits circuits munis de telles portes. Une technique qui s’y appliquerait encore risque de contredire une borne supérieure connue.

## En mots simples

On donne la liste complète des réponses d’une fonction. Il faut distinguer les fonctions qu’un petit circuit peut calculer de celles dont tous les circuits dépassent un second seuil. Si la taille dépasse le premier seuil sans dépasser le second, aucune réponse n’est imposée. Si les circuits qui lisent la liste devaient eux-mêmes dépasser la taille indiquée, on en déduirait que certains problèmes à témoins courts échappent aux circuits de taille polynomiale. La difficulté est d’établir cette première borne.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On raisonne par contraposée. Si NP possède des circuits polynomiaux, on peut construire de petits ensembles d’entrées qui servent à distinguer les deux cas de la promesse.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Un ensemble d’entrées témoins qui révèle au moins une erreur de chaque petit circuit candidat. — ancrage : « Pour une fonction difficile, chaque petit circuit candidat se trompe sur au moins une des entrées retenues. »
- **Hypothèse qui rend l’outil applicable** — Dans la preuve par contraposée, on suppose que NP possède des circuits polynomiaux pour construire efficacement les ensembles d’entrées témoins. — ancrage : « La construction de ces ensembles par de petits circuits utilise l’hypothèse NP ⊆ P/poly. »
- **Forme d’obstacle levé** — Il fallait tirer une séparation de classes d’une borne portant sur les circuits qui lisent une table entière. — ancrage : « Alors NP ⊄ P/poly, ce qui entraîne P ≠ NP puisque P ⊆ P/poly. Les circuits que l’on doit ici exclure lisent la table entière. »
- **Ce que l’outil ne donne pas** — Le théorème laisse ouverte la borne de départ pour les circuits qui lisent la table.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : échappe (Oliveira, Pich et Santhanam, p. 3 et 8, contournement discuté pour l’implication de magnification) ; algébrisation : non analysé

## L’implication exacte

Gap-MCSP reçoit la table de vérité complète d’une fonction sur n bits. La longueur de cette entrée est N = 2ⁿ. Soit s le nombre de portes d’un plus petit circuit qui calcule cette fonction. La définition 2.4 classe la table OUI si s ≤ a et NON si s > b. Lorsque a < b, les tailles a < s ≤ b sont hors promesse, y compris l’égalité s = b. [Définition 2.4, p. 11](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf#page=11) · [[1 - Fiches de fond/25-promesse-magnification|Fiche 25 sur le seuil de Gap-MCSP]]

Oliveira, Pich et Santhanam établissent qu’il existe une constante universelle c ≥ 1 ayant la propriété suivante. Supposons qu’il existe ε > 0 tel que, pour tout β > 0 suffisamment petit, des circuits de taille N^(1+ε) ne suffisent pas pour Gap-MCSP aux seuils a = 2^(βn)/(cn) et b = 2^(βn). Alors NP ⊄ P/poly, ce qui entraîne P ≠ NP puisque P ⊆ P/poly. Les circuits que l’on doit ici exclure lisent la table entière. [Théorème 1.4, Theory of Computing, 30 novembre 2021](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

La preuve par contraposée emploie les ensembles d’entrées du lemme 4.1. Pour une fonction difficile, chaque petit circuit candidat se trompe sur au moins une des entrées retenues. La construction de ces ensembles par de petits circuits utilise l’hypothèse NP ⊆ P/poly. [Preuve du théorème 1.4, section 4.1](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

## Un obstacle précis

Dans certaines constructions de magnification, des circuits très efficaces existent dès qu’on ajoute des portes-oracles lisant peu de bits. Une technique de borne qui fonctionne encore avec ces portes risque donc de contredire une borne supérieure connue. C’est la barrière de localité identifiée par Chen et ses coauteurs. Pour tester un argument candidat, on peut chercher l’étape exacte qui dépend de la structure interne des portes. Une autre expérience consisterait à chercher des ensembles d’entrées qui prennent en défaut chaque petit circuit candidat et à vérifier exhaustivement cette propriété pour une taille donnée. [Chen et al., ITCS 2020](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70)

## Liaisons

- éprouve : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (éprouve une voie vers des bornes booléennes générales contre les distinctions de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/07-magnification.md`](../../../fiches/07-magnification.md)
