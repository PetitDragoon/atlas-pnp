---
aliases:
  - "Famille 159 · Des progressions arithmétiques aux coefficients d’un cube booléen"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-159/README.md"
---

# Famille 159 · Des progressions arithmétiques aux coefficients d’un cube booléen

Statut — Appui local à la lecture d’un coefficient cubique dans CYC-0011
Relevé — 2026-11-28
Mots-clés — conjecture d’Erdős, théorème de Szemerédi, somme des inverses, cube booléen, masque quadratique
Concepts — borne, asymptotique, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Quelle proportion d’un intervalle d’entiers peut-on occuper sans former une suite de longueur fixée à écarts égaux ?** Pour chaque longueur fixée à partir de trois, le manuscrit borne cette proportion par une quantité qui décroît assez vite pour que ses valeurs sur les tranches dyadiques soient sommables. Un ensemble d’entiers positifs dont la somme des inverses diverge doit donc contenir une progression de chaque longueur finie.

**Pourquoi le XOR des huit évaluations d’un cube de dimension trois isole-t-il le coefficient cubique ?** Un monôme de degré s est présent sur 2^(3−s) sommets. Les degrés zéro à deux s’annulent en caractéristique deux et le monôme des trois variables contribue une fois.

**Quelle étape du raisonnement sur un cube entier se transpose aux fonctions booléennes multilinéaires ?** Évaluer le monôme indexé par S au vecteur indicateur de T donne un exactement si S est inclus dans T. Cette incidence permet de retrouver les coefficients sur le cube booléen.

## En mots simples

On marque des entiers dans un intervalle sans vouloir en marquer une suite de longueur donnée à écarts égaux. Si cette suite manque, on trouve une région plus petite où la proportion de points marqués augmente. Il faut garder assez de place à chaque étape pour pouvoir recommencer. La preuve borne la perte totale de longueur jusqu’au moment où la proportion devrait dépasser la totalité de la région.

## Ce qui a débloqué

- **Familles** — décomposition, contradiction
- **Sphère de départ** — théorie des nombres
- **Transformation** — L’absence d’une progression conduit à augmenter la proportion de points occupés sur une région plus petite, dont on contrôle la longueur.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Augmenter la densité sur des régions définies par des contraintes polynomiales. — ancrage : « La preuve augmente la densité d’un facteur fixe sur des régions décrites par des contraintes polynomiales successives. »
- **Hypothèse qui rend l’outil applicable** — Fixer la longueur recherchée avant de choisir les constantes de la borne. — ancrage : « Pour chaque longueur fixée à partir de trois, le manuscrit borne cette proportion par une quantité qui décroît assez vite pour que ses valeurs sur les tranches dyadiques soient sommables. »
- **Forme d’obstacle levé** — Éviter que les régions deviennent trop courtes avant que la densité atteigne une valeur impossible. — ancrage : « Elle borne la perte cumulée de longueur afin que les étapes puissent se poursuivre jusqu’à une densité impossible »
- **Ce que l’outil ne donne pas** — Le calcul sur les sommets d’un cube permet la lecture d’un coefficient. Sa fréquence dans une population de circuits demande un autre argument.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** La preuve d’un lemme auxiliaire donne une justification courte du test à trois XOR qui lit un coefficient cubique malgré le masque quadratique de CYC-0011. Le gain porte sur l’explication d’une étape déjà démontrée. La fréquence de ce coefficient parmi les fonctions de petit circuit reste à établir aux grandes tailles.

## Le résultat du manuscrit

Dans l’unique manuscrit de la famille, OpenAI demande combien d’entiers on peut choisir entre \(1\) et \(N\) sans jamais en voir \(k\) à intervalles égaux. Une progression est de la forme \(a,a+d,\ldots,a+(k-1)d\), avec \(d\) entier strictement positif. Si \(r_k(N)\) désigne la taille maximale d’un ensemble qui évite toute telle progression, les auteurs énoncent que, **pour chaque entier fixé \(k\ge3\)**, il existe \(C_k,c_k,\varepsilon_k>0\) tels que, pour tout entier \(N\ge2\),

