---
aliases:
  - "Le couple à promesse (R, NAE₄) est-il facile ou difficile ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-un-couple-a-promesse-classe-difficile.md"
---

# Le couple à promesse (R, NAE₄) est-il facile ou difficile ?

Statut — CYC-0078 clos au niveau 3. Preuve de NP-dureté démontrée, critiquée, éprouvée par le calcul et auditée ; l’énoncé externe de dureté de Label Cover est lu par le bibliothécaire seulement ; antériorité non établie.  
Relevé — 2026-11-29  
Mots-clés — CSP à promesse, PCSP booléen, polymorphismes, mineurs, ensemble forçant, choix borné, Label Cover, NAE, un parmi quatre, BLP, AIP, classification  
Concepts — recherche, barriere, transfert, verification, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 15)

## Questions et réponses

**Comment montrer qu’un problème de contraintes est difficile quand ses symétries peuvent dépendre d’autant d’entrées que l’on veut ?** Pour le couple étudié, chaque symétrie normalisée possède une ou deux entrées qui, fixées à un, imposent la sortie quelles que soient les autres entrées. On en déduit un choix d’au plus quatre entrées par symétrie, compatible avec la fusion des entrées. Ce choix permet d’appliquer le critère publié de NP-dureté.

**Quelle propriété des symétries du couple donne la dureté ?** Toute symétrie, une fois sa sortie normalisée, a une ou deux entrées dont la mise à 1 force la sortie à 1. [C-472](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-472)

**Est-ce nouveau ?** On ne sait pas. Aucune preuve publiée n’a été retrouvée, mais le mémoire qui recense les cas ouverts n’a pas pu être lu en entier.

## En mots simples

Chaque contrainte porte sur quatre valeurs. On veut distinguer le cas où une affectation respecte partout la règle stricte de celui où toute affectation donne quatre valeurs égales dans au moins une contrainte. Une fonction qui transforme des solutions strictes en une solution de la règle plus souple peut dépendre de beaucoup d’entrées. Pourtant, en échangeant au besoin les deux valeurs de sortie, il suffit toujours de fixer une ou deux entrées à un pour imposer la sortie. On peut alors retenir au plus quatre entrées par fonction et, après une fusion, retrouver au moins l’une de leurs images parmi les entrées retenues pour la nouvelle fonction.

## Ce qui a débloqué

- **Familles** — combinatoire, réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Étudier les ensembles d’entrées qui imposent la sortie d’une symétrie, puis utiliser leur comportement quand on fusionne des entrées pour établir la dureté du problème.
- **Sphère d’accueil** — combinatoire et graphes (ensembles de coordonnées)
- **Outil** — La preuve du lemme de forçage part d’un ensemble minimal d’entrées sur lequel la sortie vaut un — ancrage : « On prend un plus petit ensemble d’entrées A dont la mise à 1 (les autres à 0) donne 1. »
- **Hypothèse qui rend l’outil applicable** — La règle forte autorise les quatre mots à un seul un ainsi que le mot 0011. La règle faible exclut les quadruplets constants — ancrage : « Du côté fort, la relation R admet cinq mots : 0001, 0010, 0100, 1000 et 0011. Du côté faible, NAE₄ demande seulement que les quatre valeurs ne soient pas toutes égales. »
- **Forme d’obstacle levé** — Même quand le nombre d’entrées dont dépend la sortie n’est pas borné, il suffit, après normalisation, d’en fixer une ou deux pour imposer la sortie — ancrage : « Ici, des fonctions très variées sont des symétries, certaines dépendant d’un nombre illimité d’entrées. Mais chacune garde un point d’appui : une ou deux entrées qui, mises à 1, décident de la sortie. »
- **Ce que l’outil ne donne pas** — La vérification par machine couvre le lemme de forçage. Les étapes qui conduisent du lemme à la dureté restent à formaliser.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le problème

Chaque contrainte porte sur quatre variables ordonnées. Du côté fort, la relation R admet cinq mots : 0001, 0010, 0100, 1000 et 0011. Du côté faible, NAE₄ demande seulement que les quatre valeurs ne soient pas toutes égales. On promet qu’une affectation satisfait R partout, ou qu’aucune ne satisfait NAE₄ partout, et il faut dire dans quel cas on se trouve. L’[[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|état de l’art]] range ce type de couple parmi les petits cas encore indécis. On savait déjà que l’algorithme standard, qui combine programmation linéaire et équations entières, échoue ici.

## L’idée, en mots simples

