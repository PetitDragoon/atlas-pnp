---
aliases:
  - "Famille 095 · Cônes d’hyperbolicité et certificats par matrices de Gram"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-095/README.md"
---

# Famille 095 · Cônes d’hyperbolicité et certificats par matrices de Gram

Statut — Appui ciblé au certificat de couverture de CYC-0032, testé sur ses deux formules à six lampes.  
Relevé — 2026-11-28  
Mots-clés — cône d’hyperbolicité, représentation semidéfinie, complément de Schur, matrice de Gram, cercle signé  
Concepts — transfert, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Des variables auxiliaires permettent-elles toujours de décrire exactement un cône défini par les racines d’un polynôme au moyen d’une matrice positive ?** Pour le premier cône, aucune représentation directe ne convient, mais une matrice d’ordre cent avec trois cent sept variables auxiliaires donne une représentation exacte. Pour un autre cône, aucune taille finie ni aucun nombre fini de variables auxiliaires ne suffit. Dans ce dernier cas, une section du cône porte une violation qui persiste après projection.

**Comment calculer le certificat de couverture si les indicatrices de clauses donnent un Gram singulier ?** Le vecteur des effectifs appartient à l’image du Gram. Le complément de Schur calculé avec la pseudo-inverse donne le résidu minimal, qui majore le nombre de survivants même en présence de doublons.

**Quelle condition distingue les deux jumeaux après enrichissement des colonnes du Gram ?** Avec les produits des règles 1 et 5 puis 6 et 7, il reste à connaître le compte triple des règles 6, 7 et 8. Le résidu vaut 22/37 sur U et un sur S, qui possède un modèle.

## En mots simples

On voudrait savoir si un point appartient à une région en vérifiant la positivité d’une matrice. Une façon de gagner de la souplesse consiste à ajouter des nombres que l’on peut choisir pour réussir le test. Pour une première région, ces choix supplémentaires suffisent, même sur le bord. Pour une autre région, on isole une portion où tout test de ce type imposerait une inégalité précise. La violation est plus grande que l’erreur que les choix supplémentaires pourraient corriger.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Dans M3, remplacer les tranches angulaires par une matrice de tests. Dans M1, extraire une section dont les moments contredisent toute représentation projetée finie.
- **Sphère d’accueil** — algèbre, optimisation
- **Outil** — Sur une section projetée du second cône, tester une inégalité de trace à l’ordre quatre. — ancrage : « La preuve isole une section puis la projette. Un test par moments y viole une inégalité de trace à l’ordre quatre. »
- **Hypothèse qui rend l’outil applicable** — Une représentation finie imposerait une approximation dont la correction d’ordre huit est trop petite pour compenser la violation. — ancrage : « Un relèvement imposerait l’existence de points admissibles à distance $O(\varepsilon^{16})$, dont la correction sur l’inégalité reste d’ordre $O(\varepsilon^8)$, insuffisante pour réparer la violation. »
- **Forme d’obstacle levé** — Il fallait écarter toutes les tailles de matrices et toutes les listes finies d’auxiliaires pour un même cône. — ancrage : « Il existe un polynôme réel homogène hyperbolique dont le cône fermé exclut toute représentation par projection exacte d’une inégalité matricielle affine, pour toute taille finie, tout nombre fini d’auxiliaires et tous coefficients réels. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux clauses, les fonctions tests qui séparent les deux instances sont choisies pour ces instances.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montrent les trois manuscrits

Peut-on décrire exactement un cône convexe en demandant qu’une matrice symétrique dépende de façon affine des coordonnées et ait toutes ses valeurs propres positives ou nulles (notation $\succeq0$) ? Un **relèvement** autorise des coordonnées auxiliaires réelles. Un point appartient au cône dès qu’au moins un choix de ces coordonnées satisfait la contrainte. Les trois prépublications portent sur les cônes d’hyperbolicité. Pour un polynôme homogène hyperbolique dans la direction $e$, le cône fermé rassemble les $x$ pour lesquels toutes les racines de $t\mapsto p(te-x)$ sont positives ou nulles. [M1, p. 1, définition (1.1)]

**M2 fournit un premier cône.** Deux matrices symétriques $4\times4$ et un vecteur de trois réels donnent 23 coordonnées. Le polynôme explicite de degré 20 est hyperbolique en $e=(I_4,I_4,0)$. Pour toute taille finie et toute application matricielle linéaire réelle dans ces coordonnées, la région de positivité diffère du cône. Le quotient par $\det X$ se prolonge en un polynôme de degré 16 ayant le même cône. La preuve utilise une forme biquadratique $b$ positive ou nulle et non identiquement nulle. Toute forme bilinéaire réelle $\ell$ telle que $\ell^2\le b$ sur tous les couples de vecteurs de $\mathbb R^3$ est nulle, alors qu’une représentation directe fournirait une telle forme non nulle. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 4, lemme 2.1, p. 11, éq. (6.1)] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Nonspectrahedral-Hyperbolicity-Cone-September-24-2026/nonspectrahedral-hyperbolicity-cone.pdf)

