---
aliases:
  - "Famille 176 · Quand un graphe aléatoire contient-il un motif donné ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-176/README.md"
---

# Famille 176 · Quand un graphe aléatoire contient-il un motif donné ?

Statut — Appui au comptage de CYC-0003 et borne pour sa variante à variables privées aléatoires.
Relevé — 2026-11-28
Mots-clés — seconde conjecture de Kahn–Kalai, graphe aléatoire, seuil d’apparition, clique à variables privées
Concepts — borne, comptage, transfert, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**À quelle densité a-t-on une chance sur deux de trouver un motif entier quand on connaît seulement le nombre moyen de copies de chacune de ses parties ?** Il faut que chaque partie, motif entier compris, ait au moins une demi-copie en moyenne. Si les arêtes sont tirées indépendamment à la même densité, multiplier le seuil correspondant par un facteur au plus logarithmique en nombre d’arêtes du motif suffit.

**Quelles espérances faut-il contrôler pour borner le seuil d’apparition d’un motif $H$ ?** À la densité $p_E$, chaque sous-graphe de $H$, y compris $H$, a au moins une demi-copie en espérance. Le seuil pour observer une copie avec probabilité au moins $1/2$ est compris entre $p_E$ et un multiple universel de $p_E(1+\log_2 |E(H)|)$.

**Que représente une clique parmi les variables privées tirées au hasard dans le cycle 3 ?** On relie $i$ et $j$ lorsque $y_{ij}=1$. Fixer exactement $k$ publiques à zéro est permis si leurs sommets forment une clique. L’espérance du nombre de tels réglages est $\binom nk p^{\binom k2}$ sous indépendance des bits privés.

## En mots simples

Un motif peut apparaître plusieurs fois dans le même tirage et manquer dans beaucoup d’autres. Une moyenne ne donne donc pas directement la chance de le voir. La preuve organise les copies partielles en chemins dont les étapes ajoutent des arêtes distinctes. Un même tirage sert à plusieurs choix possibles sans que les étapes suivantes aient à consulter de nouveau les arêtes déjà ajoutées. En réunissant les tirages réussis, on finit par obtenir un chemin qui contient une copie entière.

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Remplacer la recherche d’une copie entière par celle d’un chemin complet dans un arbre d’extensions.
- **Sphère d’accueil** — probabilités
- **Outil** — Réutiliser un même tirage à tous les nœuds d’un arbre de copies emboîtées. — ancrage : « À une étape de réduction, un même ensemble aléatoire d’arêtes est proposé à tous les nœuds. »
- **Hypothèse qui rend l’outil applicable** — Sur un chemin, les étapes ajoutent des ensembles d’arêtes disjoints. — ancrage : « Sur chaque chemin, les arêtes ajoutées aux étapes successives sont disjointes. »
- **Forme d’obstacle levé** — Maîtriser l’échec des descendants alors que les branches réutilisent le même tirage. — ancrage : « La disjonction sur le chemin garantit que les descendants ne consultent aucune arête de l’extension entrante. Elle permet de contrôler leur échec malgré le tirage partagé. »
- **Ce que l’outil ne donne pas** — L’exemple du couplage parfait empêche de supprimer la perte logarithmique dans un encadrement uniforme.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Dans un graphe à $n$ sommets, on conserve chaque arête indépendamment avec la même probabilité $p$. Pour avoir une chance raisonnable de trouver un motif $H$, il faut déjà que chacune de ses parties apparaisse assez souvent en moyenne. Le seul manuscrit de la famille, publié par OpenAI le 24 septembre 2026, démontre que cette condition nécessaire suffit après multiplication de la densité par un facteur au plus logarithmique en nombre d’arêtes du motif.

