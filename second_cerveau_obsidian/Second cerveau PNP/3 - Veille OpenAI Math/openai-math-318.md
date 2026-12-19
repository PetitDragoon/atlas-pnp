---
aliases:
  - "Famille 318 · Quand les couches chromatiques ne se séparent pas"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-318/README.md"
---

# Famille 318 · Quand les couches chromatiques ne se séparent pas

Statut — Lecture ciblée des cinq prépublications. Appui méthodologique à l’obstruction du cycle 32.  
Relevé — 2026-11-28  
Mots-clés — homotopie stable, filtration chromatique, rétraction, témoin de non-injectivité, cercle signé  
Concepts — barriere, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Comment vérifier si des couches connues se séparent vraiment, ou si le passage de la première couche à l’ensemble fait disparaître une information ?** Une filtration décrit des couches et leurs attaches. À hauteur trois et aux premiers au moins égaux à cinq, une application agit différemment sur le recouvrement et sur la somme proposée. Dans les deux plages du cinquième manuscrit, une classe non nulle devient nulle, ce qui exclut même un retour vers la première pièce.

**Combien de couches comporte la filtration chromatique proposée à un premier p > n+1 ?** Pour une hauteur entière n positive, le premier manuscrit construit 2ⁿ couches, indexées par les parties de l’ensemble des n indices. Les applications d’attache déterminent comment elles s’assemblent.

**Pourquoi les comptes de violations simples et doubles ne peuvent-ils décider toutes les instances du cercle ?** Deux instances donnent les mêmes effectifs étiquetés à ces deux ordres et des réponses opposées. Aucun calcul ne recevant que ces effectifs ne peut les distinguer.

## En mots simples

Connaître les pièces d’un objet ne dit pas comment elles tiennent ensemble. Pour tester une somme de pièces indépendantes, on cherche une mesure qui devrait donner le même résultat sur cette somme et sur l’objet. Une différence écarte la somme proposée. Pour tester un retour à la première pièce, il suffit de trouver une donnée non nulle que le trajet aller efface. Aucun retour ne peut alors la retrouver.

## Ce que disent les cinq manuscrits

La localisation chromatique examine un spectre à différentes hauteurs. Pour la sphère complétée au premier $p$, notée $S_p^\wedge$, le recouvrement $X_{n,p}=L_{n-1}L_{K(n)}S_p^\wedge$ décrit ce qui reste visible en dessous de la hauteur $n$ après localisation à la hauteur $n$. Ici $L_{K(n)}$ désigne la localisation de Morava et $L_r$ celle de Johnson–Wilson, avec $L_0$ pour la rationalisation. Connaître les couches d’une filtration laisse ouverte la question de savoir comment elles sont attachées. La forme forte propose une somme de pièces indépendantes. La forme faible demande seulement un retour qui, composé avec l’application canonique depuis la première pièce, redonne l’identité. Les paramètres des théorèmes sont le premier et la hauteur. La longueur d’une filtration compte des couches de spectres.

1. **M1 construit une filtration générale.** Pour tout entier $n\geq1$ et tout premier $p>n+1$, il existe une filtration de $X_{n,p}$ à $2^n$ couches, une par partie $I$ de $\{1,\ldots,n\}$. Pour $I=\varnothing$, la couche est $L_{n-1}S_p^\wedge$ et son application vers le recouvrement est l’unité canonique. Pour $I\ne\varnothing$, la couche est $\Sigma^{-d(I)}L_{n-\max I}S_p^\wedge$, avec $d(I)=\sum_{i\in I}(2i-1)$ et $\Sigma$ le décalage de degré. Une même famille de classes fournit les applications de base à toutes les hauteurs positives inférieures. Dans la construction, retirer un bloc par sa cofibre fait descendre la hauteur restante. [M1, p. 3, théorème 1.1 et p. 8, proposition 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-chromatic-splitting-at-generic-primes-September-25-2026/paper.pdf)

2. **M2 identifie les attaches à hauteur trois.** Pour chaque premier $p\geq5$, les huit couches ont pour décalages successifs $0,-1,-3,-4,-5,-6,-8,-9$. Les deux premières proviennent de $L_2S_p^\wedge$, les deux suivantes de $L_1S_p^\wedge$, les quatre dernières du spectre rationnel $H\mathbb Q_p$. Le théorème 2.3 donne les applications de connexion pour les données de recollement et l’homotopie de compatibilité choisies. En utilisant le résultat de M3, le corollaire 11.3 montre que la troisième couche s’attache par une application non nulle pour la construction de la section 11. [M2, p. 3, théorème 1.1, p. 10–11, théorème 2.3 et p. 100, corollaire 11.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf)

