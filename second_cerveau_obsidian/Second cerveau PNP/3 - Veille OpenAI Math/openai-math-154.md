---
aliases:
  - "Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-154/README.md"
---

# Famille 154 · Ce que les paires laissent invisible dans une moyenne multiple

Statut — Appui explicatif au témoin fini de CYC-0032.  
Relevé — 2026-11-28  
Mots-clés — moyennes ergodiques, mélange, corrélation triple, marginales, cercle signé  
Concepts — comptage, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Quand plusieurs observations d’une même trajectoire sont faites à des vitesses différentes, comment savoir si leur fréquence de coïncidence se stabilise pour presque tout point de départ ?** Dans les quatre textes, la dynamique est inversible, préserve la probabilité et mélange les événements éloignés dans le temps. Pour les observations bornées et les vitesses couvertes par chaque texte, la moyenne le long de presque toute trajectoire tend vers le produit des moyennes des observations. Pour passer de quatre observations à un nombre quelconque de pentes consécutives, le premier texte choisit une corrélation non nulle portant sur le moins de coordonnées possible.

**Comment construire une loi à trois signes dont toutes les marges par paires sont uniformes mais dont le produit est fixé ?** Conditionner trois signes indépendants équilibrés à avoir pour produit +1. Chaque paire conserve ses quatre valeurs équiprobables et sa connaissance détermine le troisième signe.

**Qu’apporte une corrélation triple au témoin des deux cercles signés ?** Les comptes simples et doubles sont identiques dans les deux instances. Une différence dans l’intersection de trois événements interdits change l’inclusion-exclusion et le verdict final.

## En mots simples

Deux observations faites très loin l’une de l’autre peuvent devenir indépendantes. Cette information sur les paires laisse encore la possibilité d’un lien entre trois observations ou davantage. On suppose que la fréquence des coïncidences ne tend pas vers le produit des fréquences individuelles et on cherche le plus petit groupe qui porterait un tel écart. Dans le système étudié, les contraintes sur ce groupe permettent d’écarter cette possibilité.

## Ce qui a débloqué

- **Familles** — décomposition, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — M1 teste l’échec de la convergence par une corrélation de support minimal. M3 et M4 contrôlent d’abord les oscillations de moyennes à trois vitesses avant d’en identifier la limite.
- **Sphère d’accueil** — analyse
- **Outil** — Isoler une corrélation centrée non nulle de support minimal dans M1. — ancrage : « La preuve reprend le dispositif de M2 et choisit une corrélation non nulle portant sur le moins de coordonnées possible. »
- **Hypothèse qui rend l’outil applicable** — Partir d’une dynamique inversible qui préserve la probabilité et satisfait l’hypothèse de mélange. — ancrage : « Dans les quatre textes, la dynamique est inversible, préserve la probabilité et mélange les événements éloignés dans le temps. »
- **Forme d’obstacle levé** — Exploiter l’accord des marginales plus petites que le premier groupe où une corrélation apparaît. — ancrage : « Si la première corrélation centrée non nulle a un support de taille $k$, les tests de moins de $k$ coordonnées ne voient que le produit des moyennes. »
- **Ce que l’outil ne donne pas** — Sur le témoin fini, la sélection des trois événements à tester requiert un argument supplémentaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats des manuscrits

On part d'un état $x$ et l'on observe plusieurs fois la même évolution $T$, à des vitesses entières $a_1,\ldots,a_d$. Si chaque observation est un voyant, le produit de leurs indicatrices vaut un exactement lorsqu'ils s'allument tous. La moyenne mesure la fréquence de cette coïncidence le long d'une orbite. Le mélange signifie que, pour tous événements mesurables $A,B$, la probabilité $\mu(A\cap T^{-r}B)$ tend vers $\mu(A)\mu(B)$ lorsque $|r|$ tend vers l'infini. Les quatre textes supposent que $T$ est inversible, bimesurable et préserve la probabilité $\mu$. Pour les pentes précisées ci-dessous et chaque choix fixé de fonctions mesurables bornées $f_j$, ils annoncent

$$
\frac1N\sum_{k=1}^N\prod_{j=1}^d f_j(T^{a_jk}x)
\longrightarrow \prod_{j=1}^d\int_X f_j\,d\mu
\qquad\text{pour }\mu\text{-presque tout }x.
$$

La convergence porte sur tous les entiers positifs $N$ tendant vers l'infini. L'ensemble exceptionnel peut dépendre des observations fixées. $N$ compte les instants de la moyenne. L'hypothèse de mélange ne prescrit aucune vitesse.

