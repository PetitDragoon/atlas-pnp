---
aliases:
  - "Famille 178 · Des graphes de Ramanujan pour éprouver les tables aux frontières"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-178/README.md"
---

# Famille 178 · Des graphes de Ramanujan pour éprouver les tables aux frontières

Statut — Appui local à CYC-0006. Extension déduite dans cette fiche, en attente d’une relecture indépendante.

Relevé — 2026-11-28

Mots-clés — graphe de Ramanujan, expansion, coupure équilibrée, parité ternaire, table de frontière

Concepts — coupure, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Comment construire un réseau ayant exactement le nombre de sommets voulu et le même degré partout, tout en maîtrisant les deux extrémités de son spectre ?** Pour tout degré fixé au moins égal à trois et tout ordre pair assez grand, le manuscrit donne un algorithme déterministe qui écrit la liste des voisins. Il apparie des demi-arêtes puis corrige les deux extrémités du spectre en échangeant des paires d’arêtes. Le nombre d’opérations sur les bits est polynomial en l’ordre pour ce degré fixé.

**Comment l’expansion d’un graphe creux force-t-elle une grande table de frontière ?** Dans tout arbre binaire de fusion, une branche contient entre un tiers et deux tiers des variables publiques marquées. L’expansion impose un nombre linéaire d’arêtes traversantes et, à degré fixé, de publiques au bord. Toutes leurs affectations se prolongent, d’où un nombre exponentiel de clés.

**Que coûte cette borne à un solveur qui exploite directement les contraintes XOR ?** La borne concerne les tables qui écrivent une entrée par clé. Un solveur peut ici choisir librement les $n$ bits publics puis calculer chaque XOR privé. Ce procédé donne exactement $2^n$ solutions à la formule creuse.

## En mots simples

On veut construire un réseau simple où chaque point a le même nombre de voisins. La taille du réseau est imposée. L’une des bornes empêche qu’il se sépare en deux grands morceaux reliés par très peu de liens. L’autre exclut notamment qu’on puisse partager les points en deux groupes tels que chaque lien passe d’un groupe à l’autre. Le procédé apparie les extrémités des liens, puis échange des liens en conservant le nombre de voisins de chaque point. Un calcul exact permet de vérifier les deux bornes sur le réseau obtenu.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Suivre les deux bords du spectre pendant les appariements et leurs réparations, puis vérifier une forme quadratique sur les vecteurs de somme nulle.
- **Sphère d’accueil** — algèbre (spectre des matrices d’adjacence)
- **Outil** — Apparier les demi-arêtes puis effectuer des échanges pour corriger les deux extrémités du spectre. — ancrage : « L’algorithme apparie des demi-arêtes puis échange des paires d’arêtes pour corriger les deux extrémités du spectre. »
- **Hypothèse qui rend l’outil applicable** — Pour la réparation, disposer d’un contrôle local aux sommets et sur la plupart des arêtes. — ancrage : « La réparation suppose aussi un contrôle de la masse spectrale en chaque sommet et de certains blocs de matrice sur la plupart des arêtes [M1, p. 74, théorème 8.3]. »
- **Forme d’obstacle levé** — Respecter simultanément une borne stricte de chaque côté sur toutes les directions de somme nulle. — ancrage : « Pour toute valeur propre $\lambda$ de la matrice d’adjacence $A$ restreinte aux vecteurs de somme nulle, il obtient $-2\sqrt{d-1}<\lambda<2\sqrt{d-1}$. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux formules, la borne d’écriture vaut pour les tables qui énumèrent les clés. Le comptage par les variables publiques reste immédiat.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

Le manuscrit construit un graphe. Pour la borne d’écriture déduite dans la fiche, le rapport aux trois barrières n’a pas été analysé.

## Résultat

**Verdict.** La construction du manuscrit permet de remplacer les interactions entre toutes les paires de CYC-0006 par un nombre linéaire de paires. Quel que soit l’arbre de fusion, une de ses frontières admet encore un nombre exponentiel de clés. Cette conclusion concerne le coût d’énumérer les clés sur cette famille de formules satisfaisables.

## Ce que construit le manuscrit

Un graphe régulier de degré $d$ relie chaque sommet à exactement $d$ voisins. Son spectre mesure notamment la difficulté de le couper en deux grandes parties en ne traversant que peu d’arêtes. Le manuscrit unique M1 donne, **pour chaque entier fixé $d\ge 3$**, un algorithme déterministe et deux constantes $n_0(d),k_d$. Pour **tout $n$ pair** au moins égal à $n_0(d)$, l’algorithme écrit la liste d’adjacence complète d’un graphe simple sur exactement $n$ sommets, en $O_d(n^{k_d})$ opérations sur les bits. Le polynôme porte sur le nombre de sommets. Pour toute valeur propre $\lambda$ de la matrice d’adjacence $A$ restreinte aux vecteurs de somme nulle, il obtient $-2\sqrt{d-1}<\lambda<2\sqrt{d-1}$. Comme $d>2\sqrt{d-1}$, cela exclut une seconde composante connexe et une bipartition. [M1, p. 3, théorème 1.1]. [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/paper.pdf)

