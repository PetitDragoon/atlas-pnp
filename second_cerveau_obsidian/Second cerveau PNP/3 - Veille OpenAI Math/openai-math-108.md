---
aliases:
  - "Famille 108 · Approcher le permanent par un déterminant exige une taille au moins cubique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-108/README.md"
---

# Famille 108 · Approcher le permanent par un déterminant exige une taille au moins cubique

Statut — Borne algébrique annoncée par le manuscrit. Transfert de sa formule de comptage vérifié sur le témoin de CYC-0037.
Relevé — 2026-11-28
Mots-clés — permanent, déterminant, limites coefficient par coefficient, sommes de chemins, lampes du cercle
Concepts — borne, modele, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Quelle taille faut-il donner à une matrice pour que son déterminant approche le permanent d’une matrice de variables indépendantes ?** Lorsque les entrées sont affines complexes et que l’approximation converge coefficient par coefficient, l’ordre nécessaire croît au moins comme le cube de la taille de la matrice de départ. Le théorème donne une constante explicite dès la taille 1408.

**Comment écrire le comptage des chemins d’un graphe acyclique comme un déterminant ?** Avec A la matrice d’adjacence pondérée indexée par destination puis source, on borde I−A par la colonne de la source, l’opposé de la ligne du puits et un zéro en bas à droite. Le déterminant obtenu somme les poids des chemins.

**Quelle réduction manque pour utiliser le minorant du permanent sur le compteur du cercle ?** Le calcul convertit le compteur en déterminant. Pour importer le minorant, il faudrait réaliser dans les recâblages du cercle un permanent symbolique de taille croissante en maîtrisant taille et poids.

## En mots simples

Le déterminant donne des signes différents à des produits que l’on voudrait tous additionner. On peut essayer de faire disparaître ces signes en utilisant une matrice plus grande. Même si ses coefficients peuvent changer à chaque essai, sa taille impose une limite. Pour la mesurer, on choisit une famille de matrices sur laquelle on peut compter des points d’intersection. Leur nombre impose une taille minimale à toute la représentation.

## Ce qui a débloqué

- **Familles** — géométrisation, combinatoire
- **Sphère de départ** — algèbre
- **Transformation** — Extraire un coefficient du permanent, puis restreindre ce coefficient à une hypersurface lisse dont le degré et la dimension imposent un ordre minimal au déterminant (M1, §§ 3, 7–8).
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Compter les intersections polaires d’une section lisse du permanent. — ancrage : « Le dénombrement d’intersections avec des dérivées directionnelles impose à tout déterminant qui l’approche un ordre d’au moins $(r-1)(d-1)/(4e)$. »
- **Hypothèse qui rend l’outil applicable** — La section complexe obtenue a une hypersurface projective lisse. — ancrage : « Elle en déduit une section complexe dont l’hypersurface projective est lisse. »
- **Forme d’obstacle levé** — Borner l’ordre nécessaire même quand on autorise une limite de représentations affines. — ancrage : « Lorsque les entrées sont affines complexes et que l’approximation converge coefficient par coefficient, l’ordre nécessaire croît au moins comme le cube de la taille de la matrice de départ. »
- **Ce que l’outil ne donne pas** — Le compteur du laboratoire s’écrit comme un déterminant. La minoration demanderait une représentation dans le sens inverse.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat du manuscrit

Le permanent d’une matrice carrée additionne tous les produits qu’on obtient en choisissant une entrée par ligne et par colonne. Le déterminant attribue en plus un signe à chaque permutation. Peut-on récupérer cette somme sans signes en prenant le déterminant d’une matrice plus grande ? L’unique manuscrit, daté du 24 septembre 2026, donne une borne inférieure sur l’ordre de cette matrice. [M1, p. 2, théorème 1.1] · [Manuscrit à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026.pdf)

L’entrée symbolique est une matrice $m\times m$ de $m^2$ variables indépendantes. Pour **tout entier $m\ge 1408$**, si des déterminants d’ordre fixe $n$, à entrées affines complexes en ces variables, convergent coefficient par coefficient vers le permanent, alors

$$n\ \ge\ \frac{m^3}{5\,529\,600\,e}.$$

Les coefficients des matrices peuvent varier sans borne au cours de l’approximation. Une représentation exacte donne une suite constante, donc satisfait la même inégalité. Le corollaire 9.2 en déduit des bornes $\Omega(m^3)$ sur le nombre de sommets et sur le nombre d’arêtes d’un graphe acyclique qui calcule le permanent en additionnant les produits des étiquettes affines le long de ses chemins. La conclusion subsiste en limite lorsque le budget correspondant est fixé, même si le graphe varie. [M1, p. 2, équation (1.1) et théorème 1.1, p. 32–33, corollaires 9.1–9.2]

