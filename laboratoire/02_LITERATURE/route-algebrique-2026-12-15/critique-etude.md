# Critique de l'étude de faisabilité « géométrie arithmétique des tenseurs et passage au booléen » (version 1)

Statut — Rapport du contradicteur, 15 décembre 2026. Contexte neuf, distinct de la direction, du lecteur et de C. J'ai lu l'étude, les trois rapports dont elle est la synthèse, les scripts de la direction et de C, et les trois fiches de contexte : celle du rang de coupure en entier, celles du 6 et du 11 décembre en partie. Aucune source externe n'a été ouverte. Les citations du lecteur sont reprises telles quelles, sans relecture du TeX. Rien n'est inscrit au registre ni dans `memoire/`.  
Marques : `[Démontré]` (argument complet ici), `[Calculé]` (script de `contradicteur/`), `[Inférence]`, `[De mémoire]` (résultat publié cité sans relecture).  
Scripts : `contradicteur/c1_idempotents_et_mahler.py` (14 137 contrôles), `c2_disj_erreur_en_norme.py` (21), `c3_decomposition_2adique_sans_degre.py` (18), soit 14 176 contrôles, 0 échec. Ils tournent avec `python3 -I` et la bibliothèque standard.

## Questions et réponses

**La recommandation de ne pas importer la famille 382 tient-elle ?** Oui, mais pas pour la raison donnée. Le partage « côté cible, côté calcul » est inexact pour M2 : l'homogénéisation de Strassen rend le côté calcul indépendant du degré du circuit. La vraie raison est un dilemme. Une lecture qui ne dépend que des valeurs se ramène à la table de f, dont le prix est borné pour toute fonction. Une lecture qui dépend de l'expression subit des perturbations de l'idéal du cube qui ne sont ni petites ni divisibles par 2^q. J'ai construit une décomposition 2-adique sans borne de degré, exactement de la forme tolérée par 382 : elle tombe dans la première branche.

**Le test fini de la piste 1 tranche-t-il quelque chose ?** Non, c'est l'objection bloquante. À trois variables, toute fonction est la projection booléenne d'un multiplexeur de taille constante : le critère d'arrêt est vide. Surtout, avec des poids rationnels de taille polynomiale, la relaxation sur ℚ semble coïncider avec une classe de comptage connue, LWPP/poly (`[Inférence]`). La question posée au test est donc déjà réglée. Ce qui reste, NP ⊄ LWPP/poly, est une séparation de classes de comptage plus forte que P ≠ NP.

**Que faut-il garder de l'étude ?** La borne de l'étoile, EQ comme témoin direct, O1 et le lemme des idempotents (dans sa portée exacte, coefficient par coefficient), et l'épreuve du permanent, complétée pour la caractéristique 2. J'ajoute deux constats. Une réduction de degré bon marché sur le cube mettrait P/poly dans NC²/poly (`[Inférence]`, appuyée sur Valiant–Skyum–Berkowitz–Rackoff). Et toute lecture 2-adique qui efface l'idéal du cube se ramène à la table de f (`[Calculé]` sur des exemples, `[Démontré]` en général).

## En mots simples

