---
aliases:
  - "Résolution · Combien de bits un émetteur doit-il diffuser quand chaque récepteur connaît déjà une partie des données ?"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md"
---

# Résolution · Combien de bits un émetteur doit-il diffuser quand chaque récepteur connaît déjà une partie des données ?

Statut — Résultat publié (Bar-Yossef, Birk, Jayram et Kol, IEEE Transactions on Information Theory 57 (3), mars 2011, p. 1479–1494 ; version courte à FOCS 2006). Article lu en entier sur les seize pages en image, formules relues sur l’image agrandie, le 7 décembre 2026, par un lecteur-rédacteur (agent Claude Opus) ; références de l’article non lues.  
Relevé — 2026-12-07  
Mots-clés — codage d’index, information latérale, diffusion, graphe d’information latérale, minrang, rang sur le corps à deux éléments, matrice qui s’ajuste au graphe, codes linéaires, codes semi-linéaires, dimension maximale, lemme d’équilibre, caractères de Fourier, coût en information, somme directe, inégalité de Fano, plus grand sous-graphe induit acyclique, graphes parfaits, trous impairs, anti-trous impairs, graphe de confusion, capacité de Shannon, Haemers, transformation, combinatoire, un récepteur ne peut rien déduire de ce qui le suit dans un ordre sans retour  
Concepts — transfert, borne, comptage, compression

## Questions et réponses

**Un émetteur doit faire parvenir à chaque destinataire un bit précis, et chaque destinataire connaît déjà quelques autres bits : combien de bits faut-il diffuser au minimum, et comment le prouver pour toute façon d’encoder ?** On range l’information latérale dans un graphe orienté, puis on compte. Pour les encodages linéaires, le minimum est exactement le plus petit rang d’une matrice dont le support est imposé par le graphe. Pour tous les encodages, même aléatoires, il faut au moins un bit par sommet d’un sous-graphe induit sans cycle orienté, au facteur 1 − H₂(δ) près quand on tolère une erreur δ.

**Que démontrent Bar-Yossef, Birk, Jayram et Kol sur le minrang ?** Le minrang sur le corps à deux éléments donne la longueur optimale des codes d’index linéaires, pour tout graphe orienté (théorème 1). Il minore aussi les codes dont au moins n − 2 décodeurs sont linéaires (théorème 2). Le plus grand sous-graphe induit acyclique minore tout code, même aléatoire (théorème 3), et le minrang est optimal pour tout code sur les graphes acycliques, les graphes parfaits, les trous impairs et les anti-trous impairs (théorème 4).

**Qu’est-ce que l’article ne couvre pas ?** Il travaille sur des bits et sur le corps à deux éléments, avec des graphes sans boucle, un seul bit demandé par récepteur et chaque bit demandé par un seul récepteur. La somme directe n’est prouvée que pour le coût en information, pas pour la longueur. Pour un graphe quelconque et un code non linéaire, le minrang n’est pas le bon minimum : l’écart peut être non borné (Lubetzky 2009, cité comme prépublication de 2007).

## En mots simples

