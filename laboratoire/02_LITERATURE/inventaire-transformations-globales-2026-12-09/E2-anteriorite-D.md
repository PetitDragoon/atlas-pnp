# Inventaire des transformations globales · E2 · Antériorité des propositions D1 à D12

Statut — Rapport de l'agent E2 (vérificateur d'antériorité), inventaire des transformations globales de P contre NP, 9 décembre 2026. Agent Claude Opus, contexte neuf, rôle Research. Recherche web (moteur et pages d'arXiv, de PMC) ; aucun PDF ouvert, aucun fichier téléchargé. Rien n'est audité ni inscrit au registre des affirmations.
Relevé — 2026-12-09
Mots-clés — antériorité, dérivation arithmétique, p-dérivation, Buium, vecteurs de Witt, Witt-jacobien, ℤ/2^k, opérateurs de Dunkl, algèbres de Cherednik, géométrie de complexité de Nielsen, courbure de Ricci, Bishop–Gromov, flot de Ricci, mesure de Loeb, Furstenberg–Zimmer, forcing avec variables aléatoires, complexe cubique des solutions, interpolation de Barvinok, zéros de Lee–Yang, polynôme d'indépendance, relativisation positive, oracles p-aléatoires, Brauer–Manin, cohomologie des CSP, monodromie, largeur de Galois
Concepts — transfert, barriere, recherche

## Questions et réponses

**Les quatre propositions que D croyait les moins évoquées le sont-elles déjà ?** Aucune n'a été trouvée telle quelle. D1 (la dérivation δ₂ dont le cube est le lieu d'annulation) et D4 (le flot de Ricci de la métrique de Nielsen) ont des voisins proches : un relèvement p-adique avec le complexe de de Rham–Witt pour dériver sur 𝔽_p (Mittmann, Saxena et Scheiblechner 2014), et des bornes de complexité quantique par la courbure de Ricci (Brown 2023). D3 (opérateurs de Dunkl) n'a rien rendu. D7 (le polynôme χ_φ(q)) a des voisins sur chacune de ses pièces, mais pas sur le polynôme lui-même. D6 et D11 sont « voisines ».

**Quelles propositions sont déjà évoquées ?** D2 (Smolensky, multiplicités), D5 (rétrécissement et élimination de portes), D9 (topologie et CSP à promesse) et D10 (magnification). D le disait déjà. La recherche le confirme par des sources, souvent lues par le moteur seulement.

**Lesquelles ne sont qu'une traduction par NP-complétude ?** La partie exacte de D7 : décider χ_φ(2) > 0, c'est décider SAT, réécrit comme compte de points d'un arrangement sur 𝔽₂. Aucune structure de P n'y passe ; seule la variante par les zéros apporte un mécanisme, et il est algorithmique et conditionnel. Le codage X_φ de D12 est aussi une traduction par NP-complétude. Les autres propositions transportent un objet de P (circuit, σ-algèbre, géodésique, oracle) et ne sont pas de simples traductions.

## Tableau

