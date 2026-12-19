---
aliases:
  - "Famille 106 · Trouver un grand ensemble de sommets sans arête dans un graphe à trois couleurs"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-106/README.md"
---

# Famille 106 · Trouver un grand ensemble de sommets sans arête dans un graphe à trois couleurs

Statut — Prépublication d’OpenAI. Appui ciblé au critère d’état essentiel de CYC-0040.  
Relevé — 2026-11-28  
Mots-clés — coloration de graphes, ensemble indépendant, réduction de 3-SAT, influence d’une variable, états partagés  
Concepts — promesse, decision, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Comment distinguer un graphe coloriable avec trois couleurs d’un graphe où tout ensemble de sommets sans arête est très petit ?** Le manuscrit transforme une formule en graphe. Si elle est satisfaisable, les sommets se répartissent en trois classes sans arête intérieure. Dans le cas contraire, tout ensemble sans arête reste sous une fraction fixée à l’avance du nombre de sommets.

**Comment reconnaître qu’un état partagé est essentiel à partir de son influence booléenne ?** Sous un mot uniforme, le carré D_i² vaut le quart de la probabilité qu’un retournement du bit i change le verdict. Sa stricte positivité équivaut à l’existence d’un état où ce retournement compte.

**Pourquoi un seuil d’influence positif fixe manquerait-il des états indispensables ?** Avec s sites liés et le port fixé à un, seul le mot tout à un est admis. Chaque site est essentiel avec D_i² égal à 2 puissance −(s+1), qui tend vers zéro.

## En mots simples

Si trois couleurs suffisent, la classe de couleur la plus nombreuse contient au moins un tiers des sommets et aucune arête intérieure. Mais on ne connaît pas la coloration quand on reçoit le graphe. La preuve construit un graphe où des réponses compatibles placent les sommets sur un cercle. Trois arcs du cercle donnent alors les couleurs. À l’inverse, un ensemble trop grand sans arête révélerait des coordonnées assez influentes pour répondre aux tests que le cas défavorable impose de manquer.

## Ce qui a débloqué

