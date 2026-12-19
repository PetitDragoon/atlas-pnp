---
aliases:
  - "Famille 173 · Le second voisinage de Seymour et le couplage des clauses"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-173/README.md"
---

# Famille 173 · Le second voisinage de Seymour et le couplage des clauses

Statut — Appui local à la construction du témoin de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — graphe orienté, distance deux, couplage biparti, chemin augmentant, clauses disjointes  
Concepts — decision, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Dans un réseau de flèches, peut-on toujours partir d’un point qui atteint au moins autant de destinations nouvelles au deuxième pas qu’au premier ?** Oui, si le réseau est fini, non vide, sans boucle et sans paire de flèches opposées. Chaque destination compte une seule fois, même si plusieurs chemins y mènent. Un point sans flèche sortante réalise l’égalité.

**Quels sommets comptent au second voisinage dans le résultat de Seymour ?** On compte les destinations distinctes à distance orientée exactement deux, après exclusion des voisins directs. Dans tout graphe orienté simple fini non vide sans arcs opposés, au moins un sommet en a autant ou davantage que de voisins sortants directs.

**Comment libérer un bloc déjà attribué dans le couplage du cycle 37 ?** Un chemin alternant va d’une clause libre à un bloc libre en traversant des affectations existantes. Inverser ses arêtes de couplage apparie une clause de plus. L’existence du chemin vient de Hall et de la disjonction des supports dans ce cycle.

## En mots simples

Deux chemins qui partent du même point peuvent mener à la même destination. Un deuxième pas peut aussi ramener vers un voisin déjà compté. Ces recouvrements rendent le nombre de chemins trompeur. La preuve suppose que chaque point atteint trop peu de destinations nouvelles et en déduit des exigences incompatibles sur des ensembles de points.

## Ce qui a débloqué

- **Familles** — contradiction, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Passer du voisinage d’un sommet à des inégalités simultanées sur les ensembles de sommets d’un graphe agrandi.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Convertir le retrait des paires en conflit en un problème de couverture dans un graphe biparti. — ancrage : « Le manuscrit traduit ce retrait en couverture d’arêtes par des sommets dans un graphe biparti. »
- **Hypothèse qui rend l’outil applicable** — Travailler sous l’hypothèse d’un contre-exemple minimal pour les sommets puis pour les arcs. — ancrage : « La preuve prend un contre-exemple de taille minimale, d’abord en nombre de sommets, puis en nombre d’arcs. »
- **Forme d’obstacle levé** — Éliminer les conflits sans perdre le contrôle des points laissés à découvert. — ancrage : « Elle conserve tout membre initialement sans conflit et borne le nombre d’éléments retirés en tenant compte des points encore découverts **après** le retrait. »
- **Ce que l’outil ne donne pas** — Le chemin de réattribution du transfert construit un témoin. Le nombre total de prolongements sous la promesse de disjonction reste à déterminer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

À partir d’un sommet, combien de destinations nouvelles atteint-on au deuxième pas ? Dans tout graphe orienté fini d’au moins un sommet, il existe un sommet $v$ d’où l’on atteint au moins autant de sommets à distance exactement deux qu’à distance un, soit $|N_1^+(v)|\leq |N_2^+(v)|$. On suit le sens des flèches, on compte une seule fois chaque destination et on exclut du second voisinage les voisins directs. Le graphe est simple, sans boucle ni paire d’arcs opposés. Il peut être déconnecté et un puits vérifie l’égalité $0=0$. M1 est l’unique manuscrit de la famille. [M1, p. 1, théorème 1.1] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf)

La preuve prend un contre-exemple de taille minimale, d’abord en nombre de sommets, puis en nombre d’arcs. Elle remplace chacun de ses $n$ sommets par un tournoi transitif sur $m>n$ sommets. Pour tout ensemble non vide et propre $U$ du nouveau graphe, elle obtient $|U|+|F^2(U)|<2|F(U)|$, où $F$ réunit les destinations d’un pas et $F^2=F\circ F$. Elle montre ensuite que ces inégalités simultanées sont impossibles. L’étape décisive enlève les conflits entre deux familles de paires sur une relation binaire finie. Elle conserve tout membre initialement sans conflit et borne le nombre d’éléments retirés en tenant compte des points encore découverts **après** le retrait. Le manuscrit traduit ce retrait en couverture d’arêtes par des sommets dans un graphe biparti. [M1, p. 3, proposition 2.1 et lemme 2.2, p. 4, lemme 2.3, p. 6, lemme 3.1, p. 10–12, proposition 4.1]

## Étape du laboratoire et transfert

