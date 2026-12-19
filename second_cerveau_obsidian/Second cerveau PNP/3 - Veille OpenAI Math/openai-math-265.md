---
aliases:
  - "Famille 265 · Quelle information doit traverser une coupure ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-265/README.md"
---

# Famille 265 · Quelle information doit traverser une coupure ?

Statut — Appui local à CYC-0037. La factorisation utilisée dans M2 donne un certificat de rang pour une frontière précise du cercle de lampes.  
Relevé — 2026-11-28  
Mots-clés — loi d’aire, écart spectral, intrication, réseaux de tenseurs, PEPS, rang matriciel, clauses disjointes  
Concepts — coupure, compression, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment borner l’information qu’une région partage avec son extérieur quand le nombre de sites augmente ?** Lorsque le fondamental est unique et que l’écart d’énergie reste minoré, on peut additionner des contributions contrôlées par le bord de la région. Sur un carré à interactions entre proches voisins, des estimations entre régions séparées permettent aussi d’approcher le vecteur entier.

**Quelles données uniformes suffisent à la loi d’aire en dimension deux ?** Une borne sur la dimension locale, la portée et la force des interactions, plus une minoration de la lacune globale au-dessus d’un fondamental unique, donnent une entropie au plus proportionnelle au nombre d’arêtes de bord.

**Que montre le rang de la matrice à la coupure du cercle de CYC-0037 ?** Toute représentation qui transmet seulement D états à travers la coupure factorise la matrice par un indice de taille D. Le rang exponentiel observé force donc un nombre exponentiel d’états pour cette lecture physique.

## En mots simples

Une région peut contenir beaucoup de sites et ne toucher le reste du système que par un petit nombre de liaisons. Une estimation qui compte tous ses sites risque donc de surestimer ce qu’elle partage avec l’extérieur. On répartit la région en morceaux et on mesure ce que chacun ajoute à l’information déjà comptée. Avec une séparation uniforme entre l’énergie la plus basse et les suivantes, le total se contrôle par les liaisons du bord.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — physique mathématique
- **Transformation** — Décomposer la région pour borner son entropie, puis utiliser les estimations entre régions séparées pour raccorder des tenseurs sur le carré.
- **Sphère d’accueil** — information
- **Outil** — Découpage ordonné de la région et contrôle de l’information mutuelle morceau par morceau. — ancrage : « Dans le cas général, la preuve découpe la région en deux familles ordonnées et contrôle l’information mutuelle de chaque morceau avec l’extérieur et les morceaux précédents de sa famille. »
- **Hypothèse qui rend l’outil applicable** — Les paramètres locaux sont bornés et le fondamental unique est séparé du reste du spectre par un écart uniforme. — ancrage : « Une borne sur la dimension locale, la portée et la force des interactions, plus une minoration de la lacune globale au-dessus d’un fondamental unique, donnent une entropie au plus proportionnelle au nombre d’arêtes de bord. »
- **Forme d’obstacle levé** — Il fallait sommer l’information de tous les morceaux en ne payant que pour le bord. — ancrage : « La contribution totale est proportionnelle au nombre d’arêtes du bord. »
- **Ce que l’outil ne donne pas** — L’existence du réseau approchant laisse ouvert le coût du calcul de ses coefficients et de sa contraction.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

**M1 · L’information partagée dépend du bord.** On place un système quantique de dimension $q$ en chacun des $|\Lambda|$ sites d’un domaine fini quelconque de la grille carrée. Les arêtes joignent les voisins présents dans le domaine, même si celui-ci a des trous. Le système peut occuper $q^{|\Lambda|}$ états de base. Fixons les entiers $q\ge1$, $R\ge0$ et les réels $J,\Delta>0$. L’hamiltonien comporte au plus un terme hermitien de norme $\le J$ par support non vide de diamètre $\le R$, mesuré en distance de graphe interne. Son état de plus basse énergie $\Omega$ est unique à une phase près. Tout état orthogonal à $\Omega$ a une énergie moyenne supérieure d’au moins $\Delta$ à l’énergie fondamentale.

