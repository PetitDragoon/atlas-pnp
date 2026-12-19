---
aliases:
  - "Famille 285 · Ce qu’un masque affine peut cacher à une mesure de variance"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-285/README.md"
---

# Famille 285 · Ce qu’un masque affine peut cacher à une mesure de variance

Statut — Appui local au cycle CYC-0009 par les lemmes de Fourier de M1 et M2.  
Relevé — 2026-11-28  
Mots-clés — Baum–Connes, Kadison–Kaplansky, trace canonique, masque affine, variance, parité  
Concepts — affine, uniforme, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Comment montrer qu’une classe d’opérateurs échappe à une correspondance quand on ne peut pas essayer toutes les classes de départ ?** La trace est rationnelle sur toute l’image de la correspondance réduite. Une projection dont la trace est irrationnelle fournit donc un témoin hors de l’image.

**Comment une projection de trace irrationnelle réfute-t-elle la surjectivité de l’assemblage réduit ?** Pour le groupe construit, sa classe en K₀ ne peut appartenir à l’image, où la trace canonique est rationnelle. Le résultat porte sur l’assemblage sans coefficients.

**Que mesure la variance des signes masqués aux huit adresses de CYC-0009 ?** Un bit constant rend chaque signe centré, et la pente affine rend nulle la corrélation de deux adresses distinctes. Une mesure de variance ne voit donc pas les dépendances d’ordre supérieur.

## En mots simples

Une correspondance associe des objets géométriques à des classes d’opérateurs. Pour savoir si elle les atteint toutes, on cherche une mesure qui prend des valeurs imposées sur son image. Une construction donne une projection dont la mesure a un développement où deux chiffres non nuls successifs sont séparés par des plages de zéros de plus en plus longues. Sa valeur est irrationnelle alors que toute classe atteinte a une valeur rationnelle. Dans l’autre sens, un second exemple donne une classe géométrique qui disparaît au passage.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Tester l’assemblage réduit par des classes et des traces explicites. M1 détecte un noyau, M2 construit une projection non triviale et M3 sépare une classe de l’image.
- **Sphère d’accueil** — algèbre, analyse
- **Outil** — Calculer la trace par une somme de probabilités dont le développement n’est pas périodique. — ancrage : « La trace vaut $\sum_{i\ge1}p^{-k_i}$, dont les chiffres 1 ont des écarts qui tendent vers l’infini en base $p$. Ce développement ne devient jamais périodique. »
- **Hypothèse qui rend l’outil applicable** — Sur l’image de l’assemblage réduit en degré zéro, la trace est nécessairement rationnelle. — ancrage : « Pour tout groupe discret dénombrable, la trace de toute classe dans l’image de l’assemblage réduit en degré zéro est rationnelle. »
- **Forme d’obstacle levé** — Il fallait exhiber une classe que l’assemblage réduit ne peut atteindre. — ancrage : « M3 construit une classe d’opérateurs que l’application n’atteint jamais. »
- **Ce que l’outil ne donne pas** — La présentation finie du groupe du premier contre-exemple reste ouverte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les trois résultats

L’application d’assemblage de Baum–Connes associe une classe géométrique d’un groupe à une classe d’opérateurs. La conjecture prédit que cette correspondance est bijective. M1 construit une classe que l’application envoie sur zéro. M3 construit une classe d’opérateurs que l’application n’atteint jamais. M2 répond à une question apparentée sur les projections, ces opérateurs égaux à leur carré et à leur adjoint. Les trois constructions portent sur des groupes discrets de type fini. Le nombre de générateurs ne joue pas le rôle d’une longueur d’entrée algorithmique.

**M1 · Une classe perdue.** Il existe un groupe sans torsion $G_{\mathrm{inj}}$, une inclusion $i$ de $\mathbb Z^2$ dans ce groupe et une classe de cohomologie entière de degré deux dont la restriction vaut 1 sur le tore orienté. Elle détecte la classe de Dirac du tore transportée dans $K_0(BG_{\mathrm{inj}})$, qui est donc d’ordre infini. Pourtant le générateur de Bott de rang zéro a une image nulle dans $K_0(C_r^*G_{\mathrm{inj}})$. L’assemblage réduit à coefficients triviaux tue ainsi la classe de Dirac, même après rationalisation. L’assemblage maximal détecte encore cette classe. Le théorème laisse ouverte la présentation finie du groupe construit. [M1, p. 1, théorème 1.1 et p. 2, §1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf)

