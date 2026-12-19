# Le schéma de la preuve de Riemann appliqué aux neuf blocages · premier jet (2 décembre 2026)

## Questions et réponses

**Quel ingrédient manque à chaque blocage du carnet, et dans quel cadre est-il gratuit ?** La grille ci-dessous le donne pour les neuf fiches de blocage, d'après dix premiers jets d'agents Opus en contexte neuf. Chaque ligne nomme le cas modèle déjà résolu, le point où l'analogue de son ingrédient casse, et l'outil qui l'a fabriqué ailleurs.

**Des blocages différents manquent-ils du même ingrédient ?** Oui, trois lignes communes ressortent : l'élimination de Gauss sur les parités (quatre blocages), le comptage inductif (deux blocages), et la reprise par Fourier d'une preuve combinatoire liée à un cadre restreint (deux ou trois blocages).

## Le schéma

Dans la preuve de l'hypothèse de Riemann d'Alpöge et Claude, on recule jusqu'à une route abandonnée (Stepanov et Bombieri). On reprouve ensuite le cas facile, les corps finis, par une preuve transportable. Enfin, on attaque le point de blocage nommé : la multiplicité sur les entiers, fabriquée par des relèvements thêta itérés. Fiche : `fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md`. Le catalogue (`jets/00-…`) trouve 13 cas historiques de ce schéma. Sa règle pratique : on garde le squelette et on change l'outil. Ce qui se transporte : le comptage de dimensions contre le degré, le signe, la positivité, une quantité monotone, Fourier. Ce qui ne se transporte pas : Frobenius, la cohomologie, un module premier, la monotonie d'un circuit.

## La grille

| Blocage (jet) | Ingrédient manquant, ou point de rupture | Cadre où il est gratuit (cas modèle) | Outils qui l'ont fabriqué ailleurs | Proposition la moins coûteuse |
|---|---|---|---|---|
| Longueur 49 (`01`) | pseudo-aléa des coefficients de haut degré de la table, contre des tests qui calculent la forme normale algébrique | AC⁰ : un masque de degré d rend la table indépendante à petite échelle | indépendance bornée (Braverman, Tal) ; s'arrête à AC⁰[⊕] (Golovnev et al.) | décider si θₙ dépasse 1/4 par comptage de circuits |
| Seuil de magnification (`02`) | un langage à la fois complet (pour le ralentissement par alternances) et creux (pour la magnification), que Mahaney rend incompatibles | calcul uniforme à petit espace : borne n^1,80 pour SAT, maximum de la méthode (Buss et Williams) | magnification de Chen, Jin et Williams ; matrices distinctives d'Atserias et Müller (prépublication) | trouver le premier pas des alternances qui casse pour un langage creux avec conseil |
| Somme signée (`03`) | passer des circuits tirés porte par porte aux fonctions comptées une fois ; additivité de la taille sur une somme directe | circuits réversibles aléatoires : un trou spectral donne l'indépendance huit à huit | trou spectral (Gowers ; Gay et al.) ; mise au carré et lemme XOR (analogue du signe et du Parseval de la preuve de Riemann) | comparer le biais sous les deux mesures à n = M = 4 et 5 |
| Toute longueur (`04`) | la devinette doit tenir dans l'entrée ; la nôtre devine un circuit entier | hiérarchie non déterministe à chaque longueur (Fortnow et Santhanam) ; réfuteur avec oracle NP (Chen, Lyu, Williams) | réfuteur ; évitement d'image (Korten, Li) ; comptage inductif | remplacer la hiérarchie retardée par le réfuteur dans le maillon de C-427 |
| Recouvrements (`05`) | conditionnement par produits d'indicatrices, contre un monde fictif cohérent localement | largeur arborescente bornée : Sherali–Adams exact au niveau de la largeur | crible Λ² de Selberg, dont le certificat Q_d aurait la forme `[Inférence]`, limité par le problème de parité ; matrices de Kikuchi | taille minimale d'une paire de formules aux mêmes comptes d'ordre k, l'une satisfaisable, l'autre non |
| Indiscernables (`06`) | le pivot de Gauss dans la caractéristique de la charge, plutôt que les noms | formules de Tseitin signées : largeur = largeur arborescente (gendarmes et voleur) | jeu des gendarmes et du voleur ; résolution linéaire dépendante de la caractéristique (Pang) | mesurer la largeur de réfutation des grilles signées avec les programmes du cycle 80 |
| Partie multilinéaire (`07`) | une graduation multiplicative, une multiplicité : l'algèbre des fonctions sur le cube n'a aucune dérivation, comme ℤ | formules multilinéaires (Raz) ; cadre syntaxique de Strassen | chaîne « juste à l'ordre m » C − f ∈ I^m, analogue proposé de la chaîne thêta `[Inférence]` | plus petite multiplicité m(n) que tolère la borne d'OpenAI pour VP ≠ VNP |
| Point d'appui (`08`) | conserver l'influence quand on identifie des entrées (mineurs 2-à-1) | cas ordonné : preuve combinatoire liée à la monotonie, **reprise par Fourier** pour toute fonction (Banakh et Michno, lemme 3.6) | analyse de Fourier sous loi raisonnable ; conjecture « Rich 2-to-1 » | tester les hypothèses du lemme 3.6 sur le cas nº 16 |
| Témoin par oracle (`09`) | un certificat de minimalité sans oracle | NL/poly = UL/poly : poids isolants et comptage inductif (Reinhardt et Allender) | oracle NP, adversaire de S₂ (Chen–Hirahara–Ren, Li), comptage inductif, somme algébrique | transporter Reinhardt–Allender à l'échelle exponentielle |