Un émetteur diffuse un même message à plusieurs destinataires. Chacun veut un seul morceau des données et en possède déjà quelques autres. On cherche le message le plus court qui permette à chacun de retrouver son morceau. Si l’on peut ranger certains destinataires dans un ordre où aucun ne connaît le morceau d’un destinataire placé après lui, alors aucun d’eux ne peut deviner ce qu’il veut à partir de ce que les précédents ont reçu. Chacun coûte donc un bit au message, quelle que soit la façon d’encoder. Pour les encodages par sommes de bits, le compte exact est le plus petit rang d’un tableau dont les cases autorisées sont dictées par qui connaît quoi.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — information (codage de source avec information latérale, diffusion)
- **Transformation** — lire un problème de longueur de message comme un problème de rang : la longueur optimale d’un code linéaire devient le plus petit rang, sur le corps à deux éléments, d’une matrice à diagonale 1 nulle hors des arcs du graphe
- **Sphère d’accueil** — algèbre (rang sur GF(2), dualité d’espaces), combinatoire et graphes (sous-graphes acycliques, graphes parfaits, graphe de confusion), analyse (caractères de Fourier sur le cube), information (entropie, coût en information, inégalité de Fano)
- **Outil** — le minrang pour les codes linéaires, et pour tout code la somme directe du coût en information sur une partition en blocs sans arc d’un bloc vers un bloc postérieur, appliquée à des singletons rangés dans un ordre acyclique — ancrage : « Pour tous les encodages, même aléatoires, il faut au moins un bit par sommet d’un sous-graphe induit sans cycle orienté, au facteur 1 − H₂(δ) près quand on tolère une erreur δ. »
- **Hypothèse qui rend l’outil applicable** — l’information latérale du récepteur i est exactement la restriction des données à ses voisins sortants ; dans l’ordre choisi, aucun arc ne va d’un sommet vers un sommet placé après lui — ancrage : « Si l’on peut ranger certains destinataires dans un ordre où aucun ne connaît le morceau d’un destinataire placé après lui, alors aucun d’eux ne peut deviner ce qu’il veut à partir de ce que les précédents ont reçu. »
- **Forme d’obstacle levé** — il fallait une borne inférieure valable pour toute façon d’encoder, alors qu’on savait seulement construire des codes et compter des couleurs — ancrage : « Chacun coûte donc un bit au message, quelle que soit la façon d’encoder. »
- **Ce que l’outil ne donne pas** — le minimum exact pour un code quelconque sur un graphe quelconque (la borne acyclique n’est pas serrée : sur un trou impair elle vaut le nombre d’indépendance, strictement plus petit que le minrang) ; la somme directe pour la longueur ; les alphabets plus grands que deux et les autres corps ; plusieurs bits ou plusieurs demandeurs par récepteur
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (résultat de théorie de l’information et de combinatoire des graphes, pas une borne inférieure de complexité ni une séparation de classes)

## Définitions exactes

D’après la section I-B (p. 1480) et la définition 1 (p. 1480).

- **Code d’index.** Une entrée x ∈ {0,1}ⁿ, n récepteurs ; le récepteur R_i veut x_i et connaît x[N(i)], où N(i) est l’ensemble des voisins sortants de i dans un graphe orienté G sans boucle ni arc multiple, connu de tous. Un code d’index pour G est un ensemble de mots de {0,1}^ℓ avec une fonction d’encodage E et n fonctions de décodage telles que D_i(E(x), x[N(i)]) = x_i pour tout i ; sa longueur est ℓ. Un graphe non orienté représente le graphe orienté qui a les deux arcs pour chaque arête.
- **Matrice qui s’ajuste à G.** Une matrice 0–1 A = (a_ij) s’ajuste à G si, pour tous i et j, a_ii = 1, et a_ij = 0 dès que (i, j) n’est pas un arc de G. A − I est donc la matrice d’adjacence d’un sous-graphe couvrant de G.
- **Minrang** (définition 2). minrk₂(G) = min { rk₂(A) : A s’ajuste à G }, où rk₂ est le rang sur GF(2). Pour un graphe non orienté, la quantité vient de Haemers 1979 (réf. [9]), dans l’étude de la capacité de Shannon.
- **Encadrement** (proposition 1, d’après Haemers 1979 et Haemers 1978, réf. [9] et [13]). Pour tout graphe non orienté G : ω(Ḡ) ≤ Θ(G) ≤ minrk₂(G) ≤ χ(Ḡ), et chacune de ces inégalités peut être stricte. Peeters 1996 a montré que le calcul de minrk₂ est NP-difficile (p. 1481).

## Les énoncés

Relus sur l’image ; les numéros sont ceux de l’article.

