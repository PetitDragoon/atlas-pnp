<!-- CYC-0094 · bibliothécaire (phase 2) · 9 décembre 2026 · modèle claude-opus-5-5, contexte neuf · lus : spec.md (en entier), fiche et démonstration v2 du cycle 88 (en entier), dossiers cadrage-c496-anteriorite.md et ingredient.md (en entier), Paper.tex l. 55–110, 150–175, 244–350, 725–890, 1040–1110, 1240–1317 · non lu : notes-direction.md · aucune opération git, aucun téléchargement, aucun PDF ouvert · rien écrit dans memoire/ hors du CSV d'attente de ce dossier -->
# CYC-0094 · Sources et antériorité : le degré formel au-delà de n dans la borne d'étirement de VP ≠ VNP

Niveaux de lecture : `[lu]` (texte lu), `[lu par extraits]`, `[résumé seulement]` (résumé ou notice), `[de mémoire]` (non vérifié ce jour). Toute déduction de mon cru porte `[Inférence]`. Les renvois « l. » portent sur la copie locale `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex` (SHA-256 e67f1b60…41c2, recalculée ce jour, identique à celle du cycle 88).

## Questions et réponses

**L'état initial annoncé, D(n) = n + o(n^σ/log n), est-il juste ?** Oui. Je le démontre ci-dessous par la chaîne « théorème d'étirement + proposition C′ du cycle 88 + repliement par dérivées de Hasse », en caractéristique p quelconque, 2 comprise. La preuve donne même un peu mieux : D(n) = n + ⌊c·n^σ/log₂ n⌋ pour toute constante c < 1/(1 − σ). C'est aussi la limite exacte de cette méthode : au-delà, le nombre de motifs d'excès dépasse à lui seul la taille 2^(n^σ).

**Un théorème publié donne-t-il la cible D = 2n, ou au moins D = n + 1 ?** Non. Aucune borne inférieure fonctionnelle publiée ne porte sur des circuits de profondeur quelconque, à aucun degré formel au-dessus de n. Les modèles à degré borné de la littérature (multi-r-ic, degré individuel borné) sont en profondeur 4 ou 5, ou en calcul exact. Depuis le 3 décembre, aucune suite publique du texte d'OpenAI ne traite le cas fonctionnel.

**Où est la première implication qui manque pour aller plus loin ?** Il y a deux voies. Par le repliement, il faudrait une conversion de coût 2^(o(n^σ)) pour un excès k ≫ n^σ/log n ; aucune n'est connue. Par le rejeu, il faut un lemme de rejeu pour un format qui lit la somme des coefficients de chaque support (H1′). Sur le texte, la première ligne qui ne se transporte pas telle quelle est l'algorithme par lots des l. 854–866, avec « One parse costs Õ(n) ». Ensuite, l'inégalité de longueur des l. 1074–1076 est la seule contrainte serrée que j'ai trouvée. Elle laisse passer D = 2n et D = n^(1+ε) pour ε < 2τ/3 environ `[Inférence]`.

## Ce que le carnet savait déjà

Index par le sens : `~/.cache/second-cerveau/pnp/manifeste.json` daté du 9 décembre 2026 à 0 h 18. La fiche la plus récente date du 9 décembre à 0 h 16 : l'index est à jour.

