<!-- CYC-0083, contradicteur (phase 7). Session Claude (Opus 5.5), 3 décembre 2026, contexte distinct du rédacteur, des explorateurs, de la direction et de l'auditeur. Pièces lues : l'énoncé laboratoire/01_PROBLEM/cycle-0083/spec.md et la démonstration laboratoire/05_PROOFS/DRAFTS/CYC-0083.md, en entier. Non lus : carte, littérature, explorations, confrontation, expérience, notes de direction, memoire/evaluation, programmes des autres intervenants. Programmes écrits pour cette critique, à partir de l'énoncé seul : /tmp/session (moteur.py, adverse.py, sat.py). Aucune opération git. -->

# CYC-0083 · Critique de la démonstration : aucune symétrie cyclique, pliée et idempotente de (A, OU₅) à une arité impaire au moins 9

## Questions et réponses

**La démonstration tient-elle ?** Oui. J'ai refait chaque ligne de chaque matrice générique à la main, en symboles, puis par un moteur de forçage écrit depuis l'énoncé seul, pour toutes les arités impaires de 3 à 301. Je n'ai trouvé ni implication inversée, ni réflexion confondue avec une rotation, ni arc de longueur hors de [1, m], ni cas limite non couvert. Aucune objection n'est bloquante.

**Qu'est-ce qui reste à corriger ?** Deux formulations. « Sans f(0…0) = 0, l'énoncé est faux » est inexact pour l'énoncé Lean, qui garde f(1…1) = 1 : le pliage redonne alors f(0…0) = 0. Il faut dire « sans idempotence ». L'annexe A attribue la réduction aux diviseurs à la « proposition 6 du cycle 82 », que la section 12 présente comme un autre énoncé.

**Un contre-exemple a-t-il été cherché ?** Oui, par SAT (cadical) sur toutes les fonctions pliées, cycliques et idempotentes. À n = 9, avec les 6⁹ matrices : insatisfiable. De 11 à 31, avec toutes les matrices à au plus 5 plages (6 à n = 11) : insatisfiable à chaque arité impaire testée, donc aucune fonction n'existe à ces arités. Quand on retire une hypothèse (idempotence, pliage) ou une colonne de A, le solveur trouve un témoin, revérifié sur toutes les matrices à n = 9.

## 1. Méthode

Trois contrôles indépendants de ceux du rédacteur, sans lire ses programmes ni ceux des explorateurs :

1. **À la main, en symboles.** Pour chaque matrice, j'ai écrit les plages, puis chaque ligne R_j comme réunion des S_k, d'après les mots de A lus dans l'énoncé (a₁ = 00111 a ses 1 aux lignes 3, 4, 5 ; a₂ = 01011 aux lignes 2, 4, 5 ; a₃ = 01100 aux lignes 2, 3 ; a₄ = 01101 aux lignes 2, 3, 5 ; a₅ = 10001 aux lignes 1, 5 ; a₆ = 10010 aux lignes 1, 4). J'ai lu chaque ligne comme mot cyclique 1^{x₁} 0^{y₁} 1^{x₂} 0^{y₂} à partir d'un point de départ explicite, et comparé au tableau.
2. **Moteur de forçage** (`moteur.py`). Les ensembles sont des masques de n bits ; la valeur de f est rangée par orbite de rotation (plus petit masque parmi les n rotations, sans réflexion), et le pliage relie une orbite à celle du complément. Chaque matrice du texte est retranscrite comme mot de plages, les lignes sont recalculées bit à bit depuis les mots de A. Le moteur applique (Sym) seul : si les lignes connues valent 0 et qu'une seule orbite reste inconnue, il la force à 1 ; si toutes valent 0, il signale le conflit. Il compare l'orbite forcée à celle qu'annonce le texte. Il ne connaît ni le fait 4, ni les identités (Rot) et (Comp) : il les retrouve par force brute.
3. **SAT** (`sat.py`, cadical). Une variable par paire {orbite, orbite du complément}, une clause par matrice : c'est une recherche de contre-exemple complète sur la famille de matrices retenue, sans rien emprunter à la preuve.

## 2. Recalcul à la main

Tout ce qui suit est **conforme**. Je ne détaille que les points où une erreur était possible.

