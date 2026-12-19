---
aliases:
  - "Blocage · Hors du schéma par horaires, jusqu’où peut descendre un comptage de 3-SAT par évaluation point par point ?"
origine: "laboratoire"
releve: "2026-12-09"
source: "fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md"
---

# Blocage · Hors du schéma par horaires, jusqu’où peut descendre un comptage de 3-SAT par évaluation point par point ?

Statut — Blocage levé en partie par le [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|cycle 95]] (voir « Corrections ») : le plancher du modèle général est en n^{2/3}, et non en √n comme le dit le titre ; l’intervalle jusqu’à n/√log n reste ouvert. À l’origine : blocage ouvert, avec une question locale nommée. Cadrage du lead de la route « Accélérer 3-SAT », 9 décembre 2026, après la clôture des cycles 89 et 93. Deux dossiers rendus par deux agents Claude Opus distincts, lus par le lead ; un sondage exact du lead, non audité ; aucun cycle ouvert, rien de nouveau au registre.  
Relevé — 2026-12-09  
Mots-clés — 3-SAT, #SAT, comptage par interpolation, schéma à produit de clauses, évaluation point par point, lignes de mesure, borne d’absorption, matrice polynomiale, forme de Smith, chute de rang, déterminant, rigidité matricielle, motif variable, complétion de rang, certificat dual, codes de Reed–Solomon, contraction de tenseurs, récupération de Hermite effilée, partitions pondérées, étiquettes peuplées, plancher d’exposant, transformation  
Concepts — barriere, comptage, borne, asymptotique, modele, transfert, coupure

## Questions et réponses

**Les planchers des cycles 89 et 93 valent-ils hors du schéma par horaires ?** Non, on ne le sait pas. Ils portent sur une construction précise du manuscrit d’octobre. Le modèle publié qui la contient, celui de Dias et Lima, est bien plus libre, et le meilleur plancher connu pour tout schéma de ce modèle n’est que 2^{Ω(√n)}, très loin du 2^{n/√log n} du manuscrit. Personne n’a construit de schéma meilleur que celui du manuscrit, et personne n’a montré qu’il n’en existe pas.

**Qu’apportent les outils du carnet dans ce modèle général ?** Une inégalité sur les matrices de polynômes : une matrice qui vaut l’identité en zéro ne peut pas être de petit rang en beaucoup de points. Elle redonne le lemme clé de Dias et Lima, étend leur « borne d’absorption » d’une ligne de mesure à plusieurs, et redonne leur plancher en √n. Elle ne le dépasse pas : elle traite comme arbitraires des coefficients qui sont pourtant des polynômes de bas degré.

**Et la seconde voie du manuscrit, par contraction ?** Elle n’a aucun plancher publié, et elle sort des deux modèles où il en existe. Lue ligne à ligne pour la première fois, elle bute sur le même verrou que l’interpolation : des étiquettes dont toutes les paires doivent être peuplées. Sa racine carrée, elle, vient d’ailleurs : d’un dénombrement de partitions.

## En mots simples

On a une grille de nombres qui change au fil d’étapes numérotées, chaque case suivant une courbe simple. Au départ la grille est la plus simple possible : des uns sur la diagonale, des zéros ailleurs. À chaque étape, on voudrait que la grille soit presque vide : quelques cases autorisées, différentes d’une étape à l’autre, plus un résidu qu’on peut résumer en peu de nombres. On sait prouver que ce résidu ne peut pas être minuscule à toutes les étapes, mais la preuve fait comme si l’on pouvait écrire n’importe quoi dans les cases autorisées. Or ces cases suivent elles aussi des courbes simples. Il manque un argument qui se serve de cette contrainte, ou au contraire une grille qui en profite pour avoir un résidu bien plus petit que prévu.

## Ce qui manquait

Les affirmations [C-532](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-532) et [C-533](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-533) donnent un plancher pour le schéma par horaires, à horaires libres. Rien au registre ne porte sur un schéma plus général.

**Le modèle général** (Dias 2026, définition 5.1, lu par le bibliothécaire D à travers un outil qui résume). Un schéma à produit de clauses donne :

