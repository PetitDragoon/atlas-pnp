# CYC-0096 · Critique

Contradicteur du cycle (modèle claude-opus-5-5), 11 décembre 2026. Pièces lues : l'[énoncé figé](../../01_PROBLEM/cycle-0096/spec.md), la [démonstration](../DRAFTS/CYC-0096.md) et le programme du rédacteur, rejoué (`verif_redacteur.py tout` : verdict OK, 6,9 s). Rien d'autre du cycle n'a été lu. Littérature : la version HTML de Xie 2026 (arXiv:2611.02186v1), lue pour le théorème 5.1, le §5.1, la convention de l'annexe A et les lemmes A.1 à A.5. Programmes propres, écrits sans reprendre le code du rédacteur : `laboratoire/07_EXPERIMENTS/CYC-0096/contradicteur/ctr.py` (bibliothèque) et `contre_tests.py` (pilote). La sortie complète est dans `sortie_contradicteur.txt`, au même endroit.

## Questions et réponses

**Le théorème D_F(T) = 3d (car ≠ 2) et 2d (car = 2) résiste-t-il à l'attaque ?** Oui. Chaque inégalité de rang du lemme de contraction a été refaite, ainsi que le choix minimal de R₀, le compte des degrés du transport et les deux minorants. Aucune étape fausse n'a été trouvée. Les tests hors du générateur (formats 2 × 3 × 4, 3 × 3 × 2 et 2 × 2 × 2 × 3, corps 𝔽₄ et 𝔽₉, tenseurs de rang 2) donnent tous la valeur prévue.

**Qu'est-ce qui est réfuté au juste chez Xie ?** Rien de ce que Xie énonce. Son théorème 5.1 porte sur des tenseurs complexes : le §5.1 prend des espaces vectoriels complexes, et l'annexe pose que tous les anneaux de polynômes sont sur ℂ. Ce qui est faux, c'est l'extension à 𝔽₂ que la question 1 de l'énoncé figé demandait de trancher. Sur ℂ, la démonstration confirme le théorème de Xie par une voie indépendante. La rédaction doit donc corriger quatre passages : « l'annonce est fausse sur 𝔽₂ », « l'étape fautive est le lemme A.1 », « Xie ne nomme pas de corps », « la seule étape qui exige car ≠ 2 » (objection 1).

**Quelles hypothèses sont indispensables ?** Trois.
- Les variables libres : avec les axiomes x² = x sur 𝔽₂, un tenseur sans certificat dans le cadre du cycle en reçoit un de degré 5, qui n'est pas un multiple de d.
- Le rang pris sur F̄ : un tenseur de rang 3 sur 𝔽₂ mais 2 sur 𝔽₄ n'a aucun certificat.
- r = 2 : le majorant dépend d'une classification propre à deux termes.

La clôture algébrique et l'infinité de K ne servent qu'à une étape, et le lemme 1.1 en efface la trace. L'équilibrage est nécessaire au transport : un certificat déséquilibré, une fois transporté, dépasse 3d.

## Tableau des hypothèses

