---
aliases:
  - "Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md"
---

# Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?

Statut — Blocage ouvert, avec une question locale nommée. Cadrage du lead de la route « Accélérer 3-SAT », 7 décembre 2026. Quatre dossiers rendus par quatre agents Claude Opus distincts, lus par le lead ; sections 2.4 et 2.7 du manuscrit d’octobre lues par le lead dans le TeX ; un sondage du lead, non audité ; aucun cycle ouvert, rien au registre.  
Relevé — 2026-12-07  
Mots-clés — 3-SAT, #SAT, ETH, temps sous-exponentiel, garantie polynomiale, déformation, interpolation de Hermite, données de Taylor, conception, mesures entières partagées, horaires, queue binomiale, écart-type, interpolation des signes, parité, minrang, codage d’index, information latérale, rigidité matricielle, isopérimétrie de Hamming, zéros de fonction de partition, méthode de Barvinok, rang de bord, dégénérescence de tenseurs, contraction, antériorité, transformation  
Concepts — barriere, comptage, decision, asymptotique, borne, transfert, coupure, contraction_tensorielle

## Questions et réponses

**Quel ingrédient manque pour passer d’un comptage sous-exponentiel à une garantie polynomiale en la longueur de l’entrée ?** Un schéma dont l’exposant soit de l’ordre de log n sur toute 3-CNF. Les trois schémas connus s’arrêtent vers n/√log n, et pour deux d’entre eux un théorème publié interdit le polynomial dans leur modèle. L’ingrédient est donc hors de ces modèles : il n’est pas un réglage des schémas actuels.

**D’où vient le √log n ?** De l’écart-type d’une pièce lancée Q fois. Pour revenir au compte, la voie par interpolation doit reproduire une alternance de signes sur toute la zone où se concentre un tirage binomial à Q épreuves, zone de largeur √Q. Et Q ne peut pas dépasser l’ordre de log n, parce que les r^{2Q} étiquettes de la construction doivent toutes être portées par des occurrences de la formule.

**Une transformation ouvre-t-elle une voie ?** Une sur trois, et la voie est étroite. Le nombre de mesures partagées entre groupes est le plus petit rang d’une matrice « identité moins M » à support imposé : c’est un minrang, l’objet du codage d’index. Cette lecture n’est publiée nulle part pour cet algorithme, et des théorèmes existants s’y appliquent tels quels. Ils disent d’abord que la queue binomiale du manuscrit est forcée, à une constante près dans l’exposant.

## En mots simples

On remplace un grand calcul par plusieurs calculs plus faciles, faits à côté du point qui nous intéresse, puis on revient au résultat voulu. Chaque calcul d’à côté coupe le problème en groupes ; ce qui passe d’un groupe à l’autre est résumé par quelques nombres partagés. Trois dépenses se disputent le budget : la taille d’un groupe, le nombre de nombres partagés, et la quantité de relevés qu’il faut en chaque point pour revenir. Baisser l’une fait monter les autres. La cause est une largeur : pour revenir, il faut imiter une alternance plus, moins, plus, moins sur toute la plage où tombe presque sûrement le nombre de « pile » d’une pièce lancée plusieurs fois, et cette plage a la largeur d’un écart-type. Il manque soit une façon de resserrer cette plage, soit un tout autre chemin de retour.

## Ce qui manquait

Une borne E(F) = O(log L) sur l’exposant du temps, pour toute 3-CNF F de longueur L. Aucune affirmation du registre ne la porte ; [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427) emploie le solveur comme une boîte de temps T.

**La loi des trois coûts.** Dans la voie par interpolation du manuscrit (OpenAI 2026, section 2), le compte est H(0) pour un polynôme H de degré au plus 3nR. On l’évalue en t = 1, …, Q, avec en chaque point r groupes de variables et au plus 2τn mesures entières partagées, puis on revient à H(0) par interpolation de Hermite. L’exposant vaut, à une constante près :

n · [ (R/Q)·log(2Q/R) + τ·log(2D+1) + 1/r ]

soit les données de Taylor, les mesures, et un groupe. `[formule lue par le bibliothécaire S à travers un résumeur, équation « three-costs » ; les deux contraintes ci-dessous lues par le lead dans le TeX, section 2.7, étapes 2 à 5]`

Deux contraintes lient les paramètres.

1. **La queue binomiale.** Il faut 2·exp(−R²/(8Q)) ≤ τ/(3r). Le manuscrit le dit lui-même : l’écart-type du nombre W de désaccords est d’ordre √Q, et R doit le dépasser nettement. Donc R/Q ≥ c/√Q.
2. **Les étiquettes peuplées.** Les coordonnées auxiliaires sont les étiquettes de B = ([r]×[r])^Q, au nombre de D = r^{2Q}, et la construction exige 12D² ≤ M, où M est le nombre d’occurrences. Donc Q ≤ log₂(M/12)/(4·log₂ r) : Q est d’ordre log n au plus.

