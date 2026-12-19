---
aliases:
  - "Famille 262 · Combien d’états un puits peut-il lier, et quand atteint-il la borne ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-262/README.md"
---

# Famille 262 · Combien d’états un puits peut-il lier, et quand atteint-il la borne ?

Statut — Prépublications lues. Appui de vérification au décompte du cycle 18 sur les modèles explicites.  
Relevé — 2026-11-28  
Mots-clés — Lieb–Thirring, opérateur de Schrödinger, soliton, cas d’égalité, inégalité de Young, lampes équilibrées  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Un puits qui mélange plusieurs composantes peut-il atteindre la borne optimale si ses directions de mélange changent le long de la droite ?** Dans l’intervalle ouvert d’exposants étudié, l’égalité impose une seule base valable sur toute la droite. Dans cette base, chaque canal est nul ou contient un puits scalaire qui retient un seul état.

**Qu’est-ce qui caractérise l’égalité pour un potentiel matriciel dans le régime 1/2 < γ < 3/2 ?** Dans une base unitaire indépendante de la position, le potentiel est une somme directe de solitons scalaires à un état lié et de canaux nuls, sous l’hypothèse d’intégrabilité du théorème.

**Que contrôle l’égalité de matrices sur la table du cycle 18 ?** Appliquée aux modèles explicitement énumérés, elle détecte l’absence de double allumage des deux lampes : le déficit vaut trois fois le nombre de doubles allumages et s’annule exactement quand les lampes sont opposées. L’accès aux seules clauses ne fournit pas cette table.

## En mots simples

Un puits peut retenir plusieurs états et mélanger leurs composantes de façon différente suivant la position. La borne sur leurs énergies reste la même que pour une seule composante. Pour comprendre quand elle est atteinte, on garde les quantités positives que l’on aurait pu oublier en démontrant la borne. Si elles sont toutes nulles, les directions des composantes restent fixes sur toute la droite et chaque canal actif retient un seul état.

## Ce qui a débloqué

- **Familles** — spectral, variations
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — analyse
- **Outil** — Garder les termes positifs du déficit dans la borne d’action. — ancrage : « La preuve conserve des termes d’erreur positifs dans la borne d’action. »
- **Hypothèse qui rend l’outil applicable** — Utiliser l’égalité dans la borne pour annuler chacun de ces termes. — ancrage : « À l’égalité, leur annulation permet de montrer que les sous-espaces des canaux sont fixes. »
- **Forme d’obstacle levé** — Caractériser les directions de mélange en tout point à partir d’une égalité globale. — ancrage : « L’égalité exige en revanche des canaux qui restent fixes sur toute la droite. »
- **Ce que l’outil ne donne pas** — La description par un seul état lié dans chaque canal actif s’arrête à l’extrémité supérieure de l’intervalle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat des trois manuscrits

Sur une droite, un puits de potentiel peut emprisonner plusieurs états, chacun d’énergie négative. À coût donné du puits, jusqu’où peut monter la somme des puissances des énergies de liaison ? Pour les exposants étudiés, un puits qui emprisonne un seul état atteint déjà la meilleure valeur. Si l’onde possède plusieurs composantes internes, la borne vaut encore, même lorsque le potentiel mélange ces composantes différemment d’un point à l’autre. L’égalité exige en revanche des canaux qui restent fixes sur toute la droite.

**M3, le cas scalaire.** Pour tout \(1/2<\gamma<3/2\), posons \(p=\gamma+1/2\) et \(r=(\gamma-1/2)^{-1}\). Pour toute fonction mesurable \(W\geq0\) dans \(L^p(\mathbb R)\), on considère les valeurs propres négatives \(\lambda_j\) de \(H=-d^2/dx^2-W\), prises avec leurs multiplicités. Alors

\[
\sum_{\lambda_j<0}|\lambda_j|^\gamma
\ \leq\ C_\gamma\int_{\mathbb R} W(x)^p\,dx,\qquad
C_\gamma=\left(\frac{\gamma-1/2}{\gamma+1/2}\right)^{\gamma-1/2}
          \frac{\Gamma(\gamma+1)}{\sqrt{\pi}\,\Gamma(\gamma+3/2)}.
\]

Cette constante est optimale même quand la somme porte sur tous les états. Le profil \(W(x)=(r+1)\operatorname{sech}^2(rx)\), où \(\operatorname{sech}=1/\cosh\), l’atteint. La liste des valeurs propres négatives peut être infinie pour un potentiel général. M3 donne un profil d’égalité explicite. [M3, p. 2, théorème 1.1 et équation (1.1)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-One-Dimensional-Lieb-Thirring-Constants-September-23-2026/paper.pdf)

