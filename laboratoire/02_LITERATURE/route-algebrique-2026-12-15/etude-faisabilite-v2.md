# Étude de faisabilité, version 2 · La géométrie arithmétique des tenseurs (OpenAI 382) peut-elle débloquer le passage de l'algébrique au booléen ?

Statut — Premier jalon, 15 décembre 2026, avant toute ouverture de cycle. Route « Importer une séparation algébrique », en veille. Cette version 2 répond à la [critique](critique-etude.md) : une objection bloquante, B1, et huit à corriger, C1 à C8, toutes acceptées. La [version 1](etude-faisabilite.md) est conservée telle quelle. Rien n'est inscrit au registre.

Pièces, chacune d'un intervenant distinct (agents Claude Opus, contextes séparés) :
- l'[analyse de la direction](direction-analyse.md), figée avant la lecture des autres rapports, et ses tests (`direction-scripts/`, 43 contrôles) ;
- la [lecture des manuscrits 382 à 384](lecture-manuscrits-382-384.md), faite sur les sources TeX, sans PDF ;
- le [rapport scellé de C](C-scelle.md), parti du blocage seul (`C-scripts/`) ;
- la [critique](critique-etude.md) (`contradicteur/`, 14 176 contrôles, 0 échec).

## Questions et réponses

**La géométrie arithmétique des tenseurs apporte-t-elle un ingrédient qui manquait au cycle 94 ?** Non. Elle tolère deux erreurs sur un objet qui doit être un produit d'indices partagés : une erreur petite en norme et une erreur divisible par 2^q. Or toute lecture d'un circuit booléen tombe dans l'un de deux cas :
- si elle ne dépend que de la fonction, elle se ramène à la table de valeurs, dont le prix est borné pour toutes les fonctions ;
- si elle lit une expression formelle, l'idéal du cube la perturbe de façon arbitraire, sans que cette perturbation soit petite ou divisible.

**Peut-on changer l'ambiguïté du cube (x² − x) en une erreur 2-adique ?** Oui, mais sans profit. Une décomposition dans la base des binomiaux (Mahler) écrit tout circuit juste sur le cube comme une image locale de la table de f, plus une erreur divisible par 2^{k+1}, sans borne de degré. L'objet obtenu ne contient que la table, donc rien sur la taille du circuit. Une substitution formelle, elle, garde seulement la valeur en un point : les idempotents de (ℤ/2^q)[y] sont 0 et 1, coefficient par coefficient.

**Reste-t-il une piste qui vaille un cycle ?** Non. La seule transformation neuve, la relaxation produit des projections booléennes, semble coïncider avec la classe de comptage LWPP/poly. Une borne pour SAT y voudrait dire NP ⊄ LWPP/poly, plus fort que P ≠ NP. Elle reformule une séparation de classes ; elle ne la rapproche pas. La route reste en veille.

## En mots simples

Le navire d'OpenAI a reçu une coque plus tolérante. Il accoste même si le quai est un peu de travers (une erreur de mesure) ou décalé d'un nombre pair de pas (une erreur de congruence). Mais ce quai doit avoir une forme précise : une rangée de bornes d'amarrage identiques, un produit d'égalités. Sur l'île des bits, deux sortes de quais se présentent :
- le quai de la fonction elle-même, que tout navire, gros ou petit, atteint au même prix ;
- le quai de l'expression écrite, que la marée du cube (x² − x) déplace n'importe où, sans que cet écart soit petit ni régulier.

