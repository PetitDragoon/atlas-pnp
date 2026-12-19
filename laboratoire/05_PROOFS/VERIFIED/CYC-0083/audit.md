<!-- CYC-0083, auditeur (phase 8), auditeur-83. Session Claude (Opus 5.5), 3 décembre 2026, contexte distinct de la direction, des explorateurs, du rédacteur, du contradicteur, du calculateur et du formaliseur ; je n'ai produit aucune pièce du cycle. Pièces lues : énoncé, carte, confrontation, démonstration (SHA-256 3142d7eb…5929), critique (79f46c96…dad7), réponse de l'auteur (fb80e2d0…f713), expérience (d6116fc1…e73a), cible, source et formalisation Lean, reçu journal-lean, CYC-0082 (proposition 6 et sa remarque). Non lus : notes de la direction, memoire/evaluation. Programmes de l'audit : /tmp/session Vacuite83.lean et audit83/chaine.py. Aucune opération git ; aucun fichier existant modifié. -->

# CYC-0083 · Audit

## Questions et réponses

**Le théorème Lean dit-il bien ce que demande l'énoncé ?** Oui. La cible figée code exactement les six colonnes de A, la condition « le mot des lignes est dans OU₅ », le pliage, les deux égalités d'idempotence et la rotation d'un cran, pour tout n impair ≥ 9, avec la conclusion False. Ses hypothèses ne sont pas contradictoires en elles-mêmes : à n = 7, la majorité les satisfait toutes, et je l'ai vérifié dans Lean et en Python.

**La preuve est-elle vérifiée ?** Oui. J'ai recompilé `Cycliques.lean` avec Lean 4.24.0 : code 0, aucun avertissement. Le fichier a la même empreinte que le dépôt `source-lean`. L'énoncé de `Cyc83.absence` est la cible, octet pour octet, et n'utilise que les trois axiomes ordinaires.

**Que reste-t-il hors du niveau 4 ?** Les deux conséquences de la section 12 : « pas de sandwich fini traitable » et la remarque sur BLP. Elles restent en [Inférence]. J'ai relu le théorème 6 d'Asimi et Barto (2021) sur le texte. Il est énoncé comme le rapporte le bibliothécaire, sans hypothèse de cœur ni d'idempotence, et « traitable » y signifie « résoluble en temps polynomial », sous P ≠ NP. Rien ne touche P contre NP.

## Ce que le carnet savait déjà

| Requête | Ce qu'elle a rendu |
|---|---|
| `memoire.py mots "cyclique"` | La fiche [aucune symétrie cyclique de 9 à 23](../../../fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md) : absence certifiée de 9 à 21 par deux programmes, 23 par un seul, et un argument pour tout n « reste à démontrer ». Les autres fiches rendues n'ont pas de rapport avec la question (veille OpenAI). |
| `mots_sens.py … "audit d'adéquation d'une cible Lean à l'énoncé, vacuité des hypothèses" -k 10` | La fiche [le lemme de forçage vérifié par Lean](../../../fiches/2026-11-29-le-lemme-de-forcage-verifie-par-lean.md) (CYC-0079), lue en entier. Elle fixe la pratique : recompiler à part, comparer la cible élément par élément et montrer que l'énoncé n'est pas vide. Je l'applique ici. Le reste : la recette du laboratoire et des fiches de veille sans rapport. |

Le carnet ne contenait aucune preuve de l'absence pour tout n. Il donnait la plage certifiée de 9 à 23, et la réduction aux diviseurs de la remarque de la proposition 6 du cycle 82, que j'ai relue dans `05_PROOFS/DRAFTS/CYC-0082.md` (ligne 105).

## 1. Formalisation, recompilée

