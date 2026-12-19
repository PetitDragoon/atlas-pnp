---
aliases:
  - "Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-symetries-des-contraintes-du-carnet.md"
---

# Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?

Statut — CYC-0072 clos au niveau 3 pour les tables recalculées, niveau 2 pour le dictionnaire des structures. Carte interne ; pas de nouveauté pour le domaine.  
Relevé — 2026-11-29  
Mots-clés — théorème de Schaefer, polymorphismes, symétries de contraintes, langage contre structure, parités, 2-CNF, quotas, glace signée, portes dérobées, résidu  
Concepts — recherche, transfert, comptage, modele, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment savoir si un problème est facile parce que ses règles le permettent toujours ou parce qu’elles sont disposées d’une façon particulière ?** On teste si l’une des six opérations considérées préserve toutes les relations autorisées. Cette information classe le langage de contraintes. Une instance d’un langage difficile peut encore se résoudre facilement grâce à sa forme, par exemple si fixer quelques variables la ramène à des clauses de largeur deux.

**Que dit le théorème de Schaefer des contraintes du carnet ?** Sur treize gabarits relevés, huit ne sont préservés par aucune des six symétries : comme langages, ils sont NP-complets. Un neuvième, celui de la fiche 61, l’est aussi pour deux lectures de ses signes sur quatre, et garde une constante pour les deux autres : son verdict dépend du relevé exact de ses relations. Quatre sont polynomiaux : clauses positives, 2-CNF, égalités et opposition, constantes et implications. [C-454](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-454)

**Alors pourquoi le carnet en a-t-il résolu plusieurs ?** Par la forme de l’instance : peu de clauses hors parités, quelques variables à fixer ou à retirer, un arbre fourni, un cercle, deux occurrences par variable. Jamais par le type de contrainte.

## En mots simples

Les mêmes règles peuvent figurer dans des problèmes de formes très différentes. On vérifie si, parmi six opérations possibles, il y en a une qui conserve toutes les relations autorisées. Cela renseigne sur la difficulté du problème quand on peut disposer ces relations librement. Pour expliquer pourquoi un cas particulier se résout facilement, il faut aussi regarder comment les variables reviennent d’une règle à l’autre. Si le signe de certaines occurrences est incertain, il peut même manquer l’information nécessaire pour classer les règles.

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Distinguer ce que les opérations préservent dans le langage de ce que la disposition des contraintes permet sur une instance.
- **Sphère d’accueil** — algèbre
- **Outil** — Énumérer les opérations candidates et vérifier pour chacune si elle préserve toutes les relations du gabarit. — ancrage : « Le calcul est une énumération exhaustive, recalculée par l’auditeur avec son propre code. »
- **Hypothèse qui rend l’outil applicable** — Le critère porte sur un langage de contraintes booléennes dont les relations sont spécifiées ensemble. — ancrage : « Le théorème de Schaefer range tout langage de contraintes booléennes en « polynomial » ou « NP-complet » selon qu’une même opération parmi six (deux constantes, ET, OU, majorité, minorité) préserve toutes ses relations. »
- **Forme d’obstacle levé** — Il fallait distinguer un verdict qui tient au langage d’une facilité qui tient à la seule forme d’une instance. — ancrage : « Par la forme de l’instance : peu de clauses hors parités, quelques variables à fixer ou à retirer, un arbre fourni, un cercle, deux occurrences par variable. »
- **Ce que l’outil ne donne pas** — Pour le gabarit de la fiche 61, le verdict dépend de la lecture des signes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le théorème de Schaefer range tout langage de contraintes booléennes en « polynomial » ou « NP-complet » selon qu’une même opération parmi six (deux constantes, ET, OU, majorité, minorité) préserve toutes ses relations. CYC-0072 l’applique pour la première fois aux contraintes du carnet. Le calcul est une énumération exhaustive, recalculée par l’auditeur avec son propre code. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0072.md) · [Tables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0072-experience.md)

| Contrainte | Symétries |
|---|---|
| Clauses signées de largeur 2 | majorité |
| Clauses signées de largeur 3 ou 4 | aucune |
| Parités d’arité 3 ou 4 | minorité |
| Égalité | les six |
| Exactement un sur trois, pas tous égaux, glace | aucune |

