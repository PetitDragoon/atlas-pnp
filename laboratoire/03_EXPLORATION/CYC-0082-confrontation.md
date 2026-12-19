# CYC-0082 · Confrontation des trois explorations

Rédigée par la direction après l'ouverture des trois rapports scellés : A (énoncé et littérature), B (énoncé et carte), C (énoncé seul). Conventions de la carte : (H1) influence maximale minorée, (H2) influence totale au plus γ·arité, (H3) nombre borné de coordonnées influentes. Attention : la proposition 5 de C emploie (H1) et (H2) dans l'ordre inverse ; ce document suit la carte.

## Questions et réponses

**Les trois explorations s'accordent-elles ?** Oui, sur tout ce qu'elles ont en commun : le recompte, l'exclusion de la majorité et des familles très symétriques, la loi q* = (1, 1, 3, 0, 2, 2)/9, et le fait que la question décisive reste ouverte. Aucune contradiction de fond.

**Que reste-t-il à démontrer pour conclure ?** Une seule conjecture, formulée indépendamment par A (C2) et B (B5), et dont C montre qu'elle suffit : l'influence totale uniforme des symétries est bornée par une constante. Sous cette hypothèse, la condition 2-à-1 aléatoire suit (C, proposition 5), donc la NP-dureté sous la conjecture Rich 2-to-1.

## 1. Prémisses communes et recoupements

| Point | A | B | C | Statut après confrontation |
|---|---|---|---|---|
| Recompte, arités 3 à 5 : 7, 56, 1 046 symétries ; 7, 52, 851 unates | mesuré | mesuré | mesuré | **établi** : trois programmes indépendants, plus deux antérieurs |
| Arité 6 : 46 816 symétries, 33 496 unates | mesuré | mesuré (46 816) | mesuré | établi |
| Majorité non symétrie pour n impair ≥ 9 | calculé jusqu'à 51 | démontré pour les multiples de 9, mesuré jusqu'à 57 | **démontré pour tout n impair ≥ 9** (matrice explicite) | démontré (C, proposition 1) ; aucune symétrie symétrique d'arité ≥ 8 |
| Loi q* = (1, 1, 3, 0, 2, 2)/9 sur A, qui donne cinq lignes de biais 4/9 | lemme 2 (tailles de classes en q = 4/9) | théorème B1 | certificat dual, valeur du programme linéaire 4/9 | **trouvée trois fois indépendamment** : c'est l'objet central du cas |
| μ_q(f) ≥ 1/5 sur q ∈ [4/9, 1/2] | démontré pour toute symétrie (lemme 2) | démontré pour les croissantes (B1) | — | démontré (A, lemme 2), plus général que B1 |
| Influence totale uniforme maximale : 2,875 ; 3 ; ≈ 3,03 aux arités 5, 6, 7 | mesuré | mesuré, exact | mesuré, atteint par X_k | établi ; maximiseurs : parités de trois coordonnées corrigées |
| Influence maximale minimale sous μ_{1/2} | 0,375 ; 0,375 ; 0,3125 ; ≤ 0,297 ; ≤ 0,281 (arités 5 à 9) | descend jusqu'à ≤ 0,226 à l'arité 13 | 0,375 ; 0,375 ; 0,3125 ; ≤ 0,297 (5 à 8) | concordant ; **décroissance non expliquée** |
| (H1) à toute arité | ouvert | ouvert | ouvert | **ouvert** |

## 2. Mécanismes distincts