| Élément | Valeur |
|---|---|
| Noyau | Lean 4.24.0, arm64-apple-darwin23.6.0, commit 797c613e ; binaire SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`, comme dans le reçu |
| Commande | `.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0083/Cycliques.lean` |
| Résultat | code 0, sortie vide, 8,8 s de temps réel |
| Source | SHA-256 `1901bf4744860ecec4d8a7ea1a035cb50ae6835f2d7e5d19749529201e481e19` : égal au dépôt `source-lean` (`labo.py provenance CYC-0083 source-lean`, auteur formaliseur-83) et au reçu `journal-lean` |
| Axiomes | copie de la source suivie de `#print axioms Cyc83.absence` : `[propext, Classical.choice, Quot.sound]`, comme le reçu |
| Contenu suspect | aucun `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `set_option`, ni attribut (recherche textuelle sur la source) ; aucune importation |
| Énoncé | le texte entre `theorem Cyc83.absence :` et `:= by` est identique, octet pour octet, à `cible.lean.txt` (comparaison par programme) ; le contrôle officiel a en outre compilé la déclaration `PnpCorrespondance` contre la cible originale |

`labo.py verifier CYC-0083` : 15 instantanés contrôlés, journal et archives conformes.

## 2. Correspondance de la cible avec l'énoncé

Cible SHA-256 `c1715df80df46ee03e4994b872aeafeaaac78bdb3779c243c95170c9ec2c9713`, recalculée sur le fichier et égale à celle du dépôt `cible-lean`.

| Énoncé (spec.md) | Cible | Constat |
|---|---|---|
| A = {00111, 01011, 01100, 01101, 10001, 10010} | `C c r = [7, 11, 12, 13, 17, 18][c].testBit (4 − r)` | 7 = 00111, 11 = 01011, 12 = 01100, 13 = 01101, 17 = 10001, 18 = 10010. La ligne r lit le bit 4 − r, donc la ligne 1 (r = 0) est le caractère de gauche. Vérifié par `#eval` dans Lean 4.24.0 (`["00111", "01011", "01100", "01101", "10001", "10010"]`) et en Python. Comme r ≤ 4, la soustraction ne tronque pas, et l'indice c < 6 n'atteint jamais la valeur par défaut de `getD`. |
| Matrice 5 × n à colonnes dans A | `M : Fin n → Fin 6` | Les six codes sont distincts : choisir un indice par position revient à choisir une colonne de A. |
| Le mot des cinq valeurs est dans OU₅ = {0,1}⁵ ∖ {00000} | `∃ r : Fin 5, f (fun i => C (M i) r) = true` | Équivalent : le mot n'est pas nul. |
| Pliée : f(¬x) = ¬f(x) | `f (fun i => !x i) = !f x` | Identique. |
| Idempotente : f(0…0) = 0 et f(1…1) = 1 | deux hypothèses séparées | Identique. La preuve n'emploie que la première, ce qui ne fait que renforcer le théorème. |
| Cyclique : f(x₁, …, xₙ) = f(x₂, …, xₙ, x₁) | `f (fun i => x ⟨(i + 1) % n, _⟩) = f x` | La nouvelle coordonnée i vaut x_{i+1 mod n}. C'est la rotation d'un cran de l'énoncé, i ↦ (i + 1) mod n, et non la réflexion. |
| « Pour tout entier impair n ≥ 9, aucune fonction » | `∀ n, 9 ≤ n → n % 2 = 1 → ∀ f, … → False` | Les quantificateurs sont dans le bon ordre. Le domaine est l'ensemble des n impairs ≥ 9, et f parcourt toutes les fonctions booléennes, sans contrainte de calculabilité. La conclusion False équivaut à « il n'existe pas de f ». |
| Alternative : une arité où une telle fonction existe | — | Le théorème tranche l'alternative de l'énoncé dans le sens de l'absence. |

**Vacuité.** J'ai écrit `Vacuite83.lean`, qui reprend la définition de C de la cible mot pour mot, et je l'ai évalué avec le même noyau. À n = 7, la majorité vérifie (Sym) sur les 6⁷ = 279 936 matrices, ainsi que la rotation et le pliage sur les 2⁷ mots, avec f(0…0) = false et f(1…1) = true. Les cinq hypothèses ne sont donc pas contradictoires, et seule la borne 9 ≤ n les rend incompatibles. À n = 9, la même évaluation trouve une matrice violée par la majorité, ce qui est attendu. Un programme Python indépendant donne les mêmes verdicts à 3, 5, 7 et 9. Cette évaluation par `#eval` n'est pas une preuve vérifiée par le noyau. Elle suffit à exclure la vacuité, et elle concorde avec le contrôle exhaustif du calculateur (MAJ₇ : 0 matrice violée ; MAJ₉ : 15 120).

**Conclusion.** La cible est équivalente à la question de l'énoncé, branche « absence ». Aucune hypothèse n'est omise, et aucune partie de la conclusion n'est affaiblie.

## 3. Logique : critique, réponse et calculs

J'ai relu la démonstration en entier. J'ai repris à la main les points que la critique désignait comme risqués :
- les paramètres k, b, L et q du lemme 2, et le cas ℓ | n traité par 1c ;
- les translations exactes de G3 ;
- la lecture de R₄ de M4 comme T₃ᶜ, et non T₂ᶜ ;
- les lignes lues par leur complément dans Ta, Tb et Td ;
- N9a à N9c.