- **Familles** — réduction, géométrisation
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Placer les sommets sur le cercle et les colorier selon trois arcs de même longueur. — ancrage : « Deux voisins sont séparés d’au moins $3/8$ de tour, si bien que trois arcs d’un tiers de tour donnent la coloration. »
- **Hypothèse qui rend l’outil applicable** — Dans le cas favorable, partir de réponses compatibles avec chacun des tests de projection. — ancrage : « Des réponses qui satisfont tous les tests associent une position sur un cercle à chaque sommet. »
- **Forme d’obstacle levé** — Garantir à la fois une coloration à trois couleurs dans un cas et l’absence de tout grand ensemble indépendant dans l’autre. — ancrage : « Si $F$ est satisfaisable, les $n$ sommets du graphe sont colorables avec trois couleurs. Si $F$ est insatisfaisable, tout ensemble indépendant a **strictement moins** de $\delta n$ sommets. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux états binaires, une influence positive peut décroître avec le nombre de sites au point de passer sous tout seuil positif fixé.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi de M1, notamment le § 2 pour le jeu source et la dépendance en peu de coordonnées, et le § 8 pour l’alignement.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sanjeev Arora, Carsten Lund, Rajeev Motwani, Madhu Sudan et Mario Szegedy, *Proof Verification and the Hardness of Approximation Problems* | 1998 | M1, p. 3–4. La vérification probabiliste donne l’écart initial du jeu de projection à complétude parfaite. [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=19) | à verser |
| Ran Raz, *A Parallel Repetition Theorem* | 1998 | M1, p. 4. La répétition parallèle abaisse la valeur des jeux dans le cas négatif. [M1, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=21) | à verser |
| Irit Dinur et David Steurer, *Analytical approach to parallel repetition* | 2014 | M1, p. 4. Le théorème 6.2 donne la taille et la valeur du jeu répété pour un nombre fixé de répétitions. [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=20) | à verser |
| Irit Dinur, Subhash Khot, Guy Kindler, Dor Minzer et Muli Safra, *Towards a proof of the 2-to-1 games conjecture?* | 2025 | M1, p. 4. Le jeu non pondéré à projections définies partout est pris dans la formulation du théorème 1.3. [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=20) | à verser |
| Irit Dinur, Venkatesan Guruswami, Subhash Khot et Oded Regev, *A new multilayered PCP and the hardness of hypergraph vertex cover* | 2005 | M1, p. 3 et 6. Le remplacement progressif des questions s’inspire des projections entre couches de leur vérificateur. [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=20) | à verser |
| Tim Austin, *On the failure of concentration for the ℓ∞-ball* | 2016 | M1, p. 4–5. L’approximation continue par un nombre borné de coordonnées permet de repérer une coordonnée influente indépendamment de la dimension. [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=19) | à verser |
| Edward J. McShane, *Extension of range of functions* | 1934 | M1, p. 9. La formule d’extension prolonge chaque fonction de la grille au tore en conservant sa borne de variation. [M1, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=21) | à verser |
| Frank P. Ramsey, *On a problem of formal logic* | 1930 | M1, p. 17–19. Un sous-ensemble homogène pour les profils de probabilités discrétisés sert à choisir une loi commune d’alignement. [M1, réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=21) | à verser |
| William T. Trotter et Peter Winkler, *Ramsey theory and sequences of random variables* | 1998 | M1, p. 17. L’extraction de motifs probabilistes homogènes est reprise pour les alignements, dont le manuscrit refait la preuve. [M1, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=21) | à verser |
| John von Neumann, *Zur theorie der gesellschaftsspiele* | 1928 | M1, p. 17. Le minimax fini échange les choix de lois sur les couleurs de motifs et sur les sous-ensembles. [M1, réf. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf#page=21) | à verser |

## Le problème et le résultat du manuscrit

Un ensemble de sommets est *indépendant* si aucune arête ne relie deux de ses membres. Si trois couleurs suffisent pour colorier les sommets d’un graphe en donnant des couleurs différentes aux voisins, l’une des couleurs couvre au moins un tiers des sommets. Ses sommets forment donc un grand ensemble indépendant. La difficulté est de tirer parti de cette garantie quand on reçoit seulement le graphe.

**M1, unique manuscrit de la famille.** Pour chaque réel **fixé** $0<\delta<1/3$, il existe une réduction déterministe qui transforme toute formule booléenne $F$ en 3-CNF explicite en un graphe fini simple, non orienté, non pondéré et non vide. Si $F$ est satisfaisable, les $n$ sommets du graphe sont colorables avec trois couleurs. Si $F$ est insatisfaisable, tout ensemble indépendant a **strictement moins** de $\delta n$ sommets. La construction et la taille de sa sortie sont polynomiales en la longueur binaire de $F$. Le degré et les constantes du polynôme peuvent dépendre de $\delta$. Pour tous entiers fixés $3\leq k\leq c$, distinguer un graphe $k$-colorable d’un graphe qui exige plus de $c$ couleurs est donc NP-difficile. En effet, on choisit $0<\delta<\min(1/3,1/c)$ et toute coloration en $c$ couleurs fournirait une classe d’au moins $n/c$ sommets. [M1, p. 1, théorème 1.1 et corollaire 1.2] · [Manuscrit du 24 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026/Hardness-of-finding-large-independent-sets-in-three-colorable-graphs-September-24-2026.pdf)

La preuve passe par *Label Cover*, où deux réponses doivent être compatibles avec une projection. Des réponses qui satisfont tous les tests associent une position sur un cercle à chaque sommet. Deux voisins sont séparés d’au moins $3/8$ de tour, si bien que trois arcs d’un tiers de tour donnent la coloration. Dans l’autre cas, les auteurs associent à chaque ensemble indépendant des fonctions dont ils contrôlent la dépendance en chaque coordonnée. Les tirages à probabilités rationnelles sont traduits en copies de sommets pour obtenir exactement la loi voulue sur un graphe explicite. La borne finale de densité est $6\varepsilon+2\varepsilon=8\varepsilon<\delta$. [M1, p. 4, théorème 2.1, p. 7–8, proposition 3.1 et lemme 3.2, p. 16, preuve du théorème 1.1]

## Ce qui se transfère au test des états partagés

**Fait du manuscrit.** M1 moyenne une fonction $H$ sur la seule coordonnée $i$ avec l’opérateur $E_i$, puis mesure $D_i(H)=\lVert H-E_iH\rVert_2$. Sur un produit de cercles à coordonnées uniformes indépendantes, pour des fonctions à valeurs dans $[-1,1]$ et de constante de Lipschitz bornée par $L$ pour la distance du maximum, le lemme donne des seuils indépendants du nombre de coordonnées. À $L$ et $\varepsilon>0$ fixés, il existe $\beta>0$ et un entier $K$ tels qu’une fonction de moyenne nulle et de moyenne quadratique supérieure à $\varepsilon$ a au moins une coordonnée avec $D_i\geq\beta$. Au plus $K$ coordonnées ont $D_i\geq\beta/2$. [M1, p. 5, lemme 2.3]

**Fait du laboratoire.** Dans CYC-0040, un état est essentiel si, les autres bits de frontière étant fixés, son basculement peut changer le verdict du bloc. Sur une tranche binaire, les agents cherchent par 2-SAT un modèle où le littéral de cet état satisfait à lui seul une clause. Dans la famille de liaisons du cycle, la projection impose $y_j=u$ à chaque site lié. [Démonstration de CYC-0040](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md) · [Rapport et contrôles du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Inférence et contrôle.** On peut reprendre l’opération de moyenne sur une coordonnée avec un mot de bits uniforme $X$, le verdict $H(X)\in\{0,1\}$ et le mot $X^{(i)}$ obtenu en retournant le bit $i$. La moyenne des deux verdicts vaut leur valeur commune s’ils concordent et $1/2$ s’ils diffèrent. Par conséquent,

$$D_i(H)^2=\tfrac14\Pr\bigl[H(X)\ne H(X^{(i)})\bigr].$$

La stricte positivité est donc exactement le critère d’état essentiel des agents. Sa valeur peut être minuscule sur leur propre famille. Fixons $u=1$ dans un bloc de $s$ sites liés. Seul le mot tout à un est accepté. Pour chaque site $i$, seuls ce mot et son voisin basculé en $i$ changent de verdict. Il en résulte $D_i^2=2^{-(s+1)}$. Une énumération des $4$, $64$ et $1\,024$ mots pour $s=2,6,10$ a retrouvé respectivement $1/8$, $1/128$ et $1/2\,048$ pour le premier site. Par symétrie, tous les sites ont la même valeur. Un seuil positif fixe finirait par les écarter tous. Le témoin exact recherché par 2-SAT reste décisif dans ce cas.

**Verdict.** L’opérateur du manuscrit donne un contrôle quantitatif du critère de CYC-0040 et explique pourquoi un seuil d’influence fixe manquerait des états indispensables. La réduction de coloration établit une difficulté sous promesse. Elle laisse ouverte l’existence d’un décideur polynomial pour 3-SAT.

**Portée des vérifications.** Le texte paginé a servi à suivre la réduction et à contrôler ses conditions. Les pages PDF 1, 5, 7 et 16 ont été relues en image à 200 dpi, en particulier sur les seuils stricts, les multiplicités et l’ordre des quantificateurs. L’index du dépôt associe au manuscrit la déclaration `OAI.LargeIndependentSets.mainTheoremReal`. Ce relevé porte sur l’index. Une compilation locale, une reproduction complète de la réduction et un audit par un lecteur indépendant restent à faire. [Index Lean de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liaisons

- éprouve : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (teste l’influence des états essentiels reconnus dans)

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-106/README.md`](../../../fiches/openai-math-106/README.md)