3. **M3 réfute la somme directe prédite.** Pour tout premier $p\geq5$, en écrivant $S$ pour la sphère, l’application canonique $L_0L_{K(3)}S\longrightarrow L_0L_{K(2)}L_{K(3)}S$ agit non trivialement sur le groupe d’homotopie de degré $-3$. Sur la somme prédite, la même opération donne zéro en ce degré. Les deux pièces de hauteur supérieure ont une rationalisation nulle en degré $-3$, et la localisation $K(2)$ annule les autres pièces. La naturalité exclut ainsi toute équivalence du recouvrement avec la somme proposée, même si l’on laisse libre l’image de chaque pièce. [M3, p. 2, théorème 1.1 et corollaire 1.2, p. 38, preuve du corollaire](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-rational-obstruction-to-strong-chromatic-splitting-at-height-three-September-25-2026/paper.pdf)

4. **M4 exclut même l’assemblage fini au premier trois.** Pour $p=n=3$, dans les modules $E(2)$-locaux sur la sphère 3-complétée, $X_{3,3}$ est hors de la sous-catégorie épaisse engendrée par les trois sphères localisées aux niveaux 0, 1 et 2. Les opérations autorisées comprennent sommes finies, décalages, cofibres et rétractes, avec un nombre fini arbitraire d’étapes. Le détecteur de la preuve impose à tout assemblage de n’avoir, dans sa représentation test, que des constituants simples qui sont des puissances de la droite de périodicité. Le calcul en degré $-3$ donne un constituant qui viole cette condition. Le couple $(3,3)$ est hors de la plage de M1. [M4, p. 2, théorème 1.1, p. 8, proposition 2.2 et p. 68, contradiction finale](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf)

