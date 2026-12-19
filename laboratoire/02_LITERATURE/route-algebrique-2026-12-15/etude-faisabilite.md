# Étude de faisabilité · La géométrie arithmétique des tenseurs (OpenAI 382) peut-elle débloquer le passage de l'algébrique au booléen ?

Statut — Premier jalon demandé par l'auteur du carnet le 15 décembre 2026, avant toute ouverture de cycle. Route « Importer une séparation algébrique », en veille depuis la clôture du cycle 94. Version 1, soumise au contradicteur. Rien n'est inscrit au registre.  
Intervenants (agents Claude Opus, contextes séparés) :
- **la direction** a rédigé l'analyse et les tests ; son [analyse](direction-analyse.md) a été figée avant la lecture des deux autres rapports ;
- **le lecteur** a relu les manuscrits sur les sources TeX, sans ouvrir de PDF : [lecture des manuscrits 382 à 384](lecture-manuscrits-382-384.md) ;
- **l'explorateur C** est parti du blocage seul, sans carnet ni littérature, et son rapport est resté scellé jusqu'à la confrontation : [rapport de C](C-scelle.md).

Marques : `[Texte]` (ce que dit le manuscrit, avec ses lignes), `[Démontré]`, `[Calculé]`, `[Inférence]`, `[De mémoire]`.

## Questions et réponses

**La géométrie arithmétique des tenseurs apporte-t-elle un ingrédient qui manquait au cycle 94 ?** Non. Elle rend le prix d'un tenseur stable sous deux erreurs simultanées, une erreur petite en norme et une erreur divisible par 2^q. Elle agit donc sur l'objet que le calcul doit produire. Notre blocage est ailleurs : montrer qu'un petit calcul booléen produit des morceaux de faible prix. Chez OpenAI, cette étape passe par une décomposition qui exige une borne de degré.

**Peut-on changer l'ambiguïté du cube (x² − x) en une erreur de congruence ou d'approximation que cette géométrie tolère ?** Non. Une substitution qui rend x² − x divisible par 2^q est constante modulo 2^q. Plus généralement, tout morphisme exact de l'algèbre des fonctions du cube revient à restreindre la fonction à un sous-ensemble de points. L'idéal du cube n'est pas une « place » au sens arithmétique.

**Reste-t-il une transformation qui vaille un test ?** Une seule, et elle ne vient pas de la famille 382 : la relaxation « produit » des projections booléennes, proposée par C. Elle est triviale en caractéristique p et non réfutée en caractéristique 0. Un test fini à trois variables tranche si elle est déjà trop grossière. Je recommande ce test, et aucun cycle d'importation de la famille 382.

## En mots simples

