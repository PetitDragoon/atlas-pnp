# Lot 2 · Approximation, hasard, logique, indécidabilité, calcul dans d'autres objets

Toutes les fiches portent sur des prépublications OpenAI (sept.–nov. 2026), lues par un seul lecteur, sans audit indépendant ni compilation Lean locale. « Annoncé » = énoncé par la prépublication, non vérifié au-delà.

### 102 · Jeux uniques et seuils
1. Aucun algorithme polynomial déterministe ne franchit les seuils de Unique Games, Max-Cut (α > α_GW), Vertex Cover (< 2), Min-UnCut et DFVS (tout facteur fixé), sauf si P = NP.
2. Annoncé, conditionnel ; trois résultats inscrits au catalogue Lean, non compilés.
3. A6 : réduction à écart depuis 3-SAT ou Label Cover. A13 : la constante α_GW vient de la relaxation semi-définie.
4. La réduction. Le corollaire 8.1 exige aussi un témoin OPT < SDP.
5. CYC-0037 : sur le cercle signé, OPT = SDP = 1, donc pas de témoin strict (C-296).
6. F8 : transfert de difficulté, pas une absence inconditionnelle. **Faible.**

### 105 · Jeux 2-à-1 à complétude parfaite
1. Distinguer un jeu 2-à-1 de valeur 1 d'un jeu de valeur ≤ δ est NP-difficile.
2. Annoncé ; pas d'entrée Lean ; preuve d'accord (§4–7) non reproduite.
3. A6 ; la correction repose sur un test d'accord à plusieurs niveaux.
4. La réduction ; un modèle donne un étiquetage cohérent.
5. CYC-0036 (fibres 2, 1, 1, 2 de la garde) ; CYC-0029 (normalisation : exactement une clause violée).
6. F8, gadget local qui préserve l'écart. **Faible.**

### 106 · Ensemble indépendant dans un graphe 3-colorable
1. Séparer « 3-colorable » de « tout ensemble indépendant < δn » est NP-difficile.
2. Annoncé ; déclaration inscrite à l'index Lean, non compilée.
3. A6 via Label Cover ; A13 : peu de coordonnées d'influence ≥ β, en nombre indépendant de la dimension.
4. La réduction ; une coloration par arcs du cercle.
5. CYC-0040 : D_i² = ¼ Pr[le basculement change le verdict], qui tombe à 2^-(s+1). Un seuil fixe manque des états essentiels.
6. F8 ou F9 ; la fiche montre déjà l'échec du seuil fixe sur la famille du laboratoire. **Faible.**

### 103 · L = RL = BPL
1. Pas une absence : simulation déterministe en espace logarithmique des décideurs probabilistes à écart borné.
2. Annoncé ; résultat principal inscrit à l'index Lean.
3. Aucune technique du catalogue (résultat positif).
4. Un algorithme déterministe qui estime l'acceptation par une médiane.
5. CYC-0018 (double allumage 1/16 contre 0 à marges égales, C-182) ; CYC-0009 (borne sur tous les circuits non fournie).
6. F10 : il faudrait une machine lisant les clauses avec un écart garanti ; la fiche obtient un facteur 2^O(k). **Faible.**

### 133 · Weisfeiler–Leman
1. M3, sans hypothèse : décider ≡_k exige n^(ck) pour k ≥ k0. M1 : pas de O(n^(ck)) sous ETH. M2, M4 : EXPTIME-complétude. Dans M1, l'équivalence a lieu exactement quand aucun choix compatible n'existe.
2. Annoncé ; aucun titre à l'index Lean.
3. A6 (M1, M2, M4) ; M1 compare des nombres d'homomorphismes depuis des graphes de petite largeur arborescente. Mécanisme de M3 : non dit par la fiche.
4. Une paire de graphes X0, X⋆.
5. CYC-0032 traduit en cinq groupes : U a 0 choix compatible, S en a 1. CYC-0038 : l'extraction des domaines manque.
6. F11 : il faudrait des détecteurs invariants par ≡_k et une paire de M1 réalisée en clauses. **Plausible.**

### 243 · Calcul sans choix avec comptage
1. Aucun programme CPT ne décide les systèmes linéaires modulo 3, pourtant dans P (M1). CPT + WSC est strictement plus fort (M2).
2. Annoncé ; M1 à l'index Lean, non compilé ; M2 absent de l'index.
3. A8 : les symétries de la grille contrôlent les objets construits. A2 : une charge totale non nulle modulo 3 interdit la solution.
4. Deux grilles de charge 0 et 1, indiscernables pour chaque programme dès que L est assez grand.
5. CYC-0032 (inclusion-exclusion 0 contre 1) ; CYC-0038 (choix WSC entre copies).
6. F11 : traduire les grilles en instances dans CPT et y exprimer le détecteur. **Plausible.**

### 136 · PCP pour PPAD
1. Pas une absence stricte : réduction quasi linéaire d'End-of-Line vers un circuit généralisé approché, décodable malgré une fraction δ de portes fausses.
2. Annoncé ; non indexé en Lean.
3. A6. Une ligne fausse rend non nul un reste modulo Z^h − 1 (proche de A10). A9 sert à l'existence (point fixe).
4. Un circuit et un décodeur.
5. CYC-0013 (mot absent par les sommes de Walsh ; un support à 11 mots les trompe) ; CYC-0018 ; CYC-0033.
6. F8, recherche totale. **Faible.**

### 376 · Navier–Stokes qui calcule
1. Aucun algorithme ne décide si la particule entre dans la bande pour les forces compilées.
2. Annoncé (neuf prépublications) ; pas de Lean ; aucune simulation.
3. A6 depuis l'arrêt, donc A5 en amont.
4. Un compilateur machine → force ; un registre en base Λ.
5. CYC-0040 (codes {4/9} contre {5/9, 7/9}, disjoints) ; CYC-0018 (verdict transporté, sans coût).
6. Aucune borne polynomiale en jeu. **Aucun.**

