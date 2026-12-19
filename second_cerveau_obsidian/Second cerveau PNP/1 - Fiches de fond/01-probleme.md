---
aliases:
  - "Ce qui déciderait P contre NP"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/01-probleme.md"
---

# Ce qui déciderait P contre NP

Statut — Problème ouvert et équivalences démontrées  
Relevé — 2026-11-27  
Mots-clés — P, NP, SAT, 3-SAT, Cook–Levin, témoin, décision, P/poly  
Concepts — decision, uniforme, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 4)

## Questions et réponses

**Comment retrouver une solution quand on sait seulement décider si les contraintes en admettent une ?** Sur une formule satisfaisable, on fixe une variable et on demande si les choix déjà faits peuvent encore être complétés. En gardant à chaque étape une valeur qui le permet, on obtient une affectation complète après un nombre polynomial d’appels.

**Comment construire une affectation 3-SAT avec un décideur polynomial ?** On fixe les variables l’une après l’autre et on interroge le décideur sur la formule restreinte pour conserver une branche satisfaisable. Le nombre d’appels est polynomial.

**Pourquoi de petits circuits pour chaque longueur ne donnent-ils pas immédiatement un algorithme de P ?** Un algorithme uniforme doit fonctionner sur toutes les longueurs. L’existence d’un circuit polynomial choisi séparément pour chacune laisse ouverte la manière de le construire.

## En mots simples

On dispose d’un test qui répond si une formule admet une solution. On voudrait aussi connaître les valeurs qui conviennent. On essaie une valeur pour la première variable et on garde ce choix si le test le permet. En répétant cette opération pour les variables restantes, on construit une solution chaque fois qu’il en existe une.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — On ramène la recherche d’un témoin à une suite de décisions sur des formules restreintes.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Fixer les variables successivement et consulter le décideur après chaque choix. — ancrage : « Un tel décideur permettrait aussi de construire une affectation en fixant les variables une par une et en l’interrogeant à chaque étape. »
- **Hypothèse qui rend l’outil applicable** — Le même décideur doit être correct sur toute 3-CNF, en temps polynomial au pire cas. — ancrage : « Pour montrer P = NP, il suffirait d’un **seul algorithme** correct sur toutes les 3-CNF, avec une borne polynomiale en la longueur de la formule au pire cas. »
- **Forme d’obstacle levé** — Il fallait produire les valeurs des variables à partir de réponses sur l’existence d’une solution. — ancrage : « On fixe les variables l’une après l’autre et on interroge le décideur sur la formule restreinte pour conserver une branche satisfaisable. »
- **Ce que l’outil ne donne pas** — La construction du témoin suppose que le décideur polynomial est déjà disponible.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Un horaire proposé permet de vérifier rapidement que chaque cours occupe une salle disponible. Comment trouver un horaire, ou prouver qu’aucun ne convient ? P et NP classent des questions à réponse oui ou non. Dans P, un algorithme déterministe répond en temps polynomial en la longueur de l’entrée. Dans NP, une réponse « oui » admet un témoin de longueur polynomiale qu’un algorithme déterministe vérifie en temps polynomial. On sait que P ⊆ NP. Le Clay Mathematics Institute classe encore leur égalité parmi les problèmes ouverts. [Énoncé officiel de Stephen Cook](https://www.claymath.org/library/monographs/MPPc.pdf) · [Statut du problème](https://www.claymath.org/millennium/p-vs-np/)

Une formule 3-SAT est une conjonction de clauses d’au plus trois littéraux, chaque littéral étant une variable ou sa négation. Sa NP-complétude donne une cible précise. Pour montrer P = NP, il suffirait d’un **seul algorithme** correct sur toutes les 3-CNF, avec une borne polynomiale en la longueur de la formule au pire cas. Un tel décideur permettrait aussi de construire une affectation en fixant les variables une par une et en l’interrogeant à chaque étape. Pour montrer P ≠ NP, il suffirait d’exhiber un langage de NP hors de P. [Cook, description officielle](https://www.claymath.org/library/monographs/MPPc.pdf)

Une voie plus ambitieuse consiste à montrer qu’un langage de NP exige des circuits booléens de taille superpolynomiale. Un calcul polynomial se déroule en une famille de circuits polynomiaux. La réciproque exige un contrôle sur la construction des circuits, puisqu’un circuit différent peut être choisi librement pour chaque longueur. [Cook, section sur les circuits](https://www.claymath.org/library/monographs/MPPc.pdf)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/01-probleme.md`](../../../fiches/01-probleme.md)
