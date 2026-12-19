---
aliases:
  - "Jeux uniques et seuils d’approximation — ce que mesure la valeur d’un cercle signé"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-102/README.md"
---

# Jeux uniques et seuils d’approximation — ce que mesure la valeur d’un cercle signé

Statut — Lecture de cinq prépublications et contre-épreuve sur la promesse de CYC-0037. Formalisations signalées par le dépôt, sans compilation locale.  
Relevé — 2026-11-28  
Mots-clés — Unique Games, Max-Cut, Vertex Cover, Min-UnCut, cycles dirigés, relaxation semi-définie, cercle signé  
Concepts — promesse, decision, comptage, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Comment fabriquer des contraintes presque toutes compatibles dans un cas, alors que dans l’autre cas aucun choix d’étiquettes n’en satisfait même une petite fraction ?** Le premier manuscrit construit un graphe biparti où les étiquettes des deux extrémités d’une arête doivent différer d’un décalage prescrit. Les deux erreurs sont fixées avant la taille de l’alphabet. Les autres manuscrits construisent directement des écarts pour quatre problèmes de graphes.

**Pourquoi l’optimum et la relaxation valent-ils tous deux un sur le cercle signé à clauses disjointes ?** Le couplage du cycle 37 construit une affectation qui satisfait toutes les fenêtres et toutes les clauses. La relaxation normalisée admet cette affectation et sa valeur ne peut dépasser un.

**Quelle donnée distingue alors les clauses positives sur 1,2,4 et sur 1,3,5 dans le cercle à six lampes ?** La première laisse 18 modèles et la seconde 19 parmi les vingt mots du cercle. La meilleure fraction de contraintes satisfaites est identique dans les deux cas.

## En mots simples

Un sommet doit garder la même étiquette pour toutes les arêtes qui le touchent. On voudrait fabriquer deux sortes de graphes que la meilleure proportion d’arêtes satisfaites distingue nettement. Dans un cas, un même étiquetage satisfait presque tout. Dans l’autre, même le meilleur étiquetage satisfait seulement une petite fraction des arêtes. Un tel écart renseigne sur la meilleure valeur atteignable, alors que plusieurs nombres de solutions peuvent donner exactement la même valeur.

## Ce qui a débloqué

