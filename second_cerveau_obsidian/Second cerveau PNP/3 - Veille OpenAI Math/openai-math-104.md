---
aliases:
  - "Famille 104 · Des jeux à gain moyen au contrôle d’un mot absent"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-104/README.md"
---

# Famille 104 · Des jeux à gain moyen au contrôle d’un mot absent

Statut — Appui local à la vérification de CYC-0013, après projection des variables privées.  
Relevé — 2026-11-28  
Mots-clés — jeux à gain moyen, stratégies, parité, probabilité d’atteinte, diagramme de décision, mot manquant  
Concepts — decision, verification, comptage, transfert, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**De quels sommets d’un graphe peut-on partir en étant sûr que la récompense moyenne ne deviendra pas négative à long terme, quels que soient les choix de l’adversaire ?** Pour le jeu ordinaire à poids entiers, le manuscrit déterministe calcule tous les départs gagnants en temps quasipolynomial en la longueur binaire de l’entrée. Il détermine aussi les valeurs exactes et des stratégies qui conviennent simultanément pour tous les départs. Les textes sur le hasard dans le jeu et sur les priorités précisent séparément leurs garanties.

**Comment certifier qu’un support projeté omet exactement un mot du diagramme de référence ?** Sur la différence des diagrammes, un test positif au seuil un et négatif au seuil deux garantit une seule omission. Le test au seuil un dans l’autre sens exclut les intrus.

**Comment lire le mot manquant et où se situe le coût de projection ?** À chaque bit, on teste le préfixe prolongé par zéro pour conserver une branche contenant le mot. Les tests supposent les deux diagrammes déjà construits, ce qui laisse à payer la projection des variables privées.

## En mots simples

Deux joueurs déplacent un pion sur un graphe et reçoivent un gain ou une perte à chaque pas. Une partie peut durer indéfiniment, même si le graphe est fini. Pour le jeu ordinaire, on associe aux sommets des nombres entiers qui bornent les gains et on compare ces nombres dans un intervalle fini. Ces comparaisons permettent de classer tous les départs. Une stratégie qui ne regarde que la position courante suffit ensuite à obtenir la valeur garantie.

## Ce qui a débloqué

