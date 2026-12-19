---
aliases:
  - "Pourquoi l’oubli de six bits peut faire grossir un diagramme de SAT"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/29-fusion-projection-diagrammes-sat.md"
---

# Pourquoi l’oubli de six bits peut faire grossir un diagramme de SAT

Statut — Obstruction de représentation sur un arbre fourni, démonstration et mesures CYC-0004  
Relevé — 2026-11-27  
Mots-clés — ROBDD, OBDD, HWB, poids de Hamming, projection existentielle, bit de poids caché, arbre de fusion  
Concepts — compression, decision, modele, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment deux petits diagrammes peuvent-ils donner un résultat de taille exponentielle quand on efface leur indice commun ?** Un diagramme impose que l’indice soit le nombre de bits à un, l’autre demande que le bit à cet indice vaille un. Après l’oubli de l’indice, il faut encore distinguer des préfixes auxquels une même suite de bits donne des réponses différentes. Cela impose une taille exponentielle dans tout ordre au nœud étudié.

**Pourquoi l’oubli d’un indice fait-il exploser un diagramme de décision ordonné ?** Un enfant exige que l’indice égale le poids du mot, l’autre lit le bit à cet indice. Après projection il reste le bit adressé par le poids du mot, qui exige 2^Ω(n) nœuds dans tout ordre.

**La borne des diagrammes après fusion vaut-elle pour tout arbre de la même 3-CNF ?** Un arbre qui entrelace les incréments du compteur et le multiplexeur maintient au plus 3q+7 variables par frontière pour q bits d’indice. La borne concerne la projection du nœud choisi.

## En mots simples

Deux petits diagrammes utilisent le même indice. Le premier vérifie qu’il donne le nombre de bits à un dans le mot et le second lit le bit à cette position. Une fois l’indice effacé, la réponse dépend toujours de la position que désigne le mot entier. Deux débuts de mot de même poids peuvent alors donner des réponses différentes avec exactement la même fin. Le diagramme doit conserver assez d’états pour les distinguer.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Faire apparaître le bit adressé par le poids après oubli de l’indice, puis compter les états distincts qu’un préfixe impose.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Distinguer deux configurations du préfixe à l’aide du même suffixe, dans la preuve locale de la minoration de Bryant. — ancrage : « Le mot entier a alors le poids i dans les deux cas et les deux réponses diffèrent. »
- **Hypothèse qui rend l’outil applicable** — Au nœud choisi, le diagramme matérialise la relation projetée sur les seules variables du bord. — ancrage : « La borne générale vise la matérialisation du diagramme sur les seules variables du bord du nœud choisi. »
- **Forme d’obstacle levé** — Il fallait montrer qu’un changement d’ordre des bits ne suffit pas à garder un petit diagramme du résultat projeté. — ancrage : « Le théorème 2 de Bryant impose 2^Ω(n) nœuds dans tout ordre des bits de x. »
- **Ce que l’outil ne donne pas** — La minoration vaut au nœud imposé. Sur les mêmes clauses, un autre arbre garde des frontières assez petites pour calculer les supports en temps polynomial.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Un enfant calcule le poids d’un mot x et le compare à un indice k. L’autre teste le bit de x en position k. Dans l’ordre qui lit d’abord k, les deux relations ont des diagrammes ordonnés de tailles O(n²) et O(n) pour n bits de x. Après conjonction, on oublie k. Il reste le prédicat qui teste le bit de x numéroté par son propre poids, avec la valeur faux au poids zéro. Le théorème 2 de Bryant impose 2^Ω(n) nœuds dans tout ordre des bits de x. Le calcul direct du prédicat sur un mot donné consiste simplement à compter ses bits à un, puis à lire la position indiquée. [Article de Bryant](https://www.cs.cmu.edu/~bryant/pubdir/ieeetc91.pdf)

Les deux relations sont les supports de deux véritables sous-arbres de la même 3-CNF. Une fusion à 40 variables donne 987 nœuds distincts pour les enfants réunis, 6 014 après conjonction et 824 377 après élimination de six bits d’index. Les mesures de référence sont 3,113 ms pour la conjonction et 1 118,766 ms pour l’oubli. La borne générale vise la matérialisation du diagramme sur les seules variables du bord du nœud choisi. Si l’on conserve tous les témoins dans une CNF existentielle, la lecture du booléen à la racine est elle-même une instance de SAT. [Mesures et code](../../../laboratoire/07_EXPERIMENTS/CYC-0004/obdd/rapport.md) · [Réalisation par des clauses de largeur trois](../../../laboratoire/07_EXPERIMENTS/CYC-0004/encodage_hwb.py)

Un autre arbre de fusion sur exactement les mêmes occurrences entrelace les incréments du compteur et le parcours du multiplexeur. Avec q bits d’indice, chaque frontière compte au plus 3q+7 variables. Les largeurs maximales mesurées sont 20 pour 40 variables de données et 29 pour 256. Cette famille admet ainsi un calcul polynomial des supports en choisissant l’arbre. [Construction et vérifications](../../../laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.md)

**Une preuve courte du blocage dans tout ordre.** Pour n = 8m, regardons les 4m positions lues en premier par un diagramme. Au moins 2m de leurs indices sont entre m et 7m. L’un des intervalles [m,5m] et [3m,7m] contient donc au moins m de ces indices. Notons p sa borne gauche et sélectionnons-y m indices. Chacune des 2^m configurations de leurs bits peut être complétée sur les 3m autres positions du préfixe pour obtenir le même poids p. Si deux configurations diffèrent à l’indice i sélectionné, donnons aux 4m bits du suffixe un poids i−p, compris entre 0 et 4m. Le mot entier a alors le poids i dans les deux cas et les deux réponses diffèrent. Ces configurations imposent donc 2^m fonctions distinctes sur le même suffixe. Un diagramme ordonné doit pouvoir les distinguer dès cette coupure. Cette preuve de l’exploration B suffit pour une infinité de tailles. [Confrontation des trois dérivations](../../../laboratoire/01_PROBLEM/cycle-0004/confrontation.md)

## Liaisons

- précise : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (isole l’oubli comme obstacle pour une autre représentation que celle de)
- précise : [[1 - Fiches de fond/23-largeur-clique-privee|Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?]] (précise la dépendance du minorant au choix de l’arbre, à comparer avec le minorant sur tous les arbres de)

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/29-fusion-projection-diagrammes-sat.md`](../../../fiches/29-fusion-projection-diagrammes-sat.md)