Il existe alors une même constante finie $C(q,R,J,\Delta)$ telle que, pour tout domaine, tout hamiltonien satisfaisant ces conditions et tout ensemble de sites $A$, l’entropie d’intrication vérifie $S_\Omega(A)\le C|\partial_\Lambda A|$. Le bord compte les arêtes reliant $A$ à son complément. Lorsque le bord est vide, les composantes se séparent et l’entropie vaut zéro. Dans le cas général, la preuve découpe la région en deux familles ordonnées et contrôle l’information mutuelle de chaque morceau avec l’extérieur et les morceaux précédents de sa famille. La contribution totale est proportionnelle au nombre d’arêtes du bord. L’écart spectral porte sur le système entier. [M1, p. 3, théorème 1.1, p. 9, lemme 2.2, p. 78, lemme 11.1, et p. 88, fin de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf)

**M2 · Représenter le vecteur entier.** Sur un carré ouvert de $L^2$ sites, un réseau PEPS place un tenseur à chaque site. Deux voisins portent un indice commun et l’on somme sur cet indice pour les raccorder. Fixons $q\ge2$ entier et $J,\Delta>0$. Il existe $C,c>0$ dépendant seulement de ces paramètres tels que, pour tout entier $L\ge2$ et tout hamiltonien à termes de site et de proches voisins de norme $\le J$ ayant un état fondamental unique et un écart global $\ge\Delta$, il existe un PEPS non nul $\Phi$ sur la même grille. Chaque indice commun prend au plus $CL^c$ valeurs. Après normalisation et choix de la phase, la distance entre $\Phi/\|\Phi\|$ et $\Omega$ est au plus $1/L$ en norme vectorielle globale. M2 utilise à la fois la loi d’aire de M1 et ses estimations d’information entre régions séparées. Les opérations sur des zones de taille logarithmique et le routage des indices rendent les descriptions compatibles sur toute la grille. Les coefficients des tenseurs peuvent dépendre arbitrairement de l’état. La complexité de leur construction et de leur contraction reste hors de l’énoncé. [M2, p. 3, théorème 1.1, p. 5, §1.3, p. 52, lemme 8.2, et p. 53–54, annexe A](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf)

## Ce que la coupure permet de vérifier dans CYC-0037

**Fait du laboratoire.** Le cercle à trois bandes porte $t$ clauses positives sur $6t$ lampes dans la famille étudiée ici. Les lampes sont groupées en paires, dont la première lampe constitue un port. Chaque clause utilise le port de sa colonne dans chacune des trois bandes. Après les $2t$ premières lampes, $2^t$ ensembles de clauses déjà satisfaites sont distinguables par leurs prolongements. En lisant les trois bandes par colonnes, les agents comptent néanmoins en gardant 64 valeurs de colonne possibles. [Démonstration du cycle, §3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Opération empruntée à M2.** Dans la preuve du lemme 6.2, on contracte les tenseurs à l’intérieur de chaque côté d’une coupure, puis on regroupe les indices traversants en un seul. Avec les affectations de gauche en lignes et celles de droite en colonnes, la matrice obtenue a la forme $UV^{\mathsf T}$. Si l’indice groupé prend $D$ valeurs, cette matrice a rang au plus $D$. La preuve de M2 utilise cette factorisation pour majorer une norme sous des hypothèses de normalisation. L’identité algébrique s’applique aussi à la table exacte des mots acceptés, avec des coefficients complexes quelconques. [M2, p. 35, preuve du lemme 6.2, avant (6.8)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf)

**Inférence et test.** À la coupure physique après la première bande, choisissons comme ports successifs les mots binaires $x,y,y$, chacun de longueur $t$. Faisons suivre chaque port de son complément. Toute fenêtre circulaire de trois lampes contient ainsi deux valeurs opposées. La clause $i$ accepte exactement quand $x_i\lor y_i=1$. La sous-matrice des mots acceptés, indexée par $x$ et $y$, est donc le produit tensoriel de $t$ copies de $K=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$. Comme $\det K=-1$, elle est inversible et son rang vaut $2^t$. Toute représentation linéaire **exacte de l’indicatrice de tous les mots** respectant cette coupure exige donc $D\ge2^t$, où $D$ est le produit des dimensions des indices qui la traversent.

Pour $t=2$, en ordonnant les mots $00,01,10,11$, l’évaluation directe des fenêtres et des deux clauses donne les lignes $0001$, $0011$, $0101$, $1111$. Le déterminant vaut $1$. Le même calcul sur les lampes donne des rangs de $2,4,8,16$ pour $t=1,2,3,4$. Ce certificat explique pourquoi un unique petit indice linéaire exact échoue à cette coupure. Il est compatible avec le comptage par colonnes du cycle. La seule valeur du compte final, les autres coupures et les représentations approximatives relèvent de questions différentes.

## Contrôles et verdict

Lecture ciblée des textes paginés des deux PDF (90 et 56 pages). Les énoncés de M1 et M2 en p. 3 et la factorisation de M2 en p. 35 ont été relus sur des rendus à 200 ppp. La contre-lecture a porté sur la distance interne du domaine, l’ordre des quantificateurs, la normalisation de l’approximation et la restriction du certificat au rang exact. Pour le test, les 340 couples de préfixe et de continuation aux quatre tailles ont été évalués à partir des lampes, puis les déterminants ont été calculés en arithmétique rationnelle. L’index Lean de la révision figée ne contient aucune entrée retrouvée pour ces deux titres. Aucune compilation locale ni reproduction intégrale des preuves physiques. Les passes de lecture et de contrôle ont été réalisées par le même lecteur.

**Verdict.** Une étape algébrique de M2 appuie l’obstruction de lecture physique de CYC-0037 par un certificat de rang exponentiel à cette coupure. Le comptage exact sur tous les câblages disjoints et la question P contre NP restent ouverts.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 88)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf#page=88), [M2 (références p. 55)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-PEPS-approximation-of-gapped-square-grid-ground-states-September-24-2026/paper.pdf#page=55).