**M2, les potentiels matriciels.** Pour toute taille finie \(m\geq1\) et tout \(W(x)\) hermitien positif semi-défini, mesurable, tel que \(\int_{\mathbb R}\operatorname{tr}(W(x)^p)\,dx<\infty\), la même borne vaut avec cette intégrale au membre droit. La trace est la somme ordinaire sur les \(m\) composantes. La constante optimale reste \(C_\gamma\) pour chaque \(m\), même quand \(W(x)\) et \(W(y)\) ne commutent pas. La preuve étend une comparaison de rang un à des densités matricielles de rang quelconque. Placer le puits scalaire de M3 sur une seule diagonale et laisser les autres canaux à zéro suffit à atteindre la constante. L’entrée des trois théorèmes est une fonction sur la droite. La taille \(m\) désigne la dimension interne et ne borne pas la longueur d’un encodage de cette fonction. [M2, p. 2, théorème 1.1, et p. 3, §1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-one-dimensional-Lieb-Thirring-inequalities-for-matrix-potentials-October-5-2026/sharp-matrix-lieb-thirring.pdf)

**M1, tous les cas d’égalité.** Sous les hypothèses de M2, l’égalité a lieu si et seulement s’il existe une matrice unitaire \(U\) indépendante de \(x\), un entier \(0\leq k\leq m\), des échelles \(a_j>0\) et des centres \(x_j\in\mathbb R\) tels que, presque partout,

\[
W(x)=U\operatorname{diag}(w_1(x),\ldots,w_k(x),0,\ldots,0)U^*,\qquad
w_j(x)=(r+1)a_j^2\operatorname{sech}^2\!\big(ra_j(x-x_j)\big).
\]

Chaque canal non nul porte exactement un état lié d’énergie \(-a_j^2\). Les centres et les échelles peuvent coïncider ou différer. La preuve conserve des termes d’erreur positifs dans la borne d’action. À l’égalité, leur annulation permet de montrer que les sous-espaces des canaux sont fixes. Le cas \(k=0\) donne le potentiel nul. Le classement exige \(\gamma<3/2\) strictement. À l’extrémité \(3/2\), un même canal scalaire peut admettre plusieurs états liés à l’égalité. [M1, p. 2, théorème 1.1, et p. 3, §§1.1–1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equality-cases-in-the-sharp-one-dimensional-matrix-Lieb-Thirring-inequality-October-5-2026/sharp-one-dimensional-lieb-thirring-inequalities-matrix-potentials.pdf)

## Le déficit de Young sur les modèles du cycle 18

**Fait du laboratoire.** Parmi \(2N\) modèles complets équipondérés, les lampes \(U,V\) sont chacune allumées dans \(N\) modèles. Si \(k\) modèles donnent \(11\), les quatre effectifs \(00,01,10,11\) valent \(k,N-k,N-k,k\). Ainsi \(k=0\) exactement lorsque les lampes sont opposées sur tous les modèles. Le cycle construit en temps polynomial un montage pour lequel \(k\) est le nombre de solutions d’une 3-CNF source. [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Preuve et bijection](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Fait du manuscrit.** Pour deux matrices positives semi-définies \(A,Z\) de même taille, M1, p. 4–5, équations (1.5)–(1.6) et lemme 2.2, donne à \(\gamma=1\) le déficit

\[
Y(A,Z)=\frac{2}{3\sqrt3}\operatorname{tr}(A^{3/2})
       -\operatorname{tr}(AZ)+\operatorname{tr}(Z^3)\geq0.
\]

Il s’annule exactement lorsque \(A=3Z^2\). Ce lemme de la preuve porte sur deux matrices finies et s’applique sans construire de potentiel.

**Transfert calculé.** Sur la base indexée par les modèles complets, choisissons les projecteurs diagonaux \(P=\mathbf1_{U=1}\) et \(Q=\mathbf1_{V=0}\). Leurs traces valent \(N\), et \(\operatorname{tr}(PQ)=N-k\) compte la case \(10\). Avec \(A=3P\), \(Z=Q\) et \(P^2=P,\ Q^2=Q\), le déficit devient

\[
Y(3P,Q)=2N-3(N-k)+N=3k.
\]

Le critère d’égalité du lemme donne \(P=Q\), soit exactement l’opposition des lampes. Sur les deux montages à trois variables sources du cycle, le calcul redonne les histogrammes \((1,7,7,1)\) et \((0,8,8,0)\), donc des déficits respectifs de \(3\) et \(0\). Pour une 3-CNF à \(n\) variables sources, ces projecteurs ont \(2^{n+1}\) positions diagonales dans la construction du cycle. Formuler la trace mixte à partir des seules clauses laisse entier le travail de comptage. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle 18]]

**Verdict.** Le lemme 2.2 de M1 vérifie par une égalité de matrices le critère, déjà démontré sur une table de modèles, qui distingue l’absence de double allumage (lampes toujours opposées) de sa présence. Calculer ce critère en temps polynomial sur les clauses demeure ouvert.

## Contrôles et portée