**Requêtes par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`) :

1. « Replier les exposants en trop d'un circuit de degré n plus e pour retrouver la partie multilinéaire, coût en fonction de l'excès » : la fiche de cadrage C-496 (rang 1, section « Antériorité »), le blocage du 6 décembre, le blocage de la partie multilinéaire, le blocage « grouper les requêtes du rejeu », la fiche du cycle 88, la veille OpenAI 273, « deux preuves de VP ≠ VNP par la méthode », le concept « difficulté de mesurer la complexité », la fiche 14, le blocage « recombiner les blocs ».
2. « Le lemme de rejeu de VP différent de VNP peut-il payer le degré formel D au lieu de n par requête, budget de longueur chargée » : la fiche de cadrage C-496 (rang 1, « Le budget, relu sur le texte »), le blocage « grouper les requêtes », la fiche du cycle 88, « deux preuves », les concepts « difficulté de mesurer » et « borner les ressources », le blocage du 6 décembre, la résolution VP ≠ VNP par la géométrie métrique, les fiches 12 et 05.
3. « Borne inférieure fonctionnelle sur le cube pour des circuits de degré formel borné au-dessus de n en caractéristique 2 » : la fiche de cadrage C-496 (rang 1), le blocage du 6 décembre, le blocage de la partie multilinéaire, le concept « borner les ressources », la sensibilité par le spectre, le concept « choisir le modèle de calcul », le dépôt Breuker, la veille OpenAI 379, la fiche du cycle 88, la méthode de magnification.

**Requêtes par les mots** (`python3 -B memoire.py mots …`) :

- `"degré formel repliement Hasse"` : la seule fiche qui contient les trois mots est le cadrage C-496.
- `"Hasse"` : le cadrage C-496 et deux résolutions sans rapport avec les circuits (Stepanov–Bombieri, ETH par déformation et interpolation).
- `"multilinéarisation"` : le blocage « grouper les requêtes », le blocage du 6 décembre, la fiche du cycle 88, la résolution ETH par remplacement spectral, le cadrage C-496.
- `"Williams 2016b"` : le blocage « grouper les requêtes » et le cadrage C-496.

**Lus en entier** : la fiche de cadrage C-496, la fiche du cycle 88, la démonstration v2 du cycle 88, le blocage « grouper les requêtes du rejeu », le blocage de la partie multilinéaire, le blocage du 6 décembre, les dossiers `route-algebrique-2026-12-08/cadrage-c496-anteriorite.md` et `ingredient.md`.

**Ce que le carnet savait, et qui sert ici :**

1. **Seuil exact du cycle 88** (C-495, niveau 3). La lecture au motif est juste si et seulement si le défaut de repliement δ est nul, en particulier en degré formel ≤ n. Elle casse dès n + 1.
2. **Lemme B** (cycle 88, vérifié en Lean sur tout anneau commutatif). Si P vaut f sur le cube, avec f multilinéaire, alors Σ_(supp m = S) [m]P = [m_S]f pour tout support S.
3. **Proposition C′** (cycle 88, niveau 3 comme implication, sous H1 et H2). On suppose un raccourcissement strict en caractéristique p > 0, et E_C un corps fini de caractéristique p d'arithmétique poly(M). Alors, pour n assez grand, aucun circuit à constantes dans E_C, de taille s avec O(s·n²) ≤ M, ne vérifie π(hom_n([C])) = π(c) modulo p.
4. **Le repliement par dérivées de Hasse.** Il est énoncé par la direction au cadrage, puis contrôlé sur de petits cas par le bibliothécaire de route, en caractéristiques 2 et 3. Son coût est C(2n + e, e)·poly(n), d'où l'annonce D ≤ n + o(n^σ/log n). Jusqu'ici, il n'avait ni preuve écrite ni calcul de la fenêtre.
5. **Le budget du rejeu** (cadrage C-496, relu par la direction, `[Inférence]`). Avec un coût Õ(D) par analyse, on obtient D ≲ n^(1+2τ/3) par les l. 1072–1078, et la contrainte V₀ est plus faible.
6. **Antériorité** (dossiers du 8 décembre). Aucune borne fonctionnelle connue pour des circuits généraux. Hrubeš 2016 ne mord pas à l'échelle 2^(n^σ). Williams 2016b facture le degré par point. Raz 2026 est la seule suite publique, et elle porte sur le non commutatif.

**Ce qu'il ignorait :**

- la preuve écrite du repliement et sa fenêtre exacte, c·n^σ/log₂ n avec c < 1/(1 − σ) ;
- le constat que la voie par repliement n'utilise **aucun** énoncé modifié du texte ;
- la liste ordonnée, sur le texte, des énoncés à modifier pour la voie H1′, avec la première ligne qui ne se transporte pas ;
- les modèles multi-r-ic (Kayal 2018, Chillara 2020), la borne en profondeur 5 sur petits corps de Armand 2026 et la détection de monômes multilinéaires par algèbre de groupe (Koutis 2016).

## Théorème le plus général et déduction

### Source retenue

**OpenAI 2026**, *VP and VNP are different*, révision 3344da59 `[lu]` sur les l. 244–350, 725–890, 1040–1110 et 1240–1317. Le théorème est utilisé à travers la proposition C′ du carnet.

- **Théorème d'étirement** (l. 282–286). Si un raccourcissement strict existe dans la caractéristique considérée, le coût de bord de f_n dépasse 2^(n^σ) pour un σ > 0 et pour tout n assez grand.
- **Lemme de rejeu** (l. 310–323). Il porte sur le format universel Y, de degré 2n − 1 en ses paramètres (l. 288–299), et sur des poids W_μ calculables par comptage. Son énoncé est universel en W et ne mentionne aucun circuit supposé.
- **Lecture au motif** (l. 742–746, [lu] au cycle 88). F ne lit que les cases indexées par x.

Aucun théorème **publié** ne donne la cible, même pour D = n + 1 (voir « Sources examinées »). Le résultat le plus général disponible est donc cette chaîne, qui combine le texte d'OpenAI et deux pièces du carnet.

### Hypothèses et leur traduction dans le modèle du cycle

| Hypothèse | Ce qu'elle dit | Traduction dans CYC-0094 | Statut |
|---|---|---|---|
| Raccourcissement strict en caractéristique p (l. 283, 301–303) | donnée fixe du texte | hypothèse de la question, admise | admise par l'énoncé |
| H1 : lemme de rejeu (l. 310–323), pour p fixé | son énoncé et sa preuve ne dépendent pas du circuit supposé | utilisé **tel quel**, au format Y de degré n, appliqué au circuit replié C′, homogène de degré n | admis par l'énoncé (son énoncé ne dépend pas du circuit) |
| H2 : F ne lit que π(y) | lecture au motif | inchangée | `[lu]` au cycle 88 |
| Circuit exact de taille s, avec O(s·n²) ≤ M, constantes dans F_p, π(hom_n) = π(c) | hypothèse de C′ | satisfaite par C′, construit à partir du circuit fonctionnel C | démontré ci-dessous |
| C fonctionnel, deg [C] ≤ n + k, constantes dans F_p | modèle de l'énoncé | entrée du repliement | modèle |

Un point compte pour R2 et R3. Cette voie **ne réénonce aucun énoncé des §§ 3 à 9**. Elle n'utilise le lemme de rejeu que pour un circuit de degré n. La conversion se fait entièrement en amont, sur le circuit supposé `[Inférence]`.

### Déduction

C'est la preuve de l'état initial. Elle est rédigée dans la section suivante.

## État initial (R1)

### Énoncé

> **Théorème 0 (état initial).** Soit p un premier fixé (p = 2 compris). On suppose qu'un raccourcissement strict existe en caractéristique p, et l'on admet H1 et H2. Soit σ = ρ/2 la constante du texte (l. 306). Fixons c ∈ ]0, 1/(1 − σ)[ et σ′ ∈ ]0, σ[, et posons k(n) = ⌊c·n^σ/log₂ n⌋. Alors, pour tout n assez grand, aucun circuit arithmétique C à constantes dans F_p ne vérifie à la fois deg [C] ≤ n + k(n), une taille ≤ 2^(n^σ′), et C(a) = f_n(a) mod p pour tout a ∈ {0,1}^(2n).

Ce théorème **confirme** l'annonce D(n) = n + o(n^σ/log n) de l'énoncé, et le « o » peut être remplacé par c < 1/(1 − σ). `[Inférence]` : la preuve est de moi. Elle reprend l'idée (a) du cadrage, qui n'était qu'esquissée. Elle demande une relecture par le contradicteur.

### Lemme H (repliement par dérivées de Hasse, sur tout anneau commutatif)

**Notations.**

- Les 2n variables sont notées Z_j, j ∈ [2n].
- Pour m ≥ 0, la dérivée de Hasse D_j^(m)P est le coefficient de t^m dans P(Z + t·e_j). Elle est définie sur tout anneau, sans division, et D_j^(m) Z^β = C(β_j, m)·Z^(β − m·e_j) si β_j ≥ m, et 0 sinon.
- Pour κ ∈ ℕ^(2n), on pose O_κ = Π_(j ∈ supp κ) Z_j·D_j^(1+κ_j). Les facteurs portent sur des variables distinctes et commutent.
- On pose enfin Φ_k(P) = hom_n(Σ_(|κ| ≤ k) O_κ P).

**Énoncé.** Si deg P ≤ n + k, alors pour tout ensemble S de n variables, [m_S] Φ_k(P) = Σ_(supp m = S) [m]P.

**Preuve.**

1. Image d'un monôme. O_κ Z^β = Π_(j ∈ supp κ) C(β_j, 1 + κ_j) · Z^(β − κ) si β_j ≥ 1 + κ_j pour tout j ∈ supp κ, et 0 sinon.
2. Antécédents de m_S. Ce terme vaut c·m_S si et seulement si β − κ = 1_S. Cela force β = 1_S + κ et supp κ ⊆ S, car β_j − κ_j = 1 pour j ∈ supp κ. Le coefficient vaut alors Π C(1 + κ_j, 1 + κ_j) = 1, dans tout anneau.
3. Contribution totale. [m_S] Σ_(|κ|≤k) O_κ P = Σ_(supp κ ⊆ S, |κ| ≤ k) [Z^(1_S + κ)]P. Comme m_S est de degré n, prendre hom_n ne change pas ce coefficient.
4. Bijection. Les monômes de support S et de degré ≤ n + k sont exactement les Z^(1_S + κ), avec supp κ ⊆ S et |κ| ≤ k. Comme deg P ≤ n + k, la somme porte sur tous les monômes de support S. □

**Corollaire.** Si P(a) = f_n(a) sur le cube et deg P ≤ n + k, alors π(Φ_k(P)) = π(c) : les cases du motif sont justes. On applique le lemme B (B1) du cycle 88 aux supports S_x.

Les monômes qui ne sont pas de la forme 1_S + κ donnent, après O_κ, des monômes non multilinéaires ou de degré ≠ n. Leurs coefficients binomiaux, parfois nuls modulo p, n'atteignent aucune case du motif.

### Coût du repliement

Les coûts suivants sont des `[Inférence]` fondées sur des énoncés lus.

- **Une dérivée de Hasse.** On substitue Z_j ↦ Z_j + t, on homogénéise en le degré en t jusqu'à m, on garde la composante t^m, puis on pose t := 1. Le coût est O(s·m²) : c'est l'homogénéisation de Strassen 1973, sous la forme du lemme 4 de Hrubeš 2016 `[lu, au carnet]` et de la proposition 2.2 de Bürgisser 2024. On ajoute une porte pour multiplier par Z_j.
- **Un opérateur O_κ.** Les tailles se multiplient. Comme |supp κ| ≤ |κ| ≤ k et (2 + κ_j)² ≤ e^(2(1+κ_j)), on obtient s·A^(|supp κ|)·Π_j (2 + κ_j)² ≤ s·B^k, pour des constantes absolues A et B.
- **La somme.** Il y a N_k = C(2n + k, k) vecteurs κ ∈ ℕ^(2n) avec |κ| ≤ k. Le hom_n final coûte un facteur O(n²).
- **Total.** taille(C′) ≤ A′·s·C(2n + k, k)·B^k·n².
- **Constantes.** Le repliement n'introduit que 0 et 1 : les constantes restent dans F_p. C′ est homogène de degré n.

Si l'on restreint κ aux vecteurs dont le support touche au plus une variable par groupe, il en reste au plus 2^k·C(n + k, k). L'ordre de grandeur ne change pas.

### Preuve du théorème 0

1. On suppose qu'un tel C existe, de taille s ≤ 2^(n^σ′). Par le corollaire, C′ = Φ_(k(n))(C) a π(hom_n(C′)) = π(c), et ses constantes sont dans F_p.
2. On applique la proposition C′ du cycle 88 avec E_C = F_p. Elle exige O(taille(C′)·n²) > M = 2^⌈n^σ⌉, donc s > 2^(n^σ)/(A″·C(2n + k, k)·B^k·n⁴).
3. Fenêtre. C(N, k) ≤ (eN/k)^k. Pour k = ⌊c·n^σ/log₂ n⌋ et n grand :
   - log₂ C(2n + k, k) ≤ k·[(1 − σ)·log₂ n + log₂ log₂ n + log₂(3e/c)] = c(1 − σ)·n^σ + O(n^σ·log log n/log n) ;
   - k·log₂ B = O(n^σ/log n).
   - Donc log₂ s > (1 − c(1 − σ) − o(1))·n^σ − O(log n). Cette quantité dépasse n^σ′ pour n assez grand, puisque c(1 − σ) < 1 et σ′ < σ. C'est une contradiction. □

### La fenêtre est la limite exacte de cette méthode

- Pour c > 1/(1 − σ), on a log₂ C(2n + k, k) ≥ k·log₂((2n + k)/k) > n^σ pour n grand. La borne de l'étape 2 devient triviale.
- Contrôle numérique (`/tmp/session`, Stirling en domaine logarithmique, mesuré à moins d'une seconde) : le plus grand k admissible, rapporté à n^σ/((1 − σ)·log₂ n), vaut 0,97 à 0,98 pour log₂ n = 1 000, 0,998 pour log₂ n = 10 000, et 1,000 pour log₂ n = 100 000 (σ = 0,01). La constante du facteur B^k ne change pas la limite.
- **Pour D = 2n** (k = n) : C(3n, n) = 2^((3·h(1/3) + o(1))·n) ≈ 2^(2,75·n), où h est l'entropie binaire. Cette quantité dépasse 2^(n^σ), et la méthode échoue.

### Les exemples limites de l'énoncé, pour cette voie

| Exemple | Ce que donne le repliement |
|---|---|
| D = n | k = 0 et C′ = hom_n(C) : on retrouve le corollaire fonctionnel du cycle 88 |
| D = n + 1, témoin C₀ + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) | k = 1 suffit. Le contrôle rejoué ce jour répare le témoin Z_(1,0) → Z_(1,0)² : 4 = 2^(n−1) cases fausses avant, 0 après, pour n = 3, sur F₂ et F₃ |
| D = 2n, monômes de support S à exposants ≥ 2 | Z^(2·1_S) demande κ = 1_S, |κ| = n, d'où un coût ≥ C(3n, n) |
| D = n^(1+ε) | hors de portée de cette voie |

### Contrôle rejoué

Le script du bibliothécaire de route, `/tmp/session`, est du code du carnet. Je l'ai relancé avec `python3 -I` : 14,0 s mesurées, sortie dans `…/scratchpad/biblio-cyc94/controle_a_rejeu.txt`. Les résultats sont identiques à ceux du 8 décembre :

- identité Z·D^(1+k)Z^m sur F₂, F₃ et F₅ : 135 cas, 0 écart ;
- circuits fonctionnels avec n ≤ 3 et e ≤ 2 : motif juste dans 170 cas sur 170, sur F₂ comme sur F₃ ;
- nombre de vecteurs κ égal à C(2n + e, e) dans tous les cas ;
- degré n + e + 1 traité avec e = 1 : motif faux dans 37 cas sur 57 (F₂) et 33 sur 62 (F₃).

Les limites restent celles du dossier de cadrage : n ≤ 3, et des instances construites. Le programme R5 du cycle devra recalculer le tout depuis les définitions.

### Portée

- Le résultat est local et conditionnel aux énoncés admis du texte. En caractéristique 0 à constantes entières, on se ramène à un petit premier fixe admissible p₀, comme au cycle 88 ; l'énoncé du cycle fixe p.
- Sur F₂, il couvre les circuits booléens sur {∧, ⊕, 1} dont le polynôme formel sur F₂ a un degré ≤ n + c·n^σ/log₂ n. C'est un modèle à degré borné, pas une classe booléenne générale `[Inférence]`.
- Un résultat du cycle ne compte comme progrès que s'il dépasse cette fenêtre.

## Première implication qui manque

### Voie A · Un repliement moins cher

**L'implication qui manque.** Pour k(n) ≫ n^σ/log n, il faudrait que tout circuit fonctionnel de degré ≤ n + k et de taille s ait un circuit de taille s·2^(o(n^σ)) dont les cases du motif sont justes.

- **Ce qui est connu.** Aucun coût publié ne porte sur un repliement paramétré par l'excès. Les set-multilinéarisations (Raz 2013, Limaye 2021, Forbes 2024) coûtent une exponentielle du nombre de blocs, ici n. Hrubeš 2016 rend la multilinéarisation complète VNP-difficile à partir de représentants de degré O(N), mais avec une perte polynomiale qui ne mord pas à l'échelle 2^(n^σ) (dossier `ingredient.md`). Il n'y a donc ni outil ni obstruction.
- **Une technique voisine qui fait l'opération inverse** `[Inférence]`. La détection de monômes multilinéaires par algèbre de groupe (Koutis 2016, `[résumé seulement]`) coûte O*(2^k) pour un degré k. En caractéristique 2, elle **annule** les monômes à carré au lieu de les **replier**. Elle extrait donc [m_S]P, c'est-à-dire la case que l'identification lit déjà et que le défaut δ fausse. Elle ne fournit pas la somme de support.
- **Pourquoi le gain ne vient pas d'une simple composition** `[Inférence]`. Composer k opérateurs « sommés sur toutes les variables », comme Σ_j Z_j·D_j^(m), redonne Σ_κ O_κ seulement par des identités de type Newton, qui divisent par k! et échouent en caractéristique p. Je n'ai trouvé aucun repliement de coût 2^(O(k))·poly(n, s).

### Voie B · Le rejeu au format par sommes de support (H1′)

Le format Y^Σ est celui du cycle 88. Pour un circuit de degré ≤ D, sa coordonnée x est Σ_(supp m = S_x) [m]. Par le lemme B, tout circuit fonctionnel de degré ≤ D à constantes dans F_p donne Y^Σ(a) = π(c) sur le motif. Le lemme R du cycle 88 conclut alors, sans les §§ 4–5 et sans Frobenius, **si** le lemme de rejeu vaut pour Y^Σ. C'est H1′.

**Énoncés du texte à modifier, dans l'ordre logique, avec la contrainte que chacun impose à D.** `[Inférence]` : lecture des l. 244–350, 725–890, 1040–1110 et 1240–1317 seulement. Les §§ 4–5, 7 et 9 n'ont pas été relus ligne à ligne. R2 reste à faire par le cycle.

| Ordre | Passage | Ce qui change | Contrainte sur D |
|---|---|---|---|
| 1 | Format Y, l. 288–299 | palettes de portes pour chaque degré ≤ D ; une sortie désignée par degré de n à D ; coordonnée = somme de support ; degré en X ≤ 2D − 1, non homogène | taille de l'homogénéisation O(s·D²) ≤ M |
| 2 | Énoncé du lemme de rejeu, l. 310–323 | « degré ≤ L/(2n) » devient « degré ≤ L/(2D) » pour que F(Y^Σ(X)) reste de degré ≤ L en X | D ≤ r/(2R), exponentiel, sans effet (avec la l. 1292) |
| **3** | **Algorithme par lots, l. 854–866** | **« guess one ordered parse per slot. Validate that leaves match the specified Z-monomial » devient : une analyse ordonnée à d ∈ [n, D] feuilles, validée par son support (chaque Z_(i,xᵢ) au moins une fois, aucune autre variable). « One parse costs Õ(n) » devient Õ(D). Le degré total des exposants par équipe, r(2n − 1), devient variable, ≤ r(2D − 1)** | **coût d'équipe Õ(rD) au lieu de Õ(rn)** |
| 4 | Compilation, l. 868 | B = n^0,2 inchangé ; t = Õ(rn^0,8) devient Õ(rD·n^(−0,2)) | aucune directe |
| 5 | Application aux réseaux par lots, l. 1068–1076 | V₀ = Õ(rn^0,8) devient Õ(rD·n^(−0,2)) ; W + λZ = Õ(rn) devient Õ(rD) ; la borne O(2^(−T))·Õ(rD) + O(V₀) = o(X₀) | **D = o(2^T·n^(1−ξ)/polylog)**, et D = o(n^(1,2−ξ)) |
| 6 | Temps d'une équipe vive, l. 1092–1093 et 1263–1265 | les termes O(rn^0,82) et O(rn^0,95) croissent au plus comme D/n | restent sous la limite du compilateur r·n^(1−ξ/2)/2 tant que D ≤ n^(1,04) environ, à vérifier |
| 7 | Degré de la ligne symbolique, l. 1292 | Rr(2D − 1) ≤ L | sans effet pour D polynomial |

Les ports d'un processeur (l. 842–847) et les champs de littéraux et de broches ne dépendent pas de D. La l. 830 annonce « generous polynomial slack except in the total width of exterior links ». Cela confirme que la ligne 5 est la seule serrée.

**La première implication non justifiée par le texte est la ligne 3.** Le texte démontre le dénombrement des analyses à n feuilles, validées contre un monôme fixé, au coût Õ(n). L'énoncé « le compte des analyses à ≤ D feuilles validées par leur support vaut Σ_(supp m = S_x) [m]Y^Σ, au coût Õ(D) » n'y figure pas. `[Inférence]` : il paraît direct. Le support se vérifie par un tableau de n bits, avec les mêmes outils que les « bit array checks » de la l. 864. Mais c'est un réénoncé, exigé par l'énoncé du cycle.

La ligne 5 vient ensuite : c'est la seule contrainte que j'ai trouvée qui consomme la marge.

- **Base du logarithme.** Si T = ⌊τ·log₂ n⌋, alors 2^T ≥ n^τ/2, et la condition s'écrit D ≤ n^(1 + 2τ/3 − o(1)). Si log est le logarithme naturel, 2^T ≈ n^(0,69τ), et l'on obtient D ≤ n^(1 + 0,36τ − o(1)). Le texte ne précise pas la base : c'est à fixer par le cycle.
- **Cible D = 2n.** Il suffit que 2^T ≫ n^ξ·polylog, ce qui vaut dans les deux lectures. La cible D = 2n, et même D = c·n, tient donc dans le budget avec une marge n^(Ω(τ)) `[Inférence]`. C'est la même conclusion que le cadrage.
- **Cible haute.** ε explicite : par exemple ε = τ/2 (lecture log₂) ou ε = τ/3 (lecture naturelle). Les polylogarithmes sont absorbés dans O(n^(ξ/100)) (l. 838).

**Ce que je n'ai pas pu vérifier.**

- Le lemme d'époque (§ 7) et le nettoyage des liens extérieurs (§ 9) peuvent dépendre de t ou de la charge par cellule autrement que par les quantités des l. 1068–1080.
- La « reconstruction publique » de la l. 1092 doit rester dans le budget vif pour un t plus grand.
- Ce sont les points de R2 à couvrir.

## Sources examinées

| Clé | Œuvre | Ce qu'on en tire ici | Lecture |
|---|---|---|---|
| OpenAI 2026 | *VP and VNP are different*, révision 3344da59 | théorème d'étirement, lemme de rejeu, format, budget | `[lu]` l. 55–110, 150–175, 244–350, 725–890, 1040–1110, 1240–1317 |
| Hrubeš 2016 | *On Hardness of Multilinearization, and VNP-Completeness in Characteristics Two* (ToCT 9(1) ; ECCC TR15-067) | lemme 4 (homogénéisation) ; absence d'obstruction à l'échelle 2^(n^σ) | `[lu]` au carnet le 8 décembre (texte extrait) ; non relu ce jour |
| Strassen 1973 | *Vermeidung von Divisionen* | homogénéisation, coût O(s·m²) | `[de mémoire]`, par Hrubeš 2016 et Bürgisser 2024 |
| Bürgisser 2024 | *Completeness classes in algebraic complexity theory* (arXiv:2406.06217) | proposition 2.2 | `[lu]` au carnet ; non relu ce jour |
| Forbes 2016 (Forbes, Kumar et Saptharishi) | *Functional lower bounds for arithmetic circuits…* (arXiv:1605.04207) | bornes fonctionnelles en profondeur 3 et 4 seulement | `[lu par extraits]` au carnet |
| Hakoniemi 2024 | *Functional Lower Bounds in Algebraic Proofs…* (arXiv:2412.20114) | seule borne fonctionnelle au-delà de la profondeur 4 : profondeur constante, degré individuel O(log log n) | `[lu par extraits]` au carnet |
| Chillara 2021 | *Functional lower bounds for restricted arithmetic circuits of depth four* (ECCC TR21-105) | profondeur 4, degré individuel borné | `[résumé seulement]` au carnet |
| Kumar 2015 | homogène de profondeur 5 sur corps finis (arXiv:1507.00177) | évaluations sur F_q^n | `[résumé seulement]` au carnet |
| Armand 2026 (Armand, Behera et Tavenas) | *Lower Bounds for Depth-5 Algebraic Circuits with Bounded Fan-in of Top Product Gates* (ECCC TR26-104, 24 juin 2026) | borne 2^(Ω(√d)) en profondeur 5 sur petits corps finis, par évaluations de dérivées décalées ; aucune mention du cube ni du degré formel | `[résumé seulement]`, page ECCC lue ce jour |
| Kayal 2018 (Kayal, Saha et Tavenas) | *On the Size of Homogeneous and of Depth-Four Formulas with Low Individual Degree*, Theory of Computing 14(16) | modèle multi-r-ic : (n/r^1,1)^(Ω(√(d/r))) en profondeur 4, calcul exact | `[résumé seulement]`, page de la revue lue ce jour |
| Chillara 2020 | *On Computing Multilinear Polynomials Using Multi-r-ic Depth Four Circuits*, STACS 2020 | exp(Ω(log² n)) pour r < n^0,2, profondeur 4, calcul exact | `[résumé seulement]`, page DROPS lue ce jour |
| Raz 2013, Limaye 2021, Forbes 2024 | set-multilinéarisation | coût exponentiel en le nombre de blocs | `[résumé seulement]` au carnet |
| Koutis 2016 (Koutis et Williams) | *LIMITS and Applications of Group Algebras for Parameterized Problems*, ACM TALG 12(3), art. 31 ; ICALP 2009 | détection de monômes multilinéaires de degré k en O*(2^k) ; annule les carrés au lieu de les replier | `[résumé seulement]`, notices lues par la recherche ce jour ; algorithme `[de mémoire]` |
| Williams 2016b | *Strong ETH Breaks With Merlin and Arthur* (arXiv:1601.04743) | gabarit « le degré par requête » | `[lu par extraits]` au carnet |
| Raz 2026 | *Exponential Lower Bounds for Non-Commutative Circuits* (ECCC TR26-359, 3 décembre) | seule suite technique publique ; non commutative | `[résumé seulement]` au carnet ; liste ECCC relue ce jour |
| Zhou 2026 | *Asymptotic Spectral Geometry and the Complexity of Tensors* (arXiv:2611.38525, v3 du 7 décembre) | dit « retrouver » VP ≠ VNP par des prix spectraux ; rien sur le cube, le calcul fonctionnel ni le degré formel | `[résumé seulement]`, page /abs/ lue ce jour |
| Kalai 2026, Fu 2026b | Möbius-pseudo-aléatoirité ; produits de cubiques sur le cube {−1, 1}ⁿ | pas de borne fonctionnelle générale | `[résumé seulement]` au carnet |
| Grigoriev 2000 | profondeur 3 dans l'algèbre des fonctions F_q^n → F_q | ancêtre du cadre fonctionnel | `[de mémoire]`, au carnet |
| Valiant 1983 (Valiant, Skyum, Berkowitz et Rackoff) | rééquilibrage en profondeur O(log s·log D) | portée sur F₂ | `[de mémoire]` |

**Suites publiques du texte d'OpenAI après le 24 novembre 2026** (vérifié ce jour) :

- **Dépôt openai/math** `[lu]`, page des commits. Après le 24 novembre, il n'y a que la fusion du 25 novembre (révision 3344da59, « November 24 manuscripts ») et un ajout du 5 décembre sur les sphères exotiques. Aucun commit ne nomme le manuscrit VP ≠ VNP. Les fichiers touchés n'ont pas été listés.
- **Liste ECCC 2026** `[lu par extraits]`, rapports TR26-350 à 364. Le seul rapport sur les circuits arithmétiques est Raz 2026. Aucun ne porte sur le calcul fonctionnel, la multilinéarisation ou le degré formel.
- **Recherches web génériques** : elles n'ont rien rendu sur un repliement paramétré par l'excès ni sur une borne fonctionnelle à degré formel borné.

**Non trouvé :**

- une borne fonctionnelle pour des circuits de profondeur quelconque à degré formel ≤ n + 1, 2n ou n^(1+ε) ;
- un repliement « support → monôme multilinéaire » de coût sous-exponentiel en l'excès ;
- une analyse publiée du budget du rejeu d'OpenAI.

Notices nouvelles : `memoire/bibliographie-a-integrer/2026-12-09-route-algebrique-cyc94.csv` (Armand 2026, Kayal 2018, Chillara 2020, Koutis 2016, Zhou 2026).