Je n'ai trouvé aucune erreur. J'ai aussi écrit `audit83/chaine.py` à partir de l'énoncé et des seuls mots de plages du texte. Ce programme ne connaît ni les identités (Rot) et (Comp) ni les classes annoncées : il calcule les lignes bit à bit et les ramène à leur orbite de rotation minimale, sans réflexion. Il établit deux points :
- **Lemme 2.** Pour tout ℓ ≤ m avec ℓ ∤ n, sous l'hypothèse absurde h(ℓ) = 1 et avec les valeurs fournies par 1b et par la récurrence, G1 et G2 forcent, puis G3 donne un conflit.
- **Chaîne finale.** À partir des arcs de longueur ≤ m hors de F, la suite des forçages se termine par un conflit : à n = 9, N9a et N9b forcent, puis N9c conclut ; à n = 11, Ta, Tb, Tc et Td forcent, puis K conclut ; à n ≥ 13, M1, M2 et M3 forcent, puis M4 conclut.

Résultat : conforme pour toutes les arités impaires de 9 à 151, en 22 s. Ce contrôle couvre une plage finie. La validité pour tout n est garantie par le noyau Lean, qui vérifie les mêmes tableaux sous forme symbolique en n.

| Objection de la critique | Réponse de l'auteur | Confrontation aux calculs | Avis |
|---|---|---|---|
| 1. « Sans (Id0) l'énoncé est faux » est inexact sous (Id1) | Acceptée : remplacer par « sans idempotence » (cinq passages) | Le contrôle croisé du calculateur confirme que ¬MAJ_n viole les deux égalités, f(0…0) = 1 et f(1…1) = 0, de 9 à 61. La variante SAT de la critique sans (Id0) ni (Id1) est satisfiable. | Traitée. Je vérifie aussi que sous (Pli), (Id1) donne (Id0) (fait 3). |
| 2. Annexe A : « proposition 6 » pour la réduction modulo m | Acceptée : c'est la remarque démontrée attachée à la proposition 6 | `CYC-0082.md`, l. 105, contient bien cette remarque. Le balayage de A refuse les multiples de 3, comme prévu. | Traitée. Sans effet sur la preuve principale. |
| 3. n = 25 et n = 29 non instanciés | Acceptée : instances écrites | Certifiées par les trois chaînes de l'expérience (LRAT, deux ou trois vérificateurs). Mon programme rejoue aussi les deux chaînes : forçage, forçage, forçage, conflit. | Traitée. |
| 4. « Sans coïncidence numérique » | Acceptée : reformulée selon l'argument de la critique | — | Traitée. L'argument est juste : une coïncidence ne ferait qu'avancer le conflit. |
| 5. Sous-groupe H non démontré (annexe A) | Acceptée : preuve ajoutée | — | Traitée. La preuve ajoutée est correcte, et h divise n, donc h est impair. |
| 6. Des matrices à cinq plages suffisent à n = 11 | Constat sans changement | La famille à au plus cinq plages de B est certifiée insatisfiable de 9 à 63. | Traitée. La chaîne écrite reste juste, et Lean la vérifie à m = 5. |
| 7. Le produit kℓ reste dans 1b | Acceptée : guide corrigé | Lean : le produit ℓ⌊n/ℓ⌋ est généralisé en une variable avant `omega` (formalisation, écart 1). | Traitée. |
| 8. Prémisses de « CSP(C) NP-complet » | Acceptée : [Inférence] maintenue, vérification demandée à l'audit | Vérifié sur le texte : voir la section 4. | Traitée. |

Toutes les corrections sont des formulations. Aucune ne touche une matrice, une ligne, une implication ou un cas, et le texte Lean n'en dépend pas. La démonstration déposée reste au texte d'origine, avec les erreurs de formulation 1 et 2. Le bilan et la fiche doivent donc reprendre les formulations de la réponse.

## 4. Hypothèses et portée

- **Démontré et formalisé (niveau 4).** Pour tout n impair ≥ 9, aucune f : {0,1}ⁿ → {0,1} n'est à la fois une symétrie de (A, OU₅), pliée, idempotente et cyclique. Le Lean prouve un peu plus que l'énoncé : (Id1) n'est pas utilisée.
- **Démontré, non formalisé.** Trois faits :
  - l'idempotence est nécessaire : ¬MAJ_n est un témoin à toute arité impaire, par l'inégalité par colonne recalculée par le calculateur ;
  - l'absence vaut à toute arité ≥ 8, en combinant le théorème avec la remarque du cycle 82 sur l'arité paire ;
  - la proposition 4 vaut pour tout m ≥ 5, alors que Lean ne la vérifie qu'à m = 5.
