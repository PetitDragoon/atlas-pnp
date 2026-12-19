---
aliases:
  - "Famille 228 · Une transition de phase pour deux potentiels radiaux"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-228/README.md"
---

# Famille 228 · Une transition de phase pour deux potentiels radiaux

Statut — Lecture ciblée · appui local au test de clique de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — transition de phase, énergie libre canonique, graphe de recouvrement, clique, Motzkin–Straus  
Concepts — modele, asymptotique, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Comment faire apparaître un saut de la pente de l’énergie libre à densité fixée si deux particules n’interagissent que par leur distance ?** Les deux manuscrits construisent en dimension trois un potentiel radial stable et une température inverse critique commune à un intervalle ouvert de densités. La preuve conserve plusieurs pentes d’appui de la pression à mesure que la portée de l’attraction augmente. À densité fixée, deux de ces pentes donnent le saut.

**Faut-il un cœur de potentiel divergent pour obtenir le saut d’énergie libre décrit ici ?** Les auteurs donnent aussi en dimension trois un potentiel radial stable, continu et borné. La dérivée de l’énergie libre saute à la même température inverse pour un intervalle ouvert de densités.

**Quand le cycle 32 doit-il arrêter la branche de comptage limitée aux trios ?** Si les doubles recouvrements donnent e arêtes entre m clauses et que 3e > m², le graphe contient une clique de quatre clauses. Ce certificat arrête cette branche de comptage. La satisfaisabilité des clauses reste à décider.

## En mots simples

Les particules s’attirent ou se repoussent selon la distance qui les sépare. On veut qu’un changement de température produise une rupture de pente même si la densité reste fixe. Quatre particules peuvent toutes se trouver à une distance favorable les unes des autres, mais cinq ne le peuvent pas. La répulsion des paires restantes empêche les accumulations de coûter trop peu d’énergie. En allongeant la portée de l’attraction, on préserve deux pentes différentes à la même densité.

## Ce qui a débloqué

- **Familles** — construction, variations
- **Sphère de départ** — physique mathématique
- **Transformation** — Les dérivées à densité fixée se lisent sur les pentes d’appui de la pression en deux variables.
- **Sphère d’accueil** — optimisation
- **Outil** — Préserver plusieurs groupes de pentes d’appui au fil des portées d’attraction. — ancrage : « Les auteurs construisent ensuite trois groupes distincts de pentes d’appui de la pression et préservent une boule de ces pentes à travers les portées successives. »
- **Hypothèse qui rend l’outil applicable** — La géométrie des distances favorables en dimension trois exclut une clique de cinq particules et borne le nombre de paires attractives. — ancrage : « Dans le graphe qui relie les particules à ces distances, l’absence de clique à cinq entraîne au plus $3m^2/8$ arêtes sur $m$ sommets. »
- **Forme d’obstacle levé** — Il fallait retrouver deux pentes distinctes après avoir fixé la densité. — ancrage : « À densité fixée, une tranche de la boule donne deux pentes différentes et donc le saut annoncé. »
- **Ce que l’outil ne donne pas** — La marge de décroissance obtenue pour le cœur borné ne fait pas partie du résultat pour le cœur divergent.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que prouvent les deux manuscrits

Deux particules identiques s’attirent ou se repoussent selon leur seule distance. Peut-on choisir une telle loi pour que, même en gardant la densité fixée, la pente de l’énergie libre change brusquement quand la température varie ? Les deux articles répondent oui en dimension trois. On place $N=\lfloor\rho L^3\rfloor$ particules dans un cube de côté $L$, puis on fait tendre $L$ vers l’infini. La dérivée est prise par rapport à la température **inverse** $\beta$. Dans chaque article, un même potentiel et une même valeur $\beta_c$ conviennent à tout un intervalle ouvert de densités. Les deux constructions peuvent avoir des valeurs critiques différentes. [M1, p. 2–3 · texte intégral](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf) · [M2, p. 1–2 · texte intégral](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf)