- **Théorème 1** (p. 1481, preuve p. 1483). Pour tout graphe G, il existe un code d’index linéaire de longueur minrk₂(G), et cette longueur est optimale parmi les codes linéaires. Le minrang bat strictement la « couverture » de Birk 2006 (Birk et Kol), qui vaut le nombre chromatique du complémentaire pour un graphe non orienté.
- **Théorème 2** (p. 1481, section IV). Un code est k-linéairement décodable si au moins k de ses n fonctions de décodage sont linéaires. Pour tout graphe G et tout k ≥ n − 2, la longueur d’un code k-linéairement décodable est au moins minrk₂(G). La borne est serrée, puisque le code du théorème 1 est linéairement décodable.
- **Théorème 3** (p. 1481, preuve p. 1489). La longueur de tout code d’index aléatoire à erreur δ pour G est au moins MAIS(G)·(1 − H₂(δ)), où MAIS(G) est la taille du plus grand sous-graphe induit acyclique de G et H₂ l’entropie binaire. Pour δ = 0, la borne est MAIS(G), pour tout code, linéaire ou non.
- **Théorème 4** (p. 1481, section VI). Si G est un graphe orienté acyclique, un graphe parfait, un trou impair ou un anti-trou impair, la longueur de tout code d’index pour G est au moins minrk₂(G) ; le minrang est donc la longueur optimale de tout code sur ces classes.
- **Théorème 8, somme directe** (p. 1488). Si les sommets de G se partagent en sous-graphes induits G₁, …, G_k et qu’aucun arc ne va d’un sommet de G_i vers un sommet de G_j pour i < j, alors pour tout code aléatoire C à erreur δ pour G, il existe des codes C_j à erreur δ pour les G_j avec icost(C) ≥ Σ_j icost(C_j). Le coût en information est icost(C) = I(X ; E(X, R) | R), pour X uniforme sur {0,1}ⁿ et R la chaîne aléatoire publique (définition 5) ; il minore la longueur.
- **Théorème 9 et théorème 10** (p. 1489–1490). Pour un trou impair de longueur 2n + 1 (n ≥ 2), minrk₂(G) = n + 1, et tout code d’index a une longueur au moins n + 1. Comme MAIS(G) = ω(Ḡ) = n, la borne du théorème 3 n’est pas serrée.
- **Théorème 11** (p. 1491, preuve en annexe, p. 1492–1493). Pour un trou impair de longueur 2n + 1 avec n ≥ 3, tout code d’index compte au moins 2^{minrk(G)} = 2^{n+1} mots. Pour le pentagone, les arguments donnent au moins 7 mots ; une recherche exhaustive par machine confirme que 8 est le minimum.
- **Théorème 12** (p. 1491). Pour un anti-trou impair de longueur 2n + 1 (n ≥ 2), tout code d’index a une longueur au moins minrk(G) = 3.

## Comment la preuve marche