**M2 · Une projection entre zéro et l’identité.** Pour un groupe sans torsion $G_{\mathrm{proj}}$, le manuscrit construit dans l’algèbre réduite une projection scalaire $e$ dont la trace canonique vérifie $0<\tau(e)<1/2$. Les traces de zéro et de l’identité valent respectivement 0 et 1. L’étape intermédiaire isole une bande spectrale dans une matrice finie sur l’algèbre de groupe, puis une compression après produit libre fournit la projection scalaire. La présentation graphique est infinie et le manuscrit ne donne aucune borne utile sur la taille des paramètres. [M2, p. 2, théorème 1.1, p. 4, proposition 2.2 et p. 6, théorème 3.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf)

**M3 · Une classe hors de l’image.** Pour tout groupe discret dénombrable, la trace de toute classe dans l’image de l’assemblage réduit en degré zéro est rationnelle. Le manuscrit construit un groupe $G_{\mathrm{sur}}$ et une projection de trace irrationnelle. Cette fois le théorème ne requiert pas l’absence de torsion. Le calcul repose sur des codes sur un corps à $p>2$ éléments, avec $p$ premier. Sur une copie donnée de dimension de code $k_i$, chaque mot autorisé a la probabilité $p^{-k_i}$. Les événements pertinents au sommet identité sont mutuellement exclusifs. La trace vaut $\sum_{i\ge1}p^{-k_i}$, dont les chiffres 1 ont des écarts qui tendent vers l’infini en base $p$. Ce développement ne devient jamais périodique. [M3, p. 2, théorèmes 1.1 et 1.2, p. 14–15, lemme 4.4 et remarque 4.5, p. 21–22, proposition 6.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Irrational-Trace-Counterexample-to-Reduced-Baum-Connes-September-23-2026/paper.pdf)

## Une mesure sur les huit adresses du cycle 9