**M3 représente ce même cône avec des auxiliaires.** Il existe des matrices fixes d’ordre 100 telles que, pour tout point des 23 coordonnées, l’appartenance équivaut à l’existence de 307 réels auxiliaires satisfaisant une seule inégalité matricielle homogène. L’équivalence inclut les matrices $X$ singulières. Sur chaque tranche angulaire, les auteurs partent d’une matrice d’ordre 20. Cinq fonctions trigonométriques de degré au plus deux donnent $20\times5=100$ coordonnées de test. Une identité propre à ces tranches garantit la réciproque du test. Les $22\times15=330$ coordonnées de la forme linéaire comprennent les 23 coordonnées imposées, d’où les 307 libres. Ces tailles sont des bornes de construction. [M3, p. 2, théorème 1.1, p. 5, lemme 3.1, p. 7–9, proposition 4.1 et § 4.2] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone-October-5-2026/Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone.pdf)

**M1 construit un autre cône qui échappe à tout relèvement fini.** Il existe un polynôme réel homogène hyperbolique dont le cône fermé exclut toute représentation par projection exacte d’une inégalité matricielle affine, pour toute taille finie, tout nombre fini d’auxiliaires et tous coefficients réels. La preuve isole une section puis la projette. Un test par moments y viole une inégalité de trace à l’ordre quatre. Un relèvement imposerait l’existence de points admissibles à distance $O(\varepsilon^{16})$, dont la correction sur l’inégalité reste d’ordre $O(\varepsilon^8)$, insuffisante pour réparer la violation. Cette obstruction réfute la conjecture de Lax projetée. [M1, p. 1, théorème 1.1, p. 4–5, proposition 2.2, p. 21, théorème 5.6] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hyperbolicity-Cones-Without-Semidefinite-Lifts-October-5-2026/nonliftable-hyperbolicity.pdf)

## Ce qui passe au cercle signé de CYC-0032

