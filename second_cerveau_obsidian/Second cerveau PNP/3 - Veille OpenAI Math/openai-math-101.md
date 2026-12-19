---
aliases:
  - "Famille 101 · Pourquoi le simplexe maximise la constante isotrope"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-101/README.md"
---

# Famille 101 · Pourquoi le simplexe maximise la constante isotrope

Statut — Prépublication. Appui ponctuel à l’argument de rang de CYC-0007.

Relevé — 2026-11-28

Mots-clés — simplexe, constante isotrope, entropie différentielle, indépendance affine, Gap-MCSP

Concepts — affine, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**À volume fixé, quelle forme donne la plus grande dispersion d’un point uniforme lorsque toutes les directions sont prises en compte ?** Pour un corps convexe compact d’intérieur non vide, le déterminant de la covariance est maximal exactement pour les simplexes. La convexité du corps rend log-concave la densité exponentielle sur le cône construit dans une dimension de plus, ce qui permet de lui appliquer la borne d’entropie. Le cas d’égalité permet de retrouver la forme du corps.

**Pourquoi les tables sommets du simplexe booléen sont-elles affinement indépendantes ?** On ajoute une dernière coordonnée un aux colonnes zéro et unitaires, puis on soustrait la colonne de l’origine aux autres. Le déterminant entier vaut ±1 et reste inversible modulo deux.

**Combien de sommes d’une sous-famille de r colonnes augmentées ont dernière coordonnée un ?** Les 2 puissance r sommes sont distinctes, et la moitié utilise un nombre impair de colonnes. Il y en a donc 2 puissance (r−1) pour r positif.

## En mots simples

On tire un point au hasard dans un solide convexe et on mesure sa dispersion dans toutes les directions à la fois. On voudrait savoir quelle forme la rend la plus grande pour un même volume. La preuve construit au-dessus du solide un cône dont les tranches sont des copies agrandies du solide. Une inégalité sur la répartition des points dans le cône borne la dispersion cherchée. Le cas où cette borne est atteinte détermine aussi la forme de la tranche.

## Ce qui a débloqué

