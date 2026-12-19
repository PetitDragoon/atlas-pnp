---
aliases:
  - "Famille 155 · Une tuile qui pave l’espace sans motif périodique de rang trois"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-155/README.md"
---

# Famille 155 · Une tuile qui pave l’espace sans motif périodique de rang trois

Statut — Appui ciblé à CYC-0030 sur les classes de points déterminées par les directions conservées.  
Relevé — 2026-11-28  
Mots-clés — pavage par translations, période, tore, générateurs, noyau d’incidence  
Concepts — modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Une tuile peut-elle remplir tout l’espace par translations sans qu’aucun pavage se répète dans trois directions indépendantes ?** Oui. La grille de départ doit satisfaire la règle des mots sur toutes les droites à pente et ordonnée à l’origine entières, et chacune de ses colonnes doit être non constante. Sous ces conditions, toute période verticale positive permettrait d’en produire une plus petite. Un pavage périodique de rang trois donnerait une période interdite de cette grille.

**Qu’exclut exactement l’apériodicité de la tuile par translations construite dans ℤ³ ?** La tuile finie admet un pavage, mais aucun ensemble de translations qui le réalise n’est invariant sous un sous-groupe d’indice fini. Cela exclut une périodicité de rang trois.

**Comment déterminer les classes d’un tore fini à partir d’une liste de translations autorisées ?** Deux points sont dans la même orbite lorsque leur différence appartient au sous-groupe engendré par les pas. Les coefficients invariants sont constants sur ces orbites.

## En mots simples

On cherche une pièce qui couvre tout l’espace sans trou ni chevauchement lorsqu’on en déplace des copies. Les emplacements des copies doivent aussi respecter une règle sur les lignes d’une grille. Si la grille se répétait verticalement, on pourrait en extraire une autre qui se répéterait après un nombre de lignes plus petit. En encodant cette impossibilité dans une seule pièce, on empêche ses pavages de se répéter dans trois directions indépendantes.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Une période de rang trois du pavage donnerait une période verticale de la grille de mots encodée par la tuile.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Coder une grille de mots par plusieurs équations de pavage avec une inconnue commune. — ancrage : « Des équations de pavage ayant **le même** ensemble de translations encodent la grille. »
- **Hypothèse qui rend l’outil applicable** — La descente suppose la règle des mots sur les droites entières et la non-constance de chaque colonne. — ancrage : « La grille de départ doit satisfaire la règle des mots sur toutes les droites à pente et ordonnée à l’origine entières, et chacune de ses colonnes doit être non constante. »
- **Forme d’obstacle levé** — Exclure toute période verticale positive par une descente qui préserve les contraintes. — ancrage : « Une fois les colonnes décalées convenablement, ne retenir qu’une ligne sur $p$ conserve les conditions et produit une période divisée par $p$, ce qui contredit la minimalité. »
- **Ce que l’outil ne donne pas** — L’obstruction porte sur une périodicité de rang trois.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montre le manuscrit

Peut-on toujours couvrir l’espace en répétant périodiquement un motif dès qu’une tuile sait le couvrir par translations ? Le seul manuscrit de la famille, M1, construit un ensemble fini non vide $T$ de points de $\mathbb Z^3$. Il existe un ensemble de translations $A$ tel que chaque point s’écrit **exactement une fois** comme $a+t$, avec $a\in A$ et $t\in T$. Pourtant, pour **tout** ensemble $A$ réalisant ce pavage, aucun sous-groupe d’indice fini de $\mathbb Z^3$ ne préserve $A$. En remplaçant chaque point de la même tuile par un cube unité fermé, on obtient un pavage de $\mathbb R^3$ à des ensembles de mesure nulle près. Même en autorisant toutes les translations réelles, aucun pavage ainsi obtenu n’a un réseau de périodes de rang trois. Le théorème laisse possible une périodicité partielle. La dimension minimale annoncée concerne le problème discret. [M1, p. 1–2, théorème 1.1 et introduction, p. 25, fin de la preuve.] [Manuscrit M1, OpenAI, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf)

La construction part d’une grille à $p^2$ colonnes et une infinité de lignes, pour un premier $p>200$. Sur toute droite de pente entière et d’ordonnée à l’origine entière, le mot lu doit appartenir à une liste finie. Le dernier chiffre non nul en base $p$ de l’indice de ligne, avec la valeur 1 à l’indice 0, fournit une solution dont chaque colonne varie. Pour toute solution à colonnes non constantes, une période verticale positive hypothétique serait divisible par $p$. Une fois les colonnes décalées convenablement, ne retenir qu’une ligne sur $p$ conserve les conditions et produit une période divisée par $p$, ce qui contredit la minimalité. Des équations de pavage ayant **le même** ensemble de translations encodent la grille. Leur empilement donne une seule tuile, puis une construction géométrique oblige les centres des pièces d’un éventuel pavage périodique réel à se placer sur une même grille translatée. Le résultat porte sur une tuile construite. Ses données finies sont sélectionnables par recherche exhaustive, sans estimation pratique de leur taille. [M1, p. 3, définition 2.1, p. 5–6, proposition 2.4 et lemme 2.5, p. 19–20, théorème 5.2 et proposition 6.2, p. 23–26, lemme 7.4, proposition 7.5 et remarque 7.6.]

## Le pas commun avec CYC-0030

**Dans M1.** Le lemme 3.1 encode une égalité entre voisins. Sous l’hypothèse qu’il existe exactement un point du graphe $A$ au-dessus de chaque entrée $b$, on peut choisir une tuile qui pave avec $A$ exactement lorsque la sortie choisie prend la même valeur en $b$ et en $b-\sigma$, pour toute entrée $b$. Une partie de la tuile couvre toutes les valeurs sauf la sortie en $b$. L’autre apporte la sortie en $b-\sigma$, qui doit donc remplir la place libre. Appliquée aux générateurs d’un sous-groupe, cette égalité rend la sortie constante sur chaque classe modulo ce sous-groupe. [M1, p. 8, équation (3.3), p. 9, lemme 3.1 et son application.]

