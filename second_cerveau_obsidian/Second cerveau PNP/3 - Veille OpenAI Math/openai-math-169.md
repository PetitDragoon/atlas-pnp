---
aliases:
  - "Famille 169 · Des colorations aux permutations, des intersections aux masques exacts"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-169/README.md"
---

# Famille 169 · Des colorations aux permutations, des intersections aux masques exacts

Statut — Appui méthodologique au CYC-0032 pour expliquer le rôle de l’intersection triple.  
Relevé — 2026-11-28  
Mots-clés — Shareshian–Wachs, graphes d’intervalles unitaires, positivité élémentaire, masques de violations, bijection  
Concepts — comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Comment savoir ce que compte chaque coefficient d’une somme de coloriages quand son calcul fait intervenir des soustractions ?** Pour les graphes d’intervalles unitaires du manuscrit, la procédure attribue une partition à chaque permutation admise. Une fois la partition et le nombre d’inversions fixés, le nombre de ces permutations donne exactement le coefficient recherché.

**Comment passer des comptes d’intersections aux effectifs des masques exacts de violations ?** Une intersection indexée par S compte tous les mots dont le masque contient S. L’inversion sur les sous-ensembles retrouve les effectifs de chaque masque, dont le masque vide des modèles.

**Quel masque d’ordre trois distingue deux cercles ayant les mêmes marges de clauses jusqu’à l’ordre deux ?** L’unique triangle d’intersections positives utilise les règles 6, 7 et 8. Le mot 001101 appartient à leur intersection dans U, tandis que cette intersection est vide dans S.

## En mots simples

On additionne des coloriages, puis on réécrit la somme dans une autre base. Les soustractions de ce calcul cachent ce que compte un coefficient. La preuve classe des permutations en enregistrant certaines positions entre lettres consécutives. Elle apparie d’abord les mots qui portent au moins les positions demandées, puis isole ceux qui les portent exactement. On peut dès lors compter les permutations une par une.

## Ce que démontre le manuscrit

On colorie les sommets d’un graphe en donnant des couleurs différentes aux voisins. Pour chaque coloriage, on enregistre les couleurs utilisées et le nombre d’arêtes où la couleur augmente du plus petit sommet au plus grand. La question de Shareshian et Wachs porte sur un changement de base. Quand on réécrit cette somme dans la base des fonctions symétriques élémentaires, des soustractions interviennent. Peut-on néanmoins interpréter chaque coefficient comme un comptage ? [M1, p. 2–3, équations (1.1)–(1.3)]

**M1**, unique manuscrit, donne les objets comptés. L’entrée comporte une suite entière croissante au sens large $h(1),\ldots,h(n)$ avec $i\le h(i)\le n$, et une permutation $\sigma$ des $n$ sommets. Les arêtes sont les paires $i<j\le h(i)$. La permutation est admise si toute descente entre deux entrées consécutives relie des voisins. Pour tout graphe ainsi décrit et toute permutation admise, une procédure déterministe termine et rend une partition $\theta_G(\sigma)$ de $n$. Le coefficient de $q^d e_\lambda$ est exactement le nombre de permutations admises de partition $\lambda$ ayant $d$ inversions sur les arêtes. Ici $e_\lambda$ est le produit des fonctions élémentaires indexées par les parts de $\lambda$. Tous les coefficients sont donc entiers et positifs ou nuls, avec $d\le |E(G)|$ pour tout terme présent. Le manuscrit établit la partie positivité de la conjecture. L’unimodalité élémentaire et une borne polynomiale pour la procédure restent hors de l’énoncé. [M1, p. 2, théorème 1.1 ; p. 38, corollaire 5.9 ; p. 47, remarque 7.1.] [Manuscrit du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf)