L'étude dit : la nouvelle coque d'OpenAI tolère un quai de travers, mais notre problème est la cargaison. C'est presque juste. En réalité, la cargaison se charge très bien, à n'importe quel tirant d'eau, tant qu'on accepte de la peser avec la balance d'un fabricant particulier, le circuit. Dès qu'on exige une balance qui ne dépend que de ce qui est livré, la fonction, la cargaison devient si légère que toutes les cargaisons pèsent pareil. La coque n'y change rien dans les deux cas. Quant au test proposé pour la piste 1, il pèse des barques de trois planches : à cette taille, tout flotte.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py -k 10`) et par les mots (`rg`), le 15 décembre :
- « Une réduction de degré bon marché pour les circuits booléens entraînerait-elle P/poly inclus dans NC ? » a rendu le blocage du 8 décembre « grouper les requêtes du rejeu », la borne d'étirement, le cadrage C-496, le blocage du 6 décembre, la fiche méta sur les bornes algébriques et la magnification. J'ai lu en entier la section « Questions et réponses » et le cadre du 8 décembre. Celui-ci ramène l'ingrédient I1 à l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M) et note qu'« aucune source lue ne la traite ». **Aucune fiche ne relève la conséquence P/poly ⊆ NC²/poly** (objection C3).
- « Quelle classe de comptage capture des sommes pondérées de témoins égales à une fonction booléenne, SPP, LWPP, WPP ? » n'a rendu que des veilles OpenAI sans rapport. `rg LWPP` et `rg SPP` sur `fiches/` ne rendent rien. Le carnet ne situe pas la relaxation produit (objection B1).
- « Rigidité de matrices et réduction de profondeur de Valiant : rang faible plus erreur creuse » a rendu la fiche du rang de coupure, le principe du rang faible (PCR et Sherali–Adams) et la fiche méta. `rg rigidit` donne six fiches, dont les veilles 348, 357 et 377, que je n'ai pas lues. « Valiant 1977 » n'apparaît que dans le blocage n^{2/3}..n/√log n, sans lien avec cette route (objection C3).

Les faits de M3 cités de mémoire par l'étude (cycle hamiltonien en toute caractéristique, permanent hors de la caractéristique 2) sont confirmés par la fiche de la famille 379, item 3.

## Objections

### Bloquante

**B1 · Le test fini de la piste 1 n'est pas discriminant, et sa question est déjà réglée par une identification de classe.** (étude §5 piste 1 et §7 point 3 ; C, T8.5)

1. **Le critère d'arrêt est vide `[Démontré]`.** Il demande d'arrêter si « la relaxation sur ℚ atteint toutes les fonctions de trois bits depuis un U de taille O(1) ». Or un multiplexeur MUX₃ a 8 jambes de données et 3 sélecteurs, soit une taille constante. Toute fonction de trois bits en est une projection **booléenne** : on met les sélecteurs sur x₁, x₂, x₃ et les données sur les constantes f(v). Le critère est donc rempli sans aucune relaxation. Avec la contrainte m ≤ 6, le résultat ne porte plus que sur des constantes. Les écarts entre 𝔽₃, 𝔽₅ et ℚ y viennent de comptes d'au plus 2⁶ témoins réduits modulo p. Ils ne disent rien du phénomène visé : l'isolement de Valiant–Vazirani demande Θ(n) contraintes de hachage et un nombre polynomial de témoins. Le test ne peut pas trancher l'asymptotique pour laquelle il est proposé.
2. **La relaxation sur ℚ semble être LWPP/poly `[Inférence ; définitions de Fenner, Fortnow et Kurtz 1994 de mémoire]`.** On fixe des poids rationnels de taille binaire polynomiale. On écrit T_f(x) = Σ_{y∈{0,1}^m} U(y)·Π_j M_j[x_{i(j)}, y_j], où **toutes** les jambes de U sont sommées. Les jambes libres sont le cas d'une matrice dont les deux lignes sont égales.
   - **Inclusion dans LWPP/poly.** Soit D le produit des dénominateurs, qui ne dépend que de n. Alors D·T_f(x) = Σ_y U(y)·w(x, y), où w est un entier calculable en temps polynomial. C'est une fonction GapP, avec un conseil polynomial. Donc f vérifie D_n·f = g ∈ GapP/poly : c'est la définition de LWPP, avec un conseil.
   - **Inclusion inverse.** Les poids (1, −1) sur une jambe de sortie redonnent g = #acceptants − #rejetants (le script s3 de C en montre un cas). Une jambe muette contractée avec (1/D, 0) divise par D. U est P/poly-complète par projections (Skyum et Valiant 1985, `[De mémoire]`).

   Ce que cela change :
   - L'étude dit « elle contient SPP/poly » et demande « qu'atteint-elle avec des poids rationnels quelconques ? ». La réponse est LWPP/poly, qui contient SPP/poly. La relaxation contient aussi l'isomorphisme de graphes, qui est dans SPP (Arvind et Kurur 2006, `[De mémoire]`).
   - La non-trivialité sur ℚ est acquise par comptage : un conseil polynomial ne donne que 2^{poly(n)} fonctions par longueur. Aucun test n'est nécessaire.
   - Une borne pour SAT dans la relaxation équivaut à NP ⊄ LWPP/poly. C'est plus fort que NP ⊄ SPP/poly, et encore plus fort que P ≠ NP.
