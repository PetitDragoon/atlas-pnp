---
aliases:
  - "Famille 364 · Du gaz de Boltzmann au regroupement des violations de clauses"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-364/README.md"
---

# Famille 364 · Du gaz de Boltzmann au regroupement des violations de clauses

Statut — Appui méthodologique à l’identité de comptage déjà démontrée au CYC-0035.  
Relevé — 2026-11-28  
Mots-clés — limite de Boltzmann–Grad, fluctuations gaussiennes, inversion de Möbius, inclusion-exclusion, clauses à centre commun  
Concepts — asymptotique, comptage, compression, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Que reste-t-il des variations aléatoires d’un gaz très dilué une fois retranchée sa valeur moyenne à chaque instant observé ?** Pour des sphères dures, on centre chaque mesure par sa propre espérance microscopique. Sur l’intervalle où la densité cinétique satisfait les bornes requises, un nombre fixé de ces mesures suit à la limite une loi gaussienne.

**Quelle loi limite obtient-on pour les fluctuations centrées du gaz dilué de sphères dures ?** Pour un nombre fini de temps et de fonctions tests fixés, le deuxième manuscrit obtient en loi un vecteur gaussien dans les conditions de sa limite de Boltzmann–Grad.

**Comment les quatre clauses positives à deux lampes communes se simplifient-elles ?** Si les deux lampes centrales sont éteintes, il faut allumer chacune des quatre autres. Hors de cet événement central, les quatre clauses sont déjà satisfaites.

## En mots simples

Même si la densité moyenne d’un gaz est connue, le nombre de particules observées varie d’une préparation à l’autre. On mesure ces écarts à quelques instants choisis en retirant à chaque mesure sa moyenne exacte. Les collisions relient certaines particules, et il faut compter ensemble les histoires qui décrivent les mêmes liens. Ce regroupement permet de déterminer la loi commune des écarts aux instants choisis.

## Ce qui a débloqué

- **Familles** — combinatoire, compacité et limite
- **Sphère de départ** — physique mathématique
- **Transformation** — Regrouper les graphes de collisions par arbre avant de sommer les corrélations qui contribuent aux fluctuations. Pour les forces radiales de M1, une inversion sur les sous-ensembles de blocs intervient dans la preuve de convergence des densités à nombre fixé de particules.
- **Sphère d’accueil** — probabilités
- **Outil** — Classer les graphes connexes par arbre enraciné pour sommer les arêtes facultatives. — ancrage : « M2 regroupe les graphes connexes qui donnent le même arbre enraciné lorsque chaque sommet choisit comme parent le voisin de plus petit indice au niveau précédent. »
- **Hypothèse qui rend l’outil applicable** — Sur l’intervalle fixé, la densité classique doit rester contrôlée par une même borne gaussienne. — ancrage : « Il suppose une densité initiale lisse, la sommabilité gaussienne de cette densité et de son gradient spatial, et l’existence d’une solution classique non négative avec la borne gaussienne uniforme sur l’intervalle fini prescrit. »
- **Forme d’obstacle levé** — Décrire ensemble les écarts à la moyenne à plusieurs instants prescrits. — ancrage : « Pour un nombre fini de temps et de fonctions tests fixés, le deuxième manuscrit obtient en loi un vecteur gaussien dans les conditions de sa limite de Boltzmann–Grad. »
- **Ce que l’outil ne donne pas** — La convergence des observations à des temps fixés laisse ouverte celle des trajectoires entières.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux questions sur un gaz dilué

**M1. Quelle loi décrit un nombre fixé de particules ?** Dans l’espace à trois dimensions, la portée des forces $\varepsilon$ tend vers zéro et l’activité du gaz vaut $\mu_\varepsilon=\varepsilon^{-2}$. Le nombre de particules est aléatoire. La loi initiale grand-canonique impose une distance strictement supérieure à $\varepsilon$ entre centres. Ensuite, les particules obéissent aux équations de Newton. Le potentiel radial fixé est nul à partir du rayon unité avant remise à l’échelle. Il est $C^2$, avec une singularité répulsive autorisée à l’origine. Sa stabilité signifie que l’énergie potentielle de toute configuration de $n$ points distincts est au moins $-Bn$ pour une constante $B\ge0$. Des puits attractifs sont donc admis. [M1, p. 3 et 7–8, théorème A, hypothèse 2.1 et définition 2.3.]