- pour chaque occurrence o = (e, v), une forme P_o(T), vecteur de polynômes de degré ≤ R, avec P_o(0) = e_v ;
- des points, des ordres de dérivation q_t et une formule de récupération exacte jusqu’au degré MR ;
- en chaque point t, un partage des variables en groupes S_{t,h}, un groupe α_t(e) pour chaque clause, et pour chaque groupe un espace 𝓡_{t,h} de « lignes de mesure », tels que la restriction de P_{e,v}(t) à tout groupe h autre que α_t(e) soit dans 𝓡_{t,h}.

Le coût d’un point est au moins le plus grand de 2^{taille du plus grand groupe}, du nombre de données de Taylor C(n, q_t), et de 2^{ρ_t}, où ρ_t est le nombre total de lignes de mesure. Le nombre de points n’est pas facturé.

**Ce que le schéma par horaires n’emploie pas** `[bibliothécaire D]`. Le modèle permet un terme mesuré qui varie avec T, des mesures propres à chaque point, et des points gratuits. Il n’impose pas la condition de support des cycles 89 et 93 (un coefficient non nul seulement entre étiquettes proches). Le plancher du carnet porte donc sur un sous-modèle.

**L’ingrédient, en une phrase.** Pour une matrice N(T) de polynômes de degré ≤ R avec N(0) = I, et des motifs de cases G_t donnés aux points t, il manque une minoration du plus petit ρ tel que N(t) soit, en chaque point, la somme d’une matrice portée par G_t et d’une matrice de rang ≤ ρ, qui dépasse l’ordre du nombre de groupes ; ou une construction qui atteint cet ordre.

**Ce que le polynomial demanderait.** Rien ne change : même un schéma en 2^{√n} resterait très loin d’un temps polynomial, et la route compte exactement, ce qui est plus fort que décider.

## Témoin

- **L’inégalité de chute de rang** `[inférence du lead ; vérifiée et retouchée par le bibliothécaire D ; non auditée]`. On choisit k occurrences de variables distinctes et l’on note N(T) la matrice k × k des coefficients de leurs formes sur ces k variables. N(0) = I, donc det N est un polynôme non nul de degré ≤ kR. Si rang N(t) ≤ ρ, alors (T − t)^{k−ρ} divise det N (forme de Smith ; Wilkening 2008, théorème 7, lu par D à travers un outil qui résume). En notant mauvais(t) le nombre de clauses de la famille dont le groupe contient une variable de la famille, et ρ_t le nombre de lignes des groupes touchés :

  Σ_t (k − mauvais(t) − ρ_t) ≤ k·R, la somme portant sur n’importe quel ensemble de points.

- **Contrôle exact.** L’inégalité « chute de rang ≤ multiplicité de la racine » et la borne « somme des chutes ≤ kR » sont vérifiées en fractions sur neuf matrices de trois familles. [Programme](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.py) · [Sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.txt)
- **Ce qu’elle redonne** `[déductions du bibliothécaire D, non relues]`.
  - Le lemme clé de Dias et Lima (lemme 6.2) : c’est le cas des familles d’une seule occurrence.
  - Leur borne d’absorption pour une ligne (mineurs 2 × 2, une paire absorbée en au plus 2R points) : c’est le cas k = 2.
  - L’extension à d lignes, que les auteurs disent ouverte : k occurrences d’un même groupe à d < k lignes ne sont absorbées qu’en au plus kR/(k − d) points.
  - Un compromis « nombre de lignes × taille des groupes ≳ n » sur les formules expansives du cycle 93, donc encore 2^{Ω(√n)} : l’ordre du théorème 8.3 de Dias et Lima.
