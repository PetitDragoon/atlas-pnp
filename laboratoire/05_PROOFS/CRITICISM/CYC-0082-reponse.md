# CYC-0082 · Réponse à la critique, énoncés finaux

Rédigée par la direction le 2 décembre 2026, après lecture de la critique de GPT (gpt-6.2-astra, autre famille de modèles), de l'avis de La Faucheuse, des écarts de la formalisation et de l'audit indépendant. Les pièces déposées restent inchangées : ce document fixe les énoncés que le carnet retient et les corrections de statut. Numéros de ligne « D l. » : démonstration d'empreinte SHA-256 `de9859ea…e673`.

## Questions et réponses

**Qu'est-ce qui change après la critique ?** La forme forte de la conjecture C2 est réfutée. Une symétrie d'arité 9 a une influence totale uniforme de 393/128, au-dessus de la valeur 97/32 proposée. C2 ne garde que sa forme existentielle : il existe une borne finie K, et toute borne valable vérifie K ≥ 393/128.

**L'implication principale tient-elle ?** Oui. Le théorème 9 ne fixe pas K. Le contradicteur et l'auditeur ont vérifié chaque maillon sur les sources. Seules une constante numérique et des formulations de portée sont corrigées.

**Le cas nº 16 est-il classé ?** Non. Sa NP-dureté sous Rich 2-to-1 dépend toujours de C2, ou des trois hypothèses de sélection prises séparément.

## Objections acceptées

1. **Forme forte de C2 (critique ; La Faucheuse, point 1 ; audit, point a) : acceptée.** Les lignes D l. 11, 181, 183, 209, 212 et 213 sont remplacées par les énoncés 3 à 5 et 8 ci-dessous. Les X_k ne sont plus les maximiseurs au-delà de l'arité 8.
2. **Constante de KKL (formalisation ; critique ; audit, point b) : acceptée.** δ₀ = 9K⁻²9⁻ᴷ vaut 1,2544·10⁻³ pour K = 97/32 et 1,1222·10⁻³ pour K = 393/128. « ≥ 1,3·10⁻³ » (D l. 140, 183) est faux. Dans l'expérience, 8,6·10⁻⁵ et 6,1·10⁻⁶ sont des arrondis vers le haut de 8,57·10⁻⁵ et 6,10·10⁻⁶. On n'écrit plus que des valeurs approchées marquées « ≈ ».
3. **Proposition 5 (a) (critique ; formalisation, écart 7 ; audit, point c) : acceptée.** Énoncé corrigé : « Pour une loi q sur A, une des lignes 1 à 4 varie si et seulement si le support de q contient deux mots de préfixes de longueur 4 distincts, c'est-à-dire |supp q| ≥ 2 et supp q ≠ {a₃, a₄}. Dans ce cas, la corrélation maximale de Mossel entre une ligne et les quatre autres vaut 1. » La conclusion utile, que l'outil d'invariance de Mossel ne s'applique pas aux lois s(q) du lemme 2, est inchangée.
4. **Variante de Shapley (critique ; La Faucheuse, point 2 ; audit, point d) : acceptée.** La minoration Var_p(f) ≥ 4/25 sur la fenêtre n'est établie que pour les symétries croissantes. Pour les autres, unates comprises, la borne μ_p(f) ≤ 4/5 au même p manque. L'audit mesure, à l'arité 5, cinq symétries non croissantes avec μ_p(f) > 1/2 pour un p < 1/2. La variante sous la loi de Shapley reste une piste.
5. **Portée (critique ; audit, point e) : acceptée.**
   - D l. 179 : le témoin d'arité 8 est unate (cinq coordonnées croissantes, trois décroissantes), pas croissant ; l'intervalle de Shapley va de 0,26 à 0,48, avec M(4,5) et M(5,6).
   - D l. 181 : les témoins sont identifiés à M(6,3) à l'arité 9 par comparaison de tables. À l'arité 11, le témoin L(6,5) est construit par formule, sans comparaison de tables. À l'arité 13, c'est M(6,7).
   - D l. 191 : « BLP+AIP ne résout pas le cas nº 16 » devient conditionnel à une mesure. L'absence de symétrie bloc-symétrique (8, 9) repose sur deux procédures non certifiées qui partagent l'encodage.
   - D l. 244 et 245 : une famille d'influence totale non bornée réfuterait la voie par KKL seulement. La sélection par (H1), (H2) et (H3), prises séparément, et la variante sous la loi de Shapley resteraient possibles. Les majorités signées réalisent la croissance 3, 3, 4, 4, 5 du point d'appui sans l'épuiser. « Le blocage se ramène à C2 » ne vaut que pour la méthode par l'influence uniforme.
