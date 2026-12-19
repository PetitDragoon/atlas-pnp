---
aliases:
  - "Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-la-forme-logique-sur-les-cercles.md"
---

# Une logique peut-elle confondre, sur un cercle de lampes, une formule sans solution et une formule qui en a ?

Statut — Reconnaissance de la direction, hors cycle : calculs sur de petits cercles et un raisonnement standard non audité. Les théorèmes cités ne sont connus que par leurs résumés. Rien n’est inscrit au registre des affirmations.  
Relevé — 2026-11-29  
Mots-clés — forme logique, Weisfeiler–Leman, logique à comptage, paire indiscernable, cercle de lampes, ordre, Immerman–Vardi, Cai–Fürer–Immerman, complexité descriptive  
Concepts — barriere, modele, decision, verification, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Deux formules dont une seule a des solutions peuvent-elles sembler identiques quand on compare chaque élément par son voisinage ?** Sur sept variables disposées en cercle, deux formules ont les mêmes couleurs et les mêmes effectifs à chaque tour du premier test. L’une n’a aucune solution et l’autre en a sept. Comparer les couples d’éléments les distingue dès le premier tour.

**Quelle est l’idée de la forme logique ?** Une logique faible ne « voit » qu’une partie d’un objet. Si elle confond deux formules de verdicts opposés, aucun procédé exprimable dans cette logique ne décide la question. C’est la technique de la [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|paire indiscernable]].

**Existe-t-il de telles paires sur les cercles du carnet ?** Oui au premier niveau, celui qui regarde une lampe à la fois avec ses voisines. À 7 lampes, deux formules de verdicts opposés y sont confondues.

## En mots simples

Deux formules sur un cercle peuvent avoir des réponses opposées tout en présentant les mêmes voisinages au premier examen. On donne à chaque point une couleur qui dépend de celles de ses voisins, puis on recommence. Dans l’exemple trouvé, les effectifs de chaque couleur restent identiques alors qu’une seule des deux formules a des solutions. Dès qu’on observe les points par couples, la différence apparaît. On ignore si ce second examen reconnaît toutes les formules au-delà des essais.

## Ce qui a débloqué

- **Familles** — logique, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Coder les variables, les règles et leurs incidences signées par un réseau, puis comparer deux réseaux à plusieurs niveaux d’observation.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Raffiner la couleur de chaque point d’après celles de ses voisins. — ancrage : « chaque point reçoit une couleur, raffinée selon les couleurs de ses voisins. »
- **Hypothèse qui rend l’outil applicable** — Pour être confondues, les deux formules doivent avoir les mêmes effectifs de couleurs à chaque tour. — ancrage : « Deux formules sont **confondues** à un niveau quand elles donnent les mêmes couleurs, en mêmes nombres, à tous les tours. »
- **Forme d’obstacle levé** — Il fallait deux formules de verdicts opposés que le premier niveau ne distingue pas. — ancrage : « À 7 lampes, deux formules de verdicts opposés y sont confondues. »
- **Ce que l’outil ne donne pas** — La séparation de toutes les formules essayées au deuxième niveau reste une observation sur de petits cas.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le test

Une formule devient un petit réseau : un point par lampe, un point par règle, un trait signé entre une règle et chacune de ses trois lampes. Le cercle est donné soit par des traits entre lampes voisines, soit seulement par ses règles de fenêtres.

- **Niveau 1** (1-WL) : chaque point reçoit une couleur, raffinée selon les couleurs de ses voisins. Il correspond à la logique à comptage à deux variables.
- **Niveau 2** (2-WL) : chaque couple de points reçoit une couleur. Il correspond à la logique à comptage à trois variables.

Deux formules sont **confondues** à un niveau quand elles donnent les mêmes couleurs, en mêmes nombres, à tous les tours.

## Mesures

**Les jumeaux du cycle 32.** U et S ont les mêmes comptes par paires de règles, mais ils sont séparés dès le premier tour du niveau 1. La confusion du cycle 32 tenait au tableau des paires, pas aux formules elles-mêmes.

**Une paire confondue au niveau 1.** Prenons une règle et toutes ses rotations autour du cercle. À 7 lampes :

| Formule | Solutions | Niveau 1 | Niveau 2 |
|---|---:|---|---|
| (¬1 ou 3 ou 7) et ses rotations | 0 | confondues | séparées au tour 1 |
| (¬1 ou 6 ou 7) et ses rotations | 7 | | |

Le même schéma se retrouve à 9, 11 et 13 lampes. Aux tailles paires de 6 à 12, aucune paire de ce type n’apparaît parmi les formules à une orbite.