- **Pourquoi elle s’arrête là** `[bibliothécaire D]`. Le rang en un point traite comme arbitraires les coefficients qui restent dans le groupe de la clause. Dès que la famille dépasse le nombre de groupes, ces cases libres sont assez nombreuses pour tout absorber.
- **Un schéma meilleur n’est pas exclu.** Dias et Lima décrivent, dans leur section 9, une conception hypothétique : √n groupes, une ou quelques lignes par groupe, des données de Taylor d’ordre √n. Elle coûterait 2^{Õ(√n)}. Aucun argument connu ne l’interdit, et personne ne l’a construite `[bibliothécaire D]`.
- **Deux essais du lead, qui échouent** `[inférence, non relue]`. Si les mesures dépendent du point par des polynômes de bas degré, on retombe sur le minrang des cycles 89 et 93. Si l’on code chaque variable par une suite de bits et que les groupes « oublient » des bits à chaque point, le degré nécessaire dépasse le nombre de points.
- **Un critère exact** `[inférence du lead, non relue par les bibliothécaires]`. Pour un partage en groupes et des lignes de mesure fixés, l’existence d’une forme P_o est un système linéaire. Par dualité, elle équivaut à l’absence d’une famille de vecteurs λ_t, chacun orthogonal à l’espace permis au point t, dont les moments Σ_t t^j·λ_t sont nuls pour j = 1, …, R et dont la somme a une coordonnée non nulle en v. Coordonnée par coordonnée, ces suites sont des mots du dual d’un code de Reed–Solomon. Le critère se calcule exactement sur de petits cas.
- **La contraction de l’annexe** `[bibliothécaire K, TeX public lu en entier ; analyses de K non relues]`. Le seul facteur exponentiel d’un appel est un nombre d’« uplets de modes », exp(O(√(N·p))), avec N·p de l’ordre de M²/u : M arêtes, u niveaux de valuation 2-adique. Et u ≤ a = O(log M/log r), parce que les r^{2a} paires d’étiquettes doivent toutes être peuplées (condition M ≥ 2·D²·Δ avec D = r^{2a}). D’où M/√log M. La racine domine la récursion. Aucun plancher n’est publié pour cette voie ; elle sort de la classe de Majdoddin 2026 et du modèle de Dias 2026.

## Ce que le carnet savait déjà

Requêtes du lead, 8 et 9 décembre 2026, depuis la racine du projet.

- `memoire.py mots "Dias Lima absorption ligne de mesure mineurs"` : la [[1 - Fiches de fond/14-limites-compression|fiche 14]], le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage du 7 décembre]], la [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11]].
- `memoire.py mots "matrice polynomiale forme de Smith rang déterminant multiplicité"` : aucune fiche pertinente.
- `memoire.py mots "rigidité matricielle complétion rang minimal"` : le cadrage du 7 décembre seul.
- `memoire.py mots "récupération effilée Hermite contraction tenseurs"` : le cadrage du 7 décembre seul.
- `mots_sens.py`, quatre questions, -k 10 :
  - « Une matrice de polynômes qui vaut l’identité en zéro peut-elle être de petit rang en beaucoup de points ? » : la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], la résolution du cap set par le rang, la [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-vue-comme-un-permanent-creux|fiche d’O’Donnell 2026]] ; aucune n’énonce la chute de rang.
  - « Quelle limite vaut pour tout schéma d’évaluation point par point à produit de clauses, avec plusieurs lignes de mesure ? » : la fiche 14 en tête, puis la [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution ETH]].
  - « Pourquoi la contraction récursive d’un réseau de tenseurs s’arrête-t-elle à un exposant en n sur racine de log n ? » : le cadrage du 7 décembre (section T3), la [[2 - Constatations du laboratoire/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat|fiche de Majdoddin 2026]], la famille 379.
  - « Compléter une matrice dont certaines cases sont libres pour obtenir le plus petit rang possible » : la fiche 16, la famille 239 ; rien sur un motif qui change d’un point à l’autre.
- Lus en entier par le lead : la fiche 14, la fiche de Majdoddin 2026, la section du [dossier S](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/S-lois-du-manuscrit.md) sur Dias et Lima et sur la contraction. Lus par leurs questions et réponses : la [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|fiche 69]], la famille 378, et, pour ne pas la doubler, la route voisine ([[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|cadrage des blocs]], [[2 - Constatations du laboratoire/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes|cycle 90]]).
- **Bilan.** Le carnet avait le modèle de Dias et Lima en résumé, ses deux théorèmes et ses questions ouvertes, lus aux trois quarts. Il n’avait ni la forme de Smith, ni la rigidité à motif variable, ni la loi d’échange de la contraction, lue jusque-là à travers un résumé.