| Hypothèse | Où elle sert | Retrait éprouvé | Verdict |
|---|---|---|---|
| Variables libres, sans axiome booléen ni axiome de corps | Lemme 1.2 (f_J et 1 de classe 0), lemme 1.3, proposition 2.1 ; équivalence « certificat ⇔ rang > 2 sur F̄ » | Avec x² = x sur 𝔽₂, le tenseur B₂ (tranches I et C, ci-dessous) reçoit un certificat de degré ≤ 5, alors qu'il n'en a aucun à variables libres. Le critère d'existence devient le rang sur 𝔽₂, et le degré 5 n'est pas dans dℤ, donc la graduation tombe. | **Indispensable.** Aucune des trois garanties ne se transporte : ni la conclusion, ni la valeur, ni la reconnaissance du rang. La phrase du brouillon (« ni la graduation ni le minorant ne se transportent ») est juste, mais en dessous de la vérité : même l'existence change. |
| Convention de degré max deg(g_J f_J) | Corollaire 1.4 (D ∈ dℤ), compte du lemme 3.1 | Avec le degré des seuls multiplicateurs : comme deg f_J = d pour tout J et que F[V] est intègre, deg(g_J f_J) = deg g_J + d, donc toutes les valeurs baissent de d. | **Transfert exact** (2d et d). |
| r = 2 exactement | Proposition 2.1 (C′ = −Cᵀ, moitié T/2) ; mineur 3 × 3 et rang de W (§4 à §6) ; « aplatissements ≤ 2 » (§7) | r = 1 (esquisse, non programmée) : D = 2d en toute caractéristique, car 1 = −f₁₁ − f₂₂ − f₁₁f₂₂ + f₁₂f₂₁ pour I₂, et les multiplicateurs constants sont exclus. r ≥ 3 : l'obstruction de niveau 1 donne ≥ 3d en toute caractéristique (C_i = C pour tout i, alternée, donc TᵀCT = 0 ; algèbre refaite ici). Il manque le majorant pour les tenseurs dont tous les aplatissements sont de rang ≤ r. | **Ne se transporte pas.** L'étape ouverte est l'analogue du lemme 7.1 pour r ≥ 3, comme le dit « Ce qui reste ouvert ». |
| Rang pris sur K = F̄ | Équivalence avec l'existence d'un certificat, lemme 6.2 (b), lemme 7.1 | B₂ = e₁e₁e₁ + e₂e₂e₁ + e₁e₂e₂ + e₂e₁e₂ + e₂e₂e₂ sur 𝔽₂ (tranches I et C, polynôme caractéristique x² + x + 1). Aucune combinaison non nulle des tranches n'est de rang 1 sur 𝔽₂, donc le rang sur 𝔽₂ est ≥ 3. Une décomposition en deux termes existe sur 𝔽₄ (trouvée par force brute). Le solveur ne trouve aucun certificat de degré 6 ni de degré 9. | **Indispensable et bien placée.** Avec le rang sur F, le théorème serait faux (D = ∞). Le brouillon le dit (hypothèse 4). |
| K algébriquement clos (lemme 6.2 (b) : valeurs propres) | Lemme 6.2, donc lemme 7.1 | Sur F lui-même, la construction aboutit dès que la valeur propre double est dans F : car ≠ 2 (λ = tr N/2) ou F parfait. Ma recherche de contraction travaille **dans** 𝔽_q (2, 3, 4, 5, 9, 1 000 003) et dans ℚ, et elle aboutit chaque fois que T est de rang > 2. | **Transfert** de la valeur par le lemme 1.1, ou directement dans F (remarque du §7, juste). |
| K infini (choix de (s₀, t₀)) | Lemme 6.2 (b) seulement | Une forme binaire quadratique non nulle a au plus deux zéros, et P¹(F) a au moins trois points. Ma recherche énumère P¹(𝔽₂) et P¹(𝔽₄) : elle trouve toujours un point. | **Superflue,** comme le dit le brouillon. |
| Vecteurs non nuls dans « rang 1 » | Définition du rang | Les équations admettent des vecteurs nuls, donc « système résoluble ⇔ T somme d'au plus deux tenseurs de rang ≤ 1 ⇔ rang ≤ 2 », sous les deux conventions. Le lemme 6.3 traite déjà les vecteurs nuls. | **Sans effet.** |
| Dimensions des modes, format quelconque | Étape 0 (concision, modes de dimension 1, récurrence), étape 1 (u = 1) | Testé sur 2 × 3 × 4, 3 × 3 × 2 et 2 × 2 × 2 × 3, y compris W ⊗ v, où un mode tombe à la dimension 1 après concision, et W₄ plongé. Le regroupement trouvé est [[0, 3], [1], [2]]. | **Transfert** vérifié. |
| d ≥ 2, et d ≥ 3 au cas B | §5, récurrence du §7 | d = 1 : tout vecteur est de rang ≤ 1, donc le théorème est vide. d = 2 : seul le cas A existe. | Correct. |
| car ≠ 2 pour le minorant ; car = 2 pour la quadrique | Proposition 2.1 ; lemme 4.3 | En caractéristique 2, minorant 2d sans graduation : aucun certificat de degré 2d − 1 pour des tenseurs aléatoires 2 × 3 × 4 et 3 × 3 × 2 sur 𝔽₂ et 𝔽₄, avec des multiplicateurs quelconques de degré ≤ d − 1. Les quadriques ont été reconstruites ici, et B(T, ·) = 0 a été contrôlé. | Correct. |
| Coefficients entiers des certificats de base | §4.1, §4.2, §5, §8 | I₃ reconstruit ici par det(I + F) ; le bloc entier de W, relu et développé par mon propre code sur ℚ, 𝔽₃, 𝔽₅, 𝔽₉ et 𝔽₁₀₀₀₀₀₃ : somme 1, degré 9, multiplicateurs équilibrés. Sa réduction modulo 2 donne un certificat de degré 6 sur 𝔽₂ et 𝔽₄. | Correct. C'est le seul fait de calcul non démontré à la main, et le brouillon le déclare. |
| Multiplicateurs équilibrés avant transport | Lemme 3.1 | J'ajoute au certificat de W une syzygie de Koszul h(f_c e_b − f_b e_c), avec h = (X^{(1)}_{1,1})³ concentré sur le bloc de taille 2. Le certificat reste valide, de degré 9, mais devient déséquilibré. Transporté vers W₄ tourné (d = 4), il donne une somme 1 en degré 14 > 12. Le certificat équilibré, transporté de la même façon, est de degré 12. | **Nécessaire,** comme l'affirme la remarque du §3. |
| Minimalité de R₀ | Étape 3 du lemme 7.1 | Sans elle, la coordonnée Σ_{R′⊂R₀} γ_{R′∪{j}} peut s'annuler par compensation. La minimalité donne exactement γ_{R₀∪{j}} ≠ 0. Ma recherche n'en a pas besoin : elle parcourt toutes les formes et constate qu'une forme convient. | Correct. |
| T à coefficients dans F | Lemme 1.1 | — | Correct. |

