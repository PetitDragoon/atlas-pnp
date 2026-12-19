# Comment prouve-t-on qu’une chose n’existe pas ?

Statut — Catalogue de travail de la direction, éprouvé sur 44 fiches de la veille par trois agents Claude Opus. Les exemples classiques sont cités de mémoire ; aucune source externe n’a été relue. Une passe de contrôle par une autre famille de modèles reste à faire.  
Relevé — 2026-11-29  
Mots-clés — preuve d’absence, impossibilité, borne inférieure, invariant, certificat dual, réduction, diagonalisation, paire indiscernable, contre-exemple, rang, restriction, indépendance, barrière  
Concepts — barriere, borne, transfert, verification, recherche, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Que peut-on montrer à quelqu’un pour qu’il puisse vérifier qu’aucune solution n’existe ?** Dans certains cas, un objet vérifiable exclut toute solution, par exemple un certificat incompatible avec son existence. Dans d’autres, deux entrées de réponses opposées que les observateurs autorisés confondent montrent qu’aucun de ces observateurs ne décide correctement tous les cas. Le catalogue décrit les techniques selon ce qu’elles demandent de construire.

**Lesquelles construisent quelque chose ?** Six : la réduction, le certificat dual, le contre-exemple, la recherche certifiée, la paire indiscernable et la simulation. Ce sont celles où des agents et un vérificateur peuvent travailler.

**La veille donne-t-elle un pont solide vers P contre NP ?** Un seul pont est jugé fort, et il ne va pas jusqu’au problème booléen. Huit sont plausibles. Les autres sont faibles.

## En mots simples

Chercher longtemps sans trouver de solution laisse ouverte la possibilité qu’il en reste une. Parfois on peut produire un objet dont la vérification exclut toutes les solutions à la fois. Si l’on veut écarter toute une famille de procédés, on peut aussi présenter deux entrées qui demandent des réponses opposées alors que chacun de ces procédés les confond. Pour choisir une preuve, il faut donc savoir à la fois ce qu’on cherche à exclure et ce qu’on peut vérifier.

## Le catalogue

- Familles : contradiction, construction · sphère de départ : complexité et algorithmes · sphère visée : logique et preuve, algèbre

« Prise » désigne ce que la preuve doit saisir pour fonctionner. La dernière colonne donne une famille de la [veille](../laboratoire/02_LITERATURE/preuves-d-absence/catalogue.md) où la technique sert, d’après les agents.

### L’objet se contredit lui-même

| Technique | Prise | Exemple classique | Dans la veille |
|---|---|---|---|
| Absurde et descente | un ordre bien fondé | irrationalité de √2 | 155, 005 |
| Diagonalisation | l’universalité | problème de l’arrêt | 137, 378 ; [VP ≠ VNP](2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md) |
| Compacité | une obstruction finie pour un objet infini | coloriage des graphes infinis | 158 |

### Une quantité tranche

| Technique | Prise | Exemple classique | Dans la veille |
|---|---|---|---|
| Invariant | une quantité conservée | damier amputé de deux coins | 243 |
| Quantité monotone | une quantité qui ne revient pas | entropie de Perelman | 379 |
| Monotone spectral multiplicatif | un homomorphisme monotone | spectre de Strassen | 379 |
| Comptage et compression | deux dénombrements | la plupart des fonctions exigent de grands circuits | 157 |
| Rang, degré, méthode polynomiale | une mesure algébrique sous-additive | borne de Mignon et Ressayre | 108, 135, 126, 319 |
| Estimation et rigidité | une inégalité valable pour toute solution | théorèmes de Liouville | 127, 370, 249 |
| Intégralité et taille | un entier non nul trop petit | irrationalité de e | 005, 017, 179, 304 |
| Obstruction de symétrie | un groupe | équation du cinquième degré | 243, 179 |
| Obstruction topologique | un invariant global | point fixe de Brouwer | 304, 249 |

### On transporte une impossibilité connue

| Technique | Prise | Exemple classique | Dans la veille |
|---|---|---|---|
| Réduction | une traduction fidèle | NP-dureté | 102, 105, 106, 376, 004 |
| Pas de borne calculable du témoin | décidable si et seulement si le témoin est borné | dixième problème de Hilbert | 206, 004 |
| Indépendance | deux mondes, l’un avec, l’autre sans | hypothèse du continu | 240, 244 |
| Barrière | un monde où la méthode se trompe | relativisation | 380 |

### Un objet positif exclut la solution

| Technique | Prise | Exemple classique | Dans la veille |
|---|---|---|---|
| Certificat dual | une dualité exacte | lemme de Farkas, théorème de Hall | 090, 095, 266, 380 |
| Paire indiscernable | deux entrées de réponses opposées qu’une classe d’observateurs confond | jeux d’Ehrenfeucht et Fraïssé | 133, 243 |
| Contre-exemple construit | la construction | contre-exemple de Borsuk | 284, 132, 192, 157 |
| Recherche exhaustive certifiée | une réduction à un nombre fini de cas | théorème des quatre couleurs | 158, 266 |

### L’objet petit s’effondre, la cible non