## Les transformations examinées

Trois transformations, non classées par proximité avec P contre NP. Les détails sont dans les dossiers [D](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-09/D-modele-de-dias-et-lima.md) et [K](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-09/K-contraction-de-l-annexe.md).

| | Sphère d’accueil | Reformulation | Théorème importé et hypothèses | Antériorité | Ce qu’elle donnerait |
|---|---|---|---|---|---|
| X1 | Algèbre (matrices de polynômes, forme de Smith locale ; rigidité matricielle) | Lire les formes de remplacement comme une matrice polynomiale qui vaut l’identité en zéro, et les lignes de mesure comme ce qui la sépare, en chaque point, d’une matrice à motif imposé | Chute de rang ≤ multiplicité de la racine du déterminant (Wilkening 2008 ; Gohberg 1982, de mémoire). Hypothèses vérifiées par D : degré ≤ R, N(0) = I | Aucun emploi trouvé pour un nombre de mesures ; rien sur une rigidité dont le motif change d’un point à l’autre (Tanner 2019 et Kumar 2020 pour la rigidité ; Cohen 1989 pour la complétion ; résumés seulement) | Le lemme clé et l’absorption à d lignes de Dias et Lima ; le plancher en √n. Pas davantage sans une idée nouvelle |
| X2 | Information (codes de Reed–Solomon, dualité), algèbre linéaire | Lire l’existence d’un schéma comme l’absence d’un certificat dual : des mots du dual d’un code de Reed–Solomon, couplés en chaque point par les espaces permis | Alternative de Fredholm ; distance du dual d’un code de Reed–Solomon. Hypothèses : points distincts, degré ≤ R | Non cherchée sous cette forme ; les voisins trouvés par D sont le codage d’index dynamique (Neely 2011) et l’alignement d’interférences (Cadambe 2008 ; Bresler 2014), résumés seulement | Un critère exact, calculable sur de petits cas : comparer le modèle général au sous-modèle par horaires, et chercher soit un certificat robuste, soit une construction |
| X3 | Combinatoire analytique (partitions), théorie des nombres p-adique, géométrie des tenseurs | Pour la contraction : lire le nombre de termes comme une fonction de partition pondérée, et les niveaux comme un arbre ultramétrique de nœuds | Meinardus 1954 pour l’ordre exact du dénombrement ; p-ordres de Bhargava 1997 pour le choix des nœuds ; spectre asymptotique de Strassen 1988. Tous de mémoire chez K | Aucun plancher publié pour cette voie ; la question « à étiquettes libres » n’est posée nulle part | Un plancher de l’énumération telle qu’écrite, ou une condition de gain ; l’analogue du cycle 93 pour la contraction |

X1 et X2 portent sur la même question, vue de deux côtés : X1 minore, X2 donne un critère exact. X3 porte sur une autre voie, plus lourde à poser : son énoncé demande de figer une annexe de cent pages.

La « porte ouverte » de Majdoddin 2026 (des configurations qui touchent trois groupes) n’est pas retenue ici : d’après K, l’annexe d’OpenAI ne passe pas par elle, et les tenseurs de clauses relèvent de la route voisine.

## Filtre des barrières

Le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md) dit quelles barrières une transformation devra affronter ; il ne classe pas. Les trois transformations portent sur le coût d’un schéma déclaré, pas sur une séparation de classes.

| Transformation | F1 · oracle | F2 · prolongement | F3 · propriété |
|---|---|---|---|
| X1 · chute de rang | Sans objet : plancher d’un modèle déclaré | Le modèle fixe un prolongement de bas degré construit sur les clauses ; un plancher n’y dit rien d’un autre prolongement | Sans objet |
| X2 · certificat dual | Sans objet | Idem | Sans objet |
| X3 · contraction | Sans objet | Sans objet | Un plancher par points spectraux rencontrerait les limites des méthodes de rang, distinctes de Razborov et Rudich `[analyse du bibliothécaire K]` |

