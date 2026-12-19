# Route « Recombiner les blocs » · Lecture de trois sources sur les clauses qui se chevauchent

Lead de la route, 8 décembre 2026. Lecture demandée par l'auteur du carnet (« Oui, lis les trois sources sur les chevauchements »). Aucun cycle n'est ouvert. Pièce rattachée : [fiche de blocage de la route](../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md), section « Suite · les trois sources sur les chevauchements ».

## Questions et réponses

**Les trois sources donnent-elles un gain propre aux clauses qui se chevauchent, en largeur trois ?** Non. Koch 2023 et Vollmeier 2025 ne traitent un chevauchement que d'une façon : couper la variable partagée en deux cas, ce qui est le branchement ordinaire. Aucune des deux ne décompose une clause à trois littéraux autrement qu'en deux termes, et aucune ne donne de théorème sur un gain qui se cumule le long d'une formule.

**D'où venaient alors les trois termes au lieu de quatre observés par le cycle 90 ?** D'une factorisation booléenne, pas de la phase quadratique. Les trois cas relevés s'écrivent en trois indicatrices de sous-espaces affines, sans aucune phase. C'est l'inclusion-exclusion de la [fiche 17](../../fiches/17-clauses-mixtes.md), dont des termes s'annulent ou fusionnent. Contrôle exact : [`chevauchements.py`](../07_EXPERIMENTS/route-blocs-2026-12-06/chevauchements.py).

**Que dit Ryan 2026 pour les clauses ?** Que le nombre de termes croît exponentiellement avec le nombre de clauses sans variable commune, pour toute largeur à partir de deux, avec une constante non calculée. Or ces formules-là se comptent d'un coup, par un produit. Le nombre de termes ne mesure donc pas la difficulté du comptage.

## Ce que le carnet savait déjà

Requêtes du 8 décembre 2026.

- Par le sens (`-k 10`) : « combinaison linéaire de phases quadratiques pour représenter une fonction booléenne, borne inférieure ». Rendu : veille OpenAI 086, fiches sur la sensibilité par le spectre, sur le blocage algébrique et sur la magnification. Rien sur le rang de stabilisateur.
- Par le sens : « rang de stabilisateur exponentiel, spectre asymptotique des tenseurs, prix ». Rendu : veille OpenAI 379, la fiche de blocage de la route (section « La porte »), la fiche de blocage 3-SAT (T3, rang de bord), la [fiche 16](../../fiches/16-coupures-affines.md) (« un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées »).
- Par les mots : « spectre asymptotique » (fiches VP ≠ VNP par la géométrie métrique, seuils de la contraction pour 3-SAT) ; « inclusion-exclusion clauses » (fiche 17, fiche du cycle 90).
- Dossier du bibliothécaire de CYC-0090 ([littérature](CYC-0090-litterature.md)) : Koch 2023 lu jusqu'à la section 3.2 ; Vollmeier 2025 lu jusqu'au chapitre 3 ; Ryan 2026 lu sur l'énoncé seul.

**Il savait** : l'identité de paire et l'écriture à cinq termes pour les clauses binaires (Laakkonen 2022b) ; R(3, 2) = 4 et les trois cas de rang trois avec chevauchement (cycle 90) ; l'inclusion-exclusion en 2ᵗ termes (fiche 17) ; qu'un système facile peut avoir un rang exponentiel sur toutes les coupures (fiche 16).

**Il ne savait pas** : le contenu des décompositions (D4) à (D6) de Koch 2023 ; les cinq décompositions de Vollmeier 2025 ; que les trois cas de rang trois du cycle 90 n'emploient aucune phase ; que le théorème de Ryan 2026 couvre les conjonctions de clauses ; l'inégalité entre prix et nombre de termes qui porte sa preuve.

## Koch 2023

**Lu** : tout le texte (sections 1 à 6, annexes A et B) dans la version HTML ar5iv, ouverte dans le navigateur de la session ; les diagrammes (D1) à (D6) sur l'image. Les diagrammes des preuves de l'annexe B ne sont pas lus sur l'image.