## Trois sources de facilité

- **Le langage.** Les symétries des contraintes. C’est la moins explorée par le carnet : quatre gabarits seulement.
- **La structure.** La forme de l’instance. C’est elle qui explique presque tous les succès : inclusion-exclusion sur peu de clauses hors parités ([[1 - Fiches de fond/17-clauses-mixtes|fiche 17]]), fixation de quelques variables qui ramène à des 2-CNF ([[1 - Fiches de fond/28-supports-sat-par-resolution|fiche 28]]), retrait de deux variables laissant une largeur arborescente au plus deux ([[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure|deux voisins]]).
- **La promesse.** L’instance est garantie d’un certain type. Le carnet n’en nomme aucune ; un seul couple est repéré, « exactement un sur trois » inclus dans « pas tous égaux », sans usage établi.

## Un énoncé sorti de la critique

Pour la glace signée où chaque variable apparaît au plus deux fois, la satisfaisabilité équivaut à une condition de parité : chaque composante sans extrémité libre contient un nombre pair d’arêtes dont les deux occurrences ont le même signe. Le flot proposé d’abord était faux quand les signes coïncident. Le critère tient sur 714 018 instances énumérées. Il a un antécédent publié : sur une composante fermée, les sites sont les sommets d’un graphe eulérien signé, les variables ses arêtes, et deux occurrences de même signe font une arête négative. Un tel graphe connexe admet un flot partout égal à ±1 exactement quand son nombre d’arêtes négatives est pair. [Máčajová et Škoviera, *Nowhere-zero flows on signed eulerian graphs*, théorème principal (b)](https://arxiv.org/abs/1408.1703), qui attribuent ce cas à Xu et Zhang. Le raccord du cas à extrémités libres, par un sommet auxiliaire, n’est pas vérifié. [C-455](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-455) · [C-456](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-456), réfutée.

## Limites

- Le dictionnaire entre les structures du carnet et les notions connues (portes dérobées, largeur arborescente, deux occurrences) ne cite aucune source externe.
- Les huit relations du gabarit de la fiche 61 ne sont pas reconstructibles depuis les pièces.
- Le théorème classe des langages. Il ne sépare pas P de NP.
- Complément du 29 novembre 2026 : la réserve sur la fiche 61 et l’antécédent de la glace signée viennent d’une relecture GPT transmise par l’utilisateur. La direction a contrôlé la première sur l’audit du cycle, la seconde sur le texte arXiv. L’audit de CYC-0074 a jugé les deux révisions recevables : C-454 passe à « candidat », ses huit verdicts fermes sont repris dans C-465, et C-455 reçoit son antécédent.

## Outil

Le [calculateur de symétries](../../../laboratoire/07_EXPERIMENTS/symetries/polymorphismes.py) traite aussi les gabarits à promesse, pour la suite de la série. [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|État de l’art des quatre pistes]] · [[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|Problèmes à promesse ouverts]]

## Provenance

Inventaire, exploration, démonstration, critique et réponse : sessions GPT-6.2 Astra. Énoncé, calculateur, expérience et direction : Claude. Audit : contexte Claude distinct.

## Autres questions

**Qu’est-ce qui reste inexpliqué ?** Deux questions : le comptage sur le cercle à supports disjoints (CYC-0037) et l’origine du minimum de 2k clauses en résolution (CYC-0045).

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (applique la classification des langages de contraintes vérifiée dans)
- résout : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (explique par la structure, et non par le langage, le comptage sur peu de clauses hors parités de)
- résout : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (explique par la fixation de quelques variables vers des 2-CNF les projections de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (isole comme résidu le comptage pour tout câblage disjoint laissé ouvert par)
- précise : [[2 - Constatations du laboratoire/2026-11-28-quigley-minimum-largeur-quatre|Une déduction à quatre lampes par règle cachée]] (isole comme résidu l’origine du minimum de clauses démontré dans)
- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Une flèche cachée peut faire disparaître le dernier état de la glace]] (précise par un critère de parité la décision de la glace signée étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-symetries-des-contraintes-du-carnet.md`](../../../fiches/2026-11-29-symetries-des-contraintes-du-carnet.md)