La difficulté d’un problème à promesse se lit dans ses symétries : les fonctions qui, appliquées à plusieurs solutions fortes, donnent toujours une solution faible. Si toutes ces fonctions ressemblent à « recopier une entrée parmi quelques-unes », le problème est difficile. Ici, des fonctions très variées sont des symétries, certaines dépendant d’un nombre illimité d’entrées. Mais chacune garde un point d’appui : une ou deux entrées qui, mises à 1, décident de la sortie. Il n’y a jamais trois tels points d’appui séparés. On peut donc désigner pour chaque symétrie au plus quatre entrées, de façon cohérente quand on fusionne des entrées. Un théorème publié en déduit la dureté.

## La preuve du point d’appui, en trois lignes

On prend un plus petit ensemble d’entrées A dont la mise à 1 (les autres à 0) donne 1. Si mettre à 1 tout le reste donne 0, alors A est une seule entrée et elle force la sortie. Sinon on prend un plus petit ensemble B du même genre hors de A : toute paire faite d’une entrée de A et d’une entrée de B force la sortie. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0078.md) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0078.md)

## Ce que le calcul confirme

Le couple a 1, 3, 15, 158 et 6 891 symétries normalisées aux arités 1 à 5, et 7 888 947 à l’arité 6. La propriété n’a aucun contre-exemple jusqu’à l’arité 9. Trois propriétés voisines, plus fortes, sont fausses dès l’arité 4 ou 5 ; la plus naturelle, « une seule entrée décide », est réfutée par la fonction [a + b + c > t]. [C-474](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-474), réfutée. L’auditeur a retrouvé ces valeurs avec son propre code. [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0078-experience.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0078-audit.md)

## Vérification par machine

Le lemme du point d’appui est depuis accepté par le noyau de Lean 4, contre une proposition figée d’avance : voir la [[2 - Constatations du laboratoire/2026-11-29-le-lemme-de-forcage-verifie-par-lean|fiche du lemme vérifié]]. Le reste de la preuve de dureté n’est pas formalisé.

## Côté algorithmes

Une exploration séparée, qui ne connaissait pas la piste de dureté, a cherché un algorithme. Elle en donne un quand peu de variables suffisent à toucher toutes les paires des deux dernières positions, et une instance à sept variables qui trompe les deux relaxations usuelles. [C-475](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-475)

## Limites

- La dureté s’appuie sur deux théorèmes d’un article de 2021 (Barto, Bulín, Krokhin et Opršal), lus par le bibliothécaire, non relus par la direction ni par l’audit. [Relevé des sources](../../../laboratoire/02_LITERATURE/CYC-0078-sources.md)
- L’antériorité n’est pas établie : le mémoire de Daoud (KTH, 2026) n’a pas été lu en entier. Au 29 novembre 2026, l’utilisateur signale que le lien vers son PDF est mort ; seul le résumé est accessible.
- La méthode de preuve est connue ; seul le classement de ce couple pourrait être nouveau. Un lecteur extérieur est nécessaire avant toute annonce.
- Le résultat classe un problème à promesse précis. Il ne dit rien de P contre NP.

## Corrections

- **2 décembre 2026, direction, sur réserve de GPT pendant la repasse complète (lot 15).** « La propriété n'a aucun contre-exemple jusqu'à l'arité 9 » : à l'arité 9, c'est une mesure faite par un seul programme. L'audit indépendant n'a reproduit la recherche que jusqu'à l'arité 8. Selon la règle de statut des calculs finis adoptée au cycle 82, l'absence de contre-exemple est donc un fait fini démontré jusqu'à l'arité 8 et une mesure exhaustive, à reproduire, à l'arité 9. Le classement du couple n'en dépend pas : il repose sur la preuve, pas sur cette recherche.

## Provenance

Consigne du cycle transmise par l’utilisateur. Antériorité, exploration, démonstration, critique et réponse : sessions GPT-6.2 Astra. Énoncé, calculs, relecture de la preuve et direction : Claude. Audit : contexte Claude distinct, avec son propre code. Suite de [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|la carte des symétries]].

## Autres questions

**Le problème est-il polynomial ou NP-dur ?** NP-dur, d’après la preuve du cycle. [C-473](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-473)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|Où sont les petits problèmes à promesse booléens encore ouverts ?]] (résout pour un couple précis la question des petits cas indécis recensés dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?]] (utilise le calcul des polymorphismes à promesse introduit par)
- compare : [[2 - Constatations du laboratoire/2026-11-29-compter-sur-le-cercle-sans-croisement|Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?]] (compare une preuve de dureté par les symétries au comptage difficile obtenu par interpolation dans)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-un-couple-a-promesse-classe-difficile.md`](../../../fiches/2026-11-29-un-couple-a-promesse-classe-difficile.md)