**Origine de l’exposant trois.** Les auteurs extraient le coefficient de $s^qt^q$ dans $\operatorname{per}_k(X+sI+tD)$, où $D$ est diagonale. Deux dispositifs de couplage imposent exactement $q$ choix de chaque couleur. Pour un ensemble fixé de $q$ choix, chacun des deux dispositifs a $((k-q)!)^2$ prolongements. Un montage à poids signés synchronise les choix. Le facteur global non nul sur $\mathbb C$ s’annule en caractéristique deux. C’est donc sur le *coefficient entier initial* que la preuve étudie les zéros du gradient en caractéristique deux. Elle en déduit une section complexe dont l’hypersurface projective est lisse. Pour $k\ge128$, cette section a degré $r=k-2\lfloor(k-1)/3\rfloor$ en $d=\lfloor k^2/100\rfloor$ variables. Le dénombrement d’intersections avec des dérivées directionnelles impose à tout déterminant qui l’approche un ordre d’au moins $(r-1)(d-1)/(4e)$. La section étant une substitution affine fixe du permanent pour $m\ge11k-2\lfloor(k-1)/3\rfloor$, la minoration s’y transporte en prenant $k=\lfloor m/11\rfloor$. [M1, p. 5, figure 1, p. 6–9, lemme 2.1, théorème 2.3 et proposition 3.1, p. 22–25, lemme 7.1 et proposition 7.3, p. 32]

## Le comptage des lampes de CYC-0037

**Fait du laboratoire.** Sur le cercle à six lampes, chaque fenêtre de trois lampes doit contenir les deux valeurs. Une clause positive impose qu’au moins une des lampes 1, 3 et 5 soit allumée. Le cycle compte les mots complets en conservant les deux derniers bits à chaque nouvelle lecture et en vérifiant la fermeture du cercle. Les sept réglages autorisés des trois ports ont des nombres de prolongements différents. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Audit du cycle](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0037-audit.md)

**Transfert calculé.** La preuve du corollaire 9.2 fournit une seconde écriture exacte de ce compteur. Dans un graphe acyclique, si $A_{v,u}$ est le poids de l’arête $u\to v$ (ou la somme des poids en cas d’arêtes parallèles), la somme des poids des chemins de la source $s$ au puits $t$ vaut

$$\det\begin{pmatrix}I-A&e_s\\-e_t^{\mathsf T}&0\end{pmatrix},$$

où $e_s,e_t$ sont leurs vecteurs de coordonnées. Pour l’appliquer, j’ai construit un graphe par couches. Le premier arc choisit les deux premiers bits. Chaque état retient ces deux bits pour la fermeture, les deux derniers et un indicateur disant si un port allumé a déjà été lu. Le passage au puits impose la clause et les deux dernières fenêtres. Un port éteint donne à son arc le poids $z$, tous les autres choix le poids 1. Chaque mot admis fournit exactement un chemin. [M1, p. 33, preuve du corollaire 9.2]

Ce graphe a 53 sommets et 68 arcs avant élagage. Son déterminant d’ordre 54 donne respectivement **1, 1, 19 et 55** pour $z=-1,0,1,2$, par élimination entière. Une énumération distincte des $2^6=64$ mots donne le polynôme $1+9z+9z^2$. Les six réglages mixtes des ports ont chacun trois prolongements, le réglage $111$ en a un et la clause exclut $000$. Ainsi la valeur 19 compte bien les mots complets. Les quatre évaluations suffisent aussi à identifier le polynôme du graphe, puisque ses chemins traversent au plus trois ports.

**Verdict.** La formule de somme des chemins fournit un contrôle algébrique du comptage de CYC-0037. Pour en déduire un minorant sur les recâblages du cercle, il faudrait y réaliser le permanent symbolique de taille croissante avec un contrôle de la taille et des poids. Le calcul à six lampes établit la traduction du compteur en déterminant dans l’autre sens. De même, les séparateurs de Gap-MCSP de CYC-0005 lisent une table de bits et doivent décider une promesse avec des portes booléennes générales. La borne cubique du manuscrit porte sur la représentation d’un polynôme complexe fixé et laisse ouverte l’obligation superlinéaire de ce cycle. [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md) · [Énoncé et obligation de CYC-0005](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md)

## Portée des vérifications