1. **Code linéaire de longueur minrk₂** (section III, p. 1483). On prend A qui s’ajuste à G, de rang k, et k lignes qui engendrent les autres ; on diffuse les k produits scalaires. Le récepteur i reconstitue A_i·x, puis retire les termes de ses voisins, qu’il connaît : il reste x_i.
2. **Optimalité parmi les linéaires** (p. 1483). Pour un code linéaire donné par des vecteurs u₁, …, u_k, le vecteur e_i est dans l’espace engendré par ces vecteurs et par les e_j des voisins de i ; sinon, un vecteur de l’orthogonal donne une entrée encodée comme 0, d’information latérale nulle, mais de bit i égal à 1, ce qui contredit le décodage. Les lignes A_i ainsi obtenues s’ajustent à G et vivent dans un espace de dimension au plus k.
3. **Codes presque linéaires** (section IV, p. 1483–1487). Un mot de code fixé laisse au plus un noyau de taille 2^{n − minrk₂(G)} d’entrées (théorèmes 5 et 6), d’où la longueur par la proposition 3. Pour passer des fonctions linéaires aux autres, les auteurs introduisent la « dimension maximale », duale du minrang (proposition 4), et un lemme d’équilibre (lemme 3) : si toute fonction linéaire qui s’ajuste à l’indice i est équilibrée sur un ensemble U, toute fonction qui s’y ajuste l’est aussi. La preuve écrit une fonction comme combinaison de caractères χ_T avec T ⊆ N(i) (propositions 5 et 6, p. 1487). La récurrence ne passe que pour au plus deux fonctions non linéaires (lemme 1, p. 1485), d’où la condition k ≥ n − 2.
4. **Somme directe du coût en information** (section V-B, p. 1488–1489). La règle de chaîne découpe I(X ; E(X, R) | R) en termes I(X[V_j] ; E | X[U_{j−1}], R). Chaque terme est le coût d’un code pour G_j, obtenu par une réduction probabiliste prise à Bar-Yossef 2004 (réf. [18]) : les coordonnées des blocs antérieurs passent dans l’aléa public, celles des blocs postérieurs sont tirées par l’émetteur. Les voisins d’un sommet de G_j sont dans G_j ou dans les blocs antérieurs, grâce à l’orientation.
5. **Borne acyclique** (section V-C, p. 1489). On restreint à un sous-graphe induit acyclique maximal (proposition 9), on range ses sommets sans arc vers l’avant et on applique le théorème 8 à des singletons. Un code pour un sommet seul transmet un bit à erreur δ : par l’inégalité de Fano, il porte au moins 1 − H₂(δ) bits d’information.
6. **Classes où le minrang est optimal** (section VI, p. 1489–1493). Sur un graphe acyclique, MAIS = n ≥ minrk₂. Sur un graphe parfait non orienté, MAIS = α(G) = ω(Ḡ) = χ(Ḡ) par le théorème des graphes parfaits (Lovász 1972), et l’encadrement de la proposition 1 donne MAIS ≥ minrk₂. Pour les trous et anti-trous impairs, l’argument est combinatoire : graphe de confusion (définition 6), lien entre ses arêtes et les couvertures par sommets (lemme 4), coloration du trou en trois ensembles indépendants, puis contradiction par un triangle (théorème 10).
7. `[Inférence]` Le mécanisme du point 5 est le même que celui du bloc triangulaire en algèbre linéaire : une matrice qui s’ajuste à un graphe est triangulaire à diagonale 1 sur un ensemble acyclique, d’où MAIS(G) ≤ minrk(G) sur tout corps. L’article n’énonce pas cette version linéaire ; il obtient la version informationnelle, plus forte pour les bits, mais seulement sur l’alphabet {0,1}.

## Ce que les auteurs laissent ouvert

- Une caractérisation exacte de la longueur optimale pour tout code et tout graphe (p. 1482 et 1492) ; Lubetzky 2009 montre un écart non borné entre minrang et optimum non linéaire.
- La plus grande taille de T dans le lemme 1, donc le plus petit k du théorème 2 (p. 1485).
- La somme directe pour une partition en sous-graphes induits quelconques, arcs dans les deux sens : les auteurs pensent la réponse négative (p. 1481) ; la somme directe pour la longueur, qu’ils jugent difficile, la technique de Feder 1995 perdant un terme additif linéaire en k (p. 1482 et 1488).
- Un même bit demandé par plusieurs récepteurs (remarque, p. 1480) ; une connaissance partielle de G (p. 1480) ; les paquets de plusieurs bits, où Rouayheb 2008 montre que des codes vectoriels peuvent battre les codes scalaires (p. 1482).
- Des bornes serrées sur la taille des codes pour les anti-trous impairs (p. 1491).
- Les rapports du minrang avec d’autres mesures de graphes, comme la fonction thêta de Lovász ; les alphabets ou corps plus grands que deux ; des heuristiques pour estimer le minrang, NP-difficile (p. 1492).

## Travaux antérieurs employés