Si X2 conduisait à un schéma meilleur, ce serait un algorithme : les barrières ne le concernent pas, et il resterait sous-exponentiel.

## Recommandation

Ouvrir un cycle au protocole 2 sur X1 et X2 ensemble, en suite du cycle 93 (`pilotage.py piste --suite-de CYC-0093 --methode-de`). La question est finie, elle se pose dans un modèle publié, et sa réponse peut aller dans les deux sens. Ce n’est pas un classement par proximité avec P contre NP.

**Question proposée, à figer à l’ouverture après relecture de la définition 5.1 sur la source, sans outil qui résume.**

> Dans le modèle des schémas à produit de clauses de Dias 2026 : (a) énoncer et démontrer la borne d’absorption pour d lignes de mesure ; (b) donner le meilleur plancher démontrable pour tout schéma du modèle sur les formules expansives du cycle 93, et dire s’il dépasse 2^{Ω(√n)} ; (c) sur de petites instances explicites, calculer exactement le plus petit nombre de lignes de mesure dans le modèle général et dans le sous-modèle par horaires, et dire s’ils diffèrent ; (d) donner soit une construction du modèle dont le coût passe sous le plancher du sous-modèle par horaires, soit l’obstacle précis qui reste.

- **Méthodes pressenties**, gardées hors de l’énoncé : la chute de rang, le certificat dual, la conception hypothétique de la section 9 de Dias et Lima.
- **Réussite.** Niveau 3 visé pour (a) et pour le plancher de (b) ; (c) par calcul exact rejoué ; (d) peut rester ouvert, avec l’ingrédient nommé.
- **Si le cycle réussit**, la décision change ainsi. Si le modèle général fait strictement mieux sur de petits cas, par un motif qui passe à l’échelle, la route ouvre un cycle de construction : ce serait la première piste de gain depuis le début de la route. Si le plancher monte, la famille des schémas par interpolation est fermée dans le modèle publié aussi, et la route se tourne vers la contraction (X3).
- **Résultat qui ferait prendre une autre direction** : la relecture sur la source montre que le modèle n’est pas celui que le dossier D décrit ; ou le calcul exact montre que le modèle général et le sous-modèle coïncident sur tous les petits cas, ce qui orienterait vers un plancher.
- **Plafond d’appels motivé** : neuf appels, comme au cycle 93. Ce cycle a coûté 2,08 millions de tokens : compter 2,0 à 2,3 millions.
- **Ce que le cycle ne fera pas** : il ne dira rien de la contraction, ni d’un algorithme qui sortirait du modèle de Dias et Lima.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une borne de rigidité pour une matrice de polynômes de bas degré, quand le motif des cases libres change d’un point à l’autre et que ces cases suivent elles aussi des polynômes.
- Un certificat dual robuste : une famille de mots d’un code dual qui existe quelles que soient les lignes de mesure, tant qu’elles sont peu nombreuses.
- À l’inverse, une conception où chaque paire de variables n’est mise dans le même groupe qu’un petit nombre de fois, avec des mesures qui changent à chaque point.
- Pour la contraction : un nombre de niveaux de valuation qui ne soit pas plafonné par le peuplement des étiquettes, ou une preuve que ce plafond est forcé.
- Familles : algébrisation, invariants · sphère de départ : complexité et algorithmes · sphère visée : algèbre (matrices de polynômes, rigidité), information (codes), combinatoire et graphes.

## Conditions de réexamen

- Une source étend déjà la borne d’absorption à plusieurs lignes, ou comble l’écart entre 2^{Ω(√n)} et le coût du manuscrit.
- Un audit infirme l’inégalité de chute de rang, ou la lecture « nombre de lignes de mesure ≥ rang hors du motif ».
- La relecture de Dias 2026 sur la source montre une hypothèse que le dossier D a omise.
- Une conception du modèle général est publiée avec un coût sous 2^{n/√log n}.
- Un travail publié borne la voie par contraction de l’annexe.

