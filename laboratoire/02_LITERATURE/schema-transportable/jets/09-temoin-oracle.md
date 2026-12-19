# Schéma transportable · Choisir un témoin cohérent sans oracle

Blocage traité : `fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md` (CYC-0062, CYC-0066). Rédigé le 2 décembre 2026. Document de travail, non indexé.

## Questions et réponses

**Dans quel cadre restreint sait-on choisir un témoin unique sans oracle ?** Le meilleur cas modèle est l'espace logarithmique. Reinhardt et Allender rendent univoque tout calcul non déterministe en espace logarithmique, avec un conseil. Ils isolent un chemin de poids minimal, puis certifient qu'il est minimal par comptage inductif. Ces deux ingrédients correspondent aux hypothèses H_s et H_c de CYC-0066 `[Inférence]`.

**Où la preuve transportable casse-t-elle ?** Au certificat de minimalité, c'est-à-dire la preuve qu'aucun autre calcul acceptant ne vient avant celui qu'on a choisi. Selon le cadre, quatre outils le fournissent : l'oracle NP, l'adversaire de l'alternance symétrique, le comptage inductif, ou une somme algébrique. Aucun ne passe pour une source de NE, dont les calculs acceptants peuvent être en nombre doublement exponentiel `[Inférence]`.

**Que peut attaquer un cycle ?** Trois transformations, classées par coût. (1) Transporter Reinhardt–Allender à l'échelle exponentielle. (2) Chiffrer la perte du lemme des témoins faciles. (3) Faire descendre d'un cran le sélecteur univoque de Li.

## Le schéma, transposé

Dans la preuve d'Alpöge, le corps fini donne gratuitement la multiplicité par l'élévation à la puissance p. Ici, l'espace borné donne gratuitement le certificat de minimalité, parce que les configurations sont en nombre polynomial et se comptent. Le blocage nommé, l'analogue de la multiplicité sur les entiers, est le certificat de minimalité pour une source de temps exponentiel `[Inférence]`.

## A · Routes abandonnées

1. **Rendre univoques les fonctions NP (Selman et coauteurs).** Si toute fonction multivaluée de NP avait un raffinement univoque calculable dans NP, la hiérarchie polynomiale s'effondrerait au niveau ZPP^NP (Hemaspaandra, Naik, Ogihara, Selman, SIAM J. Comput. 25(4), 1996) `[résumé seulement]`. C'est une impossibilité démontrée **sous hypothèse**, valable pour toutes les fonctions NP. Le carnet n'a besoin que d'une source dure : l'obstacle ne s'applique donc pas tel quel `[Inférence]`.
2. **Dérandomiser l'isolement de Valiant–Vazirani.** Klivans et van Melkebeek (2002) le font sous une borne de circuits forte pour E `[de mémoire]`. Ici, la route est circulaire, puisqu'on cherche justement une borne de circuits. Tentative arrêtée.
3. **Témoins faciles.** Impagliazzo, Kabanets et Wigderson (2002) montrent que de petits circuits pour NEXP donnent des témoins de description courte. Williams s'en sert pour descendre de E^NP à NEXP dans le régime superpolynomial (2010) ; Murray et Williams resserrent le lemme en 2018 `[de mémoire]`. CYC-0066 montre que toute perte polynomiale s ↦ s^p avec p > 1 détruit les budgets n·√(log n) et n·log n. Abandon pour le régime superlinéaire, sans impossibilité démontrée.
4. **Dans le carnet.** Choisir adresse par adresse sans connaître le compte exact donne des bits incohérents : C-433 est réfutée par le contre-exemple 001, 010, 100. C'est une impossibilité démontrée **pour ce sélecteur**. Pour un sélecteur déterministe, D₆ est nécessaire (C-431), mais seulement pour la méthode. Les deux ponts lus le 29 novembre réemploient le mécanisme bloquant (« le premier dans un ordre fixé »).

## B · Cas modèles déjà résolus

| Cadre | Résultat | Source |
|---|---|---|
| Espace logarithmique, non uniforme | NL/poly = UL/poly : chemin de poids minimal unique, minimalité certifiée par comptage inductif | Reinhardt, Allender, SIAM J. Comput. 29(4), 2000 `[résumé seulement]` |
| Espace logarithmique, graphes planaires | Accessibilité planaire dans UL, uniforme, poids calculés sans conseil | Bourke, Tewari, Vinodchandran, 2009 `[de mémoire]` |
| Couplages | Isolement par poids aléatoires, puis déterminant (Mulmuley–Vazirani–Vazirani, 1987) ; isolement déterministe en quasi-NC (Fenner, Gurjar, Thierauf, 2016) ; couplage biparti pseudo-déterministe en NC (Goldwasser, Grossman, 2017) | `[de mémoire]` |
| Constructions explicites | Algorithme univoque FS₂P pour l'évitement d'image, d'où S₂E ⊄ i.o.-SIZE[2^n/n] et des constructions pseudo-déterministes FZPP^NP | Chen, Hirahara, Ren, 2023 `[résumé seulement]` ; Li, arXiv 2310.17762 `[lu : résumé, § 1.1.2, remarque 4.9]` |
| Nombres premiers | Construction pseudo-déterministe en temps polynomial, pour une infinité de longueurs | Chen, Lu, Oliveira, Ren, Santhanam, 2023 `[de mémoire]` |
| Monde algébrique | VNP somme sur tous les calculs : aucun choix à faire | fiche `2026-11-29-deux-preuves-de-vp-vnp-par-la-methode` `[lu]` |
| Solution unique | Source non ambiguë : h = 1, choix inutile (C-432) ; aucune hiérarchie connue pour des sources à peu de témoins | audit CYC-0066 `[lu]`, appuyé `[de mémoire]` |
| Autoréductibilité | Recherche par préfixe avec oracle NP : c'est le cas que résout C-427 | réponse CYC-0062 `[lu]` |

