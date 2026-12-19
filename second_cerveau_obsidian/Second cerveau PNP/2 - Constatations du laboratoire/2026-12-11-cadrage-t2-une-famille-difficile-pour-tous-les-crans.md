---
aliases:
  - "Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md"
---

# Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales

Statut — Fiche de cadrage, écrite par le lead de la route « Montrer qu'une réfutation est longue » le 11 décembre 2026, à la demande de l'auteur du carnet (« Oui, cadre T2 »). Aucun cycle n'est ouvert. Rien n'est audité ni inscrit au registre.
- Lus en entier : Santhanam et Tzameret 2021, et Lu, Santhanam et Tzameret 2025 (fiches du 11 décembre).
- Lu dans l'extraction locale : le chapitre 19 de Krajíček 2019.
- Antériorité : contrôle fait par un bibliothécaire (agent Claude Opus, contexte neuf) sur des pages de résumé, sans PDF. Trois résumés décisifs ont été relus par un second agent. Ces sources sont marquées `[résumé seulement]`.  

Relevé — 2026-12-11  
Mots-clés — générateurs de complexité des preuves, formules τ, Nisan–Wigderson, générateur à gadget, générateur linéaire, conjecture de Razborov, principe du rang, principe du rang faible, principe du rang tensoriel, rang limite, tenseur W, principe des tiroirs, PCR, Sherali–Adams, sommes de carrés, AC⁰[p]-Frege, IPS de profondeur constante, formules diagonales, formules itérées, réflexion, barrière de Pich et Santhanam, évitement d'image, NP contre coNP, pivot  
Concepts — barriere, borne, transfert, verification, recherche  
Repasse — 2026-12-11, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Que cherche cette transformation ?** Une famille de tautologies qui reste difficile quand le système de preuve monte d'un cran. Le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] en faisait la seconde moitié de l'ingrédient manquant. Toutes les familles déjà bornées en profondeur bornée ont des preuves Frege courtes. Il faut donc des candidats qui n'en ont pas de connues, et une raison de croire qu'ils sont durs partout.

**Qu'a changé la lecture du 11 décembre ?** Deux choses.
- La carte compte quatre cases : les générateurs, la réflexion, les bornes de circuits et les formules diagonales. Des réductions publiées relient ces cases entre elles.
- Le front s'est déplacé en 2026 vers le **principe du rang** : une matrice de rang m ne s'écrit pas XY avec un rang intermédiaire n < m. Garlík, Gryaznov, Ren et Tzameret (STOC 2026) le présentent comme une généralisation algébrique du principe des tiroirs faible. Il donne des bornes là où le principe des tiroirs n'en donne pas : des générateurs pour PCR sur 𝔽₂ et pour Sherali–Adams. Pour p premier impair, il suffit à dériver les bornes AC⁰[p] dans la théorie qui correspond à cette classe. Garlík, Gryaznov, Lu, Santhanam et Tzameret (LICS 2026) relient la version tensorielle aux formules diagonales de Lu, Santhanam et Tzameret.

**Quel premier pas cette fiche propose-t-elle ?**
- **Étape 0, des lectures.** Elles sont obligatoires avant tout cycle, parce que le terrain a bougé : Garlík 2026a et 2026b, Kunisky 2026, Khaniki 2022 et Pich 2019.
- **Étape 1, un test calculable à choisir** entre deux questions, comparées plus bas sur les critères du protocole :
  - **(a)** éprouver le théorème annoncé par Xie (2026, non relu par des pairs), qui dit que le degré du Nullstellensatz ne voit pas le rang limite ;
  - **(b)** chercher une borne de taille pour le principe du rang en caractéristique impaire, où aucune n'a été trouvée.

## En mots simples

Le bateau des cycles 87 et 91 a appris à mesurer une baie : le degré des preuves pour une famille de graphes. T2 cherche autre chose, une île qu'aucun bateau ne peut contourner, quel que soit son moteur.

Les cartographes connaissent quatre sortes d'îles candidates.
- Les générateurs : « ce mot n'est pas une sortie de cette machine ».
- La réflexion : « ce système ne ment pas ».
- Les bornes de circuits : « cette fonction n'a pas de petit circuit ».
- Les formules diagonales : « cette formule n'a pas de preuve courte ».