## Objections

**1. Attribution à Xie : ce qui est réfuté n'est pas un énoncé de Xie. [à corriger]**
- **Endroits.** Questions et réponses, première réponse : « L'annonce de Xie 2026 est donc vraie sur ℚ et sur 𝔽_p pour p impair. Elle est fausse sur 𝔽₂, pour tous les tenseurs. » §2, deuxième remarque : « Xie ne nomme pas de corps : la division par 2 est la seule étape de sa preuve qui exige car ≠ 2 ». §8, « Ce que cela dit de l'annonce » : « Sur 𝔽₂ : il est faux » et « L'étape fautive est le lemme A.1 ».
- **Pièce.** Le théorème 5.1 de Xie suppose « complex tensor rank greater than two ». Le §5.1 prend des espaces vectoriels complexes de dimension finie. La figure 4 annonce la portée « over ℂ ». L'annexe A s'ouvre ainsi : « All polynomial rings are over ℂ unless rational coefficients are specified. » Dans ce cadre, le dénominateur (R)_t du lemme A.1 est non nul, et le lemme est juste.
- **Ce qui est réellement établi.**
  - Le théorème de Xie est vrai, avec une preuve indépendante (F = ℂ dans le théorème du brouillon).
  - L'extension de son énoncé à 𝔽₂ est fausse. C'est l'énoncé figé (question 1) qui la proposait, et non Xie.
  - La transposition du lemme A.1 en caractéristique 2 échoue, parce que 1/2 n'existe pas.
- **« La seule étape qui exige car ≠ 2 » est inexact pour la preuve de Xie prise en entier.** Son cas B invoque Landsberg et Manivel, Raicu, puis Ballico et Bernardi, des résultats de caractéristique 0, comme le §8 le reconnaît d'ailleurs. Son lemme A.3 signale aussi une moyenne sur les permutations « valid in characteristic zero », facultative. Il faut écrire : la seule étape **du minorant**.
- **Correction proposée.** Remplacer « l'annonce est fausse sur 𝔽₂ » par « l'énoncé de Xie, établi sur ℂ, ne s'étend pas à 𝔽₂ ». Remplacer « l'étape fautive est le lemme A.1 » par « l'étape qui ne passe pas en caractéristique 2 est le lemme A.1 ». Supprimer « Xie ne nomme pas de corps ».
- **Point vérifié en passant.** La forme du lemme A.1 est bien Π_r T_{J_r}/(R)_t sur les monômes admissibles, avec L(1) = 1. Pour R = 2, c'est exactement le témoin L du §2.