La preuve commence par identifier les coefficients recherchés à ceux d’objets algébriques dont la positivité est démontrée. Elle construit ensuite le témoin individuel. Après renversement de la permutation, son *masque* est l’ensemble des positions où deux sommets consécutifs montent sans être voisins. Pour chaque ensemble de positions $J$, le manuscrit construit une bijection sur les mots dont le masque **contient** $J$. Le lemme 6.6 en tire une bijection sur les mots dont le masque **égale** $J$. Il traite d’abord les masques strictement plus grands. Les appariements déjà construits et la bijection courante forment, à énergie fixée, un graphe fini de degré au plus deux. Partir d’un mot de masque exact $J$ revient à partir d’une extrémité. Le chemin alterné atteint l’autre extrémité après un nombre fini de pas et se parcourt en sens inverse. Pour $J$ vide, le mot obtenu sur les sommets distingués est décroissant au sens large et ses multiplicités donnent la partition. [M1, p. 5–6, § 1.2 ; p. 44–46, lemme 6.6 et théorème 6.7 ; p. 47, preuve du théorème 1.1.]

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Passer de la positivité algébrique des coefficients à une affectation individuelle des permutations aux partitions.
- **Sphère d’accueil** — algèbre, combinatoire et graphes
- **Outil** — Raffiner une bijection de masques imposés en bijection de masques exacts par un chemin alterné réversible. — ancrage : « Pour chaque ensemble de positions $J$, le manuscrit construit une bijection sur les mots dont le masque **contient** $J$. Le lemme 6.6 en tire une bijection sur les mots dont le masque **égale** $J$. »
- **Hypothèse qui rend l’outil applicable** — Le graphe est déterminé par la suite croissante au sens large du manuscrit et la permutation n’a de descentes qu’entre voisins. — ancrage : « L’entrée comporte une suite entière croissante au sens large $h(1),\ldots,h(n)$ avec $i\le h(i)\le n$, et une permutation $\sigma$ des $n$ sommets. Les arêtes sont les paires $i<j\le h(i)$. La permutation est admise si toute descente entre deux entrées consécutives relie des voisins. »
- **Forme d’obstacle levé** — Transformer un coefficient obtenu avec des soustractions en un effectif de permutations. — ancrage : « Le coefficient de $q^d e_\lambda$ est exactement le nombre de permutations admises de partition $\lambda$ ayant $d$ inversions sur les arêtes. »
- **Ce que l’outil ne donne pas** — Une borne polynomiale sur le coût de l’attribution des partitions, ou l’unimodalité élémentaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf) et les renvois dans sa démonstration. Les 24 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-169-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hans Franzen et Markus Reineke, *Semistable Chow–Hall algebras of quivers and quantized Donaldson–Thomas invariants* | 2018 | [M1 réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=11) · P. 11, quotient semi-stable et multiplication ordonnée des quotients par pente. | à verser |
| Adriano M. Garsia et Stephen C. Milne, *Method for constructing bijections for classical partition identities* | 1981 | [M1 réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=45) · P. 45, principe d’annulation bijective adapté aux masques exacts par chemins alternés. | à verser |
| Byung-Hak Hwang, *Chromatic quasisymmetric functions and noncommutative P-symmetric functions* | 2024 | [M1 réf. 29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=7) · P. 7–8, appariement non commutatif qui traduit les coloriages en coefficients élémentaires. | à verser |
| Maxim Kontsevich et Yan Soibelman, *Cohomological Hall algebra, exponential Hodge structures and motivic Donaldson–Thomas invariants* | 2011 | [M1 réf. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=10) · P. 10–11 et 17, produit de mélange cohomologique, factorisation ordonnée et forme des dimensions graduées. | à verser |
| Maxim Kontsevich et Yan Soibelman, *Wall-crossing structures in Donaldson–Thomas invariants, integrable systems and mirror symmetry* | 2014 | [M1 réf. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=21) · P. 21, encoder le passage des murs par un élément de transport total. | à verser |
| John Shareshian et Michelle L. Wachs, *Chromatic quasisymmetric functions* | 2016 | [M1 réf. 37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elementary-Positivity-of-Chromatic-Quasisymmetric-Functions-September-24-2026/paper.pdf#page=7) · P. 7, adapter l’involution à deux couleurs pour prouver que les sommes sur les ensembles indépendants commutent. | à verser |

## Ce que l’on peut reprendre pour les six lampes

**Fait du laboratoire.** Le CYC-0032 compare deux formules $U$ et $S$ sur les mêmes vingt mots circulaires de six bits sans trois bits consécutifs égaux. Chacune ajoute huit règles. Pour un mot $w$, soit $V(w)$ l’ensemble des indices des règles qu’il viole. Un modèle a donc $V(w)=\varnothing$. Tous les nombres d’intersections simples et doubles coïncident. L’unique triangle du graphe des intersections positives porte sur les règles $T=\{6,7,8\}$. L’intersection des trois contient le mot `001101` dans $U$ et est vide dans $S$. [Démonstration du CYC-0032, § 1 et 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence et calcul.** L’objet commun est le masque d’un témoin. Le compte $A(J)$ des mots qui violent toutes les règles de $J$ inclut ceux qui en violent davantage. Si $B(J)$ compte les mots qui violent exactement $J$, alors $A(J)=\sum_{K\supseteq J}B(K)$. La descente du lemme 6.6 a ici une version numérique immédiate, qui consiste à retrancher les classes strictement plus grandes. J’ai énuméré les 64 mots de six bits, retenu les vingt mots du cercle et comparé les 256 intersections possibles. Le seul écart $A_U(J)-A_S(J)$ vaut $+1$ pour $J=T$. Voici tous les écarts entre classes **exactes** qui en résultent.

| Masque exact | Nombre dans $U$ | Nombre dans $S$ |
|---|---:|---:|
| Aucun indice | 0 | 1 |
| Chacun des trois singletons de $T$ | 1 | 0 |
| Chacune des trois paires de $T$ | 0 | 1 |
| $T$ entier | 1 | 0 |

Les nombres se lisent par masque. Par exemple, l’intersection imposée des règles 6 et 7 compte un mot de chaque côté. Dans $U$, ce mot viole aussi 8. Dans $S$, il viole exactement 6 et 7. Le lemme donne ainsi un critère précis pour chercher un appariement des modèles à partir des intersections. Il faudrait apparier les objets pour **chaque** masque imposé, triples compris. Le défaut d’un seul de ces appariements se propage jusqu’au masque vide. Le cycle dispose déjà d’un comptage polynomial en l’absence de clique de taille quatre. Le manuscrit apporte une lecture constructive de l’obligation manquante, sans fournir de gain de coût ni d’algorithme général pour SAT. [M1, p. 45, lemme 6.6 et figure 2.] [Bilan du CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Contrôles et verdict.** Lecture ciblée du texte paginé, notamment p. 2–6, 38–39 et 44–47, et contrôle visuel des p. 2 et 45 du PDF à 200 ppp. Sur le chemin à trois sommets, l’énumération des six permutations retrouve les quatre admissibles `123`, `132`, `213`, `321`, de degrés respectifs 0, 1, 1, 2. Ce test contrôle le sens des descentes et des inversions. Il ne détermine pas à lui seul la partition de chacune des deux permutations de degré un. Le contrôle adverse sur les lampes a porté sur les masques imposés et exacts. La preuve algébrique complète et l’algorithme d’attribution des partitions n’ont pas été reproduits. Aucune entrée correspondante trouvée dans l’index Lean fourni, aucune compilation locale ni relecture indépendante de cette fiche. **Verdict — Le lemme 6.6 éclaire exactement pourquoi le témoin du CYC-0032 exige une mesure au niveau du trio.**

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-169/README.md`](../../../fiches/openai-math-169/README.md)