- **Vocabulaire.** L'arête « étoile » est la matrice [[1, 1], [1, 0]] : c'est le tenseur d'une clause à deux littéraux, à une négation près. β est le logarithme en base deux du nombre de termes, divisé par le nombre d'étoiles.
- **(D1)** une étoile, deux termes, β = 1. **(D2)** deux étoiles, trois termes, β ≈ 0,792. **(D3)** trois étoiles, cinq termes, β ≈ 0,774. L'article attribue (D2) et (D3) au mémoire Laakkonen 2022b (sa référence [23]).
- **(D4) et (D5)** : trois étoiles, chacune fermée à un bout par une araignée à une seule patte (de phase 0 pour (D4), ±π/2 pour (D5)) ; quatre termes, β = 2/3. [lu sur l'image ; coefficients recalculés] En langage de clauses : une clause binaire dont une variable n'apparaît nulle part ailleurs se résume, une fois cette variable sommée, au vecteur (2, 1) sur l'autre variable. Trois copies de ce vecteur s'écrivent en quatre termes produits. Le calcul exact redonne les coefficients 3, −1, 6 et −3, ceux de l'article une fois ses facteurs √2 reportés.
- **(D6), lemme 2** : m étoiles attachées à la même araignée se décomposent en deux termes, β = 1/m. En langage de clauses : m clauses binaires qui partagent une variable ; on fixe cette variable à 0 puis à 1. C'est le branchement.
- **Section 3.3** : simplifications locales (une araignée de phase π avec une seule étoile devient une arête de Hadamard, etc.), puis le lemme 3, qui propage les états produits créés par une décomposition.
- **Section 3.4** : algorithme glouton ; au pire 2^{αn + βm} termes pour n araignées T et m triangles, α ≈ 0,396 et β ≈ 0,774.
- **Section 4** : la porte CCZ s'écrit avec deux triangles (équation 8, d'après Jeandel 2018). Aucune décomposition propre à une porte à trois pattes.
- **Section 6** : question laissée ouverte par les auteurs : existe-t-il des états intriqués à triangles qui admettent de meilleures décompositions, comme les états « chat » pour les portes T ?

**Ce que la source ne contient pas** : aucune clause ni boîte H à trois pattes décomposée en produit ; aucun énoncé sur deux portes à trois contrôles ; aucune minoration.

## Vollmeier 2025

**Lu** : chapitres 4 et 5 en entier, chapitre 6 (section 13 en entier, début des sections 14 et 16), chapitre 7 en entier, en texte, dans la version HTML d'arXiv. Les diagrammes ne sont pas lus sur l'image ; la section 15 (diagrammes de Feynman) n'est pas lue.

- **Section 9** : rappel des décompositions de Koch 2023 ; l'étoile est, à un scalaire près, la boîte H d'étiquette zéro du calcul ZH ; le mémoire Laakkonen 2022b donne quatre « états étoiles » en cinq termes (β ≈ 0,580, figure 5).
- **Section 10, apport propre** : cinq décompositions trouvées par recuit simulé sur les états de Clifford réels. Trois écrivent cinq états étoiles en six termes (β ≈ 0,517, phases 0, π/2 et −π/2) ; deux écrivent quatre états étoiles de phase ±π/2 en cinq termes (β ≈ 0,580). Avec 128 cœurs, la recherche n'a rien trouvé de plus.
- **Section 11** : théorème 11.1, couper une araignée donne deux termes ; théorème 11.3, repris de Koch 2023 (lemme 2), appelé « décomposition dynamique ». Corollaire : le rang de stabilisateur d'une porte de Toffoli à n contrôles vaut deux.
- **Section 12** : sur le banc d'essai de Koch 2023, deux tiers des décompositions employées sont des décompositions d'étoiles, un tiers des coupes d'araignée, et les décompositions d'états ne servent jamais.
- **Chapitre 6** : le regroupement par CNOT de Sutcliffe 2024 ne se transporte pas aux étoiles ; une heuristique de poids choisit l'araignée à couper ; elle n'améliore que la topologie la plus simple.
- **Section 18** : sur des circuits denses en portes à plusieurs contrôles, le programme de Koch 2023 fait mieux *sans* les décompositions d'étoiles.