**Dans le laboratoire.** Le détecteur reçoit des clauses dont les variables du tore ont été renommées. Dans le noyau de sa matrice binaire, la somme des équations d’une couche sur une orbite de longueur impaire annule la coordonnée de l’ancre. Il reste l’égalité des bits aux deux extrémités de chaque pas conservé. Si ces pas engendrent $U$, les bits sont donc égaux sur chaque classe $z+U$. Le cycle prouve aussi la réciproque utile au détecteur en prolongeant par zéro l’indicatrice de chaque classe. Deux classes distinctes peuvent ainsi être distinguées dans le noyau. [Démonstration de CYC-0030, §5 et §8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md) · [Résultat C-260](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-260)

**Transfert et contrôle.** On peut traduire cette étape du détecteur en un petit pavage exact. Soit $H$ le tore fini et $h:H\to\mathbb F_2$ un marquage par des bits. Dans $H\times\mathbb F_2$, prendre le graphe de $h$ pour ensemble de translations et les deux points $(0,1),(s,0)$ pour tuile de pas $s$. Au-dessus de $z$, les deux valeurs couvertes sont $1+h(z)$ et $h(z-s)$, calculées modulo deux. Chacune des deux valeurs possibles apparaît exactement une fois **si et seulement si** $h(z-s)=h(z)$. Cette version binaire du lemme rend le critère d’orbites du cycle vérifiable indépendamment du codage de ses clauses.

Sur le tore $3\times3$, l’énumération des 512 marquages par couverture effective donne 8 graphes qui pavent pour le seul pas horizontal et 2 qui pavent à la fois pour les pas horizontal et vertical. Ce sont les $2^3$ choix d’un bit par ligne, puis les deux choix d’un bit commun. Sur les pas publiés du témoin $11\times11$ de CYC-0030, un parcours des 121 points retrouve **11 classes de 11** avec les huit pas horizontaux et **une classe de 121** quand on rétablit les deux pas verticaux. Le premier $p>200$ de M1 intervient dans la règle arithmétique de la grille infinie. Les deux contrôles finis utilisent seulement l’égalité entre voisins. [Pas et résultats du témoin du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json)

**Verdict.** M1 fournit une représentation exacte et testable de l’étape de CYC-0030 qui réunit les points par translations. La découverte des pas depuis les clauses et la certification des retraits restent justifiées par la preuve du laboratoire. Aucune nouvelle borne de décision pour SAT n’en découle. [Rapport de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

## Portée de la vérification

Le PDF compte 26 pages et son empreinte d’objet correspond au catalogue figé. Lecture ciblée du texte paginé et contrôle visuel à 200 ppp de passages des pages 1, 5, 6, 9, 19, 20 et 25. La contre-lecture a porté sur l’unicité de couverture, la distinction entre une période et trois périodes indépendantes, l’ensemble commun de translations et les deux sens de l’égalité transposée. Les calculs finis ci-dessus ont été exécutés pour cette fiche. La construction intégrale de la tuile et la chaîne DIMACS du laboratoire n’ont pas été rejouées. L’index Lean officiel répertorie la déclaration `OAI.PeriodicTilingThree.periodic_tiling_counterexample_and_minimality`. Cette lecture n’établit aucun reçu de compilation et ne reproduit pas la formalisation. Les trois passes sont celles d’un seul lecteur, sans audit indépendant. [Comparateur Lean référencé dans l’index](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/PeriodicTilingThree.json)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-translational-tile-with-no-fully-periodic-tiling-in-dimension-three-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Siddhartha Bhattacharya, *Periodicity and decidability of tilings of Z²* | 2020 | M1, réf. 1. Le théorème 1.1 garantit un pavage périodique en dimension deux. Il intervient dans la minimalité de la dimension du contre-exemple discret. | à verser |
| Rachel Greenfeld et Terence Tao, *The structure of translational tilings in Zᵈ* | 2021 | M1, réf. 3. Les théorèmes 1.3(i) et 1.5 précisent la périodicité disponible en dimension deux, dans la discussion de la dimension minimale. | à verser |
| Rachel Greenfeld et Terence Tao, *Undecidable translational tilings with only two tiles, or one nonabelian tile* | 2023 | M1, réf. 4. Les §§ 3–8 et le lemme 9.3 donnent les antécédents du codage, de la consolidation des équations et de la rigidification. | à verser |
| Rachel Greenfeld et Terence Tao, *A counterexample to the periodic tiling conjecture* | 2024 | M1, réf. 5. M1 reprend le principe du codage d’une grille, de l’empilement en une tuile et du contrôle des translations réelles, en conservant ici un facteur fini cyclique. | à verser |
| Rachel Greenfeld et Terence Tao, *Undecidability of translational monotilings* | 2025 | M1, réf. 6. La définition 4.5 et le § 4.2 fournissent la règle à deux chiffres et la descente par changement d’échelle du § 2. | à verser |
| Tom Meyerovitch, Shrey Sanadhya et Yaar Solomon, *A note on reduction of tiling problems* | 2025 | M1, réf. 8. Le théorème 1.1 et le corollaire 1.2 motivent le passage du quotient cyclique au réseau. M1 en donne une réalisation rigide au § 7. | à verser |
| Donald J. Newman, *Tesselation of integers* | 1977 | M1, réf. 9. La preuve du théorème 2 exclut un contre-exemple discret en dimension un et entre ainsi dans la minimalité de la dimension. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-155/README.md`](../../../fiches/openai-math-155/README.md)