Le navire d'OpenAI a reçu une nouvelle coque, plus tolérante. Il peut désormais accoster même si le quai est un peu de travers (une erreur de mesure) ou décalé d'un nombre pair de pas (une erreur de congruence). Notre problème n'a jamais été le quai : c'est la cargaison. Pour qu'un petit calcul booléen se charge en peu de caisses légères, il faut pouvoir le découper, et ce découpage n'existe que si le degré du calcul reste borné. Sur l'île des bits, le degré n'est jamais borné. La nouvelle coque ne change rien à cela.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py -k 10`, index du 13 décembre à 17 h 28, antérieur aux fiches modifiées depuis : je le signale) :
- « Quelle propriété de complexité d'un tenseur associé à un problème booléen survit à la spécialisation aux entrées 0 et 1 ? » : blocage de la partie multilinéaire, famille 379, fiche méta sur les bornes algébriques (Garlík et coauteurs 2026), fiche du cycle 96 ;
- « Comment transporter une borne sur un polynôme formel à une décision booléenne malgré les annulations et les changements de représentation ? » : fiche 12, famille 379, blocage du 6 décembre « lire une séparation algébrique sur les bits », borne d'étirement du cycle 94 ;
- « Que permet la géométrie arithmétique des tenseurs avec une erreur de congruence et un dénominateur ? » : fiches 382, 384, rang de coupure, famille 379 ;
- « Rang tensoriel ou rang de coupure de la table d'une fonction booléenne sur F2 et taille de circuit » : fiche méta, pequalnp coupures et parités, fiche 03 (preuves naturelles), fiche 16 (coupures affines).

Lues en entier : la famille 379, les fiches 382, 383, 384, la méthode du rang de coupure, l'objet manquant du 11 décembre, la borne d'étirement (cycle 94), les fiches des cycles 69 et 96, et le blocage du 6 décembre. J'ai lu en partie la fiche méta sur les bornes algébriques.

Ce que le carnet savait :
- l'obstacle est l'idéal I = (xᵢ² − xᵢ), qui modifie toute composante de degré ≤ n (constat 1 du 6 décembre) ;
- multilinéariser peut être VNP-difficile (Hrubeš 2016) ;
- les deux ingrédients qui manquent au cycle 94 : un traitement par lots indépendant du degré et une réduction de degré bon marché sur le cube ;
- garder « il existe » impose une addition idempotente, et alors rien ne s'amplifie (objet manquant) ;
- le rang de coupure à deux erreurs ne certifie pas une valeur non nulle après sommation (cycle 69).

## 1. Ce que la nouvelle géométrie permet que l'ancienne ne permettait pas

`[Texte]` Les références de lignes renvoient à ATG, *Arithmetic tensor geometry* (révision 0a7d702), et à M1, la géométrie exacte de la famille 379.

- **La monotonie sous restriction approchée** (l. 938–949). L'ordre ⪯_M demande, pour tout ε > 0 et tout c entier, une restriction de 2^{εn} copies de Y^{⊗n} égale à X^{⊗n} à deux erreurs près :
  - une erreur G entière divisible par 2^{cn} ;
  - une erreur L petite, de taille au plus 2^{−cn}.
  
  M1 ne connaissait que la restriction exacte. Un théorème de Strassen adapté caractérise ⪯_M par les points spectraux « modulaires » (l. 1057–1063). Ceux-ci existent (l. 1279–1281).
- **Le théorème plan à deux erreurs** (l. 234–268). Sur ℂ, pour des sites du plan, si Y = Z + G + L avec Z ∈ 2^{−b}ℤ et G ∈ 2^qℤ entrée par entrée, alors (1 − α − β)(𝒫(Y) − 𝒫(Z)) ≤ (α + β)·diam(S)·log D_Y + Δ(S)·log 3. Ici α = log(1 + 3‖L‖/‖Y‖) et β = b/(b + q). Cas particulier : tout tenseur entier congru à Y modulo 2 garde 𝒫 ≥ w (l. 2059–2060).
- **Une version adélique.** À chaque place d'un corps de nombres est associée une fonctionnelle locale, avec une inégalité de produit (ACT, l. 386–414). Elle joue le rôle de la formule du produit pour des tenseurs.
- **Le théorème de corrélation** (l. 2381–2391). Un tenseur qui ne garde que r des q entrées diagonales perd Δ(S)·log(q/r). C'est le seul énoncé proche d'un « calcul juste sur une partie des entrées ».

Ce que la géométrie arithmétique **ne contient pas** `[Texte]` :
- aucune borne de circuits ni de fonctions booléennes : les programmes booléens des l. 2615–2704 sont un outil interne de la preuve d'existence ;
- aucun corps de caractéristique 2 comme corps de base ;
- aucune version pour un polynôme spécialisé ;
- aucun énoncé tensoriel en Lean (notice 382, l. 24).

## 2. Les ingrédients du cycle 94 et une voie indépendante du rejeu

**Où la taille du circuit entre chez OpenAI `[Texte]`.** Dans M2, la taille s ne borne que deux choses :
- le rang de chaque terme d'une décomposition à la Valiant–Skyum–Berkowitz–Rackoff, R ≤ C(s + 1)(d + 1)² ;
- le nombre de ces termes, au plus 2^d.

Cette décomposition exige l'homogénéisation jusqu'au degré d et la projection multilinéaire par ensembles (`grid.tex` l. 18–87, `cuts.tex` l. 4–17). Ce sont les deux opérations que l'idéal du cube rend libres.

**Les deux côtés d'une borne `[Inférence]`.**
- **Côté cible** : Y, l'objet à produire. La famille 382 le rend robuste.
- **Côté calcul** : la preuve qu'un petit calcul donne peu de termes de prix faible. Pour un polynôme formel, c'est la décomposition ci-dessus, qui exige le degré.

Les deux ingrédients qui manquent au cycle 94 sont du côté calcul :
- un traitement par lots dont le coût ne dépend pas du degré ;
- une réduction de degré bon marché sur le cube.

**La famille 382 ne fournit aucun des deux.**

**Pourquoi il n'y a pas de voie indépendante par le prix seul.** C démontre un plafond, l'obstruction O2. Toute mesure de type rang contrôlée multiplicativement porte par porte, partage compris, donne au plus une borne linéaire en taille de circuit. Le prix 𝒫 est de ce type : il est multiplicatif sous produit tensoriel et monotone sous restriction. La décomposition de Valiant–Skyum–Berkowitz–Rackoff échappe à ce plafond, parce qu'elle convertit la taille en un rang **polynomial** par terme. C'est donc la seule porte, et elle exige le degré. `[Inférence de la direction, confirmée par O2 de C]`

**Les deux ingrédients du cycle 94 ne sont qu'un seul manque.** Une décomposition côté calcul d'un circuit booléen en peu de termes de prix faible, au-delà de la profondeur bornée. Le cycle 94 la tenait jusqu'au degré formel n^{1+ε}.

## 3. Les mécanismes d'abc, d'ERH et de Schanuel, et notre obstacle

**Socle commun `[Texte]` puis `[Inférence]`.**
- Un objet auxiliaire non nul : la matrice G normalisée dans abc (l. 459–465), le déterminant de Vandermonde puis une hausse de rang dans ERH (l. 262–267, 389–404).
- Une annulation à haut ordre : jets de Witt dans abc, multiplicité par le Frobenius dans ERH.
- Une divisibilité en plusieurs places.
- Une borne globale par la formule du produit.

C'est la méthode de transcendance classique (Siegel, Thue, Stepanov). Ce qui est propre à la géométrie tensorielle, c'est la **position des indices dans le plan**. Dans abc, la position d'une sonde est enregistrée en un seul site, ce qui évite un terme en log m qui « suffirait à absorber tout le gain » (ABC l. 614–616, 648–650). Dans ERH, les positions servent à sélectionner des termes qui gardent la multiplicité en p sans révéler v en q (l. 504–516). Schanuel n'utilise cette géométrie qu'indirectement, par les estimations de périodes (SCH l. 167–168).

**Reformuler l'obstacle avec ces mécanismes : trois tentatives.**

1. **Le cube comme place 2-adique : réfuté `[Démontré, Calculé]`.** Un circuit à constantes entières juste sur le cube vérifie C(a + 2^q u) ≡ f(a) mod 2^q. L'ambiguïté devient donc une erreur divisible par 2^q, la forme exacte de G. Mais pour garder une information formelle, il faudrait une substitution x = φ(y) avec φ² − φ ≡ 0 mod 2^q.
   - Les idempotents de (ℤ/2^q)[y] sont 0 et 1. On réduit modulo 2 dans 𝔽₂[y], anneau intègre, puis on relève de façon unique modulo l'idéal nilpotent. Contrôlé sur (ℤ/4)[y] et (ℤ/8)[y] en degré ≤ 3.
   - La substitution garde donc seulement la valeur en un point.
   - C démontre la forme générale (O1). Tout morphisme exact de l'algèbre des fonctions du cube vers une algèbre commutative se réduit à une restriction f|_Q, puisque les indicatrices des points sont des idempotents orthogonaux.
   - La version archimédienne redonne les jets de l'idéal du cube, fermés le 6 décembre.
2. **Décision et non-annulation.** Dans ERH, une hausse de rang remplace la non-annulation à la Stepanov. Décider, c'est certifier qu'un compte n'est pas nul. Le cycle 69 a montré que le rang avant sommation ne certifie pas la valeur après sommation (identité de rang 2, valeur 0). L'objet manquant du 11 décembre a montré que garder « il existe » impose une addition idempotente, sans amplification. `[Inférence]` La transposition bute au même endroit : la non-annulation d'un compte booléen n'est pas une hausse de rang.
3. **La méthode polynomiale comme analogue booléen de Stepanov `[Inférence, de mémoire]`.** Les travaux visés sont Razborov 1987, Smolensky 1987, Beigel et Tarui 1994 et Williams 2014. C'est la seule lignée nativement fonctionnelle et compatible avec le partage, mais elle est limitée à la profondeur constante : le degré se multiplie par couche. Un « approximant de faible prix » à la place d'un « approximant de bas degré » se heurte à la borne de l'étoile (section 4, T-b) : le prix d'une fonction est borné par n·diam, donc il faudrait mesurer une représentation, et le partage redevient coûteux.

## 4. Les transformations et leur résistance

Le tableau confronte les propositions de la direction et de C aux représentations alternatives d'une même fonction, au partage libre des portes, et à des fonctions faciles dont la représentation algébrique est difficile.

| Transformation | Origine | Représentations | Partage libre | Fonctions faciles | Verdict |
|---|---|---|---|---|---|
| T-a · le cube comme place 2-adique | direction | — | — | — | réfutée (idempotents ; O1 de C) |
| T-b · tableau de valeurs et prix géométrique, exact ou arithmétique | direction ; T1 de C | invariant | gratuit (copie locale) | DISJ, EQ, IP saturent | réfutée |
| T-c · relèvement à lecture unique | direction | au niveau des formules | échoue | — | limitée aux formules |
| T-d · méthode polynomiale, prix au lieu du degré | direction ; T2 de C | invariant | oui | parité, MAJ, IP | limitée à la profondeur constante |
| T-e · test du permanent contre le cycle hamiltonien | direction ; T4 de C | — | — | permanent : décision dans P | épreuve universelle, pas une voie |
| coupes du réseau de tenseurs | T5 de C | invariant | oui | — | correcte, plafonnée à n/2 |
| rang de stabilisateur de l'état de phase | T6 de C | invariant | oui (Clifford) | correcte | correcte, plafonnée à n/2 ; hors du mandat |
| systèmes quadratiques à fibre unique | T7 de C | invariant | additif | — | reformulation sans invariant |
| **relaxation produit des projections** | **T8b de C** | **invariant** | **oui** | **contient la parité depuis OU∘ET** | **triviale en car. p, ouverte en car. 0** |
| circuit en inconnue, réfuter « f ∈ SIZE(s) » | T9 de C | invariant | oui | — | mesure de preuve : route des preuves |

**Le détail des réfutations.**

- **T-b, borne de l'étoile `[Démontré]`.** Plaçons les entrées en a_i et la sortie en o. T_f est l'image de ⊗_i Δ_{{a_i, o}}(2) par l'application locale e_x ↦ e_{f(x)} en o. Donc H(T_f) ≤ Σ_i |a_i − o| pour toute fonction f : le calcul local est gratuit.
- **T-b, la disjonction d'ensembles `[Démontré, Calculé]`.** Sa matrice est ⊗[[1,1],[1,0]], unimodulaire. Elle a un rang plein sur ℚ, 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇, et elle atteint la borne de l'étoile. Les applications locales entières préservent la divisibilité par 2^q : le rang robuste de la famille 382 reste donc maximal. Or DISJ se calcule en taille linéaire.
- **T-b, le produit scalaire modulo 2 `[Calculé]`.** IP a un rang n sur 𝔽₂ et 2ⁿ − 1 sur ℚ, et un relèvement modulo 2^q de rang Σ_{k≤q} C(n, k). La congruence rend IP « facile » et laisse DISJ « difficile » : la mesure se trompe dans les deux sens.
- **T-b, l'égalité `[Calculé par C]`.** Le tenseur de EQ regroupé est un tenseur unité, maximal pour toutes les mesures du spectre.
- **T-e `[De mémoire]`.** M3 minore les circuits formels pour le cycle hamiltonien en toute caractéristique, et pour le permanent hors de la caractéristique 2. Pourtant :
  - décider per(A) > 0 sur des entrées 0/1, c'est trouver un couplage parfait, ce qui est polynomial (Hopcroft et Karp 1973) ;
  - per mod 2^k est polynomial à k fixé (Valiant 1979) ;
  - décider l'existence d'un cycle hamiltonien est NP-complet.
  
  Toute transformation qui traite de la même façon deux polynômes formellement difficiles ne dit rien de la décision. Le prix géométrique, exact ou arithmétique, ne voit que le polynôme.
- **Plafond O2 de C `[Démontré par C]`.** Il s'applique à T-b, aux coupes du réseau et au rang de stabilisateur. Pour le dépasser, il faut une quantité qui croisse de façon additive par porte, sur un état global de taille non bornée.

## 5. Les pistes sérieuses

### Piste 1 · Relaxation produit des projections booléennes (T8b de C)

- **Mécanisme exact `[Texte de C, à relire]`.** Le point de départ est une famille universelle U_m, P/poly-complète par projections (Skyum et Valiant 1985, de mémoire). Une projection booléenne s'écrit T_f = (⊗_i Φ_i) T_U, où Φ_i fusionne les jambes de U affectées à x_i par la multiplication diagonale. La relaxation produit autorise :
  - des matrices M_j ∈ M₂(K) quelconques sur chaque jambe affectée ;
  - des vecteurs quelconques sur les jambes libres.
  
  Alors T_f(x) = Σ_y U(y)·Π_j a_j(y_j, x_{i(j)}) : c'est l'extension multilinéaire de U évaluée en des points produits, avec des substitutions affines.
- **Hypothèses nécessaires.** Corps de caractéristique 0. Il faudrait une fonction Φ sur les tenseurs qui vérifie quatre conditions :
  - décroître sous les applications locales et les fusions diagonales ;
  - rester polynomiale sur une famille P-complète ;
  - être superpolynomiale sur SAT ;
  - échouer en caractéristique p.
  
  Par O2 et par EQ, Φ n'est pas un rang, et donc pas le prix 𝒫 de la famille 382.
- **Hypothèses à établir.**
  - La relaxation sur ℚ n'atteint pas déjà toutes les fonctions.
  - Elle se situe exactement : elle contient SPP/poly par les poids ±1 (Fenner, Fortnow et Kurtz 1994, de mémoire). Qu'atteint-elle avec des poids rationnels quelconques ?
- **Réfutations déjà acquises.**
  - En caractéristique p, contracter avec (1, 1) somme modulo p : la relaxation contient ⊕P/poly ⊇ NP (Valiant et Vazirani 1986, Toda 1991, de mémoire). Elle est donc triviale pour SAT.
  - La parité sort d'un OU de ET de taille n + 1 (vérifié par C jusqu'à n = 12).
- **Premier test discriminant.** Pour n = 2 ou 3 et un U universel minuscule (m ≤ 6) :
  - énumérer les fonctions atteintes par projection booléenne ;
  - énumérer les fonctions atteintes par relaxation produit sur 𝔽₃, 𝔽₅ et ℚ, par résolution exacte ;
  - mesurer l'écart selon la caractéristique.
  
  Sur ℚ, la résolution demande un outil d'algèbre (bases de Gröbner) que la bibliothèque standard n'offre pas. C'est une décision à prendre avec l'auteur.
- **Conséquence réelle d'un succès.** Un critère de tri : toute preuve qui emprunte cette voie doit distinguer la caractéristique 0 de la caractéristique p. Une borne pour SAT dans la relaxation sur ℚ donnerait NP ⊄ SPP/poly, plus fort que P ≠ NP. Le succès du test ne rapproche donc d'aucune borne ; il dit seulement que l'objet n'est pas trivial.
- **Critère d'arrêt.** Arrêter dans deux cas :
  - la relaxation sur ℚ atteint toutes les fonctions de trois bits depuis un U de taille O(1) ;
  - une source montre qu'elle contient NP en caractéristique 0.
  
  Il faudrait aussi examiner l'algébrisation : la relaxation évalue l'extension multilinéaire hors du cube, cadre exact d'Aaronson et Wigderson 2008.
- **Recommandation.** C'est la seule piste neuve. Elle relève de la carte des transformations globales plus que de l'importation de la famille 382. La lancer comme un test fini, sans cycle complet, si l'auteur accepte l'outil d'algèbre. N'ouvrir un cycle au protocole 3 que si le test passe.

### Piste 2 · Approximants de faible prix arithmétique (T-d)

- **Mécanisme.** Remplacer, dans la méthode polynomiale, « approximant de bas degré » par « approximant de faible prix 𝒫 ». Erreur L : fraction d'entrées fausses, par le théorème de corrélation. Erreur G : congruence.
- **Première implication manquante.** Un lemme de composition : pour chaque porte booléenne, des approximants de prix ≤ h₁ et h₂ donnent un approximant de la sortie de prix ≤ h₁ + h₂ + O(log 1/ε), sur une représentation et pas sur la fonction (borne de l'étoile). Il faudrait aussi que les objets de prix ≤ h forment une petite famille.
- **Objection.** Mesurer une représentation rend le partage coûteux, et un contrôle multiplicatif tombe sous O2.
- **Test.** Aucun test fini ne tranche avant que le lemme soit énoncé.
- **Arrêt.** Le lemme exige un degré borné ou une profondeur bornée.
- **Recommandation.** Ne pas poursuivre maintenant.

### Piste 3 · Un résultat local sur la robustesse des bornes formelles (côté cible seulement)

- **Mécanisme.** Le théorème plan donne directement que la borne de M2 tient pour des circuits qui ne calculent le tableau des coefficients de la cible qu'à une erreur 2-adique et une petite erreur près. C'est une extension de VP ≠ VNP, pas un passage au booléen.
- **Usage pour la route.** Il pourrait toucher la question ouverte C-497 (Q4 du cycle 94, sur les constantes hors de 𝔽_p) ou le cycle 69 (valeur après contraction).
- **Hypothèse à établir.** La combinaison de la décomposition de M2 avec ⪯_M au lieu de la restriction exacte. Le texte ne la formule pas (lecteur, section 3).
- **Recommandation.** Hors du mandat de la route, puisqu'elle ne passe pas au booléen. La signaler à la route des preuves et au cycle 69, sans l'ouvrir.

## 6. Première implication manquante, pour chaque transformation retenue

- **Relaxation produit (piste 1).** Une fonction Φ monotone sous les applications locales et les fusions diagonales, polynomiale sur une famille P-complète, non bornée sur SAT, et fausse en caractéristique p. Avant cela, le test fini doit montrer que la relaxation sur ℚ n'atteint pas tout.
- **Approximants de faible prix (piste 2).** Le lemme de composition, avec contrôle additif, sur une représentation.
- **Commun à toute la route.** Une décomposition côté calcul d'un circuit booléen, partage compris, en poly(s) termes de prix faible, chacun pour sa propre coupure. Pour les polynômes formels, c'est Valiant–Skyum–Berkowitz–Rackoff ; sur le cube, aucune n'est connue au-delà du degré n^{1+ε} (cycle 94).

## 7. Recommandation

1. **Ne pas ouvrir de cycle d'importation de la famille 382.** La géométrie arithmétique agit côté cible ; le blocage est côté calcul. Les deux ingrédients du cycle 94 restent manquants, et ils ne forment qu'un seul manque. La route reste en veille.
2. **Garder trois acquis durables dans une fiche.**
   - Le lemme des idempotents : le cube n'est pas une place.
   - La borne de l'étoile : le prix d'une table est borné pour toute fonction.
   - L'épreuve « permanent contre cycle hamiltonien », à appliquer à toute proposition future.
3. **Proposer à l'auteur le test fini de la piste 1**, avec un outil d'algèbre à choisir avec lui. Ouvrir un cycle au protocole 3 seulement si la relaxation sur ℚ n'atteint pas tout à trois variables.
4. **Signaler la piste 3** à la route des preuves et à la fiche du rang de coupure.

## Coûts mesurés

| Intervenant | Tokens (mesurés par l'environnement) |
|---|---|
| Lecteur des manuscrits | 265 939 |
| Explorateur C | 150 414 |
| Tests de la direction | 43 contrôles, 0 échec, 0,11 s |

Les tokens de la direction ne sont pas comptés. Aucun budget n'avait été fixé pour ce jalon.