Plus précisément, soit $H$ un graphe simple fini à au plus $n$ sommets, avec $n\ge2$ et $h\ge1$ arêtes. Il peut varier avec $n$. Une copie est un sous-graphe isomorphe à $H$ et les arêtes supplémentaires sont autorisées. On note $p_c(n,H)$ la plus petite densité qui donne au moins une chance sur deux de trouver une copie. On note $p_E(n,H)$ la plus petite densité pour laquelle **tout** sous-graphe $F\subseteq H$, y compris $H$, a au moins une demi-copie en espérance. Le théorème donne, avec $e$ la base du logarithme naturel,

$$
p_E(n,H)\ \le\ p_c(n,H)\ \le\
\min\{1,\,2048e^{50}p_E(n,H)(1+\log_2 h)\}.
$$

La preuve donne même une probabilité d’au moins $2/3$ à la densité de droite. Pour un couplage parfait sur $n$ sommets, $n$ pair, le manuscrit rappelle que les deux seuils sont respectivement d’ordre $1/n$ et $(\log n)/n$. Un sommet isolé suffit à empêcher le couplage. Cet exemple explique la perte logarithmique dans une borne uniforme. [M1, p. 1, théorème 1.1, p. 2, §1.1, et p. 11, conclusion de la preuve] · [Manuscrit, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/paper.pdf)

**Comment la preuve réutilise un tirage.** Les auteurs construisent un arbre de copies emboîtées. Sur chaque chemin, les arêtes ajoutées aux étapes successives sont disjointes. À chaque nœud, la probabilité que l’extension contienne un ensemble imposé $J\ne\varnothing$ est au plus $\sigma^{|J|}$, avec $\sigma=128p_E(n,H)$. Les capacités entières positives des niveaux, qui bornent le nombre d’arêtes à ajouter, croissent d’un facteur au moins 16. À une étape de réduction, un même ensemble aléatoire d’arêtes est proposé à tous les nœuds. On ajoute une extension source à ce tirage, on rééchantillonne une extension compatible avec l’union, puis on conserve la partie de cette extension encore absente du tirage. La disjonction sur le chemin garantit que les descendants ne consultent aucune arête de l’extension entrante. Elle permet de contrôler leur échec malgré le tirage partagé. Chaque réduction réussie divise toutes les capacités par deux, avec arrondi inférieur. Après un nombre logarithmique de réussites, les tirages réunis contiennent un chemin complet, donc une copie. L’arbre peut contenir des branches aux étiquettes qui se chevauchent. [M1, p. 4, lemme 2.1, p. 6, théorème 3.1 et lemme 3.2, p. 7, figure 1, p. 9–11, lemme 4.1 et application]

## Ce que les agents ont établi

CYC-0003 étudie une formule avec $n\ge3$ variables publiques $x_i$ et $m=\binom n2$ variables privées $y_{ij}$, une par clause $(x_i\lor x_j\lor y_{ij})$. Si l’ensemble des zéros publics est fixé et compte $k$ sommets, les $\binom k2$ paires internes imposent chacune $y_{ij}=1$. Les autres variables privées sont libres. Les agents en tirent un compte exact en $n+1$ termes. Ils démontrent aussi une borne d’écriture pour les algorithmes qui matérialisent séparément les clés positives de chaque frontière. [Bilan de CYC-0003](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md) · [Affirmation C-008](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-008)

## Ce qui se transfère

**[Inférence]** Fixons cette fois les bits privés et dessinons une arête $ij$ quand $y_{ij}=1$. Un ensemble de $k$ zéros publics est admissible exactement lorsque ses sommets forment une clique dans ce graphe. Si les bits privés sont indépendants de paramètre $p$, le nombre moyen de réglages publics admissibles à $k$ zéros vaut donc $\binom nk p^{\binom k2}$, par linéarité de l’espérance. Pour $p=1/2$, multiplier cette moyenne par $2^m$ retrouve le terme de comptage des agents. Pour $2\le k\le n$, le théorème de M1 encadre en outre la densité à laquelle au moins la moitié des tirages privés admettent **un** réglage public à $k$ zéros. Il s’applique avec $H=K_k$ et $h=\binom k2$. L’indépendance concerne ici les bits privés tirés avant de chercher un réglage public.