**Lecture du lead** [inférence, vérifiée par calcul exact]. Les décompositions d'« états étoiles » ont toutes m + 1 termes pour m états, m ≤ 5. C'est le compte attendu : les puissances d'un même vecteur à deux entrées vivent dans l'espace des tenseurs symétriques, de dimension m + 1, et un qubit a six directions stabilisatrices. Le programme `chevauchements.py` écrit (2, 1)^{⊗m} en m + 1 termes produits pour m = 1 à 5. À m = 6 il faudrait sept directions : les termes produits ne suffisent plus.

**Ce que la source ne contient pas** : aucune décomposition du produit de deux portes à trois contrôles ; aucun théorème sur le cumul d'un gain le long d'un circuit ; aucune minoration.

## Ryan 2026

**Lu** : la page d'accueil du dépôt en entier et le texte `paper/stabilizer-rank.tex` en entier (31 672 caractères), dans le navigateur. Aucun fichier Lean n'est lu, aucun code n'est exécuté. Statut déclaré par le dépôt : prépublication non relue par des pairs ; les énoncés principaux sont vérifiés par Lean en s'appuyant sur le théorème `matrix_spectral_plane` d'OpenAI 2026, que le catalogue d'OpenAI liste comme « non relu ». Le texte n'est pas formalisé et sa route diffère par endroits de la preuve Lean.

- **Théorème.** Si ψ est un vecteur d'un nombre fini de qubits qui n'est pas un vecteur stabilisateur, il existe c > 0, dépendant de ψ et non calculé, tel que ψ^{⊗n} ne soit jamais somme de moins de 2^{cn} vecteurs stabilisateurs. Sinon le rang reste égal à un : il n'y a pas de cas intermédiaire.
- **Hypothèses.** Rang exact seulement ; qubits seulement ; puissances d'un même vecteur. Rien sur le rang approché, ni sur la simulation classique en général (le dépôt le dit lui-même).
- **Clauses.** Le dépôt contient un lemme `and_nonaffine` : la conjonction de n copies d'un ensemble de mots qui n'est pas un sous-espace affine. Il compile avec le reste, mais n'a pas de fichier d'énoncé et ses axiomes n'ont pas été imprimés. Sur ℂ, c'est un cas du théorème principal.
- **Mécanisme.** Un « prix » H est attaché à tout tenseur dont les pattes sont posées en des points du plan (spectre asymptotique des tenseurs, OpenAI 2026). Trois faits suffisent. Un vecteur stabilisateur sur N bits répartis en trois blocs a un prix au plus N (lemme « les vecteurs stabilisateurs sont bon marché »). Une somme de J termes coûte au plus le prix du terme le plus cher plus 3/2 · log₂ J. Il existe une table de prix supérieur à (3 + 23/200) · b pour trois blocs de b bits. Un argument de densité montre que des copies de ψ, transformées par des opérations stabilisatrices, atteignent une telle table.
- **Constante.** Pour l'état T, le texte donne c = 1 / [630 (1 + L(L + 1)/2)] avec L = 3b + 11, où b est la taille d'un témoin que l'argument d'existence ne précise pas.
- **Travaux antérieurs cités** : Bravyi 2016 (conjecture), Peleg 2022 et Lovitz 2022 (minoration linéaire), Mehraban 2024 (minoration quadratique du rang approché ; théorème 1.6 : rang exact superpolynomial sauf si le permanent a de petits circuits ; réponse superlinéaire à une question de Williams 2018b), Sinha 2026, Reichardt 2005 (réduction de plusieurs qubits à un seul).

### Traduction dans le modèle de la route

