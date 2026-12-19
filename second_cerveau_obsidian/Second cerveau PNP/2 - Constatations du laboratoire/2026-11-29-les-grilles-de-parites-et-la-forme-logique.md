---
aliases:
  - "Sans ordre, jusqu’où une logique confond-elle un système de parités sans solution et son jumeau ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-les-grilles-de-parites-et-la-forme-logique.md"
---

# Sans ordre, jusqu’où une logique confond-elle un système de parités sans solution et son jumeau ?

Statut — Cycle CYC-0080 clos au niveau 3 après audit. Le théorème central retrouve des résultats publiés ; le transfert au codage du carnet et les variantes de cercle sont propres au cycle. Tous les intervenants sont de la même famille de modèles.  
Relevé — 2026-11-29  
Mots-clés — forme logique, Weisfeiler–Leman, largeur arborescente, Cai–Fürer–Immerman, système de parités, Tseitin, paire indiscernable, logique à comptage, grille, anneau, ordre  
Concepts — barriere, borne, modele, decision, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**À quel niveau d’observation peut-on distinguer deux systèmes de parités de réponses opposées si leurs valeurs ne portent aucun nom ?** Sur un graphe simple connexe, sans ordre et sans noms pour les deux valeurs, le premier niveau qui distingue les systèmes est la largeur arborescente du graphe. Pour une grille carrée, ce seuil est la longueur du côté. Avec des arêtes multiples, il faut mesurer la largeur après avoir coupé chaque arête en deux.

**Peut-on les confondre ?** Oui, quand le système est donné sans ordre et sans dire laquelle des deux valeurs d’une inconnue est le 0. Le test de niveau k les confond tant que k est inférieur à la largeur arborescente du graphe, et les sépare ensuite.

**Est-ce nouveau ?** Non pour l’essentiel. Le seuil est publié pour une forme voisine, et l’idée remonte à 1992. Le cycle l’a transféré au codage du carnet et vérifié par trois programmes indépendants.

## En mots simples

Deux réseaux portent les mêmes règles à une différence de parité près, et un seul a une solution. Si les deux valeurs d’une inconnue ne sont pas nommées, on peut les échanger le long d’un chemin et ainsi déplacer la différence. Pour la déceler, il faut regarder ensemble assez d’éléments du réseau. Sur une grille carrée, le niveau nécessaire grandit avec la longueur du côté. Une étiquette qui rend la différence lisible change le résultat.

## Ce qui a débloqué

- **Familles** — transformation, logique
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Transférer au codage des équations de parité le seuil connu pour une représentation voisine du graphe.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Transférer le seuil d’indiscernabilité déjà établi pour une forme voisine au codage des deux systèmes. — ancrage : « Le seuil est publié pour une forme voisine, et l’idée remonte à 1992. Le cycle l’a transféré au codage du carnet et vérifié par trois programmes indépendants. »
- **Hypothèse qui rend l’outil applicable** — Le codage ne fournit ni ordre ni nom désignant la valeur zéro. — ancrage : « Oui, quand le système est donné sans ordre et sans dire laquelle des deux valeurs d’une inconnue est le 0. »
- **Forme d’obstacle levé** — Il fallait expliquer pourquoi aucun niveau fixé ne suffit pour toutes les grilles. — ancrage : « Il grandit donc sans limite : aucun niveau fixé ne décide tous ces systèmes. »
- **Ce que l’outil ne donne pas** — Pour les graphes de largeur au moins quatre, la séparation au seuil est théorique dans cette fiche.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le résultat

La **largeur arborescente** mesure à quel point un graphe ressemble à un arbre : 1 pour un arbre, 2 pour un anneau, L pour une grille L × L.

| Graphe | Largeur | Premier niveau qui sépare les jumeaux |
|---|---:|---:|
| arbre | 1 | 1 |
| anneau | 2 | 2 |
| grille 3 × 3 | 3 | 3 |
| grille L × L | L | L |
| tores 3 × 3 et 4 × 4 | 5 et 6 | 5 et 6 |

