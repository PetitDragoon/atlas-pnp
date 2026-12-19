---
aliases:
  - "Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-compter-sur-le-cercle-sans-croisement.md"
---

# Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?

Statut — CYC-0074 clos au niveau 3. Théorème démontré, critiqué, éprouvé par le calcul et audité ; priorité bibliographique indéterminée.  
Relevé — 2026-11-29  
Mots-clés — comptage, #P-complet, cercle, incidence planaire, deux pages, croisement, contour, écart formel zéro, interpolation, matrice de transfert, inclusion-exclusion, frontière, réduction, algébrisation  
Concepts — comptage, borne, transfert, recollement, verification
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Compter les solutions reste-t-il difficile quand les variables sont posées sur un cycle où trois voisines ne prennent jamais la même valeur, et que les clauses ajoutées se dessinent sans se croiser ?** Oui : dès que les clauses occupent les deux côtés du cycle, même sans croisement, compter est aussi difficile que compter les modèles d’une formule. On y ramène une formule dessinée sans croisement en plaçant des copies écartées de chaque variable ; le compte obtenu suit une loi régulière en fonction de l’écart, et sa valeur à l’écart zéro, déduite de plusieurs comptes réels, est le nombre de modèles. Le comptage n’est facile que si presque toutes les clauses tiennent d’un seul côté.

**Le comptage devient-il polynomial quand le graphe d’incidence est planaire ?** Non, sauf si tout comptage de modèles est polynomial : il reste #P-complet. C’était la question laissée ouverte par la fiche précédente. [C-462](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-462)

**Un bon accord des comptes prouve-t-il que la construction est correcte ?** Non. Avec un mauvais ordre des copies, le compte extrapolé reste juste alors que le cercle viole la promesse planaire. [C-464](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-464), réfutée.

## En mots simples

On compte les solutions d’un ensemble de variables posées en cycle, où trois voisines ne prennent jamais la même valeur, avec des clauses ajoutées. On pouvait espérer qu’interdire les croisements entre clauses rende ce comptage facile, comme dans d’autres problèmes dessinés sans croisement. Ce n’est pas le cas : on sait traduire toute formule dessinée sans croisement en une telle instance, à un détail près, car les copies d’une même variable ne peuvent pas coïncider. Ce détail se contourne en comptant pour plusieurs écarts entre copies, puis en déduisant la valeur à écart nul. Il ne reste qu’une facilité, quand presque toutes les clauses tiennent d’un même côté du cycle.

## Ce qui a débloqué

- **Familles** — réduction, algébrisation
- **Sphère de départ** — complexité et algorithmes (comptage des mots du cercle sous la promesse d’incidence planaire)
- **Transformation** — ranger les variables d’une formule planaire le long d’une courbe fermée par le tour d’un arbre, placer chaque variable en quatre groupes de positions et traiter l’écart entre copies comme un paramètre.
- **Sphère d’accueil** — complexité et algorithmes (comptage de modèles de formules planaires), algèbre (interpolation)
- **Outil** — étirement vers l’écart zéro : le compte suit une loi régulière en fonction de l’écart, et sa valeur à l’écart zéro, qu’aucun cercle ne réalise, se déduit de plusieurs comptes réels. — ancrage : « On y ramène une formule dessinée sans croisement en plaçant des copies écartées de chaque variable ; le compte obtenu suit une loi régulière en fonction de l’écart, et sa valeur à l’écart zéro, déduite de plusieurs comptes réels, est le nombre de modèles. »
- **Hypothèse qui rend l’outil applicable** — n pair, chaque clause sur des positions de même parité et aucun croisement entre clauses de même parité ; les clauses de dedans lisent la variable, celles de dehors sa négation, sur des positions de parité différente. — ancrage : « Ce cas équivaut à : n pair, chaque clause sur des positions de même parité, et aucun croisement entre clauses de même parité. »
- **Forme d’obstacle levé** — il fallait que les copies d’une même variable soient égales, alors que sur le cercle elles restent libres de différer à tout écart réel. — ancrage : « Les copies d’un même groupe sont écartées. À tout écart réel elles sont libres de différer, et le compte n’est pas celui de la formule. »
- **Ce que l’outil ne donne pas** — un comptage rapide hors du cas d’un seul côté ; le théorème s’appuie sur deux acquis de CYC-0073 que l’audit n’a pas rejoués, et le tour de l’arbre comme le tracé global des croisements n’ont été exécutés par personne.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le problème

