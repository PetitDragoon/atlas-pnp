---
aliases:
  - "Famille 361 · Quand une géométrie admet plus de fonctions harmoniques que l’espace euclidien"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-361/README.md"
---

# Famille 361 · Quand une géométrie admet plus de fonctions harmoniques que l’espace euclidien

Statut — Appui limité à la moyenne sur les huit adresses du cycle 34  
Relevé — 2026-11-28  
Mots-clés — fonctions harmoniques, courbure de Ricci, croissance polynomiale, permutation, moyenne sur une orbite  
Concepts — borne, comptage, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Comment une métrique courbe peut-elle admettre plus de fonctions harmoniques à croissance limitée que la métrique plate de même dimension ?** Les directions harmoniques changent de rôle entre des régions successives. Une direction peut dépasser le taux autorisé dans une région et respecter la borne globale grâce à ce qui se passe dans les autres.

**Une courbure de Ricci non négative impose-t-elle la borne euclidienne sur le nombre de fonctions harmoniques de croissance polynomiale ?** Le premier manuscrit construit sur un espace euclidien de dimension paire au moins huit une métrique complète à courbure de Ricci non négative qui dépasse la dimension euclidienne pour un degré de croissance fixé.

**Pourquoi la strate de degré cinq du cycle 34 contribue-t-elle 480 au solde observé ?** Chacune des huit adresses a le même poids moyen. La somme des poids de la strate vaut 768 et cinq adresses contribuent sur huit, ce qui donne 5 × 768/8 = 480.

## En mots simples

On compte les fonctions indépendantes dont la croissance reste sous un seuil donné à grande distance. Un taux trop élevé dans une région pourrait sembler éliminer une fonction du compte. Pourtant, la même direction peut croître lentement dans d’autres régions. En lui faisant parcourir successivement des rangs différents et en contrôlant aussi les passages entre régions, on peut maintenir sa croissance sous le seuil global.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Suivre une direction harmonique à travers plusieurs régions ramène son taux de croissance à une moyenne. En dimension trois, M2 obtient ces échanges en faisant croiser les directions propres sur la sphère.
- **Sphère d’accueil** — analyse
- **Outil** — Permuter les directions harmoniques entre des régions successives. — ancrage : « Le mécanisme consiste à permuter exactement des directions harmoniques entre des régions successives. »
- **Hypothèse qui rend l’outil applicable** — La croissance peut être compensée entre les régions si son taux moyen reste strictement sous le seuil choisi. — ancrage : « Une direction peut y rencontrer un taux de croissance supérieur à $k$, tout en gardant une moyenne strictement inférieure à $k$. »
- **Forme d’obstacle levé** — Dépasser le nombre de fonctions indépendantes du modèle plat tout en conservant la condition de courbure. — ancrage : « Les deux manuscrits réfutent l’idée que leur dimension euclidienne soit un plafond pour toute métrique complète de courbure de Ricci positive ou nulle. »
- **Ce que l’outil ne donne pas** — Dans la construction tridimensionnelle, la métrique est choisie après le degré et le facteur limite est exclu.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## La question de comparaison

Combien de fonctions harmoniques linéairement indépendantes peut-on trouver si l’on borne leur croissance à grande distance ? Une fonction harmonique a un laplacien nul pour la métrique choisie. Pour compter dans la dimension réelle $h_k$, chaque fonction $u$ doit admettre une constante finie $C_u$ telle que $|u(x)|\le C_u(1+d_g(o,x))^k$ en **tout** point $x$, où $d_g(o,x)$ est la distance à un point de référence. Dans l’espace euclidien, ces fonctions sont les polynômes harmoniques de degré au plus $k$, pour $k$ entier. Les deux manuscrits réfutent l’idée que leur dimension euclidienne soit un plafond pour toute métrique complète de courbure de Ricci positive ou nulle. Le paramètre $k$ fixe un exposant de croissance. Aucune taille d’encodage algorithmique d’une métrique n’intervient. [M1 et M2, p. 1, définition et équation (1.1)]