### 004 · Hilbert X sur ℚ
1. L'existence d'un zéro rationnel est indécidable (degré 0′), même en degré ≤ 4.
2. Annoncé ; M1 utilise M2 (2-converse elliptique, sous corang 0 ou 1) ; pas de Lean.
3. A6 : réduction de Turing depuis le cas entier par des tests finis.
4. Une suite effective de tests ; des courbes auxiliaires.
5. CYC-0018 : porte ET ; sans équations de bit, (2, 1/2, 1) est un faux zéro.
6. La fiche dit que l'indécidabilité ne borne pas la restriction booléenne. **Aucun.**

### 242 · Témoin diophantien unique
1. Pour m, D fixés, l'existence d'un zéro naturel est indécidable, même avec la promesse d'au plus une solution.
2. Annoncé ; `OAI.SingleFold.main` à l'index, non compilé.
3. A6 : spécialisation d'un ensemble énumérable indécidable ; unicité par courbe de rang un et Pell.
4. Un polynôme à témoin unique ; des sélecteurs de cas (lemme 2.2).
5. CYC-0047 (pivot déterministe) ; CYC-0036 (prolongements 1, 0, 0, 1, 2, 2, 2, 2).
6. F12 (réductions parcimonieuses) ; manque une borne polynomiale sur les certificats. **Faible.**

### 250 · Boone–Higman
1. Pas une absence : mot décidable ⇔ plongement dans un groupe simple de présentation finie (F∞ en M2) ; groupe universel F∞ (M3).
2. Annoncé ; M3 à l'index Lean.
3. Aucune ; la réciproque lance deux semi-décisions en parallèle.
4. Un plongement ; un monoïde qui teste l'égalité d'indices.
5. CYC-0044 (E_ab E_cd = E_ad ou 0 ; J² = I ; accord sur 16 mots).
6. F7 ; la fiche note que deux indices perdent une contrainte ternaire. **Faible.**

### 206 · Treillis de congruences
1. Représentabilité indécidable ; aucune fonction calculable ne borne le plus petit témoin (M1). Un treillis fini non représentable existe (M2).
2. Annoncé ; pas de Lean.
3. M1 : A6 (une borne calculable bornerait des solutions d'équations de circuits arithmétiques). M2 : A14 (entier de rigidité B uniforme sur tous les groupes) puis A18.
4. Le treillis de M2 ; un contre-exemple minimal décrit par Busy Beaver (M1).
5. CYC-0030 (classes x + U) ; CYC-0012 (projections binaires pleines).
6. F1, si une rigidité uniforme valait pour tous les circuits. **Faible.**

### 380 · Programmation linéaire et diamètre
1. M2 : polytopes simples de diamètre superpolynomial, même avec des pas dans de petites faces. M1, positif : algorithme fortement polynomial avec certificats.
2. Annoncé ; comparateurs Lean sur les rationnels, non recompilés ; certificat de la glace recalculé exactement.
3. M1 : A7 (le certificat de Farkas est produit). M2 : A18, et A19 restreint aux marches entre sommets.
4. Un certificat de Farkas ; un polytope.
5. CYC-0020, C-205 : coupe à huit liaisons, 32 coefficients nuls, second membre −1. La 3-CNF complète à 3 variables a une relaxation réalisable en (½, ½, ½).
6. F4 : il faut un système plus fort que Farkas pour l'intégralité. **Plausible.**

### 140 · Mémoire et régression gaussienne
1. Avec M ≤ Ad² bits en une passe, réussir exige T ≥ c d ln(1/ε) mesures.
2. Annoncé (six prépublications) ; trois déclarations à l'index Lean, non compilées.
3. A12 (goulot de mémoire), A3 (l'information croît au plus de C d par bloc), A4 en M3 (coût de nommer une cellule).
4. Des répliques conditionnelles, outil de preuve.
5. CYC-0017 : la différence de collisions vaut Σ Var_F(q_F(y)) ≥ 0.
6. F9, modèle séquentiel restreint. **Faible.**

## (a) Trois ponts les plus prometteurs
1. **133 → F11.** La signature par paires de CYC-0032 est-elle invariante par ≡_k ? Pour quel k le graphe mots/clauses sépare-t-il U et S ? (La fiche : un tour suffit déjà.)
2. **243 → F11.** Traduire en 3-CNF les grilles de charge 0 et 1 (L = 2, 3). Un détecteur indifférent aux noms des variables les confond-il ? (Le lien avec les anneaux XOR est mon inférence.)
3. **380 → F4.** Sur la 3-CNF complète à trois variables, combien de coupes de Chvátal–Gomory, ou quel niveau de Sherali–Adams, rendent la relaxation irréalisable ? Calcul exact fini.

## (b) Techniques absentes du lot
A1, A11, A15, A16, A17. A9 et A10 n'apparaissent qu'en appui, sans prouver d'absence.

## (c) Techniques omises par le catalogue
- **A20 · Paire indiscernable.** Deux entrées de réponses opposées qu'une classe d'observateurs ne distingue pas (jeux d'Ehrenfeucht–Fraïssé, paires de WL, grilles CPT, signature du cycle 32). Prise : une équivalence préservée par la classe ; A8 n'est qu'un moyen de l'établir.
- **A21 · Pas de borne calculable du témoin.** Un problème à témoins vérifiables est décidable si et seulement si une fonction calculable borne le plus petit témoin (206, 004) : analogue calculable du « témoin polynomial » de NP.