5. **M5 réfute la rétraction faible dans deux plages.** Sur $X=S_p^\wedge$, la classe $z_p=\beta_1^{(p-1)^2}$, puissance du premier élément bêta, a une image non nulle dans la source de l’unité $i_{n,X}\colon L_{n-1}X\to L_{n-1}L_{K(n)}X$, et son image dans la cible est nulle. Cela vaut pour $n=p$ à tout premier $p\geq5$, et pour $n=p+1$ à tout premier $p\geq7$. Une inverse à gauche devrait retrouver la classe à partir de zéro, ce qui est impossible. Au premier 5, $\beta_1$ a degré $2\cdot5\cdot4-2=38$ et sa seizième puissance a degré $608$. À la hauteur $p$, le théorème 1.4 donne une deuxième preuve par des exposants de descente incompatibles avec un rétracte, l’un strictement supérieur à $p^2+2$, l’autre inférieur ou égal à ce seuil. [M5, p. 2, théorèmes 1.1–1.2 et corollaire 1.3, p. 3, théorème 1.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-weak-chromatic-splitting-sphere-kernels-and-descent-exponents-September-27-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Construire les couches avec leurs attaches, puis comparer l’action d’une même application sur le recouvrement et sur la décomposition proposée.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Comparer en degré moins trois le recouvrement et la somme proposée par l’action de l’application canonique de M3. — ancrage : « Pour tout premier $p\geq5$, en écrivant $S$ pour la sphère, l’application canonique $L_0L_{K(3)}S\longrightarrow L_0L_{K(2)}L_{K(3)}S$ agit non trivialement sur le groupe d’homotopie de degré $-3$. Sur la somme prédite, la même opération donne zéro en ce degré. »
- **Hypothèse qui rend l’outil applicable** — Pour l’obstruction à la rétraction de M5, la hauteur et le premier appartiennent à l’une des deux plages démontrées. — ancrage : « Cela vaut pour $n=p$ à tout premier $p\geq5$, et pour $n=p+1$ à tout premier $p\geq7$. »
- **Forme d’obstacle levé** — Il fallait exclure un retour qui redonnerait l’identité malgré la perte d’une classe non nulle. — ancrage : « Une inverse à gauche devrait retrouver la classe à partir de zéro, ce qui est impossible. »
- **Ce que l’outil ne donne pas** — La description des couches seule laisse les attaches indéterminées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M5 et les passages où chaque manuscrit emploie les travaux cités. [M1, références p. 106](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-chromatic-splitting-at-generic-primes-September-25-2026/paper.pdf#page=106) · [M2, références p. 109](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf#page=109) · [M3, références p. 48](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-rational-obstruction-to-strong-chromatic-splitting-at-height-three-September-25-2026/paper.pdf#page=48) · [M4, références p. 68](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf#page=68) · [M5, références p. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-weak-chromatic-splitting-sphere-kernels-and-descent-exponents-September-27-2026/paper.pdf#page=27)

Le tableau retient les travaux décisifs. [Relevé complet des 117 travaux](../../../laboratoire/02_LITERATURE/openai-math-318-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Barthel et al., *On the chromatic splitting conjecture in coheight 1* | 2026 | Fournit les tours d’extensions à déterminants compatibles. (M1, réf. 4, p. 74) | à verser |
| Barthel et al., *On the rationalization of the K(n)-local sphere* | 2025 | Calcule la couche rationnelle et ses multiplicités par degré. (M1, réf. 5, p. 105) | à verser |
| OpenAI, *A rational obstruction to strong chromatic splitting at height three* | 2026 | Détecte en degré moins trois l’attache non nulle de la troisième couche. (M2, réf. 39, p. 100) | [Famille 318, M3](#ce-que-disent-les-cinq-manuscrits) |
| Barthel et al., *On the chromatic splitting conjecture in coheight 1* | 2026 | Fournit la descente sur les cartes perfectoïdes et la comparaison avec paramètres profinis. (M3, réf. 4, p. 47) | à verser |
| Claude Chevalley et Samuel Eilenberg, *Cohomology theory of Lie groups and Lie algebras* | 1948 | Donne le cocycle de trace de degré trois qui détecte la comparaison. (M3, réf. 9, p. 39) | à verser |
| Mark Hovey et Neil P. Strickland, *Morava K-theories and localisation* | 1999 | Montre que la localisation de hauteur deux annule les pièces de hauteur inférieure. (M3, réf. 16, p. 38) | à verser |
| Barthel et al., *On the chromatic splitting conjecture in coheight 1* | 2026 | Décrit l’algèbre des marquages et le passage des coefficients lisses aux solides. (M4, réf. 4, p. 14) | à verser |
| Eike Lau, *Tate modules of universal p-divisible groups* | 2010 | Permet de relever le scindement marqué à chaque épaississement infinitésimal. (M4, réf. 22, p. 60) | à verser |
| Drew Heard, *The Tate spectrum of the higher real K-theories at height n = p−1* | 2015 | Identifie le détecteur bêta et calcule les groupes en filtration positive. (M5, réf. 10, p. 13) | à verser |
| Jean-Pierre Serre, *Sur la dimension cohomologique des groupes profinis* | 1965 | Donne la dimension cohomologique du stabilisateur en l’absence d’élément d’ordre égal au premier considéré. (M5, réf. 29, p. 7) | à verser |

M2 construit sa filtration indépendamment de M1 et utilise le théorème de M3 pour établir la non-nullité de la troisième attache. M4 précise que sa preuve au premier trois est indépendante de M1 et de M3. [M2, p. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf#page=4) · [M2, p. 100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-height-three-chromatic-overlap-an-explicit-filtration-and-its-attachments-September-27-2026/paper.pdf#page=100) · [M4, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Failure-of-finite-assembly-for-a-chromatic-overlap-at-the-prime-three-September-25-2026/paper.pdf#page=3)

## L’obstruction que le laboratoire peut réutiliser

**Fait du laboratoire.** CYC-0032 étudie des mots sur un cercle ordonné de lampes, sans trois bits consécutifs identiques, soumis à des clauses supplémentaires. L’observation $q(F)$ d’une formule $F$ conserve la taille de la population et tous les effectifs étiquetés des événements de violation simples et doubles. Deux formules $U$ et $S$ sur six lampes et huit clauses ont exactement la même observation et des décisions opposées. [Démonstration du cycle 32, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Inférence de transfert.** L’opération commune avec M5 est le test d’une factorisation par une application qui perd une distinction. Pour M5, sur les groupes d’homotopie, l’identité devrait se factoriser par l’unité, qui envoie $z_p$ et zéro sur le même élément. Pour le cercle, la décision devrait se factoriser en $D=g\circ q$. Il suffit donc de trouver deux formules dans une même fibre de $q$ avec des valeurs de $D$ différentes. Une collision entre deux formules *de même verdict* ne suffirait pas. Cette traduction justifie la forme du certificat local et précise quelle donnée supplémentaire doit séparer les témoins. Les classes chromatiques ne fournissent ni ces deux formules ni le choix du comptage triple.

**Contrôle fini.** J’ai repris les huit événements du tableau du § 4 et énuméré les $2^6=64$ mots. Il reste 20 mots après le filtre du cercle. Les huit comptes simples et les 28 comptes doubles coïncident terme à terme, pour des sommes respectives de 29 et 10. Pour les événements 6, 7 et 8, l’intersection contient le seul mot `001101` dans $U$ et est vide dans $S$. C’est le seul trio pouvant contribuer, et aucune intersection quadruple ne contribue. L’inclusion-exclusion donne $20-29+10-1=0$ modèle pour $U$ et $20-29+10-0=1$ pour $S$. Le mot satisfaisant de $S$ est `001001`.

**Verdict.** M5 éclaire le certificat d’insuffisance des observations du cycle 32. Le calcul sur les clauses porte la conclusion locale. La famille ne fournit pas de borne de temps pour décider SAT.

## Portée de la vérification

Révision des sources : `3344da59991ed94f9ba711217b29c1d760badfa6`. Lecture ciblée des énoncés et des passages de preuve cités dans les textes paginés, avec contrôle visuel sur les originaux de M1 et M2 p. 3, M3 et M4 p. 2, M5 p. 2–3. Le calcul des sommes de sous-ensembles de $\{1,3,5\}$ retrouve les huit décalages de M2 avec le signe négatif. La contre-lecture a porté sur la séparation entre filtration, somme et rétraction, sur le premier exclu à hauteur trois et sur le seuil différent des deux hauteurs dans M5. La vérification locale couvre les calculs finis indiqués. Les démonstrations de topologie n’ont pas été reproduites intégralement. Aucune compilation Lean ni relecture indépendante de cette fiche.

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-318/README.md`](../../../fiches/openai-math-318/README.md)