**Fait du laboratoire.** Dans CYC-0037, $n\geq5$ lampes forment un cercle. Chaque fenêtre de trois lampes doit contenir les deux valeurs. Les $t$ clauses supplémentaires portent chacune sur trois positions distinctes et leurs supports sont deux à deux disjoints. Les agents découpent le cercle en blocs de deux, avec un premier bloc de trois si $n$ est impair. Toute clause est reliée aux blocs qui contiennent ses littéraux. Comme $k$ clauses occupent $3k$ positions et qu’un bloc en contient au plus trois, elles touchent au moins $k$ blocs. Le théorème de Hall garantit à chaque clause un bloc distinct. On alterne alors les bits de chaque bloc en choisissant le premier bit pour satisfaire le littéral retenu. [Démonstration de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Inférence de transfert.** M1 explique comment réattribuer un choix déjà fait dans un couplage. Depuis un sommet gauche libre, on suit une arête hors couplage vers la droite, puis l’arête du couplage en sens inverse. Atteindre un sommet droit libre permet d’inverser les choix sur le chemin et d’apparier un sommet gauche de plus. Dans le cycle, la gauche représente les clauses et la droite les blocs. L’opération justifie la construction de leur témoin, y compris lorsqu’une nouvelle clause ne touche que des blocs déjà attribués. La garantie de trouver un bloc libre vient de l’inégalité de Hall établie par les agents. Orienter simplement toutes les incidences des clauses vers les blocs ferait de chaque bloc un puits, témoin immédiat du théorème 1.1 y compris dans un graphe où l’appariement échoue. [M1, p. 7, preuve du lemme 3.1, et p. 10, passage du couplage à la couverture] [Constructeur du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py)

**Essai calculé.** Pour neuf lampes, les blocs sont $B_1=(1,2,3)$, $B_2=(4,5)$, $B_3=(6,7)$ et $B_4=(8,9)$. Prenons trois clauses positives, dans l’ordre $A=(1,6,7)$, $B=(4,8,9)$ et $C=(2,3,5)$. Après les choix $A$–$B_1$ et $B$–$B_2$, les deux blocs accessibles directement à $C$ sont pris. Le chemin $C,B_1,A,B_3$ libère $B_1$ pour $C$ et donne $B_3$ à $A$. Le programme local renvoie **101100101** avec trois clauses appariées et quatre affectations de bloc. Le mot contient respectivement deux, deux et un littéraux vrais dans les clauses. Chacune des neuf fenêtres circulaires contient un ou deux bits à un. L’essai vérifie la réattribution sur cette entrée. Le nombre de mots pour un câblage disjoint quelconque demeure une question distincte.

## Contrôles et verdict

Lecture du texte paginé de M1, p. 1–15. Les pages PDF 1, 6 et 10 ont aussi été rendues et examinées à 200 dpi. La contre-lecture a contrôlé l’existence d’un sommet, la distance exacte et les sens des inégalités. En attribuant à chacune des six paires de quatre sommets étiquetés l’un des trois états possibles, l’énumération donne 729 graphes. Respectivement 144, 354, 192 et 39 d’entre eux ont un, deux, trois ou quatre sommets témoins. Ce calcul porte sur quatre sommets. L’index Lean répertorie la déclaration « OAI.SeymourSecondNeighborhood.exists_goodVertex ». Aucun journal de compilation n’a été examiné et la preuve Lean n’a pas été recompilée ici. Les contrôles de lecture et les deux calculs sont ceux d’un seul lecteur. [Index Lean de la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** La preuve fournit un appui à une étape déjà acquise de CYC-0037, la réattribution d’un bloc pour construire un modèle sous la promesse de disjonction. Le comptage général des prolongements et la décision de SAT hors de cette promesse restent ouverts dans cette comparaison.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 14 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026/paper.pdf#page=14)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| James Brantner, Greg Brockman, Bill Kay et Emma Snively, *Contributions to Seymour’s second neighborhood conjecture* | 2009 | M1 [3], p. 2–4. Le choix du contre-exemple minimal et son produit par un tournoi transitif reprennent cette construction. | à verser |
| Tyler Seacrest, *Seymour’s second neighborhood conjecture for subsets of vertices* | 2019 | M1 [20], p. 2–3. La suppression d’arcs du lemme 4 est adaptée pour renforcer l’inégalité sur les ensembles de sommets. | à verser |
| Jack Edmonds, *Systems of distinct representatives and linear algebra* | 1967 | M1 [9], p. 8. Le lien entre rang générique et couplage maximal guide le choix de mineurs simultanément non nuls. | à verser |
| Dénes Kőnig, *Graphok és matrixok* | 1931 | M1 [17], p. 10. Les chemins alternants convertissent le couplage en couverture de sommets. M1 redonne la preuve. | à verser |
| Tyler Seacrest, *The arc-weighted version of the second neighborhood conjecture* | 2015 | M1 [19], p. 12–13. Ses équivalences transportent le résultat non pondéré aux formes pondérées du corollaire 5.1. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-173/README.md`](../../../fiches/openai-math-173/README.md)