**2. Lemme 3.1 : la conclusion « D(T)/d ≤ D(T′)/m » utilise le corollaire 1.4 sans le citer. [mineure]**
- **Endroit.** Ligne « Donc D(T)/d ≤ D(T′)/m ».
- La prémisse est un certificat de degré ≤ km. Passer au minimum D(T′) suppose que D(T′) est un multiple de m, ce que donne le corollaire 1.4 appliqué à T′. Il faut le citer, et traiter le cas D(T′) = ∞, qui est trivial.

**3. Définition de D_F : « ce qui arrive exactement quand T est de rang ≤ 2 » n'est démontré que dans un sens. [mineure]**
- **Endroit.** §« Objets et conventions », définition de D_F(T).
- Un zéro commun interdit tout certificat. La réciproque est le Nullstellensatz faible, que le texte ne cite pas à cet endroit. Le théorème la redémontre de façon constructive (cas A ou B). Il suffit de le dire ou de citer le Nullstellensatz.

**4. Lemme 7.1 : la forme « 0–1 dans une base adaptée » n'est exacte qu'avant la composition par les λ_t. [mineure]**
- **Endroit.** Énoncé du lemme 7.1, « Plus précisément… ».
- Après (S1) et (S2), les applications retenues sont G_s ∘ λ_t, et les formes sont ℓ_k ∘ λ_k. Pour un mode de dimension 1, la forme est λ_i elle-même.
- Le corollaire 3.2 (b) s'applique sans changement, puisqu'il demande seulement des formes linéaires. Mais la précision « 0–1 » devrait porter sur la base (v_k, w_k) de K^{r_k}.
- Ma recherche montre d'ailleurs qu'une forme quelconque convient en général : le caractère 0–1 sert la preuve, pas l'énoncé.

**5. Étape 1, cas u = 1 : un argument plus court existe. [mineure, sans erreur]**
- L'aplatissement par mode s de T vaut vec(M) ⊗ C^{(s)}, de rang rang C^{(s)}, qui doit valoir 2 par concision.
- L'aplatissement ({1, s} | …) le force à ≤ 1. La contradiction est donc immédiate, sans passer par C de rang un.
- L'argument écrit est juste. Je le signale seulement comme simplification.

**Points durs examinés, sans objection.**
- **Lemme 6.1 (d).** Le produit N · [[0, I_s], [I_r, −X″]] = I_{r+s} a été refait, tailles de blocs comprises.
- **Étape 2.** diag(C₁^{(s)}, C₂^{(s)}) après changement de bases inversible aux modes 1 et 2.
- **Étape 3.** Le bloc [[C₁^{(s)}, C₀^{(s)}], [C₀^{(s)}, 0]] donne rang C₀^{(s)} = 1 pour tout s ∈ {3, …, d}, donc C₀ de rang un par 6.1 (f).
- **Formes 0–1.** Λ(β_R) ≠ 0 seulement si R ∖ {j} ⊂ R₀. La coordonnée sur w_j se réduit à γ_{R₀∪{j}} par minimalité.
- **Tenseurs qui passeraient entre les cas.**
  - Un mode de dimension 1 après concision : récurrence, sans jamais atteindre l'ordre 2.
  - Le paquet regroupé de dimension 1 : exclu, puisque T serait de rang ≤ 2.
  - C₁ ∈ K·C₀ : impossible, car ι est injective et (c₀, c₁) est une base.
  - T″ de rang ≤ 2 avec T de rang > 2 : exclu à l'étape 2.
- **Transport à regroupement inégal.** Image d'un monôme équilibré de bidegré (k₁, k₂) = (k₁ + k₂) Σ_s |P_s| = (k₁ + k₂)d. Vérifié sur [[0, 1], [2]], [[0], [1, 2]], [[0, 1], [2, 3]] et [[0, 3], [1], [2]].
- **Minorant, multiplicateurs non équilibrés.**
  - La première preuve passe par la graduation, qui est démontrée.
  - La seconde (témoin L) n'en a pas besoin : l'analyse des cas couvre **tous** les monômes de degré ≤ 2d − 1. Je l'ai rejouée par force brute sur toutes les paires (m, J), sans graduation (tests ci-dessous).
  - Il suffit de couvrir les multiplicateurs de degré ≤ 2d − 1 : un certificat de degré 3d − 1 n'en contient pas d'autres.
