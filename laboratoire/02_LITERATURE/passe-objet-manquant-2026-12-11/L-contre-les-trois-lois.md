# Passe ciblée sur l'objet manquant · L, le contradicteur : contre les trois lois du vide

Statut — Remise de l'agent L (contradicteur, Claude Opus, contexte neuf), 11 décembre 2026. Relecture critique de la section « La face cachée : trois lois du vide » de la [fiche de l'inventaire](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md), sans recherche web. Lus en entier : la fiche, le rapport [F](../inventaire-transformations-globales-2026-12-09/F-contradicteur.md), les notes de la direction de la passe. Lu par son tableau : le rapport [A](../inventaire-transformations-globales-2026-12-09/A-rivage.md). Ce qui n'est ni lu dans le carnet ni démontré ici est marqué `[de mémoire]` ou `[Inférence]`. Rien n'est inscrit au registre. La fiche et les rapports n'ont pas été modifiés.  
Relevé — 2026-12-11  
Mots-clés — contradicteur, trois lois du vide, traduction par NP-complétude, modèle natif, copie fidèle, algèbre de Cobham, relativisation, axiomes d'Arora–Impagliazzo–Vazirani, vérifiabilité arithmétique, algébrisation, monde de QBF, arithmétisation, forme linéaire, constante de Davenport, Olson, OR de degré exponentiel, Valiant–Vazirani, Toda, IP = PSPACE, PCP, MIP = NEXP, Williams, Immerman–Vardi, Fagin, logique sans ordre, Cai–Fürer–Immerman, logique douce, objet manquant  
Concepts — barriere, transfert, meta, oracles, modele

## Questions et réponses

**Les trois lois du vide tiennent-elles ?** Aucune ne tient telle qu'elle est écrite, mais chacune tient sous une forme plus étroite.
- La loi 1 ne vaut que pour la direction P ≠ NP. Ce qu'un dictionnaire d'un seul problème transporte, c'est un modèle de calcul propre à la branche d'arrivée. Les bornes obtenues dans ces modèles ne suivent pas la frontière entre P et NP.
- La loi 2 est un théorème connu (Arora, Impagliazzo et Vazirani) si l'on entend par « fidèle » : « défini pour toute classe close par les règles de Cobham ». Elle est fausse si « fidèle » veut dire « qui respecte la composition ».
- La loi 3 est exacte pour une lecture *linéaire* du quantificateur ∃ (lemme L1 plus bas). Mais le passage de ∃ à une somme relativise (Valiant–Vazirani, Toda). Ce qui ne relativise pas dans l'arithmétisation, c'est le prolongement hors du cube, et il peut garder ∃.

**L'objet manquant est-il nouveau ?** Non, sous la forme de la fiche. Une lecture locale du calcul qui garde ∃ et ne relativise pas existe déjà : c'est le théorème PCP, et c'est MIP = NEXP. La preuve y reste un témoin existentiel, et l'arithmétique ne sert qu'à vérifier le « pour tout » des contraintes locales. Sa limite est connue : l'algébrisation.

**Que manque-t-il alors vraiment ?** Une propriété de la classe P, côté déterministe, qui soit fausse dans le monde de l'oracle QBF, même muni d'un prolongement de bas degré. Garder ∃ est facile : Fagin, Birget–Ol'shanskii–Rips–Sapir, Cook–Reckhow et le PCP le font. Ce qui fait défaut, c'est une image native de P qui ne soit pas une copie.

## En mots simples

La fiche dit qu'il y a trois façons d'emporter P contre NP sur une autre île, et que toutes échouent. Le contradicteur répond que les trois portraits sont trop larges.
- Le bagage seul ne sert à rien pour prouver une impossibilité. Mais il emporte quand même quelque chose : un modèle de calcul de l'île d'arrivée. Ce modèle se trompe de frontière, car il trouve difficiles des problèmes faciles, ou faciles des problèmes difficiles.
- Emporter toute la cargaison ne condamne pas le voyage. Ce qui est condamné, c'est une preuve qui n'utilise que la cargaison. Le passager clandestin peut être démasqué à l'arrivée, par un outil de l'île.
- La monnaie algébrique compte, c'est vrai, quand on l'utilise pour remplacer « il existe ». Mais les grandes preuves de ce type ne l'utilisent pas pour cela. Elles laissent le témoin exister, et se servent de la monnaie pour vérifier que toutes les cases du calcul sont justes.