L’algorithme apparie des demi-arêtes puis échange des paires d’arêtes pour corriger les deux extrémités du spectre. La réparation suppose aussi un contrôle de la masse spectrale en chaque sommet et de certains blocs de matrice sur la plupart des arêtes [M1, p. 74, théorème 8.3]. Une étape se réutilise isolément pour vérifier un graphe candidat. Si $B$ a pour colonnes $e_i-e_n$ pour $1\le i<n$, l’inertie rationnelle de $B^\top(4(d-1)I-A^2)B$ teste exactement la borne spectrale stricte. Les colonnes de $B$ engendrent le sous-espace de somme nulle et la matrice testée doit y représenter une forme définie positive [M1, p. 81–83, proposition 9.1 et sa preuve].

## Ce que le laboratoire a établi

Dans CYC-0006, chaque paire de variables publiques $x_u,x_v$ reçoit une privée $y_{uv}$. Quatre clauses imposent $y_{uv}=x_u\mathbin\oplus x_v$. Toute affectation publique admet ainsi une unique extension globale. Pour un arbre binaire dont les feuilles sont les occurrences de clauses, le bord d’un sous-arbre contient les variables qui apparaissent des deux côtés. Une affectation du bord est acceptée si elle se prolonge à l’intérieur. Sur la clique à $n$ variables publiques, les agents ont montré que tout arbre admet au moins $2^{\lceil 2n/3\rceil}$ clés acceptées à un nœud. Leur preuve utilise une clause commune à chaque paire de variables publiques. [Démonstration locale, §§ 1, 6 et 7](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0006.md)

## Transfert déduit pour une formule creuse

Prenons un graphe $G$ de M1. Installons les quatre clauses de CYC-0006 uniquement sur ses $dn/2$ arêtes. On obtient $2dn$ clauses, chaque publique figurant dans $4d$ occurrences et chaque privée dans quatre. Avec des noms numérotés, la formule occupe $O_d(n\log n)$ bits. La preuve par intersection de tous les sous-arbres publics perd son hypothèse. L’expansion fournit un autre argument.

1. Dans un arbre d’occurrences quelconque, chaque sommet de $G$ marque une feuille où sa variable apparaît. On peut choisir des feuilles distinctes en réservant à chacune des deux extrémités d’une arête une clause différente parmi ses quatre. Une branche contient entre $n/3$ et $2n/3$ marques. En effet, depuis la racine, descendons vers l’enfant le plus lourd tant que le poids dépasse $2n/3$. Au premier passage sous ce seuil ou à égalité, l’enfant porte encore plus de $n/3$ marques. Appelons $S$ leurs sommets.
2. Pour le vecteur centré $f=\mathbf1_S-(|S|/n)\mathbf1$, le nombre d’arêtes traversantes est $f^\top(dI-A)f$. La borne supérieure du spectre donne donc
   $$|\delta(S)|\ge (d-2\sqrt{d-1})\,|S|(1-|S|/n)\ge (d-2\sqrt{d-1})\,2n/9.$$
3. Chaque arête traversante a ses deux feuilles marquées de part et d’autre. Une clause de cette arête contient les deux publiques. Du côté opposé à cette clause se trouve donc la marque d’au moins une de ces publiques, qui figure ainsi au bord. Une publique couvre au plus $d$ arêtes traversantes. Le bord contient au moins $c_dn$ publiques, avec $c_d=2(d-2\sqrt{d-1})/(9d)>0$.
4. Toute affectation de ces publiques se complète en fixant les autres publiques puis tous les XOR privés. Deux affectations distinctes donnent deux clés de bord acceptées distinctes, y compris lorsque le bord contient des privées. Une table à un enregistrement par clé doit donc en écrire au moins $2^{\lceil c_dn\rceil}$.

Un écart spectral supérieur uniforme sous $d$ suffit à cette déduction. M1 fournit des graphes à tout ordre pair assez grand et un test exact sur les candidats. La borne sur les clés laisse la famille elle-même facile à satisfaire et à compter, avec exactement $2^n$ solutions. Le niveau du cycle et le statut de P contre NP restent ceux du bilan local. [Résultats, mesures et représentation symbolique de CYC-0006](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0006.md)

## Contrôles et limites