La dernière ligne joue le rôle de Deligne : le cas est résolu, mais par l'outil qu'on ne peut pas transporter.

## C · Preuve transportable et point de rupture

**Reinhardt–Allender, le meilleur cas modèle.** Sa preuve a trois ingrédients.

- *Conseil* → paramètre a placé dans l'entrée de W. C-432 l'absorbe déjà, car la borne de circuits ne demande que l'existence d'un bon a pour chaque x. **Passe** `[Inférence]`.
- *Poids isolants*, de O(log n) bits par arête sur un graphe de taille polynomiale → poids décrits par O(n) bits sur des tableaux de 2^O(n) cases. **Passe seulement s'il y a peu de tableaux.** Avec au plus 2^(bn) tableaux, un poids donné par l'évaluation d'un polynôme sur un corps de taille 2^(cn) les sépare si c est assez grand. Avec 2^(2^O(n)) tableaux, aucun argument de comptage ne le garantit `[Inférence]`.
- *Comptage inductif* (Immerman–Szelepcsényi) → certification du compte exact, c'est-à-dire H_c. **Casse.** On y compte des configurations, en nombre polynomial. Une source de NE a des configurations de 2^O(n) bits. À l'échelle où ce comptage passe, l'espace linéaire, la source tombe dans E, et il faut de nouveau une hypothèse de type D₆ `[Inférence]`.

**Mulmuley–Vazirani–Vazirani.** La somme pondérée (le déterminant) lit le poids minimal sans certificat séparé. L'analogue est une somme sur les tableaux acceptants. Cette quantité relève d'une classe de comptage exponentielle, qu'on ne sait pas placer sous E^NP. **Casse sur la classe** `[Inférence]`.

**Chen–Hirahara–Ren et Li.** Une histoire canonique de la réduction de Korten, de description courte, et un sélecteur qui compare deux candidats au premier sommet où ils diffèrent. Ici, on descend de l'ordre lexicographique au niveau Δ₃E vers S₂E. Un cran plus bas, une alternance symétrique sans adversaire devient NE ∩ coNE, exactement la ligne H_c `[Inférence]`. **Casse** : sans adversaire, le candidat doit prouver seul sa minimalité.

**Monde algébrique.** On somme au lieu de choisir. En booléen, il faudrait une classe de comptage modulaire, qui n'est pas connue sous E^NP (fiche VP ≠ VNP). **Casse sur la classe.**

**Point de blocage nommé : le certificat de minimalité.** Il faut prouver, en temps 2^O(n) et sans oracle, qu'aucun calcul acceptant ne vient avant le calcul désigné. C'est la moitié co-non déterministe du choix. Elle sépare H_s, qui donne NE, de H_c, qui donne NE ∩ coNE, puis de D₆, qui donne E.

## D · Propositions

Classement par coût estimé `[Inférence]` : outils élémentaires d'abord, lecture d'un long article technique en dernier. Les valeurs face aux barrières viennent des sources ; « non analysé » signifie qu'aucune source lue ne se prononce.

**D1 · Reinhardt–Allender à l'échelle exponentielle.** Familles : combinatoire, probabilités. Départ : complexité et algorithmes (sélecteur de C-432). Accueil : combinatoire et graphes (chemin de poids minimal unique, comptage inductif). Outil : poids isolants à graine O(n) et comptage d'Immerman–Szelepcsényi. *Question* : pour une source à au plus 2^(bn) tableaux dont le compte n'est pas certifié, un comptage inductif sur un objet de taille 2^O(n), par exemple les préfixes de tableaux de longueur fixée, remplace-t-il la certification de H_c ? Ou force-t-il la source dans E, donc D₆ ? Critère : une hypothèse strictement entre H_s et H_c, ou une nécessité démontrée pour la méthode, à porter dans la mémoire des échecs. Barrières : relativisation, preuves naturelles, algébrisation : non analysé.

