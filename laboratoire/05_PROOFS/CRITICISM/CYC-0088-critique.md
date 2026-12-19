<!-- CYC-0088 · contradicteur (phase 7) · 2026-12-07 · claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du formaliseur et de la direction · lus : spec.md, DRAFTS/CYC-0088.md, experience.md et experience.py (relancé), Paper.tex révision 3344da59 (SHA-256 e67f1b60…41c2 ; l. 1–918, 1060–1095, 1250–1317), fiche de cadrage du 6 décembre, fiches « deux preuves » et « blocage multilinéaire » · non lus, par consigne : explorations, confrontation, dossier du bibliothécaire, notes-direction.md · calculs propres : /tmp/session (3 916 contrôles) · aucune opération git, rien écrit dans memoire/ -->
# CYC-0088 · Critique de la démonstration : ce que lit la branche d'étirement, et ce que valent les verdicts

## Questions et réponses

**La table des verdicts tient-elle ?** Oui sur le fond. La seule donnée que la branche tire du circuit supposé est bien le point c′ placé dans l'image du format Y, et la preuve n'en lit ensuite que les cases du motif. L'étape d'identification est bien la première qui casse. Trois corrections sont à faire : les témoins ne sont « petits » que relativement à un circuit exact ; T3 relève de « tient après modification » ; et la conclusion « la branche ne survit pas » doit dire qu'elle ne s'applique plus, pas que le théorème devient faux.

**La lecture au motif est-elle sûre, et que prouve-t-elle alors ?** Elle est sûre : un processeur a n broches binaires, sa table est indexée par x ∈ {0,1}ⁿ, et aucune autre case ne peut être lue (l. 731–746, 843, 858–860). Avec des poids scalaires, le lemme de rejeu est même **équivalent** à la borne au motif : il affirme exactement que π(c) n'est pas atteint par π∘Y sur un petit corps. En caractéristique fixe p, je pense que la garantie se transporte aussi aux circuits de bord et aux grandes constantes, par π∘Y et l'additivité de Frobenius `[Inférence]`. En caractéristique 0, hors constantes entières, elle reste ouverte.

**La lecture au motif prouve-t-elle trop (Q4) ?** Je ne tranche pas. L'extraction au motif d'un circuit de taille s est une somme de Möbius, sur n bits, de valeurs d'un circuit de taille O(s·n²) en 3ⁿ points partiels. Une réponse positive pour f_n ne contredit donc aucun résultat connu. Une réponse négative est exactement ce qu'affirme le lemme 3.2, et elle n'entraîne aucune borne booléenne connue. La force supplémentaire est la portée naturelle d'une diagonalisation par comptage, qui facture Õ(n) par arbre d'analyse. Ce n'est pas un indice d'erreur.

## Statut de lecture et ce que le carnet savait déjà

**Sources.**
- OpenAI 2026, `Paper.tex`, révision 3344da59, empreinte contrôlée (SHA-256 e67f1b60…9841c2) : [lu] l. 1–918, 1060–1095 et 1250–1317. Non lu : l. 919–1059 et 1096–1249 (détails des §§ 7–9). Chaque renvoi de ligne qui porte un verdict ci-dessous a été relu sur la copie.
- Hrubeš 2016, Aaronson et Wigderson 2009, Bürgisser 2024, Forbes, Kumar et Saptharishi 2016, Baker 1975, Valiant et Vazirani 1986, Valiant 1979, Lang et Weil 1954 : non relus ici. J'en cite de mémoire, en le marquant, ou d'après la fiche du 6 décembre.
- Expérience : relancée avec `python3 -I` depuis le dossier temporaire. Code 0, 52 316 contrôles, 3,32 s. La sortie a la même empreinte que celle déposée (61b094e7…98c8), et le programme aussi (14e53ce2…e7d0b6).

**Requêtes au carnet** (7 décembre ; index par le sens daté du 7 décembre, 11 h 44).
- `memoire.py mots "set-multilinéaire extraction coefficient"` : aucune fiche ne contient les trois mots ; les plus proches sont le blocage du 6 décembre, le blocage multilinéaire, IP = PSPACE et la parité hors de AC⁰[p]. Aucune ne traite l'extraction au motif.
- `mots_sens.py -k 10`, « La partie set-multilinéaire d'un petit circuit arithmétique peut-elle valoir un polynôme de VNP ? » : blocage du 6 décembre (rang 1), « deux preuves » (§ Autres questions), résolution VP ≠ VNP par la géométrie métrique, fiche 12, blocage multilinéaire, parité hors de AC⁰[p], magnification. Aucune ne pose Q4.
- `mots_sens.py -k 10`, « Frobenius en caractéristique p : élever une somme à la puissance q − 1 sans développer, chemins de comptage » : fiches sur Riemann, Stepanov–Bombieri, Deligne, veilles 031, 208, 009. Aucune ne traite le coût de l'évaluateur des l. 517–530.

Fiches lues en entier : la fiche de cadrage du 6 décembre et le blocage multilinéaire. Lue en partie : « deux preuves par la méthode » (§§ Questions et réponses, Ce qui a débloqué, Autres questions). Le carnet savait que les deux preuves lisent une partie de l'expression formelle. Il ignorait l'équivalence du lemme 3.2 avec la borne au motif, ainsi que la remarque de Frobenius ci-dessous.

## Tâche 1 · Critique générale

### 1.1 Hypothèses de la construction que la démonstration utilise réellement