| Technique | Prise | Exemple classique | Dans la veille |
|---|---|---|---|
| Restriction et adversaire | une famille de restrictions | parité hors des circuits de profondeur bornée | 112 |
| Approximation | une classe simple et une distance | borne monotone de Razborov | 274, 095 |
| Goulot d’information | une coupure | complexité de communication | 140 |

## Ce que la veille enseigne

- **Trois techniques dominent** les 44 fiches lues : la réduction, le rang ou le degré, et le contre-exemple construit.
- **Presque tous les résultats sont « annoncés »** : les fiches ne rapportent ni compilation Lean rejouée ni audit indépendant.
- **Les preuves d’absence les plus nettes passent par un objet construit.** L’impossibilité de quatre bases non biaisées en dimension six, ou l’optimalité du réseau triangulaire, reposent sur un certificat que l’on peut vérifier.

## Les ponts retenus

Verdicts des agents, sévères par consigne. Chaque pont porte la première question qu’un cycle devrait poser.

| Pont | Verdict | Première question vérifiable |
|---|---|---|
| Famille 108 et la chaîne Lean de pequalnp.com | fort, hors du problème booléen | la formalisation indépendante de la borne sur les formes lisses compile-t-elle ? Oui, voir sous le tableau. |
| Famille 379 vers permanent contre déterminant | fort pour cette forme, faible pour P contre NP | la déclaration Lean de séparation compile-t-elle sans axiome ajouté ? |
| Familles 133 et 243 vers la forme logique | plausible | la signature par paires de CYC-0032 est-elle invariante par l’équivalence de Weisfeiler et Leman ? Sur les cercles, la voie se ferme au deuxième niveau : [reconnaissance non auditée](2026-11-29-la-forme-logique-sur-les-cercles.md). |
| Famille 380 vers la complexité des preuves | plausible | combien de coupes rendent irréalisable la relaxation de la 3-CNF complète à trois variables ? |
| Familles 090, 095, 266 vers la complexité des preuves | plausible | quel degré de certificat faut-il sur les cercles de n lampes, et croît-il avec n ? Il croît, d’après une [reconnaissance non auditée](2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md). |
| Familles 378 et 137 vers « un algorithme donne une borne » | plausible | quel exposant du solveur donnerait une borne en t^(1+ε) ? [CYC-0062](../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0062.md) en donne le dictionnaire. |
| Familles 284, 126, 157 vers la communication | plausible | un théorème de relèvement s’applique-t-il à ces constructions ? |
| Famille 319 vers les circuits | plausible | la mesure se transmet-elle par opération avec une perte contrôlée ? |

**Réponse à la première question du premier pont (29 novembre 2026).** La chaîne Lean de pequalnp.com compile sur la machine de l’auteur du carnet : dépôt public à la révision `34608804`, Lean 4.36.0 et Mathlib, 18 593 tâches, succès. L’énoncé `PEqualNP.Gct.L074` dit que, pour toute constante R, toute expression déterminantale limite du permanent d’ordre m a une taille au moins R·m² dès que m est assez grand. Il ne dépend que des trois axiomes standard (`propext`, `Classical.choice`, `Quot.sound`) : ni étape laissée en blanc, ni axiome ajouté. La direction a lu les définitions et les a jugées fidèles.

Ce que ce constat ne couvre pas : les axiomes de L073 et de L064, compilés mais non interrogés ; la relecture des preuves à la main ; l’identification avec la famille 108. La borne est polynomiale et porte sur « permanent contre déterminant », pas sur le problème booléen.

[Lot 1](../laboratoire/02_LITERATURE/preuves-d-absence/lot1.md) · [Lot 2](../laboratoire/02_LITERATURE/preuves-d-absence/lot2.md) · [Lot 3](../laboratoire/02_LITERATURE/preuves-d-absence/lot3.md)

## Limites

- Les exemples classiques et les attributions du catalogue viennent de la mémoire de la direction : à contrôler.
- Les fiches de la veille sont elles-mêmes des comptes rendus de seconde main de prépublications. Un résultat « annoncé » n’est pas établi.
- Le tri initial s’est fait sur les titres et mots-clés de 375 fiches : des fiches pertinentes ont pu être écartées.
- Les rapprochements entre une famille et une forme du problème sont des jugements d’agents. `[Inférence]` : aucun n’a été éprouvé par un cycle.
- Le pont avec pequalnp.com repose sur une identification probable entre la famille 108 et le manuscrit que ce site formalise ; elle n’est pas vérifiée.

## Provenance

Catalogue initial, tri des 375 titres et synthèse : Claude (direction). Lecture des 44 fiches et verdicts : trois contextes Claude Opus 5.5 distincts, la limite d’Astra étant épuisée. Voir aussi [les formes du problème](2026-11-29-formes-de-p-contre-np.md).

## Autres questions

**Pourquoi cette question ?** P ≠ NP est un énoncé d’absence : aucun algorithme rapide ne résout tel problème. Chercher un objet et prouver qu’il n’y en a pas sont deux tâches de nature différente.

**Combien de manières de prouver une absence ?** Vingt-trois dans ce catalogue : dix-neuf dressées d’avance, quatre ajoutées par la lecture de la veille.