- **A · structure de coalitions.** Lemme 1 : aucune partition des coordonnées en trois parties de valeur 1 ; les parties de valeur 1 sont stables par réunion disjointe. Lemme 2 : densité au moins 1/5 sur les tranches de poids k ∈ [4n/9, n/2[. Lemme 3 : contraintes sur les fonctions du poids. Déterminant −1 de la matrice [A | 1] : aucune relation affine entre les mots de A.
- **B · familles paramétrées.** B2 : une symétrie à seuil linéaire a un poids maximal au moins W_P/81. B3 : les majorités signées symétries forment une liste finie de 12 fonctions, d'arité au plus 11. Familles à deux blocs : aucune quand les deux blocs ont au moins 8 éléments ; pour (t, t+1), aucune de t = 8 à 30 ; les symétries (7, 8) ignorent toutes le bloc de 8. O7 : la proposition 4.5 de BM relue sur le texte, elle n'utilise que (H1), (H2) et (H3).
- **C · structure abélienne et réduction.** Proposition 3 : la famille X_k, non unate à toute arité, démontrée par une vérification finie qui couvre tous les k. Proposition 4 : pour toute loi sur A, chaque ligne est fonction des quatre autres (corrélation maximale 1), donc l'outil de Mossel ne s'applique pas ; une parité corrigée sur r coordonnées n'est une symétrie que pour r ∈ {1, 3}. **Proposition 5 : si l'influence totale uniforme est bornée par une constante C, alors (H1) suit par le théorème des juntes de Friedgut (une fonction pliée a moyenne 1/2, donc n'est pas proche d'une constante), puis (H2) et (H3), puis la condition 2-à-1 aléatoire.** Proposition 6 : des symétries cycliques d'arité impaire arbitrairement grande rendraient la condition 2-à-1 aléatoire fausse ; aucune aux arités 9 et 11.

## 3. Points à trancher par la démonstration et la critique

1. **Le choix de la loi.** Le lemme 3.6 demande une seule loi Ω pour les trois hypothèses. Sous μ_{1/2}, tout se ramène à l'influence totale bornée (C, proposition 5). Sous Φ, (H1) semble plus robuste : Maj₇ complétée par des coordonnées fictives est une symétrie à toute arité ≥ 7, de valeur de Shapley maximale exactement 1/7, conjecture C1 de A. Mais l'influence de Shapley totale de X_k croît lentement (2 ; 2,6 ; 3 ; 3,29 ; 3,5 ; 3,67), et (H3) sous Φ reste à voir. Il faut dire quelle loi porte l'énoncé du carnet, et pourquoi.
2. **La décroissance sous μ_{1/2}.** L'influence maximale minimale descend jusqu'à au plus 0,226 à l'arité 13 (B). Maj₇ complétée a une influence uniforme constante de 20/64 = 0,3125 : les minimiseurs sont donc d'autres fonctions. Les identifier, et dire si leur influence totale reste bornée. Si l'influence totale restait bornée, Friedgut empêcherait l'influence maximale de tendre vers 0 ; une décroissance sans fin contredirait donc la conjecture C2.
3. **La forme du théorème de Friedgut** employée par C : la junte définie par un seuil d'influence θ(C, ε). C'est la forme de la preuve usuelle ; à relire sur une source (O'Donnell, chapitre 9).
4. **La caractérisation de BLP+AIP** (Brakensiek, Guruswami, Wrochna, Živný), citée de mémoire par B pour conclure que BLP+AIP ne résout pas le cas. À relire ; le bibliothécaire rapporte qu'AHM vérifient déjà que BLP+AIP ne suffit pas (annexe A.1).
5. **Les verdicts du solveur sans certificat** : arités 35 à 51 (A), 11 (C), et les « INCONNU » de B. Ne les compter que comme mesures.

## 4. État des obligations de la carte

| nº | État |
|---|---|
| O1 | rempli, établi par trois programmes |
| O2 | rempli aux arités 5 à 7 (exact), 8 à 13 en partie (bornes, témoins) |
| O3 | **ouvert** ; réduit à O5 sous μ_{1/2} (C, proposition 5) |
| O4 | rempli : les familles bloc-symétriques s'arrêtent avant que les deux blocs atteignent 8 ; les (7, 8) ignorent le bloc de 8 |
| O5 | **ouvert**, conjecture C2 = B5 |
| O6 | suit de O5 |
| O7 | rempli par B, sur le texte de BM |
| O8 | à rédiger à la démonstration |
| O9 | trois programmes, à unifier en un seul pour la démonstration |

## 5. Ce que la démonstration doit rendre

Un document unique, rédigé par un démonstrateur qui n'a pas exploré, avec :
- les énoncés démontrés et leurs preuves complètes : A, lemmes 1 et 2 ; C, propositions 1, 3, 4, 5 et 6 ; B, théorèmes B2 et B3 ;
- l'énoncé principal pour le carnet : **« Si l'influence totale uniforme des symétries pliées et idempotentes de (A, OU₅) est bornée, alors fiPCSP(A, OU₅) est NP-difficile sous la conjecture Rich 2-to-1 »**, avec la chaîne complète Friedgut, puis lemme 3.6 ou corollaire 3.8, puis proposition 4.5 de BM, puis théorème 3.4 ;
- la conjecture C2 avec ses appuis, et le point 2 de la section 3 traité au mieux ;
- un programme unique qui reproduit O1, O2 (arités 5 à 7) et O4, chaque témoin recontrôlé.
