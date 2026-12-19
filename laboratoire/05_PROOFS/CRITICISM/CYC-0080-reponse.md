# CYC-0080 · Réponse à la critique

C1 à C10 : objections du contradicteur ; F1 à F9 : écarts du formalisateur.

## Points demandés

**(1) Blocs (C1) : acceptée.** Énoncé corrigé : « Dans la preuve de N 4.4, φ est un isomorphisme CFI(H, {u}) → CFI(H, {u₀}). Les bijections jouées par Duplicateur, de CFI(H, ∅) vers CFI(H, {u₀}), sont définies fibre par fibre et envoient chaque M_∅(w) sur M_{u₀}(w) (N 4.3 (1)). Chaque couple de pions reste au-dessus d’un même sommet de base. »
- **Lemme des fibres [ici].** Une bijection qui préserve les fibres conserve toute relation définie sans quantificateur à partir de la partition en fibres étiquetée. Cela couvre les sortes, PAIR, BLOC et la variante (i). Cela ne couvre ni (ii), ni (iii), ni A, ni C.
- **F6 : pas de décalage d’unité.** N 4.4 donne tw ≥ k ⇒ BP_k ; je l’applique à k + 1, puis N 4.2 + 5.1 ramènent à k-WL.

**(2) Jeu et WL (C2) : acceptée.** Reste une prémisse non lue, H : k-WL ⇔ jeu bijectif à k + 1 pions qui contrôle toutes les relations.
- INC, PAIR et BLOC, disjointes et lues sur les sortes, font de B un graphe à sommets colorés : H n’est requis que pour ces graphes, et pas pour B°.
- La variante (i) exige m ≥ 2.

**(3) Graphe simple (C3) : acceptée.** Les théorèmes 1 et 2 portent sur des graphes simples. Pour un multigraphe connexe sans boucle ayant une arête :
- le lemme 1 et le théorème 1 valent [ici] ;
- énoncé : « k-WL confond les jumeaux ⇔ k < tw(G^s) » [ext N, R ; plus H pour B].

Arête double : 2 (calculé par le contradicteur) ; tore 2 × 2 compris ; boucles exclues.

**(4) Portée (C5, F7) : acceptée.**
- *P sans ordre* : propriétés closes par isomorphisme, décidables en temps polynomial. *Procédé borné par k-WL* : il répond de même sur deux structures que k-WL confond.
- On a tw(K_{k+2}) = k + 1 (Helly, classique, non démontré ici). Sans W, la résolubilité sur B échappe donc à tout procédé borné par un k-WL fixé [ext N, R, H], à C^ω_{∞ω} [ext N, H], et au point fixe avec comptage [ext FPC].
- Elle est dans P sans ordre [ici, esquisse] : relire G sur paires et blocs, étiqueter, appliquer Gauss. La réponse équivaut au choix cohérent, donc ne dépend pas des étiquettes.
- Ce résultat **retrouve** Cai–Fürer–Immerman 1992 (non relu) et ABD th. 4 (lu par le bibliothécaire). Rien sur NP.

**(5) Cercles.**
- **(iii), C6 : acceptée.** « G connexe ; sur la classe des B(G, c) munies d’un successeur hamiltonien quelconque, 2-WL confond deux structures ⇔ elles sont isomorphes [ici] ; la résolubilité y est définissable dans C³_{∞ω} [H]. » Séparer les jumeaux ne dit rien de la charge ; le calcul sur le cercle de B est retiré.
- **(ii), C7 : acceptée.** « G connexe avec une arête, ordre commun : 2-WL sépare [ici] ; 1-WL confond si δ ≥ 2 [ici] ; arbre : 1 [ext N, R]. » Si δ = 1 et que G n’est pas un arbre, le niveau 1 est calculé sur deux cas et reste une conjecture. Le cas m ≤ 2 est couvert (F9). (ii) sort du modèle des charges cachées (F4).

**(6) Signature (F1) : acceptée.** É10′ : « Pour toute signature σ avec {INC} ⊆ σ ⊆ {VAL, LOC, INC, PAIR, BLOC}, augmentée ou non de (i), le seuil est tw(G). »
- Séparation : de B° par (M).
- Confusion : elle passe de la signature la plus riche aux réduites.
- Statut : ext N, R pour σ = {INC} ; ext N, R, H sinon.

**(7) v (F3) : acceptée.** Le seuil vaut pour tout v : par le théorème 1 pour B, par N 3.2 ou R 3.7 pour B°. En §7, v ∈ G_j fixe le seuil tw(G_j).

## Autres points

- **C4, F2 : acceptée.** Tores : théorème 2 [ext N, R, H] + largeurs calculées. Grille (L ≥ 2) : largeurs calculées pour L ≤ 4, niveaux WL exacts pour L = 2, 3, confusion jusqu’à 2-WL pour L = 4.
- **C8 : acceptée.** B(G ⊔ K₁, 1_w) ≅ B(G, 0) : B est fidèle seulement si chaque sommet isolé est de charge 0.
- **C9 : acceptée.** C : CNF canonique ; A : incidence e–v si e ∈ E(v).
- **C10 : acceptée.** Z/2 sans orientation seulement.
- **F4 : acceptée.** Ordre commun pour (i) et (ii), successeur libre pour (iii), et connexité pour (iii).
- **F8 : en partie.** R1 : N et R donnent le seuil tw(H) sur CFI(H), H connexe ; lemme 1 avec H = G^s, puis lemme des fibres. R6 : **contesté**, il relève de l’expérience.
- **F9 : acceptée.** Anneau : χ₀ donne dist ≤ 1.

## Énoncés finaux

| Énoncé | Statut |
|---|---|
| Lemme 1, lemme des fibres, théorème 1 pour B (sans boucle, sommets isolés de charge 0), isomorphisme non connexe | ici |
| Lemme 2 (simple) | ici + F |
| Théorème 1 pour B° | ext N 3.2 / R 3.7 |
| Théorème 2, tout v : tw(G) si G simple, tw(G^s) sans boucle ; σ = {INC} | ext N, R |
| Idem pour σ plus riche, et pour (i) avec m ≥ 2 | ext N, R, H |
| Arbre : 1 ; grille, séparation pour k ≥ L | ext N, R |
| Anneau : 2 ; A et C : 1 ; (ii) ; (iii) | ici |
| (ii) : niveau 1 si δ = 1, hors arbres | calculé, conjecture |
| Grille, confusion pour k < L | cond W, ext N, H |
| Tores 3 × 3 et 4 × 4 : 5 et 6 | ext N, R, H + calculé |
| Tore L ≥ 5 : 2L − 1 | cond T |
| Non connexe : seuil tw(G_j) | ext N, R, H |
| Portée hors de C^ω_{∞ω} ; hors du point fixe avec comptage ; dans P sans ordre | ext N, R, H ; + FPC ; ici (esquisse) |