| Hypothèse | Où elle sert | Statut |
|---|---|---|
| Le circuit supposé n'entre qu'au point de couverture (l. 294–296) et à la conclusion (l. 343–347) | toute la table (lectures « directe » et « à travers l'identification ») | [lu] : après la l. 299, le texte ne parle plus que de c, de Y et des matrices W |
| Homogénéisation en O(s·n²), sans condition de degré | étape 2, corollaire, C′ | standard ; la couverture des l. 294–296 l'affirme aussi |
| Les scalaires absorbés restent dans le corps des constantes | C′, étape 2 de la preuve | juste : ce sont des valeurs de sous-circuits sans entrée |
| H1 : lemme 3.2 vrai tel qu'énoncé | propositions M et C′ | hors périmètre ; voir § 2.2, c'est **toute** la borne |
| H2 : F ne lit que les cases du motif | propositions M et C′, contre-témoin T3 | confirmé par le texte (§ 2.1) |
| Lemme 3.3 en un point c̃ de l'adhérence, avec π(c̃) = π(c) | transport de C′ (bord, grandes constantes) | ouvert dans la démonstration ; § 2.3 propose une voie en caractéristique fixe |

Les lemmes A et B et le corollaire n'utilisent que l'algèbre élémentaire de l'idéal I = (Z² − Z). Je les ai refaits sans trouver de faute. Le lemme A5 est juste pour **tous** les monômes multilinéaires de degré n, et pas seulement pour ceux du motif. Mes identités (3) et (4) ci-dessous recoupent B1 et B4 sur 240 polynômes aléatoires de degré allant jusqu'à 2n + 2, sur ℤ, F₂ et F₃.

### 1.2 Les verdicts, un par un

- **Étape 2 (homogénéisation), tient.** Juste.
- **Étape 3 (mise au format), tient et livre c′.** Juste. La couverture vaut pour tout circuit de taille M, sans hypothèse sur f_n.
- **Étape 4 (identification), casse.** L'argument est juste, avec deux réserves.
  - *Taille des témoins.* T1, C0 et T2 ont la taille s + 1, s + 2 et s + n + 2, où s est la taille d'un circuit **exact** de f_n. Le seul circuit exact explicite est le circuit naïf, de taille de l'ordre de n·2ⁿ, bien au-delà de M = 2^⌈n^σ⌉. Dans le régime du théorème, aucun témoin explicite n'est donc donné pour f_n. Sous H1 et H2, c'est même forcé : par C′, un circuit fonctionnel de f_n de taille ≤ M/O(n²) à petites constantes aurait automatiquement un motif faux. L'étape 4, restreinte à cette taille, est donc vraie si et seulement si un tel circuit n'existe pas. Son statut est alors celui de la borne fonctionnelle elle-même. La démonstration le dit pour l'implication globale (H), mais pas au moment où elle présente les témoins.
  - *Ce qui reste un vrai témoin.* L'étape est une règle d'inférence qui n'utilise rien de f_n. Elle est donc réfutée, à petite taille, par n'importe quelle cible set-multilinéaire g qui a un petit circuit exact : T1 appliqué à ce circuit est fonctionnel, de taille s + 1, et faux sur le motif. Exemple : g = m_(0…0), circuit de n − 1 portes ; T1 donne Z_(1,0)²·Z_(2,0)⋯Z_(n,0), de n portes, juste sur le cube, de case nulle. C'est ce témoin qu'il faut citer pour « casse avec un témoin de petite taille ». Les témoins sur f_n en illustrent la forme.
- **Contre-témoin T3.** La démonstration écrit « la branche ne casse pas pour T3 ». Lu à la lettre, le lemme 3.3 demande que c tout entier soit dans l'adhérence (l. 329). Pour T3, c′ ≠ c : l'étape 4 littérale casse donc aussi. Elle est réparée par la proposition M (appliquer le lemme 3.3 en c′, puis H2), sans coût. Le bon verdict pour T3 est « tient après modification ».
- **Étapes 5 à 13, tiennent (pour c′).** Juste. Pour l'étape 7, une précision : si les constantes sont transcendantes, c′ n'est pas un point de ℚ̄ et le lemme 4.1 ne s'applique pas tel quel. La démonstration le marque `[Inférence]`. Le § 2.3 donne une voie qui évite ce lemme.
- **Étape 14 (lemme 3.2), tient sans condition, lecture « aucune ».** Juste formellement : le lemme quantifie sur toutes les familles W. Mais le § 2.2 montre que, pour W bâti sur les constantes du circuit, ce lemme **est** la borne au motif. Il faut donc corriger la colonne « lecture » : aucune dans la preuve du théorème 3.1, où W vient du lemme 3.3 ; directe dans la proposition C′, où W = ρ(a^μ).
- **Étape 15, tombe avec l'étape 4.** Juste. Le calcul avec C0 (F(c)Ω = e_∗Ω si F est homogène) est exact, mais sans portée.

### 1.3 Ordre logique et lectures omises

J'ai cherché une lecture du circuit en amont de l'étape 4 qui casserait plus tôt. Je n'en trouve pas.
- L'hypothèse « de bord » (l. 71–72, 284, 344) n'a pas d'équivalent naturel pour un circuit fonctionnel. La démonstration la remplace par l'hypothèse fonctionnelle, ce qui est le choix de l'énoncé. Si l'on voulait une version « de bord fonctionnelle », la condition [C_ε] ≡ f_n mod I est fermée dans un format de taille fixe, car le degré y est borné. La limite reste donc fonctionnelle, et le verdict ne change pas.
- La l. 325 (suites non bornées de n) et la l. 344 ne lisent rien d'autre.
- Les avis des §§ 4–5 (décalages de la l. 522, choix de la l. 489) dépendent de c, pas du circuit.
- Dans les plages que j'ai lues du § 6 (l. 725–918) et du § 9 (l. 1250–1294), le circuit n'apparaît plus. Je n'ai pas lu les l. 919–1059 et 1096–1249. Le texte annonce que le § 7 « ne dépend pas des fonctions dans les boîtes » (l. 884–885).

La table n'omet donc aucune lecture dans les plages que j'ai lues.

### 1.4 Prouvé, testé, ouvert

- **Conclusion.** Prouvé : lemmes A et B, corollaire du seuil, invalidité de l'inférence de l'étape 4 (témoin T1 sur m_(0…0), ou sur f_n à taille exponentielle), proposition M. C′ est prouvée sous H1 et H2. Testé (n ≤ 4) : les témoins sur f_n et la frontière du degré n + 1. Ouvert : la borne fonctionnelle elle-même, Q4, le transport en caractéristique 0.
- **Coût.** Les tailles annoncées sont justes : T1 a s + 1 portes, T2 s + n + 2 (l'entrée n'est pas une porte), l'homogénéisation O(s·n²), et les conversions par interpolation ou pliage coûtent 2ⁿ·(s + n) ou 3ⁿ·s. La valeur de seuil « n + 1 » porte sur le **degré formel** de la représentation, pas sur la fonction.
- **Découverte de la structure.** Le découpage en lectures V, E et S est vérifiable ligne à ligne. La seule lecture interprétative est H2, que je confirme au § 2.1. La notion de défaut δ est juste, et le seuil est exact (B2 avec T2).

### 1.5 Une forme plus générale, en retirant une hypothèse

- **Blocs quelconques.** Les lemmes A5 et B et le corollaire valent mot pour mot pour toute cible set-multilinéaire, avec des blocs de taille quelconque : le défaut porte sur les monômes de même support que la case.
- **Formule des cases par les valeurs** (contrôlée, script q4_checks.py). Pour tout polynôme P, sans condition de degré, et tout x :
  - (3) [m_x]P = Σ_{T⊆[n]} (−1)^(n−|T|) hom_n(P)(e_(x,T)) ;
  - (4) Σ_{T⊆[n]} (−1)^(n−|T|) P(e_(x,T)) = Σ_{supp m = S_x} [m]P, c'est-à-dire B4 sans hypothèse fonctionnelle.
  La case lue par la preuve est donc la formule (4) appliquée à hom_n(P) au lieu de P. Le défaut δ_x est exactement l'écart entre les deux. C'est la forme la plus nette du constat de la démonstration.
- **Extension du corollaire au degré n^(1+ε)** `[Inférence]`. En caractéristique fixe, on peut remplacer les cases par les sommes de support (4). La rupture (b1) disparaît alors (§ 5). Le corollaire fonctionnel s'étendrait aux circuits de degré formel D ≲ n^(1+O(τ)), si le budget du rejeu admet des arbres d'analyse de taille Õ(D). Ce budget n'a pas été vérifié.

## Tâche 2 · La lecture au motif et la proposition C′

### 2.1 Ce que lit F, dans le texte

- **l. 731–732** : « a processor has n bit ports and is to have table c_x ». La table d'un processeur est indexée par ses n bits.
- **l. 742–746** : F est la contraction avec table symbolique, « slots indexed by x, other coefficient slots ignored ». L'exécution primée met « the same coordinate of Y(X) » à la place de c_x.
- **l. 734 et 843** : « unused ports forced », « pad all fields ». Les n broches portent toujours un mot x complet, et les champs inutilisés sont forcés.
- **l. 858–860** : « use the resulting processor inputs x (padded as in defining F) to specify the r requested slots of the degree-n output ». Le rembourrage est celui des l. 734 et 843 : il complète x à n bits. Il ne désigne pas d'autres cases.
- **l. 856 et 1292** : l'exposant total d'une équipe vaut r(2n − 1), et la ligne symbolique a le degré Rr. Il y a donc un facteur par processeur, et chaque facteur est une case de degré n de degré 2n − 1 en X : c'est la forme exacte des cases du motif.
- Raison structurelle : il y a C(3n − 1, n) > 2ⁿ monômes de degré n en 2n variables, et n bits ne peuvent en indexer que 2ⁿ. « Indexed by x » ne peut désigner que les m_x, conformément à la l. 308.

**Verdict.** H2 n'est pas une inférence fragile. C'est la seule lecture compatible avec l'architecture. Je propose de la marquer [lu, l. 731–746 et 858–860] et non `[Inférence]`.

### 2.2 La déduction C′, et une équivalence qui en change la portée

J'ai refait les sept pas de C′.
- La représentation régulière ρ est un homomorphisme de 𝔽_p-algèbres.
- La borne deg F_π(Y(X)) ≤ (2n − 1)L/(2n) < L garantit que toutes les matrices utiles existent.
- Le marquage de ∗ sur une broche réelle est nécessaire : sur une broche de rembourrage, l'égalité se lit 0 = 0.
- Les entrées a^μ se calculent en poly(M) par puissances binaires, puis se réalisent par comptage, comme aux l. 719–721.

La preuve est juste sous H1 et H2.

**Lemme R (ajout du contradicteur, démontré).** Prenons des poids scalaires 1 × 1, W_μ = a^μ avec a ∈ 𝔽_p^h. Le lemme 3.2 dit alors : « il existe F, de degré ≤ L/(2n) en les cases, avec F(c) − F(Y(a)) = 1 ». Sous H2, cela équivaut à π(Y(a)) ≠ π(c).
- *Sens direct* : c'est C′.
- *Réciproque* : si Y(a) et c diffèrent en une case ν du motif, F(y) = (y_ν − Y(a)_ν)/(c_ν − Y(a)_ν) est de degré 1 et convient.

**Conséquence.** Pour les circuits exacts à constantes dans un petit corps, le lemme 3.2 n'est pas un lemme technique : il **est** la borne inférieure au motif, obtenue par diagonalisation. Le lemme de bord et les §§ 4–5 ne servent qu'au passage aux circuits de bord et aux grandes constantes. La remarque des l. 339–341 le dit en creux. Vérifier H1 revient donc à vérifier tout le théorème. Et Q4 éprouve directement la diagonalisation des §§ 6–9, comme l'écrit la démonstration.

### 2.3 Jusqu'où la garantie se transporte

- **Constantes entières, caractéristique 0.** On peut aller plus loin que la démonstration. Un raccourcissement en caractéristique 0 se réduit modulo tout premier hors d'une liste finie fixe (l. 301–303). On peut donc réduire modulo un **petit premier fixe** p₀, indépendant de n, et appliquer C′ en caractéristique p₀. La démonstration choisit un p de poly(M) bits ; les deux marchent.
- **Caractéristique fixe p, circuits de bord et constantes de grand degré : voie π∘Y** `[Inférence]`, argument détaillé.
  1. Si c̃ ∈ adhérence(Y) et π(c̃) = π(c), alors π(c) ∈ adhérence(π∘Y), car π est linéaire. On applique les §§ 4–5 à l'application π∘Y, de même degré 2n − 1, au point π(c), qui est entier. On n'a besoin ni d'un c̃ défini sur un petit corps, ni du lemme 4.1 en caractéristique p.
  2. La forme D_a devient Σ_x a^(e(x))(Y_(ν(x))(X) − c_x) + …. Par (3), chaque Y_(ν(x))(X) = Σ_T ± T_X(e_(x,T)) est une somme de 2ⁿ évaluations bon marché du tableau homogène. Donc g_i est une somme de 2^(O(n)) termes, chacun évaluable en poly(M).
  3. La démonstration dit que cette voie « casse », car g_i entre par la puissance g_i^(q−1) (l. 599, 703). C'est faux en caractéristique fixe. Puisque q = p^u, on a g^(q−1) = Π_{k<u} (g^(p^k))^(p−1), et g^(p^k) = Σ_x w_x^(p^k) par Frobenius. Le développement donne une somme dont chaque terme se désigne par u·(p − 1) indices de n + 1 bits. Or u = log_p q = poly(M), puisque q est simplement exponentiel (l. 663). Un chemin devine ces indices et le point z de la formule d'orthogonalité (l. 709), puis calcule un produit de poly(M) valeurs. Les entrées des matrices restent donc des comptages de coût poly(M) par chemin, comme l'exige le lemme 3.2. Le script q4_checks.py contrôle l'identité de Frobenius sur GF(2⁸) et GF(3).
  4. Le lemme 5.1 s'applique à A = G(π∘Y(X)), régulière de valeur G(π(c)) ∈ 𝔽_p. Avec H2, la conclusion des l. 343–347 suit.
  Conclusion `[Inférence]` : en caractéristique fixe, sous H1 et H2, aucun circuit de bord de taille ≤ M/O(n²), à constantes quelconques de 𝔽̄_p, n'a une partie set-multilinéaire de degré n qui tend vers f_n. La réserve Q6 est levée dans ce cas, si l'argument résiste à l'auditeur.
- **Caractéristique 0, constantes transcendantes ou algébriques de grand degré, circuits de bord : reste ouvert.** Le lemme 4.1 s'applique à π∘Y au point entier π(c). Mais il impose un premier p de poly(M) bits, choisi premier à un déterminant de taille simplement exponentielle (l. 392–402). Avec un tel p, le facteur (p − 1) du développement de Frobenius est exponentiel, et l'astuce ne marche plus. Une voie par un point c̃ défini sur un petit corps demanderait de contrôler son corps de définition. Le théorème de Lang et Weil 1954 (de mémoire) donne des points sur des extensions de taille 2^(poly(M)), mais seulement pour une composante géométriquement irréductible définie sur ce corps. Je n'ai pas de preuve.
- **z ∈ 𝔽_p à la l. 553.** z = F(π(c)) ∈ 𝔽_p, puisque F est sur 𝔽_p et que c est entier. Aucun problème.

## Tâche 3 · Q4 : la lecture au motif prouve-t-elle trop ?

On note SML(P) la partie de multidegré (1, …, 1) par blocs, et SML(VP) l'ensemble des SML(C_n) pour des circuits C_n de taille polynomiale, sans variable auxiliaire.

### 3.1 Reformulations exactes (démontrées, contrôlées pour n = 2, 3)

- (R-a) SML(P) = [t₁⋯tₙ] P(t_i Z_(i,b)), quel que soit le degré de P. C'est la piste de l'énoncé.
- (R-b) SML(P) = Σ_{S⊆[n]} (−1)^(n−|S|) hom_n(P)|_{blocs hors de S mis à 0}. On a donc SML(C) en taille 2ⁿ·O(s·n²), et SML(VP) ⊆ VNP_sml : c'est une extraction de coefficient au sens du critère de Valiant (Valiant 1979).
- (R-c) Pour chaque case, formule (3) : [m_x]C = Σ_T (−1)^(n−|T|) K(T, x|_T), avec K(T, y) = hom_n(C)(e_(y,T)). Le point e_(x,T) ne dépend que de T et de la restriction x|_T. La case est donc une somme de Möbius, sur les n bits de T, des valeurs d'un circuit homogène de taille O(s·n²) en 3ⁿ points partiels.
- (R-d) Sur 𝔽_q, avec des constantes dans 𝔽_q, les valeurs d'un circuit en des points booléens se calculent par un circuit booléen de taille poly(s, log q). On a donc SML_(𝔽_q)(s) ⊆ Σ_n∘SIZE(poly(s)) : les fonctions x ↦ Σ_{T⊆[n]} ± B(T, x|_T) mod p, avec B booléen de taille poly(s). Cette classe contient SIZE(s) : on prend B(T, y) = 0 si T ≠ [n].

### 3.2 Ce qui rend l'extraction liée puissante (exemples démontrés)

- **Permanent, blocs de taille n.** Prenons les blocs « lignes » {X_(i,1), …, X_(i,n)}. Alors SML(Π_j Σ_i X_(i,j)) = per(X). Pour des blocs de taille n, la projection SML d'une formule de taille n² est donc VNP-complète (hors caractéristique 2).
- **Blocs binaires.** Le produit Π_{j=1}^N (Σ_i Π_k Z_((i,k), j_k)) a pour partie SML l'indicatrice des codages binaires de permutations. Calculé pour N = 4, n = 8 groupes : 24 monômes de coefficient 1, comme attendu. Avec des variables auxiliaires X_ij en facteur, on obtient per(X) en posant ensuite Z = 1. La clôture de SML(VP) par projections, avec variables auxiliaires, est donc VNP tout entier.
- **Produits de formes linéaires.** La démonstration note que leurs cases sont des permanents per(M_x). En langage de tenseurs, SML(Π_j ℓ_j) est l'image du tenseur du permanent par n applications linéaires K^n → K².

Q4 porte donc exactement sur ceci : l'extraction **liée**, avec n blocs binaires qui sont les variables de sortie, perd-elle de la puissance par rapport à l'extraction **auxiliaire** de Valiant, avec poly(n) blocs ? Pour des blocs de taille n, elle n'en perd pas sur le permanent. Pour des blocs de taille 2, on ne sait pas.

### 3.3 Pourquoi je ne tranche pas

- **Une réponse positive pour f_n ne contredit rien de connu.** Elle donnerait, par (R-d), x ↦ c_x mod p dans Σ_n∘SIZE(2^(n^σ)·poly). Réfuter cela par voie booléenne exigerait une borne contre une classe qui contient SIZE(2^(n^σ)), donc au moins ⊕P ⊄ SIZE(2^(n^σ)), ce qui est hors d'atteinte. Le décompte ne l'exclut pas non plus : aucune fonction de n bits ne dépasse la taille 2ⁿ/n, et le décompte ne vise que des fonctions génériques. Pour les x rembourrés de f_n (programme court, entrée courte, zéros forcés), c_x est un comptage dont le témoin tient en moins de n bits. La « compression de témoin » n'est donc pas l'obstacle. L'obstacle est la forme imposée K(T, x|_T) : une valeur homogène de degré n, qui ne voit que les bits de T.
- **Une réponse négative, celle que donne OpenAI avec H2, n'entraîne aucune borne booléenne connue.** Pour en tirer une, il faudrait SIZE ⊆ SML(VP) à perte modérée. Il faudrait donc changer un circuit booléen de γ en un circuit homogène de degré n dont la partie SML vaut Σ_x γ(x)m_x. Les portes avec sortance partagent des blocs. Or le produit de deux polynômes qui partagent un bloc est tué par l'extraction, et le produit de Hadamard n'est pas bon marché. C'est l'obstacle de la multilinéarisation (Hrubeš 2016, sous la forme du représentant multilinéaire), restreint au motif. Il n'est ni levé ni démontré.
- **La force supplémentaire n'est pas suspecte en soi.** Par le lemme R, le lemme 3.2 est la borne au motif. Sa preuve est un comptage : chaque processeur primé devine **un** arbre d'analyse à n feuilles par case, au coût Õ(n) (l. 858–864, et « charging essentially only degree per query », l. 165–167). Tout ce que voit ce comptage, ce sont les coefficients des monômes à n feuilles indexés par x, c'est-à-dire le motif. Une preuve qui passe par ce rejeu prouve forcément la version au motif. Qu'elle prouve plus que le théorème 1.1 est une propriété de la méthode, pas un symptôme.
- **f_n dans cette classe.** Rien de ce que j'ai calculé ne place f_n dans SML(VP) ni hors de SML(VP). La seule construction générique connue est l'interpolation (R-b), de coût 2ⁿ.

### 3.4 Ce qui manque, précisément

- *Pour une réponse positive*, qui réfuterait le lemme 3.2 sous H2 : un gadget qui réalise la somme cachée des c_x par des multiplicités d'arbres d'analyse, en ne touchant chaque bloc binaire qu'une fois. Pour des blocs de taille n, la permutation cachée du permanent joue ce rôle ; pour des blocs binaires, je n'en connais pas. Une question test plus petite : SML(VP), en blocs binaires, est-il clos par produit de Hadamard, ou contient-il une famille VNP-complète par projections qui préservent les blocs ? Une réponse positive suffirait presque, car f_n est universel par préfixe, et SML(VP) est clos par spécialisation d'un bloc à des constantes (après homogénéisation en t_i).
- *Pour une réponse négative indépendante d'OpenAI* : une borne inférieure contre SML(VP), en blocs binaires, pour une famille explicite. Aucune technique connue de moi ne la donne. Les mesures de rang partiel sur des coupures fixes ne voient pas la différence entre extraction liée et auxiliaire.

**Réponse à Q4.** Non tranchée. Certitude élevée sur les réductions (R-a) à (R-d) et sur le lemme R, qui sont démontrés. Certitude moyenne sur l'absence d'un résultat publié qui trancherait : je n'ai fait aucune recherche bibliographique externe. Aucune construction trouvée : la preuve d'OpenAI n'est pas mise en défaut par ce cycle.

## Tâche 4 · Relecture indépendante de la fiche de cadrage

- **Constat 1 : juste.** Le terme de plus bas degré de Π_k (x_(i_k)² − x_(i_k)) est (−1)^m x_(i₁)⋯x_(i_m). Multiplié par Q, il donne (−1)^m x^α en degré n, et tous les autres termes sont de degré > n. L'exemple (x₁² − x₁)³x₂ donne −x₁³x₂ en degré 4. L'erratum du jet 07 est juste : il confondait partie de plus haut degré et partie de plus bas degré. Le lemme A de la démonstration en est une preuve complète. Seule précision à ajouter : l'élément construit pour un monôme a un circuit de taille O(n). C'est donc une perturbation **bon marché** de la composante de degré n, monôme par monôme ; une composante arbitraire coûte de l'ordre du nombre de ses monômes.
- **Constat 2 : juste, en caractéristique 0 et plus généralement hors caractéristique 2.**
  - ML(g), pour g = Π_i(Σ_j x_ij y_j), a pour partie de degré 2n le produit per(X)·y₁⋯yₙ. Les termes de g qui répètent un y_j tombent en degré < 2n après multilinéarisation.
  - Un relèvement modulo I^(2n+1) fixe la composante de degré 2n (constat 1). L'homogénéisation, puis y = 1, donnent per(X).
  - Correction de forme : le titre parle d'« ordre n + 1 » où n est le degré de la cible ; dans l'exemple, le degré vaut 2n et l'ordre utilisé est 2n + 1. Il faudrait l'écrire.
  - Remarque : l'argument n'exige pas un relèvement générique. Un relèvement qui marche pour la seule cible ML(g) suffit déjà à contredire VP ≠ VNP.
- **Algébrisation : juste, avec deux corrections.**
  - L'oracle d'Aaronson et Wigderson 2009 vérifie NEXP^Ã ⊆ P^A/poly (de mémoire ; la fiche dit cette forme confirmée par Chen, Hu et Ren 2025). Pour une séparation C ⊄ D, la définition donne l'extension au membre de gauche : C ⊄ D algébrise si C^Ã ⊄ D^A pour tous A et Ã. Or ⊕P^B ⊆ P^(#P^B) ⊆ PSPACE^B ⊆ NEXP^B pour tout oracle B. D'où ⊕P^Ã ⊆ P^A/poly : une preuve de ⊕P ⊄ P/poly ne peut pas algébriser. Juste.
  - Correction 1 : Ã est une extension de faible degré **de l'oracle**, pas du circuit supposé (multilinéaire ou de degré borné selon les variantes, de mémoire). L'affirmation « l'extension multilinéaire accordée par Ã est exactement la partie multilinéaire que lisent les preuves » est une analogie, pas une identité. La démonstration reprend cette analogie (§ Filtre : « requête de type Ã » pour l'avis de la l. 522, « l'étape qui porterait le contenu non algébrisant est celle qui casse »). Il faut la marquer comme heuristique. Personne n'a défini une version relativisée de la branche, et l'algébrisation est une propriété d'une preuve entière relativement à (A, Ã), pas d'une étape.
  - Correction 2 : de même, « une relecture qui ne consulterait que des valeurs algébriserait » est une règle de conduite, pas un théorème.
- **Échelle : juste.** ⊕P ⊆ PSPACE ⊆ EXP donne ⊕P ⊄ P/poly ⇒ PSPACE ⊄ P/poly ⇒ EXP ⊄ P/poly. À ajouter : cela donne aussi P ≠ PSPACE et P ≠ ⊕P, en uniforme. Jamais P ≠ NP par les implications connues : NP ⊆ ⊕P/poly (Valiant et Vazirani 1986, forme non uniforme) ne donne que le sens NP ⊄ P/poly ⇒ ⊕P ⊄ P/poly. Pour la traduction sur F₂, il faut des constantes dans F₂ (ou dans une extension de degré polynomial, simulée bit à bit), ainsi qu'un raccourcissement en caractéristique 2. La démonstration le note.

## Tâche 5 · La réparation par les valeurs

- **(b1) L'évaluateur de Kronecker, l. 517–530 : ce n'est pas un obstacle en caractéristique fixe.** La démonstration écrit que la somme sur x ne peut pas être confiée aux chemins de comptage, à cause de la puissance g_i^(q−1). Le § 2.3, pas 3, montre le contraire quand p est fixe : g^(q−1) = Π_k (Σ_x w_x^(p^k))^(p−1) se développe en chemins de longueur poly(M). Les sommes de support (4) par les valeurs, ou les valeurs C_X(e_x), passent donc l'évaluateur en caractéristique 2 (le cas booléen), et en caractéristique 0 avec des constantes entières par réduction à un petit premier fixe. L'obstacle reste réel, à ma connaissance, quand p doit avoir poly(M) bits : caractéristique 0 avec des constantes non entières. C'est donc une difficulté de cette rédaction, pas une impossibilité.
- **(b2) Lots et degré, l. 854–868 et 1292 : réel, mais pas là où la démonstration le place pour la l. 1292.**
  - L'identité de degré Rr(2D − 1) ≤ L ne lie pas vraiment. L = r² n'est contraint que d'être simplement exponentiel (l. 545, 642) et d'avoir des exposants de poly(M) bits. On peut le relever `[Inférence]`.
  - Ce qui lie, c'est le coût Õ(D) d'une analyse par case (l. 863–864) face au budget Õ(rn) d'une équipe (l. 754, 1078). D'où l'estimation D ≲ n^(1+O(τ)). Elle reste `[Inférence d'échelle]`, non vérifiée.
- **(c) La chute vers la borne linéaire, l. 161–162 : obstacle réel pour cette architecture.** Pour un circuit booléen général (constantes dans F₂, degré jusqu'à 2^M), le rejeu à poids scalaires demande F(Y^V(a)), donc une évaluation complète du circuit par case, au coût M ≫ n. Évaluer le circuit en r points distincts ne se mutualise pas. Deviner les valeurs des portes coûte autant. On retombe sur le coût de simulation de toute diagonalisation. Contourner cela demanderait une représentation « à n feuilles » des circuits fonctionnels, c'est-à-dire un repliement bon marché du motif : c'est l'ingrédient que nomme la démonstration. Je souscris à ce diagnostic.
- **Bilan.** Des trois ruptures, une est un artefact de rédaction en caractéristique fixe, (b1). Une autre est mal localisée pour la l. 1292, mais réelle par le coût par case, (b2). La troisième est réelle, (c). Les deux ruptures réelles se ramènent au même manque. La conclusion de la démonstration (« la branche ne s'applique pas aux circuits fonctionnels généraux ») est confirmée. Son argument (b1) est à retirer pour la caractéristique fixe.

## Objections

1. **À corriger (importante) · Taille des témoins** (démonstration, § « La première étape qui casse », témoins T1, C0, T2 ; table, ligne 4). Pour f_n, les témoins ne sont petits que relativement à un circuit exact, et le seul circuit exact explicite a une taille de l'ordre de n·2ⁿ ≫ 2^(n^σ). Dans le régime du théorème, l'étape 4 restreinte équivaut, sous H1 et H2, à la borne fonctionnelle elle-même. *Pour lever* : citer comme témoin de petite taille l'invalidité de l'inférence sur une cible de VP (T1 sur m_(0…0), n portes), dire que les témoins sur f_n sont des illustrations à taille exponentielle, et énoncer l'équivalence.
2. **À corriger · « Conversion générique : exclue » par Hrubeš 2016** (§ R1, Déduction, phrase « ce représentant est exactement ce qui rendrait l'étape d'identification vraie » ; § R4 (a), deuxième puce). Hrubeš exclut, sous VP ≠ VNP, un passage bon marché au **représentant multilinéaire**. L'étape 4 ne demande qu'un défaut nul (B2), ce qui est bien plus faible. Un passage générique « fonctionnel → défaut nul » n'est pas exclu par Hrubeš : c'est la question SIZE ⊆ SML(VP) du § 3.3, ouverte. *Pour lever* : écrire « Hrubeš exclut la conversion vers le représentant ; la conversion vers un défaut nul reste ouverte, et son existence entraînerait, sous H1 et H2, ⊕P ⊄ SIZE(2^(n^σ)/poly) ».
3. **À corriger · La rupture (b1) n'est pas établie en caractéristique fixe** (§ R4 (b) 1, puce « On ne peut pas déléguer cette somme… car g_i entre par la puissance g_i^(q−1) » ; § C′, puce « Autre voie, qui casse »). L'additivité de Frobenius permet la délégation quand p est fixe (§ 2.3, pas 3 ; § 5). *Pour lever* : restreindre l'affirmation au cas où p a poly(M) bits, et reclasser la voie π∘Y comme « tient en caractéristique fixe `[Inférence]` », ce qui lève Q6 dans ce cas.
4. **À corriger · Verdict de T3** (§ témoins, T3 : « La branche ne casse donc pas pour T3 »). Le lemme 3.3 demande c tout entier (l. 329). Pour T3, il faut l'appliquer en c′ puis utiliser H2 : c'est « tient après modification (proposition M, coût nul) ». *Pour lever* : changer le libellé.
5. **À corriger · Formulation de la conclusion** (Questions et réponses, 3ᵉ réponse ; § Échelle : « Elle ne survit pas »). La démonstration réfute l'inférence, pas le théorème pour les circuits fonctionnels. La bonne formule est « la branche ne s'applique pas ; savoir si sa conclusion vaut pour les circuits fonctionnels reste ouvert, et équivaut à la borne fonctionnelle ». La section sur (H) le dit déjà ; les résumés doivent le dire aussi.
6. **À corriger · Lemme 3.2 « sans lecture du circuit »** (table, ligne 14). Juste dans la preuve du théorème 3.1, faux dans C′, où W = ρ(a^μ) encode les constantes. Par le lemme R, le lemme 3.2 à poids scalaires équivaut à la borne au motif. *Pour lever* : ajouter le lemme R (§ 2.2) et nuancer la colonne.
7. **À corriger · Filtre d'algébrisation** (§ Filtre, 2ᵉ et 3ᵉ puces). L'analogie entre Ã et la partie multilinéaire du circuit, et la phrase « l'étape qui porterait le contenu non algébrisant est celle qui casse », sont des heuristiques. *Pour lever* : les marquer comme telles, et garder seulement l'argument démontré : une preuve de ⊕P ⊄ P/poly ne peut pas algébriser.
8. **Mineure · H2 marquée `[Inférence]`** (§ « Ce que lit F », § Limites). Le texte l'impose (l. 731–732, 742–746, 843, 858–860, 856, 1292), avec la raison de dénombrement. *Pour lever* : la marquer [lu].
9. **Mineure · l. 1292 comme lieu de la rupture (b2)** (§ R4 (b) 2). L n'est contraint que d'être simplement exponentiel ; c'est le coût Õ(D) par analyse qui lie. *Pour lever* : déplacer l'accent sur les l. 863–864 et 754.
10. **Mineure · Renvoi « 3^(O(n)) (l. 255) »** (§ C′, Autre voie). La l. 255 parle de 3^(O(d)) pour d sommets de l'expandeur de la branche sans raccourcissement. C'est une analogie, à signaler comme telle.
11. **Mineure · Échelle** (§ Échelle). Ajouter que ⊕P ⊄ P/poly donnerait aussi P ≠ PSPACE et P ≠ ⊕P, et rappeler que les constantes doivent être dans F₂ ou dans une petite extension.
12. **Mineure · Fiche de cadrage, constat 2.** Écrire l'ordre 2n + 1 pour la cible de degré 2n, et noter qu'un relèvement propre à cette cible suffit.

Aucune objection n'est **bloquante** : aucune ne remet en cause la table, la désignation de l'étape 4 comme première cassure (au sens de l'inférence), les lemmes A et B ou la proposition C′.

## Avis sur le niveau

**Niveau 3 atteignable après correction des objections 1 à 7**, pour l'énoncé local du cycle : la table des lectures, les verdicts, la première étape qui casse, les lemmes A et B, le corollaire du seuil et l'expérience. La démonstration est complète en langage mathématique, et sa portée est précisée, à la nuance de l'objection 1 près. L'expérience est reproductible à l'empreinte près.

Ne relèvent **pas** du niveau 3 :
- la proposition C′, conditionnelle à H1, hors périmètre ;
- le transport par π∘Y en caractéristique fixe, `[Inférence]` du contradicteur à auditer ;
- les échelles D ≲ n^(1+O(τ)) ;
- Q4, ouverte.

En l'état, sans les corrections, je placerais le cycle au niveau 2 : démonstration partielle, avec les obligations ouvertes nommées par les objections 1 à 3.

## Références

| Clé | Œuvre | Usage ici | Lecture |
|---|---|---|---|
| OpenAI 2026 | *VP and VNP are different*, TeX du 23 novembre 2026, openai/math, révision 3344da59 | toutes les lignes citées | [lu] l. 1–918, 1060–1095, 1250–1317 |
| Hrubeš 2016 | P. Hrubeš, *On hardness of multilinearization, and VNP completeness in characteristics two*, ACM ToCT 9(1), doi:10.1145/2940323 | objection 2, § 3.3 | non relu ; d'après la fiche du 6 décembre et la démonstration |
| Aaronson et Wigderson 2009 | *Algebrization: A New Barrier in Complexity Theory*, ACM ToCT 1(1), doi:10.1145/1490270.1490272 | tâche 4 | de mémoire, non relu |
| Chen, Hu et Ren 2025 | *New Algebrization Barriers…* (ligne BIB-07069) | forme de l'oracle, d'après la fiche | non relu |
| Bürgisser 2024 | *Completeness classes in algebraic complexity theory*, arXiv:2406.06217 | homogénéisation | non relu |
| Forbes, Kumar et Saptharishi 2016 | *Functional lower bounds for arithmetic circuits…*, arXiv:1605.04207 | calcul fonctionnel | non relu |
| Valiant 1979 | *Completeness classes in algebra* | critère d'extraction de coefficients, (R-b) | de mémoire, non relu |
| Valiant et Vazirani 1986 | *NP is as easy as detecting unique solutions* | tâche 4, échelle | de mémoire, non relu |
| Baker 1975 | Baker, Gill et Solovay, *Relativizations of the P =? NP question* | mentionné par la démonstration | non relu |
| Lang et Weil 1954 | *Number of points of varieties in finite fields* | § 2.3, piste pour la caractéristique 0 | de mémoire, non relu |

Calculs du contradicteur : `/tmp/session`, bibliothèque standard, 3 916 contrôles, 0,15 s. Il contrôle les identités (R-b), (3) et (4) sur ℤ, F₂ et F₃ pour n = 2, 3, le motif « permutation » pour N = 4, l'identité de Frobenius dans GF(2⁸) et GF(3), et l'indépendance des produits ε_S dans une algèbre de carré nul. Ce dernier point est un argument annexe : il montre qu'évaluer la partie SML par des nilpotents coûte une algèbre de dimension 2ⁿ. Il recoupe l'objection de coût de la voie π∘Y en grande caractéristique.