| Manuscrit | Énoncé et rôle dans la famille |
|---|---|
| M1 | Pour tout entier fixé $d\ge2$, on prend les pentes consécutives $a_j=j$, sur un espace de probabilité quelconque. La preuve reprend le dispositif de M2 et choisit une corrélation non nulle portant sur le moins de coordonnées possible. Elle invoque notamment un manuscrit compagnon sur le mélange d'ordre supérieur. [M1, p. 1, théorème 1.1 et p. 2, § 1.1–1.2]. [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/multiple-ergodic-averages.pdf) |
| M2 | Pour quatre fonctions, les pentes sont exactement $1,2,3,4$. Le texte étudie comment une longueur de moyenne choisie d'après l'état initial peut modifier une loi conjointe tout en préservant certaines marginales. [M2, p. 1, théorème 1.1 et p. 2–3, discussion du choix des longueurs]. [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-convergence-of-fourfold-ergodic-averages-for-mixing-transformations-October-4-2026/fourfold-ergodic-averages.pdf) |
| M3 | Pour trois fonctions à valeurs complexes, tout triplet de pentes entières deux à deux distinctes et non nulles convient, même avec des signes différents. L'ensemble exceptionnel peut dépendre des pentes et des fonctions. L'extension de l'estimation d'oscillation autorise des constantes dépendant des pentes fixées. [M3, p. 1, théorème 1.1 et p. 3, § 2.1]. [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triple-ergodic-averages-with-distinct-integer-slopes-October-4-2026/triple-ergodic-distinct-slopes.pdf) |
| M4 | Pour trois fonctions à valeurs complexes et les pentes $1,2,3$, le même produit d'intégrales donne la limite. Ce cas fournit la construction analytique que M3 adapte. M4 étend à des entrées variant selon la profondeur une estimation locale issue d'un autre manuscrit consacré à la transformée de Hilbert trilinéaire. [M4, p. 2, théorème 1.1 et paragraphe suivant]. [PDF M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-convergence-of-triple-ergodic-averages-for-mixing-transformations-October-4-2026/pointwise-triple-ergodic-averages-mixing-transformations.pdf) |

## Comment une information triple échappe aux paires

**Dans les manuscrits.** M2 donne un modèle fini. Pour trois signes indépendants et équilibrés, fixer leur produit à $+1$ laisse à chaque paire ses quatre possibilités équiprobables, alors que le troisième signe est entièrement déterminé par les deux autres. M1 décompose chaque test en sa moyenne et une partie centrée. Si la première corrélation centrée non nulle a un support de taille $k$, les tests de moins de $k$ coordonnées ne voient que le produit des moyennes. Dans le cadre précis du lemme, il s'agit des listes spatiales admissibles, conditionnellement aux paramètres distaux, avec $k\ge4$ dans l'argument par contradiction. [M2, p. 3, premier paragraphe] [M1, p. 14, équation (5.1) et p. 15, lemme 5.1].

**Dans le laboratoire.** CYC-0032 fournit deux formules U et S sur le même cercle de six lampes. Parmi les 20 mots admis par le cercle, les nombres de mots qui violent une clause ou une paire de clauses sont exactement les mêmes dans les deux formules. Les clauses 6, 7 et 8 forment le seul triangle d'intersections deux à deux non vides. La preuve locale compte leurs violations simultanées par lecture du cercle. [Démonstration et témoins, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert et calcul.** Prenons pour coordonnées les trois bits qui indiquent si les clauses 6, 7 et 8 échouent. J'ai énuméré les 64 mots de six bits, gardé ceux qui évitent trois bits égaux consécutifs sur le cercle, puis classé chacun suivant ses trois violations.

| Motif des violations (6, 7, 8) | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nombre dans U | 13 | 1 | 4 | 0 | 1 | 0 | 0 | 1 |
| Nombre dans S | 14 | 0 | 3 | 1 | 0 | 1 | 1 | 0 |
| Différence S moins U | +1 | −1 | −1 | +1 | −1 | +1 | +1 | −1 |

Pour comparer une paire, on fixe ses deux bits et on somme sur le troisième. Les deux écarts sont toujours opposés. C'est la même direction de variation que dans le modèle de signes de M2. Les distributions de départ peuvent ici être inégales sur les huit cases. Le mot `001101` est seul dans la case 111 de U, vide dans S. Avec 29 violations simples et 10 intersections doubles comptées avec multiplicité, le nombre de solutions vaut $20-29+10-1=0$ dans U et $20-29+10-0=1$ dans S. Le mot survivant de S est `001001`. [Calcul local publié, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** Le modèle de M2 explique exactement pourquoi toutes les paires peuvent manquer l'écart décisif du cycle 32. Le graphe du laboratoire désigne le trio à tester et son compteur fournit la valeur exacte. Les théorèmes de convergence ne fournissent ni cette sélection ni un délai pour décider SAT. Même la rotation naturelle du cercle fini revient à l'identité après six pas et ne satisfait pas l'hypothèse de mélange pour un événement de probabilité strictement comprise entre zéro et un.

