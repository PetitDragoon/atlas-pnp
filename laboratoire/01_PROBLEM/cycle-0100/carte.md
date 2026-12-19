# CYC-0100 · Obligations

## Ce que le carnet savait déjà

Le 19 décembre, `memoire.py mots "partition négations"` donne la famille 112 sans résolution de la cible. `mots "demi-clique"` et `rg -il 'Kardeş|Kardes|partition ordonnée' fiches/` retrouvent la [fiche du 7 décembre](../../../fiches/2026-12-07-clique-negations-a380-et-kardes.md), retenue et relue en entier. Deux recherches mots_sens.py -k 10, dix réponses examinées chacune après rétablissement de l’accès local à Ollama.

- « Quelle partition ordonnée les négations imposent-elles à un circuit monotone par morceaux ? » La résolution monotone et la veille du 4 décembre précèdent la fiche retenue, quatrième. Pas de caractérisation chiffrée identifiée.
- « Quel déficit de négations pour la demi-clique et quel témoin facile ? » Le premier résultat est la même fiche. Elle donne la restriction par jointure et isolés, le seuil entier et le budget mobile. Pas le test entre incomparables.

Le manifeste du 16 décembre est antérieur à une fiche QBF. Ce sondage ne prouve aucune absence. Le [rapport historique](../../08_DECISIONS/SESSION_REPORTS/CYC-0092.md), sa preuve et son audit confirment la comparaison. C-512@1 concerne notamment ⌊5 log v/4⌋, C-513@1 le budget mobile, C-514@1 l’antériorité au triplet natif. Toutes trois sont candidates au registre. CYC-0092 reste clos avec abandon de la veille comparative. La nouvelle question porte sur la représentation.

## Tests

1. Ordre. Geler les NON antérieurs. Justifier le premier désaccord, pas la croissance coordonnée. Tester des NON en cascade.
2. Coupes. À partir de 1, calculer chaque seuil de rang par un DAG monotone, y compris si le préfixe suivi devient fictif. Tester les branches vides.
3. Compatibilité. Inverser le passage à coût contrôlé sans dépenser un NON par classe. Vérifier le mot réellement produit, le partage et le cas T=0. Une contrainte de taille exacte peut disparaître sous simulation polynomiale.
4. Adversaire. Peut-on garder les mêmes mots en changeant les sorties ? Distinguer une preuve fondée sur le rang seul, une extraction de sous-cube et une minoration qui exige des valeurs sur des graphes incomparables. Tenter de casser le test par un découpage en poids égaux, sélection incluse. Éprouver le passage à plusieurs intervalles par classe.
5. Plafond. Si le test impose des domaines petits, borner la complexité maximale que leurs valeurs imposent. Chercher l’étape propre à H. Réfuter toute extrapolation à l’ensemble d’une classe par examen de sa largeur. Examiner les tailles paires et impaires et le coût complet, sans supposer la symétrie du circuit.