La densité initiale de probabilité $f_0$ est $C^1$. Pour un $\beta>0$, les bornes gaussiennes de poids $e^{2\beta |v|^2}$ sur $f_0$ et son gradient spatial sont sommables sur les cellules d’espace au sens de (1.1). On fixe un horizon fini $T>0$ sur lequel on dispose d’une densité classique de Boltzmann $f$ ayant une borne gaussienne uniforme de ce poids. Alors, pour **chaque entier fixé** $s\ge1$, la densité factorielle normalisée $F_s^\varepsilon$ des $s$ particules distinctes et ordonnées se rapproche de la loi produit. Précisément, $\lim_{\varepsilon\downarrow0}\sup_{0\le t\le T}\|F_s^\varepsilon(t)-f(t)^{\otimes s}\|_{L^1}=0$. L’ordre $s$ et l’horizon $T$ précèdent la limite. [M1, p. 3, théorème A, équations (1.1)–(1.6).] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf)

**M2. Quelle dispersion reste-t-il autour de la moyenne ?** Ce second manuscrit traite de sphères dures de diamètre $\varepsilon$, avec des collisions élastiques déterministes. Il suppose une densité initiale lisse, la sommabilité gaussienne de cette densité et de son gradient spatial, et l’existence d’une solution classique non négative avec la borne gaussienne uniforme sur l’intervalle fini prescrit. Pour un test $\phi$, la mesure empirique $\pi_t^\varepsilon(\phi)$ somme ses valeurs sur les particules et divise par $\mu=\varepsilon^{-2}$. À l’échelle $\sqrt{\mu}$, on retranche **l’espérance microscopique exacte** avant de multiplier. L’exclusion initiale peut déjà laisser un biais à cette échelle si l’on retranche l’intégrale cinétique. [M2, p. 2–3, hypothèse 1.1, équation (1.8) et remarque après (1.14).]

Pour tout entier $m\ge1$, pour $m$ temps fixés dans $[0,T]$ et $m$ tests réels lisses à support compact sur $\mathbb R^6$, le vecteur des fluctuations centrées converge en loi vers le vecteur d’un champ gaussien gouverné par l’équation de Boltzmann fluctuante linéaire. La covariance initiale vaut $\int f_0\phi\psi$ pour deux tests $\phi,\psi$ et le bruit de collision est indépendant du champ initial. La conclusion porte sur les lois de dimension finie. Étendre ce résultat aux trajectoires entières, ou aux potentiels attractifs de M1, demanderait une autre preuve. [M2, p. 2–3, théorème 1.2, équations (1.11)–(1.14).] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf)

## L’identité finie qui passe aux clauses

**Dans les manuscrits.** M1 reconstruit, sur une cellule de temps, la contribution d’un ensemble de blocs par inversion sur ses sous-ensembles. Les coefficients alternent selon le nombre de blocs retirés [M1, p. 17, proposition 3.3, (3.7)–(3.8)]. M2 regroupe les graphes connexes qui donnent le même arbre enraciné lorsque chaque sommet choisit comme parent le voisin de plus petit indice au niveau précédent. Dans un groupe, les arêtes de l’arbre sont imposées. Les arêtes supplémentaires autorisées peuvent être choisies librement. En sommant leurs signes, chaque arête facultative $e$ fournit un facteur $1-\chi_e$, où $\chi_e$ indique que les deux centres sont distants d’au plus $\varepsilon$. C’est une identité exacte avant la majoration par les arbres [M2, p. 6, preuve de (2.10)].