En 2026, une cinquième pièce relie plusieurs d'entre elles. C'est le principe du rang, qui dit qu'on ne fait pas passer une matrice de grand rang par un goulot plus étroit. On démontre qu'il est dur pour des moteurs moyens. S'il l'était pour un moteur un peu plus fort (les preuves algébriques de profondeur constante), les formules diagonales deviendraient des îles véritables pour AC⁰[p]-Frege. Ce serait la première borne connue pour ce système.

## Ce qui manquait

- **L'ingrédient du 6 décembre.** C'est une famille sans preuve Frege courte connue, doublée d'une borne qui ne baisse pas d'un cran à l'autre (témoins 1 et 2 du [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage]]).
- **Où s'arrêtent les générateurs connus.** Ils s'arrêtent là où s'arrête le principe des tiroirs. Le générateur à gadget du lemme 19.4.7 de Krajíček 2019 est difficile pour AC⁰-Frege et pour PC. La raison : ces systèmes ne réfutent pas en taille sous-exponentielle que v est le graphe d'une bijection entre [k] et [k + 1] (lu dans l'extraction locale, p. 431). Le générateur de Nisan et Wigderson est difficile pour la résolution, PC et PCR (Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004), puis pour R(log log) (Razborov 2015). Khaniki 2022 en démontre une forme pour AC⁰-Frege `[résumé seulement]`.
- **Le premier cran au-dessus.** AC⁰[p]-Frege : aucune borne superpolynomiale n'y est connue, même pour le principe des tiroirs, et aucun générateur n'y est démontré difficile. Le bibliothécaire n'en a trouvé aucun, ce qui reste une absence de preuve.
- **Deux problèmes ouverts du chapitre 19.**
  - Le générateur linéaire creux (lemme 19.4.4, difficile pour la résolution) est-il difficile pour AC⁰-Frege ? C'est le problème 19.4.5, p. 429. Une réponse positive rendrait difficiles pour ce système les CNF aléatoires d'une largeur constante. Le bibliothécaire n'a trouvé aucune solution.
  - La conjecture de Razborov : Nisan–Wigderson avec les paramètres de Nisan et Wigderson est difficile pour Frege étendu (p. 438).

`[Inférence]` Le lien avec nos cycles : les formules de Tseitin sont les formules τ de l'application linéaire associée à un graphe, mais cette application raccourcit l'entrée au lieu de l'allonger (Krajíček 2019, p. 437). Le cycle 91 a ramené la 3-coloration des Mycielski généralisés à Tseitin en caractéristique impaire ([[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|pont]]). Nos familles sont donc des formules τ « qui raccourcissent ». Ce sont les cousines des générateurs, pas des générateurs.

## La transformation T2

### La carte à quatre cases et ses ponts

| Case | Énoncé type | Pont publié vers une autre case | Plus fort système battu, d'après les sources |
|---|---|---|---|
| Générateurs | « b n'est pas dans l'image de g » | Le lemme 19.4.1 : g est difficile pour tous les systèmes si et seulement si son image rencontre tout ensemble NP infini. L'évitement d'image (Korten 2021 ; Ren, Santhanam et Wang 2022) en est la face algorithmique `[résumé seulement]` | AC⁰-Frege (Khaniki 2022) ; PCR sur 𝔽₂ et Sherali–Adams, avec un bon étirement (Garlík 2026a) |
| Bornes de circuits | « f n'a pas de circuit de taille s » | Razborov 2015 ramène les générateurs itérés à ces formules ; Garlík 2026a montre que PCR sur 𝔽₂ ne prouve pas brièvement ces bornes | PCR sur 𝔽₂ |
| Réflexion | « le système est correct » | Le moteur de la dichotomie de Santhanam et Tzameret (lemme 4.4) | sans objet : elle sert d'outil, pas de cible |
| Formules diagonales | « φ n'a pas de preuve courte » | La difficulté du principe du rang tensoriel pour IPS de profondeur constante rendrait insatisfiables les formules de Lu, Santhanam et Tzameret (Garlík 2026b) | AC⁰[p]-Frege, sans condition, mais sans savoir si ce sont des tautologies |

### Le pivot : le principe du rang

- **Énoncé** (Garlík 2026a, résumé relu). Pour X de taille m×n et Y de taille n×m symboliques, l'équation XY = A est insatisfaisable si m > n et rang A > n.
  - Ils obtiennent des bornes exponentielles de taille dans PCR sur 𝔽₂ pour trois codages, dont le codage « bamboo-tree ».
  - Le codage CNF « bamboo-tree » est un générateur pour Sherali–Adams, par une pseudo-espérance propre au rang et incompatible avec le principe des tiroirs faible.
  - Le principe est nécessaire pour prouver des bornes NC². Pour p premier impair, il suffit dans la théorie de AC⁰[p] à dériver les bornes AC⁰[p].
- **Version tensorielle** (Garlík 2026b, LICS 2026, `[résumé seulement]`).
  - Les arguments par la méthode du rang (Limaye, Srinivasan et Tavenas ; Forbes) se formalisent dans VNC².
  - PCR ne prouve efficacement aucune borne superpolynomiale de circuits algébriques.
  - Le principe du rang tensoriel est difficile pour PCR.
  - S'il l'est aussi pour IPS de profondeur constante, IPS de profondeur constante ne prouve pas efficacement les bornes de profondeur constante.
- **Degré.** Sur ℝ, la version XYᵀ = A, avec des matrices n×r et rang A > r, demande en sommes de carrés un degré **exactement 2r + 2** (Kunisky 2026, résumé relu). « Un inverse à droite est un inverse à gauche » demande exactement le degré 2n + 2. Galesi 2023 : PC ne fait pas d'algèbre linéaire élémentaire en degré sous-linéaire, sur tout corps `[résumé seulement]`.
- **Lecture `[Inférence]`.** Le principe du rang est un principe des tiroirs « linéarisé ». En le substituant par les variables d'une affectation des pigeons, on retrouve le principe des tiroirs fonctionnel. C'est pourquoi il hérite des bornes de ce dernier et peut aller plus loin. Pour sortir vraiment du principe des tiroirs, il faut des matrices ou des tenseurs non diagonaux.

### Ce qui reste ouvert, d'après les sources trouvées

1. Aucune borne de **taille** n'est connue pour le principe du rang sur ℚ ni sur 𝔽_p impair. Garlík 2026a travaille sur 𝔽₂. Or c'est en caractéristique impaire que le principe sert les bornes AC⁰[p].
2. La difficulté du principe du rang tensoriel pour **IPS de profondeur constante**. Elle fermerait le pari de Lu, Santhanam et Tzameret.
3. Le rôle du **rang limite**. Un tenseur peut être limite de tenseurs de rang n sans être de rang n : c'est le cas de W, de rang 3 et de rang limite 2, d'après le bibliothécaire `[moteur, à vérifier]`. Une preuve algébrique doit alors réfuter une décomposition « presque » possible. Xie 2026 (arXiv:2611.02186, catégories cs.AI et math.HO, programme d'exploration humain–IA, non relu par des pairs) annonce un théorème exact. Pour tout tenseur complexe d'ordre n ≥ 2 et de rang > 2, le degré minimal d'un certificat du Nullstellensatz des équations de décomposition en deux termes vaut 3n. Cela inclut une famille infinie dont tous les aplatissements sont de rang au plus 2. Si c'est juste, le degré est aveugle au rang limite.

## Deux questions candidates pour le premier cycle (à figer)

> **(a) Éprouver le degré 3n.** Pour les tenseurs d'ordre 2, 3 et 4 de rang > 2, comparer le degré minimal d'un certificat du Nullstellensatz des équations de décomposition en deux termes, sur ℚ et sur 𝔽_p pour quelques premiers p, à la valeur 3n annoncée par Xie 2026. Comparer un tenseur dont un aplatissement est de rang 3 (le tenseur unité d'ordre 3 en dimension 3) et un tenseur dont tous les aplatissements sont de rang 2 (le tenseur W).

> **(b) Le principe du rang en caractéristique impaire.** Le principe du rang XY = A a-t-il des réfutations PCR de taille polynomiale sur 𝔽_p, pour un premier p impair, avec m > n et rang A > n ? Si non, quelle borne inférieure de taille ?

`[Inférence]` Contrôle de cohérence de (a) : à l'ordre 2, la valeur 3n = 6 coïncide avec le degré 2r + 2 = 6 que Kunisky 2026 donne en sommes de carrés pour r = 2. Le système de Kunisky diffère (sommes de carrés sur ℝ, variante XYᵀ = A), ce qui reste à confronter.

Selon le protocole 2, les méthodes pressenties restent dans les notes de la direction et ne figurent pas dans l'énoncé. C part de l'énoncé seul.

## Ce que le carnet savait déjà

Index par le sens reconstruit le 11 décembre 2026 à 14 h 40. Il contient les deux fiches de lecture du jour. Requêtes `mots_sens.py -k 10` :
- « générateur de complexité des preuves : tautologies qui disent qu'un mot est hors de l'image d'une fonction qui allonge, Nisan–Wigderson, conjecture de Razborov » : section T2 du [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] au rang 1, puis les deux fiches du 11 décembre, [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|prouver une absence]], [[1 - Fiches de fond/09-complexite-preuves|fiche 09]], [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]], MA_EXP, IP = PSPACE et Williams.
- « tautologies qui expriment une borne inférieure de circuits, table de vérité, indémontrabilité des bornes dans Frege étendu » : les fiches du 11 décembre, le blocage du 6 décembre, clique monotone, [[1 - Fiches de fond/07-magnification|magnification]], [[1 - Fiches de fond/03-preuves-naturelles|preuves naturelles]] et Kneser.
- « principe de réflexion et cohérence d'un système de preuve propositionnel, un système prouve-t-il ses propres bornes » : les mêmes, plus les fiches 09 et 10.
- « famille de tautologies sans preuve Frege courte connue, candidat pour séparer NP et coNP » : fiche 09, les fiches du 11 décembre, le blocage, Kneser, magnification et le [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|cadrage T1]].
- « rang tensoriel et rang limite d'un tenseur, multiplication des matrices, Strassen, variétés sécantes » : les familles de veille 107, 379 et 135, la piste T3 de la [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|route 3-SAT]] (dégénérescences de tenseurs et rang de bord) et son [dossier d'antériorité](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md), puis les [[1 - Fiches de fond/16-coupures-affines|coupures affines]].
- « principe du rang : une matrice de rang m ne s'écrit pas XY avec n < m, principe des tiroirs, identités matricielles en complexité des preuves » : fiche 10, famille 239, le blocage du 6 décembre et la fiche de Lu et coauteurs. Aucune fiche sur le principe du rang.

Lus pour ce cadrage : le cadrage T1 en entier ; le blocage du 6 décembre en entier ; la fiche 09 jusqu'à « Incidence » ; les questions de la fiche du pont vers Tseitin ; la piste T3 de la route 3-SAT et les titres de son dossier ; le catalogue des outils, lignes OUT-20700 à OUT-20770 (Krajíček 2019, chapitre 19).

`affirmations.py fragiles` n'a pas été relancé : la fiche n'inscrit aucune affirmation.

**Bilan.** Le carnet avait les générateurs par résumé, la carte des quatre cases depuis ce matin et le rang de bord par la route 3-SAT. Il n'avait rien sur le principe du rang ni sur les résultats de 2026 qui en font le pivot. La bibliographie connaissait déjà les notices de Khaniki 2022, Razborov 2015, Alekhnovich 2004, Pich 2019, Pich 2023, Korten 2021, Ren 2022, Govindasamy 2022, Elbaz 2025 et Hakoniemi 2024.

## Antériorité

Contrôle du 11 décembre 2026 (bibliothécaire, 25 requêtes, pages de résumé seulement). Les points décisifs sont rapportés plus haut. Compléments :
- **Soltys et Urquhart 2004** réduisent le principe des tiroirs à des identités matricielles sur 𝔽₂, comme PQ = I ⊃ QP = I. Ces identités exigent donc une taille exponentielle en Frege de profondeur bornée `[résumé seulement]`. Le système visé est la profondeur bornée, pas un système algébrique.
- **Krajíček 2009** construit le premier générateur à gadget, difficile là où le principe des tiroirs l'est. Krajíček 2024 en fait le candidat pour tous les systèmes, et un livre lui est consacré (Krajíček 2025) `[résumé seulement]`. Il n'y a pas de lien avec le rang.
- **IPS de profondeur constante.** Govindasamy 2022 (caractéristique 0) et Elbaz 2025 (corps finis) bornent une instance de type somme de sous-ensembles en IPS multilinéaire de profondeur constante. Hakoniemi 2024 montre que la méthode fonctionnelle ne donne pas de borne pour des CNF difficiles. Aucun ne traite le principe des tiroirs ni le principe du rang `[résumé seulement]`.
- **Voisins de 2026 pour AC⁰[p]-Frege**, signalés et non lus : Krajíček 2026c (pseudo-solutions), Pang 2026 (relation entre degré et taille), Conneryd 2026 (profondeur 2 et CNF aléatoires).
- **Pich 2019 (barrière).** Les systèmes de preuve ne montrent pas efficacement que les tables de vérité de fonctions aléatoires n'ont pas de preuves non uniformes de difficulté de taille polynomiale. Sous une conjecture de Rudich, il en va de même pour les k-CNF aléatoires de densité linéaire `[résumé seulement]`.
- **Pich 2023.** P ≠ NP découlerait de bornes pour Frege étendu sur des formules de bornes de circuits, avec deux hypothèses de démontrabilité dans S¹₂ `[résumé seulement]`.

## Comparaison des deux questions (critères du protocole)

| Critère | (a) Éprouver le degré 3n | (b) Rang en caractéristique impaire |
|---|---|---|
| Pertinence | Dit si le degré peut voir le rang limite, donc si le premier barreau du principe tensoriel se mesure en degré | Vise la caractéristique où le principe sert les bornes AC⁰[p] |
| Nouveauté | Vérifier un résultat non relu ; un démenti serait un apport | Ouvert d'après les sources trouvées |
| Faisabilité | Calcul exact. Ordre 3 en dimension 2 avec deux termes : 12 variables ; au degré 9, environ 3·10⁵ monômes. Faisable modulo p | Théorème de taille, sans calcul exact possible au-delà des tout petits cas |
| Vérifiabilité | Un certificat se vérifie mécaniquement ; un énoncé Lean est possible au degré fixé | Preuve longue ; Lean hors de portée à court terme |

Les deux questions ne sont pas classées par leur proximité avec P contre NP. **Recommandation du lead** : l'étape 0, puis (a) comme premier cycle court. (b) n'est ouverte qu'après la lecture de Garlík 2026a, qui dira si la méthode sur 𝔽₂ se transporte.

## Rapport aux barrières

- **Le test (a)** : relativisation, preuves naturelles et algébrisation sont sans objet. C'est un degré, sur une famille, dans un seul système.
- **T2 en grand.**
  - *Preuves naturelles* : soumis. Pich 2019 est l'analogue démontré pour la complexité des preuves, pour les tables de vérité aléatoires et, sous la conjecture de Rudich, pour les k-CNF aléatoires.
  - *Relativisation* : non analysé.
  - *Algébrisation* : non analysé.
  - `[Inférence]` Garlík 2026b est un résultat de type barrière dans l'autre sens. Il montre que les méthodes du rang se formalisent dans VNC², et que PCR ne prouve pas les bornes de circuits algébriques. Une borne par le principe du rang contre IPS de profondeur constante devrait sortir de ce que VNC² formalise. C'est à examiner à la lecture.

## Décision de recherche

- **Si la piste réussit, quelle décision change ?**
  - Si (a) confirme le degré 3n : le degré est aveugle au rang limite. On cesse de mesurer le principe tensoriel en degré et l'on passe à la taille, avec (b) et la lecture de Garlík 2026b.
  - Si (a) le dément : on tient un phénomène nouveau, une sensibilité du degré au rang limite. On ouvre la question de son comportement en dimension croissante.
- **Quel résultat nous ferait prendre une autre direction ?**
  - Les lectures de l'étape 0 montrent que (a) et (b) sont déjà traités : T2 redevient une lecture, et la route revient à la conjecture C du cycle 91 (G_{4,4} au degré 7).
  - Le degré 3n tient, et (b) se révèle hors de portée : on garde T2 comme carte et l'on inscrit le manque, une méthode de taille en caractéristique impaire, dans la liste des lectures.

## Mise en œuvre proposée

- **Déclaration.** `pilotage.py piste --nouvelle`, avec `--direction` « T2 : principe du rang et rang limite » et `--methode-de` citant cette fiche. Elle se fait après l'accord de l'auteur et l'étape 0.
- **Étape 0, cinq lectures.**
  - Garlík 2026a (arXiv:2608.08760), Garlík 2026b (arXiv:2610.33938), Kunisky 2026 (arXiv:2611.05250) et Khaniki 2022 (ECCC TR22-023) : accès gratuit.
  - Pich 2019 : gratuit sur ORA.
  - Les PDF demandent l'accord de l'auteur pour le téléchargement.
- **Plafond proposé pour (a).** 7 appels d'agents (bibliothécaire, A, B, C, rédacteur, contradicteur, auditeur), environ 0,8 million de tokens. Le coût réel sera mesuré au bilan. Le solveur exact modulo p des cycles 87 et 91 se réutilise.

## Conditions de réexamen

- Une version relue de Xie 2026, ou un autre article, établit ou dément le degré 3n : (a) devient une lecture.
- Un générateur reçoit une borne contre AC⁰[p]-Frege : T2 change de nature et devient prioritaire.
- Garlík 2026a contient déjà la caractéristique impaire : (b) devient une lecture.

## Familles et sphères

- Familles : construction, algébrisation · sphère de départ : logique et preuve · sphère visée : algèbre (rang, rang tensoriel et rang limite), géométrie et topologie (variétés sécantes)

## Non vérifié

- Le rang 3 de W sur tout corps, son rang limite 2 sur un corps infini, et les rangs de la multiplication dans k[t]/(t^m) et de la multiplication 2×2 sur tout corps. Le bibliothécaire les tient d'extraits ou de mémoire.
- La borne de degré PC d'au moins r/2 + 1 pour le principe du rang faible, sur tout corps, attribuée à Galesi 2023 par un extrait de moteur seulement.
- Tout ce qui vient de Garlík 2026b, Krajíček 2026c, Pang 2026 et Conneryd 2026, lus par résumé ou par moteur.
- Il existe deux « Weak Rank Principle » distincts. Celui de Kunisky 2026 porte sur XYᵀ = A avec des matrices n×r ; celui de Garlík 2026a sur XY = A avec des matrices m×n et n×m.

## Pièces

- Krajíček 2019, extraction locale `bibliotheque/.extraits/krajicek-2019/pages/`, fichiers p0444 (lemme 19.4.1), p0446 (problème 19.4.5), p0448 et p0449 (lemmes 19.4.7 et 19.4.8), p0451 (lemme 19.5.4), p0454 (Tseitin comme formules τ), p0455 (conjecture de Razborov). Catalogue `memoire/catalogue-outils.csv`, lignes OUT-20700 à OUT-20760.
- [[2 - Constatations du laboratoire/2026-12-11-resolution-formules-de-borne-inferieure-iterees|Fiche des formules itérées]] et [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|fiche de Lu, Santhanam et Tzameret]].
- Rapport du bibliothécaire du 11 décembre 2026 et relecture de trois résumés arXiv (2611.05250, 2611.02186, 2608.08760). Aucune donnée du projet dans les requêtes.
- CSV `memoire/bibliographie-a-integrer/2026-12-11-route-preuves-cadrage-t2.csv`.