Liste établie d’après la bibliographie de l’article (trente références, p. 1494) et les passages qui les emploient. Liste complète : [travaux antérieurs du codage d’index par le minrang](../../../laboratoire/02_LITERATURE/codage-d-index-minrang-travaux-anterieurs.md). La fiche garde les travaux décisifs.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Willem H. Haemers, *On some problems of Lovász concerning the Shannon capacity of a graph* | 1979 | Réf. [9] : origine du minrang des graphes non orientés et de l’encadrement de la proposition 1. | à verser |
| Willem H. Haemers, *An upper bound for the Shannon capacity of a graph* | 1978 | Réf. [13] : seconde source de la proposition 1 (Θ ≤ minrang). | à verser |
| Yitzhak Birk et Tomer Kol, *Coding-on-demand by an informed source (ISCOD)* | 2006 | Réf. [8] : formalisation du problème et code par couverture, que le théorème 1 bat strictement. | à verser |
| Ziv Bar-Yossef, T. S. Jayram, Ravi Kumar et D. Sivakumar, *An information statistics approach to data stream and communication complexity* | 2004 | Réf. [18] : lemme de réduction employé pour la somme directe du coût en information (affirmation 3, p. 1488–1489). | à verser |
| Amit Chakrabarti, Yaoyun Shi, Anthony Wirth et Andrew C.-C. Yao, *Informational complexity and the direct sum problem for simultaneous message complexity* | 2001 | Réf. [17] : notion de coût en information reprise pour la somme directe. | à verser |
| László Lovász, *A characterization of perfect graphs* | 1972 | Réf. [29] : le complémentaire d’un graphe parfait est parfait, étape de la proposition 11. | à verser |
| Robert M. Fano, *Class notes for Transmission of Information* | 1952 | Réf. [28] : inégalité de Fano, dernier pas du théorème 3. | non versé : outil classique |
| René Peeters, *Orthogonal representations over finite fields and the chromatic number of graphs* | 1996 | Réf. [12] : le calcul de minrk₂ est NP-difficile. | à verser |
| Eyal Lubetzky et Uri Stav, *Nonlinear index coding outperforming the linear optimum* | 2009 | Réf. [25], citée comme prépublication de 2007 : écart non borné entre minrang et optimum non linéaire. | à verser |
| Ziv Bar-Yossef, Yitzhak Birk, T. S. Jayram et Tomer Kol, *Index coding with side information* (FOCS) | 2006 | Réf. [24] : version courte du même travail. | cette fiche |

## Ce qui avait échoué avant

- **Code par couverture** de Birk 2006 (Birk et Kol) : longueur égale au nombre chromatique du complémentaire pour un graphe non orienté, montrée sous-optimale par ses auteurs (p. 1481). Le minrang la bat strictement. Construction dépassée, pas impossibilité.
- **Le cadre de Witsenhausen 1976**, où le récepteur doit retrouver toute l’entrée : la longueur y est le logarithme du nombre chromatique du graphe de confusion. Ne demander qu’un bit change la réponse ; sur un couplage parfait, n/2 parités suffisent au lieu de n − 1 bits (p. 1480).
- **La somme directe pour la longueur** : la technique de Feder 1995 perd un terme additif linéaire en k (p. 1482). Les auteurs contournent l’obstacle en passant au coût en information ; la question pour la longueur reste ouverte, sans impossibilité démontrée.
- **La borne par l’indépendance dans le graphe de confusion** échoue sur le pentagone : 32 sommets, nombre chromatique 8, nombre d’indépendance 5, et 32/5 < 8 (p. 1491). Il a fallu une recherche exhaustive pour établir que 8 mots sont nécessaires.
- **Ambainis 2002** (codes d’accès aléatoire, sans information latérale) traitait le cas du graphe vide ; leur borne classique est un cas particulier du théorème 3 (p. 1482).

## Ce que le carnet savait déjà

Requêtes tapées le 7 décembre 2026, depuis la racine du projet.