**Dans le laboratoire.** Le cycle 35 considère des mots binaires sur un cercle donné, sans trois bits identiques consécutifs, fenêtres de fermeture comprises. Certaines clauses supplémentaires ne peuvent être violées que si deux lampes ont les mêmes valeurs prescrites d’une clause à l’autre. Le laboratoire appelle cette double prescription un centre et prouve qu’un groupe de ce type coûte au plus trois comptages circulaires. [Démonstration du CYC-0035, § 1–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Transfert et calcul.** L’objet commun est la somme alternée de produits d’indicatrices sur tous les sous-ensembles d’un ensemble facultatif. Prenons dans le cycle les quatre clauses positives $(a,b,z_j)$ sur douze lampes, avec $a,b$ aux positions 1 et 3 et les $z_j$ aux positions 5, 7, 9 et 11. Pour un mot donné, écrivons $h=1$ si $a=b=0$ et $h=0$ sinon. Écrivons $q_j=1$ si $z_j=0$ et $q_j=0$ sinon. La clause $j$ a pour indicatrice de violation $hq_j$. Le choix libre d’inclure ou d’exclure chaque indice produit le même facteur de complément que pour les arêtes facultatives de M2. Comme $h$ est binaire, l’indicatrice de satisfaction des quatre clauses est

$$
\prod_{j=1}^4(1-hq_j)=1-h+h\prod_{j=1}^4(1-q_j).
$$

Hors du centre, chaque clause est satisfaite. Dans le centre, les quatre autres lampes doivent être allumées. J’ai énuméré les $2^{12}=4\,096$ mots et testé les douze fenêtres circulaires. Parmi les 324 mots licites, 72 réalisent le centre et 4 de ces 72 ont les quatre autres lampes allumées. Le compte **$324-72+4=256$** coïncide avec le test direct des clauses, mot par mot. Le regroupement utilise l’indicatrice commune $h$ et la lecture des littéraux qui la révèle. La physique du gaz ne fournit ni cette détection ni le coût du compteur circulaire. [Cas à douze lampes, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Verdict.** La sommation des choix facultatifs dans M2 redonne une étape algébrique du raccourci du cycle 35. Sur ses huit clauses à supports disjoints, le centre commun disparaît et la procédure de repli conserve les 256 fixations déjà rapportées. Les limites de M1 et M2 ne donnent aucune borne sur le coût de décision d’une formule arbitraire. [Bilan du CYC-0035](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Portée de la vérification.** Lecture ciblée du texte paginé, notamment M1 p. 3–8 et 17 et M2 p. 2–3 et 5–7. Contrôle visuel des deux théorèmes en p. 3 et des formules de regroupement en M1 p. 17 et M2 p. 6. La contre-lecture a porté sur l’ordre des limites, le centrage, le caractère facultatif des facteurs et le cas disjoint. Un seul lecteur a réalisé ces contrôles et le calcul local. Les preuves cinétiques complètes n’ont pas fait l’objet d’un audit indépendant dans cette fiche. L’index de formalisation fourni pour la révision citée ne contient aucune entrée sous les titres des deux manuscrits. Aucune compilation Lean effectuée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 68](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · [M2, bibliographie p. 54](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf#page=54).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Thierry Bodineau, Isabelle Gallagher, Laure Saint-Raymond et Sergio Simonella, *Cluster expansion for a dilute hard sphere gas dynamics* | 2022 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · M1, p. 15, et M2, p. 15. Les groupes de trajectoires évoluent séparément avant la sommation signée de leurs recouvrements. | à verser |
| Yu Deng et Zaher Hani, *Long time justification of wave turbulence theory* | 2024 | [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · M1, p. 4. Les développements à temps long gardent les restes corrélés entre les intervalles successifs. | à verser |
| Yu Deng, Zaher Hani et Xiao Ma, *Long time derivation of the Boltzmann equation from hard sphere dynamics* | 2025 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · M1, p. 12 et 23, et M2, p. 11–15 et 43–49. La preuve conserve les histoires à travers les tranches de temps et reprend les bornes sur les recollisions et l’extraction des opérateurs. | à verser |
| Mario Pulvirenti, Chiara Saffirio et Sergio Simonella, *On the validity of the Boltzmann equation for short range potentials* | 2014 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · M1, p. 7. La classe des potentiels stables à portée finie fixe les hypothèses de la dynamique microscopique. | à verser |
| Mario Pulvirenti et Sergio Simonella, *The Boltzmann–Grad limit of a hard sphere system: analysis of the correlation error* | 2017 | [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=68) · M1, p. 23. Le retrait des facteurs indépendants définit les erreurs de corrélation à propager. | à verser |
| David Ruelle, *Statistical Mechanics: Rigorous Results* | 1969 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf#page=69) · M1, p. 3. La stabilité thermodynamique borne inférieurement l’énergie de tout groupe par une constante fois son effectif. | à verser |
| Thierry Bodineau, Isabelle Gallagher, Laure Saint-Raymond et Sergio Simonella, *Fluctuation theory in the Boltzmann–Grad limit* | 2020 | [M2, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf#page=54) · M2, p. 2. Le centrage par l’espérance microscopique et les cumulants connexes reprennent l’analyse des fluctuations de temps court. | à verser |
| Thierry Bodineau, Isabelle Gallagher, Laure Saint-Raymond et Sergio Simonella, *Statistical dynamics of a hard sphere gas: fluctuating Boltzmann equation and large deviations* | 2023 | [M2, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf#page=54) · M2, p. 6, 9 et 24. La borne par arbres et les cumulants connexes isolent les contributions qui subsistent dans la limite. | à verser |
| Dmitry Burago, Sergei Ferleger et Alexey Kononenko, *Uniform estimates on the number of collisions in semi-dispersing billiards* | 1998 | [M2, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf#page=54) · M2, p. 45. La borne uniforme du nombre de collisions entre sphères entre dans le contrôle des dynamiques étendues. | à verser |
| Oliver Penrose, *Convergence of fugacity expansions for classical systems* | 1967 | [M2, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hard-sphere-fluctuations-on-the-regular-Boltzmann-lifespan-September-23-2026/paper.pdf#page=54) · M2, p. 6. La partition des graphes connexes par arbre permet de sommer les arêtes facultatives. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-364/README.md`](../../../fiches/openai-math-364/README.md)
