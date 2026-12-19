# CYC-0089 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Le [cadrage de la route « Accélérer 3-SAT »](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md) a nommé la cause du √log n dans la voie par interpolation du comptage : le degré R doit dépasser √Q, et Q est plafonné vers log n. Il a proposé trois transformations ; l’auteur du carnet a retenu la deuxième le 7 décembre 2026 : « Oui, ouvre T2 ».

## Transformation qui ouvre la piste (orientation du 1er décembre 2026)

On passe du comptage de SAT à un problème de rang à support prescrit. Le nombre de mesures entières partagées entre groupes de variables est le plus petit rang de I − M, où M est portée par les paires d’étiquettes « proches ». Dans la sphère d’accueil, théorie de l’information et algèbre linéaire, c’est un minrang, la longueur optimale d’un code d’index linéaire scalaire. Fiche de la transformation : le cadrage ci-dessus, section « T2 ».

## Méthodes pressenties (hors de spec)

**Minrang et codage d’index.** Bar-Yossef 2011, Haemers 1979. Un ensemble U d’étiquettes avec |E(u, w)| ≥ R pour tous u, w de U, u = w compris, donne un bloc identité dans I − M : rang ≥ |U|. Un ensemble acyclique donne un bloc triangulaire, borne plus forte.

**Isopérimétrie de Hamming.** Si A et D sont deux ensembles d’horaires à distance de Hamming au moins R, U = A × D convient. Pour r pair, avec L une moitié de [r] : A = { a : #{t : a(t) ∈ L} ≤ k } et D = { d : #{t : d(t) ∈ L} ≥ k + R }. D’où c ≥ D·exp(−R²/Q)/poly(Q). L’inégalité de Marton 1996 plafonne cet argument à exp(−R²/Q).

**Argument de dimension de Smolensky 1987.** Il borne les constructions de la forme V₀ f(W₀), pas une matrice admissible quelconque.

**Rigidité des puissances de Kronecker.** Alman 2017 est l’antécédent cité par le manuscrit ; Alman 2021 et Kivva 2021 améliorent d’autres compromis.

Je ne mets aucune de ces méthodes dans l’énoncé, pour ne pas orienter C.

## Pronostic de la direction (non transmis)

[Inférence] Question 1 : encadrement D·exp(−κ₂R²/Q)/poly(Q) ≤ c ≤ 2D·exp(−R²/(8Q)), avec κ₂ voisin de 1 pour r pair ; cas r impair à traiter par une partition presque égale. Question 2 : E*(n) entre n·log log n/√log n et n·(log log n)²/√log n ; le plancher vient de q·log(n/q) avec q = 3nR/Q ≥ 3cn/√Q et Q ≤ log₂ n/4. Question 3 : ouverte ; la borne par A × D demande deux grandes parties de K éloignées, ce qu’un K bien choisi pourrait éviter. Le gain probable est une cause démontrée, pas une baisse de l’exposant.

Points fragiles que j’attends du contradicteur : l’encadrement de h (M/D ≤ h) ; le coût (2D + 1)^L quand les lignes ne sont pas de norme ℓ1 au plus D ; les étiquettes à diagonale libre ; le passage du rang sur tout B au nombre de lignes de mesure réellement payées par la formule.

## Ce que le carnet savait déjà (requêtes de la direction avant ouverture)

Voir la section du même nom dans le cadrage : quatre questions par le sens, onze recherches par les mots, catalogue d’outils. Le carnet ne contenait ni « minrang », ni « codage d’index », ni la loi des trois coûts. Quatre dossiers d’antériorité sont dans [`02_LITERATURE/route-3sat-2026-12-07/`](../../02_LITERATURE/route-3sat-2026-12-07/) ; le dossier I conclut que la lecture en minrang n’est publiée nulle part pour cet objet.

Lecture du manuscrit par la direction, dans le TeX public : sous-sections 2.4, 2.6, 2.7 et « The three exponential costs ». La définition de la conception, les deux conditions sur M₀, la construction V₀ f(W₀), la borne 2D·exp(−R²/(8Q)), les contraintes 12D² ≤ M et 2Qr² ≤ n, et le produit des trois coûts sont lus sur le texte, plus à travers un résumeur.

## Plafond et priorité

**Priorité : moyenne.** Motifs : question finie, pertinente pour la ligne « Accélérer 3-SAT » du tableau du carnet, nouvelle d’après l’antériorité, vérifiable par preuve courte et calcul exact. Elle ne vise pas à baisser l’exposant.

**Plafond cumulé : 9 appels d’agents**, dans cet ordre : C, bibliothécaire, A, B, seconde recherche si l’idée de C n’est pas retrouvée, rédacteur, contradicteur, formaliseur, auditeur. Enveloppe : 1,1 à 1,2 million de tokens, d’après le coût mesuré de CYC-0080. Aucun appel de réserve : si un appel échoue, la direction suspend plutôt que d’élargir.

**Progrès attendu :** les points (a) et (b) de R2, démontrés, avec l’expérience ; (c) au moins comme obligation précise. Pièces qui le constateraient : `demonstration`, `experience`, puis `critique` et `audit`.

**Critère d’arrêt.** Arrêter si l’antériorité (annexe C de Dias 2026, sections 4 et 5 de Majdoddin 2026, exposés d’O’Donnell 2026 et de Kintali 2026) contient déjà (a) ; ou si la borne inférieure tombe à l’audit et qu’aucun autre mécanisme n’est nommé.

**Lectures en PDF seulement.** Les exposés d’O’Donnell 2026 et de Kintali 2026 n’existent qu’en PDF. Leur téléchargement est à demander à l’auteur du carnet avant de conclure sur la nouveauté.

## Portée

Locale. Le cycle ne déplace aucune obligation de P contre NP. S’il aboutit, la ligne « Accélérer 3-SAT » du tableau gagne une cause démontrée, et la question de réorientation devient la question 3.