La pièce qui manque n'est donc pas « garder il existe ». C'est une façon de voir les calculs rapides qui ne marche plus quand on donne aux machines l'espace polynomial gratuitement.

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`), le 11 décembre 2026 :
- « complexité descriptive Immerman-Vardi théorème de capture relativisation logique » : la méthode de vérification locale, la forme logique sur les cercles, la bibliothèque transversale, la fiche 18, la fiche sur prouver une absence, le blocage des indiscernables seulement sans noms, IP = PSPACE.
- « technique non relativisante qui ne passe pas par l'arithmétisation ni une somme » : IP = PSPACE (section « Ce qui avait échoué avant »), la fiche de l'inventaire, Weil II, MA_EXP, la méthode de vérification locale (« Variantes et combinaisons »), les deux preuves de VP ≠ VNP.
- « IP = PSPACE arithmétisation quantificateur existentiel remplacé par une somme » : IP = PSPACE, la vérification locale, la fiche de l'inventaire, la preuve simplifiée d'ETH.
- « vérifiabilité locale Arora Impagliazzo Vazirani axiomes de la relativisation » : la vérification locale, IP = PSPACE, le PCP par amplification de l'écart, la veille CIKP 2008.

Lues en entier : les fiches [IP = PSPACE](../../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md), [vérification locale](../../../fiches/2026-12-01-methode-verification-locale.md), [02](../../../fiches/02-relativisation.md), [04](../../../fiches/04-algebrisation.md). Lues en partie : [MA_EXP](../../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md), le [PCP](../../../fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md) (rapport aux barrières), [Williams](../../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md) (barrières), la [carte des transformations et des barrières](../transformations-et-barrieres/2026-12-01-carte.md), les [indiscernables sans noms](../../../fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md), la [lecture des PDF du 11 décembre](../inventaire-transformations-globales-2026-12-09/lecture-pdf-2026-12-11.md).

Ce que le carnet savait, et qui sert ici :
- IP = PSPACE échappe à la relativisation (Fortnow et Sipser 1988) et algébrise (Aaronson et Wigderson, théorèmes 3.7 et 3.8).
- Dans la preuve pour TQBF, les quantificateurs ∀ et ∃ deviennent des produits et des sommes, avec une réduction de degré. Les variables sont traitées une à une.
- Selon Fortnow 1994 (section 5.1, rapporté), le théorème PCP ne relativise pas. Arora et Barak nuancent : tout dépend du modèle d'accès à l'oracle.
- La vérification locale de Cook–Levin est candidate à la non-relativisation (Arora, Impagliazzo et Vazirani 1992), contestée par Fortnow dans le modèle d'accès par pointeurs.
- Williams 2014 se dit non relativisant et non algébrisant. Il combine un algorithme SAT pour ACC⁰ et la hiérarchie en temps non déterministe.
- MA_EXP ⊄ P/poly combine une diagonalisation (Kannan), qui relativise, et une arithmétisation, qui ne relativise pas.
- Sans ordre, des paires indiscernables séparent des procédés symétriques. Avec un ordre, le théorème d'Immerman et Vardi ramène tout à P ≠ NP lui-même.
- La carte de la revue ne trouve aucune borne non algébrisante hors de la lignée de Williams.

Le carnet ne disait pas :
- que la non-relativisation de l'arithmétisation vient du prolongement hors du cube et non de la somme ;
- que le PCP réalise déjà l'objet manquant ;
- quelle forme exacte prennent les trois lois.

## Loi 1 · La traduction gratuite

### Énoncé précis

Un dictionnaire d'un seul problème est une application φ calculable en temps polynomial et une propriété Π d'objets d'une branche B, avec x ∈ SAT ⟺ φ(x) ∈ Π. La loi se lit de trois façons.

1. **Forme formelle.** « L'énoncé d'arrivée contient P comme un prédicat extérieur à B. » L'énoncé est « Π restreinte à Im φ n'est pas dans P ». Le prédicat « dans P » n'y a pas été traduit. Sous cette forme, la loi est **tautologique** : un dictionnaire qui ne traduit pas P ne traduit pas P.
2. **Forme directionnelle.** Le dictionnaire transporte *intégralement* la direction P = NP : un algorithme uniforme et polynomial pour Π sur Im φ donne P = NP. Pour la direction P ≠ NP, il ne transporte rien de plus que la forme 1. La loi telle qu'écrite, « ne transporte rien de la classe P », est donc fausse pour une des deux directions.
3. **Forme empirique, la seule qui ait du contenu.** Pour la direction P ≠ NP, les outils de B donnent des bornes contre un *modèle de calcul propre à B*, et non contre P. `[Inférence]` Ces modèles ne respectent pas la frontière entre P et NP.

### Épreuve sur des cas où une traduction d'un seul problème a prouvé quelque chose

| Traduction d'un problème complet | Ce que l'outil d'arrivée a prouvé | Le modèle transporté | Le modèle respecte-t-il la frontière ? |
|---|---|---|---|
| Voyageur de commerce et polytope des corrélations, vers la géométrie des polyèdres (Fiorini et coauteurs 2015) | extension linéaire de taille exponentielle | programmes linéaires étendus | non : le polytope des couplages, problème de P, est aussi exponentiel (Rothvoss 2017) |
| Clique, vers la combinatoire des tournesols (Razborov 1985) | borne exponentielle en circuits monotones | circuits monotones | non : Tardos 1988 donne une fonction de P de complexité monotone exponentielle |
| Sac à dos, vers la géométrie réelle (Grigoriev 2001b, Positivstellensatz) | degré linéaire des réfutations | preuves de Positivstellensatz | non : Tseitin, que l'élimination de Gauss résout en temps polynomial, demande aussi un degré linéaire (Grigoriev 2001) |
| Sac à dos, vers les arrangements d'hyperplans (Meyer auf der Heide 1984 ; Kane, Lovett et Moran 2018) | arbres de décision linéaires de profondeur polynomiale, puis presque linéaire `[de mémoire]` | arbres de décision linéaires, non uniformes | non, dans l'autre sens : le problème NP-complet y est *facile* |
| Tautologies, vers les systèmes de preuve (Cook et Reckhow 1979) | équivalence : NP = coNP si et seulement s'il existe un système polynomialement borné | **tous** les vérificateurs polynomiaux | oui, et c'est l'exception qui confirme : le modèle natif quantifie sur toute la classe P |
| Problème du mot, vers les fonctions de Dehn (Birget, Ol'shanskii, Rips et Sapir 2002) | le temps non déterministe devient une fonction isopérimétrique | NP, natif | côté ∃ seulement : F note qu'il manque un « BORS déterministe » |

Ces cas réfutent le premier mot de la loi : un dictionnaire d'un seul problème transporte quelque chose. Il transporte la difficulté par réduction (A, nᵒˢ 26, 39 et 43), un modèle natif, et parfois NP lui-même (Fagin, BORS). Mais ils confirment la forme 3. Dans tous les cas où une borne est sortie, le modèle natif se trompe de frontière, dans un sens ou dans l'autre.

**L'explication sociologique de la fiche est fausse.** La fiche dit : « ces traductions sont trop faciles pour avoir été écrites ». Or le rivage de A en recense déjà quatre comme résultats publiés : Manders et Adleman (n° 26), Agol, Hass et Thurston (n° 39), Barahona et Lucas (n° 43), BORS (n° 25). Ces traductions sont écrites en masse, mais comme résultats de NP-complétude, pas comme transformations de P contre NP. `[Inférence]` Le vide vient de ce classement, pas de la facilité.

### Verdict

**Tient sous une forme plus étroite.** Voici la forme proposée. Un dictionnaire d'un seul problème NP-complet transporte entièrement la direction P = NP. Pour la direction P ≠ NP, il ne transporte qu'un modèle de calcul natif de la branche d'arrivée. Ce modèle ne voit P que s'il quantifie sur tous les algorithmes polynomiaux, comme les systèmes de preuve de Cook et Reckhow. Dans les modèles natifs connus qui ont donné une borne, celle-ci ne suit pas la frontière entre P et NP.

## Loi 2 · La copie fidèle

### Énoncé précis

Il faut d'abord dire ce que « transporter la composition » et « fidèle » veulent dire. Trois sens se présentent.

- **Sens catégorique.** D est un foncteur de la catégorie des applications polynomiales vers une catégorie de B, et il est fidèle, c'est-à-dire injectif sur les flèches. Ce sens n'a aucun rapport avec les oracles. Un foncteur fidèle peut très bien ne pas se prolonger aux mondes à oracle.
- **Sens de Cobham.** Une algèbre de Cobham est une classe de fonctions qui contient les fonctions de base et qui est close par composition et par récursion bornée sur la notation. FP est la plus petite. FP^A est la plus petite qui contient la fonction caractéristique de A (Cobham 1965 `[de mémoire]`). Le dictionnaire est *de Cobham* s'il est défini pour toute algèbre de Cobham C, et si l'équivalence « P_C = NP_C ⟺ Φ(D(C)) » se démontre à partir des seules règles de clôture.
- **Sens de la fiche.** « Transporte aussi la composition avec un oracle. » C'est le sens de Cobham, présenté comme s'il découlait du sens catégorique.

**Forme vraie, et presque tautologique.** Si D est de Cobham, l'équivalence vaut pour tout A. Baker, Gill et Solovay donnent deux oracles de réponses opposées, donc Φ(D(FP^A)) prend les deux valeurs. Une preuve de ¬Φ(D(FP)) doit donc utiliser une propriété de D(FP) que D(FP^A) n'a pas pour un A. C'est la lecture axiomatique d'Arora, Impagliazzo et Vazirani 1992 : une preuve qui relativise est une preuve faite à partir des règles de clôture de P. Le carnet porte cette lecture (A, n° 13).

**Le monde témoin est celui de QBF.** On a P^QBF = NP^QBF = PSPACE. `[Inférence, immédiate]` Toute preuve de P ≠ NP doit donc utiliser une propriété de la paire (P, NP) fausse pour la paire (PSPACE, PSPACE). Pour échapper aussi à l'algébrisation, cette propriété doit rester fausse quand on ajoute un prolongement de bas degré de QBF. Aaronson et Wigderson construisent leur monde algébrique où P = NP à partir d'un langage PSPACE-complet et de son prolongement multilinéaire `[de mémoire, à relire dans AW]`. Le critère est concret : un dictionnaire ou un outil qui « marche aussi pour l'espace polynomial » ne peut pas séparer.

**Forme littérale : fausse.** Transporter la composition n'oblige pas à être de Cobham. Voici un contre-exemple. On lit tout calcul polynomial comme une famille de polynômes de bas degré sur un corps fini, vérifiable localement : c'est l'axiome de vérifiabilité arithmétique d'Impagliazzo, Kabanets et Kolokolova 2009 `[de mémoire]`. Cette lecture respecte la composition, puisque composer deux calculs revient à composer leurs polynômes. Elle n'est pas de Cobham : avec un oracle booléen arbitraire A, il faut fournir Ã, que la seule clôture ne donne pas. Elle ne relativise pas, puisque IP = PSPACE en découle. Elle reste fidèle, mais à une autre notion d'oracle, les oracles algébriques (A, Ã).

**Forme générale corrigée.** Il faut fixer une notion d'oracle 𝒪 : booléen, algébrique (Aaronson et Wigderson), affine (Aydınlıoğlu et Bach 2018). Un dictionnaire et une preuve définis uniformément sur tous les mondes 𝒪 « 𝒪-relativisent ». Pour chacune de ces trois notions, P contre NP a des mondes de réponses opposées. Chacune des trois lois est triviale une fois les axiomes posés. Le contenu est entièrement dans l'existence des mondes contraires.

### Épreuve sur les théorèmes de capture

- **Immerman–Vardi, sur les structures ordonnées.** FO(LFP) = P et, par Fagin, ∃SO = NP.
  - La composition passe, par substitution des formules : les interprétations du premier ordre se composent.
  - Relativiser, pour une logique, n'a pas de sens canonique. Un oracle A, restreint aux mots de longueur n^k, est un ensemble de relations k-aires : il entre comme un quantificateur de Lindström Q_A.
  - `[Inférence]` Les deux preuves, simulation de la machine par point fixe et devinette du tableau par ∃SO, passent avec Q_A. L'équivalence relativiserait donc pour cette extension. Je ne connais pas de source qui l'établisse en toute généralité ; l'imbrication des requêtes demande du soin.
  - Le cas confirme la forme de Cobham et ne contredit pas la loi.
- **Logique douce et récursion sûre.** Ce sont la logique linéaire légère (Girard 1998), la logique linéaire douce (Lafont 2004) et la récursion sûre (Bellantoni et Cook 1992).
  - Ces calculs sont paramétrés par leurs constantes de base, et la récursion sûre est une algèbre de Cobham.
  - `[Inférence]` On ajoute une constante d'oracle avec son type. La normalisation en temps polynomial et le codage des machines passent tels quels.
  - Ce sont des dictionnaires de Cobham : ils relativisent, ce que F avait constaté pour TE.
- **Logiques sans ordre.** Ce cas ne rentre pas dans la taxonomie.
  - Ce dictionnaire est infidèle d'une autre façon : il perd l'ordre, c'est-à-dire l'encodage. Ce n'est pas une infidélité aux oracles, mais une invariance par isomorphisme.
  - Elle donne des séparations *inconditionnelles* : la logique à point fixe avec comptage est strictement plus faible que P sur les graphes (Cai, Fürer et Immerman 1992), et la logique de rang aussi (Lichter 2023).
  - Fagin, lui, vaut sans ordre : NP a une logique native, ∃SO, même sans ordre. P n'en a pas de connue (question de Gurevich 1988).
  - `[Inférence]` Ces bornes visent des procédés symétriques et ne passent pas aux calculs ordonnés. C'est le [blocage des indiscernables sans noms](../../../fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md).

### Où doit se trouver l'infidélité

La fiche conclut qu'une transformation qui peut voir la différence « doit être volontairement infidèle aux oracles ». Ce n'est pas la transformation qui doit l'être, c'est la preuve. Deux résultats du carnet le montrent.
- MA_EXP ⊄ P/poly prend le théorème de Kannan, qui relativise, et lui ajoute une arithmétisation.
- Williams prend la hiérarchie en temps non déterministe, qui relativise, et lui ajoute un algorithme pour ACC⁰.

`[Inférence]` Un dictionnaire de Cobham n'est donc pas condamné. Il suffit qu'un outil de B exploite une propriété de D(FP) que D(FP^QBF) n'a pas.

### Verdict

**Tient sous une forme plus étroite ; la forme littérale est fausse.**
- La forme proposée : si le dictionnaire est défini pour toute algèbre de Cobham, et si la preuve n'utilise de la branche d'arrivée que des énoncés valables pour tout D(C), alors le tout relativise. C'est le théorème d'Arora, Impagliazzo et Vazirani.
- La fidélité à la composition ne l'entraîne pas. Le contre-exemple est la lecture par polynômes de bas degré, qui respecte la composition et donne IP = PSPACE.
- La remarque de F, « transporte aussi la composition avec un oracle », est juste pour TA, TE et T7 : leurs preuves n'utilisent que des faits de clôture, comme « retirer un point laisse dans P ».

## Loi 3 · La monnaie algébrique

### Énoncé précis

La fiche mêle deux choses que « arithmétiser » désigne à la fois :
- **(i) remplacer un quantificateur par une opération d'anneau**, par exemple ∃_w par Σ_w ;
- **(ii) prolonger une fonction booléenne en un polynôme de bas degré, et l'évaluer hors de {0,1}ⁿ**, en des points tirés au hasard (Schwartz–Zippel).

La loi parle de (i). La phrase « principale technique infidèle aux oracles » parle de (ii). Or (i) relativise, et (ii) peut garder ∃.

**Lemme L1 (forme exacte de la loi pour (i))** `[démontré ici, élémentaire, à faire relire]`. Soit K un corps de caractéristique p ≥ 0, N ≥ 1, et ℓ : K^N → K une forme linéaire. On dit que ℓ *lit l'existence* si, pour tout w ∈ {0,1}^N, ℓ(w) ≠ 0 équivaut à w ≠ 0.
- (a) Si ℓ est invariante par permutation des coordonnées, alors ℓ = c·Σ avec c ≠ 0. Elle lit l'existence si et seulement si p = 0 ou p > N.
- (b) Si p > 0 et K = 𝔽_{p^k}, et si ℓ lit l'existence, alors N ≤ k(p − 1). La borne est atteinte.

*Preuve.*
1. Pour (a) : l'invariance donne des coefficients tous égaux à c, et c = ℓ(e₁) ≠ 0. Alors ℓ(w) = c·|w|, et |w| parcourt 1, …, N. Cette valeur est non nulle dans K pour tout |w| si et seulement si p ne divise aucun entier de 1 à N.
2. Pour (b) : posons aᵢ = ℓ(eᵢ), dans le groupe additif de K, isomorphe à (ℤ/p)^k. Lire l'existence, c'est dire qu'aucune sous-suite non vide des aᵢ n'est de somme nulle. La constante de Davenport de (ℤ/p)^k vaut k(p − 1) + 1 (Olson 1969 `[de mémoire]`), d'où N ≤ k(p − 1).
3. La borne est atteinte : on répète p − 1 fois chaque vecteur d'une base. Une somme Σ cⱼ eⱼ avec 0 ≤ cⱼ ≤ p − 1, non tous nuls, n'est pas nulle.

**Lemme L2 (lecture exacte non linéaire)** `[élémentaire]`. Sur tout corps, la représentation multilinéaire de OR_N est 1 − ∏(1 − wᵢ). Elle contient le monôme w₁⋯w_N avec le coefficient ±1. Toute lecture polynomiale exacte de ∃ sur N témoins, d'un seul coup, est donc de degré N.

**Conséquence pour N = 2ⁿ témoins** `[Inférence, d'après L1 et L2]`. Lire ∃ sur tous les témoins à la fois ne laisse que trois issues.
- **Linéaire, en caractéristique fixe.** C'est un compte modulo p, comme ⊕P et Mod_p P. Sinon, il faut des éléments de corps de 2ⁿ/(p − 1) coordonnées.
- **Linéaire, en caractéristique nulle ou plus grande que 2ⁿ.** C'est une somme pondérée de témoins, une fonction de comptage du type #P.
- **Exacte et non linéaire.** Le degré vaut 2ⁿ.

C'est la forme exacte du constat de F sur TB, D1 et T2. Elle explique aussi pourquoi l'algèbre de Valiant donne une somme pour analogue de NP (VNP).

**Pourquoi la linéarité voit ∀ et pas ∃** `[Inférence, élémentaire]`. « Toutes les valeurs sont nulles » est l'appartenance à un sous-espace, {0}. Une combinaison linéaire aléatoire la teste avec une erreur bornée. « Une valeur au moins est non nulle » est l'appartenance au *complémentaire* d'un sous-espace. Le lemme L1 montre qu'aucune forme linéaire courte ne la teste. L'arithmétique teste donc à bon marché les conjonctions de contraintes, c'est-à-dire le « pour tout ».

### Épreuve sur les résultats demandés

| Résultat | Que devient ∃ ? | Que devient la somme ? | Relativise ? |
|---|---|---|---|
| Valiant–Vazirani (NP ⊆ RP^⊕P) | remplacé par une parité, après un hachage aléatoire qui isole un témoin | (i), compte modulo 2 | **oui** `[de mémoire]` : la preuve est en boîte noire |
| Toda (PH ⊆ P^#P) | remplacé par des comptes, de proche en proche | (i) | **oui** `[de mémoire]` |
| IP = PSPACE (Shamir ; Lund et coauteurs ; Shen) | **gardé exactement**, variable par variable : ∃x devient 1 − (1 − P(0))(1 − P(1)), ou bien P(0) + P(1) sur ℤ avec un test « non nul ». Le degré reste borné grâce à la linéarisation de Shen, *qui exige l'interaction* | (ii), évaluation hors du cube | non (Fortnow et Sipser) ; algébrise |
| PCP ; MIP = NEXP (Babai, Fortnow et Lund 1991) | **gardé** : le témoin est la preuve, ou la stratégie des prouveurs | sert au **∀** : « toutes les contraintes locales du tableau sont satisfaites » devient une identité polynomiale testée en des points aléatoires `[de mémoire, détail du test]` | non (Fortnow 1994, § 5.1, selon le modèle d'accès) ; MIP = NEXP algébrise (AW, théorème 3.8) |
| PCP de Dinur 2007 | gardé (la preuve) | presque aucune : l'algèbre n'agit que sur un testeur interne de taille constante, objet fini | non selon Fortnow, si ce statut passe à la preuve de Dinur ; la fiche PCP le note non vérifié |
| Williams 2014 (NEXP ⊄ ACC⁰) | gardé : la hiérarchie non déterministe devine, et l'algorithme décide l'existence d'une affectation en évaluant toutes les entrées | des sommes entières (circuits SYM∘AND, produit de matrices rectangulaires) servent à *évaluer*, pas à quantifier | non, et n'algébrise pas (affirmé par l'auteur) |
| MA_EXP ⊄ P/poly | gardé dans Kannan (Σ₂) | (ii), dans P^#P ⊆ MA | non ; algébrise |

**Existe-t-il une technique non relativisante connue qui ne passe pas par une somme ?**
- Le meilleur candidat est la vérifiabilité locale de Cook–Levin (Arora, Impagliazzo et Vazirani), avec le PCP de Dinur qui en est la forme forte. Leur statut dépend du modèle d'accès à l'oracle et reste discuté (Fortnow 1994).
- Les bornes temps-espace pour SAT, par échange d'alternances (Fortnow 2000), gardent ∃ et ∀ explicitement. Elles reposent sur la réduction quasi linéaire et locale de Cook–Levin. Je ne connais pas leur statut face à la relativisation `[de mémoire, non tranché]`.
- La phrase « l'arithmétisation, principale technique infidèle aux oracles » est donc à corriger de deux façons. L'infidélité de l'arithmétisation vient de (ii), pas de (i). Et la localité et l'analyse d'algorithmes (Williams) sont deux autres sources de non-relativisation.

**La somme coûte moins en espace.** D'après la lecture des PDF du 11 décembre, Beals et Thakur montrent que DSPACE et NSPACE sont clos par produit de Cauchy. Le lemme 1 de F met le coût de la somme en temps à Mod_q P. `[Inférence]` La monnaie algébrique n'est donc pas chère en elle-même : elle l'est pour le temps, parce que compter coûte plus que chercher.

### Verdict

**Tient sous une forme plus étroite ; le complément de la fiche est faux.**
- La forme proposée : toute lecture *linéaire* de ∃ sur 2ⁿ témoins calcule un compte. C'est un compte modulo p en caractéristique fixe, à moins d'éléments de corps de taille exponentielle. C'est une somme pondérée du type #P en grande caractéristique (lemme L1). Une lecture exacte non linéaire est de degré 2ⁿ (lemme L2). Ce passage de ∃ à la somme relativise (Valiant–Vazirani, Toda).
- Ce qui est faux : que l'arithmétisation non relativisante remplace ∃. Elle ne relativise pas parce qu'elle prolonge hors du cube. Elle garde ∃ dans IP = PSPACE (variable par variable, avec interaction) et dans le PCP et MIP = NEXP (∃ y est la preuve).
- Ce qui est incomplet : que l'arithmétisation soit la principale technique infidèle. La localité est discutée, et Williams n'algébrise pas.

## L'objet manquant

La fiche le définit ainsi : « une façon de lire la structure locale d'un calcul qui garde le quantificateur existentiel ». La passe ajoute deux conditions : ne pas relativiser, et aboutir dans une branche où un théorème fort s'applique.

**Il est déjà connu sous un autre nom.** Le théorème PCP, et MIP = NEXP, remplissent les trois conditions.
- Ils lisent le tableau de Cook–Levin localement.
- Ils gardent ∃ : la preuve existe, et on n'en compte pas les copies.
- Ils ne relativisent pas, selon Fortnow, dans le modèle d'accès usuel.
- Ils aboutissent dans la théorie des codes (codes de Reed–Muller, tests de bas degré) ou dans les graphes expanseurs (Dinur).

La version axiomatique s'appelle vérifiabilité arithmétique (Impagliazzo, Kabanets et Kolokolova 2009). La version logique, sans arithmétique, est la vérifiabilité locale d'Arora, Impagliazzo et Vazirani 1992. `[de mémoire]` IKK montrent que ce qui se démontre à partir des règles de clôture et de la vérifiabilité arithmétique algébrise, et ne tranche donc pas P contre NP. Les deux sont déjà au carnet sous BIB-07141 et BIB-07038.

**Il est mal posé tel quel.** La condition « garder ∃ » est vide. ∃ est gardé nativement par Fagin (∃SO, même sans ordre), par BORS (fonction de Dehn), par Cook et Reckhow (systèmes de preuve), par le PCP et par IP = PSPACE. La condition « ne pas relativiser » est nécessaire, mais insuffisante : le PCP et MIP = NEXP la remplissent et algébrisent. Enfin, un objet qui donne une égalité de classes contenant NP ne sépare rien.

**Il n'est pas impossible pour une raison simple.** Je ne vois aucun argument court d'impossibilité. Le seul énoncé d'impossibilité qui s'en approche est celui de la barrière : ce qui se déduit des règles de clôture et de la vérifiabilité arithmétique ne tranche pas.

**Forme proposée de l'objet manquant** `[Inférence]`. Le manque est du côté de P, pas du côté de ∃. L'objet cherché est une propriété de la classe P, côté déterministe, qui réunit trois conditions :
1. elle est fausse dans le monde de QBF (P^QBF = PSPACE), même avec un prolongement de bas degré de QBF (non algébrisante) ;
2. elle se lit dans une branche B où elle contraint *tous* les algorithmes polynomiaux, et pas seulement un modèle natif (leçon de la loi 1) ;
3. elle sert à une séparation, et non à une égalité de classes.

Le seul exemple connu de la condition 1 dans une borne inférieure est la lignée de Williams. La propriété y est l'existence d'algorithmes un peu plus rapides que la recherche exhaustive pour analyser une classe de circuits. Les bibliothécaires de la passe pourraient chercher, dans les branches où une notion native du temps *déterministe* existe, une image de P qui ne soit pas une copie de Cobham. C'est la question de Gurevich, une logique pour P sans ordre, et celle d'un « BORS déterministe ».

**Un mot sur l'analogie de Stepanov.** La fiche compare l'objet manquant à la multiplicité chez Stepanov. `[Inférence]` La multiplicité est un outil de la méthode polynomiale. F rappelle que D2 retombe sur Smolensky, que la fiche 03 classe parmi les preuves naturelles. L'analogie pointe donc vers une famille d'outils déjà frappée par deux barrières, et pas vers ce qui manque.

## Ce que la taxonomie des trois lois oublie

Les trois lois découpent les dictionnaires en trois sortes : une instance, une copie, une somme. Quatre sortes connues n'y entrent pas.
- **Infidèle par symétrie** : les logiques sans ordre. Elles donnent des séparations inconditionnelles (Cai, Fürer et Immerman ; Lichter), mais contre des procédés symétriques.
- **Infidèle par modèle natif** : les programmes linéaires étendus, les circuits monotones, les systèmes de preuve algébriques. Elles donnent des bornes inconditionnelles, mais qui ne suivent pas la frontière.
- **Infidèle par l'algorithme** : Williams. C'est la seule source connue de non-algébrisation dans une borne.
- **Infidèle par la localité** : la vérifiabilité de Cook–Levin, et le PCP de Dinur, au statut discuté.

`[Inférence]` La phrase « aucune des trente et une propositions ne le fournit » reste vraie. Mais la conclusion « le vide n'est pas un oubli » dépend d'une taxonomie incomplète.

## Limites

- **Pas de recherche web.** Sont cités de mémoire, et à vérifier : la relativisation de Valiant–Vazirani et de Toda ; le contenu exact d'IKK 2009 et d'Aydınlıoğlu–Bach 2018 ; la construction du monde algébrique d'Aaronson et Wigderson où P = NP ; les résultats de Meyer auf der Heide et de Kane, Lovett et Moran ; la constante de Davenport (Olson 1969) ; le détail du test des contraintes dans MIP = NEXP ; le statut des bornes temps-espace face à la relativisation.
- **Lemmes L1 et L2.** Ils sont démontrés par un seul lecteur et sont à faire relire. Ils sont élémentaires, et presque sûrement connus sous une autre forme.
- **Relativisation des théorèmes de capture.** Elle est inférée, pas lue. Je n'ai pas de source qui fixe l'extension canonique d'une logique par un oracle.
- **Verdicts du PCP.** Ils reprennent le carnet, qui rapporte Fortnow sans relecture. Le passage du statut à la preuve de Dinur n'est pas vérifié.
- **Biais.** Je suis un modèle de la même famille que la direction et que F. J'ai lu la fiche avant de chercher les contre-exemples, ce qui peut m'avoir ancré sur ses catégories.
- **Coût.** Vingt et un appels d’outils, sans sous-agent ; deux petits scripts de contrôle du CSV. Tokens non mesurés. Quatre citations (Cobham 1965, Olson 1969, Meyer auf der Heide 1984, Kane 2018) sont nouvelles : `verifier_bibliographie.py` les signale tant que le CSV d’attente n’est pas importé.

## Sources

Travaux cités ici, avec leur statut dans [la bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-11-passe-l.csv) :
- Baker 1975 ; Arora 1992 ; Fortnow 1994 ; Fortnow 1988 ; Aaronson 2009 ; Impagliazzo 2009 ; Aydınlıoğlu 2018 ; Cobham 1965 ;
- Fagin 1974 ; Immerman 1986 ; Vardi 1982 ; Gurevich 1988 ; Cai 1992 ; Lichter 2023 ; Girard 1998 ; Lafont 2004 ; Bellantoni 1992 ;
- Valiant 1986 ; Toda 1991 ; Shamir 1992 ; Lund 1992 ; Shen 1992 ; Babai 1991 ; Dinur 2007 ; Arora 1998 ; Williams 2014 ; Kannan 1982 ; Fortnow 2000 ;
- Olson 1969 ; Razborov 1987 ; Smolensky 1987 ; Valiant 1979 ;
- Fiorini 2015 ; Rothvoss 2017 ; Razborov 1985 ; Tardos 1988 ; Grigoriev 2001 ; Grigoriev 2001b ; Meyer auf der Heide 1984 ; Kane 2018 ; Cook 1979 ; Birget 2002 ; Beals 1998.