- **Lemme 1.** S₁ = P, S₂ = Q, S₃ = reste donnent R₁ = S₅ ∪ S₆ = ∅, R₂ = Q ∪ R = ¬P, R₃ = P ∪ R = ¬Q, R₄ = R₅ = P ∪ Q. Le forçage exige P ∈ F et Q ∈ F, donc P, Q non vides par (Id0) ; le reste R peut être vide sans dommage. Contrôlé aussi exhaustivement sur les 3ⁿ partitions pour n = 3, 5, 7, 9.
- **Corollaire 1c.** n impair et ℓ | n, ℓ < n entraînent n/ℓ ≥ 3, donc j = n/ℓ − 1 ≥ 2 ≥ 1. Correct.
- **Lemme 2, paramètres.** De ⌊(n − 1)/ℓ⌋ = k + 1 on tire (k + 1)ℓ ≤ n − 1 < (k + 2)ℓ, et (k + 2)ℓ ≠ n car ℓ ∤ n. Donc b = (k + 2)ℓ − n ∈ [1, ℓ − 1] (la borne haute équivaut à (k + 1)ℓ ≤ n − 1), q = n − 2ℓ ≥ 1 car ℓ ≤ m. (i) utilise l'hypothèse de récurrence sur b < ℓ ; (ii) et (iii) utilisent 1b, qui exige l'hypothèse absurde h(ℓ) = 1 : l'ordre logique est correct (on raisonne sous cette hypothèse).
- **G3.** R₃ = [0, b) ∪ [ℓ, 2ℓ), soit (b, ℓ − b, ℓ, q) ; la rotation donne (ℓ, q, b, ℓ − b), et Tᶜ = (y₁, x₂, y₂, x₁) = (ℓ, q, b, ℓ − b). La translation annoncée est exacte : ¬T₀ = [ℓ − b, 2ℓ − b) ∪ [n − b, n), décalé de + b, donne [ℓ, 2ℓ) ∪ [0, b). De même R₅ = (ℓ, ℓ − b, b, q) = T′ᶜ, et ¬D(0; q, ℓ, ℓ − b, b) décalé de − q donne [0, ℓ) ∪ [2ℓ − b, 2ℓ) car n − q = 2ℓ.
- **Cas limites du lemme 2.** ℓ − b = q équivaut à k = 1, c'est-à-dire ℓ > (n − 1)/3 : c'est le cas le plus fréquent (3 775 couples (n, ℓ) sur 10 927 jusqu'à 301), et G2 y est sans objet, comme le dit le texte. b = 1 (774 couples), ℓ = m (149 couples, q = 1) et ℓ | n (398 couples, conclus par 1c) passent tous.
- **Proposition 3.** Les quatre matrices M1 à M4 ont bien 2p + 9 colonnes. Les lignes « arcs » ont les longueurs 6, p + 3 et p + 4, toutes ≤ m = p + 4 dès que p ≥ 2. R₄ de M4 = [p + 7, n) ∪ {0} ∪ {p + 4} se lit (p + 3, p + 3, 1, 2), dont la rotation (1, 2, p + 3, p + 3) est T₃ᶜ ; c'est bien T₃ᶜ et non T₂ᶜ = (1, p + 3, 3, p + 2), qui est R₅. Les paramètres des classes T₁, T₂, T₃ sont ≥ 1 dès p ≥ 1.
- **Proposition 4.** Les six matrices ont 2m + 1 colonnes. Dans Ta, Tb et Td, une ligne est lue par son complément : ¬R₄ = S₃ ∪ S₄ ∪ S₅ et ¬R₅ = S₃ ∪ S₆, ce qui est exact puisque R₄ = S₁ ∪ S₂ ∪ S₆ et R₅ = S₁ ∪ S₂ ∪ S₄ ∪ S₅. Le forçage donne alors ¬f(X) = 1, soit f(X) = 0, sans implication inversée. Les arcs invoqués ont les longueurs 4, 5, m − 2, m − 1 et m, toutes dans [1, m] pour m ≥ 5.
- **Arité 9.** N9a, N9b et N9c recalculées ; Vᶜ = (1, 2, 3, 3) ~ (3, 3, 1, 2), et R₄ de N9c = {7, 8, 0} ∪ {4} se lit bien (3, 3, 1, 2).
- **Section 8.** Le poids y = (3, 2, 2, 1, 1)/9 donne y·a = 4/9 pour a₁, a₂, a₃, a₅, a₆ et 5/9 pour a₄ ; l'inégalité (n + 1)/2 ≤ 5n/9 donne n ≥ 9. Contrôle par force brute sur les effectifs de colonnes : aucune matrice à cinq lignes de taille ≤ m pour n = 3, 5, 7 ; une pour n = 9, effectifs (1, 1, 3, 0, 2, 2). ¬MAJ_n est bien pliée (n impair) et une symétrie (aucune colonne n'a de 1 aux lignes 1 et 2 à la fois).
- **Annexe A.** La règle G est exacte. La transitivité exclut au plus quatre décalages non nuls, d'où n ≥ 6. Le cas h ≥ 5 donne les intersections h − 4, 3, 3, 3, h − 2 avec chaque classe, toutes impaires, et des compléments non vides. La matrice 1¹ 5^{k−1} 2¹ 3^k 4^{2m−2k} a les lignes annoncées.