La nouvelle coque ne sert ni pour l'un ni pour l'autre.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py -k 10`, index du 13 décembre à 17 h 28, antérieur aux fiches modifiées depuis : je le signale) :
- « Quelle propriété de complexité d'un tenseur associé à un problème booléen survit à la spécialisation aux entrées 0 et 1 ? » ;
- « Comment transporter une borne sur un polynôme formel à une décision booléenne malgré les annulations et les changements de représentation ? » ;
- « Que permet la géométrie arithmétique des tenseurs avec une erreur de congruence et un dénominateur ? » ;
- « Rang tensoriel ou rang de coupure de la table d'une fonction booléenne sur F2 et taille de circuit ».

Elles ont rendu :
- la famille 379 et les fiches 382, 383 et 384 ;
- la méthode du rang de coupure ;
- le blocage du 6 décembre et celui de la partie multilinéaire ;
- la borne d'étirement (cycle 94) et le cycle 96 ;
- la fiche méta sur les bornes algébriques ;
- les fiches 03 et 16.

Toutes ont été lues en entier, sauf la fiche méta, lue en partie. J'ai lu aussi l'objet manquant du 11 décembre et le cycle 69.

Le carnet savait déjà :
- l'obstacle est l'idéal I = (xᵢ² − xᵢ) ;
- le degré du circuit est sans effet sur l'homogénéisation, qui extrait la composante de degré d de tout circuit (constat du cycle 81) ;
- multilinéariser peut être VNP-difficile (Hrubeš 2016) ;
- le cycle 94 a besoin d'un traitement par lots indépendant du degré ou d'une réduction de degré bon marché ;
- garder « il existe » impose une addition idempotente, sans amplification ;
- un rang élevé avant sommation ne certifie pas une valeur non nulle (cycle 69).

## 1. Ce que la nouvelle géométrie permet que l'ancienne ne permettait pas

`[Texte]` ATG désigne *Arithmetic tensor geometry*, révision 0a7d702 ; M1 et M2 sont des manuscrits de la famille 379.

- **Monotonie sous restriction approchée** (l. 938–949). L'ordre ⪯_M tolère une erreur entière divisible par 2^{cn} et une erreur de taille 2^{−cn}, sur 2^{εn} copies. M1 ne connaissait que la restriction exacte. Les points spectraux « modulaires » caractérisent cet ordre (l. 1057–1063) et ils existent (l. 1279–1281).
- **Théorème plan à deux erreurs** (l. 234–268). Il porte sur ℂ et des sites du plan. **Hypothèse principale : Y est un produit d'indices partagés** (l. 253–255). Si Y = Z + G + L, avec Z ∈ 2^{−b}ℤ et G ∈ 2^qℤ entrée par entrée, alors (1 − α − β)(𝒫(Y) − 𝒫(Z)) ≤ (α + β)·diam(S)·log D_Y + Δ(S)·log 3, où α = log(1 + 3‖L‖/‖Y‖) et β = b/(b + q). Le minorant de rang (l. 457–473) a la même hypothèse. Tout tenseur entier congru à Y modulo 2 garde 𝒫 ≥ w (l. 2059–2060).
- **Version adélique.** Des fonctionnelles locales par place, avec une inégalité de produit (ACT, l. 386–414).
- **Théorème de corrélation** (l. 2381–2391). Il fixe la perte Δ(S)·log(q/r) quand on garde r des q entrées d'un indice partagé.
- **Absences.**
  - Aucune borne de circuits ni de fonctions booléennes : les programmes booléens des l. 2615–2704 sont un outil interne.
  - Aucune caractéristique 2 comme corps de base.
  - Aucune version pour un polynôme spécialisé.
  - Aucun énoncé tensoriel en Lean (notice 382, l. 24).

**Conséquence directe de l'hypothèse principale `[Démontré, objection C2]`.** Une table booléenne qui serait un produit d'indices partagés serait une conjonction d'égalités, donc triviale. Pour une cible difficile, la famille 382 ne s'applique qu'à une restriction Y ≤ T_f, et l'on retombe sur la borne de l'étoile (section 4).

## 2. Les ingrédients du cycle 94 et une voie indépendante du rejeu

**Le dilemme `[Démontré, objection C1]`.** Il remplace la distinction « côté cible, côté calcul » de la version 1.
- **Le côté calcul ne bute pas sur le degré.** L'homogénéisation de Strassen extrait la composante de degré d de la cible de tout circuit, au coût O(s·d²). La décomposition de M2 s'applique donc à tout circuit juste sur le cube.
- **Ce qui bute, c'est l'objet lu.**
  - **Lecture formelle.** La partie set-multilinéaire de C diffère de celle de f par A((C − f̂)_d), avec C − f̂ ∈ I. Or A(I) contient tout : (x² − x)·(m/x) a pour partie set-multilinéaire −e_m. La perturbation n'est ni petite en norme ni divisible par 2^q, les deux seules erreurs que la famille 382 tolère.
  - **Lecture fonctionnelle.** Elle se ramène à la table T_f :
    - O1 de C : tout morphisme exact de l'algèbre des fonctions du cube est une restriction ;
    - la décomposition de Mahler (section 3) ;
    - les sommes de support du cycle 94, qui somment sur tous les degrés.
    
    On retombe alors sur la borne de l'étoile, ou sur le coût du degré.

**Le cycle 94 est une autre preuve `[objection C3]`.** Il porte sur la branche d'étirement et de rejeu d'un autre manuscrit d'OpenAI, et non sur la décomposition de M2. Ses deux ingrédients manquants restent distincts :
- un traitement par lots dont le coût par requête ne dépend pas du degré formel ;
- une réduction de degré bon marché sur le cube.

**La famille 382 n'en fournit aucun.**

**La réduction de degré bon marché, sous sa forme générale, entraîne un effondrement `[Inférence ; décomposition de Valiant, Skyum, Berkowitz et Rackoff, Valiant 1983, de mémoire]`.** Supposons que tout circuit booléen de taille s ait, sur 𝔽₂, un représentant de degré poly(n) et de taille poly(s). La réduction de profondeur donnerait alors un circuit de profondeur O(log s·log d), d'où P/poly ⊆ NC²/poly, ce que l'on croit faux. Il faudrait seulement une forme restreinte, de n^{1+ε′} à n^{1+ε}. C'est une raison de plus de garder la route en veille.

**Pas de voie indépendante par le prix seul.** 𝒫 est sous-additif sous produit tensoriel (ATG l. 5631–5633). Une propagation porte par porte d'une mesure de type rang plafonne à une borne linéaire (O2 de C). Pour 𝒫 sur la table de tous les fils, ce plafond est même trivial : une porte placée au même site ne coûte rien.

Les seules issues connues sont des décompositions globales :
- Valiant–Skyum–Berkowitz–Rackoff, qui lit une expression formelle ;
- la réduction de profondeur de Valiant 1977 (« Graph-theoretic arguments in low-level complexity », BIB-08882), qui donne « rang faible plus creux », c'est-à-dire la rigidité.

La seconde n'aide pas ici `[Inférence]`. Le minorant à deux erreurs exige une cible d'égalité, et une erreur creuse n'y est pas petite en norme. La rigidité a de plus ses propres barrières (Alman et Williams 2017).

## 3. Les mécanismes d'abc, d'ERH et de Schanuel, et notre obstacle

**Socle commun `[Texte]`.**
- Un objet auxiliaire non nul : la matrice G normalisée dans abc ; le déterminant de Vandermonde, puis une hausse de rang, dans ERH.
- Une annulation à haut ordre : jets de Witt, multiplicité par le Frobenius.
- Une divisibilité en plusieurs places.
- La formule du produit.

C'est la méthode de transcendance classique (Siegel, Thue, Stepanov). Ce qui est propre au tenseur, c'est la position des indices dans le plan :
- dans abc, la position d'une sonde est enregistrée en un seul site, ce qui évite un terme en log m qui absorberait le gain (ABC l. 614–616, 648–650) ;
- dans ERH, les positions sélectionnent des termes qui gardent la multiplicité en p sans révéler v en q (l. 504–516) ;
- Schanuel n'utilise cette géométrie qu'indirectement, par les périodes (SCH l. 167–168).

**Quatre reformulations de l'obstacle, et leur sort.**

1. **Le cube comme place 2-adique.** Trois réponses, de la plus forte à la plus faible.
   - **Substitution formelle `[Démontré]`.** Les idempotents de (ℤ/2^q)[y] sont 0 et 1, **coefficient par coefficient** : par réduction à 𝔽₂[y], anneau intègre, puis relèvement unique modulo un nilidéal. Une substitution x = φ(y) avec φ² ≡ φ coefficient par coefficient est constante modulo 2^q. **Point par point**, c'est faux : φ(y) = y^{2^q} vérifie φ² ≡ φ mod 2^{q+1} en tout entier y (relèvement de Teichmüller, contrôlé par le contradicteur pour q ≤ 6).
   - **Morphisme exact (O1 de C) `[Démontré]`.** Tout morphisme unitaire de l'algèbre des fonctions du cube vers un anneau commutatif est une restriction à un sous-ensemble de points.
   - **Échappatoire de Mahler, ni exacte ni morphisme `[Démontré et calculé par le contradicteur]`.** Si C est juste sur le cube, P(y) = C(y^{2^k}) vérifie P(y) ≡ f(y mod 2) mod 2^{k+1} en tout entier y. Les coefficients de Mahler sont des combinaisons entières des valeurs. Donc, entrée par entrée, Mahler(P) = Loc(T_f) + G, avec G ∈ 2^{k+1}ℤ et Loc une application locale entière unimodulaire. C'est une décomposition d'un circuit de degré quelconque avec une erreur exactement du type G de la famille 382. Mais l'objet est une image locale de T_f : son prix est celui de la table, sans aucune information sur la taille.
2. **Décision et hausse de rang (ERH).** La transposition fidèle de « une hausse de rang remplace la non-annulation » est l'isolement de Valiant et Vazirani 1986. Il fait passer de 0 à 1 le rang de l'espace des témoins après hachage, d'où NP ⊆ ⊕P/poly : c'est connu `[Inférence, objection M2]`. Le cycle 69 et l'objet manquant du 11 décembre l'avaient montré par un autre chemin : la non-annulation d'un compte booléen n'est pas une hausse de rang qu'on contrôle.
3. **Position enregistrée en un seul site (abc).** Le seul endroit de la route où l'on paie un terme en log m est la pénalité de somme de M2, δ(S)·log L avec L = 2^d (`cuts.tex` l. 144–148). Le procédé d'abc demande des termes qui ne diffèrent qu'en une position, alors que ceux de Valiant–Skyum–Berkowitz–Rackoff diffèrent par leur coupure. Même s'il s'appliquait, il améliorerait l'exposant de M2, sans rien faire contre l'idéal du cube `[Inférence]`.
4. **Méthode polynomiale, l'analogue booléen de Stepanov `[De mémoire]`.** Les travaux visés sont Razborov 1987, Smolensky 1987, Beigel et Tarui 1994 et Williams 2014. C'est une approche fonctionnelle, compatible avec le partage, mais limitée à la profondeur constante. Un approximant de « faible prix » au lieu de « bas degré » bute sur la borne de l'étoile.

## 4. Les transformations et leur résistance

| Transformation | Origine | Représentations | Partage libre | Fonctions faciles | Verdict |
|---|---|---|---|---|---|
| le cube comme place 2-adique (substitution, morphisme, Mahler) | direction ; O1 de C ; contradicteur | — | — | — | réfutée : se ramène à un point ou à T_f |
| tableau de valeurs et prix géométrique, exact ou arithmétique | direction ; T1 de C | invariant | gratuit | DISJ, EQ saturent | réfutée |
| relèvement à lecture unique | direction | au niveau des formules | échoue | — | limitée aux formules |
| méthode polynomiale avec un prix | direction ; T2 de C | invariant | oui | parité, MAJ, IP | limitée à la profondeur constante |
| coupes du réseau de tenseurs | T5 de C | invariant | oui | — | correcte, plafonnée à n/2 |
| rang de stabilisateur de l'état de phase | T6 de C | invariant | oui | — | correcte, plafonnée à n/2 ; hors du mandat |
| systèmes quadratiques à fibre unique | T7 de C | invariant | additif | — | reformulation sans invariant |
| relaxation produit des projections | T8b de C | invariant | oui | parité depuis OU∘ET | ≈ LWPP/poly : reformulation d'une séparation de classes |
| circuit en inconnue | T9 de C | invariant | oui | — | mesure de preuve : route des preuves |

**Réfutations, corrigées.**

- **Borne de l'étoile `[Démontré]`.** Plaçons les entrées en a_i et la sortie en o. Alors H(T_f) ≤ Σ_i |a_i − o| pour **toute** f, puisque T_f est l'image de ⊗_i Δ_{{a_i, o}}(2) par une application locale en o.
- **EQ `[Calculé par C]`.** Son tenseur regroupé est un tenseur unité, lui-même un indice partagé. Il sature la borne avec la robustesse complète de la famille 382.
- **DISJ `[Démontré ; Calculé par le contradicteur]`.** Sa matrice ⊗[[1,1],[1,0]] est unimodulaire. Elle est maximale sous l'erreur 2-adique et les dénominateurs : les applications locales entières préservent la divisibilité. Sous l'erreur en norme, son rang robuste tombe à environ 2^{0,55 n}, car l'inverse a une norme φⁿ. C'est encore exponentiel pour une fonction de taille linéaire : la réfutation tient.
- **IP.** Son rang est n sur 𝔽₂ et 2ⁿ − 1 sur ℚ. La valeur basse est cohérente avec sa facilité : la mesure ne se trompe que dans un sens, en surestimant EQ et DISJ.

**Deux épreuves pour toute proposition qui passe par un polynôme formel** `[De mémoire, objection C6]`. Elles ne réfutent que les transferts qui passent par un polynôme formel et par un prédicat [P ≠ 0] ou P mod 2^k. Elles sont muettes sur les transformations qui portent sur la table de décision.
- **Permanent contre cycle hamiltonien.** M3 minore les circuits formels pour les deux, le permanent hors de la caractéristique 2. Pourtant :
  - décider per(A) > 0 sur des entrées 0/1 est polynomial (couplage parfait, Hopcroft et Karp 1973) ;
  - per mod 2^k est polynomial à k fixé (Valiant 1979) ;
  - le cycle hamiltonien est NP-complet.
  
  Corollaire : per ≡ det mod 2, coefficient par coefficient. Aucune borne pour le permanent ne peut donc résister à une erreur 2-adique.
- **2-CNF monotones (Hrubeš 2016).** Leur représentant multilinéaire est hors de VP si VP ≠ VNP, sur tout corps, caractéristique 2 comprise, alors que leur décision est dans AC⁰.

## 5. Les pistes

### Piste 1 · Relaxation produit des projections booléennes (T8b de C), reclassée

- **Mécanisme, corrigé `[objection C8]`.** On part de U, P/poly-complète par projections (Skyum et Valiant 1985, de mémoire). On autorise des matrices M_j ∈ M₂(K) sur les jambes affectées aux variables, et des vecteurs sur les jambes libres, toutes les jambes de U étant sommées. Alors T_f(x) = Π_j c_j(x_{i(j)})·Û(t_j(x_{i(j)})), avec c_j = a_j(0, ·) + a_j(1, ·). Quand c_j s'annule, par exemple pour les poids (1, −1), on obtient un coefficient de type Fourier, signé : c'est la source de la puissance GapP.
- **Identification `[Inférence du contradicteur ; Fenner, Fortnow et Kurtz 1994 de mémoire]`.**
  - Avec des poids rationnels de taille binaire polynomiale, D·T_f est une fonction GapP avec conseil, où D est le produit des dénominateurs. La relaxation est donc contenue dans LWPP/poly.
  - Les poids (1, −1) et une jambe muette (1/D, 0) donnent l'inclusion inverse.
  - En caractéristique p, elle contient ⊕P/poly ⊇ NP.
- **Conséquences.**
  - Le test fini de la version 1 est retiré (B1) : un multiplexeur de taille constante atteint déjà toutes les fonctions de trois bits par simple projection.
  - La non-trivialité sur ℚ est acquise par comptage : un conseil polynomial ne donne que 2^{poly(n)} fonctions par longueur.
  - Une borne pour SAT y voudrait dire NP ⊄ LWPP/poly, plus fort que P ≠ NP.
- **À établir.**
  - Définir la mesure de taille, en comptant ou non la taille binaire des poids : sans borne, l'inclusion dans GapP tombe.
  - Confirmer l'identification sur Fenner, Fortnow et Kurtz 1994.
- **Recommandation.** Pas de cycle. Une vérification bibliographique ciblée suffit (définition de LWPP, oracles, faiblesse pour PP). Elle classerait la piste comme reformulation d'une séparation de classes de comptage, à verser à l'inventaire des transformations globales.

### Piste 2 · Approximants de faible prix arithmétique

- **Première implication manquante.** Un lemme de composition, contrôlé additivement sur une représentation, et une famille d'approximants de prix ≤ h petite.
- **Objection.** Mesurer une représentation rend le partage coûteux, et un contrôle multiplicatif plafonne (O2).
- **Recommandation.** Ne pas poursuivre.

### Piste 3 · Robustesse des bornes formelles, côté cible, réduite `[objection C7]`

- **La partie 2-adique seule est déjà dans M2.** Un circuit à constantes entières juste modulo 2^q devient, réduit modulo 2, un circuit exact sur 𝔽₂. Or M2 vaut sur tout corps.
- **Seul apport possible de la famille 382 :** des constantes à dénominateurs dyadiques (b > 0) et une erreur en norme. Il faudrait combiner la décomposition de M2 avec ⪯_M, ce que le texte ne fait pas.
- **Limites.** Rien pour le permanent, puisque per ≡ det mod 2. Hors du mandat de la route : à signaler au cycle 69 et à la fiche du rang de coupure.

## 6. Première implication manquante

- **Pour la route.** Une lecture d'un circuit booléen qui échappe au dilemme : ni fonctionnelle (sinon on retombe sur la table), ni perturbée sans contrôle par l'idéal du cube. Elle devrait de plus se décomposer en poly(s) termes de faible prix, partage compris. Aucune n'est connue. La forme « réduction de degré générale » entraînerait P/poly ⊆ NC²/poly.
- **Pour la piste 1.** La définition de la taille, puis l'identification à LWPP/poly.
- **Pour la piste 2.** Le lemme de composition additif.

## 7. Recommandation

1. **Pas de cycle d'importation de la famille 382.** Raison : le dilemme fonctionnel ou formel, et l'hypothèse « produit d'indices partagés » du théorème plan. Les deux ingrédients du cycle 94 restent manquants ; la route reste en veille.
2. **Verser les acquis durables dans une fiche datée :**
   - le lemme des idempotents, coefficient par coefficient, et la décomposition de Mahler, qui se ramène à T_f ;
   - la borne de l'étoile ;
   - les deux épreuves (permanent contre cycle hamiltonien, 2-CNF de Hrubeš) et leur portée ;
   - l'implication « réduction de degré générale bon marché ⇒ P/poly ⊆ NC²/poly ».
3. **Pour la piste 1, une vérification bibliographique** sur Fenner, Fortnow et Kurtz 1994, à faire si l'auteur la juge utile, puis un versement à l'inventaire des transformations globales.
4. **Signaler la piste 3, réduite,** au cycle 69 et à la fiche du rang de coupure.
5. **Protocole 3 :** aucune exploration indépendante n'est justifiée à ce stade. L'explorateur C a déjà joué ce rôle pour l'étude, sans carnet ni littérature.

## Coûts mesurés

| Intervenant | Tokens mesurés par l'environnement | Contrôles |
|---|---|---|
| Lecteur des manuscrits | 265 939 | — |
| Explorateur C | 150 414 | 4 scripts |
| Contradicteur | 244 295 | 14 176 contrôles, 0 échec, 1,7 s |
| Direction | non comptés | 43 contrôles, 0 échec, 0,11 s |
| **Total des agents** | **660 648** | |

Aucun budget n'avait été fixé pour ce jalon.
