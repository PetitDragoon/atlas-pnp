# Route « Importer une séparation algébrique » · Antériorité de l'ingrédient manquant du cycle 88 : traitement par lots, conversion, partie set-multilinéaire

Bibliothécaire de route, Claude Opus 5.5, 8 décembre 2026. Ce n'est pas un cycle : c'est une recherche d'antériorité ciblée, pour décider de la suite après le cycle 88 (clos au niveau 3). Pages HTML seulement, aucun PDF ouvert ni téléchargé. Requêtes web limitées à des notions mathématiques publiques.

Niveaux de lecture : `[lu]` (texte lu, en HTML), `[lu par extraits]`, `[résumé seulement]` (résumé ou notice d'éditeur), `[de mémoire]` (non vérifié ce jour). Toute déduction de mon cru porte `[Inférence]`.

## Questions et réponses

**Connaît-on un moyen d'évaluer un même circuit en beaucoup de points pour presque rien par point, comme le fait le rejeu d'OpenAI ?** Oui, mais seulement quand le circuit a un petit degré, peu de monômes ou une structure particulière. Le résultat le plus général, celui de Williams en 2016, facture lui aussi « le degré par requête ». Pour un circuit booléen quelconque, dont le degré peut être énorme, aucun résultat connu ne fait mieux qu'une évaluation complète par point.

**Peut-on alors convertir le circuit booléen en un polynôme de petit degré, juste sur 0 et 1, sans trop le grossir ?** C'est exactement la question de la multilinéarisation. Hrubeš a montré en 2015 que, si VP ≠ VNP, cela coûte une taille superpolynomiale pour certaines fonctions faciles. Son résumé ne dit rien de la seule composante de degré n ni de la partie set-multilinéaire, et sa perte chiffrée n'est pas lisible sans le PDF.

**La question Q4 sur la partie set-multilinéaire est-elle déjà tranchée quelque part ?** Non. Les techniques connues de set-multilinéarisation (Raz 2013, Limaye–Srinivasan–Tavenas 2021) coûtent une exponentielle du nombre de blocs, ici n. L'exemple de Bürgisser 2024 extrait un coefficient selon des variables auxiliaires, et non selon les variables mêmes de la sortie, comme le fait Q4.

## Ce que le carnet savait déjà

Index par le sens : `~/.cache/second-cerveau/pnp/manifeste.json` daté du 8 décembre 2026, 0 h 22. Une seule fiche est plus récente (blocage « horaires partiels »), sans rapport avec cette recherche. L'index n'a pas été reconstruit, conformément à la consigne.

**Requêtes par les mots** (`python3 -B memoire.py mots …`) :

- `"batch evaluation"` : aucune fiche ne contient les deux mots. Fiches proches par mots rares : « lignes neutres Fournit et Manque », fiche 14 (limites de la compression), veilles OpenAI 116, 142, 165 et 208, résolution ETH par déformation et interpolation, fiche 22. Aucune ne traite d'évaluation groupée de circuits.
- `"Uhlig"` : aucune correspondance.
- `"somme directe"` : codage d'index par le minrang, résolution IP = PSPACE, blocage « recombiner les blocs », veilles diverses. Aucune ne parle de somme directe de circuits.
- `"set-multilinéaire"` : la fiche du cycle 88, la veille 074, la résolution « parité hors de AC⁰[p] ».
- `"Kedlaya Umans"` : rien de pertinent (Weil II, Deligne, Stepanov–Bombieri, veille 379).
- `"multilinéarisation Hrubeš"` : la fiche du cycle 88 et le blocage du 6 décembre.
- `"Merlin Arthur évaluation"` : résolution MA_EXP hors de P/poly, sans lien avec l'évaluation groupée.

**Requêtes par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`) :

1. « Évaluer un circuit sur beaucoup d'entrées à la fois pour moins cher que chaque évaluation séparée » : fiches 14, 12, 31, 22 et 34, le solde du passage au rayon prescrit, le lemme de commutation par codage, la fiche du cycle 88 (rang 7), la veille 112, la clique monotone par approximation. Aucune ne cite Uhlig ni Williams 2016.
2. « Convertir un circuit juste sur 0 et 1 en un circuit dont la composante de degré n est juste » : le blocage de la partie multilinéaire et la fiche du cycle 88 (ex æquo au rang 1), puis le blocage du 6 décembre, « deux preuves de VP ≠ VNP par la méthode », les veilles 130, 015, 347 et 306, la parité hors de AC⁰[p] et la fiche 15.
3. « Extraire la partie set-multilinéaire ou la composante homogène d'un circuit arithmétique » : le blocage multilinéaire, la fiche du cycle 88, le concept « transporter un résultat », le blocage du 6 décembre, la résolution VP ≠ VNP par la géométrie métrique, les veilles 086 et 379, la résolution de Williams (« un algorithme donne une borne »), la fiche 12.
4. « Borne inférieure de somme directe pour les circuits booléens » : le blocage du 6 décembre (rang 1), le blocage multilinéaire, le concept « borner les ressources », la fiche 06 (Williams), la fiche du cycle 88, les arbres algébriques, la somme signée sans annulation, le dépôt Breuker, la veille 379 et la fiche 08.

**Lues en entier** : la fiche du cycle 88 (`2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md`), le blocage de la partie multilinéaire, le blocage du 6 décembre, la fiche 12, la fiche 06 et la résolution de Williams ; les sources du cycle 88 (`CYC-0088-sources.md`) ; dans la démonstration v2, les sections « Objection 3 », « R4 » et « Q4 » ; dans la critique, la tâche 3 (Q4) ; dans `Paper.tex`, les l. 155–170, 749–758, 852–868 et 1070–1080, et les entrées Uhlig et Williams de `references.tex`.

**Ce que le carnet savait :**

1. Le rejeu facture « essentiellement le degré par requête » : un arbre d'analyse à n feuilles coûte Õ(n) (l. 165–167, 863–864). Lire des valeurs booléennes coûterait une évaluation complète, de taille M, par requête (v2, R4 (c)).
2. Sur 𝔽₂, en caractéristique fixe, Frobenius lève l'obstacle de l'évaluateur. Il reste le coût Õ(D) par requête, d'où la classe D ≲ n^(1+2τ/3) (C-496, niveau 1).
3. Hrubeš 2016 exclut, si VP ≠ VNP, la conversion bon marché vers le représentant multilinéaire. Il n'exclut pas la conversion vers un défaut nul (critique du cycle 88, objection 2). Son texte n'a jamais été lu : `[résumé seulement]` dans les deux dossiers précédents.
4. SML(VP) est compris entre VP_sml et VNP_sml. Avec des variables auxiliaires, la clôture de SML(VP) par projections est VNP tout entier (critique, § 3).
5. Le carnet ne contenait aucune ligne sur Uhlig, sur Williams 2016 (CCC) ni sur aucune forme d'évaluation groupée de circuits.

**Ce qu'il ignorait** : l'énoncé chiffré de Williams 2016, la forme connue du théorème d'Uhlig, les résultats d'amortissement de Potechin et de Robere–Zuiddam, la forme exacte de la proposition 3.1 de Bürgisser 2024, ainsi que le constat que le coût du rejeu est la longueur d'un chemin de comptage, et non un travail total (section 4).

## 1 · Traitement par lots (I1), dans toutes les branches

### Ce que le rejeu facture, relu sur le texte `[lu]`

L'« algorithme par lots » des l. 854–866 est « an ordinary RAM » de temps Õ(rn), exécutée le long d'**un** chemin deviné : elle devine les liens intérieurs, puis « one ordered parse per slot ». L'exécution vive somme ces chemins modulo p, avec poly(M) bits de conseil. Le coût compté est donc la **longueur d'un chemin de comptage**, et non le travail total. Presque toute la littérature sur l'évaluation groupée mesure au contraire le travail total d'un algorithme déterministe ou la taille d'un circuit. Il faut garder cette différence en tête pour chaque résultat ci-dessous.

### Uhlig 1974 et Uhlig 1992

- **Uhlig 1992** `[résumé seulement]` (page Cambridge du chapitre, pp. 165–173 du recueil *Boolean Function Complexity*, LMS Lecture Note Series 169). Soit f une fonction booléenne arbitraire de n variables, calculée par un réseau à n entrées et une sortie. Pour calculer f en r vecteurs, r copies du réseau suffisent. Mais un seul réseau à nr entrées et r sorties fait en général mieux, « comme l'a déjà montré Uhlig (1974) ». Le chapitre en donne une preuve nouvelle et simple, par une nouvelle méthode de construction, et montre que la profondeur obtenue est « presque » minimale. La page ne chiffre ni r ni la taille.
- **Uhlig 1974**, forme connue par source secondaire `[lu par extraits]` (Potechin, arXiv:1611.06632, introduction, ar5iv) : pour **toute** fonction f de n variables, tant que r = 2^(o(n/log n)), il existe un circuit de taille O(2^n/n) qui calcule f en r entrées distinctes à la fois. La référence d'origine, d'après la bibliographie de Potechin, est : D. Uhlig, « On the synthesis of self-correcting schemes for functional elements with a small number of reliable elements », *Math. Notes Acad. Sci. USSR* 16, 558–562, 1974. Le texte original n'est pas lu.
- **Pour I1 : non.** `[Inférence]` Le théorème part de la table de vérité. Il donne r copies au prix d'une seule pour les fonctions les plus dures, de taille ≈ 2^N/N avec N entrées. Ici le circuit a N = 2n entrées et une taille M = 2^(n^σ) ≪ 2^(2n)/(2n). Le théorème ne lit pas la taille M du circuit donné. Il ne donne rien pour un circuit de taille M arbitraire, et il ne vise pas le modèle de comptage. Il établit seulement l'échec d'une **somme directe** générale pour les circuits (pas de « r copies coûtent r fois plus » dans le pire cas).

### Williams 2016 (CCC), évaluation groupée avec Merlin et Arthur

`[lu]` pour le résumé (arXiv:1601.04743) et `[lu par extraits]` pour le texte (ar5iv, § 1.1, théorèmes 1.1, 3.1, 3.3).

- **Énoncé (théorème 1.1, version précise : théorème 3.1).** Soit C un circuit arithmétique sur un corps 𝔽, à n entrées, de taille s et de degré d, et soient K points a₁, …, a_K ∈ 𝔽ⁿ. Merlin envoie les valeurs C(a₁), …, C(a_K) et une preuve de longueur Õ(K·d). Arthur tire poly(log(dK|𝔽|/ε)) bits aléatoires, vérifie en temps Õ(K·max(d, n) + s) et se trompe avec une probabilité inférieure à ε.
- **Mécanisme.** On interpole des polynômes Ψ_j de degré ≤ K qui passent par les coordonnées des points. R(x) = C(Ψ₁(x), …, Ψₙ(x)) est univarié, de degré ≤ dK, et R(α_i) = C(a_i). Merlin envoie Q, présenté comme égal à R. Arthur vérifie Q(r) = C(Ψ(r)) en un point aléatoire r, ce qui demande **une seule** évaluation du circuit (le terme + s), puis lit les K valeurs par évaluation multipoint de Q.
- **Circuits booléens.** Pour #SAT, une formule à m connecteurs est d'abord équilibrée en profondeur c·log m (Brent 1974 et Spira). L'arithmétisation lui donne alors un degré ≤ m^(O(1)) (théorème 3.3). Un circuit de profondeur o(n) devient une formule de taille exp(o(n)). Le texte note que d « could be much larger than n ». Il présente le théorème comme très puissant pour les circuits arithmétiques **de petit degré**.
- **Pour I1 : non, mais c'est le meilleur gabarit.** `[Inférence]`
  - Le coût par requête est **le degré**, Õ(max(d, n)). C'est la même monnaie que le rejeu (« charging essentially only degree per query »). Pour un circuit booléen général de taille M, le degré formel peut atteindre 2^M. La preuve de Williams ne contient aucun mécanisme qui abaisse le degré.
  - Le modèle diffère. Arthur utilise le hasard, et la correction n'est que probable. Un comptage modulo p somme **toutes** les preuves Q qui passent le test, et pas seulement la bonne : il y en a de l'ordre de |𝔽|^(dK − 1). Le protocole ne se transporte donc pas tel quel en un comptage exact.
  - Ce que Williams fournit vraiment : la confirmation que l'économie « une évaluation du circuit partagée, plus le degré par point » est la forme connue la plus générale du traitement par lots. Son terme « + s » partagé est attrayant, mais il ne sert qu'à la vérification aléatoire.

### La méthode polynomiale de Williams (évaluation par multiplication rectangulaire)

`[lu par extraits]` (Williams, « Faster all-pairs shortest paths via circuit complexity », arXiv:1312.6680, ar5iv, théorème 2.2 et lemme 2.2).

- **Énoncé.** Un polynôme p à 2k variables sur ℤ, donné par ses monômes, avec m ≤ n^0,1 monômes, s'évalue sur tous les points de A × B (A, B ⊆ {0,1}^k, |A| = |B| = n) en n²·poly(log n) opérations, contre n^2,1 naïvement. On écrit chaque monôme comme un produit d'une partie en X et d'une partie en Y, puis on fait un produit de matrices n × m par m × n (Coppersmith 1982).
- **Circuits couverts.** Il faut d'abord un polynôme creux. Les circuits ACC de taille s et de profondeur e deviennent des circuits SYM∘AND à 2^(O(log^(f(e,m)) s)) portes (Yao ; Beigel 1994 ; Allender et Gore). AC⁰ avec portes XOR passe par les polynômes aléatoires de Razborov et Smolensky. Le texte dit que la méthode ne s'applique pas à des circuits arbitraires.
- **Pour I1 : non.** `[Inférence]` Le coût est un travail total. Il dépend du nombre de monômes, qui vaut jusqu'à 4ⁿ pour le représentant multilinéaire d'un circuit sur 2n bits. Le passage à un polynôme creux n'existe que pour ACC (exact, mais avec une porte symétrique au sommet, qui n'est pas un comptage modulo p) et pour AC⁰[⊕] (seulement probabiliste).

### Évaluation multipoint (Kedlaya–Umans et suites)

- Kedlaya 2011 (Kedlaya et Umans, *SIAM J. Comput.*) `[résumé seulement]`, par source secondaire : Bhargava 2023 (Bhargava, Ghosh, Kumar et Mohapatra, arXiv:2111.07572, résumé lu). Kedlaya et Umans évaluent en temps presque linéaire un polynôme à m variables, de degré < d en chaque variable, **donné par ses coefficients**, en N points d'un corps fini, pourvu que m ≤ d^(o(1)). Bhargava et al. obtiennent (N + d^m)^(1+o(1))·poly(log q, d, p, m) en petite caractéristique, sans la restriction sur m. La formule exacte de Kedlaya–Umans n'a pas été lue (PDF).
- **Pour I1 : non.** `[Inférence]` L'entrée est la liste des coefficients, et le coût contient le terme d^m. Pour un polynôme multilinéaire en 2n variables, d = 2 et d^m = 4ⁿ, ce qui dépasse de loin M = 2^(n^σ). Il faudrait en outre les coefficients du représentant multilinéaire, que le circuit ne donne pas.

### Complexité amortie et sommes directes

- **Potechin** `[lu par extraits]` (arXiv:1611.06632, ar5iv, théorème 3.1) : pour toute f à n variables, un programme de branchement calcule f sur m = 2^(2ⁿ − 1) copies en taille ≤ 32n·2^(2ⁿ), soit O(n) par copie.
- **Robere 2021** (Robere et Zuiddam, ECCC TR21-035, FOCS 2021) `[résumé seulement]` :
  - la complexité amortie d'un modèle de circuits à base finie de portes est égale au maximum ponctuel des mesures de complexité formelles associées ;
  - pour les programmes de branchement catalytiques, si f est de degré d sur 𝔽₂, on peut réduire le nombre de copies à 2^(binom(n, ≤ d)) en gardant une taille totale O(mn).
- **Sommes directes pour des circuits linéaires.** Elles échouent, par la multiplication rapide des matrices : remarque d'un rapporteur transmise à Paul 1976 (corollaire 2), selon la page du problème 7.7 de Jukna `[lu]` (page HTML de S. Jukna, liée à Jukna 2012). Le même phénomène est le cas « Ax pour r vecteurs x », qui coûte moins que r·n².
- **Pour I1 : non.** `[Inférence]` L'amortissement à O(n) par copie existe, mais seulement avec un nombre de copies doublement exponentiel en n (Potechin), ou exponentiel en le nombre de monômes de degré ≤ d (Robere–Zuiddam). Le rejeu a r = 2^(n^ρ) requêtes par équipe, et les points sont distincts et devinés. Aucun résultat ne donne un amortissement pour un r de cet ordre. Aucun résultat ne prouve non plus une borne inférieure de somme directe pour des circuits généraux : ce serait une borne inférieure de circuits pour une fonction à plusieurs sorties, hors de portée.

### Sommes de contrôle, extensions de faible degré, PCP et protocoles de somme

- Goldwasser 2015 (Goldwasser, Kalai et Rothblum, « interactive proofs for muggles », JACM) `[de mémoire]` : un vérificateur interactif contrôle un circuit uniforme de profondeur D en temps proche de n + D·polylog, par des sommes de contrôle sur les extensions de faible degré, couche par couche.
- Reingold 2018 (Reingold, Rothblum et Rothblum, CCC 2018) `[résumé seulement]` : k énoncés UP se vérifient ensemble par une preuve interactive à nombre constant de tours, de communication k^δ·poly(m), où m est la longueur des témoins.
- **Pour I1 : non.** `[Inférence]` Ces protocoles sont interactifs et probabilistes. Ils ne se transportent pas en un comptage exact modulo p. De plus, la valeur de l'extension multilinéaire d'une fonction booléenne en un point non booléen est une somme de Möbius de 2^(2n) valeurs : la lire coûte plus cher que le circuit. Enfin, le filtre du 6 décembre s'applique : une relecture qui ne consulte que des valeurs d'extensions de faible degré algébrise.

### Bilan de la question 1

| Résultat | Ce qu'il batche | Coût par point | Pourquoi il ne donne pas I1 |
|---|---|---|---|
| Uhlig 1974, 1992 | toute f, r = 2^(o(N/log N)) copies | ≈ 2^N/(N·r) | taille de pire cas, ignore la taille M du circuit |
| Williams 2016 (CCC) | circuit arithmétique de degré d | Õ(max(d, n)), plus s partagé | facture le degré ; protocole Merlin–Arthur, non exact |
| Méthode polynomiale | polynôme à m monômes, ACC via SYM∘AND | ≈ m/n | demande un polynôme creux, travail total |
| Kedlaya–Umans | polynôme donné par coefficients | (N + d^m)/N | terme d^m = 4ⁿ ici |
| Potechin, Robere–Zuiddam | toute f, programmes de branchement | O(n) | demande 2^(2ⁿ) copies |
| Paul 1976 (rapporteur), matrices | circuits linéaires | o(n²) | structure linéaire seulement |
| Goldwasser 2015, Reingold 2018 | vérification interactive | ≈ n + profondeur | probabiliste, interactif, non exact |

## 2 · Conversion « fonctionnel → défaut nul » (I2)

- **Hrubeš 2016** `[résumé seulement]` (page ECCC TR15-067, lue ce jour : 21 avril 2015, sans révision).
  - Pour f : {0,1}ⁿ → {0,1}, f̂ est l'unique polynôme multilinéaire qui coïncide avec f sur le cube. Si VP ≠ VNP, il existe une f calculable en temps polynomial dont f̂ exige des circuits arithmétiques de taille superpolynomiale. f peut être une 2-CNF monotone ou un produit de fonctions affines. Le résultat vaut sur tout corps.
  - En caractéristique 2, il donne de nouvelles familles VNP-complètes : EC_n (compter les recouvrements par arêtes d'un graphe) et mclique_n (compter les cliques d'un graphe privé d'un couplage parfait).
  - Le résumé ne dit **rien** d'une conversion vers un circuit dont seule la composante de degré n, ou la partie set-multilinéaire, serait juste. Il ne donne aucune perte chiffrée.
  - `[Inférence]` Ses fonctions dures ont des représentants de petite taille **et de degré polynomial** : le produit Π (x_u + x_v − x_u x_v) d'une 2-CNF monotone est de taille O(m) et de degré 2m. Seul le représentant de degré ≤ N est dur. La frontière qui compte pour I1 et pour I2 se situe donc entre le degré N et le degré N·polylog, et Hrubeš ne la traite pas.
- **Forbes 2016** (Forbes, Kumar et Saptharishi) : déjà au carnet, `[lu par extraits]` au cycle 88. Il établit des bornes fonctionnelles en profondeur 3 et 4.
- **Au-delà de Forbes, Kumar et Saptharishi** :
  - Chillara 2021 (ECCC TR21-105) `[résumé seulement]` : un circuit Σ∧ΣΠ de degré individuel borné, par O(d/k²) environ, qui calcule fonctionnellement IMM_(n,d) sur {0,1}^(n²d) a une taille n^(Ω(k)), pour Ω(log² n) ≤ d ≤ n^0,01. L'auteur note qu'étendre ce résultat au degré individuel quasi polynomial séparerait finement ACC⁰ de GapL.
  - Hakoniemi 2024 (Hakoniemi, Limaye et Tzameret) et Forbes, Shpilka, Tzameret et Wigderson (CCC 2016, clé « Forbes 2016 » au carnet) sont déjà au carnet. Ils portent sur la complexité des preuves.
  - Aucun travail trouvé sur une conversion « circuit booléen → polynôme de degré ≤ n exact sur le cube » de coût contrôlé, ni sur une conversion vers un défaut nul.
- **Valiant 1979** (critère) et **Bürgisser 2024** (proposition 2.27, `[lu]` ce jour en HTML) : si φ ∈ #P/poly, alors Σ_e φ(e)x^e est p-définissable, donc dans VNP. On en tire que le représentant multilinéaire d'une fonction de P/poly est toujours dans VNP. C'est la borne supérieure qui encadre I2.

## 3 · Q4 : la classe SML(VP) (I3)

- **Bürgisser 2024, proposition 3.1** `[lu]` (HTML de arXiv:2406.06217v1). Elle dit : si (f_n) est p-définissable, toute suite de ses coefficients l'est aussi. On fixe un monôme en un sous-ensemble Y_n des variables, et le coefficient h_n est un polynôme en X_n ∖ Y_n. **Les variables extraites sont séparées des variables restantes.** La non-clôture de VF, VBP et VP vient d'un exemple qui suit, et non de la proposition elle-même : f_n = Π_i (Σ_j x_ij y_j) est dans VF, et le coefficient de y₁⋯yₙ est le permanent. Si VP ≠ VNP, VF, VBP et VP ne sont donc pas clos par extraction de coefficients. La rédaction du 6 décembre, « proposition 3.1 : VP, VF et VBP ne sont pas clos… », est à préciser en ce sens.
- **Ce que cela dit de SML(VP).** `[Inférence]` Rien directement. Dans SML, on ne fixe pas un monôme d'auxiliaires : on garde, dans les variables mêmes de la sortie, les 2ⁿ coefficients des monômes m_x, un par bloc binaire. C'est l'extraction **liée** de la critique du cycle 88, face à l'extraction **auxiliaire** de Bürgisser. La critique a déjà montré que l'extraction auxiliaire en blocs binaires redonne VNP. Le transfert à l'extraction liée est précisément Q4, et aucune source ne le traite.
- **Raz 2013** `[résumé seulement]` (notice JACM 60(6), d'après la recherche, et Bürgisser 2024, § 5.3, `[lu]`) : une formule de taille s et de profondeur d qui calcule un polynôme set-multilinéaire de degré r devient une formule set-multilinéaire de taille O((d + 2)^r·s). Pour r ≤ log n/log log n, des bornes de rang tensoriel donneraient des bornes de formules.
- **Limaye 2021** (Limaye, Srinivasan et Tavenas, ECCC TR21-081, révision du 6 juillet 2021) `[résumé seulement]`. La réduction des circuits de profondeur constante aux circuits set-multilinéaires a un coût exponentiel en d et polynomial en s, en caractéristique 0. La borne set-multilinéaire vaut sur tout corps, avec d = o(log n). La forme exacte d^(O(d))·s n'est pas confirmée par la page.
- **Pour Q4.** `[Inférence]` Toutes les set-multilinéarisations connues coûtent une exponentielle du nombre r de blocs. Elles ne sont « bon marché » que pour r ≤ log n/log log n. Dans Q4, il y a r = n blocs binaires, ce qui revient au coût 2ⁿ de l'interpolation (R-b). Ces travaux ne décident donc pas Q4.
- **Mahajan 2016** (Mahajan, Saurabh et Tavenas, *Information Processing Letters* 116(2)) `[résumé seulement]`, d'après une notice indirecte : une somme exponentielle sur des entrées booléennes d'un polynôme calculé par un circuit multilinéaire se calcule par un circuit multilinéaire de taille polynomiale, sur tout corps. D'où VNP multilinéaire = VP multilinéaire. Selon la même notice, le résultat s'étend au cas d'un polynôme multilinéaire dans les variables de sommation ; les conditions exactes ne sont pas lues.
  - `[Inférence]` Par (R-b), SML(C) est une somme de Möbius sur n bits de spécialisations de hom_n(C). Si le sommande était multilinéaire dans les variables de sommation, la réponse à Q4 serait négative pour toute famille dure. Mais la spécialisation Z_(i,b) ↦ s_i·Z_(i,b) est de degré égal au degré du bloc i, jusqu'à n. Ce résultat ne s'applique donc pas tel quel. Il indique seulement qu'une réponse positive à Q4 doit passer par des sommandes de degré élevé dans les variables de sommation. C'est une piste de lecture, pas un énoncé.
- **Valiant 1979** (critère) : il place SML(VP) dans VNP, comme la critique l'a dit.

## 4 · Le théorème connu le plus général

### Le cadre `[Inférence]`

Dans le rejeu, une évaluation coûte la longueur T d'un chemin de comptage, qui lit au plus T bits d'entrée. Pour chaque chemin, l'indicatrice d'acceptation est un produit d'au plus T littéraux x_i ou 1 − x_i. Le nombre de chemins acceptants, modulo p, est donc un **représentant de degré ≤ T** de la fonction calculée. Ainsi, une procédure I1 de coût Õ(n) par requête produit, pour tout circuit C de taille M, un représentant de C sur le cube de degré Õ(n), engendré par une machine de comptage à poly(M) bits de conseil. Réciproquement, un tel représentant, s'il a un circuit de taille poly(M) dans la forme des arbres d'analyse, se rejoue au coût du degré, comme dans le texte (l. 858–864).

### Côté possibilité : Williams 2016 (CCC), théorèmes 1.1 et 3.1

- **Hypothèses.** Circuit arithmétique de taille s et de degré d sur 𝔽 ; K points ; protocole Merlin–Arthur avec erreur ε.
- **Traduction.** K = r requêtes d'une équipe ; s = M ; d = degré du représentant arithmétisé du circuit sur le cube ; 𝔽 = 𝔽_p ou une extension ; les devinettes de Merlin deviennent la somme sur les chemins ; le hasard d'Arthur n'a pas d'équivalent dans un comptage exact.
- **Déduction.** Même en oubliant la différence de modèle, le coût est Õ(r·max(d, n) + M). Il tient dans le budget Õ(rn) seulement si d = Õ(n) (et M ≤ Õ(rn) pour le terme partagé). Pour un circuit booléen quelconque, d peut atteindre 2^M. Le théorème ramène donc I1 à l'existence d'un représentant de degré Õ(n) et de taille poly(M), c'est-à-dire à I2 au degré Õ(n). Dans le modèle de comptage, il n'apporte rien de plus que les arbres d'analyse du texte.
- **Première étape qui reste à prouver** : pour tout circuit booléen C de taille M sur 2n bits, un représentant sur le cube de degré ≤ n·polylog(n) et de circuit de taille poly(M).

### Côté impossibilité : Hrubeš 2016, sous VP ≠ VNP

- **Hypothèses.** VP ≠ VNP ; f calculable en temps polynomial ; f̂ est le représentant **multilinéaire**, de degré ≤ N ; perte polynomiale.
- **Traduction.** Ce théorème exclut la voie par arbres d'analyse au degré ≤ N pour certaines fonctions de P/poly, avec une perte polynomiale.
- **Ce qui manque pour conclure dans le modèle du rejeu :**
  1. **L'échelle.** Le rejeu tolère une perte poly(M) = 2^(O(n^σ)) sur N = 2n entrées. Si la réduction de Hrubeš envoie f_m sur f̂ pour une fonction à N = m^c variables, une borne 2^(m^σ) pour f_m donne seulement 2^(N^(σ/c)), ce qui reste sous poly(M) dès que c > 1. Il faut l'exposant c de la réduction, que le résumé ne donne pas (PDF).
  2. **Le degré.** I1 demande un degré Õ(n), un peu au-dessus de N. Les fonctions de Hrubeš ont déjà de petits représentants de degré polynomial. On ne sait pas si un représentant de degré N·polylog et de taille poly(M) est aussi dur que le représentant multilinéaire.
  3. **Le modèle.** Un chemin de comptage n'est pas tenu de suivre des arbres d'analyse d'un circuit arithmétique. La forme générale de I1 est l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M), pour les fonctions de 2n bits. On ne connaît ni cette inclusion ni sa négation. La réfuter demanderait une borne inférieure contre le temps de comptage quasi linéaire avec un conseil de poly(M) bits, pour une fonction de petite taille de circuit. Un argument de dénombrement ne suffit pas, car le conseil a poly(M) ≥ M log M bits. Aucun travail trouvé.

### Verdict

Dans les branches consultées, I1 n'a pas de prise : tous les traitements par lots connus paient le degré, le nombre de monômes, une structure, ou un nombre de copies astronomique. I1 se ramène à I2 au degré Õ(n), qui est le problème de Hrubeš pris à une autre échelle. L'impossibilité n'est pas démontrée non plus : elle passe par une borne contre ⊕_pTIME quasi linéaire avec conseil, ou par une version chiffrée de Hrubeš.

## Non trouvé

- Un traitement par lots, dans un modèle de comptage exact (modulo p), de r évaluations d'un circuit booléen arbitraire de taille M pour o(r·M) par chemin.
- Une borne inférieure de somme directe pour des circuits booléens généraux en r points, et une borne contre ⊕TIME quasi linéaire avec conseil pour une fonction de SIZE(M). Une requête générique n'a rien rendu de pertinent.
- Une conversion d'un circuit booléen en un circuit dont seule la composante de degré n, ou la partie set-multilinéaire en blocs binaires, est juste.
- Un travail sur l'extraction « liée » de la partie set-multilinéaire (blocs = variables de sortie, n blocs binaires), qui est Q4.
- Le texte original d'Uhlig 1974 et l'énoncé chiffré d'Uhlig 1992 (r, taille).
- La perte quantitative de Hrubeš 2016, et la manière dont sa preuve obtient la dureté : passe-t-elle par une extraction de coefficients ou par une partie set-multilinéaire de f̂ ?

## PDF à demander

| Titre | URL légale | Taille | Accès | Ce qu'on y chercherait |
|---|---|---|---|---|
| Hrubeš, *On hardness of multilinearization, and VNP completeness in characteristics two* (ECCC TR15-067) | https://eccc.weizmann.ac.il/report/2015/067/download | non affichée | gratuit | Perte exacte (exposant c) ; la preuve passe-t-elle par la partie set-multilinéaire ou par un coefficient de f̂ ? Cela dirait si elle exclut aussi la conversion vers un défaut nul (I2). |
| Uhlig, *Networks computing Boolean functions for multiple input values* (Boolean Function Complexity, LMS LN 169, pp. 165–173) | https://doi.org/10.1017/CBO9780511526633.013 | non affichée | payant (Cambridge) | Énoncé chiffré : r maximal, taille, profondeur ; la construction lit-elle la table de vérité ou un circuit donné ? |
| Uhlig, *On the synthesis of self-correcting schemes…*, Math. Notes 16 (1974) | éditeur Springer (Mathematical Notes), notice non localisée | non affichée | payant | Énoncé d'origine. Facultatif si le chapitre de 1992 suffit. |
| Robere et Zuiddam, *Amortized circuit complexity, formal complexity measures, and catalytic algorithms* (ECCC TR21-035, révision 1) | https://eccc.weizmann.ac.il/report/2021/035/download | non affichée | gratuit | Énoncé d'Uhlig cité ; ce que la dualité dit de la complexité amortie des **circuits** pour une f fixée ; un amortissement pour r polynomial en la taille. |
| Kedlaya et Umans, *Fast polynomial factorization and modular composition* (SIAM J. Comput. 40(6), 2011) | https://dspace.mit.edu/handle/1721.1/71792 (dépôt MIT, PDF) | non affichée | gratuit | Formule exacte de l'évaluation multipoint multivariée. Faible priorité. |
| Limaye, Srinivasan et Tavenas (ECCC TR21-081) | https://eccc.weizmann.ac.il/report/2021/081/download | non affichée | gratuit | Énoncé exact du lemme de set-multilinéarisation (d^(O(d))·s ?) ; s'applique-t-il à la projection SML d'un circuit qui ne calcule pas un polynôme set-multilinéaire ? Faible priorité pour Q4. |

## Bibliographie

| Clé | Auteurs | Année | Titre | Publication | Identifiants | Accès | Lecture |
|---|---|---|---|---|---|---|---|
| OpenAI 2026 | OpenAI | 2026 | VP and VNP are different | dépôt openai/math, révision 3344da59 | — | gratuit | [lu] l. 155–170, 749–758, 852–868, 1070–1080 |
| Uhlig 1992 | Dietmar Uhlig | 1992 | Networks computing Boolean functions for multiple input values | Boolean Function Complexity, LMS Lecture Note Ser. 169, Cambridge UP, pp. 165–173 | doi:10.1017/CBO9780511526633.013 | payant | [résumé seulement] |
| Uhlig 1974 | Dietmar Uhlig | 1974 | On the synthesis of self-correcting schemes for functional elements with a small number of reliable elements | Math. Notes Acad. Sci. USSR 16, 558–562 | — | payant | [lu par extraits] via Potechin |
| Williams 2016 | Ryan Williams | 2016 | Strong ETH Breaks With Merlin and Arthur: Short Non-Interactive Proofs of Batch Evaluation | CCC 2016, LIPIcs 50, 2:1–2:17 | arXiv:1601.04743 ; doi:10.4230/LIPIcs.CCC.2016.2 ; ECCC TR16-002 | gratuit | [lu] résumé ; [lu par extraits] th. 1.1, 3.1, 3.3 |
| Williams 2014 | Ryan Williams | 2014 | Faster all-pairs shortest paths via circuit complexity | STOC 2014 ; SIAM J. Comput. 2018 | arXiv:1312.6680 | gratuit | [lu par extraits] th. 2.2, lemme 2.2 |
| Coppersmith 1982 | Don Coppersmith | 1982 | Rapid Multiplication of Rectangular Matrices | SIAM J. Comput. | — | payant | [résumé seulement] via Williams 2014 |
| Beigel 1994 | Richard Beigel, Jun Tarui | 1994 | On ACC | Computational Complexity | — | payant | [résumé seulement] via Williams 2014 |
| Brent 1974 | Richard P. Brent | 1974 | The parallel evaluation of general arithmetic expressions | J. ACM | — | payant | [résumé seulement] via Williams 2016 |
| Kedlaya 2011 | Kiran S. Kedlaya, Christopher Umans | 2011 | Fast polynomial factorization and modular composition | SIAM J. Comput. 40(6) | doi:10.1137/08073408X | gratuit (dépôt MIT) | [résumé seulement], par sources secondaires |
| Bhargava 2023 | Vishwas Bhargava, Sumanta Ghosh, Mrinal Kumar, Chandra Kanta Mohapatra | 2023 | Fast, Algebraic Multivariate Multipoint Evaluation in Small Characteristic and Applications | prépublication arXiv (v3, mars 2022) | arXiv:2111.07572 | gratuit | [résumé seulement] |
| Potechin 2017 | Aaron Potechin | 2017 | A Note on Amortized Branching Program Complexity | prépublication arXiv (v1 2016, v2 février 2017) | arXiv:1611.06632 | gratuit | [lu par extraits] introduction, th. 3.1, bibliographie |
| Robere 2021 | Robert Robere, Jeroen Zuiddam | 2021 | Amortized Circuit Complexity, Formal Complexity Measures, and Catalytic Algorithms | FOCS 2021 ; ECCC TR21-035 | ECCC TR21-035 | gratuit (ECCC) | [résumé seulement] |
| Paul 1976 | Wolfgang J. Paul | 1976 | Realizing Boolean functions on disjoint sets of variables | Theoretical Computer Science 2, 383–396 | — | à vérifier | [résumé seulement] via la page de Jukna |
| Jukna 2012 | Stasys Jukna | 2012 | Boolean Function Complexity: Advances and Frontiers | Springer ; page de problèmes en ligne (problème 7.7) | — | page gratuite | [lu] page du problème 7.7 |
| Goldwasser 2015 | Shafi Goldwasser, Yael Tauman Kalai, Guy N. Rothblum | 2015 | Delegating Computation: Interactive Proofs for Muggles | J. ACM 62(4) | doi:10.1145/2699436 | payant | [de mémoire] |
| Reingold 2018 | Omer Reingold, Guy N. Rothblum, Ron D. Rothblum | 2018 | Efficient Batch Verification for UP | CCC 2018, LIPIcs 102, 22:1–22:23 | doi:10.4230/LIPIcs.CCC.2018.22 ; ECCC TR18-022 | gratuit | [résumé seulement] |
| Hrubeš 2016 | Pavel Hrubeš | 2016 | On Hardness of Multilinearization, and VNP-Completeness in Characteristics Two | ACM ToCT 9(1) ; ECCC TR15-067 | doi:10.1145/2940323 | gratuit (ECCC) | [résumé seulement] (page ECCC lue ce jour) |
| Forbes 2016 | Michael A. Forbes, Mrinal Kumar, Ramprasad Saptharishi | 2016 | Functional lower bounds for arithmetic circuits and connections to boolean circuit complexity | CCC 2016 | arXiv:1605.04207 | gratuit | [lu par extraits] au cycle 88, non relu |
| Chillara 2021 | Suryajith Chillara | 2021 | Functional lower bounds for restricted arithmetic circuits of depth four | ECCC TR21-105 | ECCC TR21-105 | gratuit | [résumé seulement] |
| Hakoniemi 2024 | Tuomas Hakoniemi, Nutan Limaye, Iddo Tzameret | 2024 | Functional Lower Bounds in Algebraic Proofs: Symmetry, Lifting, and Barriers | prépublication arXiv | arXiv:2412.20114 | gratuit | [résumé seulement], d'après le carnet |
| Bürgisser 2024 | Peter Bürgisser | 2024 | Completeness classes in algebraic complexity theory | prépublication arXiv | arXiv:2406.06217v1 | gratuit | [lu] prop. 2.2, 2.27, 3.1 et exemple, § 5.2–5.3 |
| Valiant 1979 | Leslie G. Valiant | 1979 | Completeness classes in algebra | STOC 1979 | — | payant | [de mémoire], énoncé lu dans Bürgisser 2024 |
| Valiant 1982 | Leslie G. Valiant | 1982 | Reducibility by algebraic projections | L'Enseignement mathématique | — | — | [de mémoire], cité par Bürgisser 2024 pour la clôture par coefficients |
| Raz 2013 | Ran Raz | 2013 | Tensor-rank and lower bounds for arithmetic formulas | J. ACM 60(6) | doi:10.1145/2535928 | payant (ECCC TR10-002 gratuit) | [résumé seulement] |
| Limaye 2021 | Nutan Limaye, Srikanth Srinivasan, Sébastien Tavenas | 2021 | Superpolynomial Lower Bounds Against Low-Depth Algebraic Circuits | FOCS 2021 ; ECCC TR21-081 | ECCC TR21-081 | gratuit | [résumé seulement] |
| Mahajan 2016 | Meena Mahajan, Nitin Saurabh, Sébastien Tavenas | 2016 | VNP=VP in the multilinear world | Information Processing Letters 116(2), 179–182 | — | payant (prépublication gratuite) | [résumé seulement], par notice indirecte |
| Aaronson 2009 | Scott Aaronson, Avi Wigderson | 2009 | Algebrization: A New Barrier in Complexity Theory | ACM ToCT 1(1) | doi:10.1145/1490270.1490272 | gratuit (ECCC) | [de mémoire], filtre repris du carnet |

## Recommandation

1. **I1 a-t-il une prise ? Non**, dans toutes les branches lues : tout traitement par lots connu paie le degré, les monômes, une structure ou un nombre de copies astronomique. I1 se ramène à I2 au degré Õ(n). **À lire** avant de clore : le PDF de Hrubeš (gratuit, ECCC), pour sa perte chiffrée et pour savoir si sa preuve touche la partie set-multilinéaire.
2. **Pas de cycle sur I1.** Si l'auteur veut un cycle sur cette route, le plus court serait de démontrer au niveau 3 le cadre de la section 4 (« un chemin de comptage de longueur T donne un représentant de degré ≤ T », d'où I1 ⇔ SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M) au facteur près), avec la lecture de Hrubeš en entrée.
3. **Sinon, privilégier Q4 sous sa forme test** (SML(VP) en blocs binaires est-il clos par produit de Hadamard ?) ou C-496 (Frobenius). Aucune source ne les a déjà tranchés, et elles ne dépendent pas d'un traitement par lots.

## Suite : lecture de Hrubeš 2016 (8 décembre 2026)

Téléchargement autorisé par l'auteur du carnet. Le PDF est rangé dans `bibliotheque/04-circuits-arithmetiques/` (ECCC TR15-067, 21 avril 2015 ; le texte extrait porte des numéros de page de 1 à 13, alors que la direction annonce un PDF de 10 pages, écart non vérifié). Je ne l'ai pas ouvert moi-même. J'ai lu en entier le texte extrait par Ghostscript (771 lignes). **Statut : Hrubeš 2016 `[lu]`** (version ECCC). Les formules sont abîmées par l'extraction : exposants et indices détachés, en particulier dans l'équation (4), le lemme 5, la définition (6) de DS_n et la 2-CNF du § 3.1. Je les ai reconstituées par le contexte. Je le signale ci-dessous là où la lecture en dépend.

### Ce que démontre le texte

- **Théorème 1** (p. 3) : sur tout corps, il existe une 2-CNF monotone α_n, construite en temps polynomial, telle que la famille {α̂_n} est **difficile pour VNP**.
  - La définition de cette difficulté est donnée p. 3 : pour toute famille {g_n} de VNP, on a C(g_n) = O(n^c·C(f_t(n))), avec t polynomial.
  - Elle est VNP-complète hors de la caractéristique 2.
  - Sur 𝔽₂, elle ne peut pas être VNP-complète par p-projections, sauf si ⊕P/poly ⊆ P/poly (remarque 6, p. 6).
- **Corollaire 2** : si VP ≠ VNP, il existe {f_n} ∈ VP avec {f̂_n} ∉ VP.
- **Proposition 3** : réciproquement, si VP = VNP, alors f̂ est dans VNP pour f dans VNP ou dans P/poly. La preuve (ii) code le circuit booléen de taille s en une 3-CNF à m = O(s) variables nouvelles. On obtient un polynôme f₂ de degré O(s) tel que f(u) = Σ_(v∈{0,1}^m) f₂(u, v).
- **Lemme 4** (Strassen) : les composantes homogènes de degré ≤ k se calculent en taille O(C(f)·k²).
- **Lemme 5** (p. 4), l'outil central. Soit f(x, y) **multilinéaire** en x, avec |x| = n et C(f) = s. Alors Σ_v f(v, y)x^v, sa tranche |v| = r, Σ_v f(v, y) et sa tranche |v| = r se calculent en taille O(s·n²).
  - La preuve passe par l'identité (4), lue malgré l'extraction : Σ_v f(v)x^v = f(x₁/(1+x₁), …, xₙ/(1+xₙ))·Π(1 + x_i).
  - On remplace ensuite (1 + x_i)^(−1) par sa série tronquée λ(x_i) = Σ_(j<n) (−1)^j x_i^j, puis on prend une composante homogène. Il n'y a donc pas de division.
- **Théorème 7** (p. 6–7) : le même résultat vaut pour des produits de fonctions affines de largeur 2 (|𝔽| ≥ 3) ou de largeur 3 (𝔽₂). Sur 𝔽₂, en largeur 2, C(f̂) = O(n).
- **Théorèmes 10 et 13** (p. 8–11) : clique*, clique_n, mclique_n, CS_n et DS_n sont VNP-complètes sur tout corps ; EC*_n et EC_n le sont en caractéristique 2. L'outil est la proposition 9, tirée de Valiant 2006 : toute fonction de taille s est la somme modulo 2 d'une 2-CNF monotone en O(s) variables auxiliaires.
- **Proposition 15** (p. 12) : soient f* = Σ_v f(v)x^v (les valeurs de f deviennent des coefficients) et f̂. Leurs tailles de circuit sont liées dans les deux sens par un facteur O(n²).

### Réponse 1 · La perte chiffrée, et le calcul à l'échelle du rejeu

Le texte ne chiffre aucune borne : il ne parle que de « super-polynomial ». Les tailles des lemmes 4 et 5 permettent pourtant de faire le calcul `[Inférence, sur des énoncés lus]`. Supposons que le permanent m × m exige une taille T(m).

- **Voie du corollaire 2** (esquisse, caractéristique ≠ 2, p. 4). On pose f_m = Π_i Σ_j x_ij z_j : c'est un polynôme de VP, de taille O(m²) et de degré m, en N = m² + m variables. On a f̂_m = (Π z_i)·perm_m + g, avec deg g < 2m : la composante de **plus haut degré**, 2m, de f̂_m est (Π z_i)·perm_m. Le lemme 4 avec k = 2m, puis z := 1, donne C(perm_m) = O(C(f̂_m)·m²), donc C(f̂_m) ≥ T(m)/O(m²), avec N ≈ m².
- **Voie booléenne** (§ 3.1, caractéristique ≠ 2). On a perm_m = Σ_(|v|=m) f_m(v)x^v, où f_m est une 2-CNF antimonotone en N = m² variables, avec O(m³) clauses. Le lemme 5 donne C(perm_m) = O(C(f̂_m)·N²), donc C(f̂_m) ≥ T(√N)/O(N²). Les indices de cette 2-CNF sont abîmés dans l'extraction ; je lis « deux arêtes de même colonne ou de même ligne s'excluent ».
- **Caractéristique 2** (théorème 1, via DS_n et HC_n). N = n(n+1)/2, et C(DS_n) = O(C(α̂_n)·N²). La chaîne HC → clique* → DS passe par des p-projections de taille polynomiale non chiffrée (proposition 9, lemme 11).
- **L'exposant vaut donc c = 2** : N ≈ m², auquel s'ajoute un facteur polynomial O(m²) à O(N²).

**À l'échelle du rejeu.** N = 2n entrées, et la taille tolérée est poly(M) = 2^(O(n^σ)).

- Pour que l'obstruction de Hrubeš morde, il faudrait une fonction sur N = 2n variables, de petite taille booléenne, telle que C(f̂) > poly(M). Avec la voie booléenne, cela demande T(√(2n))/O(n²) > 2^(K·n^σ) pour la constante K de la tolérance.
- Le meilleur T que l'on puisse tirer du théorème d'OpenAI est au plus de l'ordre de 2^((m²/2)^σ). En effet, perm_m a m² variables et f_n en a 2n, et le transfert de f_n au permanent par complétude ne peut qu'affaiblir l'exposant. Cela donne T(√(2n)) ≲ 2^(n^σ) = M, donc C(f̂) ≳ M/O(n²), toujours sous poly(M).
- **Conclusion : non, l'obstruction ne vaut pas à l'échelle du rejeu.** Une réduction à perte polynomiale ramène au plus la borne M de la famille dure, jamais au-dessus de la tolérance poly(M) bâtie sur ce même M.
- **Version sans carré.** On applique le lemme 5 directement à la fonction définissante Γ_n de f_n (Γ_n vaut c_x au point du motif x et 0 ailleurs), sur N = 2n variables. On obtient C(f_n) = O(C(Γ̂_n)·n²), donc C(Γ̂_n) ≥ 2^(n^σ)/O(n²), à la bonne échelle. Mais ce n'est une obstruction à I2 que si Γ_n a de petits circuits booléens. Or c'est précisément la borne booléenne pour x ↦ c_x qu'on cherche. On retrouve la circularité de la proposition C′ (v2, R4 (a)), sans élément nouveau.

### Réponse 2 · Par où passe la preuve

- **Esquisse du corollaire 2** : par la **composante homogène de plus haut degré**, 2m, de f̂. Cette composante est la « partie multilinéaire » du polynôme Π_i Σ_j x_ij z_j : on garde les monômes où chaque z_j figure une seule fois.
- **Théorème 1** : par la transformation (4), x_i ↦ x_i/(1+x_i) puis le produit par Π(1 + x_i), qui change f̂ en f* = Σ_v f(v)x^v. On prend ensuite la **tranche de poids r** de f*, c'est-à-dire une composante homogène de f*. C'est la « fonction définissante homogène » du § 6 (p. 12). Le coefficient de x^T dans f* vaut f(1_T) = Σ_(S⊆T) [x^S]f̂ : c'est la somme de Möbius du lemme B du cycle 88. Je déduis cette lecture de (3) et (4), abîmées dans l'extraction.
- **Ni partie set-multilinéaire, ni conversion partielle.** Le texte ne parle jamais de partie set-multilinéaire. Il ne dit rien d'une conversion vers un polynôme dont seule une composante de degré n, ou seules les cases d'un motif, seraient justes. `[Inférence]` Le lemme 5 **exige** que f soit multilinéaire en x : c'est son hypothèse, et c'est ce qui fait marcher (3) et (4). Il ne s'applique donc pas à un représentant non multilinéaire, même de défaut nul. Le texte n'apporte rien à I2 au-delà de ce qu'en disait la critique du cycle 88.
- **Pour Q4, une piste nouvelle** `[Inférence]`. L'esquisse du corollaire 2 est une **extraction liée** VNP-difficile : la partie multilinéaire de plus haut degré d'un polynôme de taille O(m²), prise dans les variables mêmes de la sortie, sans variable auxiliaire éliminée (le facteur Π z_i reste dans la sortie). Les z_j y jouent le rôle que les blocs jouent dans SML : un monôme qui réutilise un z_j est tué. La question test de Q4 devient : existe-t-il un gadget analogue en blocs **binaires** {Z_(i,0), Z_(i,1)}, sans autres variables ? Dans l'esquisse, les x_ij restent des variables libres. Dans Q4, toutes les variables sont dans les blocs. Ce point n'est pas réglé.

### Réponse 3 · Le degré des représentants

- **Oui, et plus fortement que mon inférence ne le disait.** Les fonctions dures de Hrubeš ont des représentants de petite taille et de **petit** degré, pas seulement de degré polynomial :
  - α_n (théorème 1) est une conjonction de 2·binom(n, 2) clauses de largeur 2, en N = n(n+1)/2 variables. Son arithmétisation Π(1 − y_ij·y_i)(1 − y_ij·y_j) a une taille O(N) et un degré ≈ 4N.
  - Pour le théorème 7(i), le représentant a un degré 3·|A| et une taille O(|A|).
  - Dans l'esquisse du corollaire 2, Π_i Σ_j x_ij z_j a un degré m ≈ √N.
- **Rien sur les degrés entre N et N·polylog N.** Le texte ne parle des représentants non multilinéaires que dans la proposition 3(ii) : le circuit booléen arithmétisé « may have an exponential degree », d'où le passage à une somme sur O(s) bits avec un polynôme de degré O(s).
- **Conséquence** `[Inférence]` : la dureté de Hrubeš ne tient pas au degré, mais à la **multilinéarité** exacte. Un représentant de degré O(N) et de taille O(N) existe pour ses fonctions dures, et f̂ reste VNP-difficile.

### Réponse 4 · Ce qui change dans les sections précédentes

- **Questions et réponses, deuxième question.** La réponse attribuait à Hrubeš le coût de la conversion « en un polynôme de petit degré ». C'est inexact. Hrubeš montre le coût de la conversion vers le représentant **multilinéaire**. Ses fonctions dures ont de petits représentants de petit degré. Le reste de la réponse tient : rien sur la composante de degré n ni sur la partie set-multilinéaire. La perte est maintenant chiffrée (réponse 1).
- **Section 2, puce Hrubeš.**
  - `[résumé seulement]` devient `[lu]`.
  - L'inférence « représentants de petite taille et de degré polynomial » est **confirmée et renforcée** : degré O(N), et même O(√N) pour l'esquisse.
  - La phrase « la frontière qui compte pour I1 et pour I2 se situe entre le degré N et le degré N·polylog » est **retirée** pour I1. La frontière est la multilinéarité, pas le degré. Pour I2, le seuil « défaut nul en degré ≤ n » du cycle 88 reste la bonne frontière.
- **Section 4, « Côté impossibilité ».**
  - La phrase « ce théorème exclut la voie par arbres d'analyse au degré ≤ N » est **fausse**. La voie par arbres d'analyse n'a besoin que d'**un** représentant de petit degré et de petite taille, multilinéaire ou non. Les fonctions dures de Hrubeš en ont un, de degré O(N) = O(n). Elles se rejouent donc au coût du degré, et elles tombent même dans la classe de C-496 (degré formel ≲ n^(1+2τ/3)), sous H1′. **Hrubeš n'est une obstruction à I1 à aucune échelle.**
  - Point 1 (l'échelle) : tranché. c = 2, et pas d'obstruction à l'échelle du rejeu, même pour la conversion multilinéaire (réponse 1).
  - Point 2 (le degré) : sans objet, voir ci-dessus.
  - Point 3 (le modèle, SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M)) : inchangé. La proposition 3(ii) le confirme sous une autre forme : la représentation générique par comptage d'un circuit de taille s a un vérificateur de degré O(s), donc un coût O(M) par requête.
- **Section 4, verdict.** « I1 se ramène à I2 au degré Õ(n), qui est le problème de Hrubeš pris à une autre échelle » devient : I1 se ramène à l'existence, pour tout circuit booléen de taille M sur 2n bits, d'un représentant **quelconque** de degré Õ(n) et de taille poly(M). Ce problème **n'est pas** celui de Hrubeš, qui porte sur le seul représentant multilinéaire. Aucune source lue ne le traite.
- **Non trouvé** : la perte quantitative de Hrubeš et le chemin de sa preuve sont désormais connus (réponses 1 et 2).
- **PDF à demander** : la ligne Hrubeš est soldée.
- **Bibliographie.** Hrubeš 2016 passe en `[lu]`. Quatre travaux cités par Hrubeš sont versés au CSV d'attente : Valiant 2006 (*Accidental algorithms*, source de la proposition 9), Juma 2009 (lemme 5, partie « moreover »), Hrubeš 2011 (avec Yehudayoff, élimination des divisions sur les corps finis) et Briquel 2009 (avec Koiran, dichotomie). Bürgisser 2000, Bürgisser 1997, Shpilka 2010, Strassen 1973, Valiant 1979 et Valiant 1983 ont déjà leur ligne.

### Recommandation révisée

1. **I1 : toujours non**, et Hrubeš n'y fait pas obstacle : ses fonctions dures ont des représentants de taille et de degré O(N), donc se rejouent au coût du degré. La vraie question, « tout circuit de taille M a-t-il un représentant de degré Õ(n) et de taille poly(M) ? », n'est traitée nulle part. Elle équivaut, sous forme de comptage, à SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M).
2. **I2 : Hrubeš ne mord pas à l'échelle du rejeu** (c = 2, perte O(N²), borne ≲ M ≤ poly(M)). Sa version sans carré, appliquée à la fonction définissante de f_n, redonne la circularité connue de C′. Pas de cycle sur I1 ni sur I2.
3. **Suite** : C-496 (Frobenius, lecture des valeurs) gagne en intérêt, car sa classe contiendrait des fonctions dont le représentant multilinéaire est VNP-difficile `[Inférence]` : elle va donc réellement au-delà de la lecture au motif. Pour Q4, tester d'abord, sur papier, un analogue en blocs binaires de l'extraction liée de l'esquisse du corollaire 2.
