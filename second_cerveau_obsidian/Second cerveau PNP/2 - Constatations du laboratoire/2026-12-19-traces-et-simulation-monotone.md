---
aliases:
  - "Quelles négations peut-on effacer dans un circuit à portes partagées ?"
origine: "laboratoire"
releve: "2026-12-19"
source: "fiches/2026-12-19-traces-et-simulation-monotone.md"
---

# Quelles négations peut-on effacer dans un circuit à portes partagées ?

Statut — CYC-0099 · Niveau 3 local · Relecture interne · Antériorité non revendiquée  
Relevé — 2026-12-19  
Mots-clés — SAT, 2-SAT, 3-SAT, 3-XOR-SAT, permissions, trace, circuit monotone, coloration, portes partagées, simulation monotone, largeur de négation  
Concepts — decision, transfert, coupure, recollement, borne  
Format — 2026-12-19, Codex

## Questions et réponses

**Une seule valeur du témoin peut-elle expliquer plusieurs refus ?** Oui. Si un motif impose 0 à une variable, la fixer à 1 suffit à exclure ce motif sur chaque table qui le contient. Pour exclure une parité ternaire par fixation de coordonnées individuelles, il faut les trois valeurs.

**Pourquoi regarder les chemins du circuit entier ?** Deux traces correctes peuvent choisir des fils différents du même OU. Après effacement des négations, une autre entrée peut combiner ces choix et être acceptée à tort.

**Que mesure le nombre de couleurs ?** Pour des traces et un marquage fixés, il donne exactement le nombre minimal de groupes dont les demandes de bits sont compatibles. Une copie du circuit par groupe suffit. Un circuit optimal peut coûter moins.

## En mots simples

Un témoin choisit des valeurs pour les variables. Les entrées du circuit disent quels motifs ces variables ont le droit de former. Pour effacer les négations, il faut éviter qu’une même permission soit à la fois exigée et interdite dans une preuve reconstituée. On rassemble les preuves compatibles et on garde leur partage à l’intérieur de chaque groupe.

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Deux interrogations avant ouverture, dix résultats mixtes parcourus chacune (bge-m3 local après reprise hors bac à sable, manifeste du 16 décembre antérieur à une fiche). Textes retenus lus intégralement.

- « traces négatives permissions » et « Quelles lectures négatives une trace de décision peut-elle justifier avec un même témoin ? » donnent en tête [[2 - Constatations du laboratoire/2026-12-15-traces-decision-et-conflits-de-lecture|Traces]]. Sa coupe compare deux preuves et facture les répétitions positives. Le premier passage lexical et la recherche complémentaire par expression régulière signalent aussi [[2 - Constatations du laboratoire/2026-12-16-cout-exact-compilation-permissions|Coût exact]], §5 pour la dualité de 2-SAT et §3 pour le partage.
- « simulation monotone XOR » ne donne aucune concordance complète. La question « Le partage des fils permet-il une simulation monotone de SAT ou XOR ? » retrouve au rang mixte 5 [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|Fils]], §§1–2 pour l’encodage et la facturation du changement de base. Aucune des trois fiches exploratoires sans cycle ne conclut pour les deux marquages proposés.

La seconde recherche « coloration graphe conflits traces » et « Quand la coloration d’un graphe de conflits entre traces permet-elle d’effacer les négations sans créer de faux OUI ? » retrouve Traces et Coût exact, sans la coloration de C. [Requêtes externes et portée](../../../laboratoire/02_LITERATURE/CYC-0099-recherche-c.md).

## Ce qui suffit

Pour chaque paire ou triple T de noms distincts parmi n ≥ 4, F₂ ou F₃ donne un bit de permission par motif. G donne deux bits par triple, un par parité. Pour un témoin x, Dₓ permet exactement sa valeur sur chaque table. Les OUI sont tous les majorants de ces minimaux.

Pour tout DAG exact à S portes ET et OU binaires, avec littéraux signés et constantes gratuits, choisir sur chaque minimal un témoin x, une trace qui accepte et au plus t coordonnées de x. Déplier les deux fils de chaque ET et un fils vrai par emploi de OU. Autoriser les répétitions. Sur cette trace, aucun prolongement de la fixation ne doit réaliser l’un des motifs visés par les lectures négatives marquées. Marquer tout ou, après les choix, seulement les négations qu’un ET atteint par un fils et dont il atteint le positif par l’autre dans l’union des parcours.

Relier deux minimaux si un positif de l’un est interdit par une négation marquée de l’autre. Pour le nombre chromatique χ du graphe et le minimum monotone M,

\[
 M+1\le (S+1)\chi\le (S+1)2^t\binom nt.
\]