## Corrections après l'étape 0 (11 décembre 2026, au soir)

Les cinq articles de l'étape 0 ont été lus en entier, chacun par un lecteur distinct (fiches du 11 décembre : [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|principe du rang faible]], [[2 - Constatations du laboratoire/2026-12-11-resolution-meta-mathematiques-des-bornes-de-circuits-algebriques|méta-mathématiques des bornes algébriques]], [[2 - Constatations du laboratoire/2026-12-11-resolution-degre-sos-des-principes-du-rang|degré SoS des principes du rang]], [[2 - Constatations du laboratoire/2026-12-11-resolution-generateurs-de-nisan-wigderson-contre-ac0-frege|Nisan–Wigderson contre AC⁰-Frege]], [[2 - Constatations du laboratoire/2026-12-11-resolution-barriere-de-pich-et-santhanam|barrière de Pich et Santhanam]]). Le texte qui précède reste celui du cadrage. Ces corrections le complètent et priment sur lui.

1. **Un seul principe, pas deux.** Kunisky et Yu présentent les bornes de Garlík 2026a comme des bornes pour trois codages du même principe. XYᵀ = A et XY = A ne diffèrent que par une transposition de Y. La ligne de « Non vérifié » sur deux principes « distincts » est donc fausse.
2. **L'héritage du principe des tiroirs vaut pour le degré, pas pour la taille.** La substitution par une affectation des pigeons donne les bornes de degré (Razborov 1998 : n/2 + 1 sur tout corps). Les bornes de taille de Garlík 2026a viennent d'une auto-réduction du rang sous des substitutions aléatoires, et non du principe des tiroirs, qui n'en a pas dans ce régime. En sommes de carrés, le principe des tiroirs faible se réfute en degré 4 et le principe du rang demande 2r + 2. Le rang sort donc bien des tiroirs, comme le cadrage l'avait pressenti.
3. **Garlík 2026b n'est pas une barrière sur les bornes de preuve.** Sa formalisation dans VNC² porte sur les bornes de circuits algébriques. Son résultat sur PCR (pas de preuve courte des formules AlgCircuit sur 𝔽₂) est un résultat d'indémontrabilité, que les auteurs disent le premier sans condition de ce type. L'inférence « barrière dans l'autre sens » de la section « Rapport aux barrières » est retirée.
4. **La barrière de Pich et Santhanam ne vise que des lois aléatoires.** Pour une suite explicite de tautologies, ajouter ses formules de borne comme axiomes suffit à la rendre faisable (Pich 2019, p. 6). Une famille unique et structurée n'y tombe pas : le principe du rang, Tseitin, nos Mycielski. « Preuves naturelles : soumis » ne vaut que pour une méthode qui marcherait aussi sur presque toutes les tables de vérité.
5. **La version tensorielle reste prisonnière du principe des tiroirs.** Garlík 2026b ne borne en PCR sur 𝔽₂ que des tenseurs diagonaux, par réduction au principe des tiroirs. Son hypothèse sur IPS de profondeur constante porte aussi sur des tenseurs diagonaux. `[Inférence du lecteur]` La même substitution ramènerait l'hypothèse à une borne pour le principe des tiroirs en IPS de profondeur constante, problème ouvert connu. Cela renforce la nécessité de tenseurs non diagonaux.
6. **Question (a), ordre 2 réglé.**
   - À l'ordre 2, la décomposition en deux termes est XYᵀ = A avec r = 2. Kunisky donne exactement le degré 6, atteint par un certificat du Nullstellensatz sans carré. `[Inférence du lecteur]` Le minorant passe au Nullstellensatz sur ℂ et sur 𝔽_p pour p > 2.
   - La valeur 3n = 6 de Xie coïncide donc, si Xie compte le degré multiplicateurs compris. Sa convention reste à lire avant de figer l'énoncé.
   - L'ordre 2 ne teste pas le rang limite, qui égale le rang pour les matrices. Il sert à étalonner le solveur : il doit retrouver 6 sur une matrice 3 × 3 de rang 3. Le premier cas informatif est l'ordre 3 (W contre le tenseur unité).
   - Avec les axiomes booléens x² = x, le degré 8 suffit quels que soient n et r (remarque 1.9 de Kunisky). Le choix du codage pèse donc lourd.