Ensemble : R/Q ≥ c/√log n. Le choix du manuscrit (r ≈ √log n/(log log n)², Q ≈ log n/log log n, R ≈ √log n) équilibre alors les trois termes à (log log n)²/√log n. La seconde voie, la contraction récursive de l’annexe, donne n/√log n à densité bornée ; le manuscrit n’explique pas pourquoi elle ne ferait pas mieux `[bibliothécaire S]`.

**L’ingrédient, en une phrase.** Il manque une déformation H_F de degré polynomial, avec H_F(0) = #F, et un retour à H_F(0), tels que l’exposant total soit O(log n) sur les formules expansives ; dans la voie par interpolation, cela demanderait R/Q de l’ordre de (log n)/n, alors que R ≥ c√Q et Q ≤ c′·log n donnent R/Q ≥ c″/√log n.

**Ce que le polynomial demanderait de plus.** La route compte exactement. Une garantie polynomiale donnerait donc le comptage exact en temps polynomial, ce qui est plus fort que P = NP `[Toda 1991, de mémoire du bibliothécaire Z]`. Les cycles 57, 65 et 69 ont cherché une décision moins chère que le compte, sans succès ([C-399](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-399), [C-426](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-426), [C-442](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-442)).

## Témoin

- **Le texte du manuscrit.** La définition de la conception (r, τ, D) et les étapes 1 à 5 de la construction sont dans [OpenAI 2026, TeX figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex), sous-sections « Separating the sum by fixing measurements » et « Constructing the low-degree replacement linear forms ». L’étape 2 pose deux conditions sur une matrice M₀ : elle fixe le noyau de la matrice de mesures C, et M₀[u, w] ≠ 0 seulement si l’ensemble E(u, w) = { t : a_w(t) ≠ d_u(t) } a au plus R − 1 éléments.
- **Trois planchers publiés, chacun dans un modèle déclaré.**
  - Dias 2026, théorème 7.2 : dans le modèle d’évaluation point par point à produit de clauses, un coût n^c impose des composantes de O(log³ n) variables. Théorème 8.3 : sur une 3-CNF aléatoire de densité supérieure à 3, le coût est 2^{Ω(√n)} avec forte probabilité. `[bibliothécaire S, version HTML lue aux trois quarts]`
  - Majdoddin 2026 : pour une classe de contractions « réécrire et fusionner » qui contient la récursion d’Anthropic, l’exposant par bit d’arête est au moins (log₂ K)⁻³, ce qui exclut 2^{n^{1−c}}. `[bibliothécaire T, sections 1 à 3 lues]`
  - Hors modèle : approcher le nombre de solutions est NP-difficile dès que chaque variable a trop d’occurrences (d ≥ 5·2^{k/2} pour les CNF monotones, Bezáková 2016). `[bibliothécaire Z, constante lue par citation]`