Les trois premières lignes sont aussi calculées, par trois programmes écrits séparément. Pour les graphes de largeur 4 ou plus, le calcul n’a observé que la confusion sous le seuil. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0080.md) · [expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0080-experience.md)

## Pourquoi la charge est invisible

Échanger les deux valeurs d’une inconnue le long d’un chemin déplace la charge d’un bout à l’autre du chemin sans changer la structure. Deux systèmes de même parité sont donc le même objet. La charge n’est écrite nulle part : elle n’existe que comme parité de l’ensemble.

## Ce qui rend la charge lisible

- **Une couleur ou un signe.** Si les équations sont colorées par leur second membre, ou écrites en clauses signées, le premier niveau sépare aussitôt.
- **Un cercle qui relie les valeurs.** Si un cercle passe par les valeurs de même étiquette, le niveau 2 sépare toujours.
- **Un cercle sur les inconnues seules ne suffit pas.** Le seuil reste la largeur du graphe.

Cela précise la [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles|reconnaissance sur les cercles de lampes]] : ce qui y fermait la voie n’est pas seulement l’ordre des lampes, c’est que les signes des règles nomment les valeurs.

## Ce que la critique a corrigé

Avec des arêtes doubles, le seuil n’est plus la largeur du graphe mais celle du graphe où chaque arête est coupée en deux : 2 pour deux sommets reliés par deux arêtes, dont la largeur vaut 1. L’énoncé initial, trop large, est inscrit comme réfuté.

## Sources

Le seuil pour la forme voisine : [Neuen, 2023](https://arxiv.org/abs/2304.07011) et [Roberson, 2022](https://arxiv.org/abs/2206.10321), relus par trois intervenants du cycle. L’origine : [Cai, Fürer et Immerman, 1992](https://people.cs.umass.edu/~immerman/pub/opt.pdf). Le lien avec les systèmes d’équations : [Atserias, Bulatov et Dawar, 2009](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf). [Relevé du bibliothécaire](../../../laboratoire/02_LITERATURE/CYC-0080-sources.md).

## Limites

- Une seule famille de modèles a rédigé, critiqué et audité. Une relecture par une autre famille reste à faire.
- Certaines sources n’ont été lues que par extraction automatique ou en source secondaire.
- Le tore de côté 5 ou plus dépend d’une prépublication non lue.
- La forme logique laisse l’obstacle P contre NP inchangé : elle ne vise que les procédés qui ignorent les noms.

## Provenance

Cycle CYC-0080 : bibliothécaire, trois explorateurs, démonstrateur, formalisateur, contradicteur et auditeur, huit contextes Claude Opus 5.5 distincts ; direction, carte, confrontation et expérience par Claude Fable 5.2. Affirmations C-477 à C-481.

## Autres questions

**De quels objets parle-t-on ?** D’un graphe dont chaque arête porte une inconnue 0 ou 1, et chaque sommet une équation de parité. Deux systèmes jumeaux : l’un a une solution, l’autre non, car un seul sommet y porte une charge.

**Combien vaut ce seuil ?** 1 pour un arbre, 2 pour un anneau, L pour une grille L × L. Il grandit donc sans limite : aucun niveau fixé ne décide tous ces systèmes.

**Qu’est-ce que cela prouve sur P contre NP ?** Rien. Ces systèmes se résolvent vite par élimination de Gauss. Le résultat borne une classe de procédés : ceux qui ignorent les noms.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-la-forme-logique-sur-les-cercles|Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ?]] (précise que nommer les valeurs, et non l’ordre seul, lève l’indiscernabilité constatée dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (applique la technique de la paire indiscernable du catalogue de)
- résout : [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?]] (établit un premier résultat audité pour la forme logique recensée dans)
- compare : [[3 - Veille OpenAI Math/openai-math-243|Famille 243 · Ce que le comptage peut distinguer sans choisir un ordre]] (rapproche les grilles de parités des grilles de charge modulo trois de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-les-grilles-de-parites-et-la-forme-logique.md`](../../../fiches/2026-11-29-les-grilles-de-parites-et-la-forme-logique.md)