## 3. Recalcul par programme

`python3 -B moteur.py 3 301` (55 s sur un cœur) :

| Étape | Arités impaires | Résultat |
|---|---|---|
| Lemme 1 (exhaustif) | 3, 5, 7, 9 | lignes exactes |
| Lemme 2 : fermetures, G1, G2, G3 | 3 à 301, tous ℓ ≤ m | conflit pour chaque ℓ ; forcé = T, puis T′ |
| Proposition 3 : M1 à M4 | 13 à 301 | forcés T₁, T₂, T₃, conflit en M4 |
| Proposition 4 : Ta à K | 11 à 301 | forcés ¬Xa, ¬Xb, ¬Xc, ¬Xd, conflit en K |
| Section 6 : N9a à N9c | 9 | forcés U, V, conflit |
| Annexe A, arcs | 5 à 151 | conflit pour chaque 3 ≤ k ≤ m |
| Annexe A, paires (h ≥ 5) | tous diviseurs impairs h ≥ 5 de n ≤ 301 | parités exactes |
| Annexe C, lemmes 3 et 4 | 13 à 301, 15 à 301 | forçages et conflits conformes |

Le moteur ne prouve rien pour tout n ; il confirme que les tableaux sont bien transcrits et que les orbites forcées sont celles que le texte annonce. La validité pour tout n tient au recalcul symbolique de la section 2.

**Tests adverses** (`adverse.py`, n = 13, 15, 17, 25, 29, 31, 41). Le moteur refuse la chaîne si l'on remplace M2, M3 ou M4 par sa matrice miroir, ou si l'on retire h(6), ou h(m), des valeurs connues. Il l'accepte avec le miroir de M1 : la classe T₁ = (p + 3, 3, p, 3) est sa propre image miroir, ce qui est sans effet sur la preuve. Le moteur distingue donc bien rotation et réflexion.

## 4. Recherche d'un contre-exemple

`sat.py` code toutes les fonctions pliées et invariantes par rotation, avec f(0…0) = 0, et une clause par matrice. Une famille restreinte de matrices suffit pour conclure à l'absence : si les clauses d'une sous-famille sont insatisfiables, aucune fonction n'existe.

| n | Matrices | Variables | Clauses | Résultat |
|---|---|---|---|---|
| 7 | toutes (6⁷) | 10 | 5 223 | satisfiable ; modèle trouvé : la majorité |
| 9 | toutes (6⁹) | 30 | 314 397 | **insatisfiable** |
| 9 | au plus 4 plages | 19 | 1 668 | satisfiable (la famille ne suffit pas) |
| 9 | au plus 5 plages | 19 | 11 095 | insatisfiable |
| 11 | au plus 5 plages | 36 | 36 281 | **insatisfiable** |
| 13, 15, …, 25 | au plus 5 plages | 62 à 519 | jusqu'à 2,1 M | **insatisfiable** à chaque arité |
| 29 | au plus 5 plages | 834 | 4,06 M | **insatisfiable** |
| 31 | au plus 5 plages | 1 031 | 5,46 M | **insatisfiable** |

Les arités 25 et 29, exemples limites de l'énoncé, sont donc fermées par un second chemin, indépendant de la preuve, de même que l'arité 23, que l'énoncé ne donnait que d'après un seul programme. Les preuves d'insatisfiabilité n'ont pas été certifiées : drat-trim n'est pas installé.

J'ai préféré SAT à une recherche locale : sur une famille de matrices, le solveur explore toutes les fonctions pliées, cycliques et idempotentes, alors qu'une recherche locale ou une famille restreinte de fonctions ne peut rien exclure.

**Variantes, pour éprouver le rôle des hypothèses** (n = 9, toutes les matrices, modèles revérifiés sur les 6⁹ ou 5⁹ matrices) :