**M1. Un témoin en dimension paire.** Il existe un entier pair $n\ge8$, un entier $k\ge2$ et une métrique lisse complète $g$ sur $\mathbb R^n$ avec $\mathrm{Ric}_g\ge0$ et $h_k(\mathbb R^n,g)>h_k(\mathbb R^n,g_E)$. Cette métrique est euclidienne près de l’origine et le rapport entre le volume de ses grandes boules et celui des boules euclidiennes de même rayon converge vers un nombre strictement compris entre 0 et 1. L’annexe permet de choisir $n=16$ et $k=50\,000$. Le mécanisme consiste à permuter exactement des directions harmoniques entre des régions successives. Une direction peut y rencontrer un taux de croissance supérieur à $k$, tout en gardant une moyenne strictement inférieure à $k$. La preuve contrôle aussi la croissance entre les rayons où la permutation est réalisée. [M1, p. 1, théorème 1.1, p. 28, proposition 6.5, p. 30–31, §7.1, p. 32–33, annexe A](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf)

**M2. Un excès d’un facteur fixé en dimension trois.** Fixons $4/9<v<1$ et $1<c<9v/4$. Il existe un seuil $k_0(v,c)$ tel que pour **chaque** entier $k\ge k_0(v,c)$, on peut choisir une métrique lisse complète $g_k$ sur $\mathbb R^3$, euclidienne près de l’origine, de Ricci positive ou nulle et de rapport volumique asymptotique $v$, avec $h_k(\mathbb R^3,g_k)\ge c(k+1)^2$. Le compte euclidien vaut exactement $(k+1)^2$. La métrique peut changer avec $k$ et l’égalité $c=9v/4$ reste hors de l’énoncé. Cette seconde preuve fait croiser des directions propres de la sphère, de manière qu’une direction visite chaque rang d’une bande. Elle contrôle ensuite les composantes dans les modes plus élevés et prolonge les fonctions harmoniques jusqu’au centre. La figure 1 illustre comment trois échanges adjacents transforment l’ordre $A,B,C,D$ en $B,C,D,A$. [M2, p. 1–2, théorème 1.1, p. 15–17, proposition 3.1 et figure 1, p. 36–37, §7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf)

## Ce qui se transporte au cycle 34

**Fait du laboratoire.** Pour une fonction booléenne de coût minimal $M$, le cycle fixe trois entrées. Parmi leurs huit adresses, il compte combien de basculements portent le coût à $M+1$. Ce nombre est le degré $j$ de la fonction. Le solde étudié observe d’abord la seule adresse $111$ et donne à chaque passage un signe déterminé par la parité d’une face. Les populations retenues sont stables par translation des entrées. [Démonstration de CYC-0034, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0034.md)

**Inférence de transfert.** L’étape commune est de remplacer une observation sur une étiquette par sa moyenne lorsque des permutations parcourent toutes les positions avec la même multiplicité. Dans M2, chaque direction de la bande passe par chaque rang à la même phase sur une période complète des étiquettes. Dans le cube booléen, pour toute adresse $a$, une seule des huit translations $b$ vérifie $111\mathbin{\oplus} b=a$. En moyennant ainsi sur les huit translations, l’indicatrice « bascule à l’adresse observée » devient $j/8$. Pour l’appliquer au solde, il faut encore que les translations préservent le coût minimal, la population et le signe de parité de la face. Le cycle établit ces propriétés et moyenne séparément sur les origines extérieures des faces. Il obtient alors, pour le degré $j$, une contribution $(j/8)\sum_F w(F)$, où $w(F)$ est la moyenne des signes des faces de $F$ et la somme parcourt la strate étudiée.