- **Hypothèse à vérifier : la clause n'est pas un terme élémentaire.** Le support d'un terme élémentaire est un sous-espace affine. Le support de C_k compte 2^k − 1 points, ce qui n'est pas une puissance de deux pour k ≥ 2. Donc C_k n'est pas un vecteur stabilisateur, et le théorème s'applique. [inférence du lead, immédiate]
- **Conséquence.** Pour chaque largeur k ≥ 2 il existe c_k > 0 avec R(k, m) ≥ 2^{c_k · m}. Avec les résultats du carnet : c₂ ≤ log₂(5)/3 ≈ 0,774 ; c₃ ≤ 1 ; l'hypothèse de doublement (C-518) entraînerait c₃ = 1.
- **Ce que la méthode ne peut pas donner** [inférence du lead, non relue par un tiers]. L'inégalité de la preuve s'écrit, pour toute fonction F sur N bits répartis en trois blocs de b = N/3 bits : log₂ χ(F) ≥ (2/3) · (H(F̂) − N). Or H(F̂) ≤ 3,5 · b : on fixe le premier bloc (2^b cas), chaque cas est la restriction d'un produit de deux fils de prix total 2b, et la somme ajoute 3/2 · b. Avec des blocs inégaux, on fixe le plus petit et le plafond reste le même. Avec ce prix et trois blocs, la méthode donne donc au mieux χ(F) ≥ 2^{N/9}, soit 2^{m/3} pour m clauses ternaires. Elle prouve la croissance exponentielle, mais elle ne peut pas atteindre la base deux du doublement.
- **Portée.** Le théorème porte sur des clauses sans variable commune. Identifier deux variables est une restriction à un sous-espace affine, qui ne fait pas croître le rang : la minoration ne dit donc rien d'une formule dont les clauses se chevauchent.

## Ce que les trois lectures changent pour la question des chevauchements

1. **Les trois cas de rang trois du cycle 90 sont de l'inclusion-exclusion.** [contrôle exact, `chevauchements.py`]
   - Une variable commune de signes opposés : (x ∨ a ∨ b)(¬x ∨ c ∨ d) = 1 − [x = a = b = 0] − [x = 1, c = d = 0]. Les deux clauses ne peuvent pas être violées ensemble : le quatrième terme de l'inclusion-exclusion est nul.
   - Deux variables communes : (x ∨ y ∨ a)(x ∨ y ∨ b) = 1 − [x = y = 0] + [x = y = 0, a = b = 1].
   - Une ternaire et une binaire avec une variable commune : (x ∨ a ∨ b)(x ∨ c) = 1 − [x = c = 0] − [x = 0, c = 1, a = b = 0].

   Aucun de ces termes n'a de phase. En largeur trois, le carnet n'a donc aucun exemple, avec ou sans chevauchement, où la phase quadratique fait gagner un terme.
2. **Le cumul de ce gain sur une formule entière est connu.** C'est le comptage par inclusion-exclusion restreint aux ensembles de clauses violables ensemble (Iwama 1989 et Lozinskii 1992, cités par la bibliographie du carnet, non relus ici). Sur 200 formules aléatoires à trois littéraux, il garde 3 083 termes sur 23 040 et redonne le compte exact. Il ne produit aucun écart avec le traitement direct : c'est le traitement direct.
3. **La littérature du calcul ZX traite le chevauchement par branchement.** Koch 2023 (lemme 2) et Vollmeier 2025 (théorème 11.3) coupent la variable partagée. Le gain de l'identité de paire se limite aux endroits où les étoiles sont rares et isolées ; sur des circuits denses, Vollmeier 2025 observe qu'elle peut nuire.
4. **Le nombre de termes n'est pas une mesure de difficulté.** D'après Ryan 2026, m clauses sans variable commune exigent 2^{c·m} termes, alors que leur compte est (2^k − 1)^m, calculé en temps linéaire. Une méthode qui compte en sommant des termes sur toute la formule paie donc un prix exponentiel même sur des entrées triviales. Le gain doit venir de la structure de produit, pas d'une écriture globale. La fiche 16 disait la même chose du rang de coupure d'un système de parités.