| Variante | Résultat |
|---|---|
| sans (Id0) ni (Id1), pliée, cyclique | satisfiable ; le modèle trouvé n'est pas ¬MAJ (f(0…0) = 1) |
| sans pliage, avec f(0…0) = 0 et f(1…1) = 1, cyclique | satisfiable (par exemple OU, qui vaut 1 sur toute ligne non vide) |
| groupe ℤ₃ × ℤ₃ (transitif, non cyclique) au lieu de ℤ₉, avec (Id0) | **insatisfiable** |
| idem sans (Id0) | satisfiable |
| A privé d'une colonne a_k, pour chaque k = 1, …, 6 | satisfiable dans les six cas |

## 5. Objections

| Nº | Étape visée | Gravité |
|---|---|---|
| 1 | Questions et réponses, section 8, tableau de la section 7 : rôle de (Id0) et (Id1) | à corriger |
| 2 | Annexe A, portée : « proposition 6 du cycle 82 » | à corriger |
| 3 | Exemples limites n = 25 et n = 29 de l'énoncé non instanciés | remarque |
| 4 | Section 10, « sans coïncidence numérique » | remarque |
| 5 | Annexe A, point 3 : fermeture de H par addition non écrite | remarque |
| 6 | Section 5 : la chaîne à six plages n'est pas nécessaire à n = 11 | remarque |
| 7 | Section 11 : le produit kℓ ne disparaît pas tout à fait | remarque |
| 8 | Section 12 : chaîne d'inférence vers « CSP(C) NP-complet » | remarque |

**Objection 1 (à corriger).** Le texte dit : « Sans f(0…0) = 0, l'énoncé est faux » (Questions et réponses), et « L'énoncé est donc faux sans (Id0) » (section 8). C'est exact pour le théorème de la section 0, qui ne garde pas (Id1). Pour l'énoncé Lean figé, qui contient (Id1), c'est faux : retirer (Id0) seul laisse un énoncé vrai, car (Pli) et (Id1) donnent f(0…0) = ¬f(1…1) = 0, et la preuve s'applique. Le témoin ¬MAJ_n viole les deux. La formulation juste est : l'énoncé est faux sans idempotence, c'est-à-dire sans (Id0) ni (Id1) ; sous (Pli), chacune suffit. De même, « f(1…1) = 1 … découle du pliage » doit dire « du pliage et de (Id0) ». Et le tableau de la section 7 (« (Id1) : nulle part ») gagnerait à dire que (Id1) pourrait remplacer (Id0), au prix d'un pas par le fait 3. Témoin : la variante SAT sans (Id0) ni (Id1) est satisfiable à n = 9 ; avec (Id1) seule, elle ne diffère pas de la variante avec (Id0).

**Objection 2 (à corriger).** L'annexe A écrit : « Sans la proposition 6 du cycle 82 et les certificats de 9, 15 et 21, elle ne couvre pas les multiples de 3 ». Or la section 12 présente la proposition 6 du cycle 82 comme l'énoncé « symétries cycliques à des arités arbitrairement grandes ⇒ échec de la condition 2-à-1 », qui ne couvre aucune arité. L'outil qui couvre les multiples de 3 est la réduction par identification des coordonnées modulo m (énoncé, « Ce qui est acquis », deuxième point). L'affirmation de couverture elle-même est juste : un n impair multiple de 3 s'écrit 3^a·r avec 3 ∤ r. Si r ≥ 11, l'annexe A couvre r. Si r = 1, n se ramène à 9 ; si r = 5, à 15 ; si r = 7, à 21. Je n'ai pas lu le cycle 82 et ne peux pas dire laquelle des deux mentions porte le bon numéro ; les deux ne peuvent pas désigner le même énoncé.

**Objection 3 (remarque).** L'énoncé demande de traiter n = 25 et n = 29. La proposition 3 les couvre (p = 8 et p = 10, m = 12 et 14, arcs de longueurs 6, 11, 12 et 6, 13, 14), mais le texte ne les instancie pas. Une ligne par arité, avec les quatre matrices (par exemple M1 = 1⁸ 3³ 2⁸ 5³ 6³ à n = 25), répondrait à la lettre de l'énoncé. Le moteur confirme les deux instances ; le SAT restreint les ferme aussi indépendamment (section 4).

**Objection 4 (remarque).** La section 10 justifie la validité pour tout n par des bornes affines « sans coïncidence numérique ». L'argument est plus simple et plus fort : la preuve ne demande aucune non-coïncidence. Chaque pas est de la forme « toutes les autres lignes sont hors de F, donc celle-ci est dans F ». Si la classe forcée coïncide avec une classe déjà connue hors de F, le conflit arrive plus tôt, ce qui conclut aussi. Il suffit que chaque valeur « 0 » invoquée soit établie, et elle l'est par des contraintes affines (longueurs dans [1, m], paramètres ≥ 1) vérifiées en section 2. Le texte gagnerait à le dire ainsi.