- **Caractéristique 2.**
  - Pour I₃ : B(I₃, y) = 2 tr y et q(I₃) = 3.
  - Pour W : B(W, y) = 2(y_{ε₁} + y_{ε₂} + y_{ε₃}) et q(W) = 3. Chaque terme de q est bien l'opposé d'un mineur de l'aplatissement ({s} | reste).
  - L'identité (∗) a été refaite.
  - Le cas A passe par M₀⁻¹S_R ⊗ S_C, valable sur tout corps, et par le certificat de I₃ sur 𝔽₂, dont les coefficients sont dans le sous-corps premier. Il couvre donc tout T dont un aplatissement est de rang ≥ 3, sur tout corps de caractéristique 2.

## Tests hors du générateur

Programmes : `contradicteur/ctr.py` et `contradicteur/contre_tests.py`, en Python 3 standard et arithmétique exacte. Ils contiennent des corps GF(p^k) construits par polynôme irréductible, ℚ par `Fraction`, et 𝔽₁₀₀₀₀₀₃. Commande : `python3 -B contre_tests.py tout`.

Ce qui diffère du rédacteur :
- **Le cas B est traité par une recherche.** Le programme essaie tous les triplets de modes et toutes les formes de P¹(F_q) sur les autres modes, ou des formes aléatoires sur ℚ et sur 𝔽₁₀₀₀₀₀₃. Une mise en forme normale 2 × 2 × 2 est vérifiée par (G₁ ⊗ G₂ ⊗ G₃)X = W. La construction du lemme 7.1 n'est pas suivie.
- **Le transport φ est général.**
- **Les certificats sont développés par mon propre code.**
- **Les quadriques de caractéristique 2 sont reconstruites.**
- **Le témoin L est éprouvé par force brute** sur tous les monômes de degré ≤ 2d − 1.
- **D est calculé exactement sur les petits formats par un solveur linéaire gradué.**

Exécution du 11 décembre 2026 : 89 s sur un cœur, **verdict OK, aucun échec.**

