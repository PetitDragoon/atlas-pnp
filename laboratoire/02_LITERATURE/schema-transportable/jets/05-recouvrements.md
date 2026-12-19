# Schéma transportable · Le certificat qui paie les recouvrements

Blocage étudié : [certificat qui paie les recouvrements](fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md). Modèle de schéma : [résolution de Riemann par relèvements thêta](fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md). Document de travail, non indexé.

## Questions et réponses

**De quelle route abandonnée le certificat du cycle 32 descend-il ?** Du crible de Selberg. On majore un ensemble criblé par une somme de carrés (Σ λ_d)², avec λ₁ = 1, ce qui est la forme exacte de Q_d : les règles jouent le rôle des nombres premiers, le degré celui du niveau. `[Inférence]` Ce crible bute sur le problème de parité, une limite démontrée pour les méthodes qui ne lisent que des densités de diviseurs.

**Où la même forme d'obstacle est-elle levée ?** Dans les formules de largeur arborescente bornée, par matrices de transfert ou par Sherali–Adams au niveau de la largeur. Dans le crible, par des sommes bilinéaires pour quelques formes normes. Dans les systèmes de parité, par élimination de Gauss.

**Où casse la preuve transportable ?** À la cohérence locale. Quand les règles forment un hypergraphe expansif, un monde fictif a les mêmes comptes que la formule sur tout petit groupe de règles, mais il garde des solutions. C'est l'analogue, sur le cercle, de la fonction de Liouville dans le crible.

Rappel : Q_d = min_g Σ_ω (1 − g(ω))², g combinant des produits d'au plus d indicatrices de règles enfreintes ; Q_d < 1 prouve l'absence de solution ([reconnaissance du 29 novembre](fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md) [lu]).

## A · Routes abandonnées

1. **Inclusion-exclusion tronquée (Bonferroni, crible de Brun).** On coupe la somme alternée à un ordre k. Linial et Nisan montrent que les intersections d'au plus K ensembles, K sous √n, ne donnent la réunion qu'à un facteur près ; Kahn, Linial et Samorodnitsky donnent l'erreur optimale ([résumés cités par le carnet] [résumé seulement]). **Impossibilité démontrée** pour des systèmes d'ensembles quelconques. `[Inférence]` Décider « zéro ou au moins une solution » demande une précision relative de l'ordre de 1/|Ω|, ce qui pousse K vers la multiplicité entière. C'est cohérent avec la croissance linéaire mesurée.

2. **Crible Λ² de Selberg.** Tao écrit la majoration 1_A(n) ≤ (Σ_{d<N} λ_d 1_{d|n})² avec λ₁ = 1, puis on optimise les λ_d ([billet de Tao, 2007] [lu]). `[Inférence]` En posant λ_R = −c_R, on obtient 1 − g = Σ_{|R|≤d} λ_R ∏_{i∈R} X_i, avec λ_∅ = 1 : c'est un crible de Selberg tronqué par le nombre de facteurs, comme Brun. La borne du critère, 1/(Σ 1/μ_R), a la même forme que l'optimum de Selberg, inverse d'une somme V(z) ([notice encyclopédique du crible de Selberg] [lu]). **Le problème de parité** : le crible ne donne aucune minoration non triviale pour un ensemble dont tous les éléments ont un nombre impair de facteurs ; la pondération 1 ± λ(n), presque orthogonale aux sommes de diviseurs, en fournit le témoin (Tao [lu]). Tao présente cela comme une limite de la méthode, pas de tout argument. **Impossibilité démontrée pour les cribles purs ; route arrêtée pour les nombres premiers.**

3. **Degré des systèmes de preuve algébriques.** Nullstellensatz, calcul polynomial, Sherali–Adams, sommes de carrés. Les bornes de degré linéaire sur la 3-SAT aléatoire sont démontrées : Ben-Sasson et Impagliazzo, Alekhnovich et Razborov pour le calcul polynomial, Grigoriev (2001) et Schoenebeck (2008) pour les sommes de carrés [de mémoire]. Le mécanisme est l'expansion de l'hypergraphe des clauses [de mémoire]. **Impossibilité démontrée pour ces systèmes.** `[Inférence]` Q_d < 1 est une condition approchée, plus faible qu'un certificat Nullstellensatz exact : ces bornes ne se transportent pas directement à Q_d.

4. **Dans le carnet.** Le cycle 35 garde 2^t termes pour t règles à supports disjoints ([fiche](fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md) [lu]). Tentative arrêtée.

## B · Cas modèles déjà résolus

