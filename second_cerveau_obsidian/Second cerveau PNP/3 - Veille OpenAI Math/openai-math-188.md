---
aliases:
  - "Famille 188 · Combien d’arêtes restent après le retrait aléatoire des triangles ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-188/README.md"
---

# Famille 188 · Combien d’arêtes restent après le retrait aléatoire des triangles ?

Statut — Appui local au modèle témoin de CYC-0017. La fréquence des empreintes dans la boule des petits circuits reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — retrait de triangles, priorités aléatoires, couplage, empreinte cubique, second moment  
Concepts — asymptotique, modele, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Combien d’arêtes restent lorsque l’on efface un à un des triangles tirés au hasard jusqu’à leur disparition ?** En partant du graphe complet, on obtient une limite pour le nombre d’arêtes restantes divisé par le produit du nombre de sommets par sa racine carrée. La convergence a lieu en moyenne quadratique. Le calcul demande de contrôler la survie simultanée de deux arêtes.

**Dans quel sens converge le nombre d’arêtes qui survivent au retrait aléatoire des triangles ?** En partant du graphe complet et en retirant à chaque étape les trois arêtes d’un triangle encore entier choisi uniformément, le nombre final divisé par $n^{3/2}$ converge en moyenne quadratique vers $1/(2\sqrt2)$.

**Quel événement fait échouer le couplage des deux lectures d’une table booléenne aléatoire ?** Les lectures peuvent partager une adresse lorsque leurs étoiles se croisent. Avant ce recouvrement, les bits de la table témoin sont indépendants. L’écart à la probabilité de coïncidence $2^{-k}$ est donc au plus $(1+k+\binom k2)/2^\ell$ pour ce modèle.

## En mots simples

On retire les trois arêtes d’un triangle choisi au hasard, puis on recommence avec ceux qui restent. Pour savoir si une arête survivra, on remonte les choix susceptibles de l’effacer. Deux recherches peuvent rencontrer le même triangle et doivent alors lui attribuer la même priorité. La preuve borne la fréquence de ces rencontres assez finement pour estimer la survie de deux arêtes ensemble. Cela donne la constante qui décrit le nombre final d’arêtes.

## Ce qui a débloqué