7. **Question (b), à scinder.**
   - (b1) Le codage en clauses, sur 𝔽₂, réfuté dans PCR sur 𝔽_p.
   - (b2) Le principe calculé sur 𝔽_p lui-même, celui dont la théorie V⁰(p) a besoin pour la borne de Smolensky (théorème 2.9 de Garlík 2026a).

   Garlík 2026a juge le corps exprimé impair « formally easier but conceptually less meaningful ».
8. **Khaniki 2022 bute sur le mur du principe des tiroirs.** Sa borne vient du principe des tiroirs d'Ajtai sous sa forme bijective, que les portes modulo p font tomber. `[Inférence du lecteur]` Elle ne monte donc pas à AC⁰[p]-Frege. Elle répond en partie au problème 19.4.5 : des lignes de poids n^ε au lieu d'une constante, et une parité écrite par la traduction de Paris et Wilkie.

**Décision inchangée.** Le premier cycle recommandé reste (a), dès l'ordre 3. Une convention de degré et un codage sont à fixer d'abord : variables libres ou booléennes, sur ℚ et sur 𝔽_p impair.

**Question (a) close le 12 décembre 2026.** CYC-0096 (niveau 3, C-551 et C-556) : D = 3d si car F ≠ 2, D = 2d si car F = 2, pour tout tenseur de rang > 2, et le degré ne voit pas le rang limite. Voir la [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|fiche du résultat]]. Restent (b1) et (b2).

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la transformation T2 : le principe du rang devient le pivot entre générateurs, bornes de circuits et formules diagonales)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?]] (s'appuie sur le pari inconditionnel pour AC⁰[p]-Frege, dont la validité dépend du principe du rang tensoriel)
- prolonge : [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|Cadrage T1 · une seule structure pour toutes les tailles : structures pseudofinies et degré de réfutation]] (complète le cadrage T1 par la seconde moitié de l'ingrédient, une famille sans preuve Frege courte connue)
- compare : [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9]] (rapproche Tseitin des générateurs : formules τ d'une application qui raccourcit au lieu d'allonger)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md`](../../../fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md)