## Lectures appelées

Ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : Dias 2026 sur la source, sans outil qui résume (définition 5.1, lemme 6.2, section 9) ; Wilkening 2008 et Gohberg 1982 (forme de Smith locale) ; Tanner 2019 et Kumar 2020 (rigidité) ; Cohen 1989 (complétion de rang) ; Neely 2011, Cadambe 2008 et Bresler 2014 (codage d’index dynamique, alignement) ; Meinardus 1954 et Bhargava 1997 (pour la contraction).

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees` : « borne la portée du plancher du cycle 93 : il vaut pour un sous-modèle, alors que le modèle publié qui le contient n’a qu’un plancher en racine de n, ce que ne disait pas »
- vers `14-limites-compression` : « complète la lecture de Dias et Lima par leur définition, leur borne d’absorption et leur conception hypothétique, et par une inégalité de chute de rang qui les généralise, absentes de »
- vers `2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat` : « précise en quoi l’annexe de contraction d’OpenAI sort de la classe étudiée, et d’où vient sa racine de logarithme, ce que résumait en une ligne »
- vers `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant` : « précise que les deux voies du manuscrit butent sur le même verrou, des étiquettes toutes peuplées, constat absent de »
- vers `2026-11-29-methode-polynomiale` : « rapproche la chute de rang d’une matrice de polynômes de la propagation des zéros et du lemme de rang rappelés dans »

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, proposé l’inégalité de chute de rang et le critère dual, fait deux essais de construction, écrit le sondage et cette fiche. Deux bibliothécaires distincts (agents Claude Opus, contextes neufs) : D pour le modèle de Dias et Lima, avec la consigne d’attaquer l’idée du lead ; K pour l’annexe de contraction. Aucun contradicteur ni auditeur : rien ici n’a le statut d’un résultat de cycle.
- **Coûts mesurés.** D : 214 582 tokens, 43 appels d’outils, 14 min 42 s. K : 308 605 tokens, 51 appels, 13 min 5 s. Total des deux : 523 187 tokens. La consommation de la session du lead n’est pas mesurée. Sondage : quelques secondes de calcul.
- **Une même famille de modèles** a produit les dossiers, le sondage et la fiche : biais commun possible.
- **Accès.** Aucun téléchargement, aucun PDF ouvert, aucune donnée du projet dans une requête, aucun code tiers exécuté. K a lu les deux fichiers TeX de l’annexe en texte brut, en entier. D a lu Dias 2026 sur sa version HTML, à travers un outil qui résume.

## Non vérifié

- Dias 2026 n’a été lu qu’à travers un outil qui résume : la définition, le modèle de coût et la borne d’absorption sont à relire sur la source avant de figer un énoncé. Un écart reste ouvert sur un exposant de leur annexe (s/λ ou s/√λ).
- Le passage des coordonnées auxiliaires du manuscrit aux variables de la formule, nécessaire pour dire que le schéma par horaires est dans le modèle, n’a pas été vérifié par D.
- Le critère dual et les deux essais de construction sont du lead seul, non relus.
- Toutes les analyses de K sur la contraction (optimalité de l’effilement, rôle du peuplement, heuristique à étiquettes libres) sont des déductions non relues.
- Énoncés donnés de mémoire : Gohberg 1982, Meinardus 1954, Bhargava 1997, Strassen 1988. Résumés seulement : Tanner 2019, Kumar 2020, Cohen 1989, Neely 2011, Cadambe 2008, Bresler 2014.
- L’antériorité repose sur une dizaine de requêtes génériques.

## Corrections

- **10 décembre 2026, lead de la route.** Le cycle proposé ici a eu lieu : [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|CYC-0095]], clos au niveau 3. Quatre points de cette fiche sont à lire autrement.
  - *« Elle ne le dépasse pas »*, à propos de l’inégalité de chute de rang et du plancher en √n : c’est faux ([C-544](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-544)). Comptée par blocs de colonnes sur une famille tirée au hasard, la même inégalité donne un plancher 2^{θ·n^{2/3}/29,1 − 1} pour tout schéma, coût de type produit, sur les formules expansives du cycle 93 ([C-539](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-539)). Le titre de cette fiche, « n’a qu’un plancher en racine de n », est donc dépassé sur cette famille.
  - *« Un schéma meilleur n’est pas exclu »* : la conception en √n de la section 9 de Dias 2026 est exclue sur ces formules ([C-545](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-545)). Les auteurs l’écrivaient au conditionnel ; le cycle tranche leur question, il ne les contredit pas. Un schéma entre n^{2/3} et n/√log n reste possible ([C-547](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-547)).
  - *Le modèle* a été relu sur la source sans outil qui résume, par la direction puis par le bibliothécaire, le contradicteur et l’auditeur : il est fidèle pour le coût de type produit. Le résultat ne vaut pas pour l’autre type de coût de la source, ni pour sa famille de formules aléatoires.
  - *Le schéma par horaires* est bien dans le modèle, mais avec moins de lignes que le compte du manuscrit : les planchers des cycles 89 et 93 ne s’y transportent pas tels quels ([C-546](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-546)).

## Sources

Statuts : `[lu]` page ouverte, `[résumé seulement]` notice ou extrait de recherche, `[de mémoire]` non ouvert. Le détail par travail est dans les deux dossiers et dans les bibliographies à intégrer du 9 décembre ([D](../memoire/bibliographie-a-integrer/2026-12-09-route-3sat-d.csv), [K](../memoire/bibliographie-a-integrer/2026-12-09-route-3sat-k.csv)).

- **Modèles et manuscrits.** Dias 2026 `[lu par D à travers un outil qui résume : sections 5 à 9, annexes A et B]` ; OpenAI 2026, annexe de contraction `[lu par K dans le TeX public, en entier]` ; Majdoddin 2026 `[lu : fiche du carnet ; remarque 4.3 relue par K en HTML]`.
- **Matrices de polynômes et rigidité.** Wilkening 2008 `[lu par D à travers un outil qui résume]` ; Gohberg 1982 `[de mémoire]` ; Tanner 2019, Kumar 2020, Cohen 1989 `[résumé seulement]`.
- **Information.** Neely 2011, Cadambe 2008, Bresler 2014 `[résumé seulement]`.
- **Contraction.** Meinardus 1954, Bhargava 1997, Strassen 1988 `[de mémoire]`.

## Pièces

- Registre : [C-532](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-532), [C-533](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-533), [C-537](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-537).
- Dossiers du 9 décembre : [D · modèle de Dias et Lima](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-09/D-modele-de-dias-et-lima.md), [K · contraction de l’annexe](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-09/K-contraction-de-l-annexe.md).
- Sondage : [programme](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.py), [sortie](../laboratoire/07_EXPERIMENTS/route-3sat-2026-12-09/sondage_chute_de_rang.txt).
- Fiches des cycles : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|cycle 89]], [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|cycle 93]].

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|Horaires libres : le plancher du comptage par interpolation tient sans étiquettes toutes peuplées (cycle 93)]] (précise que le schéma par horaires des cycles 89 et 93 n'emploie ni terme mesuré variable, ni mesures propres à chaque point, ni points gratuits, que permet le modèle publié de Dias et Lima, ce que ne disait pas)
- prolonge : [[1 - Fiches de fond/14-limites-compression|Où l’interpolation et l’ordre des variables rencontrent une limite]] (complète la lecture de Dias et Lima par leur définition, leur borne d'absorption et leur conception hypothétique, et par une inégalité de chute de rang qui les généralise, absentes de)
- précise : [[2 - Constatations du laboratoire/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat|Résolution · À partir de quelle taille la contraction récursive bat-elle les algorithmes connus pour 3-SAT, et pourquoi si tard ?]] (précise, d'après l'analyse non relue du bibliothécaire K, que l'annexe de contraction d'OpenAI sort de la classe « réécrire et fusionner » sans passer par les configurations à trois groupes, et que sa racine de logarithme vient d'un dénombrement de modes, ce que résumait en une ligne)
- précise : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (précise, d'après une lecture non relue du bibliothécaire K, que la contraction de l'annexe plafonne son nombre de niveaux en O(log n) par la même exigence d'étiquettes toutes peuplées (M ≥ 2·D²·Δ) que celle qui plafonne Q dans la voie par interpolation (12D² ≤ M), constat absent de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md`](../../../fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md)
