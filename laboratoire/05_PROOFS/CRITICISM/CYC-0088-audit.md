<!-- CYC-0088 · audit · 7 décembre 2026 · Claude Opus 5.5 (claude-opus-5-5) · auditeur, contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du contradicteur, du formaliseur et de la direction · pièces lues en entier (SHA-256) : démonstration v2 05_PROOFS/DRAFTS/CYC-0088-v2.md e8a2bfd5b03a22a7e54d1fef3d1a818c0ee1f5ce17b3fc600d2ae6567fe5e915 (conforme) ; réponse 05_PROOFS/CRITICISM/CYC-0088-reponse.md b4e7f4bbc16a0d6584a013154961bca7434a7d665480759bbd531ed94a5138b5 (conforme) ; critique CYC-0088-critique.md 2c2b5dbb3f52… ; spec.md c4448f7c2604… ; 06_LEAN/CYC-0088/formalisation.md 48952439acad… ; Motif.lean 606a1c135124… ; experience.md 534afe170071… ; experience.py 14e53ce27767… ; complement_v2.py 1b9e512d2f4e… ; contradicteur/q4_checks.py 06a087bad592… ; sorties/experience.txt 61b094e7207a… ; sorties/complement_v2.txt b980b29b4adb… ; Paper.tex e67f1b60486e… (l. 58–80, 94–98, 156–168, 250–256, 280–350, 377–402, 446–452, 515–556, 595–602, 638–668, 684–760, 830–870, 1066–1082, 1284–1296, 1310–1314, plus recherche par mots sur l. 350–1294) ; fiches du 6 décembre (blocage « lire une séparation algébrique sur les bits ») et du 29 novembre (blocage de la partie multilinéaire) ; registre (C-494) ; QUALITY_GATES.md 3bae03c47d3f… · non lus : v1 (contrôlée par empreinte seulement), explorations, confrontation, notes-direction.md, memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement, base SQLite ouverte en lecture seule, rien écrit dans memoire/ ni dans le dossier du cycle hors ce rapport -->
# CYC-0088 · Audit de la démonstration v2 : ce que la branche d'étirement lit du circuit supposé

## Questions et réponses