**Objection 5 (remarque).** Annexe A, point 3 : « La classe H de 0 est un sous-groupe » est affirmé sans preuve. Il faut l'invariance par rotation : si {0, a} ∈ F et {0, b} ∈ F, alors {b, a + b} ∈ F par le fait 1, puis {0, a + b} ∈ F par transitivité ; et {0, −a} = {0, a} − a. L'annexe n'est qu'un contrôle indépendant ; la preuve principale n'en dépend pas.

**Objection 6 (remarque).** La proposition 4 emploie à n = 11 deux matrices à six plages (Ta, Tb). Le SAT restreint aux matrices à au plus cinq plages est déjà insatisfiable à n = 11 (36 variables, 36 281 clauses). Une chaîne plus courte existe donc à n = 11 ; elle n'est pas nécessaire, la chaîne écrite est juste.

**Objection 7 (remarque).** La section 11 propose d'éviter le produit kℓ en posant K := kℓ. Mais h(K) = 1 vient de 1b, dont la récurrence porte sur j·ℓ. Le produit reste donc dans 1b. C'est sans difficulté en Lean (récurrence sur j, `Nat.succ_mul`), mais l'arithmétique n'est pas « linéaire partout » comme le laisse entendre le texte. On peut aussi construire K par une récurrence qui ajoute ℓ tant que K + ℓ ≤ n − 1, sans multiplication.

**Objection 8 (remarque).** La section 12 conclut, sous [Inférence], que CSP(C) est NP-complet pour tout C fini intercalé. Le passage de « pas de polymorphisme cyclique d'arité p » à « NP-complet » demande, outre le théorème des termes cycliques de Barto et Kozik (2012), qui porte sur des algèbres idempotentes, le passage au cœur de C avec ses constantes et le résultat de dureté qui fait conclure à NP-complet sans polymorphisme de Taylor. Si le théorème 6 d'Asimi et Barto (2021) est énoncé sous la forme rapportée, il contient déjà tout cela ; sinon il faut citer ces deux pas. Le statut [Inférence] est approprié ; je n'ai pas lu les sources.

**Points examinés sans objection.** Implication inversée : aucune (les lignes « de complément » de la proposition 4 donnent ¬f(X) = 1, puis f(X) = 0). Rotation et réflexion : aucune réflexion n'est employée, et les tests adverses montrent que le miroir de M2, M3 ou M4 casse la chaîne. Ensemble supposé non vide : P et Q du lemme 1 sont non vides parce qu'ils sont dans F ; toutes les classes à deux arcs ont des paramètres ≥ 1. Intervalles : toutes les longueurs d'arcs invoquées sont dans [1, m]. Confusion « dans F » et « hors de F » : aucune. Arités 9, 11 et 13 : n = 9 par la section 6, n = 11 par la proposition 4 (m = 5), n = 13 par la proposition 3 (p = 2, h(6) avec m = 6), contrôlés par le moteur et par SAT. Énoncé Lean : les codes 7, 11, 12, 13, 17, 18 lus au bit 4 − r redonnent A, et la rotation i ↦ (i + 1) mod n donne bien f(X − 1) = f(X) au fait 1.

## 6. Rôle des hypothèses