Sur le graphe de Petersen, réalisé par les dix paires de cinq éléments avec arête entre paires disjointes, j’ai testé la matrice de M1 en arithmétique rationnelle. Ses neuf pivots d’élimination sont strictement positifs. L’énumération des 672 sous-ensembles de quatre, cinq ou six sommets donne au minimum cinq arêtes traversantes. À degré trois, au moins deux publiques sont donc au bord de la branche trouvée. Sur les 60 clauses des quinze arêtes, j’ai vérifié les huit triplets du gadget et l’existence d’un unique réglage de chaque privée pour chacun des 1 024 mots publics. Ce contrôle porte sur un graphe donné, indépendamment du seuil asymptotique de M1.

Lecture ciblée du texte paginé des 85 pages, avec retour sur l’énoncé, les hypothèses de réparation et le test final. Les formules décisives des pages PDF 3 et 82 ont été relues sur des rendus à 200 ppp. La contre-lecture a contrôlé la parité de $n$, la dépendance en $d$, les inégalités strictes et le cas des quatre clauses d’une arête réparties entre les deux branches. La construction complète de M1 n’a pas été exécutée. L’index Lean fourni ne répertorie pas ce manuscrit. La déduction sur les formules creuses et le contrôle fini proviennent du même lecteur.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 84 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-nonbipartite-Ramanujan-graphs-in-every-fixed-degree-September-23-2026/paper.pdf#page=84)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Prabhakar Raghavan, *Probabilistic construction of deterministic algorithms: Approximating packing integer programs* | 1988 | M1 [Rag88], p. 6 et 9. L’espérance conditionnelle guide le choix déterministe à chaque étape. | à verser |
| Avi Wigderson et David Xiao, *Derandomizing the Ahlswede–Winter matrix-valued Chernoff bound using pessimistic estimators, and applications* | 2008 | M1 [WX08], p. 6 et 9. Les estimateurs pessimistes précèdent la règle qui contrôle les statistiques des appariements. | à verser |
| Dominique Foata et Doron Zeilberger, *A combinatorial proof of Bass’s evaluations of the Ihara–Selberg zeta function for graphs* | 1999 | M1 [FZ99], p. 6 et 12. La relation entre marches sans retour immédiat et polynôme matriciel donne le cas où l’appariement est complet. | à verser |
| H. V. Henderson et S. R. Searle, *On deriving the inverse of a sum of matrices* | 1981 | M1 [HS81], p. 13 et 76. L’identité d’inversion calcule l’effet d’une mise à jour de petit rang sur les matrices. | à verser |
| Moni Naor, Leonard J. Schulman et Aravind Srinivasan, *Splitters and near-optimal derandomization* | 1995 | M1 [NSS95], p. 14. La famille explicite de hachages parfaits donne les colorations à énumérer. | à verser |
| Noga Alon, Raphael Yuster et Uri Zwick, *Color-coding* | 1995 | M1 [AYZ95], p. 15. Le comptage par couleurs sur une décomposition de largeur bornée évite d’énumérer toutes les applications de sommets. | à verser |
| Brendan D. McKay et Nicholas C. Wormald, *Uniform generation of random regular graphs of moderate degree* | 1990 | M1 [MW90], p. 6 et 75. Les échanges d’arêtes préservant les degrés fournissent l’opération de réparation. | à verser |
| Roland Bauerschmidt, Jiaoyang Huang et Horng-Tzer Yau, *Local Kesten–McKay law for random regular graphs* | 2019 | M1 [BHY19], p. 6 et 75. Précédent de la comparaison locale des fonctions de Green lors des échanges. M1 établit ses estimations propres. | à verser |
| Jiaoyang Huang et Horng-Tzer Yau, *Spectrum of random d-regular graphs up to the edge* | 2024 | M1 [HY24], p. 6 et 75. Le rééchantillonnage local près des extrémités du spectre précède l’argument de réparation. | à verser |
| S. Bernstein, *Démonstration du théorème de Weierstrass fondée sur le calcul des probabilités* | 1912 | M1 [Ber12], p. 80. Un polynôme approche une fonction lipschitzienne avec une erreur contrôlée. | à verser |
| Seth Pettie et Vijaya Ramachandran, *Randomized minimum spanning tree algorithms using exponentially fewer random bits* | 2008 | M1 [PR08], p. 80. La construction affine de variables indépendantes deux à deux permet d’énumérer les graines de la réparation. | à verser |
| Erwin H. Bareiss, *Sylvester’s identity and multistep integer-preserving Gaussian elimination* | 1968 | M1 [Bar68], p. 82. L’élimination sans fractions justifie la borne sur la taille des entiers du test d’inertie. | à verser |

## Liaisons

- prolonge : [[1 - Fiches de fond/32-choisir-arbre-et-supports|Choisir l’arbre des clauses et éprouver le choix du format de SAT]] (prolonge à des formules de taille linéaire le témoin de frontière de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-178/README.md`](../../../fiches/openai-math-178/README.md)
