# Schéma transportable · Le point d'appui qui grandit (cas nº 16)

Relevé — 2026-12-02 · Bibliothécaire. Fiche de blocage traitée : `fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`. Note de travail, non indexée, non auditée.

## Questions et réponses

**Le schéma de Stepanov a-t-il déjà un équivalent pour ce blocage ?** Oui, en partie. Le cas ordonné a d'abord été traité par un argument combinatoire qui dépend de la monotonie. Banakh et Michno (2026) l'ont reprouvé par l'analyse de Fourier, avec une preuve qui s'étend aux fonctions unates et aux seuils polynomiaux.

**Où cette preuve casse-t-elle ?** Quand on fusionne deux entrées, l'influence d'une entrée importante peut disparaître. Le lemme de préservation ne la garantit que pour une fusion par paires tirée au hasard, si l'influence totale reste petite. La dureté obtenue suppose en plus la conjecture « Rich 2-to-1 ».

**Le cas nº 16 entre-t-il dans les classes déjà traitées ?** Non. D'après un calcul de cette note, non audité, 195 de ses 1 046 symétries d'arité 5 ne sont pas unates. Les majorités cessent d'être des symétries à l'arité 9.

## Rappel du blocage

Le théorème 2.15 d'AHM exige une affectation fixante de taille bornée pour chaque symétrie pliée et idempotente de (A, OU₅). La taille mesurée vaut 3, 3, 4, 4, 5 aux arités 5 à 9.

**Calcul de cette note** (scripts voisins, non audités). Aux arités 3, 4 et 5, on compte 7, 56 et 1 046 symétries ; 7, 52 et 851 sont unates ; la seule symétrie invariante par permutation est la majorité, aux arités 3 et 5. La majorité n'est plus une symétrie à l'arité 9 : neuf lignes de A ont toutes leurs colonnes en minorité. Le seuil alterné échoue à l'arité 13. `[Inférence]` Les votes du cas nº 16 ne sont donc pas des majorités simples. Ils seraient plutôt des votes pondérés ou structurés.

## A · Routes abandonnées

1. **Arité essentielle bornée, ou juntes.** Austrin, Guruswami et Håstad (2017) prouvent la dureté de (2+ε)-SAT quand les symétries dépendent de peu d'entrées (état de l'art du carnet [lu]). Le théorème 2.15 d'AHM affaiblit cette exigence en affectation fixante. Sur le cas nº 16, la taille croît sur cinq arités, sans preuve d'insatisfaisabilité conservée : limite constatée, pas impossibilité démontrée.
2. **Choix multiple et choix en couches.** Le choix borné (BBKO, corollaire 5.12) a classé (R, NAE₄) au cycle 78. Le minion ST échappe au choix en couches (AHM, §1.2, via l'état de l'art [résumé seulement]) : limite démontrée pour ST. Pour le cas nº 16, aucun choix borné compatible avec les mineurs n'est connu.
3. **Approche analytique de la dichotomie des CSP.** Kun et Szegedy (STOC 2009) reformulent la conjecture de dichotomie par des opérations « résilientes », proches des influences [résumé seulement]. Brown-Cohen et Raghavendra (2016) suivent une voie voisine [résumé seulement]. Banakh et Michno jugent ces tentatives d'un « limited success » (§1, p. 6 [lu]). La dichotomie est venue de la voie algébrique (Bulatov, Zhuk). Tentative arrêtée, pas impossibilité.
4. **Dureté sous conjecture.** Brakensiek, Guruswami et Sandeep classent le cas ordonné sous la conjecture « Rich 2-to-1 » (BM, p. 3 [lu]). La famille 105 du carnet rapporte une prépublication d'OpenAI sur les jeux 2-à-1 à complétude parfaite. Or la version « Rich » en est un renforcement (BM, p. 15 [lu]) : elle n'est pas couverte. Route conditionnelle, non abandonnée.

## B · Cas modèles déjà résolus