**M1.** Le potentiel diverge vers $+\infty$ à distance nulle, reste fini et localement borné à toute distance positive, et est strictement attractif sur un intervalle. Il est stable, c’est-à-dire que l’énergie totale de toute configuration de $N$ particules est au moins $-BN$ pour une constante $B$. À grande distance, sa queue est absolument intégrable avec le poids radial $r^2$ et vérifie $\phi(r)=o(r^{-3})$. L’énergie libre canonique $f$ existe et est finie pour tous $\rho>0$ et $\beta>0$. Il existe un intervalle ouvert non vide $I\subset(0,\infty)$ et un $\beta_c\in(1/2,3/2)$ tels que, pour chaque $\rho\in I$, les dérivées finies vérifient $D^-_\beta f(\beta_c,\rho)>D^+_\beta f(\beta_c,\rho)$. [M1, p. 2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf#page=2)

**M2.** Le second potentiel est borné et continu jusque dans son cœur. Pour toute configuration finie, l’énergie est encore au moins $-BN$, et $|\phi(r)|\le C r^{-3-1/32}$ pour tout $r\ge1$, avec $B,C>0$ finis. Sur un intervalle ouvert centré en $5p/3$, où $p$ est le nombre maximal asymptotique de points par unité de volume à distance mutuelle au moins un, l’énergie libre est finie pour tout $\beta>0$. Elle présente le même sens de saut à un $\beta_c\in[7/8,9/8]$ commun à cet intervalle. La marge explicite $1/32$ s’appuie sur un contrôle quantitatif de l’erreur lorsqu’on augmente la portée de l’attraction. [M2, p. 1, théorème 1.1, et § 5, théorème 5.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf)

**Le mécanisme commun.** Une étroite bande de distances autorise quatre particules proches disposées en tétraèdre. Cinq points dont toutes les distances seraient dans cette bande donneraient quatre vecteurs indépendants en dimension trois. Dans le graphe qui relie les particules à ces distances, l’absence de clique à cinq entraîne au plus $3m^2/8$ arêtes sur $m$ sommets. Les paires restantes dans chaque petite cellule imposent un coût de répulsion qui contrôle les accumulations de particules. Les auteurs construisent ensuite trois groupes distincts de pentes d’appui de la pression et préservent une boule de ces pentes à travers les portées successives. À densité fixée, une tranche de la boule donne deux pentes différentes et donc le saut annoncé. [M1, p. 4–6, lemme 2.1, et p. 27–28, § 6.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf) · [M2, p. 5, lemme 2.2, et p. 31–32, lemme 7.5 et conclusion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf)

Pour le potentiel à cœur divergent de M1, la preuve ne donne pas de gain de puissance fixé au-delà de l’exposant trois dans la décroissance à grande distance. M2 obtient ce gain pour sa construction à cœur borné. [M1, p. 3, § 1.1 ; M2, p. 1, théorème 1.1]

## Transfert au test de quatre règles du cycle 32

**Fait du laboratoire.** Sur un cercle de lampes dont l’ordre est fourni, le cycle construit un graphe sur les $m$ clauses supplémentaires. Deux clauses sont voisines si un mot permis du cercle peut les violer ensemble. Lorsque ce graphe est sans clique à quatre, chaque mot viole au plus trois clauses et l’inclusion-exclusion jusqu’aux trios donne le compte exact. Si le programme trouve une clique à quatre, il en renvoie les quatre indices et suspend cette méthode de comptage. Le cycle 35 montre que même quatre intersections triples positives peuvent accompagner une intersection quadruple vide. [CYC-0032, démonstration, § 3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Test du programme](../../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [CYC-0035, rapport](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Inférence.** L’argument de Motzkin–Straus employé par les deux manuscrits s’applique à tout graphe simple, dès que les adjacences sont connues. Avec $m>0$, donner à chaque sommet le poids $1/m$. La somme des produits des poids le long des arêtes vaut initialement $e/m^2$, où $e$ compte les paires de clauses voisines. Pour deux sommets non adjacents de poids positif, réunir leurs poids sur celui dont les voisins portent le poids total le plus élevé. Le score ne diminue pas, car sa variation est linéaire lors de ce déplacement. Chaque opération élimine un sommet du support. En au plus $m-1$ opérations il reste une clique de taille $r$. Son score est au plus $(1-1/r)/2$, car le poids total vaut un. Avec $r\le3$ ce plafond vaut $1/3$. Ainsi **$3e>m^2$ garantit que la procédure rend quatre indices deux à deux voisins**. Les six adjacences de ces quatre indices constituent le témoin attendu par le programme. Le seuil seul peut déjà justifier l’arrêt si les indices ne sont pas demandés.

**Contrôles calculés pour cette fiche.** Sur le cercle à huit lampes du § 3 du cycle 32, prendre les quatre clauses positives sur tous les triples de lampes paires. Parmi les 256 mots binaires, j’ai compté 46 mots permis par le cercle, six recouvrements doubles non vides et 33 modèles après ajout des clauses. On a $3e=18>16=m^2$. La branche des trios doit donc s’arrêter sur cette formule pourtant satisfaisable. J’ai aussi testé les 32 768 graphes simples étiquetés à six sommets, en visitant les paires dans l’ordre lexicographique et en conservant le premier sommet en cas d’égalité. La fusion livre une clique à quatre dans les 121 graphes au-dessus du seuil et dans 4 817 autres. Dans 204 graphes supplémentaires, l’énumération directe trouve une clique à quatre que cette fusion manque. En dessous **ou à égalité** du seuil, l’absence de témoin laisse donc la recherche du cycle à poursuivre.

**Verdict.** La preuve de la famille 228 fournit au cycle 32 une construction de certificat d’arrêt sur les graphes de recouvrement assez denses. Elle suppose les recouvrements doubles déjà établis. Le temps gagné sur le programme existant reste à mesurer, et la décision de satisfaisabilité exige des informations supplémentaires. Aucun résultat sur P contre NP n’en découle.

## Portée de la vérification

Lecture ciblée des textes paginés de M1 (31 pages) et M2 (33 pages), avec retour aux théorèmes, aux lemmes de graphe et au passage des pentes de pression à l’énergie libre. J’ai contrôlé en image à 200 dpi les passages de M1 p. 2 et 6 et de M2 p. 1 et 5. La contre-lecture a porté sur le sens des deux dérivées, les intervalles ouverts ou fermés, la distinction entre les deux cœurs et la réciproque du seuil de clique. Les énumérations ci-dessus vérifient les cas finis indiqués. L’index de la révision étudiée répertorie les déclarations Lean `OAI.ContinuumTemperature.main_theorem` et `OAI.RadialTransition.main` et porte la mention de revue `unchecked`. Je n’ai ni inspecté leurs dépendances ni recompilé ces preuves. La fiche et ses contrôles ont un seul lecteur, sans audit indépendant. [Dossier Lean de la révision étudiée](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/lean)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits ([M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-continuum-temperature-singularity-for-a-radial-pair-potential-September-24-2026/paper.pdf#page=30), [M2, p. 32–33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-radial-continuum-phase-transition-with-algebraic-decay-September-24-2026/paper.pdf#page=32)) et les passages qui emploient chaque travail. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. Gerardi, C. Marchioro, E. Olivieri et E. Presutti, [*Van der Waals–Maxwell theory, Lebowitz–Penrose limit and superstable interactions*](<https://doi.org/10.1007/BF01645248>) | 1973 | M1 [2], p. 10. Étend la comparaison de champ moyen aux interactions superstables.<br>M2 [2], p. 16. Étend le passage à longue portée aux interactions de référence superstables. | à verser |
| Robert B. Israel, *Existence of phase transitions for long-range interactions* | 1975 | M1 [4], p. 3. Donne le précédent de la construction de coexistence par des formes linéaires d’appui de la pression. | à verser |
| J. L. Lebowitz et O. Penrose, [*Rigorous treatment of the van der Waals–Maxwell theory of the liquid-vapor transition*](<https://doi.org/10.1063/1.1704821>) | 1966 | M1 [5], p. 10. Donne la limite de champ moyen d’une attraction à longue portée qui sert à comparer les pressions.<br>M2 [5], p. 16. Donne la forme du terme quadratique en densité dans la comparaison de pressions. | à verser |
| T. S. Motzkin et E. G. Straus, [*Maxima for graphs and a new proof of a theorem of Turán*](<https://doi.org/10.4153/CJM-1965-053-6>) | 1965 | M1 [8], p. 6. Majore le nombre de paires attractives dans le graphe sans clique de cinq particules.<br>M2 [8], p. 5. Majore le nombre de paires à distance attractive pour contrôler le coût du cœur. | à verser |
| R. Tyrrell Rockafellar et Roger J.-B. Wets, [*Variational Analysis*](<https://sites.math.washington.edu/~rtr/papers/rtr169-VarAnalysis-RockWets.pdf>) | 1998 | M1 [10], p. 28. Relie convergence convexe, conjugaison et gradients accessibles lors du passage à l’énergie libre.<br>M2 [10], p. 31. Transfère les plans d’appui de la pression aux pentes de l’énergie libre. | à verser |
| David Ruelle, [*Superstable interactions in classical statistical mechanics*](<https://doi.org/10.1007/BF01646091>) | 1970 | M1 [11], p. 12. Donne le mécanisme de contrôle de l’occupation de chaque petite cellule par la répulsion.<br>M2 [11], p. 10. Relie superstabilité et contrôle des occupations locales. | à verser |
| David Ruelle, *On manifolds of phase coexistence* | 1977 | M1 [13], p. 3. Donne le précédent de la préservation de la coexistence par de petites perturbations des couplages à longue portée. | à verser |
| Abderrahim Hantoute, Marco A. López et Constantin Zălinescu, [*Subdifferential calculus rules in convex analysis: a unifying approach via pointwise supremum functions*](<https://doi.org/10.1137/070700413>) | 2008 | M2 [3], p. 15. Décrit les pentes du supremum convexe à partir des branches actives. | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (déduit un certificat d’arrêt de la densité du graphe de recouvrement de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-228/README.md`](../../../fiches/openai-math-228/README.md)