Lecture ciblée du texte paginé, contre-lecture des hypothèses et vérification sur des extraits du PDF rendus à 200 dpi (p. 2, 5, 7, 8, 9 et 33). J’ai recalculé le facteur numérique $3200\cdot12^3=5\,529\,600$ et, dans la matrice de synchronisation de la page 9, le permanent $-2$ et les quatre sous-permanents nuls de taille deux. Ces annulations signées autorisent des couplages individuels de poids opposés. Les comptes du cercle ont été recalculés pour cette fiche par un seul lecteur. Le titre de M1 est absent du catalogue Lean fourni à la révision étudiée. La preuve géométrique complète et une éventuelle compilation Lean n’ont pas été reproduites localement. L’audit lié ci-dessus concerne le cycle antérieur et ne constitue pas un audit indépendant de cette lecture.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux. [M1, p. 34–35](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026/A-cubic-lower-bound-for-border-determinantal-complexity-of-the-permanent-September-24-2026.pdf#page=34)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Adams et al., *Darboux coordinates and Liouville-Arnold integration in loop algebras* | 1993 | M1, réf. 1, p. 19 · Équations d’adjointe pour décrire un diviseur spectral. La longueur uniforme du schéma est établie dans M1. | à verser |
| Baranovsky, *On punctual Quot schemes for algebraic surfaces* | 1998 | M1, réf. 3, p. 21 · Décrit le quotient ponctuel par deux opérateurs nilpotents commutants et un vecteur cyclique. | à verser |
| Christ et al., *On the Severi problem in arbitrary characteristic* | 2023 | M1, réf. 6, p. 18 · Donne la dimension du lieu des courbes planes intègres de degré et de genre fixés, en caractéristique deux. | à verser |
| Dell et al., *Exponential time complexity of the permanent and the Tutte polynomial* | 2014 | M1, réf. 7, p. 8 · Précédent du dispositif signé qui impose l’égalité entre choix d’arêtes. | à verser |
| Fantechi et al., *Euler number of the compactified Jacobian and multiplicity of rational curves* | 1999 | M1, réf. 8, p. 15–17 · L’argument de l’idéal d’évaluation relie le conducteur au défaut de normalisation. M1 le reprend en caractéristique arbitraire. | à verser |
| Gałązka, *Vector bundles give equations of cactus varieties* | 2017 | M1, réf. 9, p. 15 · Critère d’annulation par la multiplication de formes de degrés complémentaires. | à verser |
| Kleiman, *The transversality of a general translate* | 1974 | M1, réf. 11, p. 26 · Principe de transversalité pour obtenir des intersections simples. M1 donne l’argument d’incidence adapté aux polaires. | à verser |
| Piene, *Polar classes of singular varieties* | 1978 | M1, réf. 19, p. 26 · Nombre d’intersections polaires d’une hypersurface lisse, retrouvé en conservant les points simples. | à verser |
| Premet, *Nilpotent commuting varieties of reductive Lie algebras* | 2003 | M1, réf. 20, p. 21 · Borne de dimension ponctuelle en caractéristique arbitraire, retrouvée par un calcul de centralisateur. | à verser |
| Sheshadri, *A near-quadratic lower bound on the border determinantal complexity of ∑ᵢ xᵢⁿ via conormal specialization* | 2026 | M1, réf. 21, p. 26–31 · Équations des noyaux à gauche et à droite et réduction par complément de Schur dans le comptage des incidences. | à verser |
| Stacks Project, *The Stacks project* | 2026 | M1, réf. 22, p. 6, 16 et 22–23 · Constructibilité des images, normalisation et propriétés de dimension des fibres pour le passage entre caractéristiques. | à verser |
| Tyomkin, *On Zariski’s theorem in positive characteristic* | 2013 | M1, réf. 23, p. 4 · Borne de dimension des familles de courbes sur une surface torique, en amont du résultat appliqué p. 18. | à verser |
| Valiant, *Completeness classes in algebra* | 1979 | M1, réf. 24, p. 8 · Cadre des projections du permanent par des montages de couplages pondérés avec annulation. | à verser |
| Valiant, *The complexity of computing the permanent* | 1979 | M1, réf. 25, p. 8 · Fixe les choix extérieurs avant de sommer les prolongements intérieurs du montage. | à verser |
| Wampler, *Isotropic coordinates, circularity, and Bezout numbers: Planar kinematics from a new perspective* | 1996 | M1, réf. 27, p. 27 · Borne multihomogène pour les zéros isolés en présence de composantes excédentaires. Le cas bilinéaire est redémontré. | à verser |

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 26).** L'ancien titre, « Un déterminant de taille cubique pour représenter le permanent », pouvait suggérer qu'une taille cubique suffit. Le théorème établit l'inverse : une taille au moins cubique est nécessaire pour approcher le permanent, coefficient par coefficient, par des déterminants à entrées affines complexes (première question et ligne « Fournit »). Le titre devient « Approcher le permanent par un déterminant exige une taille au moins cubique ». Le nom du fichier, donc l'identifiant et les liens, ne change pas.

## Liaisons

- précise : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (borne la taille d’un déterminant qui approche le permanent, question posée dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-108/README.md`](../../../fiches/openai-math-108/README.md)