## Les lignes communes `[Inférence]`

1. **L'élimination de Gauss sur les parités.** C'est le pivot des indiscernables. Les fausses solutions de Grigoriev et Schoenebeck le montrent pour les recouvrements. La classe AC⁰[⊕] arrête la longueur 49, et la magnification la rencontre aussi par Golovnev et al. Un outil qui « voit » l'algèbre linéaire sur 𝔽₂ sans la casser servirait jusqu'à quatre blocages.
2. **Le comptage inductif (Immerman–Szelepcsényi).** Il apparaît dans « toute longueur » et dans « témoin par oracle », appliqué à la même hypothèse H_c du cycle 66.
3. **La reprise par Fourier d'une preuve liée à un cadre restreint.** Le point d'appui en donne un exemple publié : une preuve liée à la monotonie, reprise par Fourier pour toute fonction. C'est l'étape 2 du schéma. La somme signée et la longueur 49 cherchent le même genre de reprise.

## Limites

- Premier jet. La plupart des sources externes ne sont lues qu'en résumé ou citées de mémoire ; chaque jet liste ses points à vérifier.
- Les identifications les plus frappantes sont des inférences d'agents, non relues par un contexte distinct : le crible de Selberg, l'absence de dérivation sur le cube, la chaîne I^m, le pivot.
- Le jet `08` contient un calcul non audité : 195 des 1 046 symétries du cas nº 16 en arité 5 ne sont pas unates. Il doit être refait par un second code.
- Recouvrement avec l'évaluation : les jets `05` et `06` touchent la question B25 (sommes de carrés contre parités). La direction connaît les questions. Ces textes ne sont pas indexés.
- Coût mesuré : 1 609 340 tokens pour les dix agents.

## Pièces

`jets/00` à `jets/09`, et les trois scripts du jet `08`. Le tout est en lecture seule ; les empreintes SHA-256 sont dans `EMPREINTES.txt`.

## Erratum de citation (4 décembre 2026)

Les jets sont scellés et ne sont pas modifiés. Dans `jets/03-somme-signee.md` (B4 et liste des sources), « Savický (1987) » est une année fautive : le résultat cité paraît en résumé étendu au MFCS 1988 (LNCS 324) puis dans *Discrete Mathematics* 83 (1990) ; notice BIB-07339, où « Savický 1987 » reste une clé pour retrouver la citation. Relevé par le chantier des citations sans ligne (`.chantiers/2026-12-04-manquantes/rapport-5-noms-b.md`).