- **Ce que le théorème ferme.** L'hypothèse de la proposition 6 du cycle 82 est fausse : il n'existe pas de symétries cycliques à des arités impaires arbitrairement grandes. Cette voie de contre-exemple à la méthode de Banakh et Michno (2026) est donc fermée.
- **Ce qu'il laisse ouvert.** Le théorème ne dit rien sur :
  - la condition 2-à-1 aléatoire, la borne d'influence C2 ou la dureté conditionnelle du cas nº 16 ;
  - les autres groupes transitifs (la critique n'a testé que ℤ₃ × ℤ₃, à n = 9) ;
  - les fonctions non idempotentes.
- **[Inférence] Pas de sandwich fini traitable.** J'ai relu le théorème 6 d'Asimi et Barto (2021) sur arXiv 2010.04618v2 (HTML). Ils le citent de Barto et Kozik (2012). Pour une structure finie C quelconque, si CSP(C) n'est pas NP-complet, alors C a un polymorphisme cyclique de toute arité première p > |C|. Le texte ne suppose ni que C est un cœur, ni que C est idempotente : l'objection 8 se résout donc sans citer d'autres pas. L'article définit « finiment traitable » par un C intercalé dont le CSP est traitable, au sens de « résoluble en temps polynomial », et il suppose P ≠ NP dans tout le texte. Le théorème donne alors :
  - sans condition, que CSP(C) est NP-complet pour tout C fini intercalé ;
  - sous P ≠ NP, que fiPCSP(A, OU₅) n'est pas finiment traitable.
  
  C'est exactement ce que dit la démonstration (section 12 et écart 7). La conclusion reste une [Inférence], pour deux raisons. Elle repose sur la composition des homomorphismes. Elle suppose aussi que les polymorphismes du gabarit sont exactement les symétries pliées et idempotentes (fait 0.1 du cycle 82, que je n'ai pas réaudité).
- **[Inférence] BLP.** La conclusion ne demande pas le théorème, puisque l'arité 2 suffit (écart 6). La caractérisation de Barto, Bulín, Krokhin et Opršal (2021) n'a pas été relue, et son numéro de théorème n'est pas vérifié. Cette inférence ne sert à aucune décision du cycle.
- **P contre NP.** Le théorème n'a aucune conséquence pour P contre NP. Il porte sur un problème à promesse précis et sur une condition d'une méthode de dureté, et il ne classe pas le cas nº 16.

## 5. Sources

Ces travaux servent à décider ou à délimiter la portée. Chacun a une ligne dans `memoire/bibliographie.csv` :
- Asimi et Barto (2021), BIB-06958, « extrait lu (HTML v2, théorèmes 2, 6, 8 …) » ;
- Barto et Kozik (2012), BIB-06963 ;
- Banakh et Michno (2026), BIB-06962 ;
- Barto, Bulín, Krokhin et Opršal (2021), BIB-06965.

J'ai lancé `python3 -B memoire/verifier_bibliographie.py` sur la démonstration, la critique et la réponse : 9 citations repérées, 9 présentes, 0 manquante. Le contrôle passé sur ce rapport est consigné dans les attestations. La preuve formelle n'invoque aucun théorème externe : le préambule `Init` suffit.

## Attestations

