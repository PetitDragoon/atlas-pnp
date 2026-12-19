---
aliases:
  - "Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md"
---

# Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?

Statut — Blocage ouvert. Constat d’une reconnaissance de la direction du 29 novembre 2026, par deux solveurs SAT ; non audité, rien au registre.  
Relevé — 2026-11-29  
Mots-clés — problème à promesse, polymorphisme, affectation fixante, Austrin–Håstad–Martinsson, majorité, arité, critère de dureté, coalition, vote, borne uniforme  
Concepts — barriere, borne, decision, recherche
Repasse — 2026-12-02, GPT (repasse complète, lot 3)

## Questions et réponses
**Peut-on toujours imposer la valeur d’une fonction qui respecte les règles en fixant un nombre borné de ses entrées, quelle que soit sa taille ?** Pour chacune des cinq tailles étudiées, de cinq à neuf entrées, le nombre à fixer dans le pire cas atteint la moitié du nombre d’entrées, arrondie à l’entier supérieur. Ces mesures laissent ouverte l’existence d’une borne commune à toutes les tailles.

**Que voit-on ?** Le nombre d’entrées nécessaires vaut 3, 3, 4, 4, 5 quand la symétrie a 5, 6, 7, 8, 9 entrées. C’est la moitié du nombre d’entrées, arrondie au-dessus.

**Le cas est-il classé pour autant ?** Non. Cinq tailles ne prouvent pas la croissance, et un autre critère de dureté reste possible.

## En mots simples

On étudie toutes les fonctions qui respectent un jeu de règles. Pour conclure que le problème est difficile, il faudrait que chacune de ces fonctions soit déjà déterminée par un petit nombre de ses entrées, et que ce nombre ne dépende pas de la taille de la fonction. On mesure ce nombre sur les petites tailles : il vaut la moitié des entrées, et grandit avec elles. Les fonctions responsables se comportent comme un vote : aucune petite coalition ne décide du résultat. Il manque donc soit une autre façon de montrer que quelques entrées comptent plus que les autres, soit un algorithme qui tire parti de ces votes.

## Ce qui manquait

Un entier t tel que tout polymorphisme plié et idempotent du couple (A, OU₅), avec A = {00111, 01011, 01100, 01101, 10001, 10010}, admette une affectation partielle de taille au plus t qui fixe sa valeur, à toute arité. Aucune affirmation du registre ne porte cet énoncé.

## Témoin

- Plus petite taille suffisant à tous les polymorphismes : 3, 3, 4, 4, 5 aux arités 5 à 9. Les réponses « aucun » viennent de CaDiCaL et de Kissat, d’accord entre eux aux arités 7, 8 et 9 ; les témoins sont recontrôlés par le programme du carnet. [Relevé](../../../laboratoire/07_EXPERIMENTS/promesses/cas16-resultats.txt)
- À l’arité 7, un témoin exige quatre entrées ; à l’arité 9, un témoin en exige cinq et n’est pas symétrique.
- Aucune preuve d’insatisfaisabilité n’a été conservée ni vérifiée. L’arité 10 n’est pas calculée.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un critère de dureté qui demande un choix borné d’entrées compatible avec les identifications de variables, sans exiger qu’il fixe la valeur. C’est ce qui a servi pour le couple (R, NAE₄) du [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|cycle 78]].
- Un critère portant sur l’influence des entrées plutôt que sur des coalitions décisives.
- À l’inverse, un algorithme : des symétries qui votent à toute taille sont souvent le signe d’un problème facile.
- Familles : spectral, construction · sphère de départ : complexité et algorithmes · sphère visée : combinatoire et graphes ou analyse (influences sur le cube).

## Conditions de réexamen

- Le calcul aux arités 10 et 11 montre que la taille cesse de croître.
- Une publication classe le cas nº 16 ou l’un des 81 cas qui en dépendent.
- Un critère de dureté publié accepte une taille proportionnelle à l’arité.

## Pièces

[[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|État de l’art et reconnaissance]] · [Programme](../../../laboratoire/07_EXPERIMENTS/promesses/cas16_sat.py) · [Relevé](../../../laboratoire/07_EXPERIMENTS/promesses/cas16-resultats.txt)

## Autres questions

**Qu’espérait-on ?** Que chaque symétrie du cas nº 16 soit décidée par un petit nombre de ses entrées, le même à toute taille. Le théorème 2.15 d’Austrin, Håstad et Martinsson donnerait alors la NP-dureté.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|Où sont les petits problèmes à promesse booléens encore ouverts ?]] (isole l’obstacle à l’emploi du critère de fixation bornée relevé dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|Le couple à promesse (R, NAE₄) est-il facile ou difficile ?]] (relie ce blocage au choix borné qui a suffi pour le couple classé dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`](../../../fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md)
