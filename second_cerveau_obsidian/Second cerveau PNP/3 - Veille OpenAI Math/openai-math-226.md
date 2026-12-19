---
aliases:
  - "Famille 226 · Les boucles de doubles dimères dans le demi-plan"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-226/README.md"
---

# Famille 226 · Les boucles de doubles dimères dans le demi-plan

Statut — Appui local au comptage par frontières de CYC-0002 et à l’explication des flèches réversibles de CYC-0016.  
Relevé — 2026-11-28  
Mots-clés — couplage parfait, doubles dimères, CLE₄ emboîté, mineur de matrice, cycle alternant  
Concepts — asymptotique, comptage, compression, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Comment retrouver le tracé entier de boucles aléatoires quand on sait seulement quels points elles entourent ?** Connaître les points entourés peut masquer une excursion qui s’éloigne puis revient presque sur ses pas. Le manuscrit contrôle les traversées de bandes et leurs signes sur de petits intervalles. Il obtient ainsi la convergence des boucles de toute taille macroscopique, à toutes les profondeurs d’emboîtement.

**Dans quel domaine les doubles dimères donnent-ils CLE₄ ?** Le manuscrit traite le réseau carré temperléen dans le demi-plan supérieur et obtient l’ensemble emboîté de toutes les boucles macroscopiques lorsque le maillage tend vers zéro.

**Qu’a en commun une boucle de doubles dimères avec un témoin du cycle 16 ?** Une boucle orientée que les lectures laissent libre peut être retournée. Les orientations avant et après inversion témoignent de la mobilité d’une flèche.

## En mots simples

Sur un quadrillage, on superpose deux façons de recouvrir les sommets par des paires de voisins. Les arêtes qui restent après effacement des doublons forment des boucles. Deux boucles peuvent entourer les mêmes points marqués alors que l’une fait un long détour. Pour repérer ces détours, on regarde comment les courbes traversent des bandes étroites. On peut alors comparer le tracé de toutes les grandes boucles quand la maille diminue.

## Ce qui a débloqué

- **Familles** — compacité et limite, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Des observations autour de points marqués sont complétées par un contrôle du tracé entre ces observations.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Contrôler les traversées et leurs signes à petite échelle. — ancrage : « La preuve contrôle les traversées de bandes puis leurs signes sur de petits intervalles pour exclure ces retours [M1, p. 2, théorème 1.1, p. 3–4, §1.3–1.4, p. 29, lemme 5.5]. »
- **Hypothèse qui rend l’outil applicable** — Superposer deux tirages indépendants de la loi du demi-plan. — ancrage : « Sur le réseau carré de pas $\delta$ dans le demi-plan supérieur $H$, on tire deux couplages parfaits indépendants selon la loi de Temperley. »
- **Forme d’obstacle levé** — Il fallait exclure les détours invisibles dans les données d’enroulement. — ancrage : « Savoir quels points une boucle entoure, résultat antérieur utilisé au théorème 1.2, peut laisser échapper une longue excursion suivie d’un retour. »
- **Ce que l’outil ne donne pas** — L’identité de comptage par colonnes suppose que les chemins conservent l’ordre des rangées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Un dimère recouvre deux sommets voisins. Un couplage parfait recouvre chaque sommet exactement une fois. Sur le réseau carré de pas $\delta$ dans le demi-plan supérieur $H$, on tire deux couplages parfaits indépendants selon la loi de Temperley. Cette loi est obtenue comme limite locale de couplages uniformes sur des domaines finis dont le sommet de bord supprimé s’éloigne à l’infini. On superpose les deux tirages et on efface les arêtes prises deux fois. Il reste presque sûrement des boucles simples de longueur paire, dont les arêtes proviennent alternativement des deux tirages [M1, p. 1, §1.1].

Le théorème 1.1 établit que, pour toute suite de pas tendant vers zéro, la collection des boucles transportées dans le disque par $F(z)=(z-i)/(z+i)$ converge en loi vers le CLE₄ emboîté, l’ensemble aléatoire de boucles conformes de paramètre 4, avec toutes ses générations. La famille des lois est tendue. À précision $\varepsilon$, la topologie demande d’apparier **toute** boucle de diamètre supérieur à $\varepsilon$ de chaque côté avec une courbe distante d’au plus $\varepsilon$, après reparamétrage et éventuel changement d’orientation. Savoir quels points une boucle entoure, résultat antérieur utilisé au théorème 1.2, peut laisser échapper une longue excursion suivie d’un retour. La preuve contrôle les traversées de bandes puis leurs signes sur de petits intervalles pour exclure ces retours [M1, p. 2, théorème 1.1, p. 3–4, §1.3–1.4, p. 29, lemme 5.5]. Unique manuscrit de la famille, OpenAI, 23 septembre 2026. [M1 · *The Curve Scaling Limit of Half-Plane Double Dimers*, édition figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf)