La [liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/loi-aire-et-reseaux-de-tenseurs-travaux-anterieurs.md) précise les emprunts de chaque manuscrit. Les étapes principales figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert Alicki et Mark Fannes, *Continuity of quantum conditional information* | 2004 | Méthode de continuité de l’entropie conditionnelle, avec une dimension contrôlée. M1, p. 7 (réf. 1). | à verser |
| Eric A. Carlen et Anna Vershynina, *Recovery map stability for the data processing inequality* | 2020 | Identité de compression des résolvantes dans le défaut d’entropie relative. M1, p. 28 (réf. 14). | à verser |
| Matthias Christandl, Robert König, Graeme Mitchison et Renato Renner, *One-and-a-half quantum de Finetti theorems* | 2007 | Mesure cohérente utilisée pour approcher les marginales symétriques. M1, p. 39 (réf. 17). | à verser |
| Alexei Kitaev, *Anyons in an exactly solved model and beyond* | 2006 | Filtre spectral centré donnant des contraintes qui annulent le fondamental. M1, p. 20 (réf. 23). | à verser |
| Elliott H. Lieb et Derek W. Robinson, *The finite group velocity of quantum spin systems* | 1972 | Borne de propagation pour les commutateurs d’observables éloignées. M1, p. 18 (réf. 26). | à verser |
| Elliott H. Lieb et Mary Beth Ruskai, *Proof of the strong subadditivity of quantum-mechanical entropy* | 1973 | Sous-additivité forte pour contrôler l’information après conditionnement. M1, p. 7 (réf. 27). Inégalités d’entropie utilisées pour les petites régions. M2, p. 7 (réf. 12). | à verser |
| OpenAI, *A two-dimensional area law from a global spectral gap* | 2026 | Loi d’aire et bornes d’information du manuscrit compagnon. M2, p. 7–10, 53–54 (réf. 15). | [[3 - Veille OpenAI Math/openai-math-265\|fiche de la famille 265]] |
| Armin Uhlmann, *The “transition probability” in the state space of a ∗-algebra* | 1976 | Recouvrement entre purifications dans l’estimation de la fidélité. M2, p. 7 (réf. 20). | à verser |

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (explique par un minorant de rang le changement d’ordre des bandes de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-265/README.md`](../../../fiches/openai-math-265/README.md)