Chaque fixation complétée à t coordonnées suivant le témoin donne une couleur possible. Dans chaque couleur, garder les arêtes parcourues, contracter les OU unaires et mettre les négations à 1. Tout conflit reconstitué aurait un plus bas ancêtre commun ET dans l’arbre déplié, donc serait marqué et séparerait deux traces de la couleur. Sans conflit, le mot réduit aux seuls positifs fait accepter le circuit initial. Par monotonie de la fonction, la copie ne crée aucun faux OUI. Tous les minimaux survivent, donc tous les OUI. Une porte conservée est payée une seule fois dans chaque couleur, même si sa sortie est réutilisée. Il faut ensuite χ−1 OU. Trouver les traces et les couleurs peut être coûteux.

## Où l’extension échoue

[Göös 2019, théorème 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf) donne le minorant pour l’incohérence sur les équations présentes. Fusionner les permutations et réaliser les unaires avec quatre noms auxiliaires coûte O(n³). Après avoir associé chaque motif à l’équation qui l’interdit, échanger ET et OU et inverser les constantes donne la satisfiabilité sur permissions à taille inchangée. Identifier les quatre permissions de même parité transporte la minoration de G à F₃ mais transforme un minimal en OUI élargi. Le paramètre de trace peut disparaître avec la trace elle-même. [Jukna 2018, lemme 3](https://eccc.weizmann.ac.il/report/2018/154/download/) facture des variables négatives distinctes, ici on facture des coordonnées du témoin.

Sur G, l’élimination linéaire donne un petit circuit signé. Une fixation par occurrence coûte trois coordonnées. Même une coupe de sortie à deux fils indispensables peut éviter tout conflit entre fils. La vérification par préfixes partagés de l’explorateur A peut éviter ces conflits à chaque ET des traces choisies en ignorant le contexte. Dans les deux variantes, la simulation prédirait un circuit monotone polynomial, impossible sur G. La faute consiste à déduire une compatibilité globale de contrôles locaux. Le DAG peut réutiliser un résultat et imposer sa cohérence plus loin. Les fils et constantes sont gratuits. Les XOR et les choix de pivots se paient en portes signées. Les XOR généraux sont exclus du modèle monotone. Une équation sur trois noms n’est pas une coordonnée gratuite du témoin.

## Portée après contradiction

Sur F₂, le contradicteur obtient mieux que le simple constat polynomial. Éliminer une variable par résolution en présence de m autres coûte au plus deux portes par paire non tautologique parmi les (2m+1)² paires, unités comprises. Après dualisation et sommation, M+1 ≤ 4n²(n−1). Les \(4\binom n2\) permissions essentielles imposent S+1 ≥ 2n(n−1), et \(2^t\binom nt \ge 2n\) dès t ≥ 1. La borne tient alors sans condition de trace. Pour t=0, le marquage local reste indécidé ici sur F₂.

Le nombre χ est exact pour la compatibilité des prescriptions. Il peut surestimer le nombre de copies nécessaires à la correction. Adjoindre par ET à la disjonction exhaustive le test p∨¬p donne deux couleurs et une seule copie suffit après effacement. À l’inverse, [l’expérience](../laboratoire/07_EXPERIMENTS/CYC-0099/experience.md) donne 768 faux OUI sur G à cinq noms pour le OU partagé de C.

Pour G et F₃, choisir δ > 0 tel que \(M \ge 2^{n^\delta}\) à partir d’un certain rang. Un décideur signé de taille S vérifie alors pour tout choix de traces minimales avec justification commune

\[
 t\log_2(2en/t) \ge \log_2\chi \ge n^\delta - \log_2(S+1),
\]

avec la convention zéro à gauche si t=0. La seconde inégalité vaut même sans justification commune. La première résulte de la borne binomiale usuelle. Pour S polynomial, t est donc au moins de l’ordre de \(n^\delta/\log n\). La simulation ne montre pas que de tels DAG soient impossibles. Un petit reconnaisseur des seuls minimaux de F₃ peut tester une permission par table et leur accord sur les intersections. Il rejette aussi des OUI plus grands. Reste à exploiter l’obligation d’accepter ces entrées élargies tout en rejetant les NON. Aucun passage à tous les circuits de 3-SAT n’est acquis.

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0099/spec.md) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0099.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0099-audit.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-15-traces-decision-et-conflits-de-lecture|Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ?]] (précise pourquoi les négations pertinentes pour une simulation dépassent celles de la coupe de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|Combien de fois faut-il réutiliser un fil pour décider SAT ?]] (utilise les permissions et le coût des changements de représentation de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-16-cout-exact-compilation-permissions|Combien de portes faut-il pour compiler des permissions sur un hypergraphe ?]] (complète le contrôle binaire par une borne sans condition sur les traces dès une coordonnée dans le modèle de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-19-traces-et-simulation-monotone.md`](../../../fiches/2026-12-19-traces-et-simulation-monotone.md)