| Hypothèse | Où elle sert | Si on la retire | Statut |
|---|---|---|---|
| Pliage | lemme 1 (R₂, R₃), fait 3, (Comp) dans G3, M2 à M4, N9c, Ta à Td | faux à toute arité : OU est cyclique, idempotente et une symétrie, car toute colonne de A est non nulle | démontré (argument d'une ligne) ; SAT à n = 9 |
| Idempotence ((Id0) ou (Id1), équivalentes sous pliage) | lemme 1 seulement (R₁ = ∅), donc tout le lemme 2 | faux à toute arité impaire : ¬MAJ_n | démontré |
| (Id1) seule, sans (Id0) | (Id0) se déduit par le fait 3 | l'énoncé reste vrai | démontré (objection 1) |
| Rotation (groupe ℤ_n) | faits 1, 2, 4 : une valeur par longueur d'arc, une par classe à deux arcs ; toute la preuve repose sur l'ordre cyclique | faux sans aucune invariance : la projection x ↦ x₁ est pliée, idempotente et une symétrie (colonnes non nulles) | démontré |
| Autre groupe transitif | la preuve ne s'applique pas (pas d'arcs) | ℤ₃ × ℤ₃ à n = 9 : aucune fonction | testé sur un cas ; ouvert ailleurs |
| Groupe contenant ℤ_n (diédral, symétrique) | la preuve s'applique telle quelle | moins de fonctions | démontré |
| Forme exacte de A | a₁, a₂, a₃ au lemme 1 ; a₄ seulement dans G3 (lemme 2) et Ta, Tb ; a₅, a₆ partout ailleurs | à n = 9, retirer n'importe quelle colonne rend l'existence possible | testé (n = 9) ; ouvert pour n ≥ 11 |
| A agrandi (A ⊆ A′), ou B réduit (B′ ⊆ OU₅) | moins de symétries | l'énoncé reste vrai | démontré (monotonie) |
| n impair | m entier ; complément d'une orbite distinct d'elle | en arité paire, pliage et rotation sont déjà incompatibles | démontré |
| n ≥ 9 | section 6 (m = 4), proposition 4 (m ≥ 5), proposition 3 (p ≥ 2) | n = 7 : la majorité existe | démontré ; SAT à n = 7 |

## 7. Ce qui se transporte

- **Conclusion mathématique.** Démontrée pour tout n impair ≥ 9, sans solveur. Avec l'arité paire (cycle 82), aucune symétrie cyclique, pliée et idempotente n'existe à une arité ≥ 8. Elle se transporte à tout couple (A′, B′) avec A ⊆ A′ et B′ ⊆ OU₅, et à tout groupe contenant les rotations.
- **Coût du contrôle.** Pour une arité donnée, la preuve fournit un certificat de O(n log n) matrices (fermetures, trois matrices par longueur ℓ ≤ m, puis trois à cinq matrices finales), contrôlable en temps polynomial. Mesuré : 55 s pour toutes les arités impaires de 3 à 301, sur un cœur, en Python, au lieu de certificats SAT dont la taille croît exponentiellement avec n. Le SAT restreint coûte déjà 167 s de génération à n = 31.
- **Ce qui ne se transporte pas.** Les autres groupes transitifs (un seul cas testé), d'autres couples (A, OU_k) (la fermeture du lemme 1 exige trois colonnes réalisant ∅, ¬P, ¬Q, P ∪ Q, P ∪ Q), et rien sur la condition 2-à-1 aléatoire de Banakh et Michno (2026), la borne d'influence ou la dureté du cas nº 16. La fermeture de la voie de contre-exemple repose sur la proposition du cycle 82 telle que la rapporte le texte, que je n'ai pas relue.
- **Ouvert.** La formalisation Lean (niveau 4), la certification DRAT de mes calculs SAT, et le rôle de a₄ aux arités ≥ 11.

## 8. Verdict

**La démonstration est correcte.** Aucune objection bloquante. Deux corrections de formulation (objections 1 et 2), sans effet sur la preuve, et six remarques. Chaque ligne de chaque matrice générique (lemme 1, G1 à G3, M1 à M4, Ta à K, N9a à N9c, annexes A et C) a été recalculée à la main en symboles et par un programme indépendant, de 3 à 301. Une recherche de contre-exemple par SAT, indépendante de la preuve, ferme aussi toutes les arités impaires de 9 à 31. Je recommande le passage à l'audit après les deux corrections, puis la formalisation de l'énoncé Lean figé.

| Résultat | Statut |
|---|---|
| Absence pour tout n impair ≥ 9 | démontré (texte), recalculé en symboles |
| Lignes de toutes les matrices, n impair de 3 à 301 | contrôlé par programme |
| Absence de 9 à 31 par SAT, sans la preuve | contrôlé, sans certificat vérifié |
| Nécessité du pliage, de l'idempotence, de l'invariance | démontré (témoins OU, ¬MAJ, projection) |
| ℤ₃ × ℤ₃ à n = 9 ; colonnes de A à n = 9 | testé sur un cas |
| Autres groupes, rôle de a₄ pour n ≥ 11, Lean | ouvert |

## Coût

Environ 95 000 tokens pour cette critique. Calcul mesuré : moteur 55 s (un cœur) ; SAT, génération des clauses sur dix processus, environ 6 min de temps écoulé en tout (dont 73 s à n = 29 et 167 s à n = 31), solveur moins de 2 s par instance ; variantes à n = 9, environ 1 min 30 au total. Aucun budget fixé n'a été atteint.