| Test | Corps | Résultat |
|---|---|---|
| Certificats de base développés par mon code | ℚ, 𝔽₂, 𝔽₃, 𝔽₄, 𝔽₉, 𝔽₁₀₀₀₀₀₃ | I₃ par det(I + F) : somme 1, degré 6, 17 termes. Bloc entier de W : somme 1, degré 9, 28 termes, équilibré ; réduit modulo 2, il donne un certificat de degré 6 sur 𝔽₂ et 𝔽₄. Quadriques reconstruites : I₃ en degré 4 et W en degré 6, sur 𝔽₂ et 𝔽₄. |
| Formats 2 × 3 × 4, 3 × 3 × 2, 2 × 2 × 2 × 3, tenseur aléatoire (cas A) | les sept corps | 21 sur 21 : certificat transporté depuis I₃, somme 1, degré exactement 3d, ou 2d sur 𝔽₂ et 𝔽₄. Regroupements inégaux [[0, 1], [2]], [[0], [1, 2]] et [[0, 1], [2, 3]]. |
| Mêmes formats, W plongé par injections aléatoires, W ⊗ v (un mode tombe à la dimension 1), W₄ plongé dans 2 × 2 × 2 × 3 | les sept corps | 28 sur 28 : contraction trouvée **par recherche**, puis transport depuis W, somme 1, degré 3d, ou 2d en caractéristique 2. Regroupement [[0, 3], [1], [2]] pour d = 4. |
| Sommes de trois tenseurs de rang un à vecteurs partagés, filtrées par « aplatissements ≤ 2 » (une famille autre que les tenseurs tangents du rédacteur) | les sept corps | 9 sont de rang > 2 : contraction trouvée et certificat de degré 3d ou 2d. Les autres n'ont pas de contraction, et le solveur gradué, appliqué à leur réduction concise (D est invariant par le corollaire 3.2 (a)), ne trouve aucun certificat de degré ≤ 3d. **Aucun tenseur n'a de certificat sans contraction** : 0 cas sur 117, ce qui contrôle le lemme 7.1. |
| Contrôle de cohérence sur un rang exactement 2 : a ⊗ b ⊗ c + a′ ⊗ b′ ⊗ c′ aléatoire, dans les trois formats | les sept corps | 21 sur 21 : aucune contraction, et aucun certificat de degré ≤ 3d sur la réduction concise. Le solveur sur 2 × 2 × 2 et 2 × 2 × 3, rang 2, ne trouve aucun certificat de degré 6 ni de degré 9. |
| Témoin L par force brute, **sans graduation**, sur toutes les paires (m, J) avec deg m ≤ 2d − 1 | ℚ, 𝔽₃, 𝔽₅, 𝔽₉, 𝔽₁₀₀₀₀₀₃ | 0 violation dans 25 cas : 807 576 paires (2 × 3 × 4), 366 282 paires (3 × 3 × 2), 11 536 800 paires (2 × 2 × 2 × 3, d = 4). |
| D exact par le solveur gradué, 2 × 2 × 2 et 2 × 2 × 3 : W tourné, tenseurs aléatoires, sommes dégénérées, rang 2 | 𝔽₂, 𝔽₃, 𝔽₄, 𝔽₅, 𝔽₉ | 80 tenseurs. Les 18 que mon classement (mineur 3 × 3 ou contraction) dit de rang > 2 ont D = 9, ou 6 en caractéristique 2, sans certificat de degré 6 hors de la caractéristique 2. Les 62 autres n'ont aucun certificat jusqu'au degré 9. Accord complet entre le classement et le solveur. |
| Minorant 2d en caractéristique 2, **sans graduation** | 𝔽₂, 𝔽₄ | Tenseurs aléatoires 2 × 3 × 4 et 3 × 3 × 2, multiplicateurs quelconques de degré ≤ 2 (4 560 et 2 754 colonnes) : aucun certificat de degré 5. |
| B₂, rang 3 sur 𝔽₂ et 2 sur 𝔽₄ | 𝔽₂, 𝔽₄ | Décomposition en deux termes trouvée sur 𝔽₄ ; aucun certificat de degré 6 ni de degré 9 sur 𝔽₂ ; la forme normale refuse W. Avec les axiomes x² = x, un certificat existe dès le degré 5. |
| Transport d'un certificat déséquilibré | 𝔽₅ | Syzygie de Koszul ajoutée au certificat de W, puis transport vers W₄ tourné : somme 1, mais degré 14 > 12. Le même transport, avec le certificat équilibré, donne le degré 12. |

**Limites de ces tests.**
- Ce sont des contrôles de cohérence, sur des tenseurs choisis au hasard. Ils ne remplacent aucune étape de la preuve.
- Pour les 117 tenseurs sans contraction, le rang ≤ 2 n'est **pas** établi indépendamment, sauf pour B₂, dont la décomposition est explicite. Le solveur exclut seulement tout certificat de degré ≤ 3d. Un contre-exemple au lemme 7.1 qui s'y cacherait devrait donc avoir D > 3d, ce qui contredirait aussi le théorème, et aucun n'est apparu. Pour les réductions 2 × 2 × 2 (d = 3), l'absence de contraction équivaut au rang ≤ 2 par la classification des faisceaux (Bürgisser, Clausen et Shokrollahi 1997, chapitre 19).
- La famille des sommes dégénérées n'a donné aucun cas B en d = 4. Le cas B en d = 4 n'est couvert que par W ⊗ v et W₄ plongé.

## Verdict global

**Le théorème tient.**
- D_F(T) = 3d si car F ≠ 2, et 2d si car F = 2, pour tout tenseur d'ordre d ≥ 2 de rang > 2 sur F̄, à variables libres et avec la convention de degré du cycle.
- Les corollaires 1 et 2 en découlent. Le degré ne voit pas le rang limite.

**Aucune objection bloquante.**
- L'objection 1 est à corriger avant dépôt. Elle ne touche pas aux mathématiques, mais à ce qui est attribué à Xie : son théorème, énoncé sur ℂ, est **confirmé** ; seule l'extension à 𝔽₂ posée par l'énoncé figé est réfutée.
- Les objections 2 à 5 sont mineures.

**Portée.** Le résultat est exact et local : c'est un théorème sur un système polynomial précis, et non un pas sur P contre NP. Il tient à trois hypothèses indispensables, dont le retrait a été éprouvé :
- les variables libres ;
- le rang sur F̄ ;
- r = 2.