Un cercle de n positions porte un bit par position. Trois positions consécutives ne portent jamais trois fois la même valeur. On ajoute des clauses de trois littéraux, chacune sur trois positions qui lui sont propres. La [[2 - Constatations du laboratoire/2026-11-29-compter-sur-le-cercle-est-difficile|fiche précédente]] montre que compter les mots est #P-complet pour un câblage quelconque. Elle laisse ouvert le cas où positions, fenêtres et clauses forment un graphe planaire. Ce cas équivaut à : n pair, chaque clause sur des positions de même parité, et aucun croisement entre clauses de même parité.

## Le résultat

Sous cette promesse, compter reste aussi difficile que compter les modèles d’une formule. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0074.md) · [Énoncé corrigé](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0074-reponse.md)

| Câblage | Comptage |
|---|---|
| Clauses d’un seul côté, sans croisement | polynomial |
| Un seul côté après retrait de h clauses | 2^h fois un polynôme |
| Deux côtés, sans croisement | #P-complet |
| Incidence planaire | #P-complet |

## L’idée, en mots simples

On part d’une formule dessinée sans croisement, avec ses variables rangées le long d’une courbe fermée et chaque clause d’un seul côté. Sur le cercle, chaque variable occupe quatre petits groupes de positions : un zéro, la variable, sa négation, un un. Les clauses de dedans lisent la variable, celles de dehors lisent sa négation, ce qui les place sur des positions de parité différente. Les copies d’un même groupe sont écartées. À tout écart réel elles sont libres de différer, et le compte n’est pas celui de la formule. Mais ce compte suit une loi régulière en fonction de l’écart. Sa valeur à l’écart zéro, qu’aucun cercle ne réalise, est le nombre de modèles. On la déduit de plusieurs comptes réels.

Pour ranger les variables sur une courbe, on fait le tour d’un arbre qui les relie. La courbe coupe chaque fil une fois ; on y place une copie de la variable, et des égalités à l’intérieur relient les copies.

## Ce que le calcul confirme

Sur onze formules d’une à huit variables, l’extraction en entiers exacts redonne le nombre de modèles : 2, 1, 0, 2, 6, 5, 7, 7, 11, 35 et 6. Le plus grand cas, les ensembles indépendants du cube, demande 113 cercles allant jusqu’à 38 000 positions. Chaque cercle passe deux tests indépendants de la promesse planaire. L’auditeur a retrouvé les mêmes valeurs avec son propre code, sur cinq formules dont deux nouvelles. [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0074-experience.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0074-audit.md)

## Ce que cela change pour la série

Sur ce cercle, trois leviers sont maintenant écartés : le type de contrainte ([[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|carte des symétries]]), le câblage disjoint, et l’absence de croisement. La seule facilité qui reste est une structure proche d’un arbre. La [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|fiche 43]] rappelle un cas où la planarité aide vraiment : la glace, comptée par couplages. Ici les clauses signées cassent ce mécanisme.

## Limites

- Le théorème s’appuie sur deux acquis de CYC-0073 que l’audit n’a pas rejoués.
- Le tour de l’arbre et le tracé global des croisements n’ont été exécutés par personne ; deux cas ont été dérivés à la main.
- Les sources citées (Hunt et collègues, Dyer et Greenhill, Vadhan, Pilz) ne sont pas relues par la direction.
- Aucune source trouvée ne publie ce résultat pour cette famille ; cela ne prouve pas qu’il est nouveau. La méthode d’étirement vers la longueur zéro, elle, est publiée.
- Le résultat porte sur le comptage. Il ne dit rien de P contre NP.

## Provenance

Recherche d’antériorité, exploration, démonstration, critique et réponse : sessions GPT-6.2 Astra. Énoncé, expérience et direction : Claude. Audit : contexte Claude distinct, avec son propre code.

## Autres questions

**Alors qu’est-ce qui le rend facile ?** Que les clauses tiennent presque toutes d’un seul côté du cercle. Si retirer h clauses suffit pour cela, le comptage coûte 2^h fois un polynôme. [C-463](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-463)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-29-compter-sur-le-cercle-est-difficile|Trouver un mot sur le cercle est facile ; les compter tous l’est-il aussi ?]] (résout le cas des incidences planaires laissé ouvert par)
- prolonge : [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?]] (complète la carte des sources de facilité, en écartant l’absence de croisement, dressée dans)
- compare : [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Ce que la cristallographie et la tomographie permettent de tester sur SAT]] (compare son comptage planaire difficile au comptage planaire exact de la glace par couplages décrit dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-compter-sur-le-cercle-sans-croisement.md`](../../../fiches/2026-11-29-compter-sur-le-cercle-sans-croisement.md)