**La v2 démontre-t-elle ce qu'elle annonce ?** Oui pour l'énoncé local. La table des lectures tient ligne à ligne sur la source. Les lemmes A et B, le corollaire du seuil, les témoins et le lemme R sont justes : je les ai refaits par un programme indépendant, et Lean les accepte. Les propositions M et C′ sont justes sous H1 et H2, à une correction de vocabulaire près (« circuit exact » y veut dire « circuit qui n'est pas de bord »). Les nouveautés de la v2 sont bien étiquetées : l'identité de Frobenius est démontrée ; son application aux §§ 4–5 reste une `[Inférence]` ; la classe de degré n^(1+2τ/3) reste une `[Inférence d'échelle]`.

**Le cycle répond-il à sa question ?** Oui. Le circuit supposé n'est lu qu'aux étapes 1 à 5. La seule donnée qui en sort ensuite est le vecteur des cases du motif (sorte S). L'étape d'identification (étape 4) est la première qui casse, au sens précis d'une règle d'inférence : un circuit de n portes, juste sur le cube, la réfute pour la cible m_(0…0). Pour f_n elle-même, à la taille du théorème, aucun témoin n'est possible sans résoudre la borne fonctionnelle. La v2 le dit, et c'est la bonne réponse : la branche ne s'applique pas aux circuits fonctionnels, sans devenir fausse.

**Quel niveau ?** Niveau 3 pour l'énoncé local principal. Niveau 3 pour C′ seulement comme implication « H1 et H2 ⇒ C′ ». Niveau 2 pour la voie Frobenius en caractéristique fixe, niveau 1 pour la classe de degré étendue. Q4 reste ouverte (niveau 1) ; ses réductions sont démontrées. Pas de niveau 4 : aucune cible Lean n'a été figée.

## Ce que le carnet savait déjà

Requêtes tapées le 7 décembre 2026 (index par le sens daté du 7 décembre, 11 h 44, non reconstruit) :

- `python3 -B memoire.py mots "défaut repliement motif"` : aucune fiche ne contient tous les mots ; les plus proches par mots rares sont hors sujet (familles 322, 161, 176, 084, 190, glace, pequalnp). La notion de défaut de repliement n'existe pas dans le carnet.
- `python3 -B memoire.py mots "circuit fonctionnel cube composante"` : deux fiches, le blocage du 6 décembre et le blocage de la partie multilinéaire. Lues en entier.
- `python3 -B memoire.py mots "VP VNP OpenAI étirement"` : une fiche, la résolution VP ≠ VNP par la géométrie métrique (preuve d'Anthropic), sans rapport avec la branche d'étirement.
- `mots_sens.py -k 10`, « La preuve de VP différent de VNP par étirement s'applique-t-elle à un circuit qui ne calcule f_n que sur les entrées booléennes ? » : blocage multilinéaire (rang 1), fiche 12, « deux preuves par la méthode », blocage du 6 décembre, fiche 05, résolution par la géométrie métrique, fiche 18, veille 379, panorama, concept « choisir le modèle de calcul ». Aucune ne contient la table des lectures, le défaut δ ou le lemme R.
- `mots_sens.py -k 10`, « Le lemme de rejeu par diagonalisation et comptage prouve-t-il une borne sur la partie set-multilinéaire, et que vaut-il pour l'élévation de Frobenius en caractéristique fixe ? » : concept « transporter un résultat », résolutions Deligne–Weil I, Riemann par relevés thêta, Stepanov–Bombieri, lemme de commutation, clique monotone, géométrie métrique, veille 194. Aucune ne traite le coût de l'évaluateur des l. 517–530 ni l'équivalence du lemme 3.2 avec la borne au motif.
- `python3 -B laboratoire/affirmations.py fragiles` : aucune affirmation fragilisée.

Ce que le carnet savait, et ce que j'en tire pour l'audit :

- **Fiche du 6 décembre, constat 1.** C'est le lemme A, en plus faible. Aucune contradiction. La fiche porte déjà la « précision du 7 décembre » qui applique l'objection 12 du contradicteur.
- **Fiche du 29 novembre, puce `[Inférence]` « bande intermédiaire ».** Elle dit que des corrections de degré assez bas laissent « la composante de degré n intacte ». La v2 précise ce point sans le contredire : une correction de degré ≤ n laisse les cases du motif justes, mais peut changer la composante de degré n hors du motif (lemme A5, témoin T3). La direction pourra relier les deux fiches.
- **Registre, C-494** (« aucun seuil de degré, par Strassen » ; statut Réfuté, CYC-0081). Pas de contradiction : C-494 porte sur le degré du circuit dans un calcul syntaxique. Le seuil de la v2 porte sur le **degré formel d'un circuit fonctionnel**, et seulement pour la lecture du motif. C'est un autre paramètre, comme le dit K5.
- Aucune fiche n'a déjà le résultat ; aucune ne le contredit.

## Contrôles refaits

Tous les programmes ont été copiés dans `/tmp/session` et lancés avec `python3 -I` (Python 3.14.8, macOS, arm64). Temps réels mesurés par `/usr/bin/time -p`.

| Contrôle | Résultat | Temps |
|---|---|---|
| Empreinte de la v2 | e8a2bfd5…e915 : conforme à l'attendu | — |
| Empreinte de la réponse | b4e7f4bb…38b5 : conforme à l'attendu | — |
| Empreintes des programmes | experience.py 14e53ce2…d0b6 (égale à celle d'experience.md) ; complement_v2.py 1b9e512d…761d ; q4_checks.py 06a087ba…15a1 | — |
| Empreintes des sorties déposées | experience.txt 61b094e7…98c8 (égale à experience.md) ; complement_v2.txt b980b29b…a9f8 | — |
| Dépôts figés du cycle (table `depots`, base ouverte en `mode=ro`) | 14 dépôts ; pour chacun, SHA-256 du contenu UTF-8 = colonne `empreinte`. Les fichiers de travail égalent leur dépôt, sauf `03_EXPLORATION/CYC-0088-C.md`, qui a une ligne vide finale de plus (23 980 octets contre 23 979). La v2 et la réponse ne sont pas des types de dépôt : cet audit fixe leurs empreintes | — |
| Rejeu experience.py | code 0, 52 316 contrôles ; sortie identique à la sortie déposée sauf la ligne du temps (3,14 s contre 3,27 s) ; mêmes décomptes du seuil (0/300 au degré ≤ n ; 65 à 265 sur 300 au degré n + 1) | 3,18 s |
| Rejeu complement_v2.py | code 0, 2 745 contrôles ; sortie identique sauf la ligne du temps (0,64 s contre 1,38 s) | 0,68 s |
| Rejeu q4_checks.py | code 0, 3 916 contrôles, sortie conforme à la critique | 0,11 s |
| Lean `Motif.lean` (copie dans le dossier temporaire ; binaire 9544be23…b437, Lean 4.24.0, commit 797c613e) | `-DwarningAsError=true` : code 0 ; sortie limitée aux 20 lignes `#print axioms` ; axiomes : propext, Classical.choice, Quot.sound au plus ; aucune occurrence de `sorry`, `admit`, `native_decide`, `axiom`, `set_option`, `implemented_by`, `extern`, `unsafe`, `opaque` | 4,51 s |
| Recalcul indépendant (`audit_recalcul.py`, 431 lignes, SHA-256 41ee5802…d878, bibliothèque standard, n'importe rien du cycle) | 7 245 contrôles, tous conformes (détail ci-dessous) | 0,46 s |
| Lecture de la source | tous les renvois qui portent un verdict sont conformes (section suivante) | — |
| Bibliographie, v2 et réponse | 13 citations repérées, 13 présentes, 0 manquante ; contrôle à la main des 11 travaux de la table des références de la v2 : chacun a sa ligne | — |
| Carnet | aucune fiche ne contient ni ne contredit le résultat (section précédente) | — |

**Ce que vérifie le recalcul indépendant**, pour n = 2 et 3, sur ℤ, F₂ et F₃ sauf mention :

- Lemme A : (A1)–(A2) sur des H homogènes aléatoires, avec m tiré dans [1, n] (composante juste, termes de degré ≥ n, nullité sur le cube) ; (A3) sur des produits de n + 1 générateurs par un polynôme quelconque ; (A4) ; (A5) direct sur g = P − ML(P) de degré ≤ n ; (A5) réciproque sur **tous** les monômes non multilinéaires de degré n.
- Lemme B sur des P = f_n + (élément aléatoire de I) de degré jusqu'à 2n + 2 : (B4), donc (B1) par Möbius sur les seules valeurs du cube ; (B1) par les coefficients ; (B2) et le degré ≥ n + 1 des termes du défaut ; (B3) ; « case juste ⇔ δ = 0 » ; formule (3) [m_x]P = Σ_T (−1)^(n−|T|) hom_n(P)(e_(x,T)).
- Témoins sur ℤ et F₂, coefficients tirés et tous égaux à 1 : la porte unique sur m_(0…0) (fonctionnelle, case nulle, degré n + 1) ; T1 (cases c_x si x₁ = 1, 0 sinon) ; C0 (cases nulles) ; T2 (degré n + 1, case (0…0) = c − 1, fausse) ; T3 (degré n, cases toutes justes, hom_n ≠ f_n) ; écart 1 du formaliseur ([C] = f_n + 1 a la bonne composante et n'est pas fonctionnel).
- Lemme R, réciproque, modulo 2 et 3.
- Q4 : cases d'un produit de n formes linéaires = per(M_x) ; identité (R-b) sur des P de degré jusqu'à n + 2.
- Frobenius : (Σ w)^(q−1) = Π_{k<u} (Σ w^(p^k))^(p−1) dans GF(2⁴), GF(3²) et GF(5²) (corps contrôlés), pour u = 1, 2, 3 ; développement explicite en chemins de u(p − 1) indices quand il compte au plus 5 000 chemins ; représentation régulière ρ additive et multiplicative sur GF(3²) et GF(5²).

**Une remarque sur la critique.** Elle écrit que la sortie relancée d'experience.py « a la même empreinte » que la sortie déposée. Ce n'est pas reproductible à l'octet : la dernière ligne contient le temps mesuré. Mon rejeu diffère de la sortie déposée par cette seule ligne. Cela ne change aucun résultat.

## Lecture de la source

Copie `Paper.tex`, révision 3344da59, SHA-256 e67f1b60…41c2 (conforme).

| Renvoi | Ce que dit le texte | Usage dans la v2 | Conforme |
|---|---|---|---|
| l. 70–73 | théorème de séparation, « even measuring approximation in degree n only » | hypothèse, étape 1 | oui |
| l. 96–97 | homogénéiser d'abord, à coût polynomial | étape 2, K1 | oui |
| l. 161–162 | « diagonalization against a linear bound at best » | chute (c) | oui |
| l. 165–167 | « charging essentially only degree per query … just one parse tree » | Q4, chute (c) | oui |
| l. 250–256 | 3^(O(d)) pour d sommets de l'expandeur, branche sans raccourcissement | objection 10 : simple analogie | oui |
| l. 289–299 | format universel Y, couverture de la composante de degré n de **tout** circuit de taille M, degré 2n − 1 en X | étapes 3 et 4 | oui |
| l. 308 | c, vecteur complet, nul hors du motif | définition du motif | oui |
| l. 310–323 | lemme 3.2 : p de poly(M) bits, matrices W_μ par monôme de degré ≤ L, entrées par comptage, F de degré ≤ L/(2n) | étape 14, C′, lemme R | oui |
| l. 328–337 | lemme 3.3 : c dans l'adhérence de l'image de Y | étapes 6 et 15, proposition M | oui |
| l. 339–341 | poids scalaires a^μ si c = Y(a) sur un petit corps premier | lemme R, C′ | oui |
| l. 343–347 | multiplier par Ω, e_∗Ω = 0 | étape 15 | oui |
| l. 377–402 | lemme 4.1 : p de longueur polynomiale, premier au déterminant | étape 7, caractéristique 0 | oui |
| l. 449 | « Fix one retained geometric point P » | étape 8 | oui |
| l. 517–530 | évaluation de Kronecker par la table homogène T_X ; le décalage Σ a^(e(ν)) c_ν est un conseil | étape 11 (sorte E sur le format ; le conseil dépend de c, pas du circuit) | oui |
| l. 553 | z = F(c), F sur 𝔽_p | étape 12 | oui |
| l. 599, 642, 663 | g_i^(q−1) dans Cartier ; H = 4(L + S + 2) ; q puissance de |E|, simplement exponentielle | objection 3 | oui |
| l. 686–723 | entrées de W : orthogonalité sur (E′)^×, chaque chemin évalue V(z) = bf Π g_i(z)^(q−1) par puissances binaires | objection 3 | oui ; dans le texte, g_i(z) est **une** valeur ; dans la voie π∘Y, elle coûte 4ⁿ évaluations, d'où le besoin du développement de Frobenius. Le diagnostic de la v2 est juste |
| l. 731–747 | processeur à n broches, table c_x ; F = contraction « slots indexed by x, other coefficient slots ignored » ; exécution primée avec Y(X) | H2 | oui |
| l. 834–836 | T = ⌊τ log n⌋, X₀ = r n^(1−τ/3), 2^T ≤ n^(10^(−7)) | budget, classe de degré | oui |
| l. 854–868 | lots : entrées x complétées « as in defining F », r cases de la sortie de degré n, une analyse par case au coût Õ(n) | H2, coût par requête | oui |
| l. 1072–1078 | V₀ = Õ(rn^(0,8)) ; O(2^(−T))Õ(rn) + O(V₀) = o(X₀) | budget | oui |
| l. 1292 | « The symbolic row has degree Rr ≤ L/(2n) » | objection 9 | oui ; avec des cases de degré 2D − 1, Rr(2D − 1) ≤ r² donne D ≲ r/(2R), exponentiel |

**« F ne lit que les cases du motif ».** Je confirme la lecture [lu] de H2. Les l. 731–732 et 742–746 indexent la table d'un processeur par x ∈ {0,1}ⁿ et ignorent les autres cases ; les l. 734, 843 et 858–860 complètent toujours x à n bits ; la l. 856 donne un facteur de degré 2n − 1 par processeur. J'ai aussi cherché les mots « circuit », « hypothetical », « border » et « homogeniz » dans les l. 350–1294 : ils n'y paraissent qu'aux l. 416 (historique), 505 (paramètres du format), 522 (table homogène du format) et 658 (homogénéisation d'une courbe). Le circuit supposé n'apparaît donc plus après la l. 347, ce qui confirme la colonne « lecture du circuit » de la table.

## Les objections du contradicteur, une à une

| Objection | Où la v2 la traite | Traitée ? | Rapprochement avec les expériences et mes contrôles |
|---|---|---|---|
| 1 · Taille des témoins | Q&R 1 ; table, ligne 4 ; « Témoin de petite taille » ; section « Ce que les témoins réfutent » | oui | complément v2, point 5 ; mon recalcul (porte unique sur m_(0…0)). L'équivalence « étape 4 restreinte ⇔ borne fonctionnelle » est juste : elle vient de C′ et ne demande rien de plus |
| 2 · Hrubeš et la conversion | R1 (Déduction, Ce qu'il ne décide pas) ; R4 (a) | oui, avec une précision restante (réserve 6) | — |
| 3 · Frobenius en caractéristique fixe | Q&R 3 ; ligne 13 ; « Jusqu'où la garantie se transporte » ; section « Objection 3 » ; R4 (b) | oui | identité vérifiée par le complément (GF(2⁸), GF(9), GF(25), F₇) et par mon recalcul (GF(16), GF(9), GF(25)) ; diagnostic confirmé sur les l. 699–722. L'application reste `[Inférence]`, ce que la v2 dit |
| 4 · Verdict de T3 | puce T3 : « tient après modification » | oui | experience.py et mon recalcul : T3 juste sur le cube, toutes les cases justes, hom_n ≠ f_n |
| 5 · « Ne survit pas » | Q&R 1 et 3 ; fin de « Ce que les témoins réfutent » ; titre de « Échelle » | oui | une recherche de « survit » dans la v2 ne trouve que la ligne qui annonce le changement |
| 6 · Lemme 3.2 « sans lecture » | lemme R ; ligne 14 ; dépendances en aval ; conséquences de C′ | oui, avec une précision (réserve 2) | complément v2, point 6 ; mon recalcul |
| 7 · Algébrisation | section « Filtre », coupée en « Démontré » et « Heuristique » ; « Limites » | oui | — |
| 8 · H2 marquée `[Inférence]` | « Ce que lit F ([lu]) » | oui | relu sur la source (section précédente) |
| 9 · l. 1292 | « Ce qui reste de la réparation », puce « La l. 1292 ne lie pas » ; R4 (b) | oui | calcul refait : D ≲ r/(2R) |
| 10 · Renvoi à la l. 255 | « Ce que le cycle ne décide pas », dernière puce | oui | l. 250–256 relues |
| 11 · Échelle | « Échelle, si la branche s'appliquait » | oui | P ≠ PSPACE et P ≠ ⊕P ajoutés ; condition sur les constantes et sur un raccourcissement en caractéristique 2 |
| 12 · Fiche de cadrage | écart 6 (transmise) | oui, hors v2 | la fiche du 6 décembre porte désormais la précision du 7 décembre |
| Écart 1 du formaliseur · hypothèse de T2 | corollaire, point 3 et sa remarque ; puce T2 | oui | complément v2, point 4 ; mon recalcul |
| Écart 2 · tout anneau commutatif | conventions ; en-têtes des lemmes | oui | Lean : `Lean.Grind.CommRing` |
| Écart 3 · B1 par B4 | lemme B réordonné ; preuve de A5 par (B0) | oui | `lemmeB1` passe par `alt_eval` et `alt_cube` |
| Écart 4 · m = n atteint | énoncé de (A2) | oui | — |
| Écart 5 · n ≥ 2 pour A5 réciproque | énoncé et preuve de (A5) | oui | mon recalcul parcourt tous les monômes non multilinéaires de degré n |

Le décompte de la réponse est juste : 17 points acceptés, aucun rejeté, et chacun est traité à l'endroit annoncé.

**Les nouveautés de la v2 et leur étiquette.**

- **Identité de Frobenius et développement en chemins** : démontrés (q − 1 = (p − 1)(1 + p + ⋯ + p^(u−1)), additivité de x ↦ x^(p^k)). Étiquette juste.
- **Voie π∘Y en caractéristique fixe** : `[Inférence]`, avec les obligations nommées (refaire la déformation du § 4 pour π∘Y ; vérifier que les autres termes des g_i se développent de même). J'en ajoute une, sans gravité : un chemin doit deviner les indices pour les h équations, soit h·u(p − 1)·2n bits, ce qui reste poly(M). Étiquette juste.
- **Classe de degré ≤ n^(1+2τ/3)** : `[Inférence d'échelle]`, sous un lemme 3.2 modifié (H1′) que personne n'a énoncé ni prouvé. J'ai refait le calcul : D ≲ 2^𝒯·n^(1−τ/3) ≈ n^(1+2τ/3), avec τ ≲ 10^(−7) par la l. 836. Étiquette juste ; seule la formule « gain réel » est trop forte (réserve 5).
- **Lemme R** : démontré, juste (réserve 2 sur la portée du quantificateur).
- **Objection 9** : calcul juste.

**Portée et échelle.** La v2 ne dit rien sur P contre NP, sauf « jamais P ≠ NP par les implications connues ». L'échelle ⊕P ⊄ P/poly, donc PSPACE ⊄ P/poly, EXP ⊄ P/poly, P ≠ PSPACE (et P ≠ ⊕P) est donnée dans une section intitulée « si la branche s'appliquait (ce qui n'est pas le cas) », qui commence par dire qu'elle est hypothétique. La v2 dit aussi que le résultat est « local » et que c'est « une lecture d'un texte ». C'est conforme.

## Réserves restantes

Aucune n'est bloquante pour le niveau 3 de l'énoncé local.

1. **« Circuit exact » dans C′** (l. 169, 260, 276, 307, 350, 454). La convention de la l. 57 dit « exact si [C] = f_n ». Dans C′, l'hypothèse est seulement π(hom_n([C])) = π(c), et la preuve n'utilise rien d'autre. « Exact » y veut donc dire « qui n'est pas de bord ». Lu à la lettre, le corollaire fonctionnel (l. 275) ne suivrait pas de C′. À corriger : « circuit (non de bord) ».
2. **Lemme R.** L'équivalence vaut quand l'existence de F porte sur des F qui ne lisent que le motif. C'est ce que fournit H2, mais il faut l'écrire. Avec un F quelconque, le sens direct serait faux : F peut lire une case hors motif où Y(a) et c diffèrent.
3. **H1 et H2 ensemble.** C′ et M utilisent « le lemme 3.2 avec le F construit au § 6 ». H1 porte sur l'énoncé du lemme, H2 sur sa preuve. La v2 le dit en substance (« sous (H2), et en prenant le lemme 3.2 pour vrai »), mais la dépendance envers la construction du § 6 mérite une phrase.
4. **Première réponse de « Questions et réponses ».** Elle énonce l'équivalence avec la borne fonctionnelle sans « sous H1 et H2, constantes dans un petit corps ». Le corps du texte le précise.
5. **« C'est un gain réel »** (l. 332), pour une extension qui est `[Inférence d'échelle]` sous H1′. Écrire « gain possible, sous H1′ ».
6. **Deux conversions confondues** (R1 et R4 (a)). « Fonctionnel → défaut nul » et « SIZE ⊆ SML(VP) » sont voisines mais différentes. La première, appliquée à f_n, donnerait une borne pour la fonction a ↦ f_n(a) mod 2, à 2n bits. La seconde donnerait une borne pour x ↦ c_x mod 2. Les deux fonctions sont dans ⊕P : la conclusion ⊕P ⊄ SIZE(2^(n^(Ω(σ)))) `[Inférence]` reste juste, mais la fonction nommée dépend de la conversion.
7. **Couverture Lean** (l. 94 : « points 1 à 3 du corollaire vérifiés en Lean »). La seconde phrase du point 2 n'a pas d'énoncé Lean séparé, et le degré formel n + 1 du point 3 n'est contrôlé qu'à n = 3. `formalisation.md` le dit correctement.
8. **Notation.** π désigne à la fois la projection sur le motif et les broches (proposition M, C′). Cela gêne la lecture, pas la preuve.
9. **Sources secondaires.** Hrubeš 2016 n'est lu qu'en résumé ; Bürgisser 2024 et Aaronson 2009 ne sont lus que par le bibliothécaire ou de mémoire. Ils servent R1, l'échelle et le filtre, pas les verdicts de la table. L'homogénéisation est aussi affirmée par le texte lui-même (l. 96–97, 294–296).
10. **Dépôts.** La v2 et la réponse ne sont pas figées dans la base, car `labo.py` n'a pas de type pour elles : cet audit fixe leurs empreintes. Le fichier de travail de l'exploration C diffère de son dépôt par une ligne vide finale ; le dépôt fait foi.

## Niveau par partie

| Partie | Niveau | Motif |
|---|---|---|
| **Énoncé local principal** : table R2/R3 ; étape 4 première cassure, comme règle d'inférence, avec un témoin de n portes ; lemmes A et B ; corollaire du seuil (justes si et seulement si δ = 0, toujours en degré formel ≤ n, faux dès n + 1) ; témoins T1, C0, T2, contre-témoin T3 ; expérience R5 | **3** | Démonstration complète en langage mathématique, critiquée, corrigée et revue ici. Toutes les lignes de la table qui portent un verdict sont conformes à la source. Lemmes et témoins refaits par un programme indépendant, et vérifiés en Lean sur tout anneau commutatif. Portée locale bien déclarée. Pas de niveau 4 : aucune cible figée, et les tailles et la table ne sont pas formalisées |
| **Proposition C′** (avec la proposition M et le lemme R) | **3, comme implication « H1 et H2 ⇒ C′ »** ; pas de niveau propre pour C′ seule | La preuve en sept pas est juste ; je l'ai refaite, y compris le marquage de ∗ sur une broche réelle et le morphisme ρ. Le lemme R est démontré, avec la précision de la réserve 2. C′ seule hérite du statut non vérifié du lemme 3.2 d'OpenAI (H1), qui est hors périmètre. La correction de vocabulaire de la réserve 1 est à faire |
| **Voie Frobenius et classe de degré étendue** | identité : démontrée (lemme annexe) ; **voie π∘Y en caractéristique fixe : 2** ; **classe de degré ≤ n^(1+2τ/3) : 1** | La voie π∘Y est une démonstration partielle, avec ses obligations nommées : déformation du § 4, autres termes des g_i. La classe étendue repose sur un lemme 3.2 modifié (H1′) qui n'est ni énoncé ni prouvé, et sur une estimation de budget |
| **Q4** | question ouverte : **1** ; réductions (R-a) à (R-d), motif « permutation », inclusion VP_sml ⊆ SML(VP) ⊆ VNP_sml : démontrées et contrôlées | Aucune construction ne place f_n dans SML(VP) ni hors de SML(VP). La preuve d'OpenAI n'est pas mise en défaut par ce cycle, ce que la v2 dit |

## Références

| Clé | Œuvre | Usage dans cet audit | Lecture |
|---|---|---|---|
| OpenAI 2026 | *VP and VNP are different*, TeX du 23 novembre 2026, révision 3344da59 | toutes les lignes contrôlées | [lu] plages de l'en-tête |
| Hrubeš 2016 | *On Hardness of Multilinearization and VNP-Completeness in Characteristics 2*, ACM ToCT 9(1), doi:10.1145/2940323 | réserves 6 et 9 | non lu ; d'après la v2 |
| Bürgisser 2024 | *Completeness classes in algebraic complexity theory*, arXiv:2406.06217 | homogénéisation (réserve 9) | non lu ; d'après la v2 |
| Strassen 1973 | *Vermeidung von Divisionen* | homogénéisation | non lu |
| Aaronson 2009 | Aaronson et Wigderson, *Algebrization: A New Barrier in Complexity Theory*, doi:10.1145/1490270.1490272 | filtre d'algébrisation | non lu ; d'après la v2 |
| Valiant 1979 | *Completeness classes in algebra* | Q4, SML(VP) ⊆ VNP_sml | non lu ; d'après la critique |
| Valiant 1986 | Valiant et Vazirani, *NP is as easy as detecting unique solutions* | échelle | non lu ; d'après la v2 |

Programmes de l'auditeur : `/tmp/session` (SHA-256 41ee5802115be699bc56692007575064e66354064cdc76089b446634b6dcd878) et `/tmp/session` (SHA-256 fa08a62f8757c831772e807a257370a2b41b658ba168e17da794a6240e022444), bibliothèque standard, dans le dossier temporaire de session.

Source — OK. Copie Paper.tex conforme à la révision 3344da59 (SHA-256 e67f1b60…41c2) ; chaque renvoi qui porte un verdict (l. 70–73, 161–167, 289–299, 308, 310–347, 377–402, 449, 517–530, 553, 599, 642, 663, 686–723, 731–747, 834–836, 854–868, 1072–1078, 1292) relu et conforme ; les sources secondaires (Hrubeš 2016, Bürgisser 2024, Aaronson 2009) ne portent aucun verdict de la table et sont marquées par leur statut de lecture ; toutes ont leur ligne dans `memoire/bibliographie.csv`.
Logique — OK. Les lemmes A et B, le corollaire, le lemme R, les propositions M et C′ (sous H1 et H2) et l'équivalence « étape 4 restreinte ⇔ borne fonctionnelle » conservent leurs quantificateurs ; refaits pas à pas ; les réserves 1 à 6 sont des corrections de formulation qui ne cassent aucune implication de l'énoncé local.
Hypothèses — OK. Modèle de l'énoncé figé respecté (calcul fonctionnel sur {0,1}^(2n), aucune hypothèse de degré, caractéristique 0 et F₂ traitées) ; les hypothèses ajoutées H1, H2 et H1′ et les conditions sur le corps des constantes sont explicites ; la portée locale est déclarée ; rien n'est affirmé sur P contre NP.
Contre-exemple — OK. Témoins refaits de façon indépendante (porte unique sur m_(0…0), T1, C0, T2, T3, et [C] = f_n + 1 non fonctionnel) sur ℤ et F₂ pour n = 2, 3 ; cas dégénérés attaqués (T3 à n = 2 avec un produit vide, degré ≤ n contre n + 1, parité des c_x sur F₂) ; critique indépendante faite ; trois programmes du cycle rejoués à l'identique hors ligne du temps.
Formalisation — OK. Lean 4.24.0 (commit 797c613e, binaire 9544be23…b437) accepte `Motif.lean` (SHA-256 606a1c135124f676b7ed5f89ef8f37cc8aee6c0191a701a191ffc2a166773b3e, égal au dépôt source-lean) avec `-DwarningAsError=true`, code 0 ; `Cyc88.principal` et les lemmes dépendent au plus de propext, Classical.choice et Quot.sound ; aucun sorry, admit, native_decide ni axiom.
Correspondance — RÉSERVE. Aucune cible Lean n'a été figée, donc pas de rapprochement de cible au sens du niveau 4 ; j'ai comparé à la main `lemmeA2`, `seuil`, `lemmeA5`, `lemmeA5_hom`, `lemmeB1` à `lemmeB4`, `corollaire_iff`, `sqVar_fonctionnel` et `temoinT2_general` aux énoncés français des lemmes A et B et du corollaire : ils concordent (tout anneau commutatif, hypothèse fonctionnelle sous forme de valeurs, aucune hypothèse de degré), mais les tailles, la table et le degré n + 1 du point 3 (contrôlé à n = 3 seulement) restent hors de Lean ; cette réserve ne bloque pas le niveau 3.
