# CYC-0100 · Arbres, classes et budgets

## Ce que le carnet savait déjà

Le 19 décembre, `memoire.py mots "partition négations"` donne la famille 112 sans résolution de la cible. `mots "demi-clique"` et `rg -il 'Kardeş|Kardes|partition ordonnée' fiches/` retrouvent la [fiche du 7 décembre](../../../fiches/2026-12-07-clique-negations-a380-et-kardes.md), retenue et relue en entier. Deux recherches mots_sens.py -k 10, dix réponses examinées chacune après rétablissement de l’accès local à Ollama.

- « Quelle partition ordonnée les négations imposent-elles à un circuit monotone par morceaux ? » La résolution monotone et la veille du 4 décembre précèdent la fiche retenue, quatrième. Pas de caractérisation chiffrée identifiée.
- « Quel déficit de négations pour la demi-clique et quel témoin facile ? » Le premier résultat est la même fiche. Elle donne la restriction par jointure et isolés, le seuil entier et le budget mobile. Pas le test entre incomparables.

Le manifeste du 16 décembre est antérieur à une fiche QBF. Ce sondage ne prouve aucune absence. Le [rapport historique](../../08_DECISIONS/SESSION_REPORTS/CYC-0092.md), sa preuve et son audit confirment la comparaison. C-512@1 concerne notamment ⌊5 log v/4⌋, C-513@1 le budget mobile, C-514@1 l’antériorité au triplet natif. Toutes trois sont candidates au registre. CYC-0092 reste clos avec abandon de la veille comparative. La nouvelle question porte sur la représentation.

## Déduction tentée

[Amireddy, Jayasurya et Sarma, arXiv 2301.00136v1, th. 4.3](https://arxiv.org/pdf/2301.00136#page=17) transforment un circuit booléen à t NON en arbre à requêtes monotones de hauteur au plus t+1. Suivre l’ordre fixé, interroger l’entrée du premier NON puis substituer sa sortie, réitérer et interroger la sortie finale. Chaque test résulte d’une restriction du DAG, donc coûte au plus s portes et le dernier fournit un prolongement monotone sur sa feuille. Le premier test qui distingue deux entrées comparables ordonne leurs mots. Reste à chiffrer la réalisation simultanée d’une partition donnée avec ses sorties et à dire quels tests d’incomparabilité résistent. Leur preuve §7 combine des indicatrices de chemins et des inversions partagées. Aucune priorité revendiquée sur ces procédés.

[Kardeş, version 1, §5](https://arxiv.org/html/2612.00464v1#S5), th. 5.2. Pour toute famille monotone dans P/poly et chaque entier c≥1 fixé, pour tout n assez grand, T=⌈log n⌉−c suffit en taille polynomiale. Ici n=b, compléter par zéro aux longueurs absentes. Le texte du théorème compte ⌈log n⌉, distinguer la mention de Fischer dans le résumé. La preuve groupe les poids positifs par 2^c, traite zéro à part, emploie le lemme 5.1 de coût n^{2^c+O(1)}(s+1) par bande et inverse ensemble les seuils internes. Pour c croissant cette majoration ne garantit plus un polynôme. Le §6 utilise aussi des coupes et prolongements monotones sous hypothèses supplémentaires.

## Contre-épreuve aux paramètres communs

[Kardeş, §2, lemme 2.1 et th. 2.3](https://arxiv.org/html/2612.00464v1#S2). À chaque v assez grand lire les b bits dans l’ordre des arêtes. Poser u=⌈(log b)^{5/2}⌉, d=⌊log(1+b/u²)⌋−1. Prendre le couplage parfait biparti sur u×u bits, puis d étages de majorité de deux copies du précédent et d’un couplage frais, blocs disjoints. Ignorer les bits restants. C’est le choix δ=1/2, ε>1. Cette fonction monotone dans P utilise (2^{d+1}−1)u² bits et demande au moins 2^{Ω(√u)} portes à T≤d. Elle n’est pas invariante par renommage. Ce contrôle n’a pas de seuil de clique. Pour comparer à seuil identique on peut aussi prendre le test facile « les k premiers sommets forment une clique », k=⌈v/2⌉.

[OpenGoat, L-clb-470, ligne 2838](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Outside/L_clb_470.lean#L2838). Original relu, SHA256 f433e7afc2452ff0b2075fbaa5e7bd8405b17c580b306eef156b0968445c630b, sans recompilation. Pour m=qp, p premier ≥q, ℓ≥2, ℓ(ℓ−1)≤a, 2a(r(⌊log m⌋+1)+3)≤r(r−1), 2^{T+2}≤p², circuit de fan-in ≤2 à ≤T NON décidant la r-clique, on a
S+2T+3 ≥ ⌊q/(4rℓ⁴(⌊log q⌋+1)²)⌋^ℓ.
Ordre des bits j(j−1)/2+i pour i<j, entrées indexées depuis zéro. Propager les constantes avant traduction.

Pour chaque grand v, L=⌈log v⌉, T*=⌊2 log v−16 log L⌋−6, q=L⁸, p premier entre ⌊v/(4q)⌋ et son double, ℓ=L, a=L(L−1), r=4L³. Par [C-513@1](../../05_PROOFS/DRAFTS/CYC-0092.md), m≤⌊v/2⌋, ajouter k−r sommets joints puis des isolés. Au même (v,k,T*) le minorant pour H est 2^{Ω(L log L)}. Δ*=16 log log v+O(1), contre ⌈log b⌉−d=5 log log v+O(1). Donc T*≤d finalement et le contrôle en P a lui aussi un minorant superpolynomial à T*. Aucune comparaison des optima ne suit. Au budget ⌈log b⌉−c fixé par c, le contrôle devient polynomial et une exclusion de H suffirait à exclure NP de P/poly.

## Veille depuis le 7 décembre

Recherches publiques « limited negation CLIQUE Andrades Kardeş December 2026 », « monotone decision trees negations circuits inversion complexity ». Notices [Andrades](https://arxiv.org/abs/2611.41792) et [Kardeş](https://arxiv.org/abs/2612.00464) en v1. [Index OpenGoat](https://opengoat.com/c/pnp/proofs/index.json) du 18 à 23 h 58 UTC, 88 685 lignes, SHA256 53bbcda278d1bcb8b40b7446ce1721939b0db815145afd823b14092c510cfc02. Recherche dans les énoncés depuis le 8 sur NE-N, CLIQUE et négations. Le 14, og-85b5dfdbffc2 annonce la réduction sans surcoût par blocs indépendants, og-8999deed0bfa une inversion chiffrée. Le 15, og-b7d075d411f2 vise une langue gardée. Notices seulement, aucune utilisée comme théorème. Aucun changement d’ordre identifié dans ce périmètre, pas de garantie d’exhaustivité.