$$
r_k(N)\le C_kN\exp\!\bigl(-c_k(\log N)^{\varepsilon_k}\bigr).
$$

Autrement dit, si une proportion au moins \(\alpha\) de l’intervalle est occupée, avec \(0<\alpha\le1\), une progression existe dès que \(\log N\ge A_k(2+\log(1/\alpha))^{A_k}\) pour une constante \(A_k\ge1\). Ce seuil concerne **la longueur de l’intervalle**. La preuve augmente la densité d’un facteur fixe sur des régions décrites par des contraintes polynomiales successives. Elle borne la perte cumulée de longueur afin que les étapes puissent se poursuivre jusqu’à une densité impossible [M1, p. 4, théorème 1.1 ; p. 6, §1.3 ; p. 81, proposition 10.4]. [Manuscrit M1, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf)

La conséquence pour la conjecture d’Erdős tient en un calcul. Fixons \(k\). Dans la tranche \([2^m,2^{m+1})\), un ensemble sans progression de longueur \(k\) contient au plus \(r_k(2^m)\) éléments, par translation. Chacun contribue au plus \(2^{-m}\) à la somme des inverses. Pour \(m\ge1\), la tranche contribue donc au plus \(C_k\exp(-c_k(m\log 2)^{\varepsilon_k})\), qui devient inférieur à \(m^{-2}\). La tranche \(m=0\) contribue au plus un. Ainsi tout ensemble d’entiers positifs dont la somme des inverses diverge contient des progressions non constantes de **chaque longueur finie**, la progression pouvant changer avec la longueur [M1, p. 4, corollaire 1.2 ; p. 82, proposition 11.1 et corollaire 11.2].

## L’opération que peut reprendre le laboratoire

**Fait du manuscrit.** Sur les sommets \(t_\omega=t_0+\sum_{j=1}^q\omega_je_j\) d’un cube entier de directions linéairement indépendantes, le lemme F.5 décrit les polynômes réels homogènes de degré \(h\ge1\) qui s’annulent aux points \((1,t_\omega)\). Ils sont engendrés linéairement par des produits de \(h\) formes linéaires rationnelles, dont au moins une s’annule à chaque sommet. La preuve ramène le cube au cube de coordonnées puis utilise \(x_i^2=x_i\) aux sommets. Pour en retrouver les coefficients, elle évalue les monômes sans carré aux vecteurs indicateurs des sous-ensembles [M1, annexe F, p. 141–142, lemme F.5 et preuve].

**Fait du laboratoire.** CYC-0011 fournit au test les bits \(q_T\) d’une table après retrait de sa partie affine, évalués au vecteur indicateur de \(T\). Par construction, \(q_T=0\) pour \(|T|\le1\). Sur trois coordonnées \(i,j,k\), le cycle obtient le coefficient cubique par \(q_{ijk}\oplus q_{ij}\oplus q_{ik}\oplus q_{jk}\), soit trois portes XOR sur les quatre bits fournis. Le cycle utilise ces coefficients dans un test de distribution à \(n=49\). [Énoncé et modèle de coût](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md) · [Démonstration du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md)

**Inférence de transfert.** L’évaluation du monôme indexé par \(S\) au sommet \(1_T\) vaut \(1\) exactement quand \(S\subseteq T\). Cette étape de la preuve de F.5 se refait directement sur le corps à deux éléments. Sur un cube de dimension trois, un monôme de degré \(s\) figure donc dans \(2^{3-s}\) des huit valeurs. Le XOR des huit annule les termes de degrés \(0,1,2\), présents respectivement huit, quatre et deux fois. Le terme cubique apparaît une fois. Comme quatre sommets sont déjà nuls dans le quotient du cycle, on retrouve exactement sa formule à trois portes. Le passage de corps utilise seulement ces évaluations à zéro ou un. Les estimations de hauteur rationnelle de F.5 et la borne de densité pour les entiers ne donnent aucune estimation de la loi des tables de circuits.