Lecture ciblée des trois textes paginés de la révision 3344da59991ed94f9ba711217b29c1d760badfa6. Les trois théorèmes 1.1 et le lemme 2.2 de M1 ont été relus sur les images des pages PDF. La contre-lecture a porté sur les deux bornes ouvertes de l’exposant, la trace non normalisée, la base constante et le choix de la lampe éteinte pour \(Q\). Un calcul entier a vérifié \(Y=3k\) sur toutes les paires ordonnées d’ensembles équilibrés dans des univers de 2, 4, 6 et 8 éléments, soit \(4+36+400+4\,900=5\,340\) paires, puis sur les deux montages ci-dessus.

L’index officiel fourni répertorie la déclaration Lean OAI.SharpLiebThirring.sharp_lieb_thirring et le manuscrit scalaire M3. Sa mention seule ne certifie ni la compilation de cette déclaration ni la formalisation des résultats matriciels de M1 et M2. Cette lecture individuelle ne comprend ni compilation locale ni audit indépendant des démonstrations.

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 40).** La deuxième réponse et le verdict parlaient du « critère de coïncidence des deux lampes ». Au cycle 18, la coïncidence désigne le double allumage (k modèles en 11). Le critère d'égalité du lemme 2.2, P = Q avec P = 1_{U=1} et Q = 1_{V=0}, détecte au contraire l'opposition des lampes : le déficit vaut 3k et s'annule exactement quand k = 0 (voir « Transfert calculé »). Les deux phrases disent maintenant que l'égalité de matrices détecte l'absence de double allumage. Le calcul est inchangé.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equality-cases-in-the-sharp-one-dimensional-matrix-Lieb-Thirring-inequality-October-5-2026/sharp-one-dimensional-lieb-thirring-inequalities-matrix-potentials.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-one-dimensional-Lieb-Thirring-inequalities-for-matrix-potentials-October-5-2026/sharp-matrix-lieb-thirring.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-One-Dimensional-Lieb-Thirring-Constants-September-23-2026/paper.pdf). Les numéros entre crochets renvoient aux références de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Rafael Benguria et Michael Loss, *A simple proof of a theorem of Laptev and Weidl* | 2000 | La factorisation de l’opérateur détermine le spectre négatif complet du puits qui atteint la borne. (M1 [2], M2 [2]) | à verser |
| Rupert L. Frank, David Gontier et Mathieu Lewin, *Optimizers for the finite-rank Lieb–Thirring inequality* | 2025 | Les optimiseurs multisolitons à l’exposant extrême expliquent la restriction stricte du classement de M1. (M1 [3]) | à verser |
| Joseph B. Keller, *Lower bounds and isoperimetric inequalities for eigenvalues of the Schrödinger equation* | 1961 | Le problème variationnel à un état fournit le profil scalaire servant à atteindre la constante. (M1 [6], M2 [6], M3 [12]) | à verser |
| Elliott H. Lieb et Walter E. Thirring, *Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities* | 1976 | La forme explicite de l’optimiseur à un état fixe le puits de référence. (M1 [9], M2 [9], M3 [16]) | à verser |
| John W. Milnor, *Topology from the Differentiable Viewpoint* | 1965 | La parité du degré se conserve dans l’argument de continuation des paramètres. (M1 [10], M2 [10], M3 [17]) | à verser |
| OpenAI, *Sharp one-dimensional Lieb–Thirring inequalities for matrix potentials* | 2026 | M1 reprend les constructions de champ et de chemin matriciels de M2 et garde leurs termes de déficit. (M1 [11] · M1, p. 22) | [[3 - Veille OpenAI Math/openai-math-262\|Fiche de famille]] |
| Arthur Sard, *The measure of the critical values of differentiable maps* | 1942 | La régularité des valeurs du paramètre permet la perturbation transverse préservant la symétrie. (M1 [13], M2 [13] · M1, p. 27) | à verser |
| OpenAI, *Sharp one-dimensional Lieb–Thirring constants* | 2026 | M2 adapte le passage spectral du compagnon scalaire aux familles finies de fonctions propres. (M2 [11] · M2, p. 19) | [[3 - Veille OpenAI Math/openai-math-262\|Fiche de famille]] |
| Ju. L. Daleckii et S. G. Krein, *Integration and differentiation of functions of Hermitian operators and applications to the theory of perturbations* | 1965 | Les différences divisées donnent la dérivée d’une fonction de matrice hermitienne. (M3 [4]) | à verser |
| Fumio Hiai, *Matrix analysis: Matrix monotone functions, matrix means, and majorization* | 2010 | La formule matricielle de dérivation justifie le calcul tangent par différences divisées. (M3 [9]) | à verser |
| Dénes Petz, *A survey of certain trace inequalities* | 1994 | La monotonie de trace contrôle le signe du terme matriciel dans l’action. (M3 [18] · M3, p. 11) | à verser |
| Gerald Teschl, *Mathematical Methods in Quantum Mechanics: With Applications to Schrödinger Operators* | 2009 | Le principe du minimum et du maximum sur le domaine de forme compare les valeurs propres des problèmes tronqué et entier. (M3 [20]) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-262/README.md`](../../../fiches/openai-math-262/README.md)