- **Familles** — transformation
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — information
- **Outil** — Appliquer la borne d’entropie à la loi exponentielle sur le cône au-dessus du corps. — ancrage : « Pour un corps $K$, la preuve applique cette inégalité en dimension $n+1$ à la densité proportionnelle à $e^{-t}$ sur le cône des points $(tx,t)$, pour $x\in K$ et $t\geq0$. »
- **Hypothèse qui rend l’outil applicable** — La densité portée par le cône est log-concave. — ancrage : « La convexité du corps rend log-concave la densité exponentielle sur le cône construit dans une dimension de plus, ce qui permet de lui appliquer la borne d’entropie. »
- **Forme d’obstacle levé** — Passer d’une comparaison de dispersions à la caractérisation de toutes les formes qui atteignent le maximum. — ancrage : « L’égalité caractérise tous les simplexes, quelle que soit leur forme. »
- **Ce que l’outil ne donne pas** — Le théorème géométrique ne donne pas de coût pour un corps fourni par une description finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi de M1, notamment les § 2–5 pour la borne d’entropie et le § 7 pour le passage des lois aux corps convexes.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yann Brenier, *Polar factorization and monotone rearrangement of vector-valued functions* | 1991 | M1, p. 5. Le transport quadratique fournit un gradient de potentiel convexe envoyant la gaussienne sur la loi étudiée. [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| Robert J. McCann, *Existence and uniqueness of monotone measure-preserving maps* | 1995 | M1, p. 5. L’existence et l’unicité presque partout du transport monotone identifient la carte utilisée. [M1, réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Luis A. Caffarelli, *The regularity of mappings with a convex potential* | 1992 | M1, p. 5. La théorie de régularité intérieure est l’ingrédient étendu aux supports non bornés par la référence suivante. [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| Dario Cordero-Erausquin et Alessio Figalli, *Regularity of monotone transport maps between unbounded domains* | 2019 | M1, p. 5. La régularité sur tout l’espace autorise la différentiation de la carte en dimension au moins deux. [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| Luis A. Caffarelli, *Monotonicity properties of optimal transportation and the FKG and related inequalities* | 2000 | M1, p. 5 et 7. La contraction, appliquée aussi au transport inverse, encadre la matrice jacobienne. [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| Sinho Chewi et Aram-Alexandre Pooladian, *An entropic generalization of Caffarelli’s contraction theorem via covariance inequalities* | 2023 | M1, p. 5. Le théorème 1 donne également la forme quantitative de la borne de contraction employée. [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| J. L. Daleckii et S. G. Krein, *Integration and differentiation of functions of Hermitian operators and applications to the theory of perturbations* | 1965 | M1, p. 5 et 13. Les différences divisées donnent la dérivée d’une fonction de matrice, y compris ses termes hors diagonale. [M1, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=41) | à verser |
| Vanni Noferini, *A formula for the Fréchet derivative of a generalized matrix function* | 2017 | M1, p. 13. Le § 2.4 est la formulation citée pour appliquer cette dérivée aux accroissements aux extrémités. [M1, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Ivan Nourdin et Giovanni Peccati, *Stein’s method on Wiener chaos* | 2009 | M1, p. 12. La décomposition en chaos gaussiens fixe les conventions spectrales du calcul de covariance. [M1, réf. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Mitia Duerinckx et Felix Otto, *Higher-order pathwise theory of fluctuations in stochastic homogenization* | 2020 | M1, p. 12. La représentation de la covariance sert à compléter le carré dans l’estimation. Le texte en donne une preuve par chaos. [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Jean-Jacques Moreau, *Proximité et dualité dans un espace hilbertien* | 1965 | M1, p. 26. L’enveloppe régularise le potentiel d’une densité log-concave avant le passage à la limite. [M1, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Matthieu Fradelizi et Mathieu Meyer, *Some functional inverse Santaló inequalities* | 2008 | M1, p. 31. La densité exponentielle sur le cône transforme le corps en loi de probabilité dans la dimension supérieure. [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Matthieu Fradelizi et Francisco Marín Sola, *Entropy, slicing problem and functional Mahler’s conjecture* | 2026 | M1, p. 31. Le lemme et la proposition 5.2 relient l’entropie de la loi sur le cône à la constante du corps. [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |
| Bo’az Klartag, *Isotropic constants and Mahler volumes* | 2018 | M1, p. 31. Le lemme 2.5 donne les moments de la loi sur le cône. Le corollaire 1.2 sert aussi à la conséquence sur le volume polaire, p. 2. [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf#page=42) | à verser |

## Ce que démontre le manuscrit

Si l’on tire un point au hasard dans un corps convexe, sa covariance mesure la dispersion dans ses différentes directions. À volume fixé, quel corps rend le déterminant de cette covariance aussi grand que possible ? Dans le plan, tous les triangles atteignent le maximum. En toute dimension, le manuscrit identifie exactement les simplexes comme maximisateurs. Un simplexe de dimension $n$ est l’enveloppe convexe de $n+1$ points affinement indépendants.

Pour tout entier $n\geq1$ et tout convexe compact $K\subset\mathbb R^n$ d’intérieur non vide, soient $|K|$ son volume et $\Sigma_K$ la covariance de la loi uniforme sur $K$. Le théorème donne

$$
L_K=\left(\frac{\det\Sigma_K}{|K|^2}\right)^{1/(2n)}
\leq \frac{(n!)^{1/n}}{(n+1)^{(n+1)/(2n)}\sqrt{n+2}}.
$$

L’égalité caractérise tous les simplexes, quelle que soit leur forme. En dimension un, un intervalle de longueur $\ell>0$ a pour variance $\ell^2/12$. Les deux membres valent bien $1/\sqrt{12}$. [M1, p. 1, théorème 1.1 et p. 32, fin du § 7]

M1, seul manuscrit de la famille, obtient cette constante par une borne d’entropie. Pour tout entier $m\geq1$ et toute densité de probabilité log-concave $f$ sur $\mathbb R^m$, son entropie différentielle $h(f)=-\int f\log f$ satisfait $h(f)\geq m+\tfrac12\log\det\operatorname{Cov}(f)$, en logarithmes naturels. L’égalité a lieu exactement pour les densités, à égalité presque partout, des images affines inversibles de $m$ exponentielles indépendantes de moyenne un. Pour un corps $K$, la preuve applique cette inégalité en dimension $n+1$ à la densité proportionnelle à $e^{-t}$ sur le cône des points $(tx,t)$, pour $x\in K$ et $t\geq0$. La section à hauteur un redonne $K$. Ici $n$ est une dimension géométrique. Le théorème ne suppose aucun codage fini de $K$ et ne chiffre aucun coût de calcul. [M1, p. 2, théorème 1.2 et p. 31, éq. (7.1)–(7.6)] [Prépublication d’OpenAI, 5 octobre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-entropy-bound-and-the-simplex-inequality-for-isotropic-constants-October-5-2026/isotropic-simplex.pdf)

## Le rang des tables du cycle 7

**Fait du laboratoire.** Sur $n$ variables booléennes, la table d’une fonction a $N=2^n$ bits. Le cycle choisit les $N+1$ tables $S=\{0,e_1,\ldots,e_N\}$, où $e_i$ vaut 1 à la seule adresse $i$. Il utilise le fait que $r\geq1$ de ces tables engendrent un espace affine de dimension $r-1$ sur $\mathbb F_2$. Si une cellule de dimension $d$ doit accueillir leurs tables, elle en contient donc au plus $d+1$ parmi les sommets de $S$. Ce décompte intervient dans la minoration du nombre de blocs admissibles du séparateur. [Énoncé de CYC-0007](../../../laboratoire/01_PROBLEM/cycle-0007/spec.md) · [Démonstration, section « Simplexe et gain aux paramètres de magnification »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0007.md)

**Inférence de transfert.** À la fin de sa preuve, M1 ajoute une coordonnée 1 à chaque sommet $v_i$ et soustrait la première colonne $(v_0,1)$ aux suivantes pour calculer un déterminant. On peut reprendre exactement cette opération sur les tables du cycle. Les colonnes $(0,1),(e_1,1),\ldots,(e_N,1)$ deviennent $(0,1),(e_1,0),\ldots,(e_N,0)$. Leur déterminant entier vaut $\pm1$ et reste inversible modulo deux. Ainsi toute sous-famille de $r$ colonnes est libre. Ses combinaisons linéaires de dernière coordonnée 1 sont exactement les combinaisons affines des $r$ tables, au nombre de $2^{r-1}$. Cela fournit un certificat de rang pour l’étape déjà démontrée du cycle. La parité du déterminant justifie ici le changement de corps. La borne sur $L_K$ porte sur le volume de Lebesgue et ne compte pas les tables de petit circuit. [M1, p. 32, éq. (7.8) et paragraphe réciproque] · [Bilan et portée de CYC-0007](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007.md)

**Contrôles effectués.** À $n=3$, j’ai formé les neuf colonnes binaires augmentées, puis engendré par XOR toutes les sommes de chaque sous-famille non vide. Les 511 sous-familles ont chacune donné $2^r$ sommes distinctes, dont $2^{r-1}$ à dernière coordonnée 1. Ce test porte sur les rangs. Les pages PDF 1, 2, 31 et 32 ont été relues en image à 200 dpi et comparées au texte paginé pour les constantes, les cas d’égalité et le déterminant. La lecture ciblée de la preuve et la contre-lecture des hypothèses ont été faites par le même lecteur. Les certificats numériques de l’annexe A n’ont pas été rejoués. L’index de formalisation fourni ne recense aucune déclaration pour M1. Aucune compilation Lean ni expertise indépendante n’a été effectuée dans cette lecture.

**Verdict.** La preuve donne une autre façon de vérifier combien de tables du simplexe une cellule du cycle 7 peut contenir. Cet appui algébrique local laisse ouverte la borne superlinéaire de taille de circuit recherchée par les agents.

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-101/README.md`](../../../fiches/openai-math-101/README.md)