## CYC-0002 · Compter de part et d’autre d’une coupure

**Fait du laboratoire.** Sur un arbre de clauses fourni, le cycle conserve les nombres d’affectations locales par état de frontière. À la fusion, il multiplie les comptes compatibles et additionne leurs produits. Son résultat en $O(4^w\,\mathrm{poly}(N))$ porte sur la sortie explicite des tables, où $w$ désigne la largeur et $N$ la longueur de l’entrée. [Bilan du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Fait du manuscrit.** Dans un rectangle de $m$ colonnes et $n=2p+1$ rangées, avec $m$ impair et un coin supprimé, une coupure entre colonnes porte les bits des dimères qui la traversent. Complémenter un bit sur deux transforme cet état en positions de $p$ particules. Chaque particule reste sur sa rangée ou saute sur une rangée voisine autorisée. Les sauts conservent l’ordre des particules. Pour une colonne, le nombre de transitions entre deux ensembles de rangées est donc un mineur de la matrice à une particule $A$, ou de sa transposée selon la parité de la colonne [M1, p. 5–6, §2.1–2.2, équation (2)].

**Transfert et test.** On peut présenter le rectangle au cycle 2 avec une variable par arête et des clauses imposant exactement une arête choisie à chaque sommet. La somme sur les frontières intermédiaires devient alors, par l’identité de Cauchy–Binet, le mineur d’un produit de matrices de taille $n$. Pour $m=3$, $n=5$, les rangées d’entrée sont $3,5$ et celles de sortie $2,4$. Dans $AA^{\mathsf T}A$, le bloc correspondant a pour lignes $(5,1)$ et $(5,4)$. Son déterminant vaut $5\times4-1\times5=15$. Une énumération séparée qui apparie le premier sommet libre à chacun de ses voisins libres retrouve **15 couplages** sur les 14 sommets. Ce calcul fournit un oracle de vérification et une représentation compacte pour les fusions consécutives de cette famille. Sur un arbre quelconque, les clauses du cycle 2 peuvent relier des variables sans ordre de rangées compatible. Le manuscrit ne fournit alors ni matrice à une particule ni compression des tables demandées.

## CYC-0016 · Expliquer pourquoi une flèche peut changer de sens

**Fait du laboratoire.** Dans un prolongement compatible des observations, une liaison cachée $q\to t$ est réversible exactement lorsqu’un chemin caché orienté ramène de $t$ à $q$ sans emprunter la liaison. Inverser le cycle ainsi formé préserve les quotas d’entrées. [Démonstration du critère de retour](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

**Transfert.** Dans M1, chaque boucle simple d’une superposition admet deux attributions alternées des arêtes aux couplages. Les échanger sur une boucle conserve un dimère par sommet dans chaque couplage [M1, p. 9, §2.5]. Pour traduire cette opération dans la glace, on peut associer à chaque liaison un sommet et à chaque site deux places d’entrée. Un couplage parfait attribue chaque liaison à une place de l’extrémité vers laquelle elle pointe. Une liaison observée n’a accès qu’aux places de son extrémité imposée. Dans un cycle orienté de liaisons cachées, chaque liaison peut prendre, à sa nouvelle extrémité, la place libérée par la précédente. C’est exactement un échange sur un cycle alternant de ce graphe d’attribution. Cela explique le témoin positif du cycle 16. Deux places d’un même site peuvent aussi être permutées sans changer les flèches. Les courbes et la loi limite de M1 ne donnent aucune fréquence de flèches forcées sur le réseau de glace.

**Verdict.** La preuve finie fournit un cas calculable de fusion au cycle 2 et une interprétation du certificat de réversibilité au cycle 16. La convergence vers CLE₄ ne modifie aucune conclusion du laboratoire sur P contre NP.

**Contrôles et portée.** Lecture ciblée du PDF de 33 pages et de son texte paginé, relecture adverse des hypothèses de bord, d’indépendance et d’ordre des limites, contrôle visuel du théorème p. 2 et des conventions matricielles p. 6. Le test à 14 sommets porte sur le compte fini. L’index Lean fourni ne contient aucune entrée au titre du manuscrit. Aucune compilation locale ni reproduction de la preuve asymptotique. Cette fiche résulte de la lecture d’un seul intervenant, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1, p. 32–33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-curve-scaling-limit-of-half-plane-double-dimers-September-23-2026/paper.pdf#page=32)) et les passages qui emploient chaque travail. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Aizenman et A. Burchard, [*Hölder regularity and dimension bounds for random curves*](<https://doi.org/10.1215/S0012-7094-99-09914-3>) | 1999 | M1 [1], p. 22. Transforme le contrôle des traversées à plusieurs échelles en compacité des courbes paramétrées. | à verser |
| T. Bai et Y. Wan, [*On the crossing estimates for simple conformal loop ensembles*](<https://arxiv.org/abs/2106.11088v3>) | 2023 | M1 [2], p. 3. Contrôle la queue du développement en laminations pour les boucles limites. | à verser |
| M. Basok et D. Chelkak, [*Tau-functions à la Dubédat and probabilities of cylindrical events for double-dimers and CLE(4)*](<https://doi.org/10.4171/JEMS/1072>) | 2021 | M1 [3], p. 4. Donne la finitude des grandes boucles emboîtées dans un domaine borné. | à verser |
| M. Basok et K. Izyurov, [*Nesting of double-dimer loops: local fluctuations and convergence to the nesting field of CLE(4)*](<https://arxiv.org/abs/2501.01574v1>) | 2025 | M1 [4], p. 4. Identifie la limite des enroulements autour de points marqués du demi-plan. | à verser |
| P. Billingsley, *Weak Convergence of Measures: Applications in Probability* (ISBN 9781611970623) | 1971 | M1 [5], p. 25. Permet d’extraire et de réaliser conjointement une sous-suite convergente. | à verser |
| S. S. Cairns, [*An elementary proof of the Jordan–Schoenflies theorem*](<https://doi.org/10.2307/2031698>) | 1951 | M1 [6], p. 29. Redresse une courbe simple pour distinguer ses deux côtés. | à verser |
| R. Durrett, [*Probability: Theory and Examples*](<https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf>) | 2019 | M1 [8], p. 26. Permet de tirer l’ensemble de boucles conditionnellement à ses données de ponctures. | à verser |
| I. Gessel et G. Viennot, *Binomial determinants, paths, and hook length formulae* | 1985 | M1 [9], p. 6. Interprète le déterminant de transition comme un compte de chemins disjoints. | à verser |
| R. W. Kenyon, J. G. Propp et D. B. Wilson, [*Trees and matchings*](<https://doi.org/10.37236/1503>) | 2000 | M1 [13], p. 19. Traduit les couplages du rectangle en arbres couvrants. | à verser |
| E. H. Lieb, [*Solution of the dimer problem by the transfer matrix method*](<https://doi.org/10.1063/1.1705163>) | 1967 | M1 [15], p. 6. Donne les modes de la matrice de transfert d’une colonne. | à verser |
| B. Lindström, [*On the vector representations of induced matroids*](<https://doi.org/10.1112/blms/5.1.85>) | 1973 | M1 [16], p. 6. Relie le mineur de la matrice à des familles de chemins sans croisement. | à verser |
| J. G. Propp et D. B. Wilson, [*How to get a perfectly random sample from a generic Markov chain and generate a random spanning tree of a directed graph*](<https://doi.org/10.1006/jagm.1997.0917>) | 1998 | M1 [17], p. 19. Autorise un ordre fixé des départs dans le tirage des arbres. | à verser |
| J. Rasmussen et P. Ruelle, [*Refined conformal spectra in the dimer model*](<https://doi.org/10.1088/1742-5468/2012/10/P10002>) | 2012 | M1 [18], p. 6. Donne l’analyse en modes sinusoïdaux de la matrice de transfert à bord ouvert. | à verser |
| S. Sheffield et W. Werner, [*Conformal loop ensembles: the Markovian characterization and the loop-soup construction*](<https://doi.org/10.4007/annals.2012.176.3.8>) | 2012 | M1 [19], p. 4. Fournit la loi récursive des boucles emboîtées et leurs propriétés de séparation. | à verser |
| D. B. Wilson, [*Generating random spanning trees more quickly than the cover time*](<https://doi.org/10.1145/237814.237880>) | 1996 | M1 [21], p. 4. Tire l’arbre enraciné du rectangle au moyen de marches aléatoires. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-226/README.md`](../../../fiches/openai-math-226/README.md)