**Le niveau 2 reconnaît chaque formule essayée.** Parmi les formules à une ou deux orbites, comptées à rotation et retournement près, le niveau 2 donne une signature différente à chacune : 191 formules à 6 lampes, 456 à 7 lampes, 848 à 8 lampes. Le niveau 1 n’en distingue que 14 classes. [Relevé](../../../laboratoire/07_EXPERIMENTS/logique/resultats.txt) · [programme](../../../laboratoire/07_EXPERIMENTS/logique/wl.py)

## Pourquoi le cercle ferme la voie

`[Inférence]` : au niveau 3, on peut marquer deux lampes voisines. Cela fixe un point de départ et un sens de parcours, donc un numéro pour chaque lampe. Chaque règle est alors décrite par les numéros et les signes de ses lampes, et la formule entière est reconnue. Ce raisonnement est classique ; il n’a pas été relu.

Sur des objets munis d’un ordre, la logique du point fixe exprime exactement les calculs en temps polynomial. C’est le théorème d’Immerman et Vardi. [Rappel du théorème](https://en.wikipedia.org/wiki/Fixed-point_logic). Prouver qu’aucune formule de cette logique ne décide les cercles reviendrait donc à prouver P ≠ NP : la forme logique ne facilite rien ici.

**Précision du cycle CYC-0080 (29 novembre 2026).** Un ordre circulaire posé sur les seules inconnues ne suffit pas à tout rendre visible. Sur les cercles de lampes, ce sont l’ordre **et** les signes des règles, qui nomment les deux valeurs de chaque lampe, qui ferment la voie. Voir [[2 - Constatations du laboratoire/2026-11-29-les-grilles-de-parites-et-la-forme-logique|les grilles de parités]].

## Où la technique garde sa prise

Sans ordre, des paires indiscernables existent à tout niveau. Cai, Fürer et Immerman construisent des graphes que la logique à comptage ne distingue qu’avec un nombre de variables proportionnel à leur taille. Atserias, Bulatov et Dawar en déduisent que la résolubilité des systèmes d’équations linéaires, pourtant rapide à décider, échappe à cette logique. [Cai, Fürer et Immerman, Combinatorica, 1992](https://people.cs.umass.edu/~immerman/pub/opt.pdf) · [Atserias, Bulatov et Dawar, *Affine systems of equations and counting infinitary logic*, 2009](https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf). Seuls les résumés ont été lus.

Dans le carnet, les objets de ce type sont les anneaux et les grilles de parités, sans ordre fourni. La famille 243 de la veille en donne une version modulo 3. `[Inférence]` : c’est là, et pas sur les cercles, que la forme logique pourrait produire une preuve d’absence. Elle viserait une classe de procédés (ceux qui ignorent les noms des lampes), pas tous les algorithmes.

## Limites

- Les mesures portent sur de petits cercles et sur des familles très symétriques. « Reconnaît chaque formule essayée » n’est pas un théorème pour le niveau 2.
- Le raisonnement du niveau 3 et la lecture du théorème d’Immerman et Vardi sur un ordre circulaire n’ont pas été audités.
- Les couleurs sont comparées par empreintes de 64 bits : une collision est très improbable, pas exclue.
- Le résultat ne dit rien de P contre NP. Il indique où cette forme du problème n’apporte rien.

## Provenance

Rédaction, programme et calculs : Claude (direction), le 29 novembre 2026. La question vient de la lecture de la veille par un contexte Claude Opus 5.5 ([lot 2](../../../laboratoire/02_LITERATURE/preuves-d-absence/lot2.md)) et de la [[3 - Veille OpenAI Math/openai-math-133|fiche de la famille 133]], qui avait déjà noté que les jumeaux sont séparés en un tour. Une relecture par une autre famille de modèles reste à faire.

## Autres questions

**Et aux niveaux suivants ?** Non, d’après cette reconnaissance. Dès qu’on regarde deux éléments à la fois, toutes les paires essayées sont séparées. À trois éléments, un raisonnement montre que toute formule est entièrement reconnue.

**Qu’en conclure ?** Sur un cercle, la technique n’a pas de prise au-delà du premier niveau. Le cercle joue le rôle d’un ordre, et sur des objets ordonnés la logique voit tout ce qu’un calcul rapide peut voir. La question redevient P contre NP.

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (éprouve la paire de formules jumelles du cercle par le raffinement de Weisfeiler et Leman, à partir de)
- résout : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (résout la question d’invariance posée par le pont de la forme logique de)
- précise : [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|Sous quelles formes peut-on poser P contre NP, et que demande chacune de construire ?]] (précise où la forme logique perd sa prise, forme ouverte par)
- prolonge : [[3 - Veille OpenAI Math/openai-math-133|Famille 133 · Ce que Weisfeiler–Leman peut distinguer sur deux formules de six lampes]] (prolonge la traduction des deux formules du cycle 32 étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-la-forme-logique-sur-les-cercles.md`](../../../fiches/2026-11-29-la-forme-logique-sur-les-cercles.md)