3. **La taille de la relaxation n'est pas définie `[Inférence]`.** Ni l'étude ni C ne disent si la taille binaire des poids compte. Sans borne, l'inclusion dans GapP tombe, et le comptage aussi. Il faut fixer cette définition avant toute expérience.
4. **Conséquence.** Le point 3 de la recommandation (test fini, outil d'algèbre à choisir avec l'auteur, cycle conditionnel) est à retirer. La piste 1 doit être reclassée comme « reformulation d'une séparation de classes de comptage (NP contre LWPP) ». Une vérification bibliographique ciblée de l'identification ci-dessus la remplacerait utilement : définitions de LWPP, oracles, faiblesse pour PP.

### À corriger

**C1 · « La famille 382 agit côté cible, le blocage est côté calcul » : conclusion juste, raison inexacte.** (Q&R 1, §2, §7 point 1)
- `[Texte de la fiche du 6 décembre, constat du cycle 81]` L'homogénéisation de Strassen extrait la composante de degré d de **tout** circuit, au coût O(s·d²). Ici, d est le degré de la cible, pas celui du circuit. La décomposition de M2 s'applique donc à tout circuit C juste sur le cube, quel que soit son degré : A(C_d) = Σ_U T_U avec rang ≤ C(s + 1)(d + 1)². Le côté calcul ne bute pas sur le degré.
- `[Démontré]` Ce qui bute, c'est l'objet lu. A(C_d) diffère de A(f̂_d) par A((C − f̂)_d), avec C − f̂ ∈ I. Or A(I) contient tout : pour un monôme m d'une case et une variable x de m, (x² − x)·(m/x) = x·m − m a pour partie set-multilinéaire −e_m. La perturbation due à l'idéal est arbitraire. Elle n'est ni petite en norme ni divisible par 2^q, les deux seules erreurs que 382 tolère.
- Le degré ne réapparaît que si l'on lit un objet fonctionnel, comme les sommes de support du cycle 94 ou la partie {0,1} de Mahler (C4). Il faut alors sommer sur tous les degrés jusqu'à deg C.
- **Formulation corrigée : un dilemme.** Une lecture fonctionnelle se ramène à T_f (O1, O4, et C4 ci-dessous), donc à la borne de l'étoile. Une lecture non fonctionnelle subit des perturbations de l'idéal hors de la forme G + L. La recommandation 1 en sort renforcée, mais le texte de la Q&R 1, du §2 et de « En mots simples » (« ce découpage n'existe que si le degré du calcul reste borné ») est à réécrire. Il contredit le constat déjà acquis au carnet, selon lequel le degré du circuit est sans effet pour l'homogénéisation.

**C2 · L'hypothèse principale du théorème plan est omise.** (§1)  
`[Texte, lecteur §2]` Le théorème plan (ATG l. 253–255) et le minorant de rang (l. 459–465) exigent que **Y soit un produit d'indices partagés**. L'étude (§1, deuxième puce) l'omet. C'est pourtant l'argument le plus direct contre toute importation côté cible. `[Démontré]` Si la table de valeurs d'une fonction booléenne est un produit de contraintes d'égalité, la fonction est une conjonction d'égalités, donc triviale. Pour une cible booléenne difficile, 382 ne s'applique qu'à travers une restriction Y ≤ T_f. On retombe alors sur la borne de l'étoile. À ajouter au §1 et au §2.

**C3 · « Valiant–Skyum–Berkowitz–Rackoff est la seule porte », « les deux ingrédients ne sont qu'un seul manque », « le cycle 94 la tenait jusqu'à n^{1+ε} ».** (§2, §6)
- **Confusion de deux preuves.** Le cycle 94 porte sur la branche d'étirement et de rejeu d'une autre preuve d'OpenAI de VP ≠ VNP (§§ 3–9, fiche du 11 décembre). Ce n'est pas une décomposition en termes de faible prix. Son ingrédient, « grouper les requêtes », est d'une autre nature que la décomposition de M2. Fusionner les deux manques n'est pas justifié, et le cycle 94 ne « tenait » aucune décomposition de prix.
- **Ce n'est pas la seule porte `[De mémoire]`.** La réduction de profondeur de Valiant (1977) est une décomposition côté calcul **sans degré**, purement combinatoire, des circuits booléens de taille linéaire et de profondeur logarithmique. En retirant o(n) fils, chaque sortie dépend de ces fils et de n^ε entrées. Pour les applications linéaires, c'est « rang faible plus creux » : c'est la rigidité. Cette porte est bornée à un modèle restreint et a ses propres barrières (Alman et Williams 2017, `[De mémoire]`). Elle n'aide pas ici `[Inférence]` : le minorant à deux erreurs exige une cible d'égalité, qui est creuse, et une erreur creuse n'y est pas petite en norme. L'affirmation « seule porte » reste fausse et doit être retirée.
- **Ce qui manque n'est pas seulement inconnu `[Inférence ; Valiant–Skyum–Berkowitz–Rackoff 1983 de mémoire]`.** Supposons que tout circuit booléen de taille s ait un représentant sur 𝔽₂ de degré poly(n) et de taille poly(s). C'est la « réduction de degré bon marché sur le cube ». C'est aussi I1 du 8 décembre, au degré Õ(n). La réduction de profondeur pour les polynômes de degré d donne alors un circuit sur 𝔽₂ de profondeur O(log s · log d), qui est un circuit booléen. D'où P/poly ⊆ NC²/poly. Sur ℚ à constantes entières, les valeurs restent de taille polynomiale, d'où P/poly ⊆ NC/poly. L'ingrédient manquant entraîne donc un effondrement que l'on croit faux. C'est une raison de plus de garder la route en veille, et un constat à inscrire dans la fiche.

**C4 · Le lemme des idempotents vaut coefficient par coefficient, pas point par point. O1 est juste, mais sa portée est à préciser.** (Q&R 2, §3.1)
- **Preuves `[Démontré]`.** Le lemme est juste : les idempotents de (ℤ/2^q)[y] sont 0 et 1, par réduction à 𝔽₂[y], qui est intègre, puis relèvement unique modulo un nilidéal. O1 est juste pour tout morphisme unitaire vers un anneau commutatif quelconque, pas seulement vers une K-algèbre : les e_x restent des idempotents orthogonaux de somme 1.
- **Contre-exemple à la formulation de la Q&R 2 `[Calculé, c1]`.** L'étude écrit : « une substitution qui rend x² − x divisible par 2^q est constante modulo 2^q ». C'est faux si la divisibilité est ponctuelle. φ(y) = y^{2^q} vérifie φ² − φ ≡ 0 mod 2^{q+1} en tout entier y : c'est le relèvement de Teichmüller, contrôlé pour q ≤ 6. Pourtant φ(0) = 0 et φ(1) = 1. Il faut écrire « coefficient par coefficient ».
- **Reformulation 2-adique qui échappe à O1, ni exacte ni morphisme `[Démontré, Calculé c1 et c3]`.**
  - On passe dans la base de Mahler, celle des binomiaux C(x, k). C'est une application locale entière unimodulaire par variable, linéaire mais pas multiplicative.
  - Pour P entier de degré quelconque, le coefficient d_β est divisible par Π β_i!. Sa partie β ∈ {0,1}ⁿ est exactement le représentant multilinéaire. Et P ∈ I équivaut à : d_β = 0 pour tout β ∈ {0,1}ⁿ.
  - Pour un circuit C juste sur le cube, P(y) = C(y^{2^k}) vérifie P(y) ≡ f(y mod 2) mod 2^{k+1} **en tout y entier**. Or les coefficients de Mahler sont des combinaisons entières des valeurs. Donc, entrée par entrée, Mahler(P) = Loc(T_f) + G, avec G ∈ 2^{k+1}ℤ. Loc envoie e₀ sur (1, −1, 2, −4, …) et e₁ sur (0, 1, −2, 4, …). Les écarts observés ont même une valuation ≥ 4 pour k = 2.
  - C'est une décomposition « côté calcul » d'un circuit booléen de degré quelconque, avec une erreur exactement du type G de 382. Elle répond par l'affirmative au premier point de la mission. Mais l'objet obtenu est une image locale de T_f : prix borné par la borne de l'étoile, information nulle sur la taille. **Aucune chance**, et c'est la preuve concrète de la première branche du dilemme de C1.
- **Autre échappatoire non couverte.** Des substitutions par des projecteurs qui ne commutent pas échappent à O1. Mais leur valeur dépend du circuit, pas de f `[Inférence]`.

**C5 · DISJ : « rang robuste maximal » est faux pour l'erreur en norme. La réfutation survit.** (§4, T-b)  
`[Calculé, c2]` M_n = ⊗[[1,1],[1,0]] a pour valeurs singulières φ^{2k−n}, de multiplicité C(n, k), contrôlées par tr M² = 3ⁿ et tr M⁴ = 7ⁿ. L'inverse unimodulaire a une norme d'opérateur φⁿ ≈ 2^{0,694 n}. Il préserve la divisibilité 2-adique et les dénominateurs, mais pas une erreur L petite en norme. Par Eckart–Young, une erreur relative de 0,1 suffit pour un rang 7 713 au lieu de 65 536 à n = 16, et log₂ R / n tend vers H(1/(1 + φ⁴)) ≈ 0,55. Le rang robuste de DISJ est donc 2^{≈0,55 n}, pas 2ⁿ. Il reste exponentiel pour une fonction facile, et la réfutation de T-b tient. EQ, qui est elle-même un indice partagé, la porte sans réserve, avec la robustesse complète de 382. Corriger « reste maximal » en « reste maximal pour l'erreur 2-adique et les dénominateurs, 2^{Ω(n)} avec l'erreur en norme ».  
Par ailleurs, « la mesure se trompe dans les deux sens » (IP contre DISJ) est faux. IP et DISJ sont toutes deux faciles. La mesure ne se trompe que dans un sens : elle surestime DISJ et EQ. La valeur basse d'IP est cohérente.

**C6 · L'épreuve « permanent contre cycle hamiltonien » est juste dans ses faits, mais elle n'est pas universelle.** (§4 T-e, §7 point 2)
- **Faits `[De mémoire, cohérents avec le carnet]`.** Les faits sont justes :
  - per(A) > 0 sur une matrice 0/1 équivaut à l'existence d'un couplage parfait biparti, polynomial (Hopcroft et Karp 1973) ;
  - per mod 2^k se calcule en temps n^{O(k)} (Valiant 1979) ;
  - le cycle hamiltonien est NP-complet ;
  - M3 couvre bien le permanent hors de la caractéristique 2 (fiche 379, item 3).
- **Portée.** L'épreuve ne réfute que les transferts qui passent par le polynôme formel et par un prédicat [P > 0], [P ≠ 0] ou P mod 2^k. Elle ne dit rien des transformations dont l'objet est la table de décision (T-b, T8b, T9). Le tableau du §4 le montre d'ailleurs, avec ses tirets.
- **Elle est muette en caractéristique 2.** Le permanent y est formellement facile (c'est le déterminant), donc il n'y a aucune difficulté à transférer.
- **Complément `[Texte de la fiche du 6 décembre, Hrubeš 2016, résumé]`.** Une 2-CNF monotone a un représentant multilinéaire hors de VP si VP ≠ VNP, sur tout corps, caractéristique 2 comprise, alors que sa décision est dans AC⁰. Cette épreuve couvre toutes les caractéristiques. Il faut l'adjoindre à la première avant d'en faire un « acquis durable » à appliquer à toute proposition.
- **Corollaire utile `[Démontré]`.** per ≡ det mod 2, coefficient par coefficient. Aucune borne pour le permanent robuste à une erreur 2-adique (b = 0, q ≥ 1) ne peut donc exister, sinon elle vaudrait pour le déterminant.

**C7 · Piste 3 : « directement » contredit « hypothèse à établir », et la partie 2-adique est déjà dans M2.** (§5 piste 3)
- `[Démontré]` Prenons un circuit à constantes entières qui calcule le tableau de la cible à une erreur G ∈ 2^qℤ près (b = 0, L = 0). Réduit modulo 2, c'est un circuit de même taille sur 𝔽₂ qui calcule exactement la cible. Or M2 vaut sur tout corps, 𝔽₂ compris.
- Le seul apport possible de 382 porte donc sur des constantes à dénominateurs dyadiques (b > 0) et sur une erreur en norme L. Il ne s'applique pas au permanent (C6).
- Remplacer « Le théorème plan donne directement » par « pourrait donner, si l'on combine la décomposition de M2 avec ⪯_M, ce que le texte ne fait pas ».

**C8 · Le mécanisme de T8b est mal résumé.** (§5 piste 1, « Mécanisme exact »)
- `[Démontré]` T_f(x) = Π_j c_j(x_{i(j)})·Û(t_j(x_{i(j)})), avec c_j = a_j(0, ·) + a_j(1, ·). Il y a un facteur produit de fonctions d'un bit, que l'étude omet.
- Quand c_j s'annule, par exemple pour les poids (1, −1), il ne s'agit plus d'une évaluation de Û mais d'un coefficient de type Fourier, signé. C'est précisément la source de la puissance GapP.
- L'examen d'algébrisation proposé (Aaronson et Wigderson 2008) doit donc couvrir ces sommes signées, et pas seulement les évaluations de l'extension multilinéaire.

### Mineures

**M1 · O2 appliqué au prix 𝒫.**
- Juste, mais de façon triviale. Si l'état est la table de valeurs de tous les fils, une porte placée au même site est une application locale de coût nul (c = 1). C'est cohérent avec la borne de l'étoile `[Démontré]`.
- 𝒫 est **sous-additif** sous produit tensoriel (ATG l. 5631–5633), et non « multiplicatif » comme l'écrit le §2.
- O2 ne vise que la propagation porte par porte. Il n'exclut pas les décompositions globales, qu'il s'agisse de celle de Valiant–Skyum–Berkowitz–Rackoff ou de celle de Valiant 1977.

**M2 · Mécanismes d'abc et d'ERH (§3, point 6 de la mission).** Je n'ai trouvé aucune transformation dont le mécanisme corresponde.
- **abc.** Le seul endroit de la route où l'on paie un terme en log m en sommant m termes est la pénalité de somme de M2, δ(S) log L avec L = 2^d (lecteur, M2 `cuts.tex` l. 144–148). Le procédé d'abc, qui enregistre la position en un seul site, demande que les termes ne diffèrent qu'en une position. Les termes de Valiant–Skyum–Berkowitz–Rackoff diffèrent par leur coupure, sur tout le plan `[Inférence]`. Même s'il s'appliquait, il améliorerait l'exposant de M2, sans rien faire contre l'idéal du cube.
- **ERH.** La transposition fidèle de la « hausse de rang au lieu de la non-annulation » est l'isolement de Valiant–Vazirani, qui fait passer le rang de l'espace des témoins de 0 à 1 après hachage. C'est connu, et cela redonne NP ⊆ ⊕P/poly, c'est-à-dire la trivialité de T8b en caractéristique p `[Inférence]`. L'étude conclut juste, mais sans cet argument.

**M3 · Piste 1, « par O2 et par EQ, Φ n'est pas un rang, et donc pas 𝒫 ».** C'est EQ et la borne de l'étoile appliquée à T_U qui portent l'argument : une famille P-complète contient des égalités, donc 𝒫(T_U) croît linéairement en m. O2 ne s'applique pas ici, puisqu'il n'y a pas de propagation porte par porte.

**M4 · Bibliographie.** `verifier_bibliographie.py` signale pour l'étude une citation sans ligne : Skyum et Valiant 1985. Le contrôle ne voit pas les citations en prose sans « Nom année ». Sur cette critique, le même contrôle signale quatre citations sans ligne : Skyum et Valiant 1985, Arvind et Kurur 2006, Mahler 1958 et Eckart et Young 1936. Fenner, Fortnow et Kurtz 1994, Valiant 1977 et Alman et Williams 2017 ont déjà leur ligne. Les quatre manquantes sont à verser par la direction, puisque je n'écris rien dans `memoire/`.

## Réponse point par point aux affirmations qui servent la recommandation

| Affirmation | Verdict | Objection |
|---|---|---|
| 382 agit côté cible, le blocage est côté calcul | conclusion juste, raison à corriger (dilemme fonctionnel ou représentant) | C1, C4 |
| Y quelconque dans le théorème plan | à corriger : Y doit être un produit d'indices partagés | C2 |
| Lemme des idempotents | juste coefficient par coefficient ; faux point par point | C4 |
| O1 de C | juste, pour tout anneau commutatif ; n'exclut ni les applications linéaires (Mahler), ni les congruences ponctuelles, ni les substitutions non commutatives | C4 |
| Borne de l'étoile, y compris sous ⪯_M (applications 0/1 entières) | juste | — |
| DISJ de rang robuste maximal | juste pour l'erreur 2-adique et les dénominateurs ; fausse avec l'erreur en norme (2^{0,55 n}) ; réfutation maintenue | C5 |
| IP : « la mesure se trompe dans les deux sens » | fausse (un seul sens) | C5 |
| EQ maximal pour tout le spectre | juste ; meilleur témoin, car c'est un indice partagé | C5 |
| O2 s'applique à 𝒫 | juste (c = 1) ; « multiplicatif » à corriger | M1 |
| Valiant–Skyum–Berkowitz–Rackoff est la seule porte | fausse (rejeu ; Valiant 1977) | C3 |
| Les deux ingrédients du cycle 94 ne sont qu'un seul manque, que le cycle 94 tenait | fausse (deux preuves différentes) | C3 |
| Réduction de degré bon marché : « inconnue » | incomplète : elle entraînerait P/poly ⊆ NC²/poly | C3 |
| Épreuve permanent contre cycle hamiltonien | faits justes ; universalité fausse ; à compléter par Hrubeš | C6 |
| Mécanisme de T8b | juste à deux omissions près | C8 |
| T8b triviale en caractéristique p (⊕P/poly ⊇ NP) | juste `[De mémoire]` | — |
| T8b contient SPP/poly en caractéristique 0 | juste mais incomplet : LWPP/poly `[Inférence]` | B1 |
| Test fini à trois variables, discriminant | faux | B1 |
| Piste 2, ne pas poursuivre | juste | — |
| Piste 3, « directement » | à corriger (déjà dans M2 sur 𝔽₂ pour b = 0) | C7 |

**Confrontation des pistes à des problèmes dont la représentation algébrique est difficile et la décision facile** (point 7 de la mission) :
- **Piste 1.** Le couplage parfait et les 2-CNF monotones passent, par construction. La relaxation contient P/poly et ne peut donc pas déclarer difficile une fonction facile. Son risque est l'inverse : elle est trop puissante (LWPP/poly).
- **Piste 2.** Aucun lemme n'étant énoncé, l'épreuve ne peut pas encore s'appliquer. À la première version, il faudra la soumettre à la parité (rang 1 sur 𝔽₂, dense sur ℤ), à MAJ (degré probabiliste Ω(√n) sur 𝔽₃) et à la 2-CNF de Hrubeš.
- **Piste 3.** Elle échoue sur le permanent dès q ≥ 1 (C6). Elle n'est donc valable que pour des cibles difficiles sur 𝔽₂, comme les grilles de M2 ou le cycle hamiltonien.
- **T-a, T-b, T-c, T-d.** L'étude les confronte déjà. Mes contrôles confirment ses verdicts.

## Verdict

**Tient avec corrections.** La correction de B1 est obligatoire.
1. Ne pas ouvrir de cycle d'importation de la famille 382 : **tient**, avec la raison réécrite (C1, C2). Le dilemme fonctionnel ou représentant est plus fort que le partage entre cible et calcul.
2. Les trois acquis tiennent, avec des corrections :
   - le lemme des idempotents, en précisant « coefficient par coefficient » (C4) ;
   - la borne de l'étoile, telle quelle ;
   - l'épreuve du permanent, complétée par Hrubeš pour la caractéristique 2 (C6).
   
   J'en ajoute deux : la conséquence P/poly ⊆ NC²/poly (C3) et la décomposition de Mahler, qui se ramène à T_f (C4).
3. Le test fini de la piste 1 et la demande d'outil d'algèbre sont **à revoir** et à retirer (B1). À la place, relire Fenner, Fortnow et Kurtz 1994 pour confirmer ou réfuter l'identification à LWPP/poly, et fixer la mesure de taille.
4. Signaler la piste 3 : **tient**, en réduisant sa portée aux dénominateurs et à l'erreur en norme (C7).

## Travaux cités dans cette critique (à verser dans la bibliographie par la direction)

| Clé | Référence | Statut |
|---|---|---|
| Fenner, Fortnow et Kurtz 1994 | S. Fenner, L. Fortnow, S. Kurtz, « Gap-definable counting classes », J. Comput. System Sci. 48 | de mémoire, non relu |
| Arvind et Kurur 2006 | V. Arvind, P. Kurur, « Graph isomorphism is in SPP », Inform. and Comput. 204 | de mémoire |
| Valiant 1977 | L. G. Valiant, « Graph-theoretic arguments in low-level complexity », MFCS 1977 | de mémoire |
| Valiant, Skyum, Berkowitz et Rackoff 1983 | « Fast parallel computation of polynomials using few processors », SIAM J. Comput. 12 | de mémoire (déjà cité par le lecteur) |
| Alman et Williams 2017 | J. Alman, R. Williams, « Probabilistic rank and matrix rigidity », STOC 2017 | de mémoire |
| Mahler 1958 | K. Mahler, « An interpolation series for continuous functions of a p-adic variable », J. Reine Angew. Math. 199 | de mémoire |
| Eckart et Young 1936 | C. Eckart, G. Young, « The approximation of one matrix by another of lower rank », Psychometrika 1 | de mémoire |
| Hrubeš 2016, Hopcroft et Karp 1973, Valiant 1979, Valiant et Vazirani 1986, Skyum et Valiant 1985, Aaronson et Wigderson 2008 | déjà cités par l'étude ou le carnet | — |

Coût : environ 170 000 tokens (estimation de l'agent, non mesurée), et 14 176 contrôles en 1,7 s pour les trois scripts.