**D2 · Chiffrer le lemme des témoins faciles.** Familles : probabilités (dérandomisation), contradiction. Départ : complexité et algorithmes (W de C-427). Accueil : information (descriptions courtes, complexité de Kolmogorov bornée en temps). Outil : lemme de Murray et Williams (2018) pour un vérificateur fixé. *Question* : quel exposant de perte p ce lemme donne-t-il pour le vérificateur de C-427 ? Existe-t-il un régime de solveur, 2^(V^δ) avec δ·p < 1, où le transfert passe à NE sans autre hypothèse ? CYC-0066 a laissé ce point au niveau 1. Barrières : pour le lemme seul, non analysé. Pour l'argument complet de Williams (carte, argument 4) : relativisation : échappe ; algébrisation : échappe ; ces deux valeurs sont affirmées par l'auteur. Preuves naturelles : discuté (Williams, JACM 2014, § 1 `[lu par la carte]`).

**D3 · Le sélecteur univoque de Li, un cran plus bas.** Familles : logique, construction. Départ : complexité et algorithmes (sélecteur de C-427). Accueil : logique et preuve (alternance symétrique, jeu à deux prouveurs). Outil : histoire canonique de la réduction de Korten et sélecteur au premier désaccord (Li, 2023). *Question* : quand la relation est celle des tableaux d'une source de NE, le sélecteur privé d'adversaire exige-t-il exactement la certification du compte (H_c) ? Ou une hypothèse plus faible place-t-elle W dans NE ∩ coNE ? Barrières : relativisation : soumis (Li, § 1.1.2, « our results fully relativize », affirmé par l'auteur `[lu]`). Preuves naturelles : non analysé. Algébrisation : non analysé.

## Ce que le carnet savait déjà

Requêtes lancées depuis la racine du projet :

- `memoire.py mots "témoin canonique sélection"` : la fiche de blocage, plus trois familles sans rapport (198, 289, dépôt 45ck).
- `memoire.py sens "Comment choisir toujours le même témoin parmi plusieurs sans oracle NP ?"` : la fiche de blocage, les fiches 02 et 04, la méthode de vérification locale. Les relations renvoient au lien vers la fiche VP ≠ VNP (« somme sur tous les calculs »).
- `memoire.py sens "Isoler une solution unique, Valiant-Vazirani, témoin unique"` : aucune correspondance. `mots "Valiant Vazirani isolation"` : la veille CIKP 2008.
- `memoire.py mots "témoins faciles Kabanets"` : CIKP 2008, la fiche de blocage, des fiches sur MCSP sans rapport.
- `memoire.py sens "Peut-on se passer d'un oracle NP pour une borne de circuits dans E ?"` : le blocage, la fiche du solveur, MA_EXP ⊄ P/poly, la magnification.
- `mots_sens.py` sur le témoin canonique et l'isolement : CIKP 2008 et le blocage en tête ; sur la dérandomisation, la sélection et l'autoréductibilité : les formes de P contre NP, CIKP, la famille 103.

Lues en entier : la fiche de blocage, la fiche Riemann, la fiche du solveur, le bilan, la réponse et l'audit de CYC-0062 et de CYC-0066, la famille 378, la veille CIKP, la résolution MA_EXP, la carte, les familles de méthodes. Lu en partie : la fiche VP ≠ VNP.

Le carnet savait déjà : le goulot et ses trois hypothèses (D₆ ⟹ H_c ⟹ H_s), la réfutation de C-433, la perte fatale des témoins faciles, le contournement algébrique par sommation et l'isolement aléatoire de CIKP, sans gain de temps. Il ignorait Reinhardt–Allender, l'impossibilité conditionnelle de Hemaspaandra et coauteurs, et le sélecteur univoque de Chen–Hirahara–Ren et Li. La carte cite pourtant ce dernier parmi les travaux « non examinés ».

## Sources

- Hemaspaandra, Naik, Ogihara, Selman, *Computing Solutions Uniquely Collapses the Polynomial Hierarchy*, SIAM J. Comput. 25(4), 1996 ; notice ECCC TR96-027 `[résumé seulement]`.
- Reinhardt, Allender, *Making Nondeterminism Unambiguous*, SIAM J. Comput. 29(4), 2000 ; ECCC 1997 `[résumé seulement]`.
- Z. Li, *Symmetric Exponential Time Requires Near-Maximum Circuit Size: Simplified, Truly Uniform*, arXiv 2310.17762 `[lu : résumé, § 1.1.2, remarque 4.9]` ; Chen, Hirahara, Ren, arXiv 2309.12912 `[résumé seulement]`.
- Klivans, van Melkebeek 2002 ; Impagliazzo, Kabanets, Wigderson 2002 ; Murray, Williams 2018 ; Mulmuley, Vazirani, Vazirani 1987 ; Fenner, Gurjar, Thierauf 2016 ; Goldwasser, Grossman 2017 ; Bourke, Tewari, Vinodchandran 2009 ; Chen, Lu, Oliveira, Ren, Santhanam 2023 ; Immerman 1988, Szelepcsényi 1988 `[de mémoire]`.
- Pièces du carnet : C-427, C-431 à C-433 ; CYC-0062 et CYC-0066 (bilan, réponse, audit) ; carte des transformations du 1er décembre 2026 `[lu]`.