- **Familles** — probabilités, approximation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Remplacer la fin du retrait par une exploration des priorités, la comparer à des lectures indépendantes et contrôler les répétitions.
- **Sphère d’accueil** — probabilités
- **Outil** — Un couplage qui donne la même priorité aux premières lectures dans les deux expériences. — ancrage : « On couple les deux expériences en partageant chaque première lecture. »
- **Hypothèse qui rend l’outil applicable** — Chaque première lecture peut être partagée tant qu’aucun type de triangle ne se répète dans les listes exposées. — ancrage : « Leurs réponses coïncident jusqu’à la répétition d’un type de triangle parmi les listes exposées, y compris les candidats dont on n’explore jamais les descendants. »
- **Forme d’obstacle levé** — Il fallait rendre l’erreur de comparaison assez petite pour la survie conjointe de deux arêtes. — ancrage : « Cette précision permet de comparer les probabilités de survie conjointe, d’ordre $1/D$. »
- **Ce que l’outil ne donne pas** — La constante d’échelle laisse ouverte la distribution des écarts autour de cette échelle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 25) et les renvois des §§2–4 sur l’état initial de la dernière phase, les priorités, l’exploration et la stabilité de l’approximation. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tom Bohman, Alan Frieze et Eyal Lubetzky, [Random triangle removal](https://arxiv.org/abs/1203.4223v3) | 2015 | [BFL15], §1.2, cité en M1 §3.1 pour la représentation du retrait des triangles par priorités. | à verser |
| Fan Chung et Ronald Graham, *Sparse quasi-random graphs* | 2002 | [CG02], M1 §4.2. La méthode de trace passe du nombre de marches fermées de longueur paire au contrôle du spectre des graphes de voisinage. | à verser |
| Klaus-Jochen Engel et Rainer Nagel, *One-Parameter Semigroups for Linear Evolution Equations* | 2000 | [EN00], M1 §4.2. Une forme finie du développement de perturbation du théorème III.1.10 transfère la borne de norme au semi-groupe perturbé. | à verser |
| David A. Grable, *On random greedy triangle packing* | 1997 | [Gra97], M1 §§1 et 3.1. Le balayage par priorités uniformes et l’exposition adaptative préparent l’exploration des triangles. | à verser |
| Felix Joos et Marcus Kühn, [The hypergraph removal process](https://arxiv.org/abs/2412.15039v2) | 2025 | [JK25], M1 §2. Les temps d’arrêt et les estimations d’extensions enracinées donnent les propriétés du graphe au début de la dernière phase. | à verser |
| Mathew D. Penrose et Aidan Sudbury, [Exact and approximate results for deposition and annihilation processes on graphs](https://arxiv.org/abs/math/0503519v1) | 2005 | [PS05], M1 §3.2. La décroissance factorielle le long des chemins de priorités décroissantes assure la finitude de l’exploration locale. | à verser |
| Joel Spencer, [Asymptotic packing via a branching process](https://cs.nyu.edu/~spencer/papers/asympacking.pdf) | 1995 | [Spe95], M1 §§3–4. L’exploration à rebours et la loi de survie du processus branchant donnent la fonction scalaire de comparaison. | à verser |

## Le résultat de la famille

**M1, unique manuscrit.** On part du graphe complet sur $n$ sommets, avec $\binom n2$ arêtes. À chaque tour, on choisit uniformément un triangle encore entier et on supprime ses trois arêtes. L’arrêt survient quand il ne reste aucun triangle. Si $F_n$ désigne le nombre d’arêtes à cet instant, OpenAI établit que

$$
\mathbb E\!\left[\left(\frac{F_n}{n^{3/2}}-\frac{1}{2\sqrt2}\right)^2\right]\longrightarrow 0
\qquad(n\longrightarrow\infty).
$$

Autrement dit, la constante vaut environ $0{,}35355$, aussi bien pour la limite en probabilité de la quantité normalisée que pour celle de sa moyenne. L’espérance porte sur les choix successifs de triangles. Le texte établit ainsi le cas du triangle de la conjecture de Joos et Kühn. L’énoncé est propre au départ sur le graphe complet et laisse ouverte la loi des fluctuations. [M1, p. 2, théorème 1.1]. [Manuscrit du 25 septembre 2026, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026/The-Sharp-Terminal-Leave-in-Random-Triangle-Removal-September-25-2026.pdf)

**D’où vient la constante ?** La preuve utilise une estimation antérieure de Joos et Kühn pour atteindre un instant déterministe où la densité $p$ est proche de $n^{-1/2+1/2000}$. Le graphe contient alors $m=n^2p/2$ arêtes et, sauf événement de probabilité superpolynomialement petite, chaque arête appartient à environ $D=np^2$ triangles. On attribue aux triangles des priorités uniformes indépendantes et on les examine dans cet ordre. Le prochain triangle accepté est uniforme parmi ceux encore présents. Dans une expérience auxiliaire, chaque nouvelle occurrence d’un triangle reçoit une priorité indépendante. Pour cette expérience, la probabilité de survie d’une arête au seuil $t$ est uniformément équivalente à $q(t)=(1+2Dt)^{-1/2}$ pour $0\le t\le1$. Le contrôle des cycles dans les voisinages stabilise cette approximation. Comme $D\to\infty$, on retrouve $mq(1)/n^{3/2}=1/(2\sqrt{2+1/D})$. [M1, p. 4–6, proposition 2.2, p. 7, lemme 3.1, p. 12 et 14, propositions 4.1–4.2, p. 24, équation (7.5)].

**Quand peut-on traiter deux lectures comme indépendantes ?** Dans le graphe réel, revoir un triangle oblige à reprendre sa première priorité. On couple les deux expériences en partageant chaque première lecture. Leurs réponses coïncident jusqu’à la répétition d’un type de triangle parmi les listes exposées, y compris les candidats dont on n’explore jamais les descendants. La figure 1 montre un même triangle $abd$ lu une fois par $ab$, puis par $ad$. Pour une ou deux arêtes orientées tirées uniformément **avec remise** sur un graphe vérifiant la proposition 2.2, au seuil final, la probabilité de répétition vaut $O(D^{-35}+n^{-1})=o(D^{-1})$. Cette précision permet de comparer les probabilités de survie conjointe, d’ordre $1/D$. Avec remise, la probabilité que les deux arêtes survivent, conditionnellement au graphe final et au préfixe, est exactement $(F_n/m)^2$. Les premier et second moments donnent la convergence annoncée. [M1, p. 15–16, lemme 5.1, p. 17, figure 1 et lemme 5.2, p. 23–24, proposition 6.3 et équations (7.1)–(7.4)].

## Ce que ce couplage apporte au cycle 17

**Fait du laboratoire.** Pour étudier une empreinte cubique, les agents lisent une table booléenne $h$ en une origine $u$ du cube à $\ell$ coordonnées et en ses $k$ voisins $u+e_i$, pour $1\le i\le k$. Le profil comprend les $k$ bits $h(u)\oplus h(u+e_i)$. Dans leur **modèle témoin**, les valeurs de $h$ aux différents sommets sont des bits indépendants et équitables. Pour deux origines uniformes indépendantes de cette même table, notons $P$ la probabilité que leurs profils coïncident, moyennée aussi sur $h$. Les agents calculent exactement l’énergie moyenne $2^kP-1=(2^k-1+k+\binom k2)/2^\ell$. [Démonstration de CYC-0017, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Inférence de transfert.** Le sommet du cube lu joue le rôle du type de triangle exposé. Si chaque lecture se fait sur sa propre copie indépendante de $h$, les deux profils sont uniformes et coïncident avec probabilité $2^{-k}$. On couple ces copies à une table commune comme dans le lemme 5.1. Tant que les deux listes de sommets sont disjointes, toutes leurs lectures peuvent être identiques dans les deux expériences. Écrivons $S=\{0,e_1,\ldots,e_k\}$. Pour les origines $u,v$, une répétition exige $u+v\in S+S$ (addition modulo deux). Ce dernier ensemble contient exactement le vecteur nul, les $k$ directions et les $\binom k2$ sommes de deux directions distinctes. On obtient directement

$$
|P-2^{-k}|\ \le\ \frac{1+k+\binom k2}{2^\ell}.
$$

À $(\ell,k)=(50,25)$, il y a 326 décalages sur $2^{50}$. Le couplage suffit donc à prouver $2^{25}P-1\le326/2^{25}<1/16$, sans calculer la probabilité de coïncidence pour chacun des 326 cas. **Verdict — Le lemme 5.1 fournit une seconde preuve du seuil pour le modèle témoin du cycle 17.** Pour une fonction tirée uniformément parmi les fonctions distinctes calculables au budget de portes fixé, les valeurs de la table dérivée $h$ à des adresses distinctes peuvent encore dépendre les unes des autres. Borner les seules répétitions d’adresses laisse donc l’obligation C-169 ouverte. [Bilan du cycle et obligation C-169](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Contrôles et portée

J’ai comparé l’énoncé, les quantificateurs de la proposition 6.3, la figure et la normalisation au PDF (pages 2, 15, 17, 23 et 24 rendues à 200 dpi), puis confronté le couplage au texte paginé et à la démonstration locale. J’ai énuméré les différences entre les 26 sommets de l’étoile et retrouvé les 326 valeurs distinctes. À $(\ell,k)=(4,2)$, l’énumération des 65 536 tables et des 256 couples ordonnés d’origines par table donne $5\,767\,168$ coïncidences, soit $P=11/32$ et une énergie de $3/8$, conforme à la formule exacte. Ces contrôles portent sur les énoncés cités et sur le transfert au modèle témoin. La preuve spectrale et le résultat extérieur de Joos et Kühn n’ont pas été reproduits. L’index de formalisation fourni ne répertorie pas ce manuscrit. La contre-lecture est celle du rédacteur, sans audit indépendant ni compilation Lean locale.

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-188/README.md`](../../../fiches/openai-math-188/README.md)