- **Sondage du lead, non audité.** Sur tout B, pour r pair, le plus petit rang c de I − M vérifie min ≤ c ≤ maj, où maj est la queue binomiale du manuscrit et min = max |A|·|D| pour deux ensembles de mots à distance de Hamming au moins R. Les deux bornes ont la même forme en R²/Q. À R = 2√Q : log₂(min/D) va de −9,4 à −10,7 et log₂(maj/D) de −4,4 à −5,8, pour r ∈ {2, 4, 8} et Q de 16 à 1 024. À R = √Q, la fraction mesurée reste entre 3 % et 5 % au moins : avec R sous l’écart-type, le terme de mesures dépasse n. [Programme](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-07/sondage_mesures.py) · [Sortie](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-07/sondage_mesures.txt)

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py`, -k 10, index du 7 décembre 2026 à 0 h 27, postérieur à la dernière fiche modifiée) :

- « Comment passer d’un temps sous-exponentiel en nombre de variables à un temps polynomial en la longueur de l’entrée ? » : fiche 11, résolution ETH, concept « Distinguer sous-exponentiel et polynomial », blocage « borne à toute longueur », veille Hirahara 2018, fiches 08, 06 et 22, résolutions MA_EXP et IP = PSPACE.
- « Comment réduire le coût de l’interpolation et du découpage quand chaque groupe de variables coûte encore une énumération exponentielle ? » : fiche 14, résolution ETH, fiches 68, 16, 24, 67 et 17, « garantie, découpage et quota », veille CIKP 2008.
- « Quel outil retrouve la valeur d’un polynôme en zéro sans calculer exactement tous ses coefficients, malgré des annulations de termes signés ? » : fiche 69, familles 159, 196, 004 et 068, blocage « somme signée sans annulation », fiches 67 et 24, résolutions Kakeya et IP = PSPACE.
- « Découper un système dont les contraintes traversent toutes les frontières : quels théorèmes de séparation ou de régularité existent dans d’autres branches ? » : famille 265, « garantie, découpage et quota », dichotomie des CSP, fiches 16 et 63, bibliothèque transversale, blocage « recombiner les blocs », familles 366 et 129.

Recherche par les mots (`memoire.py mots`) : « sous-exponentiel polynomial longueur » rend la fiche 11, la famille 378, la veille CIKP 2008 et dix autres ; « interpolation déformation Taylor », « ETH conception séparation mesures » et « zéros communs équations creuses » ne rendent que la résolution ETH ; « Dias Lima » rend les fiches 14 et 11 ; « Hermite » rend la fiche 69 et la résolution ETH ; « isolation Valiant Vazirani » rend la veille CIKP 2008 ; « auto-réduction » ne rend rien d’utile. `rg` ne trouve dans les fiches ni « minrang », ni « index coding », ni « information latérale », ni « Barvinok », ni « Majdoddin » ; « Lee–Yang » n’apparaît que dans la famille 216, sans rapport.

Catalogue d’outils (`catalogue-outils.csv`, 27 914 lignes) : aucune ligne pour le codage d’index ou le minrang ; « zero-free region » seulement pour la fonction zêta et les fonctions L (Friedlander 2010, Iwaniec 2004) ; le théorème et le lemme de Valiant et Vazirani (Arora 2009, OUT-01662 et OUT-01663) ; rien sur la rigidité matricielle. La carte des transformations par code MSC est un tableau d’effectifs : elle a servi à nommer les sphères, pas à trier. `affirmations.py fragiles` : aucune affirmation fragilisée par ses appuis.

Lues en entier : fiches 11, 14, 66, 67, 68 et 69, la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution ETH]], les [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes de transformation]], la [[3 - Veille OpenAI Math/openai-math-378|famille 378]], la [[4 - Dépôts extérieurs/veille-cikp-2008|veille CIKP 2008]], les blocages [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|borne à toute longueur]] et [[2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation|somme signée]], le [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|cadrage de la route des blocs]], les entrées C-399, C-426, C-442 et C-459 de la mémoire des échecs, les [lectures nécessaires](../../../laboratoire/02_LITERATURE/lectures-necessaires.md), la norme du catalogue, la [liste des 29 travaux antérieurs](../../../laboratoire/02_LITERATURE/eth-deformation-interpolation-travaux-anterieurs.md). Lus en partie : les [ponts des blocages](../../atelier_3d/Ponts%20des%20blocages.md), le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md).

Bilan de cette recherche.

- Le carnet savait que la borne tient à trois facteurs et à un choix conjoint de r, Q et R (résolution ETH), sans la loi qui les lie ni la cause du √log n.
- Il savait que Dias et Lima bornent une forme d’interpolation (fiches 11 et 14), sans leurs théorèmes 7.2 et 8.3, sans ce qui échappe à leur modèle, sans leurs quatre questions ouvertes.
- Il savait que la précision, le choix des contrôles, le recouvrement des feuilles et le support des contributions ne changent pas l’ordre de l’exposant (fiches 66 à 69).
- Il savait qu’un seul bit suffit sous promesse d’isolement, et que ce bit ne paie pas le reste (veille CIKP 2008).
- Il ne savait pas que l’algorithme d’Anthropic est une autre méthode (contraction, récurrence sur des classes), ni qu’un plancher est publié pour cette classe (Majdoddin 2026).
- La route n’avait pas de fiche de blocage, donc aucun pont des blocages. Celle-ci la crée.

## Les transformations examinées

Sans tri a priori. Chacune vise l’un des termes de l’exposant.

| | Sphère d’accueil | Transformation | Théorème importé et hypothèses | Antériorité | Effet sur l’ingrédient |
|---|---|---|---|---|---|
| T1 | Analyse complexe, physique statistique | Remplacer l’interpolation exacte par le prolongement de log H le long d’un domaine sans zéros | Méthode de Barvinok (Barvinok 2016 ; Barvinok 2017 ; Patel 2017) : O(log) coefficients si une bande sans zéros d’épaisseur constante existe | Publiée dans les régimes faciles (Barvinok 2019 ; Moitra 2019 ; Liu 2026b). Fermée au-delà par la difficulté d’approximation (Bezáková 2016) | Aucun pour la décision : coût e^{Ω(n)} |
| T2 | Information (codage d’index), algèbre linéaire (rang à support imposé) | Lire le nombre de mesures partagées comme le minrang d’un graphe d’horaires | Bar-Yossef 2011 : minrang = longueur optimale d’un code d’index linéaire scalaire ; bornes par indépendance et par sous-graphe acyclique ; isopérimétrie de Hamming (Harper 1966 ; Marton 1996) | Non publiée pour cet objet. Seule borne publiée : une ligne de mesure (Dias 2026, section 9) | Montre que la queue binomiale est forcée sur tout B ; laisse ouverts les horaires qui ne peuplent pas tout B |
| T3 | Géométrie algébrique des tenseurs, information quantique | Lire la contraction déformée comme une dégénérescence, et sa largeur comme une dimension de lien de bord | Interpolation de Bini (Bini 1980) ; dimension de lien de bord (Christandl 2020) ; modèle d’Austrin 2017 ; fonctionnelles quantiques | En grande partie occupée par Majdoddin 2026 pour la récursion d’Anthropic. Non publiée pour la déformation d’OpenAI | Plancher déjà publié pour une classe ; porte restante : fusions touchant trois groupes ou plus |

### T1 · Zéros et interpolation de Barvinok

Le polynôme Z_F(z) = Σ_x z^{viol(x)} vaut 2ⁿ en z = 1 et le nombre de solutions en z = 0. L’outil existe : sans zéros dans une bande autour du chemin, quelques coefficients de Taylor de log Z suffisent. Barvinok 2017 traite Σ_x e^{λf(x)} sur le cube booléen pour |λ| petit, donc z proche de 1. Pour les k-CNF à occurrences bornées, des algorithmes déterministes couvrent le régime du lemme local (Moitra 2019 ; Feng 2021 ; He 2023 ; Liu 2026b, annoncé optimal à constante près sous NP ≠ RP). Les zéros en variable d’activité sont étudiés (Galvin 2024 ; Liu 2025 ; Liu 2026).

Deux faits ferment la voie. Une formule sans solution a un zéro en z = 0 : aucune région sans zéros ne contient le point visé. Et décider SAT par une approximation de Z_F en z = 2^{−n−1} demande une bande dont l’épaisseur relative est d’ordre 1/n, d’où e^{Ω(n)} coefficients `[calcul du bibliothécaire Z, non publié]`. La méthode rend une approximation, pas un compte exact. Aucun article trouvé sur les zéros en z de k-SAT ou de MAX-SAT : direction inexplorée, mais bornée par ce qui précède. Le carnet a un précédent de la même forme, où une région sans zéros donne un comptage : la [[2 - Constatations du laboratoire/2026-12-03-resolution-nombres-premiers-sans-zeros|preuve du théorème des nombres premiers]].

### T2 · Mesures partagées, minrang et codage d’index

**La transformation.** L’étape 2 du manuscrit cherche M₀ avec deux propriétés : I − M₀ s’annule sur le noyau de C, et M₀ est portée par les paires (u, w) « proches », celles où l’horaire a de w diffère de l’horaire d de u en moins de R positions. Le plus petit nombre de lignes de C est donc le plus petit rang de I − M sur les matrices M à ce support `[lecture du lead dans le TeX]`. C’est un minrang au sens de Haemers 1979. Bar-Yossef 2011 montre que le minrang est la longueur optimale d’un code d’index linéaire scalaire : un émetteur diffuse des combinaisons, chaque récepteur connaît déjà une partie des données et veut le reste. Ici le récepteur est une occurrence, son information latérale est ce que son groupe lit presque toujours, et la diffusion est la liste des mesures. Sur les rationnels, la lecture est exacte une fois retirées les étiquettes dont la diagonale est libre `[réduction du bibliothécaire I, à faire relire]`.

**Ce que les théorèmes existants donnent tout de suite.** Un ensemble d’étiquettes deux à deux « loin », elles-mêmes comprises, donne un bloc identité dans I − M, donc une borne inférieure sur le rang. Deux ensembles A et D de mots à distance de Hamming au moins R donnent un tel ensemble, A×D. Pour r = 2, on obtient au moins D·exp(−R²/Q)/poly(Q) mesures, contre 2D·exp(−R²/(8Q)) pour la construction du manuscrit. `[Inférence obtenue séparément par le lead et par le bibliothécaire I ; contrôlée par le sondage pour r pair ; non auditée.]` L’inégalité de Marton 1996 dit que cet argument ne peut pas dépasser exp(−R²/Q) `[énoncé de mémoire du bibliothécaire I]`.

Conséquence : aucune matrice M₀, polynôme en W₀ ou non, ne fait mieux qu’une queue de type gaussien sur tout B. La contrainte R ≥ c√Q est donc une propriété du schéma, pas du choix f(W₀). `[Inférence du lead.]` Le même √ apparaît dans l’argument de dimension de Smolensky 1987 pour la parité, et dans la non-rigidité des matrices de Walsh–Hadamard (Alman 2017) : le manuscrit cite ce dernier comme antécédent. Le carnet a la [fiche de la parité hors de AC⁰[p]](2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md).

**Hypothèses à vérifier.**

- L’égalité entre le nombre de mesures et le rang de I − M vaut pour le problème auxiliaire de l’étape 2. Au niveau de la formule, les mesures sont ensuite découpées par groupe et multipliées par h copies : le total est r·h·c.
- La borne inférieure vaut sur tout B. Si les horaires ne peuplent qu’une partie de B, la contrainte Q ≤ c′·log n tombe et le problème devient le minrang d’un sous-graphe, avec des horaires équilibrés en chaque position. Aucun théorème trouvé ne le traite. C’est la forme, dans ce langage, de deux questions ouvertes de Dias 2026 : combler l’écart entre 2^{Ω(√n)} et le coût du manuscrit sur les instances expansives, et borner les groupes à plusieurs lignes de mesure.
- Rang rationnel et rang entier peuvent différer ; les codes vectoriels et non linéaires battent parfois le linéaire scalaire (Lubetzky 2009 ; Alon 2008c). Les mesures du manuscrit sont entières et linéaires : ces écarts ne s’y transportent pas sans examen.

### T3 · Dégénérescences de tenseurs et rang de bord

Compter les solutions, c’est contracter un réseau de tenseurs. Les deux algorithmes contractent une famille déformée et reviennent au point T = 0 : c’est le geste du rang de bord, où un tenseur difficile est limite de tenseurs faciles, et où l’interpolation rend le calcul exact pour un surcoût polynomial en l’ordre d’erreur (Bini 1980, énoncé de mémoire). Christandl 2020 définit la dimension de lien de bord d’un réseau et donne des exemples où elle est strictement plus petite. Avant octobre 2026, aucun gain par déformation n’avait été obtenu sur la contraction d’un problème de comptage difficile (Austrin 2017 couvre les algorithmes de bas rang de bord et donne des planchers dans son modèle).

Le terrain est en grande partie occupé. Majdoddin 2026 range le rang de bord et le rang asymptotique parmi les « méthodes de rang un », donne un plancher d’aplatissement, et prouve des limites pour une classe qui contient la récursion d’Anthropic ; il laisse ouvertes les configurations qui touchent trois groupes ou plus. La lecture « dégénérescence de Bini » de la déformation de Cauchy d’OpenAI n’est publiée nulle part. Les barrières des méthodes de rang (Efremenko 2018 ; Garg 2019) plafonnent les planchers par aplatissement vers 2^{n/2} pour un tenseur d’ordre n : elles ne bloquent pas l’ordre visé, mais la sortie est un scalaire, donc un plancher doit porter sur le modèle de calcul `[analyse du bibliothécaire T, non publiée]`.

Deux faits voisins. Chen 2026 réfute la conjecture de la couverture d’ensembles sans rang asymptotique, à partir du 3-SAT creux sous-exponentiel. Et l’annonce ω = 9/4 ([[3 - Veille OpenAI Math/openai-math-107|famille 107]]) contredirait la conjecture du rang asymptotique `[déduction du bibliothécaire T, publiée nulle part]`.

## Filtre des barrières

Le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md) dit quelles barrières une transformation devra encore affronter ; il ne classe pas. Les trois transformations produisent un algorithme ou un plancher dans un modèle déclaré, pas une séparation de classes.

| Transformation | F1 · oracle | F2 · prolongement | F3 · propriété |
|---|---|---|---|
| T1 · zéros | Sans objet pour un algorithme. Z_F se définit par les clauses, donc par la description | Sans objet : aucune borne de circuits visée. La méthode lit plus que des évaluations : elle lit où sont les zéros | Sans objet |
| T2 · minrang | Sans objet côté algorithme : les horaires sont choisis d’après les clauses. Le plancher porte sur un schéma, pas sur une classe de complexité | Le schéma emploie un prolongement de degré borné précis, H(T), construit sur les clauses et non reçu en boîte noire. Un plancher du schéma ne dit rien d’un autre prolongement | Sans objet : la borne inférieure porte sur le rang d’une matrice à support imposé, pas sur des tables de vérité de petits circuits |
| T3 · rang de bord | Sans objet | Sans objet pour l’algorithme | Un plancher par aplatissements rencontre les barrières des méthodes de rang (Efremenko 2018), distinctes de Razborov et Rudich ; elles ne bloquent pas l’ordre visé `[analyse du bibliothécaire T]` |

Une remarque vaut pour toute la route. Un temps polynomial pour 3-SAT ne peut pas venir d’un argument qui tiendrait avec un oracle arbitraire, ni avec un prolongement quelconque de bas degré : il existe des mondes où P ≠ NP dans les deux cadres ([[1 - Fiches de fond/02-relativisation|fiche 02]], [[1 - Fiches de fond/04-algebrisation|fiche 04]]). L’étape qui y échappe, dans les manuscrits, est celle qui regroupe les variables d’après les clauses. Un cycle doit la conserver.

F4 (portes locales) est sans objet : aucune magnification n’est visée.

## Recommandation

**Avis calibré.** Aucune des trois transformations n’apporte la garantie polynomiale, et deux théorèmes publiés disent que les schémas actuels ne l’apporteront pas par réglage. Le cadrage change autre chose : la route sait maintenant où est la serrure (une largeur d’écart-type et un plafond sur Q) et dans quel langage la décrire.

**Cycle proposé : T2, portée locale.** Énoncé à figer, sans méthode :

> Soient r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q, B = ([r]×[r])^Q et D = r^{2Q}. Pour u = (a_u, d_u) et w = (a_w, d_w) dans B, soit E(u, w) = { t : a_w(t) ≠ d_u(t) }. Soit c(r, Q, R) le plus petit rang de I − M sur les matrices rationnelles M indexées par B telles que M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1. (a) Encadrer c(r, Q, R) : existe-t-il des constantes 0 < κ₁ ≤ κ₂ telles que D·exp(−κ₂R²/Q)/poly(Q) ≤ c ≤ D·exp(−κ₁R²/Q) ? (b) En déduire le plus petit exposant accessible au schéma des étapes 1 à 5 de la section 2.7 quand M₀ est une matrice admissible quelconque et que 12D² ≤ M : reste-t-il n·(log log n)^{O(1)}/√log n ? (c) Dire ce qui subsiste de (a) quand seules les étiquettes de K×K sont employées, K ⊂ [r]^Q étant équilibré en chaque position.

Une réponse correcte se reconnaît : deux bornes démontrées et un plancher, ou une matrice qui bat la queue binomiale.

- **Méthodes pressenties**, à garder dans les notes de direction : minrang et codage d’index, isopérimétrie de Hamming, argument de dimension de Smolensky, rigidité des puissances de Kronecker.
- **Piste** : `pilotage.py piste` avec `--nouvelle`, `--portee locale`, `--direction egalite`, `--methode-de` en citant cette fiche. Protocole 2 : C part de l’énoncé seul, scellé, en parallèle du bibliothécaire ; rédacteur, contradicteur, formaliseur et auditeur sont des agents distincts.
- **Plafond proposé** : neuf appels, soit 1,1 à 1,2 million de tokens d’après le coût mesuré de CYC-0080. Motif : (a) et (b) sont finis et se tranchent par une preuve courte et un calcul exact ; (c) peut rester ouvert sans invalider le cycle.
- **Critère d’arrêt proposé** : arrêter si l’annexe C de Dias 2026 ou les sections 4 et 5 de Majdoddin 2026, non lues, contiennent déjà (a) ; ou si la borne inférieure tombe à l’audit et qu’aucun autre mécanisme n’est nommé.
- **Ce que le cycle ne fera pas** : il ne baissera pas l’exposant. S’il confirme (a) et (b), la ligne « Accélérer 3-SAT » du tableau du carnet gagne une cause démontrée, et la question de réorientation devient (c) : des horaires qui ne peuplent pas tout B.

**Autres choix possibles.** Ouvrir directement sur (c), plus ambitieux et sans théorème d’appui trouvé. Ou n’ouvrir aucun cycle et ficher d’abord Dias 2026 et Majdoddin 2026 en entier.

**Aucun cycle n’est ouvert.** L’ouverture attend l’accord de l’auteur du carnet.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une statistique plus concentrée que la binomiale : une famille d’opérateurs dont le spectre joint n’a que peu de valeurs sur l’espace employé, comme dans un schéma d’association à peu de distances.
- Des horaires qui ne peuplent qu’un sous-ensemble K×K, avec un minrang petit malgré l’équilibre de chaque position : cela lèverait Q ≤ c′·log n.
- Un retour à H(0) qui ne soit pas exact pour tout polynôme de degré borné, comme la récupération « effilée » de l’annexe de contraction, que le modèle de Dias 2026 ne couvre pas.
- Des fusions qui touchent trois groupes ou plus à la fois, la porte laissée par Majdoddin 2026.
- Une décision qui ne passe pas par le compte exact, avec une information qui situe le compte dans un intervalle plus court que le module (condition de réexamen de C-399).
- Familles : algébrisation, spectral · sphère de départ : complexité et algorithmes · sphère visée : information, algèbre, combinatoire et graphes.

## Conditions de réexamen

- Une source donne déjà l’encadrement (a), ou relie les mesures au minrang : T2 devient une fiche de veille.
- Un audit infirme la lecture « nombre de mesures = rang de I − M » ou la borne par A×D.
- Une matrice admissible bat la queue binomiale sur tout B : la contrainte R ≥ c√Q tombe.
- Des horaires sur K×K donnent un exposant sous n/√log n, ou un théorème étend le plancher à tout K équilibré.
- Un travail publié améliore l’exposant du comptage ou borne la voie par contraction d’OpenAI : relire les trois lignes du tableau.

## Lectures appelées

Ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : Dias 2026 en entier (annexe C non lue) ; Majdoddin 2026 en entier (sections 4 et 5 non lues) ; Bar-Yossef 2011 et Haemers 1979 (définitions exactes) ; Golovnev 2018 et Golovnev 2021 ; Alman 2017, Alman 2021 et Kivva 2021 ; Marton 1996 et Harper 1966 ; Smolensky 1987 ; Barvinok 2016, chapitre 2 ; Christandl 2020 ; Austrin 2017 ; les exposés d’O’Donnell 2026 et de Kintali 2026 (PDF seulement : téléchargement à autoriser).

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `11-sat-sous-exponentiel` : « précise ce qui manque à la garantie polynomiale : un exposant en log n, alors que deux contraintes, R ≥ c√Q et Q ≤ c′ log n, tiennent à n/√log n la voie par interpolation de »
- vers `2026-11-29-resolution-eth-par-deformation-et-interpolation` : « précise la loi des trois coûts, la construction des mesures par horaires et interpolation des signes, et la cause du √log n, un écart-type binomial, laissées en résumé dans »
- vers `14-limites-compression` : « complète la lecture de Dias et Lima par leurs théorèmes 7.2 et 8.3, ce qui échappe à leur modèle et leurs quatre questions ouvertes, résumés en une phrase dans »
- vers `openai-math-378/README` : « précise que l’algorithme d’Anthropic est une contraction par classes et non la méthode des conceptions, et qu’un plancher publié borne cette classe, ce que ne disait pas »
- vers `69-existence-et-annulations-dans-la-contraction` : « relie la pause de la contraction aux limites publiées depuis pour une classe de fusions, et à la porte des fusions à trois groupes, absentes de »
- vers `2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes` : « rapproche le √log n du comptage de 3-SAT du degré qu’il faut pour imiter la parité : même écart-type binomial, même argument de dimension que dans »
- vers `2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct` : « rapproche les mesures partagées entre groupes des relations d’interface entre blocs : deux rangs à travers une coupure, le second étudié dans »
- vers `2026-12-03-resolution-nombres-premiers-sans-zeros` : « compare deux emplois d’une région sans zéros pour compter : ici elle manque au point visé, alors qu’elle porte la preuve analytique rappelée dans »
- vers `veille-cikp-2008/README` : « s’appuie sur le constat qu’un seul bit sous promesse d’isolement ne paie pas le reste du calcul, établi dans »

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, nommé l’ingrédient, lu deux sections du manuscrit, écrit le sondage et cette fiche. Quatre bibliothécaires distincts (agents Claude Opus, contextes neufs, web seul, aucun fichier du projet) : S pour les lois du manuscrit, Dias et Lima et l’algorithme d’Anthropic ; Z pour les zéros ; I pour le minrang et la rigidité ; T pour les tenseurs. Aucun contradicteur ni auditeur : rien ici n’a le statut d’un résultat de cycle.
- **Coûts mesurés.** S : 100 399 tokens, 15 appels d’outils, 5 min 16 s. Z : 114 551 tokens, 35 appels, 4 min 57 s. I : 110 116 tokens, 31 appels, 4 min 04 s. T : 129 403 tokens, 49 appels, 5 min 49 s. Total des quatre : 454 469 tokens. La consommation de la session du lead n’est pas mesurée. Sondage : moins d’une seconde de calcul.
- **Une même famille de modèles** a produit les quatre dossiers, le sondage et la fiche : biais commun possible. La borne par A×D a été trouvée deux fois, par le lead et par I, mais I avait reçu l’objet déjà posé en termes de rang.
- **Accès.** Aucun téléchargement, aucune donnée du projet dans une requête, aucun code tiers exécuté. S a ouvert 10 pages et lancé 3 recherches ; Z, 10 pages et 24 recherches ; I, 12 pages et 15 recherches ; T, 22 pages et 26 recherches. Le lead a ouvert une page, le TeX public du manuscrit.

## Non vérifié

- Le bibliothécaire S a lu le manuscrit à travers un outil qui résume : la formule des trois coûts, les lemmes de paramètres et toute l’annexe de contraction sont à relire ligne à ligne avant de figer un énoncé. Le lead n’a relu que les sous-sections 2.4 et 2.7.
- Énoncés donnés de mémoire : Bar-Yossef 2011, Haemers 1979, Blasiak 2013, Harper 1966, Marton 1996, Smolensky 1987, Bini 1980, Stockmeyer 1983, Toda 1991, Sly 2010, Sly 2014, Galanis 2016, Shearer 1985.
- Le lemme du livre de Barvinok sur la bande sans zéros, connu par une synthèse secondaire ; la constante 5·2^{k/2}, lue par citation.
- Non lus : l’annexe C de Dias 2026, les sections 4 et 5 de Majdoddin 2026, le texte de Liu 2026b, les exposés d’O’Donnell 2026 et de Kintali 2026, le corps de l’article d’Anthropic, les commentaires des billets.
- Lieux de publication incertains : Björklund 2023 et Pratt 2023 à STOC 2024, Björklund 2024 à SODA 2025, Austrin 2017 à ITCS 2019, Garg 2019.
- Déductions des agents et du lead, publiées nulle part : la réduction du problème au minrang d’un sous-graphe, la borne par A×D et sa conséquence, le coût e^{Ω(n)} de la décision par les zéros, la portée des barrières de rang, le lien entre ω = 9/4 et la conjecture du rang asymptotique.
- Titres seulement, non ouverts : arXiv:2611.00994, arXiv:2611.01774, arXiv:2611.01884, arXiv:2607.01671.

## Corrections

- **7 décembre 2026 au soir, lead de la route.** Le cycle proposé ici a eu lieu : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|CYC-0089]], clos au niveau 3. Il démontre que la queue binomiale est forcée pour toute matrice et que l’exposant du schéma est optimal à une constante près dans son modèle ; la question des horaires qui ne peuplent pas toutes les étiquettes reste ouverte (C-510). Les sources marquées « non lues » dans cette fiche (exposés d’O’Donnell 2026 et de Kintali 2026, sections 4 et 5 de Majdoddin 2026) et l’original de Bar-Yossef 2011 ont été lus depuis, après téléchargement autorisé : aucune ne contient la borne ([dossier P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md)). La borne par ensembles indépendants A × D de la section T2 est dépassée par la borne par ensemble acyclique du cycle.

## Sources

Statuts : `[lu]` page ouverte (résumé, notice ou texte partiel), `[résumé seulement]` notice ou extrait de recherche, `[de mémoire]` non ouvert. Le détail par travail est dans [la bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-07-route-3sat.csv) et dans les quatre dossiers.

- **Les algorithmes et leurs limites.** OpenAI 2026 `[lu : sous-sections 2.4 et 2.7 par le lead ; le reste par résumeur]` ; Claude 2026 `[lu : README]` ; Dias 2026 `[lu : HTML, sauf l’annexe C]` ; Majdoddin 2026 `[lu : sections 1 à 3]` ; Vandenbroek 2026 `[lu : notice]` ; Strassle 2026 `[lu : résumé]` ; Fortnow 2026 `[lu]` ; Paturi 2026 `[lu]` ; O’Donnell 2026 et Kintali 2026 `[non lus]` ; Chen 2026 `[lu : notice]` ; Zhou 2026 `[lu : notice]` ; Jiang 2026 et Kutzkov 2026 `[cités par le manuscrit, non lus]`.
- **Zéros et comptage approché.** Barvinok 2016 `[résumé seulement]` ; Barvinok 2017 `[lu : résumé]` ; Barvinok 2019 `[lu : résumé]` ; Patel 2017 `[résumé seulement]` ; Bencs 2025 et Bencs 2025b `[résumé]` ; Galvin 2024 `[lu : résumé]` ; Zhang 2023 `[résumé seulement]` ; Liu 2025 `[lu : résumé]` ; Liu 2026 `[lu : résumé et texte partiel]` ; Moitra 2019, Feng 2021, Jain 2021, He 2023 `[résumé seulement]` ; Wang 2023 `[lu : résumé]` ; Liu 2026b `[lu : résumé]` ; Achlioptas 2026 `[lu : résumé]` ; Mann 2025 `[lu : résumé]` ; Bezáková 2016 `[lu : résumé]` ; Bezáková 2018 `[lu : résumé]` ; Liu 2019 `[lu : résumé]` ; Regts 2023 `[lu : résumé]` ; Peters 2026 `[résumé seulement]` ; Yao 2022 `[lu : résumé]` ; Galanis 2021 et Montanari 2007 `[résumé seulement]` ; Sly 2010, Sly 2014, Galanis 2016, Stockmeyer 1983, Toda 1991, Shearer 1985 `[de mémoire]`.
- **Minrang, codage d’index, rigidité.** Bar-Yossef 2011 `[résumé seulement]` ; Haemers 1979 `[de mémoire]` ; Lubetzky 2009 `[lu : résumé]` ; Alon 2008c `[résumé seulement]` ; Blasiak 2013 `[de mémoire]` ; Golovnev 2021 `[lu : résumé]` ; Haviv 2019 et Haviv 2018b `[résumé seulement]` ; Golovnev 2018 `[résumé seulement]` ; Codenotti 2000 `[notice]` ; Alman 2017 `[lu : résumé]` ; Dvir 2019 et Dvir 2020 `[résumé seulement]` ; Alman 2021 `[lu : résumé]` ; Kivva 2021 `[résumé seulement]` ; Alman 2025 `[lu : résumé]` ; Alman 2026 `[lu : résumé]` ; Smolensky 1987 `[notice ; énoncé de mémoire]` ; Harper 1966 `[de mémoire]` ; Marton 1996 `[notice]`.
- **Tenseurs.** Björklund 2023 `[lu : notice]` ; Pratt 2023 `[lu : notice]` ; Björklund 2024 `[résumé seulement]` ; Kaski 2024 `[résumé seulement]` ; Alman 2026b `[lu : notice]` ; Alman 2026c `[lu : notice]` ; Bini 1980 `[résumé seulement]` ; Bini 1979 `[de mémoire]` ; Christandl 2020 `[lu : notice]` ; Christandl 2021 `[résumé seulement]` ; Markov 2008, O’Gorman 2019, Biamonte 2015, Dudek 2019, Kourtis 2019 `[résumé seulement]` ; Austrin 2017 `[lu : notice]` ; Vrana 2026 et Doğan 2026 `[lu : notice]` ; Landsberg 2025 `[résumé seulement]` ; Buczyńska 2021 `[lu : notice]` ; Efremenko 2018 et Garg 2019 `[résumé seulement]`.

## Pièces

[[1 - Fiches de fond/11-sat-sous-exponentiel|Fiche 11]] · [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|Résolution ETH]] · [[1 - Fiches de fond/14-limites-compression|Fiche 14]] · [[1 - Fiches de fond/66-precision-decision-compteur-de-zeros|Fiches 66]], [[1 - Fiches de fond/67-selection-deterministe-des-controles|67]], [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement|68]] et [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|69]] · [Mémoire des échecs, C-399, C-426 et C-442](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) · Dossiers [S](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/S-lois-du-manuscrit.md), [Z](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/Z-zeros-et-interpolation.md), [I](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/I-minrang-et-rigidite.md) et [T](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md) · [Sondage](../../../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-07) · [Bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-07-route-3sat.csv)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Préserver les annulations pendant une contraction tensorielle|Préserver les annulations pendant une contraction tensorielle]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md`](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md)