**Contrôles.** Lecture ciblée des textes paginés des quatre manuscrits à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Vérification visuelle à 200 ppp des pages PDF 1 et 15 de M1, 1 et 3 de M2, 1 de M3 et 2 de M4. La contre-lecture a porté sur les signes et la distinction entre pentes consécutives et pentes quelconques, sur l'ordre des quantificateurs et sur les marginales de la table finie. Aucun des quatre titres n'a été repéré dans l'index Lean fourni. La relecture et l'énumération ont été effectuées par un seul lecteur. Les preuves analytiques et leurs dépendances externes n'ont pas fait l'objet d'un audit indépendant ni d'une compilation locale.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-Multiple-Ergodic-Averages-for-Mixing-Transformations-October-4-2026/multiple-ergodic-averages.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-convergence-of-fourfold-ergodic-averages-for-mixing-transformations-October-4-2026/fourfold-ergodic-averages.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triple-ergodic-averages-with-distinct-integer-slopes-October-4-2026/triple-ergodic-distinct-slopes.pdf) et [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pointwise-convergence-of-triple-ergodic-averages-for-mixing-transformations-October-4-2026/pointwise-triple-ergodic-averages-mixing-transformations.pdf) et les passages des manuscrits qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Pointwise convergence of fourfold ergodic averages for mixing transformations* | 2026 | M1, réf. 12. M1 reprend de M2 les couplages à longueur choisie, les trois groupes de coordonnées, la saturation et l’estimation de tenseurs, puis traite un nombre arbitraire de pentes consécutives. | [Famille 154](#résultats-des-manuscrits) |
| OpenAI, *Rokhlin’s multiple-mixing problem for one transformation* | 2026 | M1, réf. 13. Le théorème 1.1 est invoqué par M1 et M2 pour déduire du mélange ordinaire les limites à tout ordre fini. | [[3 - Veille OpenAI Math/openai-math-145\|Famille 145]] |
| OpenAI, *Triple ergodic averages with distinct integer slopes* | 2026 | M1, réf. 14. M1 utilise de M3 la proposition 3.5 et les lemmes 3.6 et 3.9 pour contrôler les moyennes triples lissées et approcher les moyennes sur des intervalles. | [Famille 154](#résultats-des-manuscrits) |
| W. Huang, S. Shao et X. Ye, *Pointwise convergence of multiple ergodic averages and strictly ergodic models* | 2019 | M2, réf. 12. Le théorème C assure la convergence ponctuelle sur les composantes ergodiques distales dans la proposition 2.2 de M2, reprise par M1. | à verser |
| A. Jamneshan, *An uncountable Furstenberg–Zimmer structure theory—Corrigendum* | 2026 | M2, réf. 14. Le théorème 2.5 rectifie précisément la condition sur les modules utilisée aux §§ 2 de M1 et M2. | à verser |
| OpenAI, *An L³ bound for the trilinear Hilbert transform* | 2026 | M2, réf. 20. M4 étend les formes locales de ce manuscrit à des entrées variables en profondeur. M3 en adapte les estimations à d’autres pentes et l’annexe A de M2 les reprend. | [[3 - Veille OpenAI Math/openai-math-086\|Famille 86]] |
| OpenAI, *Pointwise convergence of triple ergodic averages for mixing transformations* | 2026 | M2, réf. 21. La proposition 2.2 de M4 est le point de départ de l’oscillation utilisée dans l’annexe A de M2 et adaptée à d’autres pentes dans M3. | [Famille 154](#résultats-des-manuscrits) |
| J. Leng, A. Sah et M. Sawhney, *Quasipolynomial bounds on the inverse theorem for the Gowers Uˢ⁺¹[N]-norm* | 2024 | M3, réf. LSS. Le théorème inverse sert à détecter les cartes quadratiques dans la preuve locale reprise du compagnon analytique par M3 et M4. | à verser |

[Tableau complet des 26 travaux](../../../laboratoire/02_LITERATURE/openai-math-154-travaux-anterieurs.md)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-154/README.md`](../../../fiches/openai-math-154/README.md)