Source — OK. Chaque travail cité pour décider (Asimi et Barto 2021, Barto et Kozik 2012, Banakh et Michno 2026, Barto, Bulín, Krokhin et Opršal 2021) a sa ligne dans `memoire/bibliographie.csv`. `verifier_bibliographie.py` ne signale aucune citation manquante sur la démonstration, la critique, la réponse et cet audit. J'ai relu le théorème 6 d'Asimi et Barto sur arXiv 2010.04618v2, et il est conforme à ce qui est rapporté. La preuve Lean n'importe rien.
Logique — OK. J'ai relu à la main le lemme 2 (k, b, L, q, ℓ | n), G3, M4 (R₄ = T₃ᶜ), Ta à Td et N9a à N9c. Mon programme rejoue les forçages et conflits de 9 à 151 sans les identités du texte. Les huit objections de la critique ont une réponse, et aucune correction ne touche la chaîne déductive, que le noyau Lean vérifie pour tout n.
Hypothèses — OK. (Sym), (Pli), (Id0) et (Rot) servent là où le texte le dit, et (Id1) est inutile mais présente dans la cible, ce qui renforce le résultat. Après l'objection 1, la nécessité de l'idempotence (témoin ¬MAJ_n) et du pliage (témoin OU) est correctement énoncée. « Pas finiment traitable » reste une [Inférence], sous P ≠ NP au sens d'Asimi et Barto, et BLP n'entre dans aucune décision.
Contre-exemple — OK. La recherche SAT de la critique (9 à 31), les certificats LRAT rejoués de l'expérience (A jusqu'à 101, B jusqu'à 63, C jusqu'à 251) et mon contrôle de chaînes ne trouvent aucune fonction à une arité impaire ≥ 9. À n = 7, la majorité satisfait toutes les hypothèses de la cible (`#eval` Lean et Python), ce qui montre que l'argument cesse bien sous 9 et que la cible n'est pas vide.
Formalisation — OK. Lean 4.24.0 (commit 797c613e, binaire 9544be23…b437), théorème `Cyc83.absence`, source `Cycliques.lean` SHA-256 1901bf4744860ecec4d8a7ea1a035cb50ae6835f2d7e5d19749529201e481e19 (égale au dépôt source-lean et au reçu), recompilée avec `-DwarningAsError=true` : code de retour 0. Axiomes imprimés : propext, Classical.choice, Quot.sound. Aucun sorry ni native_decide.
Correspondance — OK. Cible SHA-256 c1715df80df46ee03e4994b872aeafeaaac78bdb3779c243c95170c9ec2c9713, identique octet pour octet à l'énoncé de `Cyc83.absence`. J'ai comparé la cible à spec.md ligne à ligne. Les codes 7, 11, 12, 13, 17 et 18 lus au bit 4 − r redonnent exactement A, avec la ligne 1 à gauche. La condition ∃ r, f(ligne r) = true équivaut à « mot dans OU₅ », et le pliage et les deux égalités d'idempotence sont ceux de l'énoncé. La rotation est d'un cran, i ↦ (i + 1) mod n, sans réflexion. Les quantificateurs portent sur tout n impair ≥ 9 et toute f, avec la conclusion False. Les hypothèses ne sont pas vides (majorité à n = 7). La cible est équivalente à la question de l'énoncé, dans la branche de l'absence.

## Avis

**Portée exacte.** Pour tout n impair ≥ 9, le couple (A, OU₅) n'a aucune symétrie à la fois pliée, idempotente et invariante par la rotation d'un cran. Ce résultat est démontré, formalisé et vérifié par le noyau. Avec l'arité paire (cycle 82), il n'en existe à aucune arité ≥ 8. Le résultat ferme la voie de contre-exemple de la proposition 6 du cycle 82. Il ne démontre pas la condition 2-à-1 aléatoire de Banakh et Michno et ne dit rien de la borne C2, de la dureté du cas nº 16 ni de P contre NP.

**Objections résiduelles, aucune bloquante.**
1. La démonstration déposée garde les deux formulations fautives (objections 1 et 2). Les textes corrigés existent seulement dans la réponse. Le bilan, le registre et la fiche doivent reprendre les formulations corrigées : l'énoncé est faux sans idempotence, c'est-à-dire sans (Id0) ni (Id1), et la couverture des multiples de 3 dans l'annexe A vient de la réduction modulo m.
2. Les conséquences « pas finiment traitable » et BLP restent en [Inférence]. La première tient sous P ≠ NP, d'après le théorème 6 tel que je l'ai relu. Elle dépend aussi du fait 0.1 du cycle 82, que cet audit ne réexamine pas.
3. La séparation des rôles n'est pas établie par le registre. Tous les dépôts du cycle portent `session: null`, et les dossiers de travail du rédacteur, du contradicteur et de l'auditeur sont rangés sous le même répertoire de session du lanceur. Les contextes étaient distincts, mais tous les rôles viennent de la même famille de modèles (Claude Opus 5.5, origine `interne`). Le garant indépendant reste le noyau Lean, comme au cycle 79.
4. Le « non-vide » de la cible est établi par évaluation (`#eval`), et non par un théorème vérifié par le noyau. C'est suffisant pour l'audit. Le formaliseur pourrait l'ajouter en garde-fou lors d'une version ultérieure, comme au cycle 79.

**Niveau recommandé : 4**, pour l'énoncé du cycle tel que le fixe la cible.

## Coût

Environ 90 000 tokens pour cet audit (estimation de l'agent, non mesurée). Calcul mesuré :
- compilation Lean : 8,8 s de temps réel, puis environ 9 s pour l'impression des axiomes ;
- évaluation de non-vacuité : 11,7 s ;
- contrôle des chaînes : 22 s jusqu'à 151 ;
- une lecture d'arXiv 2010.04618v2.

Aucun solveur n'a été appelé, et aucun budget fixé n'a été atteint.