- **Familles** — réduction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Transformer la formule en un jeu sur un graphe biparti simple et non pondéré. — ancrage : « Pour tout couple fixé $0<\varepsilon,\delta<1/2$, une réduction déterministe de 3-SAT construit un graphe biparti simple non pondéré. »
- **Hypothèse qui rend l’outil applicable** — Fixer les erreurs de complétude et de correction avant de choisir l’alphabet et la borne polynomiale. — ancrage : « L’alphabet et le polynôme de temps peuvent dépendre des deux erreurs, choisies avant eux. »
- **Forme d’obstacle levé** — Faire correspondre aux deux cas de la formule deux régions disjointes pour la meilleure proportion d’arêtes satisfaites. — ancrage : « Une formule satisfaisable donne une valeur au moins $1-\varepsilon$, une formule insatisfaisable une valeur au plus $\delta$. »
- **Ce que l’outil ne donne pas** — L’instance témoin exigée pour le corollaire sur une relaxation ne peut pas provenir de la classe locale où une affectation satisfait tout.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi de M1 à M5, y compris le § 8 et l’annexe A de M1 pour les corollaires sur l’approximation. [Liste complète des 35 travaux](../../../laboratoire/02_LITERATURE/openai-math-102-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Johan Håstad, *Some optimal inapproximability results* | 2001 | M1, p. 18 et 30, M2, annexe A, et M4, p. 7. Le point de départ est un écart de satisfaction pour des équations de parité à trois variables. Le décodage de M1 reprend aussi l’échantillonnage de la masse de Fourier. [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf#page=56) | à verser |
| Subhash Khot, Dor Minzer et Muli Safra, *Pseudorandom sets in Grassmann graph have near-perfect expansion* | 2023 | M1, p. 23–25, M2, annexe A, et M5, p. 5. L’expansion sur les sous-espaces contrôle l’accord et fonde la garantie de correction des jeux deux-vers-un. [M1, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf#page=57) | à verser |
| Irit Dinur et David Steurer, *Analytical approach to parallel repetition* | 2014 | M1, p. 33, et M3, p. 4. La répétition du jeu de projection abaisse sa valeur dans le cas négatif. [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf#page=56) | à verser |
| Elchanan Mossel, Ryan O’Donnell et Krzysztof Oleszkiewicz, *Noise stability of functions with low influences: Invariance and optimality* | 2010 | M1, p. 39 et 49, M2, p. 5, et M4, p. 6. La stabilité sous le bruit contrôle les fonctions de faible influence. M4 reprend les identités gaussiennes sous-jacentes. [M1, réf. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf#page=57) | à verser |
| Prasad Raghavendra, *Approximating NP-hard Problems: Efficient Algorithms and Their Limits* | 2009 | M1, p. 40–41. La thèse fournit la relaxation, le théorème 7.9 sur un témoin fixé et le vérificateur dont les poids sont rationalisés. [M1, réf. 37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf#page=57) | à verser |
| Irit Dinur, Subhash Khot, Guy Kindler, Dor Minzer et Muli Safra, *Towards a proof of the 2-to-1 games conjecture?* | 2025 | M2, annexe A, M3, p. 4, M4, p. 22, et M5, p. 5. La construction des jeux de projection fournit les instances sources ou le mécanisme de conseil partagé, selon le manuscrit. [M2, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/paper.pdf#page=37) | à verser |
| Bradley Efron et Charles Stein, *The jackknife estimate of variance* | 1981 | M3, p. 12 et 19. La décomposition orthogonale sur le produit relie variance et moyennes conditionnelles sur chaque coordonnée. [M3, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/paper.pdf#page=24) | à verser |
| Ehud Friedgut, *Boolean functions with low average sensitivity depend on few coordinates* | 1998 | M5, p. 6. L’approximation par un petit ensemble de coordonnées, transférée à un biais dyadique fixe, fournit des listes d’étiquettes bornées. [M5, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/paper.pdf#page=29) | à verser |

## Résultat

Sur le cercle signé de CYC-0037, deux formules de six variables peuvent satisfaire **100 % des contraintes**, l’une avec **18** affectations et l’autre avec **19**. Le corollaire 8.1 de la famille 102 compare la meilleure fraction de contraintes satisfaites à la valeur d’une relaxation mathématique. La promesse du cercle force ces deux valeurs à 1. Ce calcul identifie précisément la condition qui manque pour appliquer le corollaire au cycle. [Démonstration du cycle, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Manuscrit *The Unique Games Theorem*, cor. 8.1, p. 40][ug]

## Ce que disent les cinq manuscrits

Les cinq textes d’OpenAI sont datés du 23 septembre 2026. Le premier construit une réduction vers les jeux uniques. Les quatre autres présentent des réductions directes à partir de résultats antérieurs de dureté. Une réduction transforme l’entrée en temps polynomial et garantit un écart entre les valeurs possibles dans le cas OUI et dans le cas NON. Un algorithme polynomial déterministe franchissant le seuil indiqué permettrait alors de décider 3-SAT en temps polynomial. Cette implication laisse la question P contre NP ouverte. [Catalogue, famille 102][catalogue]

| Prépublication et repère | Problème, seuil et conditions selon le texte |
|---|---|
| [*The Unique Games Theorem*, th. 1.1, p. 2][ug] | On maximise la fraction d’arêtes satisfaites par un étiquetage. Pour tout couple fixé $0<\varepsilon,\delta<1/2$, une réduction déterministe de 3-SAT construit un graphe biparti simple non pondéré. Une formule satisfaisable donne une valeur au moins $1-\varepsilon$, une formule insatisfaisable une valeur au plus $\delta$. Les arêtes imposent des translations sur $\mathbb F_2^s$. L’alphabet et le polynôme de temps peuvent dépendre des deux erreurs, choisies avant eux. |
| [*A Direct Proof of Optimal Max-Cut Hardness*, th. 1.1, p. 1 et discussion p. 2][mc] | Une coupe doit atteindre au moins la fraction $\alpha$ du nombre maximal d’arêtes traversées. Le seuil de dureté est strict du côté inférieur, $\alpha_{\rm GW}<\alpha\leq1$, avec $\alpha_{\rm GW}=0{,}878567\ldots$, sur les graphes simples non pondérés. L’arrondi aléatoire de la relaxation semi-définie de Goemans–Williamson explique la constante. Pour établir la dureté contre les algorithmes, les auteurs partent de jeux de projection affines deux-vers-un à complétude imparfaite. |
| [*The Factor-Two Hardness Threshold for Vertex Cover*, th. 1.1 et cor. 1.2, p. 1, source p. 2][vc] | Une couverture de sommets rencontre toutes les arêtes. Pour chaque entier fixé $m\geq4$, sa densité minimale dans le graphe simple non pondéré est strictement inférieure à $1/2+1/m$ dans le cas OUI et strictement supérieure à $1-1/m$ dans le cas NON. Le rapport des seuils tend vers 2, d’où la dureté pour tout facteur fixé $1\leq\alpha<2$. Le paramètre fixe compte ici, car le gain permis par certains algorithmes tend vers zéro avec la taille. Le texte part de *Label Cover* à complétude parfaite. |
| [*Constant-factor hardness of Min-UnCut*, th. 1.1, p. 2–3][mu] | On minimise le nombre d’arêtes qui restent du même côté d’une bipartition. Pour tout entier fixé $K\geq2$, la réduction produit un graphe simple non orienté non pondéré et un entier $k\geq1$. L’optimum est au plus $k$ dans le cas OUI et strictement supérieur à $Kk$ dans le cas NON. Cela couvre tout facteur réel fixé $C>1$ en prenant $K\geq C$. Le départ est un écart sur des équations à trois variables modulo deux. Bien que Min-UnCut vaille le nombre total d’arêtes moins Max-Cut, une erreur relative sur Max-Cut peut dépasser le coût optimal des arêtes restantes. |
| [*Constant-factor hardness of directed feedback vertex set*, th. 1.1, p. 2, méthode p. 3][df] | On retire le minimum de sommets pour détruire tous les cycles dirigés. Pour chaque réel fixé $A\geq1$, une réduction déterministe depuis un problème à promesse NP-difficile produit un graphe orienté non pondéré, sans boucles, et un entier positif $k$. Le minimum est au plus $k$ dans le cas OUI et strictement supérieur à $Ak$ dans le cas NON. Les arcs de sens opposés entre deux sommets sont permis. La source est le théorème des jeux deux-vers-un à complétude imparfaite. |

## Le témoin nécessaire au transfert

**[Manuscrit]** Le corollaire 8.1 requiert « Let $J$ be a fixed $\Lambda$-instance with $A=\mathrm{OPT}(J)<B=\mathrm{SDP}_R(J)$. » Le langage $\Lambda$ est une famille finie de prédicats booléens sur un domaine fini, d’arité bornée. Les poids rationnels des contraintes sont positifs ou nuls et de somme 1. Il faut une instance témoin où la relaxation semi-définie de Raghavendra dépasse strictement la meilleure valeur d’une affectation. Pour tout $0<\eta<(B-A)/2$ fixé, la conclusion porte sur des instances du langage dont l’optimum est au moins $B-\eta$ ou au plus $A+\eta$. Le corollaire ne prescrit aucune géométrie circulaire aux instances produites. [*The Unique Games Theorem*, §8.1, p. 39–40][ug]

**[Traduction vers CYC-0037]** Les prédicats du cercle sont les fenêtres de trois bits non tous égaux et les disjonctions signées ajoutées sur trois positions distinctes. On donne à chaque occurrence le même poids, puis on normalise la somme à 1. Le cycle suppose l’ordre circulaire fourni, au moins cinq positions, et des supports deux à deux disjoints pour les clauses ajoutées. Sous ces hypothèses, le couplage du cycle construit une affectation qui satisfait chaque contrainte. Donc $\mathrm{OPT}=1$. La relaxation de Raghavendra inclut cette affectation, et sa valeur est une moyenne de probabilités de satisfaction, toutes au plus 1. Donc $\mathrm{SDP}_R=1$ également. **Aucun cercle de cette classe ne peut servir de témoin strict $A<B$.** Un témoin trouvé sur le langage général laisserait encore à établir que la réduction atterrit dans la classe voulue et préserve la grandeur étudiée. [Résultat C-296](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-296) · [Définition de l’objectif, p. 39–40][ug]

**[Contre-épreuve finie]** Numérotons les six lampes de 1 à 6. Parmi les $2^6=64$ mots, 20 satisfont les six fenêtres circulaires. Ajoutons une clause positive sur les positions 1, 2 et 4. Elle exclut exactement `001001` et `001011`, d’où 18 modèles. Plaçons plutôt la clause sur 1, 3 et 5. Elle exclut seulement `010101`, d’où 19 modèles. Ces effectifs ont été recalculés en énumérant les 64 mots, couture comprise. Dans les deux cas, les sept contraintes peuvent être satisfaites simultanément. L’optimum et sa relaxation ne déterminent donc pas le nombre de modèles, même à taille et nombre de clauses identiques. Ce témoin ne donne aucune borne de complexité pour le comptage général. [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Exemple à six lampes et question de comptage ouverte]] · [Audit de CYC-0037](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0037-audit.md)

## Sources et portée des contrôles

Les cinq PDF, leurs notices de version et l’historique ont été consultés à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Aucune mise à jour propre à ces cinq textes n’y a été repérée. Les énoncés du tableau ont été confrontés aux passages sur les hypothèses et aux images des cinq théorèmes principaux. Les pages contrôlées en image à 216 ppp sont les pages 2 et 40 de *Unique Games*, 1 de *Max-Cut*, 1 de *Vertex Cover*, 2 de *Min-UnCut* et 2 de *Directed Feedback Vertex Set*. [Catalogue gelé][catalogue] · [Historique du dépôt][histoire]

La notice Lean décrit cinq résultats et les cinq configurations de comparateur désignent des modules de solution. Le catalogue YAML consulté répertorie explicitement *Unique Games*, *Max-Cut* et *Vertex Cover*. Pour *Max-Cut*, le module de solution invoque le théorème de réduction aux jeux uniques par translations, tandis que le manuscrit développe sa preuve directe à partir des jeux deux-vers-un. La concordance visée est celle de l’énoncé de dureté. La lecture ciblée et la relecture adverse ont été faites par le même analyste. Les démonstrations intégrales, les dépendances transitives Lean et la compilation des comparateurs restent sans audit indépendant dans cette fiche. [Notice Lean de la famille][lean] · [Catalogue YAML][yaml] · [Module Max-Cut][leanmc] · [Théorème employé par ce module][leangame]

[catalogue]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/CONTENTS.md?plain=1#L2511-L2556
[ug]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Unique-Games-Theorem-September-23-2026/paper.pdf
[mc]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Direct-Proof-of-Optimal-Max-Cut-Hardness-September-23-2026/paper.pdf
[vc]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Factor-Two-Hardness-Threshold-for-Vertex-Cover-September-23-2026/paper.pdf
[mu]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Constant-factor-hardness-of-Min-UnCut-September-23-2026/paper.pdf
[df]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Constant-factor-hardness-of-directed-feedback-vertex-set-September-23-2026/paper.pdf
[histoire]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/history.md
[lean]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/102.md
[yaml]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml
[leanmc]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Computability/MaxCut/Main.lean#L53-L64
[leangame]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Computability/MaxCut/Games/Theorem.lean#L18-L26

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (teste la saturation de la relaxation sur le cercle de)

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-102/README.md`](../../../fiches/openai-math-102/README.md)