## Vérifications et portée

Une énumération des 256 tables sur trois bits a comparé leur parité brute à la lecture sur quatre sommets après retrait de l’affine et application du masque. Sur les huit masques quadratiques homogènes du modèle, les 2 048 comparaisons concordent. En autorisant aussi les termes constants et linéaires du masque, les 32 768 comparaisons concordent. Cet essai vérifie l’identité algébrique sur une face, sans mesurer la distribution des circuits à 49 entrées ni son évolution asymptotique. [Rapport et limites de CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

Lecture ciblée du texte paginé et contrôle visuel du PDF aux pages 4, 141 et 142. La contre-lecture a porté sur l’ordre des quantificateurs, la positivité du pas, la sommabilité et le changement de corps. La démonstration analytique complète de 198 pages n’a pas fait l’objet d’un audit indépendant ici. L’index Lean fourni ne répertorie pas ce manuscrit et aucune compilation locale n’a été réalisée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| T. F. Bloom et O. Sisask, *The Kelley–Meka bounds for sets free of three-term arithmetic progressions* | 2023 | M1, réf. 8. Les §§ 2.1–2.2 fournissent la version locale du criblage et des moments reprise pour les cellules pondérées de l’annexe C. | à verser |
| D. Conlon, J. Fox et Y. Zhao, *A relative Szemerédi theorem* | 2015 | M1, réf. 11. Les §§ 6.2–6.3 donnent la densification adaptée aux cubes au § 5.2 pour remplacer les facteurs clairsemés. | à verser |
| W. T. Gowers, *Decompositions, approximate structure, transference, and the Hahn–Banach theorem* | 2010 | M1, réf. 19. Le § 3.2 fournit la séparation qui convertit la détection par un théorème inverse en approximation, dans les annexes C et suivantes. | à verser |
| B. Green et T. Tao, *The quantitative behaviour of polynomial orbits on nilmanifolds* | 2012 | M1, réf. 23. Le carré relatif et son quotient diagonal servent au lemme A.8. Les coordonnées rationnelles de l’annexe A du travail cité servent au lemme D.5. | à verser |
| Z. Kelley et R. Meka, *Strong bounds for 3-progressions* | 2023 | M1, réf. 30. Les §§ 4–5 fournissent le criblage par choix aléatoire dépendant et l’argument de moments adaptés aux cellules pondérées de l’annexe C. | à verser |
| J. Leng, *Efficient equidistribution of nilsequences* | 2023 | M1, réf. 32. Le théorème 4 fournit le précédent de la réduction de degré qui retire les fréquences de couche supérieure dans la comparaison. | à verser |
| J. Leng, A. Sah et M. Sawhney, *Quasipolynomial bounds on the inverse theorem for the Gowers Uˢ⁺¹[N]-norm* | 2024 | M1, réf. 35. Le théorème 1.2 est l’entrée inverse sur un intervalle. Le lemme B.5 et le théorème 5.4 guident les variantes sur boîtes et la réduction de degré. | à verser |
| T. Schoen et O. Sisask, *Roth’s theorem for four variables and additive structures in sums of sparse sets* | 2016 | M1, réf. 43. Le théorème 5.4 est appliqué au lemme C.2 pour conserver un facteur proportionnel au rayon initial du nouvel ensemble de presque-périodes. | à verser |

[Tableau complet des 18 travaux](../../../laboratoire/02_LITERATURE/openai-math-159-travaux-anterieurs.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers|Résolution · Comment obtenir une borne explicite pour les progressions de longueur quatre et plus quand les fréquences de Fourier ne les voient pas ?]] (prolonge l'incrément de densité jusqu'à une borne quasi polynomiale annoncée en 2026, au-delà de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-159/README.md`](../../../fiches/openai-math-159/README.md)