**Test.** À quatre entrées, pour $M=4$, la strate de degré 5 a une somme des poids égale à 768. La moyenne donne $5\times768/8=480$ pour son solde. La somme des neuf contributions calculées de cette façon redonne $1\,312$. Cette identité rejoint une étape déjà démontrée. La géométrie des manuscrits ne borne pas la somme des signes des classes qui résistent au cycle. [Rapport de CYC-0034, tableau des neuf degrés](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

## Contrôles et verdict

Lecture ciblée des textes paginés, notamment M1 p. 1–4 et 31–33 et M2 p. 1–5, 15–17 et 36–37. Contrôle sur images des deux théorèmes en p. 1, du compte entier de M1 en p. 33 et de la permutation de M2 en p. 16. Pour M1, le recalcul de la dimension euclidienne par les deux coefficients binomiaux de (1.1), puis sa soustraction à l’effectif sélectionné imprimé, redonne le surplus exact $5895695327978147822684719048311498859195231499531297860$. Ce contrôle utilise l’effectif du manuscrit et ne reproduit ni sa sélection complète ni la construction géométrique. La contre-lecture a vérifié l’ordre des quantificateurs, la croissance en tout point et la stabilité requise côté booléen.

L’index officiel associe à M1 la déclaration Lean $\,\texttt{OAI.HarmonicCounterexample.main}$. Aucune entrée correspondante à M2 n’y a été repérée. La vérification a porté sur l’index, sans compilation locale ni examen d’un journal de compilation tiers. Cette fiche relève d’une lecture unique. [Index de formalisation, révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** La moyenne sur une orbite explique le facteur $1/8$ du cycle 34. Le contrôle des signes nécessaire pour avancer vers sa borne de complexité reste ouvert.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · [M2, bibliographie p. 38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=38).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J.-P. Bourguignon et H. Karcher, *Curvature operators: pinching estimates and geometric examples* | 1978 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 4. Les formules de courbure des sphères déformées sont reprises dans les paramètres de la construction. | à verser |
| T. H. Colding et A. Naber, *Characterization of tangent cones of noncollapsed limits with lower Ricci bounds and applications* | 2013 | [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 17, et M2, p. 3. Faire varier lentement la métrique des sections en gardant la forme de volume fournit le modèle géométrique. | à verser |
| J. Figueroa-O’Farrill et M. Ungureanu, *Homogeneous M2 duals* | 2016 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 15. L’argument sur une sous-algèbre d’un produit permet d’isoler les facteurs du contrôle simultané. | à verser |
| E. A. Lauret, R. J. Miatello et J. P. Rossetti, *Spectra of lens spaces from 1-norm spectra of congruence lattices* | 2016 | [M1, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 12. La formule de multiplicité dénombre les directions d’un poids donné. | à verser |
| C.-I. C. Lee, *On Laplace continued fraction for the normal integral* | 1992 | [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 7. La borne de queue de la loi normale contrôle la contribution des poids extrêmes. | à verser |
| S. Tanno, *The first eigenvalue of the Laplacian on spheres* | 1979 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-integer-degree-harmonic-dimension-comparison-September-25-2026/paper.pdf#page=34) · M1, p. 4 et 6. La décomposition par poids de la fibration fournit les sous-espaces harmoniques dont on permute les directions. | à verser |
| N. Aronszajn, A. Krzywicki et J. Szarski, *A unique continuation theorem for exterior differential forms on Riemannian manifolds* | 1962 | [M2, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=38) · M2, p. 7. Le prolongement unique empêche une combinaison non nulle de deux fonctions propres de s’annuler sur un ouvert. | à verser |
| Y. Colin de Verdière, *Sur une hypothèse de transversalité d’Arnold* | 1988 | [M2, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=38) · M2, p. 6. La transversalité spectrale fournit le cadre des perturbations qui séparent deux directions propres. | à verser |
| D. Gilbarg et N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order* | 2001 | [M2, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=38) · M2, p. 24–28 et 36–37. Les estimations elliptiques contrôlent les solutions sur les cylindres et convertissent la borne intégrale en borne ponctuelle. | à verser |
| J. Greilhuber et W. Kepplinger, *On Arnold’s transversality conjecture for the Laplace–Beltrami operator* | 2026 | [M2, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=38) · M2, p. 6 et 12. La structure des produits d’harmoniques sphériques donne les perturbations prescrites sur un bloc propre. | à verser |
| T. Kato, *Perturbation Theory for Linear Operators* | 1995 | [M2, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=39) · M2, p. 7. Les projections spectrales ramènent la perturbation d’un groupe de valeurs propres à une matrice finie. | à verser |
| J. Moser, *On the volume elements on a manifold* | 1965 | [M2, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=39) · M2, p. 5. Le transport des formes de volume place les opérateurs angulaires dans un même espace de fonctions. | à verser |
| K. Uhlenbeck, *Generic properties of eigenfunctions* | 1976 | [M2, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Dimensional-Counterexample-to-Integer-Degree-Harmonic-Dimension-Comparison-September-26-2026/paper.pdf#page=39) · M2, p. 7. L’argument de position générale sert à éviter les coïncidences spectrales non voulues. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-361/README.md`](../../../fiches/openai-math-361/README.md)