**Fait du laboratoire.** Une colonne de la matrice $A$ indique, pour chaque mot autorisé par le cercle, si la règle correspondante échoue. Le vecteur $b=A^\top\mathbf1$ donne les nombres d’échecs et $G=A^\top A$ compte les échecs communs. Si $N$ est le nombre de mots du cercle, chaque mot survivant contribue exactement un au carré de la distance $\|\mathbf1-Aa\|^2$, pour tout vecteur de coefficients $a$. Le minimum $R$ de cette quantité majore donc le nombre de survivants. Un résidu strictement inférieur à un certifie l’absence de solution. [Démonstration de CYC-0032, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Première application, y compris en présence de doublons.** La preuve de la proposition 2.2 de M1 donne le critère de Schur pour un bloc éventuellement singulier. La matrice de Gram des colonnes de $A$ et de $\mathbf1$ est positive ou nulle. Le critère impose $b\in\operatorname{im}G$ et donne comme complément $N-b^\top G^\dagger b=R$, où $G^\dagger$ est la pseudo-inverse. Cela justifie la résolution exacte de $Ga=b$ déjà employée par les agents. Pour les clauses $(1,3,5),(1,3,5),(1,2,3)$ du banc à six lampes, l’énumération donne $N=20$, $b=(1,1,0)$ et deux premières colonnes identiques de $G$, égales à $b$, la troisième nulle. Le choix $a=(1,0,0)$ donne $R=19$, égal aux 19 survivants. [M1, p. 4, preuve de la proposition 2.2] [Cas dupliqué du banc](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Deuxième application, un certificat sur les formules jumelles.** M3 construit sa matrice sur un espace de fonctions tests choisi pour retrouver les contraintes manquantes. Ici, on peut ajouter aux huit indicatrices d’échec $X_1,\ldots,X_8$ les deux produits $X_1X_5$ et $X_6X_7$. Ces deux colonnes s’annulent aussi sur tout modèle, donc le résidu majorant reste valable. Sur les jumeaux U et S du laboratoire, les intersections par paires déjà connues déterminent les entrées ajoutées, sauf une. Le produit scalaire de $X_6X_7$ avec $X_8$ est précisément le comptage triple demandé par les agents. [M3, p. 7, éq. (21)–(22)] [Définition des jumeaux et des intersections, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

| Formule à six lampes | Résidu avec huit colonnes | Intersection 6, 7, 8 | Résidu avec dix colonnes | Modèles énumérés |
|---|---:|---:|---:|---:|
| U | 34/21 | 1 | 22/37 | 0 |
| S | 34/21 | 0 | 1 | 1 |

Pour vérifier le certificat de U, prendre dans l’ordre des dix colonnes $37a=(37,34,27,37,37,37,15,37,-37,-52)$. La somme des carrés sur les 20 mots licites vaut $22/37<1$. Pour S, le résidu de 1 laisse les deux verdicts possibles à ce test. L’énumération trouve le modèle `001001`. L’enrichissement fournit ainsi un autre certificat rationnel de U au prix de la même interrogation triple. Le choix des deux produits est spécifique à ces instances. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Verdict.** La famille appuie le traitement du Gram singulier et permet de construire un certificat d’incompatibilité sur le témoin U. L’exactitude du relèvement trigonométrique de M3 dépend de son lemme 3.1. Une sélection de fonctions tests qui déciderait toute formule SAT reste à établir.

**Contrôles et portée.** Lecture ciblée des trois textes paginés et examen à 200 dpi des pages PDF 1, 4 et 21 de M1, 2 et 4 de M2, 2 et 7 de M3. Contre-lecture des quantificateurs, de la singularité et du seuil strict. Énumération des 64 mots de six bits, élimination rationnelle et vérification directe des résidus par somme des carrés. L’index Lean figé liste M2 et la déclaration `OAI.Paper256.main_result` sous `HyperbolicCones`. L’index indique une revue `unchecked`. Aucune compilation Lean ni reproduction du certificat de rang de M1 n’a été effectuée ici. Cette lecture et ses calculs relèvent d’un seul intervenant. [Fichier Lean indiqué par l’index](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Analysis/HyperbolicCones/Main.lean)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 28–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hyperbolicity-Cones-Without-Semidefinite-Lifts-October-5-2026/nonliftable-hyperbolicity.pdf#page=28), [M2, p. 13–14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Nonspectrahedral-Hyperbolicity-Cone-September-24-2026/nonspectrahedral-hyperbolicity-cone.pdf#page=13), [M3, p. 9–10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone-October-5-2026/Exact-Semidefinite-Lift-of-a-Nonspectrahedral-Hyperbolicity-Cone.pdf#page=9) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Man-Duen Choi et Tsit-Yuen Lam, *Extremal positive semidefinite forms* | 1977 | M2 [4] · M2, lemme 2.1, et M3, §2. La forme biquadratique extrémale ne domine aucun carré bilinéaire non nul. Elle définit le premier cône. | à verser |
| Kil-Chan Ha, *Notes on extremality of the Choi map* | 2013 | M2 [8] · M2, proposition 3.1. La correspondance entre formes biquadratiques et applications positives justifie le test de rang un. | à verser |
| Lars Gårding, *An inequality for hyperbolic polynomials* | 1959 | M2 [6] · M1, proposition 2.2, et M2, §7. La convexité des cônes d’hyperbolicité autorise les passages au milieu de deux points du cône. | à verser |
| OpenAI, *A Nonspectrahedral Hyperbolicity Cone* | 2026 | M3 [Ope26] · M3, p. 2. M2 définit le cône et prouve l’obstruction sans auxiliaires. M3 emploie ce résultat pour comparer les deux représentations et démontre le relèvement indépendamment. | [Famille 095](#questions-et-réponses) |
| Jean B. Lasserre, *Global optimization with polynomials and the problem of moments* | 2001 | M3 [Las01] · M1, §1.1, et M3, §4. La positivité des moments sur un espace fini de tests fournit le procédé matriciel. | à verser |
| Jean B. Lasserre, *Convex sets with semidefinite representation* | 2009 | M3 [Las09] · M3, §4.1. La construction de représentations par moments guide le choix de l’espace fini. La réciproque à degré fixé est prouvée dans M3. | à verser |
| Claus Scheiderer, *Spectrahedral shadows* | 2018 | M2 [17] · M1, p. 15. L’obstruction locale par sommes de carrés est adaptée aux développements finis de facteurs de Gram. | à verser |
| J. Bochnak, M. Coste et M.-F. Roy, *Real Algebraic Geometry* | 1998 | M1 [1] · M1, p. 8 et 19. La dimension des frontières et la stratification analytique semi-algébrique fournissent le domaine d’une section locale. | à verser |
| A. Lerario, L. Rizzi et D. Tiberio, *Quantitative approximate definable choices* | 2025 | M1 [14] · M1, p. 19. Le §2.2.2 donne aussi la stratification utilisée pour obtenir une section locale analytique. | à verser |

## Liaisons

- éclaire : [[3 - Veille OpenAI Math/openai-math-090|Famille 090 · Pourquoi les points du réseau triangulaire minimisent l’énergie]] (justifie par le critère de Schur le certificat de Gram à matrice singulière calculé dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-095/README.md`](../../../fiches/openai-math-095/README.md)
