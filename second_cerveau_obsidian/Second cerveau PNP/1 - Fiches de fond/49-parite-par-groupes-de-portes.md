---
aliases:
  - "Reconnaître une parité calculée par plusieurs portes"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/49-parite-par-groupes-de-portes.md"
---

# Reconnaître une parité calculée par plusieurs portes

Statut — Résultat mathématique local et expériences reproduites de CYC-0014  
Relevé — 2026-11-28  
Mots-clés — SAT, XOR, parité gardée, portes OU et ET, trois ports, chaîne, 74 clauses, 117 clauses, projection existentielle, autarcie, 3-CNF  
Concepts — affine, coupure, compression, verification, modele, barriere, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment savoir si un groupe de clauses impose une parité entre trois fils quand rien n’indique lequel sert de sortie ?** On vérifie pour chacun des huit choix de valeurs s’il admet un prolongement aux variables privées. Si les quatre choix permis forment exactement une parité, on peut remplacer le groupe par une équation. Prendre toutes les clauses qui touchent les variables privées garantit que celles-ci ne servent pas ailleurs.

**Comment reconnaître une porte XOR à partir de ses clauses sans désigner sa sortie ?** On prend toutes les clauses incidentes à un groupe privé touchant trois fils, puis on teste les huit réglages de ces fils. Si les quatre réglages prolongeables forment une parité, on remplace le groupe par cette équation.

**Quel résultat cette reconnaissance donne-t-elle sur le bloc historique de 19 clauses ?** Deux groupes de neuf clauses fournissent deux XOR et la dernière clause relie le résultat à la garde. Les trois données ont huit mots admis avec la garde à un et quatre mots de parité paire avec la garde à zéro.

## En mots simples

Plusieurs portes peuvent imposer une seule relation entre trois fils. Pour retrouver cette relation, on essaie les huit façons de choisir les valeurs de ces fils. On garde chaque choix qui permet de satisfaire les clauses à l’intérieur du groupe. Si la liste obtenue est exactement celle d’une parité, une seule équation décrit ce que les autres clauses peuvent voir. Des clauses supplémentaires peuvent toutefois relier les groupes et empêcher de trouver une coupure à trois fils.

## Ce qui a débloqué

- **Familles** — décomposition, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Passer des clauses d’un groupe privé à la relation sur ses trois fils, puis remplacer le groupe reconnu par une équation de parité.
- **Sphère d’accueil** — algèbre
- **Outil** — Tester par prolongement chaque affectation des trois fils. — ancrage : « Pour chaque réglage de ces trois fils, elle vérifie s’il existe une affectation interne compatible. »
- **Hypothèse qui rend l’outil applicable** — Le groupe contient toutes les clauses incidentes aux variables internes retirées. — ancrage : « Prendre toutes ses clauses incidentes garantit que les variables retirées n’ont pas d’autre usage. »
- **Forme d’obstacle levé** — Les choix prolongeables sur trois fils peuvent justifier le remplacement de tout un groupe par une seule équation. — ancrage : « Si les quatre réglages prolongeables forment une parité, on remplace le groupe par cette équation. »
- **Ce que l’outil ne donne pas** — L’ajout de fils privés peut donner au moins quatre voisins extérieurs à chaque groupe tout en préservant la relation visible.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Trois portes réalisent l’identité `(u OU v) ET NON (u ET v) = u XOR v`. Un ensemble de clauses peut exprimer cette relation même si rien n’indique quel fil sert de sortie. La règle de CYC-0014 cherche dans les clauses un groupe de variables internes qui touche exactement trois autres fils. Pour chaque réglage de ces trois fils, elle vérifie s’il existe une affectation interne compatible. Si les quatre réglages admis sont exactement ceux d’une parité, on peut substituer une équation XOR au groupe. Prendre toutes ses clauses incidentes garantit que les variables retirées n’ont pas d’autre usage. Deux groupes peuvent ainsi partager un fil. [Règle et limite de taille](../../../laboratoire/01_PROBLEM/cycle-0014/regle.md) · [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md)