- **Familles** — flot et potentiel, décomposition
- **Sphère de départ** — combinatoire et graphes
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Comparer des potentiels entiers dans une boîte pour attribuer un camp à chaque sommet du jeu ordinaire. — ancrage : « La preuve utilise la comparaison de potentiels dans une boîte entière issue de M4, puis détermine de façon déterministe de quel côté classer les sommets. »
- **Hypothèse qui rend l’outil applicable** — Disposer du graphe explicite avec au moins une continuation possible à chaque sommet. — ancrage : « Les quatre résultats portent sur des graphes **explicitement listés**, avec au moins un arc sortant par sommet. »
- **Forme d’obstacle levé** — Déterminer les départs gagnants contre tous les choix adverses, même ceux qui dépendent de la partie passée. — ancrage : « Pour chaque départ, l’algorithme détermine s’il existe une stratégie de Max qui assure un gain au moins nul contre toute stratégie de Min, même dépendante de l’historique. »
- **Ce que l’outil ne donne pas** — Le contrôle d’un mot absent s’applique après construction des deux diagrammes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi de M1 à M4, selon les numéros de la fiche : M1 traite le jeu stochastique, M2 la parité, M3 le solveur déterministe ordinaire et M4 le solveur aléatoire. [Liste complète des 19 travaux](../../../laboratoire/02_LITERATURE/openai-math-104-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Randomized quasipolynomial-time mean-payoff games* | 2026 | M3, p. 3–6. M4 fournit la comparaison et l’itération des potentiels dans une boîte entière. M3 importe seulement la définition 2.2 et les lemmes 2.3–2.4 pour son théorème principal. [M3, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf#page=27) | [Famille 104](#les-quatre-manuscrits) |
| OpenAI, *Deterministic quasipolynomial-time mean-payoff games* | 2026 | M1, p. 3 et 8, adapte le pivot et la nouvelle pondération de M3. M2, p. 3–4, appelle son solveur déterministe de gain moyen ordinaire. [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf#page=20) | [Famille 104](#les-quatre-manuscrits) |
| Henrik Björklund et Sergei Vorobyov, *A combinatorial strongly subexponential strategy improvement algorithm for mean payoff games* | 2007 | M3, p. 5, et M4, p. 6. La perturbation entière des poids sépare les signes des sommes le long des cycles simples. [M3, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf#page=25) | à verser |
| Paweł Parys, *Parity games: Zielonka’s algorithm in quasi-polynomial time* | 2019 | M2, p. 8 et 12, M3, p. 16, et M4, p. 9 et 34. La récursion protège deux budgets et limite les appels qui les gardent à pleine précision. [M3, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf#page=27) | à verser |
| Lloyd S. Shapley, *Stochastic games* | 1953 | M1, p. 4. Le point fixe de l’opérateur actualisé donne les valeurs du jeu actualisé. [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf#page=20) | à verser |
| Daniel Andersson et Peter Bro Miltersen, *The complexity of solving stochastic games on graphs* | 2009 | M1, p. 5. Le signe d’une fonction rationnelle de l’actualisation permet de fixer un seuil commun à toutes les stratégies positionnelles. [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf#page=19) | à verser |
| Patricia Bouyer, Nicolas Markey, Jörg Olschewski et Michael Ummels, *Measuring permissiveness in parity games: Mean-payoff parity games revisited* | 2011 | M2, p. 3 et 5. Des phases de gain de longueur croissante, entre les visites à une priorité paire, garantissent les deux objectifs à la limite. [M2, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf#page=13) | à verser |

## Résultat

**Verdict.** La construction à deux issues absorbantes de M1 donne un test exact pour certifier et retrouver un mot manquant entre deux diagrammes déjà construits. Le cycle dispose d’un contrôle plus direct. Le coût susceptible d’exploser, celui de la projection des clauses sur les ports, reste entier.

## Les quatre manuscrits

Dans un jeu à gain moyen, on parcourt indéfiniment un graphe fini. Le joueur qui possède le sommet courant choisit l’arc suivant. Le gain d’une partie est la limite inférieure des moyennes des récompenses sur ses préfixes. Les quatre résultats portent sur des graphes **explicitement listés**, avec au moins un arc sortant par sommet. Leur borne commune est de la forme $2^{C(\log_2(L+2))^2}$ opérations sur bits, pour une constante absolue $C$ et la longueur binaire totale $L$ de l’entrée. Le modèle du jeu et le type de garantie diffèrent. Les pages indiquées sont celles des PDF à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`.

- **M3 · Jeu ordinaire, algorithme déterministe.** Les arcs portent des poids entiers signés. Pour chaque départ, l’algorithme détermine s’il existe une stratégie de Max qui assure un gain au moins nul contre toute stratégie de Min, même dépendante de l’historique. Le corollaire 7.1 rend aussi la valeur rationnelle exacte de chaque sommet et une stratégie par joueur, dépendant du seul sommet, optimale à tous les départs simultanément. La preuve utilise la comparaison de potentiels dans une boîte entière issue de M4, puis détermine de façon déterministe de quel côté classer les sommets. [M3, p. 2, théorème 1.1, p. 3–4, §1.3, p. 18, corollaire 7.1] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf).
- **M4 · Même jeu, algorithme aléatoire certifiable.** Un essai rend l’ensemble gagnant entier avec probabilité au moins $7/8$, avec la borne de temps annoncée pour toute suite de bits aléatoires. Dans la variante certifiée, un balayage polynomial contrôle si le potentiel rendu est le point fixe de l’opérateur borné. L’unicité de ce point fixe justifie l’acceptation. En cas de rejet, on recommence avec des bits indépendants. Cette version termine presque sûrement, rend des stratégies certifiées pour les deux régions, et sa borne quasipolynomiale porte sur le temps espéré. L’aléa intervient ici dans le calcul du solveur. [M4, p. 2, théorème 1.1, p. 7, lemme 2.4, p. 37, corollaire 8.1] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf).
- **M1 · Sommets de hasard, algorithme déterministe.** Aux sommets de Max et Min s’ajoutent des sommets où l’arc suit une distribution rationnelle donnée en binaire. Les poids des arcs sont des entiers signés. Pour toutes les entrées valides, l’algorithme rend les sommets où le supremum sur les stratégies de Max de l’infimum sur celles de Min de **l’espérance du gain de la trajectoire** est au moins nul. Les stratégies peuvent dépendre de l’histoire et utiliser un hasard privé. Les sommets de valeur exactement nulle sont inclus. La réduction de la p. 2 rend une cible absorbante avec gain $+1$, attribue $-1$ ailleurs et obtient une espérance égale à deux fois la probabilité d’atteinte moins un. C’est la construction utilisée ci-dessous. [M1, p. 1–2, théorème 1.1 et §1.2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf).
- **M2 · Gain moyen et parité.** Chaque sommet porte une récompense entière et une priorité naturelle, toutes deux données en binaire. Max doit pouvoir imposer, contre toute stratégie pure de Min, **à la fois** un gain au moins nul et une plus petite priorité visitée infiniment souvent qui soit paire. L’algorithme déterministe rend tous les départs gagnants, pour un nombre quelconque de priorités distinctes. Il appelle le solveur ordinaire de M3 au plus $2^{O((\log_2(n+2))^2)}$ fois pour $n$ sommets, sur des entrées de longueur polynomiale en $L+2$. Cette parité porte sur les priorités récurrentes d’une partie infinie. La parité du cycle local porte sur la somme de bits d’un mot fini. [M2, p. 1, théorème 1.1, p. 11, proposition 5.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf).

## Le test du laboratoire

**Fait local.** Le cycle reçoit des clauses et un bord de $b$ bits. Il construit le diagramme binaire ordonné réduit du support $R$ des mots du bord possédant au moins un prolongement privé. Il propose ensuite un modèle de parité gardée $T$. Pour accepter un mot manquant, il faut contrôler deux faits distincts, l’existence d’exactement un mot dans $T\setminus R$ et l’absence de tout intrus dans $R\setminus T$. Le programme trouve un désaccord en suivant au plus $b$ branches, répare le mot dans le diagramme et vérifie l’égalité des racines. [Spécification](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Démonstration et coût du contrôle local](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md).

**Traduction proposée.** Pour tester $D=T\setminus R$, on suit les deux diagrammes en parallèle, dans leur ordre commun. Au prochain bit testé par l’un des deux, une pièce équilibrée choisit 0 ou 1. Un diagramme qui saute ce bit reste à son nœud courant. Les deux terminaux déterminent si le mot appartient à $D$. Cela revient à choisir uniformément un mot parmi $2^b$, y compris quand certains bits sont sautés. Les deux issues sont absorbantes. Pour un entier $k$ égal à 1 ou 2, on donne à leur boucle la récompense $2^b-k$ en cas de succès et $-k$ en cas d’échec. Toute partie atteint une boucle après au plus $b$ tests. À la racine, son gain moyen espéré vaut donc

$$
(2^b-k)\frac{|D|}{2^b}-k\left(1-\frac{|D|}{2^b}\right)=|D|-k.
$$

Le verdict de M1 à la racine dit exactement si $|D|\ge k$. Une réponse positive au seuil 1 et négative au seuil 2 certifie l’unicité. En échangeant les diagrammes, une réponse négative au seuil 1 exclut les intrus. Pour lire le mot unique, on teste à chaque bit si le préfixe courant prolongé par 0 contient encore un succès. On impose ce préfixe et on remplace $b$ dans les récompenses par le nombre de bits restants. Un test par bit suffit.

**Coût.** Si les deux diagrammes fournis ont $s$ et $t$ nœuds, terminaux compris, il y a au plus $st$ paires et deux arcs par paire avant absorption. Les deux récompenses demandent $O(b+1)$ bits. Numéroter les paires donne une longueur d’arène $O(st\log_2(st+2)+b+1)$ par appel. Pour un modèle candidat, trois appels vérifient l’omission et l’absence d’intrus, puis au plus $b$ la localisent. La garantie de M1 est quasipolynomiale en cette longueur. Sur ces arènes acycliques avant absorption, on peut déjà calculer les probabilités de bas en haut. La méthode locale exploite en outre la canonicité des diagrammes et évite de construire le produit complet. Toute borne partant du DIMACS doit aussi payer l’élimination existentielle des variables privées, dont les diagrammes intermédiaires peuvent être exponentiels. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche de CYC-0013]].

## Rejeu et portée

J’ai relu les 19 premières clauses du témoin historique et ajouté les clauses $(1\lor2\lor18)$ et $(\neg18\lor3\lor4)$ selon la convention de numérotation du fichier. L’énumération des prolongements privés donne 12 mots avant ajout et 11 après. J’ai reconstruit deux diagrammes ordonnés réduits sur ces supports et calculé les espérances du jeu en arithmétique rationnelle. Pour les absences, les seuils 1 et 2 donnent respectivement **0 et −1**. Pour les intrus, le seuil 1 donne **−1**. Les quatre tests de préfixe redonnent **0000**. Ce cas vérifie notamment que la réponse positive au seuil 1 doit inclure l’égalité. [Témoin DIMACS](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Expérience de référence](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md).

Lecture ciblée des énoncés et passages référencés dans les quatre textes paginés, avec contrôle visuel des PDF à 200 ppp pour M1 p. 2, M2 p. 1, M3 p. 2 et M4 p. 37. La contre-lecture a porté sur le sens des seuils, la possibilité d’un intrus et la différence entre la probabilité d’erreur d’un essai et l’espérance du temps après certification. Le calcul local évalue l’arène absorbante et couvre le témoin à quatre ports. Le solveur général des manuscrits n’a pas été exécuté. L’index de formalisation à la révision indiquée répertorie pour M4 la déclaration `OAI.randomized_quasipolynomial_mean_payoff` dans `OAI/Computability/RandomMean/Main.lean`. La compilation et les dépendances de cette déclaration restent hors de ce contrôle. Cette lecture par un seul intervenant ne constitue pas un audit indépendant. [Index de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml).

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-104/README.md`](../../../fiches/openai-math-104/README.md)