| Cadre restreint | Ce qui lève l'obstacle | Source |
|---|---|---|
| Largeur arborescente bornée | Matrices de transfert : on conditionne sur un séparateur, et les comptes s'ajoutent sans correction | carnet, CYC-0037 et C-457 [lu] |
| Même cadre, en certificat | Sherali–Adams exact au niveau de la largeur (indice exact à relire) | Bienstock et Özbay, *Discrete Optimization*, 2004 [résumé seulement] |
| Structure des recouvrements | Tubes abstraits : inclusion-exclusion sur un complexe plus petit, exacte par caractéristique d'Euler, bornes tronquées par contractibilité | Naiman et Wynn, *Annals of Statistics* 20, 1992 ; JIPAM 2001 [résumé seulement] ; cas du carnet : triangles (cycle 32), deux lampes communes, compteur de cardinalité (cycle 35) [lu] |
| Cas symétrique | Degré approché des fonctions symétriques, √n pour le OU | Nisan et Szegedy, Paturi 1992 [de mémoire] |
| Cadre algébrique sur F₂ | Élimination de Gauss pour les parités, alors que leur degré en sommes de carrés est linéaire | Grigoriev 2001 [de mémoire] ; carnet, fiche 17 [titre seulement] |
| Crible, formes normes | Sommes bilinéaires de type II, qui captent la corrélation avec Liouville | Friedlander et Iwaniec (a² + b⁴), Heath-Brown (a³ + 2b³), d'après Tao [lu] |
| Recouvrements rares | Lemme local de Lovász, région de Shearer ; mais côté existence | Scott et Sokal 2005 [de mémoire] |
| Formules aléatoires denses | Réfutation spectrale, matrices de Kikuchi, au-dessus d'un seuil de densité | Feige et Ofek ; Wein, El Alaoui et Moore 2019 ; Guruswami, Kothari et Manohar 2022 [de mémoire] |

## C · Preuve transportable et point de rupture

**Largeur bornée.** Matrices de transfert : ingrédient propre, un séparateur de taille bornée. Sherali–Adams donne une version transportable : le certificat existe pour toute formule, et son niveau suffit dès qu'il atteint la largeur. Ingrédient → analogue : séparateur → niveau du certificat ; comptes par état de bord → produits d'indicatrices de **littéraux**, pas seulement de règles enfreintes. `[Inférence]` Le certificat du carnet n'a que des produits de règles. Il échoue donc déjà sur des formules faciles : la construction est résolue par propagation, la fiche le dit. **Première rupture, réparable** : le conditionnement manque.

**Tubes abstraits.** Ingrédient : chaque motif de violation voit un sous-complexe contractible. `[Inférence]` Un tube existe toujours, le simplexe entier, mais sa taille est exponentielle. Le critère du carnet est l'obstruction topologique exacte : sur un groupe T de d + 1 règles réalisant toutes ses parties, un complexe de dimension au plus d − 1 se restreint à la frontière creuse du simplexe, une sphère. Sa somme alternée vaut ±1 au lieu de zéro, et rien n'est contractible. **Rupture : le simplexe creux de violations.**

**Cas symétrique.** La symétrisation de Minsky et Papert est propre au cadre [de mémoire]. La dualité linéaire est transportable : un témoin dual (polynôme dual) existe dans tout cadre, et le critère du carnet en est un. **Rupture : sans symétrie, le programme dual garde une taille exponentielle** `[Inférence]`.

**Parités.** L'élimination de Gauss repose sur la linéarité sur F₂ ; son analogue général, le calcul polynomial, casse à l'expansion [de mémoire].

**Crible bilinéaire.** Ingrédient propre : la factorisation dans un corps de nombres ; Tao note que ces méthodes semblent exiger une forme norme [lu]. Ingrédient transportable : une information bilinéaire, des sommes Σ a_m b_n 1_{mn∈A}. `[Inférence]` Sur le cercle, l'analogue est la matrice des comptes à travers une coupure des lampes. Le carnet sait que son rang peut être exponentiel même pour un système facile ([fiche 16], titre [lu]). **Rupture : le rang sur les coupures équilibrées.**

**Point de blocage nommé.** `[Inférence]` Les ruptures sérieuses se ramènent à **la cohérence locale des règles en expansion** : un monde fictif a les mêmes comptes que la formule sur tout groupe d'au plus k règles, et garde des solutions. Dans le crible, c'est la pondération par Liouville ; en sommes de carrés, la pseudo-espérance de Grigoriev et Schoenebeck ; dans le carnet, la paire indiscernable du cycle 32 et le simplexe creux. Le schéma demanderait une chaîne de constructions dont chaque maillon gagne un ordre de cohérence, comme chaque relèvement thêta gagne un ordre de multiplicité.

| Étape du schéma | Riemann | Recouvrements |
|---|---|---|
| Route abandonnée | Stepanov–Bombieri | crible de Selberg tronqué, inclusion-exclusion de Bonferroni |
| Cas facile | corps finis | largeur bornée, symétrie, parités |
| Preuve transportable | multiplicité, signe, Fourier | Sherali–Adams, tubes, témoin dual |
| Point de blocage | multiplicité sur ℤ | cohérence locale en expansion (parité) |

## D · Propositions

Ordre : par disponibilité des outils dans le laboratoire, du moins coûteux au plus coûteux.