Statut de lecture : **lu** (page HTML ou texte complet lu) ; **résumé seulement** (page de résumé d'arXiv lue, ou résumé restitué par le moteur, noté « moteur ») ; **PDF non ouvert**.

| Proposition | Verdict | Source la plus proche | Statut de lecture | Traduction par NP-complétude |
|---|---|---|---|---|
| D1 · cube = lieu d'annulation de δ₂ sur ℤ₂ | voisine | Mittmann, Saxena et Scheiblechner 2014, Witt-jacobien, [arXiv:1202.4301](https://arxiv.org/abs/1202.4301) ; Bhrushundi, Harsha et Srinivasan 2017, relèvements sur ℤ/2^k, [arXiv:1701.06268](https://arxiv.org/abs/1701.06268) | résumé seulement (moteur pour le premier ; page de résumé lue pour le second) | non |
| D2 · fonction auxiliaire de Stepanov | déjà évoquée | Smolensky 1987 ; Dvir, Kopparty, Saraf et Sudan 2009, [arXiv:0901.2529](https://arxiv.org/abs/0901.2529) ; Göös, Kamath, Sotiraki et Zampetakis 2020, [arXiv:1912.04467](https://arxiv.org/abs/1912.04467) | résumé seulement (moteur) ; Smolensky de mémoire et par le carnet | non |
| D3 · déformation de Dunkl entre dérivée formelle et booléenne | non trouvée | aucune ; le plus proche est Dunkl 1989, [doi:10.1090/S0002-9947-1989-0951883-8](https://www.doi.org/10.1090/S0002-9947-1989-0951883-8), sans complexité | résumé seulement (moteur) | non |
| D4 · flot de Ricci de la métrique de Nielsen | voisine | Brown 2023, borne de complexité par Bishop–Gromov, [arXiv:2112.05724](https://arxiv.org/abs/2112.05724) ; Brown, Freedman, Lin et Susskind 2023, [PMC10550822](https://pmc.ncbi.nlm.nih.gov/articles/PMC10550822/) | résumé seulement (Brown) ; lu (Brown, Freedman, Lin et Susskind, texte de PMC) ; version arXiv v1 en PDF non ouvert | non |
| D5 · restrictions et élimination de portes comme flot avec chirurgie | déjà évoquée (les pièces) ; le cadre « flot » est une analogie | Håstad 1998 ; Golovnev, Hirsch, Knop et Kulikov 2018, [ECCC TR16-119](https://eccc.weizmann.ac.il/report/2016/119/) | résumé seulement (moteur) ; Håstad de mémoire | non |
| D6 · Furstenberg par mesure de Loeb relative au facteur des petits circuits | voisine | Krajíček 2011 et Honzik 2026, [arXiv:2603.10908](https://arxiv.org/abs/2603.10908) ; Trevisan, Tulsiani et Vadhan 2009 ; Goldbring et Towsner 2014, [arXiv:1106.2854](https://arxiv.org/abs/1106.2854) | résumé seulement (Honzik lu en résumé ; les autres par le moteur) | non |
| D7 · polynôme χ_φ(q), χ(2) = #SAT, χ(1) = Euler, zéros près de 2 | voisine | Schnider et Weber 2024, [arXiv:2307.03446](https://arxiv.org/abs/2307.03446) ; Alasli 2025, [arXiv:2508.13200](https://arxiv.org/abs/2508.13200) ; Buys, Galanis, Patel et Regts 2020, [arXiv:2006.14828](https://arxiv.org/abs/2006.14828) ; Scott et Sokal 2005, [cond-mat/0309352](https://arxiv.org/abs/cond-mat/0309352) | résumé seulement | oui, pour la partie exacte ; non pour la variante par les zéros |
| D8 · témoins comme points fixes du Frobenius, monodromie | voisine | Duff 2025, largeur de Galois, [arXiv:2503.17884](https://arxiv.org/abs/2503.17884) ; Smale 1987 (topologie des algorithmes, n° 36 de A) | résumé seulement | non (métaphore pour les circuits, selon D) |
| D9 · borne forcée par la topologie (Lovász) | déjà évoquée | Krokhin, Opršal, Wrochna et Živný 2023, [arXiv:2003.11351](https://arxiv.org/abs/2003.11351) ; Kahn, Saks et Sturtevant 1984 ; carnet (Kneser) | résumé seulement (moteur) ; KSS de mémoire | non |
| D10 · dichotomie dont les deux branches gagnent | déjà évoquée | magnification : Chen, Hirahara, Oliveira, Pich, Rajgopal et Santhanam 2020, [arXiv:1911.08297](https://arxiv.org/abs/1911.08297) ; fiche « méthode magnification » du carnet | résumé seulement (moteur) | non |
| D11 · échelle de régularité de l'oracle | voisine | Hitchcock, Sekoni et Shafei 2018, [arXiv:1801.07317](https://arxiv.org/abs/1801.07317) ; Long et Selman 1986 ; Creiner et Jackson 2022, [arXiv:2210.12289](https://arxiv.org/abs/2210.12289) | résumé seulement (pages de résumé lues pour Hitchcock et Creiner ; Long et Selman par le moteur) | non |
| D12 · local-global et Brauer–Manin pour l'insatisfiabilité | voisine | Ó Conghaile 2022, cohomologie et CSP, [arXiv:2206.15253](https://arxiv.org/abs/2206.15253) | résumé seulement (moteur) | oui pour le codage X_φ ; la partie Hasse est vide (D le dit) |

## Ce que le carnet savait déjà

La consigne me donnait A et D comme cartes de départ ; je n'ai pas lancé de recherche par le sens. J'ai seulement compté, par `grep`, les noms des sources trouvées dans `fiches/` et dans `memoire/bibliographie.csv`. Déjà présents dans la bibliographie : Bhowmick et Lovett 2015, Scott et Sokal 2005, Reingold, Trevisan, Tulsiani et Vadhan 2008, Schnider et Weber (clé « Schnider 2024 »), Honzik 2026, Krokhin et coauteurs, Golovnev et coauteurs, Göös et coauteurs, Ó Conghaile. Absents de la bibliographie et des fiches : Mittmann, Bhrushundi, Dunkl, Cherednik, Susskind, Alasli, Creiner, Long et Selman, Hitchcock et Sekoni (seul un autre article de Hitchcock y figure). Barvinok n'apparaît que dans trois fiches de la route 3-SAT, sans ligne bibliographique.

## Les propositions une à une

### D1 · Le cube comme lieu d'annulation de δ₂(x) = (x − x²)/2 sur ℤ₂

**Requêtes.**
1. « Buium arithmetic derivation p-derivation Boolean functions circuit complexity »
2. « "delta-ring" OR "δ-ring" OR "p-derivation" Boolean cube x - x^2 complexity lower bound »
3. « Witt vectors Boolean functions polynomials modulo 2^k circuit lower bounds »
4. « "Witt" OR "p-adic" Jacobian algebraic independence circuits Mittmann Saxena Scheiblechner p-adic calculus »
5. « "Fermat quotient" OR "Buium" "Boolean" polynomial representation lifting {0,1} 2-adic integers complexity theory »

**Ce qui revient.**
- Aucune source ne relie les p-dérivations de Buium, ou les δ-anneaux, aux fonctions booléennes ou aux circuits. Les textes sur les p-dérivations sont de l'algèbre commutative : Hochster et Jeffries 2021 donnent un critère jacobien en caractéristique mixte avec une ligne de valeurs d'une p-dérivation, sans complexité ([arXiv:2106.01996](https://arxiv.org/abs/2106.01996), résumé lu).
- **Voisin le plus proche, côté complexité algébrique.** Mittmann, Saxena et Scheiblechner 2014 relèvent des polynômes de 𝔽_p vers les entiers p-adiques et construisent un « Witt-jacobien » à l'aide du complexe de de Rham–Witt d'Illusie, pour dériver fidèlement en caractéristique p et tester l'indépendance algébrique ; le critère porte sur la divisibilité d'un coefficient par une puissance de p (résumé restitué par le moteur, [arXiv:1202.4301](https://arxiv.org/abs/1202.4301), TAMS 366, 2014). **Ce qui diffère** : leur objet est l'indépendance algébrique de polynômes sur 𝔽_p, dans le modèle des circuits arithmétiques ; ils ne regardent ni le cube booléen, ni le lieu d'annulation d'une p-dérivation, ni une chaîne de relèvements qui gagne un ordre de divisibilité par maillon. Le geste commun est le même : remplacer une dérivée qui s'annule en caractéristique p (dx^p/dx = 0) par une divisibilité p-adique.
- **Voisin le plus proche, côté fonctions booléennes.** Bhrushundi, Harsha et Srinivasan 2017 définissent le « k-relèvement » d'une fonction booléenne vers ℤ/2^k et mesurent son accord avec des polynômes de bas degré ; le modèle englobe les polynômes non classiques ; pour la majorité, l'accord reste proche de 1/2 pour tout k (résumé lu, [arXiv:1701.06268](https://arxiv.org/abs/1701.06268), STACS 2017). **Ce qui diffère** : approximation par polynômes de degré borné, pas de dérivation arithmétique, pas de δ-circuit, pas de comparaison avec une borne de type VP ≠ VNP 2-adique. Bhowmick et Lovett 2015 (polynômes non classiques comme barrière, titre vu dans les résultats) est le voisin déjà au carnet.
- Lointain : Aly et Winterhof 2011 étudient des fonctions booléennes tirées des quotients de Fermat (qui sont, au signe près, δ_p sur ℤ), pour leur non-linéarité et leur sensibilité (moteur). Ce n'est pas le geste de D1.

**Verdict : voisine.** Le relèvement p-adique avec divisibilité pour suppléer à la dérivée existe en complexité algébrique (Mittmann et coauteurs) ; le relèvement des fonctions booléennes vers ℤ/2^k existe (Bhrushundi et coauteurs). La jonction propre à D1, le cube comme lieu des constantes de δ₂ et la chaîne de δ-circuits, n'a pas été trouvée. **Traduction par NP-complétude : non** ; D1 transporte le circuit lui-même.

### D2 · Geste de Stepanov

**Requêtes.**
1. « Dvir Kopparty Saraf Sudan method of multiplicities extensions Kakeya; Smolensky polynomial method natural proofs Razborov Rudich »
2. « Göös Kamath Sotiraki Zampetakis complexity of modulo-q arguments Chevalley-Warning theorem TFNP »

**Ce qui revient.** La méthode des multiplicités : Dvir, Kopparty, Saraf et Sudan 2009, des polynômes qui s'annulent à haute multiplicité sur un ensemble (moteur, [arXiv:0901.2529](https://arxiv.org/abs/0901.2529)). Chevalley–Warning en complexité : Göös, Kamath, Sotiraki et Zampetakis 2020 montrent qu'un problème de recherche tiré de Chevalley–Warning est complet pour PPA_p, p premier (moteur, [arXiv:1912.04467](https://arxiv.org/abs/1912.04467), CCC 2020). La preuve de Smolensky et sa naturalisation par Razborov et Rudich ne sont pas sorties de la requête ; elles sont dans la fiche du carnet sur la parité hors de AC⁰[p].

**Verdict : déjà évoquée**, comme D le disait. **Traduction par NP-complétude : non.**

### D3 · Opérateurs de Dunkl entre dérivée formelle et dérivée booléenne

**Requêtes.**
1. « Dunkl operators Boolean functions hypercube Z_2^n circuit complexity lower bound »
2. « "Dunkl" "partial derivatives" OR "shifted partials" arithmetic circuit lower bound »
3. « "Cherednik algebra" computational complexity OR "complexity theory" OR "lower bounds" »
4. « "Dunkl operator" Z_2 reflection "divided difference" (f(x)-f(-x))/x Boolean derivative deformation »

**Ce qui revient.** Les opérateurs de Dunkl de ℤ₂ et de ℤ₂^d, avec leur forme « dérivée plus différence divisée », dans l'analyse harmonique et la physique mathématique (Dunkl 1989, TAMS 311, et des articles d'analyse sur le cas ℤ₂^d, non retenus ici) ; un « analogue lisse » récent qui retrouve le cas ℤ/2 ([arXiv:2604.05421](https://arxiv.org/abs/2604.05421), titre seulement). Côté complexité : la méthode des dérivées partielles de Nisan et Wigderson, les dérivées partielles décalées, les bornes fonctionnelles de Forbes, Kumar et Saptharishi ([arXiv:1605.04207](https://arxiv.org/abs/1605.04207), titre). Pour les algèbres de Cherednik, seul un logiciel de calcul (CHAMP, [arXiv:1403.6686](https://arxiv.org/abs/1403.6686)) sort, sans complexité.

**Verdict : non trouvée.** Aucune source ne relie les opérateurs de Dunkl ou les algèbres de Cherednik aux bornes de circuits, ni à la dérivée booléenne. Ce verdict ne veut pas dire « nouvelle » : quatre requêtes en anglais, sans lecture de la littérature de l'analyse de Fourier booléenne sur le groupe de réflexions. Remarque : en λ = 1, l'opérateur (1 − s)/y est la dérivée discrète usuelle de l'analyse sur le cube ; c'est la famille déformée qui n'a pas été trouvée. **Traduction par NP-complétude : non.**

### D4 · Flot de Ricci de la métrique de complexité de Nielsen

**Requêtes.**
1. « Ricci flow Nielsen complexity geometry right-invariant metric SU(2^n) quantum circuit complexity »
2. « "complexity geometry" "Ricci flow" OR "renormalization group flow" penalty factors Brown Susskind negative curvature »
3. « Nielsen geometric quantum computation "NP" OR "P versus NP" geodesic distance lower bound complexity classes »
4. « "Ricci flow" "quantum complexity" OR "circuit complexity" OR "Nielsen complexity" left-invariant metric unitary group »
5. « Brown Freedman Lin Susskind "Universality in long-distance geometry" "Ricci flow" footnote fixed points Einstein metrics coarse-graining »

**Ce qui revient.**
- Nielsen 2005 prend explicitement P ≠ NP comme motivation de l'approche géométrique des bornes inférieures (extrait restitué par le moteur, [quant-ph/0502070](https://arxiv.org/abs/quant-ph/0502070)) ; Nielsen, Dowling, Gu et Doherty 2006 ([quant-ph/0603161](https://arxiv.org/abs/quant-ph/0603161)) et Dowling et Nielsen 2008 ([quant-ph/0701004](https://arxiv.org/abs/quant-ph/0701004)) développent la géométrie, courbure comprise (moteur).
- **Voisin le plus proche.** Brown 2023 applique la borne de Bishop–Gromov, qui majore la croissance du volume des boules par la courbure de Ricci, à la géométrie de Nielsen, et en tire des bornes inférieures sur la complexité d'un unitaire typique (résumé lu, [arXiv:2112.05724](https://arxiv.org/abs/2112.05724), Nature Physics 19, 2023). **Ce qui diffère** : la courbure de Ricci sert à une borne de comptage pour un unitaire *typique*, pas pour un unitaire explicite comme U_SAT ; aucune métrique n'évolue.
- Brown, Freedman, Lin et Susskind 2023 décrivent des pénalités qui jouent le rôle de constantes de couplage, une métrique effective qui émerge à grande distance et une analogie avec le flot de Wilson entre deux théories conformes (texte de PMC lu, [PMC10550822](https://pmc.ncbi.nlm.nih.gov/articles/PMC10550822/), Nature 622, 2023). **Ce qui diffère** : c'est une analogie de renormalisation, sans équation d'évolution ; le mot « Ricci » n'apparaît pas dans la version de PMC.
- Brown, Susskind et Zhao 2016 étudient la courbure négative des géométries de complexité ([arXiv:1608.02612](https://arxiv.org/abs/1608.02612), moteur).
- **À confirmer.** Le moteur a affirmé, à la requête 2, qu'une note de Brown, Freedman, Lin et Susskind exclut le flot de Ricci parce que les points fixes conjecturés ne sont pas des métriques d'Einstein. Je ne l'ai pas retrouvé : le mot est absent du texte de PMC, la page ar5iv est vide et la version HTML d'arXiv répond 404. La première version d'arXiv (titre d'origine « Effective Geometry, Complexity, and Universality ») n'existe qu'en PDF : [arXiv:2111.12700v1](https://arxiv.org/abs/2111.12700v1), **PDF non ouvert**. Si la note existe, elle est le voisin le plus direct de D4, et elle va contre lui.

**Verdict : voisine.** La géométrie de Nielsen, motivée par P ≠ NP, et la courbure de Ricci comme outil de borne (Brown 2023) sont évoquées ; un flot de Ricci de la métrique de complexité, avec chirurgie, n'a pas été trouvé. **Traduction par NP-complétude : non** ; le circuit devient une géodésique (par l'équivalence de Nielsen), et la cible est NP ⊄ BQP/poly, plus forte que P ≠ NP.

### D5 · Restrictions et élimination de portes comme flot avec chirurgie

**Requête.** « Golovnev Hirsch Knop Kulikov limits of gate elimination 2018 circuit lower bounds ».

**Ce qui revient.** Golovnev, Hirsch, Knop et Kulikov montrent que l'élimination de portes plafonne à cn, avec c qui dépend du nombre de substitutions par pas (moteur, [ECCC TR16-119](https://eccc.weizmann.ac.il/report/2016/119/), JCSS 96, 2018). Le rétrécissement de Håstad et le lemme de commutation sont au carnet.

**Verdict : déjà évoquée** pour toutes les pièces ; le vocabulaire « flot avec chirurgie » est une relecture, que D range lui-même parmi les réflexes. **Traduction par NP-complétude : non.**

### D6 · Correspondance de Furstenberg par mesure de Loeb, relative au facteur des petits circuits

**Requêtes.**
1. « Loeb measure ultraproduct Furstenberg correspondence computational complexity circuits pseudorandomness nonstandard »
2. « "Furstenberg-Zimmer" OR "relatively weak mixing" complexity theory "P/poly" OR "polynomial-size circuits" structure randomness factor »
3. « Goldbring Towsner OR Tao "Loeb measure" "complexity" sigma-algebra generated by low-complexity sets regularity lemma ultraproduct »
4. « complexity-theoretic analogue Furstenberg structure theorem hardcore lemma dense model theorem Trevisan Tulsiani Vadhan regularity "ergodic" »
5. « "ultraproduct" OR "ultrafilter" "P versus NP" OR "NP ⊄ P/poly" average-case SAT measurable sigma-algebra circuits nonstandard probability »
6. « Krajíček "Forcing with random variables" nonstandard sample space counting measure standard part Boolean algebra random variables computed by circuits »

**Ce qui revient.**
- **Voisin le plus proche, côté logique.** Le forcing avec variables aléatoires de Krajíček 2011 : un espace d'échantillons Ω non standard, fini vu du modèle, des variables aléatoires calculées par des circuits (les « élèves »), une algèbre de Boole quotient (moteur). Honzik 2026 identifie cette algèbre, sous saturation, à l'algèbre aléatoire d'une mesure produit, et la relie aux mesures de Loeb (résumé lu et extraits du moteur, [arXiv:2603.10908](https://arxiv.org/abs/2603.10908)). Déjà au carnet par le cadrage T1.
- **Voisin le plus proche, côté complexité.** Trevisan, Tulsiani et Vadhan 2009 : un lemme de régularité qui contient le lemme du noyau dur d'Impagliazzo, avec une dichotomie structure contre pseudo-aléa relative à une classe de distingueurs (moteur) ; Reingold, Trevisan, Tulsiani et Vadhan 2008 pour le théorème du modèle dense.
- Côté ergodique : Goldbring et Towsner 2014 écrivent la correspondance de Furstenberg dans une logique approchée des mesures, par ultraproduit et mesure de Loeb, sans complexité (moteur, [arXiv:1106.2854](https://arxiv.org/abs/1106.2854)) ; Jamneshan, structure de Furstenberg–Zimmer non dénombrable ([arXiv:2103.17167](https://arxiv.org/abs/2103.17167), titre seulement).
- Freedman 1998 (limites par ultrafiltres, n° 8 de A) ; Bydžovský et Müller, ultrapuissances en temps polynomial et cohérence de bornes de circuits (titre vu dans les résultats).

**Verdict : voisine.** L'espace de probabilité non standard dont les événements sont calculés par des circuits existe (Krajíček, Honzik) ; la dichotomie structure contre pseudo-aléa relative aux circuits existe en version finie (Trevisan et coauteurs) ; la correspondance de Furstenberg par mesure de Loeb existe hors de la complexité (Goldbring et Towsner). La théorie de Furstenberg–Zimmer *relative au facteur engendré par les petits circuits*, avec une étape de récurrence, n'a pas été trouvée. **Traduction par NP-complétude : non.**

### D7 · Le polynôme χ_φ(q)

**Requêtes.**
1. « CNF formula polynomial number of satisfying assignments over domain {0,...,q-1} polynomial in q Euler characteristic implicants »
2. « Barvinok interpolation zeros polynomial #SAT CNF zero-free region approximate counting satisfying assignments »
3. « Lee-Yang zeros "P vs NP" OR "P versus NP" partition function zeros computational hardness accumulation »
4. « "Euler characteristic" Boolean function subcubes contained in f^{-1}(1) cubical complex satisfying assignments CNF »
5. « Scott Sokal independence polynomial Lovász local lemma zeros CNF counting Shearer bound satisfying assignments »
6. « "field with one element" OR "F_1" Boolean satisfiability counting Euler characteristic complexity »
7. « "characteristic polynomial" arrangement "satisfiability" OR "SAT" finite field method Athanasiadis coordinate subspace arrangement CNF clauses »
8. « "satisfiability polynomial" OR "SAT polynomial" OR "clause polynomial" CNF zeros complex roots counting »

**Ce qui revient, pièce par pièce.**
- **Le complexe K_φ des faces satisfaisantes.** Schnider et Weber 2024 attachent un espace topologique à l'ensemble des solutions d'un CSP booléen ; le moteur restitue de leur texte HTML qu'on peut ajouter les faces de dimension supérieure pour obtenir un complexe cubique, et ils montrent que la dichotomie de Schaefer passe à une dichotomie topologique (résumé lu, [arXiv:2307.03446](https://arxiv.org/abs/2307.03446)). Alasli 2025 (prépublication non évaluée) définit exactement le complexe cubique des sous-cubes satisfaisants d'une 3-CNF, et présente le second nombre de Betti comme indice de difficulté « vers P ≠ NP » (résumé lu, [arXiv:2508.13200](https://arxiv.org/abs/2508.13200)). Ni l'un ni l'autre ne parle de caractéristique d'Euler, ni d'un polynôme en q.
- **Les zéros et la difficulté.** Le cadre de Barvinok (absence de zéros ⇒ approximation par interpolation) est standard (moteur). Buys, Galanis, Patel et Regts 2020 relient la densité des zéros de Lee–Yang à la #P-difficulté de l'approximation, en notant qu'il n'y a pas d'implication directe (moteur, [arXiv:2006.14828](https://arxiv.org/abs/2006.14828)) ; Sinclair et Srivastava 2012 font de même pour les moyennes ([arXiv:1211.2376](https://arxiv.org/abs/1211.2376)). Pour SAT, aucun texte de ce type n'est sorti.
- **L'inclusion-exclusion sur les clauses.** Scott et Sokal 2005 relient le lemme local de Lovász aux zéros du polynôme d'indépendance du graphe de dépendance (moteur, [cond-mat/0309352](https://arxiv.org/abs/cond-mat/0309352)) ; Harvey, Srivastava et Vondrák calculent ce polynôme dans la région de Shearer ([arXiv:1608.02282](https://arxiv.org/abs/1608.02282)). C'est la même somme alternée sur les ensembles de clauses violées que la formule de D7, avec une autre variable.
- **La méthode des corps finis.** Crapo et Rota, Athanasiadis : χ_A(q) compte les points du complémentaire d'un arrangement sur 𝔽_q (moteur, via [arXiv:2411.19351](https://arxiv.org/abs/2411.19351)). Aucune source n'en fait un codage de CNF.
- **Le corps à un élément.** Le compte « en q = 1 » comme caractéristique d'Euler est la philosophie connue (Wikipédia, moteur) ; aucun lien avec SAT n'est sorti.

**Verdict : voisine.** Chaque pièce est évoquée séparément ; le polynôme χ_φ(q) obtenu en élargissant le domaine des variables, avec χ(2) = #SAT et χ(1) = caractéristique d'Euler de K_φ, et la question des zéros près de q = 2, n'a pas été trouvé. **Traduction par NP-complétude : oui pour la partie exacte.** « χ_φ(2) > 0 », c'est SAT recodé en un compte de points d'arrangement ; rien de la classe P n'y passe. La variante par les zéros apporte un mécanisme, l'interpolation de Barvinok, mais seulement dans le sens algorithme ⇒ facilité : des zéros proches de 2 ne prouveraient que l'échec de cette méthode, comme D le note.

### D8 · Témoins comme points fixes du Frobenius et grande monodromie

**Requête.** « monodromy Galois group of witnesses NP search problem algebraic family no rational section complexity "monodromy" lower bound computation Smale topological complexity Vassiliev ».

**Ce qui revient.** Duff 2025 définit la « largeur de Galois », mesure de complexité pour résoudre des systèmes algébriques dans un modèle restreint (opérations de corps et adjonction de racines), et montre que la monodromie en donne des minorants (résumé lu, [arXiv:2503.17884](https://arxiv.org/abs/2503.17884)). Rien sur NP ni sur le cube. La complexité topologique de Smale est le n° 36 de A.

**Verdict : voisine** (Duff, pour les modèles algébriques). Pour les circuits booléens, D conclut à une métaphore cassée par la densité de Zariski ; la recherche ne contredit pas ce constat. **Traduction par NP-complétude : non.**

### D9 · Borne invisible aux relaxations, forcée par la topologie

**Requête.** « Krokhin Opršal Wrochna Živný topology and adjunction promise constraint satisfaction Z2 index approximate graph coloring hardness ».

**Ce qui revient.** Krokhin, Opršal, Wrochna et Živný 2023 obtiennent par la topologie algébrique des renseignements sur les polymorphismes, puis la NP-difficulté de colorations approchées (moteur, [arXiv:2003.11351](https://arxiv.org/abs/2003.11351), SICOMP 52). Kahn, Saks et Sturtevant 1984 et Björner, Lovász et Yao 1992 sont dans A (n° 37) et dans le carnet.

**Verdict : déjà évoquée.** **Traduction par NP-complétude : non.**

### D10 · La dichotomie dont les deux branches gagnent

**Requête.** « hardness magnification Oliveira Santhanam "locality barrier" Chen Hirahara Oliveira Pich Rajgopal Santhanam ».

**Ce qui revient.** Chen, Hirahara, Oliveira, Pich, Rajgopal et Santhanam 2020 : la magnification contourne les preuves naturelles mais bute sur la barrière de localité (moteur, [arXiv:1911.08297](https://arxiv.org/abs/1911.08297)) ; Pich 2022 sur la localisabilité de la méthode d'approximation ([arXiv:2212.09285](https://arxiv.org/abs/2212.09285)). La fiche « méthode magnification » est au carnet.

**Verdict : déjà évoquée.** **Traduction par NP-complétude : non.**

### D11 · L'échelle de régularité de l'oracle

**Requêtes.**
1. « complexity of oracles relative to which P ≠ NP oracle in PSPACE OR "polynomial hierarchy" separating oracle implies P ≠ NP »
2. « "oracle" "P^A ≠ NP^A" "A in NP" OR "sparse oracle" Long Selman positive relativization Book quantitative relativizations »
3. « cstheory stackexchange "how complex must an oracle be" separating P and NP oracle computable in exponential time lower bound on oracle complexity »

**Ce qui revient.**
- **Voisin le plus proche.** Hitchcock, Sekoni et Shafei 2018 étagent les oracles par leur degré d'aléa effectif : P^A ≠ NP^A pour tout oracle aléatoire au sens des jeux de paris polynomiaux ; si P^A = NP^A pour un oracle p-aléatoire, alors P ≠ PSPACE ; si P^A ≠ NP^A pour tout oracle p-aléatoire, alors BPP ≠ EXP (résumé lu, [arXiv:1801.07317](https://arxiv.org/abs/1801.07317)). C'est une échelle d'oracles dont certains barreaux ont des conséquences sans oracle, ce qui est la forme de D11. **Ce qui diffère** : l'échelle est indexée par l'aléa (mesure à ressources bornées), pas par la classe de complexité de l'oracle séparateur ; il n'y a pas de « régularisation » de l'oracle de Baker, Gill et Solovay.
- **Relativisation positive.** Book, Long, Selman et coauteurs : chercher les cas où un résultat avec oracle entraîne un résultat sans oracle ; Long et Selman 1986 : la hiérarchie polynomiale s'effondre si et seulement si elle s'effondre relativement à un oracle creux (moteur, JACM 33, 1986).
- Creiner et Jackson 2022 placent dans la hiérarchie borélienne les ensembles d'oracles séparateurs (NP/coNP, PSPACE/PH, NP/BQP) et proposent une variante « Ellentuck » de l'hypothèse de l'oracle aléatoire (résumé lu, [arXiv:2210.12289](https://arxiv.org/abs/2210.12289)).
- Un oracle EXP-complet effondre P, NP et PSPACE (extrait d'Aaronson restitué par le moteur) : c'est le barreau du haut.
- Les deux barreaux de D (un oracle séparateur dans PH ou dans PSPACE aurait des conséquences sans oracle) sont des remarques élémentaires ; je n'ai pas trouvé de texte qui les énonce, mais leur nature rend l'absence peu significative.

**Verdict : voisine.** L'échelle comme objet, guidée par l'analogie de Navier–Stokes avec force, n'a pas été trouvée ; l'idée d'étager les oracles pour obtenir des conséquences sans oracle est la relativisation positive et l'article de Hitchcock et coauteurs. **Traduction par NP-complétude : non** ; c'est une transformation de la barrière, pas du problème.

### D12 · Local-global et Brauer–Manin pour l'insatisfiabilité

**Requêtes.**
1. « Brauer-Manin obstruction OR "Hasse principle" SAT NP-complete OR "proof complexity" OR "P vs NP" local-global »
2. « Ó Conghaile cohomology constraint satisfaction structure isomorphism local consistency global solution sheaf Abramsky »

**Ce qui revient.** Aucun texte ne relie Brauer–Manin ou le principe de Hasse à SAT ou à la complexité des preuves. Le voisin local-global est Ó Conghaile 2022 : CSP et isomorphisme de structures vus comme existence de sections globales de préfaisceaux, obstructions détectées par la cohomologie de Čech, algorithmes polynomiaux pour ℤ_k fixé (moteur, [arXiv:2206.15253](https://arxiv.org/abs/2206.15253), MFCS 2022), dans la suite des travaux d'Abramsky sur la contextualité.

**Verdict : voisine** (Ó Conghaile, pour la forme local-global cohomologique). La version Brauer–Manin n'a pas été trouvée ; D la juge vide, puisque x² = x rend le principe trivialement vrai. **Traduction par NP-complétude : oui pour le codage X_φ** (points rationnels de X_φ = affectations satisfaisantes).

## Limites

- **Lectures.** Les verdicts reposent sur des pages de résumé d'arXiv et sur ce que le moteur restitue. Un seul texte complet a été lu (Brown, Freedman, Lin et Susskind, sur PMC, et seulement pour y chercher « Ricci » et « flow »). Les lignes « moteur » sont à confirmer sur la page source.
- **PDF non ouverts**, à demander si la direction veut trancher :
  - [arXiv:2111.12700v1](https://arxiv.org/abs/2111.12700v1) (Brown, Freedman, Lin et Susskind, première version), pour la note sur le flot de Ricci que le moteur annonce ;
  - [arXiv:1202.4301](https://arxiv.org/pdf/1202.4301) (Mittmann, Saxena et Scheiblechner), pour voir si le Witt-jacobien a un analogue sur le cube ;
  - [arXiv:2307.03446](https://arxiv.org/pdf/2307.03446) (Schnider et Weber), pour la définition exacte de l'espace des solutions et toute mention de la caractéristique d'Euler.
- **Requêtes.** Deux à huit requêtes par proposition, toutes en anglais, par un moteur généraliste. Je n'ai pas interrogé MathOverflow ni cstheory.stackexchange par leur propre recherche ; une requête visant cstheory (D11) n'a rendu aucun fil de ce site. Les blogs (Aaronson, Fortnow et Gasarch, Lipton et Regan, Kalai, Tao) n'ont été atteints que par le moteur, et seule une page d'Aaronson est sortie (D11).
- **« Non trouvée » (D3) et les parties non trouvées des voisines** veulent dire « rien dans ces requêtes », pas « nouveau ». Une proposition peut avoir été évoquée sous un autre vocabulaire, par exemple les opérateurs de Dunkl sous le nom de « dérivées de réflexion » ou de « différences divisées ».
- **Propositions D2, D5, D9, D10** : vérifiées par une requête chacune, parce que D les donnait déjà pour connues ; leurs références classiques (Smolensky, Håstad, Kahn, Saks et Sturtevant) sont citées de mémoire ou par le carnet.
- **Auteurs non relevés** : arXiv:2604.05421 (analogue lisse des opérateurs de Dunkl) ; arXiv:2411.19351 (arrangement des couplages). Leur clé reste vide dans le CSV.
- **Calculs de D** : je n'en ai refait aucun ; ce rapport ne porte que sur l'antériorité.

## Pièces

- Registre bibliographique d'attente : `memoire/bibliographie-a-integrer/2026-12-09-inventaire-e2.csv`.
- Rapports lus en entier : [A-rivage](A-rivage.md), [D-gestes](D-gestes.md).

## Provenance

Agent E2, Claude Opus, contexte neuf, le 9 décembre 2026. Environ 70 appels d’outils : 2 lectures de fichiers, 6 commandes du shell, 1 chargement d’outils, 42 recherches web, 13 consultations de pages, 3 écritures ou corrections. Le contrôle `verifier_bibliographie.py` sur ce rapport ne signale que des travaux absents de la bibliographie maîtresse, tous portés par le CSV d’attente.