**Contrôle sur quatre sommets.** Pour les 64 réglages privés et les 16 réglages publics, l’énumération des clauses et celle des cliques donnent le même verdict sur chacun des 1 024 couples. Les comptes par nombre de zéros, de zéro à quatre, sont $64,256,192,32,1$, soit les **545 modèles** de CYC-0003. À trois zéros, les 32 modèles se répartissent sur seulement **23 réglages privés**. À $p=1/2$, le nombre moyen de triangles vaut donc $32/64=1/2$, et la probabilité d’en avoir au moins un vaut $23/64$. L’écart vient des graphes qui portent plusieurs triangles. Avec les constantes du théorème, la densité majorante vaut ici 1.

**Verdict.** Le premier moment des copies retrouve le comptage par couche de C-008. Le théorème ajoute une garantie d’existence sur des tirages privés indépendants. La borne d’écriture de CYC-0003 dépend de la largeur de toute décomposition et de la survie de chaque clé. Un résultat sur la fréquence des cliques dans un tirage laisse ces deux obligations à la preuve locale.

**Portée des contrôles.** Texte paginé lu sur les 12 pages. Les énoncés, le schéma de dépendance et la dernière constante ont été comparés au rendu à 200 ppp des pages 1, 4, 6, 7, 10 et 11. La contre-lecture a distingué les copies ordinaires, l’espérance et la probabilité d’existence. L’index de formalisation fourni référence la déclaration Lean `OAI.LeanBlast.SecondKahnKalai.secondKahnKalaiBounds` dans `OAI/Combinatorics/GraphThreshold/Main.lean`. Cette lecture constate l’entrée d’index. Le terme de preuve, la compilation en amont et sa reproduction locale n’ont pas été vérifiés. Le test exhaustif concerne quatre sommets. Les vérifications ont été réalisées par un lecteur unique, sans audit indépendant de la preuve générale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 11 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-second-Kahn-Kalai-conjecture-September-24-2026/paper.pdf#page=11)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| T. Tran, *Fractional expectation thresholds and the “second” Kahn–Kalai conjecture* | 2026 | M1 [16], p. 3 et 9. Maximiser le nombre normalisé de copies donne les extensions conditionnelles de l’arbre. M1 prouve le couplage nécessaire pour les réutiliser. | à verser |
| E. Mossel, J. Niles-Weed, N. Sun et I. Zadik, *A Bayesian proof of the spread lemma* | 2025 | M1 [10], p. 3–4. Une extension est plantée dans le tirage, puis une autre est rééchantillonnée selon la loi conditionnelle de leur union. | à verser |
| E. Mossel, J. Niles-Weed, N. Sun et I. Zadik, *On the second Kahn–Kalai conjecture* | 2022 | M1 [11], p. 9. L’équation 5 est un précédent de l’identité de comptage des copies employée pour construire les extensions. | à verser |
| S. Lovett, N. Solomon et J. Zhang, *From DNF compression to sunflower theorems via regularity* | 2019 | M1 [9], p. 3. L’argument de la revendication 29 est un antécédent du conditionnement sur un noyau commun. | à verser |
| R. Alweiss, S. Lovett, K. Wu et J. Zhang, *Improved bounds for the sunflower lemma* | 2021 | M1 [1], p. 3. L’extraction à partir d’un noyau maximal qui viole une borne précède le contrôle de dispersion des extensions. | à verser |
| P. Erdős et A. Rényi, *On the existence of a factor of degree one of a connected random graph* | 1966 | M1 [6], p. 2. Le seuil du couplage parfait justifie sur un exemple la nécessité de la perte logarithmique dans un énoncé uniforme. | à verser |
| J. Kahn et G. Kalai, *Thresholds and expectation thresholds* | 2007 | M1 [8], p. 1–2. Les exemples du couplage parfait et du cycle couvrant expliquent l’ordre du facteur logarithmique. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-176/README.md`](../../../fiches/openai-math-176/README.md)