**P1 · Paires de parité sur le cercle.** Familles : transformation, combinatoire. Départ : complexité et algorithmes (certificat du cycle 32). Accueil : théorie des nombres (crible de Selberg, problème de parité), combinatoire et graphes (inclusion-exclusion approchée). Question : pour chaque k, quelle est la plus petite taille de cercle portant deux formules aux mêmes comptes sur tout groupe d'au plus k règles, l'une sans solution, l'autre avec ? `[Inférence]` Q_d ne dépend que des comptes d'ordre au plus 2d ; une croissance linéaire de cette taille fermerait toute la famille des cribles d'ordre k, pas seulement Q_d. Outils disponibles : `degre.py`, énumération exacte, programmation linéaire sur les petits cercles. Barrières : crible de Selberg et Linial–Nisan, relativisation, preuves naturelles, algébrisation `non analysé` (aucune source lue ne se prononce).

**P2 · Le cas facile reprouvé par un tube ou par conditionnement.** Familles : géométrisation, décomposition. Départ : complexité et algorithmes. Accueil : géométrie et topologie (complexes simpliciaux, contractibilité, tubes de Naiman et Wynn), optimisation (Sherali–Adams). Question : sur la construction du 29 novembre et les formules résolues par propagation, un certificat enrichi de produits d'indicatrices de littéraux, ou un tube abstrait de taille polynomiale, réfute-t-il avec une taille qui suit la largeur arborescente ? C'est l'étape 2 du schéma : une preuve du cas facile de même nature que le certificat. Coût moyen : calcul d'homologie et moindres carrés sur de petits cercles. Barrières : tubes et Sherali–Adams, les trois `non analysé`.

**P3 · Matrices de Kikuchi sur le cercle.** Familles : spectral, optimisation. Départ : complexité et algorithmes (formules aléatoires du cercle). Accueil : algèbre (spectre de matrices indexées par des groupes de lampes). Question : à partir de quelle densité de règles transversales un certificat spectral de niveau ℓ réfute-t-il les formules aléatoires du cercle, et la contrainte du cercle déplace-t-elle ce seuil par rapport à la 3-SAT aléatoire libre ? Coût élevé : lecture des sources, calcul de normes spectrales à grande taille. Barrières : `non analysé`.

## Limites et sources

Les rapprochements avec Selberg, les tubes et Sherali–Adams sont des inférences, non relues. Rien ici ne porte sur P contre NP : il s'agit de la puissance d'une famille de certificats.

- [lu] T. Tao, billet sur le problème de parité, 5 juin 2007 (jusqu'au caractère 100 000) ; notice « Selberg sieve ».
- [résumé seulement] Naiman et Wynn, *Ann. Statist.* 20, 1992, et JIPAM 2001 ; Bienstock et Özbay, *Discrete Optim.*, 2004 ; Linial et Nisan 1990, Kahn, Linial et Samorodnitsky 1996 (par le carnet).
- [de mémoire] Grigoriev 2001 ; Schoenebeck 2008 ; Ben-Sasson et Impagliazzo ; Alekhnovich et Razborov ; Nisan et Szegedy ; Paturi 1992 ; Scott et Sokal 2005 ; Feige et Ofek ; Wein, El Alaoui et Moore 2019 ; Guruswami, Kothari et Manohar 2022.

## Ce que le carnet savait déjà

- `memoire.py mots "inclusion-exclusion recouvrement degré"` : le blocage ; familles 280 et 318, sans rapport.
- `memoire.py sens "Comment compter les solutions sans corriger les recouvrements entre règles enfreintes ensemble ?"` : cycles 32 et 35, blocs disjoints, reconnaissance du 29 novembre, méthode polynomiale, résolution ETH, comptage difficile sur le cercle.
- `mots_sens.py "Un certificat de degré borné peut-il prouver l'absence de solution malgré les recouvrements ?"` : le blocage, la reconnaissance, les preuves d'absence.
- `mots_sens.py "découpage disjoint des solutions pour compter sans inclusion-exclusion"` : résolution ETH, fiches 22 et 17, blocs disjoints.
- `memoire.py sens "approximation du OU par un polynôme de petit degré Linial Nisan"` : la famille 127, sans rapport direct.
- Lues en entier : blocage, reconnaissance, cycles 32 et 35, blocs disjoints, preuves d'absence, famille 378, méthode polynomiale, résolution de Riemann, `familles-methodes.md`, carte des barrières. En partie : comptage sur le cercle (difficile, sans croisement), résolutions ETH et sensibilité.
- Le carnet savait : la croissance du degré, le lien supposé avec Linial–Nisan, l'écho de Stepanov, la facilité en largeur bornée, la #P-complétude sur le cercle (C-457, C-462) ; la méthode polynomiale renvoyait déjà ce blocage au Nullstellensatz. Il ignorait le crible de Selberg, le problème de parité, les tubes abstraits et Sherali–Adams.