**Fait du laboratoire.** À 44 entrées et avec un budget intérieur d’une porte, le cycle applique à la table d’une fonction un masque affine uniforme indépendant. Un test extérieur fait le XOR de huit valeurs formant un cube de dimension trois. La parité est paire pour toutes les fonctions de ce budget, même masquées. Elle est impaire une fois sur deux pour une table uniforme. Sept portes XOR obtiennent donc un avantage de $1/2$. [Rapport CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Mécanisme des manuscrits.** Avant leurs constructions d’opérateurs, M1 et M2 calculent la variance d’une moyenne d’observations aux indices $a$, prises en $V+K_aU+o_a$. Après conditionnement, les vecteurs binaires $V$ et $U$ sont uniformes et indépendants, les $K_a$ sont linéaires et les décalages peuvent être fixés. Dans la preuve, l’orthogonalité des caractères binaires annule les termes croisés de fréquences différentes. Pour une fréquence non nulle $\zeta$, seuls restent ensemble les indices qui ont la même forme $\zeta K_a$. [M1, p. 18, lemme 3.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf) · [M2, p. 13–14, lemme 5.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf)

**Transfert.** Fixons une table booléenne $f$ quelconque et $q\ge1$ adresses distinctes $x$. Prenons $o_x=f(x)$, $K_xU=x\cdot U$ et $V$ le bit constant du masque. Pour la seule fréquence de sortie non nulle, les $K_x$ sont tous distincts. Plus explicitement, le signe du bit masqué $T(x)$ a une moyenne nulle grâce à $V$. Pour $x\ne y$, la moyenne du produit des deux signes s’annule aussi, car $(x+y)\cdot U$ est un bit équilibré. Les $q$ termes diagonaux valent 1. La moyenne des signes a donc une variance $1/q$, et la proportion de bits à 1, égale à la moitié de un moins cette moyenne, a une variance $1/(4q)$. Pour les huit adresses du cycle, on retrouve exactement la variance $1/32$ de huit bits indépendants. Cela explique comment la moyenne et la variance peuvent toutes deux coïncider avec celles d’une table uniforme malgré l’avantage du test de parité.

**Calcul de contrôle.** Sur ce cube, prenons la fonction à une porte $f(x)=x_1x_2$. L’énumération des 16 masques affines restreints au cube donne respectivement 4, 8 et 4 tables de poids 2, 4 et 6. Le poids moyen est 4. Pour la proportion de bits à 1, la variance vaut $(4\cdot 2^2+4\cdot 2^2)/(16\cdot 8^2)=1/32$. Les 256 tables uniformes donnent aussi $1/32$, mais 128 ont un poids impair. Le calcul concerne ces deux premiers moments et cette comparaison finie. La loi complète du poids peut différer et l’avantage asymptotique des tests au budget du cycle reste ouvert.

**Verdict.** Les lemmes de Fourier de M1 et M2 fournissent un contrôle exact de ce que mesure la variance sur les adresses du test du cycle 9. Les trois contre-exemples d’algèbres d’opérateurs ne fournissent ici aucune borne de complexité supplémentaire.

**Portée de la lecture.** Les trois manuscrits et leurs textes paginés ont été consultés dans la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Les pages PDF M1 1 et 18, M2 2 et 13, M3 2 et 14 ont aussi été examinées en image. La contre-lecture a porté sur le sens de l’assemblage, la torsion, les deux inégalités strictes de M2, et l’indépendance exigée du masque. Le calcul à 16 et 256 tables a été exécuté séparément des manuscrits. Aucun des trois titres n’a été retrouvé dans l’index de formalisation fourni. Cette lecture ciblée, par un seul lecteur, ne reproduit pas la totalité des preuves et ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient chaque travail. [M1, p. 83–85](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-Reduced-Baum-Connes-Injectivity-September-23-2026/paper.pdf>) et [M2, p. 74–76](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf>) et [M3, p. 22–23](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Irrational-Trace-Counterexample-to-Reduced-Baum-Connes-September-23-2026/paper.pdf>).

Le tableau retient 11 travaux décisifs. Le [relevé complet des 48 travaux](../../../laboratoire/02_LITERATURE/openai-math-285-assemblage-et-projections-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael F. Atiyah et Isadore M. Singer, [*The index of elliptic operators on compact manifolds*](<https://doi.org/10.1090/S0002-9904-1963-10957-X>) | 1963 | M1, réf. [3], p. 83. Calculer l’accouplement de la classe du tore avec la classe entière de degré deux. | à verser |
| Heath Emerson et Dan Hudson, [*Baum–Connes and the Fourier–Mukai transform*](<https://arxiv.org/abs/2001.06124v2>) | 2020 | M1, réf. [12], p. 83. Identifier l’image de la classe du tore au générateur de rang nul. | à verser |
| Bernhard Hanke et Thomas Schick, [*The strong Novikov conjecture for low degree cohomology*](<https://arxiv.org/abs/0705.2578v1>) | 2008 | M1, réf. [22], p. 2. Détecter par l’assemblage maximal la classe appariée à la cohomologie de degré deux. | à verser |
| Jens Kaad et Valerio Proietti, [*Index theory on the Miščenko bundle*](<https://arxiv.org/abs/1807.05757v2>) | 2022 | M1, réf. [26], p. 83. Comparer l’indice tordu sur le tore à la classe d’assemblage. | à verser |
| OpenAI, [*A torsion-free counterexample to the Kadison–Kaplansky projection conjecture*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Counterexample-to-the-Kadison-Kaplansky-Projection-Conjecture-September-23-2026/paper.pdf>) | 2026 | M1, réf. [32], p. 64. Reprendre le complexe de cônes et l’obstruction aux éléments d’ordre premier. | [[3 - Veille OpenAI Math/openai-math-285\|cette fiche de famille]] |
| Kenneth S. Brown, [*Lectures on the cohomology of groups*](<https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf>) | 2010 | M2, réf. [5], p. 37. Exclure la torsion par la résolution périodique d’un groupe cyclique d’ordre premier. | à verser |
| Wolfgang Lück, [*The relation between the Baum–Connes conjecture and the trace conjecture*](<https://doi.org/10.1007/s002220200215>) | 2002 | M2, réf. [26], p. 2. Contraindre à des entiers les traces des classes d’assemblage d’un groupe sans torsion. M3, réf. [20], p. 2. Imposer une trace rationnelle à toute classe de l’image, même en présence de torsion. | à verser |
| Damian Osajda, [*Small cancellation labellings of some infinite graphs and applications*](<https://doi.org/10.4310/ACTA.2020.v225.n1.a3>) | 2020 | M2, réf. [33], p. 25. Séparer les longs chemins étiquetés avec un alphabet fini. M3, réf. [22], p. 9–10. Obtenir les étiquettes et le plongement isométrique des expanseurs dans le groupe. | à verser |
| Michael Reed et Barry Simon, *Methods of Modern Mathematical Physics. I: Functional Analysis* | 1980 | M2, réf. [35], p. 6. Construire une projection spectrale par contour de résolvante et décomposition polaire. | à verser |
| Edgar N. Gilbert, [*A comparison of signalling alphabets*](<https://doi.org/10.1002/j.1538-7305.1952.tb01393.x>) | 1952 | M3, réf. [9], p. 12. Compter les codes qui satisfont à la fois les distances directe et duale requises. | à verser |
| Alexander Lubotzky, Ralph Phillips et Peter Sarnak, [*Ramanujan graphs*](<https://doi.org/10.1007/BF02126799>) | 1988 | M3, réf. [19], p. 9. Fournir des graphes réguliers de grande maille et d’écart spectral uniforme. | à verser |

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-blocage-indiscernables-seulement-sans-noms|Blocage · La paire indiscernable peut-elle viser autre chose que les procédés qui ignorent les noms ?]] (illustre, par la parité de huit adresses masquées, invisible à la variance mais lue par sept portes XOR, la fragilité d’une indiscernabilité locale décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-285/README.md`](../../../fiches/openai-math-285/README.md)