## La chaîne de 74 clauses

Le fichier qui mettait en échec la substitution des copies comporte un bloc de 19 clauses. Deux groupes de neuf clauses y réalisent deux XOR. La clause restante relie leur résultat à la garde. Si la garde vaut 1, les huit mots des trois données passent. Si elle vaut 0, seuls les quatre mots de parité paire passent. Le résultat tient pour toute longueur de la chaîne OU/ET étudiée. À 32 données, le moteur reconnaît 31 étages dans les 280 clauses du bloc. Dans 24 présentations recâblées du petit compteur, un repérage en aveugle retrouve les 19 indices et la parité signée. La fiche 47 avait retrouvé ces mêmes blocs en inspectant leurs quatre fils externes d’un seul coup. [DIMACS historique](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0014/experience.md) · [[1 - Fiches de fond/47-localiser-le-compteur-par-ses-quatre-fils|Repérage par quatre fils]]

L’interface à trois fils et le plafond logarithmique sur le nombre de variables internes donnent une borne polynomiale. On peut énumérer les triplets de fils et chercher les composantes connexes qu’isole leur retrait. La table demande au plus huit fois deux à la puissance du nombre de privés. La reconnaissance peut refuser tout en respectant cette borne. [Algorithme](../../../laboratoire/07_EXPERIMENTS/CYC-0014/espaces.py)

## Portée sous l’ajout d’une clause impliquée

Dans le DIMACS d’origine, les clauses $x_7 \lor \neg x_8$ et $x_7 \lor \neg x_{10}$ sont toutes deux impliquées. Ajoutées séparément, elles préservent les douze modèles complets et les quatre ports du bloc. Avec la première, le compilateur reconnaît les deux étages et conclut SAT à la racine. La seconde relie deux étages et le fait refuser au bloc comme à la racine. Le localiseur multibranche retrouve pourtant les vingt clauses du bloc et la même parité gardée dans les deux cas. La garantie de succès du cycle porte sur l’encodage OU/ET précisé dans la démonstration. [[2 - Constatations du laboratoire/2026-11-28-parite-deux-clauses-impliquees|Contrôle de robustesse]]

## Pourquoi les 117 clauses lui échappent

Deux variables privées supplémentaires figurent dans des clauses attachées à chaque ancien fil. Leur donner des valeurs opposées satisfait toutes ces clauses et conserve exactement les mêmes mots sur le bord. Pourtant chaque groupe privé a désormais au moins quatre voisins extérieurs, même si sa taille est illimitée. Au nœud de 39 clauses du nouveau fichier, la règle ne trouve aucune table. Le secours par clauses de largeur trois refuse aussi. Chaque mot rejeté a tous ses voisins immédiats admis, donc toute clause qui le rejette doit lire chacun des quatre bits. [3-CNF témoin](../../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire-3-donnees.cnf) · [Preuve pour toute longueur et mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0014/adversaire.md)

Une expérience distincte recherche une paire privée qui satisfait à elle seule toutes les clauses où elle apparaît. Cette affectation partielle s’appelle une autarcie. Le test retrouve les deux branches sur les 28 blocs renforcés et renommés. La question suivante est de caractériser les cas où de tels fils peuvent être éliminés avant la recherche d’une parité. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md)

## Liaisons

- résout : [[1 - Fiches de fond/41-substituer-les-copies-avant-parite|Substituer les copies privées avant de retrouver la parité]] (reconnaît les étages du contre-exemple OU/ET de)
- résout : [[1 - Fiches de fond/46-recabler-le-compteur-de-parite|Le compteur recâblé échappe au repérage]] (retrouve les étages sans orienter les fils du montage de)
- s'appuie sur : [[1 - Fiches de fond/47-localiser-le-compteur-par-ses-quatre-fils|Localiser le compteur à partir de ses quatre fils et de son comportement]] (compose des parités à trois fils pour retrouver le compteur localisé à quatre fils dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/49-parite-par-groupes-de-portes.md`](../../../fiches/49-parite-par-groupes-de-portes.md)