## Verdict

La question « le gain des chevauchements se cumule-t-il, en largeur trois ? » est tranchée par cause `deja-connu` : ce gain est celui de l'inclusion-exclusion et du branchement, déjà dans le traitement direct. Les trois sources ne contiennent aucun mécanisme nouveau pour la largeur trois. La route reste arrêtée.

Restent ouvertes, sans cycle proposé : la valeur exacte de R(2, 3) et de R(3, 3) ; l'hypothèse de doublement, dont on sait maintenant que la méthode des prix ne peut pas la démontrer ; la valeur des constantes c₂ et c₃.

## Ce que la lecture laisse d'utilisable

- **Un outil de minoration qui vaut pour toute fonction**, pas seulement pour les puissances : log₂ χ(F) ≥ (2/3)(H(F̂) − N), plafonné à N/9. Il relie le nombre de termes au spectre asymptotique des tenseurs, branche déjà présente dans le carnet par la preuve de VP ≠ VNP d'OpenAI.
- **Une question nette pour la question 4 du cycle 90** : R(3, m) est compris entre 2^{c₃·m} et 2^m, et la seule valeur exacte connue est R(3, 2) = 4.
- **Une famille d'identités exactes** : (2, 1)^{⊗m} en m + 1 termes produits pour m ≤ 5, qui explique d'un coup les décompositions (D4) de Koch 2023 et (67) à (71) de Vollmeier 2025, et la minoration R(2, m) ≥ χ((1, 2)^{⊗m}) du bibliothécaire du cycle 90.

## Non vérifié

- Les diagrammes de Vollmeier 2025 et ceux de l'annexe B de Koch 2023 ne sont pas lus sur l'image ; les termes exacts des décompositions (67) à (71) ne sont pas recalculés.
- La preuve de Ryan 2026 n'est ni relue ligne à ligne ni recompilée ; son appui, le théorème d'OpenAI, est pris sur son énoncé. Le lemme `and_nonaffine` n'est pas lu.
- Le plafond N/9 de la méthode des prix est un calcul du lead, sans relecture indépendante.
- Iwama 1989, Lozinskii 1992, Williams 2018b, Mehraban 2024, Reichardt 2005, Sutcliffe 2024 et Jeandel 2018 sont cités d'après les sources lues ou d'après la bibliographie du carnet ; aucun n'est lu ici.
- La lecture est faite par le lead seul, sans second lecteur.

## Provenance et coûts

- Lecture faite par le lead dans le navigateur intégré de la session : trois sources, six pages ouvertes (ar5iv et arXiv HTML, page du dépôt GitHub, texte TeX brut). Aucun téléchargement, aucun code tiers exécuté, aucune donnée du projet envoyée.
- Calcul : `laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/chevauchements.py`, sortie `chevauchements.txt`, moins d'une seconde, arithmétique exacte.
- Aucun sous-agent. Le coût en tokens de la session du lead n'est pas mesuré.

## Sources

- Koch 2023 `[lu : texte entier, diagrammes (D1) à (D6) sur l'image]` · Vollmeier 2025 `[lu : chapitres 4, 5 et 7, section 13, début des sections 14 et 16, en texte]` · Ryan 2026 `[lu : page du dépôt et texte TeX en entier ; Lean non lu]`
- Laakkonen 2022b `[lu en partie par le lead le 7 décembre]` · OpenAI 2026 `[énoncé seulement, d'après Ryan 2026]`
- Iwama 1989, Lozinskii 1992 `[bibliographie du carnet, non lus]` · Bravyi 2016, Peleg 2022, Lovitz 2022, Mehraban 2024, Sinha 2026, Reichardt 2005, Williams 2018b `[cités d'après Ryan 2026]` · Sutcliffe 2024 `[cité d'après Vollmeier 2025]` · Jeandel 2018 `[cité d'après Koch 2023]`