- `memoire.py mots "minrang codage d'index"` : la [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|fiche de cadrage de la route 3-SAT]] et la [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|fiche du cycle 89]]. `memoire.py mots "sous-graphe acyclique information latérale"` : la fiche de cadrage seule.
- `rg -i "minrang|minrank|codage d.index|index coding"` sur `fiches/` et `laboratoire/02_LITERATURE/` : les deux mêmes fiches ; les dossiers [I](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/I-minrang-et-rigidite.md) et [P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md) de la route ; le dépôt de [littérature du cycle 89](../../../laboratoire/02_LITERATURE/CYC-0089-litterature.md) ; la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) ; deux mentions en passant dans les familles 109 et 197 et dans deux fichiers de travaux antérieurs, qui citent la version FOCS « à verser ».
- `mots_sens.py`, quatre questions : « Combien de bits faut-il diffuser si chaque récepteur connaît déjà une partie du message ? » rend les fiches de fond 66 et 60 et des familles de veille sans rapport ; « Le rang minimal d’une matrice à support prescrit par un graphe » rend la fiche du cycle 89 (section « Ce qui a débloqué ») et la [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang|résolution du cap set par le rang]] ; « borne inférieure par un sous-graphe acyclique valable pour tout code » ne rend rien sur le codage d’index ; « capacité de Shannon d’un graphe et borne de Haemers » ne rend aucune fiche sur Haemers.
- Lues en entier : la fiche du cycle 89, le dossier P, le dossier I ; la fiche de cadrage en partie (questions, ce qui manquait, section T2).
- **Bilan.** Le carnet connaissait le minrang, le théorème 1 et la borne acyclique par résumés, de mémoire ou à travers Golovnev 2018 ; la définition de la matrice qui s’ajuste, la condition exacte du théorème 8 et les classes de graphes où le minrang est optimal n’avaient pas été lues dans l’original. Trois précisions en découlent pour le dossier P : la borne acyclique a un facteur multiplicatif 1 − H₂(δ) ; le théorème 8 est une somme directe pour le coût en information, pas pour la longueur ni pour le rang ; l’article ne contient pas la version linéaire sur un corps quelconque que le cycle 89 emploie. Les deux textes de Haemers sont cités tous les deux par l’article, sous les références [9] et [13] : la question « Haemers 1978 ou Haemers 1979 » se règle en gardant les deux.

## Sources

- Z. Bar-Yossef, Y. Birk, T. S. Jayram et T. Kol, « Index Coding With Side Information », IEEE Transactions on Information Theory 57 (3), mars 2011, p. 1479–1494, doi:10.1109/TIT.2010.2103753 ; PDF libre sur la page de Y. Birk au Technion, copie locale dans `bibliotheque/12-comptage-sat-et-codage-d-index/bar-yossef-2011/` (hors git) `[lu]` : pages 1479 à 1494 lues sur l’image ; formules des théorèmes 3, 6, 8, 11 et 12, de la définition 2 et de la proposition 1 relues sur des agrandissements à 220 points par pouce.
- Références de l’article (Haemers 1979, Haemers 1978, Birk 2006, Bar-Yossef 2004, Chakrabarti 2001, Lovász 1972, Peeters 1996, Lubetzky 2009 et les autres) `[non lu]` : cités d’après l’article ; détail dans le [fichier des travaux antérieurs](../../../laboratoire/02_LITERATURE/codage-d-index-minrang-travaux-anterieurs.md).

## Non vérifié

- Les preuves des lemmes 1 et 2 (p. 1485–1486) et de l’annexe (p. 1492–1493) ont été suivies dans leurs grandes lignes, sans refaire chaque cas.
- Le point 7 de « Comment la preuve marche » est une inférence du rédacteur : il n’est pas dans l’article.
- Rien ici ne dit si la borne acyclique pour des codes non linéaires se transporte aux mesures du cycle 89 : l’article ne traite que des entrées binaires et un bit par récepteur.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md`](../../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md)