6. **Règle de statut des calculs finis (formalisation ; audit, point f) : acceptée** et appliquée aux énoncés du carnet.
   - Une énumération exhaustive reproduite par un second programme indépendant donne un fait fini démontré.
   - Une énumération exhaustive faite par un seul programme est une mesure exhaustive, à reproduire.
   - Un verdict d'insatisfaisabilité sans preuve vérifiée reste une mesure.
   - Conséquences : les comptes des arités 3 à 5 et le théorème 8 (iv) sont démontrés. Les fonctions du poids aux arités 9 à 29 sont une mesure exhaustive. Les extrêmes de l'arité 7 et les blocs (8, 9) sont des mesures.
7. **Sources (formalisation ; audit, point f) : acceptée.** KKL (O'Donnell, p. 267 ; théorème 9.28, p. 268) et le théorème 4 de Brakensiek, Guruswami, Wrochna et Živný (arXiv 1907.04383, p. 9) sont lus par l'audit. Ils entrent au registre bibliographique avec les autres travaux du cycle.
8. **Fait 0.2 (critique) : acceptée.** Une identification surjective de coordonnées peut rendre une coordonnée fictive ; le §2.2 du dossier de sources affirmait le contraire. Sans effet sur le théorème 9.

## Énoncés finaux

Tous portent sur fiPCSP(A, OU₅), le cas nº 16, sous la loi uniforme μ_{1/2} sauf mention contraire. Aucun ne porte sur P contre NP.

1. **Théorème 9 (démontré, niveau 3).** S'il existe K tel que toute symétrie pliée et idempotente f de (A, OU₅) vérifie I[f] ≤ K, alors le minion vérifie la condition 2-à-1 aléatoire de Banakh et Michno, et le problème est NP-difficile sous la conjecture Rich 2-to-1. Prémisses externes : O'Donnell p. 267 ou théorème 9.28 ; Banakh et Michno, lemme 3.6 ou corollaire 3.8, preuve de la proposition 4.5, théorème 3.4. Les preuves du lemme 3.6 (annexe A) et du théorème 3.4 (annexe E) n'ont été relues par aucun intervenant.
2. **Minoration ponctuelle (démontrée).** Toute symétrie vérifie MaxInf[f] ≥ 9·I[f]⁻²·9^{−I[f]}.
3. **Famille F_{k,1} (démontrée).** Pour tout k ≥ 1, la fonction F_{k,1} est une symétrie d'arité k+3. Elle prend la valeur [v > 1], 0, 1 ou [k − v ≤ 1] selon que les trois premiers bits portent 0, 1, 2 ou 3 uns, v étant le nombre de uns du bloc de k bits. Son influence totale vaut 3 + (k² − 4k − 3)/2^{k+1}.
4. **Réfutation (réfuté).** La forme forte de C2, K = 97/32, est fausse : F_{6,1}, d'arité 9, a I = 393/128.
5. **Borne inférieure (démontrée).** À toute arité n ≥ 9, le maximum de I sur les symétries est au moins 393/128. Toute constante de C2 vérifie K ≥ 393/128.
6. **Rayons intermédiaires (démontré).** Pour 2 ≤ t ≤ k−2, F_{k,t} n'est pas une symétrie (matrice explicite).
7. **Deux blocs (mesure exhaustive, un programme).** Parmi les symétries qui sont des fonctions des poids de deux blocs, le maximum de I vaut 393/128 aux arités 9 et 10.
8. **C2 (conjecture).** Il existe K tel que I[f] ≤ K pour toute symétrie, avec K ≥ 393/128.
9. **Énoncés locaux (démontrés, niveau 3).** Lemmes 1 et 2, propositions 3, 4, 5 (corrigée), 6, théorèmes 7 et 8.
10. **BLP+AIP (conditionnel à une mesure).** BLP+AIP ne résout pas le cas nº 16, sous réserve de l'absence de symétrie bloc-symétrique (8, 9), mesurée sans certificat.
11. **Arité 7 (mesure).** La plus petite influence maximale vaut 10/32 et la plus grande influence totale 97/32 ; les deux optimalités reposent sur des verdicts d'insatisfaisabilité non certifiés.

## Ce qui reste ouvert, et la question suivante

La conjecture C2, l'optimalité des extrêmes dès l'arité 7, et la variante de Shapley pour les symétries non croissantes. Question qui oriente la suite : **existe-t-il une suite de symétries d'influence totale uniforme non bornée ?** Si oui, la voie par KKL tombe, et il faut chercher (H1) et (H3) séparément. La critique a montré où échoue la candidate naturelle : le rayon central de F_{k,t} produit une matrice interdite dès k = 5.

## Coût

Coût mesuré du cycle : environ 1,9 million de tokens Claude (bibliothécaire 234 000, explorations 271 000, 292 000 et 284 000, démonstrateur 330 000, formalisateur 181 000, auditeur 300 000), plus 162 000 tokens GPT pour la critique. Le plafond fixé à l'ouverture était de 1,3 million : il est dépassé d'environ 45 %, surtout par les trois explorations et le démonstrateur.