| Cadre | Résultat | Source |
|---|---|---|
| Symétrique, avec ou sans négations | dichotomie complète | Brakensiek–Guruswami 2021, th. 2.16 ; Ficak–Kozik–Olšák–Stankiewicz 2019 (état de l'art [lu dans le carnet]) |
| Ordonné | dichotomie, la dureté sous « Rich 2-to-1 » | BGS 2021/2023, th. 1.1 (BM, p. 3 [lu]) |
| Seuils linéaires | dichotomie par le poids maximal normalisé | Banakh–Kozik 2024, th. 1.2 (BM, p. 5 [lu]) |
| Seuils polynomiaux à coefficients positifs | dichotomie par régularité | Michno 2025 (état de l'art [lu dans le carnet]) |
| Unate et seuils polynomiaux de degré borné | dureté si l'influence maximale reste ≥ δ, sous « Rich 2-to-1 » | Banakh–Michno 2026, th. 1.1 [lu] |
| Unate, sans conjecture | dichotomie annoncée | Brakensiek–Guruswami–Kozik–Ren, 26 novembre 2026 [résumé seulement] ; preuves trouvées surtout par ChatGPT-6 Astra, « some still await » vérification |
| Domaine fini, sans promesse | dichotomie | Bulatov 2017, Zhuk 2017 (fiche des quatre pistes [lu dans le carnet]) |

**Meilleur cas modèle : le cas ordonné.** La même forme d'obstacle, une symétrie sans petit ensemble décisif mais avec une entrée influente, y a reçu deux preuves : l'une combinatoire, l'autre analytique.

## C · Preuve transportable

**Symétrique.** La preuve repose sur l'invariance par permutation : une symétrie ne dépend que du nombre de uns. Ingrédient propre au cadre ; le cas nº 16 n'a qu'une telle symétrie à l'arité 5.

**Bulatov–Zhuk.** La preuve utilise la composition des opérations, l'absorption et la structure des algèbres. `[de mémoire]` Pour une promesse, les symétries forment un minion, qui n'est pas clos par composition (BBKO). C'est l'analogue de la cohomologie de Deligne : puissant, mais lié à un cadre.

**Ordonné.** C'est le cas Stepanov.

- *Preuve d'origine.* BGS, lemme 4.4 : si une entrée d'une fonction croissante a une valeur de Shapley ≥ δ, elle garde une influence ≥ τ dans un mineur 2-à-1 aléatoire, avec une probabilité ≥ τ. Banakh et Michno notent que cette preuve « relies heavily on monotonicity » (p. 15 [lu]).
- *Preuve transportable.* BM, lemme 3.6 : le même énoncé vaut pour toute fonction booléenne, sous toute famille de lois « raisonnable » (biaisée ou de Shapley), si l'influence totale est au plus γ·2n (p. 16 [lu]). La recette compte trois étapes (p. 16 [lu]) : choisir la loi ; montrer que l'influence totale est petite ; montrer que les entrées influentes sont en nombre borné. On choisit alors ces entrées, et le théorème 3.4 donne la dureté sous « Rich 2-to-1 ».

| Ingrédient (cas ordonné) | Analogue général | Où il casse |
|---|---|---|
| Monotonie | aucune ; le lemme 3.6 s'en passe | — |
| Valeur de Shapley | influence sous une loi raisonnable (Owen : moyenne des influences biaisées, BM p. 5 [lu]) | — |
| Somme des valeurs de Shapley ≤ 1 | influence totale ≤ γ·2n | **hypothèse à vérifier**, fausse pour la parité, dont toutes les influences valent 1 (BM, p. 4 [lu]) |
| Peu d'entrées influentes | même énoncé | **à prouver**, classe par classe (BM, p. 16 [lu]) |
| Préservation sous tous les mineurs | sous un mineur 2-à-1 **aléatoire** seulement | casse pour les mineurs quelconques : exemples 3.1 et 3.2 (BM, p. 13–14 [lu]) |
| Choix borné, sans conjecture | condition 2-à-1 aléatoire, sous « Rich 2-to-1 » | **source de dureté conjecturale** |

**Point de blocage nommé : l'effacement de l'influence par identification d'entrées.** Quand un mineur fusionne des entrées, une entrée influente peut perdre toute son influence. BM le montrent déjà pour des seuils linéaires à poids positifs (exemple 3.1, p. 13 [lu]) : une entrée choisie doit « remain influential » dans le mineur, ce qui n'est pas garanti. Pour le cas nº 16, trois verrous en découlent.

1. Ses symétries ne sont pas toutes unates, d'après le calcul de cette note. Les vérifications de BM pour les étapes 2 et 3 ne s'appliquent donc pas telles quelles.
2. On ignore si l'influence totale de ses symétries reste sous γ·2n. À l'arité 5, elle vaut au plus 2,875 sur la loi uniforme, d'après le même calcul.
3. On ignore si l'influence maximale reste ≥ δ à toute arité. À l'arité 5, son minimum vaut 0,375.

`[Inférence]` Une affectation fixante est une coalition décisive ; sa taille croît quand les symétries votent. L'influence peut rester bornée inférieurement dans un vote pondéré. C'est la deuxième ligne de « Ce qui débloquerait ».

## D · Propositions

L'ordre suit la disponibilité des outils. D1 n'utilise que le calcul du carnet et un texte lu. D2 dépend d'une prépublication non vérifiée. D3 demande un outil dont l'application au cas booléen plié n'est pas documentée.

**D1 · Les symétries du cas nº 16 vérifient-elles les hypothèses du lemme 3.6 de Banakh et Michno ?**

- Familles : spectral, probabilités.
- Sphère de départ : complexité et algorithmes (minion du cas nº 16). Sphère d'accueil : analyse (Fourier sur le cube, influences biaisées et de Shapley).
- Outil : lemme de préservation de l'influence et condition 2-à-1 aléatoire (BM, lemme 3.6 et théorème 3.4).
- Question : aux arités 5 à 9, sur des témoins tirés par SAT, mesurer l'influence totale, le nombre d'entrées influentes et la préservation sous des mineurs 2-à-1 aléatoires ; puis chercher une preuve pour les symétries non unates.
- Résultat espéré : une dureté conditionnelle à « Rich 2-to-1 », ou un témoin qui met le lemme en défaut.
- Barrières : **non analysé** pour les trois ; aucune source lue n'en traite. La fiche des formes de P contre NP note que la dureté suppose P ≠ NP.

**D2 · L'extension injective du « petit théorème PCP » s'étend-elle au-delà des fonctions unates ?**

- Familles : combinatoire, réduction.
- Sphère de départ : complexité et algorithmes. Sphère d'accueil : combinatoire et graphes (petit théorème PCP de Barto et Kozik, condition injective de Banakh et Kozik).
- Outil : la preuve sans conjecture de la dichotomie unate (BGKR 2026, d'après le résumé).
- Question : quelle propriété des fonctions unates cette preuve utilise-t-elle, et les 195 symétries non unates d'arité 5 la violent-elles ? Il faut d'abord lire et relire le texte.
- Barrières : **non analysé** pour les trois (résumé seul, aucune source).

**D3 · Une symétrie pliée est une application qui commute avec la négation : un invariant topologique en tire-t-il un choix borné ?**

- Familles : géométrisation, invariants.
- Sphère de départ : complexité et algorithmes. Sphère d'accueil : géométrie et topologie (indice ℤ₂, type Borsuk–Ulam, adjonction).
- Outil : la méthode topologique de Krokhin, Opršal, Wrochna et Živný (2023), qui établit la dureté de PCSP(H, K₃) (état de l'art du carnet [résumé seulement]).
- Question : existe-t-il un homomorphisme du minion des symétries pliées du cas nº 16 vers un minion d'arité essentielle bornée, défini par un invariant ℤ₂ ? `[Inférence]` Le pliage est l'équivariance pour la négation. Aucune source lue n'applique cette méthode à un gabarit booléen plié.
- Barrières : **non analysé** pour les trois.

## Ce qui reste à vérifier

- Les calculs de cette note : majorité, seuil alterné, comptes aux arités 3 à 5. Ils ne sont ni relus ni comparés à un second code.
- Le texte de BGKR 2026 et son théorème unate. Le texte d'AHM sur le cas nº 16 : le carnet n'a pas vérifié si un critère d'influence y est discuté.
- Le statut exact de la conjecture « Rich 2-to-1 » après les prépublications d'OpenAI, qu'il faut relire sur la famille 105.

## Sources

- D. Banakh, K. Michno, « Boolean PCSPs through the Lens of Fourier Analysis », arXiv 2604.22742 v2, 29 octobre 2026 : p. 2–6, §3 (p. 13–16), §6 (p. 36) [lu] (extraction de texte).
- J. Brakensiek, V. Guruswami, M. Kozik, X. Ren, « Approximate Coloring Is a Promise CSP », 26 novembre 2026 : page de présentation [résumé seulement].
- G. Kun, M. Szegedy, « A new line of attack on the dichotomy conjecture », STOC 2009, EJC 2016 [résumé seulement].
- J. Brown-Cohen, P. Raghavendra, arXiv 1501.01598 [résumé seulement].
- AHM, BBKO, BG, FKOS, Michno, KOWŽ, Bulatov, Zhuk : par les fiches du carnet, textes non relus ici.

## Ce que le carnet savait déjà

- `memoire.py mots "polymorphisme promesse arité"` : la fiche de blocage et l'état de l'art des promesses, lus en entier.
- `memoire.py sens "Comment prouver la dureté d'un problème à promesse quand les polymorphismes ne sont pas fixés par un petit nombre d'entrées ?"` : le cycle 78, lu en entier, puis la magnification et des familles sans rapport.
- `mots_sens.py`, « fonctions qui votent, sans petite coalition décisive » : les trois fiches ci-dessus, puis deux veilles sans rapport.
- `mots_sens.py`, « quelques entrées comptent-elles plus que les autres ? Fourier, influence, juntes » : familles 075, 132 et 186, lues en partie, sans lien avec les symétries.
- `memoire.py mots "Fourier influence"` : familles 192 et 216, non retenues.
- Lus aussi : la résolution de Riemann en entier ; en partie, la famille 105, la carte des barrières, le vocabulaire des familles, les quatre pistes, les sources du cycle 78.
- Le carnet savait : la croissance mesurée, la dichotomie symétrique, le cas ordonné conditionnel, l’annonce unate, Banakh et Michno cités sans être lus. Il ignorait le lemme de préservation de l'influence, la recette en trois étapes et le fait que le cas nº 16 sort de la classe unate.
