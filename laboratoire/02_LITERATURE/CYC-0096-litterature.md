# CYC-0096 · Littérature

Statut — Rapport du bibliothécaire (phase 2), rédigé le 11 décembre 2026 dans un contexte neuf (modèle claude-opus-5-5). Lus : l'énoncé figé, la méthode de travail, l'adaptateur du workflow. Non lus : les notes de la direction et tout rapport d'exploration du cycle. Recherche web sur pages HTML et résumés seulement, aucun PDF ouvert, aucun code tiers exécuté. Deux petits programmes écrits à neuf par le bibliothécaire ont contrôlé deux étapes de la preuve de Xie (voir « Contrôles exécutés »).

## Questions et réponses

**Le théorème de Xie donne-t-il la cible ?** Sur ℚ, oui, à deux théorèmes publiés près (Landsberg et Manivel 2004, Ballico et Bernardi 2013). Ce sont des théorèmes sur ℂ, et un certificat sur ℂ pour un tenseur rationnel redescend sur ℚ par l'algèbre linéaire. J'ai refait chaque étape contrôlable de la preuve : le minorant, le majorant par un mineur, la parité de degré, le transfert, la réduction à W, et le certificat de W, recalculé exactement. Je n'y ai pas trouvé d'erreur. Sur 𝔽_p, la preuve passe pour p ≥ 3 sauf en un point : l'énoncé « tous les aplatissements de rang ≤ 2 entraînent l'appartenance à σ₂ » n'est démontré qu'en caractéristique nulle.

**Le degré voit-il le rang limite ?** Non, si la preuve tient. W complété (rang limite 2) et S (rang limite 3) ont tous deux le degré 9 sur ℚ et sur 𝔽_p pour p ≥ 3. Pour tous les témoins de l'énoncé, la déduction est complète sur ces corps, sans le point manquant : chacun a un aplatissement de rang 3 ou se ramène explicitement à W.

**Qu'est-ce qui dépend de la caractéristique ?** Le minorant seulement. La forme linéaire de Xie divise par les factorielles descendantes (R)_t, ce qui exige p > R, donc p ≥ 3 pour deux termes. Les majorants, eux, sont à coefficients entiers et valent sur tout corps. Sur 𝔽₂, le degré des témoins est donc 2d ou 3d, sans qu'on sache lequel.

## Ce que le carnet savait déjà

Index par le sens à jour : manifeste du 11 décembre à 17 h 03, postérieur à la dernière fiche modifiée (16 h 49).

Requêtes `mots_sens.py -k 10` :
- « degré du Nullstellensatz et rang des tenseurs ». Aux rangs 1 et 2 viennent la [fiche de Kunisky et Yu](../../fiches/2026-12-11-resolution-degre-sos-des-principes-du-rang.md) et le [cadrage T2](../../fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md). Suivent le cadrage T1, la méthode polynomiale, le blocage du 6 décembre sur le tenseur de clause, la fiche des méta-mathématiques des bornes algébriques, la piste T3 de la route 3-SAT (rang de bord), le blocage « une borne qui tombe », la famille 379 et le blocage du 9 décembre.
- « rang limite et variétés sécantes, rang limite d'un tenseur ». Au rang 1 vient la section « Ce qui reste ouvert » du cadrage T2. Suivent la piste T3, la fiche de Kunisky et Yu, le tenseur de clause, les définitions des bornes algébriques, les familles 265 et 379, VP–VNP par la géométrie métrique et le concept « limite de méthode ». Aucune fiche ne traite les variétés sécantes pour elles-mêmes.
- « principe du rang faible ». Elle rend la [fiche de Garlík et coauteurs](../../fiches/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md) au rang 1, puis le cadrage T2, Kunisky et Yu, les méta-mathématiques, Nisan–Wigderson contre AC⁰-Frege, les coupures affines, la barrière de Pich et Santhanam et les familles 083 et 244.
- « certificat du Nullstellensatz modulo p et relèvement sur Q ». Au rang 1 vient la section « Ce que cela donne pour la route des preuves » de la fiche de Kunisky et Yu. Suivent la méthode polynomiale, le cadrage T1, la famille 005, le blocage « une borne qui tombe », le dépôt CIKP, le cadrage T2 (corrections du soir), les Mycielski généralisés, le cercle et la famille 330.

Par les mots :
- `memoire.py mots "Nullstellensatz rang tenseur"` : les trois fiches du 11 décembre (Kunisky et Yu, cadrage T2, méta-mathématiques).
- `memoire.py mots "rang limite"` : la famille 379 et des fiches sans rapport.
- `rg -il "xie 2026|2611.02186"` : les deux fiches citées, `lectures-necessaires.md` (Xie « reste à lire pour T2 ») et la ligne BIB-08504 (« résumé seulement »).
- `rg -il "tenseur W|rang de bord|border rank|rang limite"` : le dossier [T de la route 3-SAT](route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md), avec l'état W en réseaux de tenseurs et l'interpolation de Bini, et le dossier sur les tenseurs et les tournesols.

Lues en entier : la fiche de Kunisky et Yu, le cadrage T2 avec ses corrections du soir, la fiche de Garlík et coauteurs. Lus en partie : le dossier T de la route 3-SAT et la section E1 de `07_EXPERIMENTS/CYC-0091/experience.md`.

Outils de CYC-0091, dans `laboratoire/07_EXPERIMENTS/CYC-0091/` :
- **Non réutilisables tels quels.** `experience/ns_cert.c`, `A/ns_groupes.c` et `B/ns_orbites.c` résolvent le système dual de la 3-coloration en codage **booléen**. Leurs inconnues sont des colorations partielles. Ici les variables sont libres : l'espace dual est celui de tous les monômes, et la symétrie est celle des scalaires par étiquette et de l'échange des étiquettes.
- **Réutilisables.** Trois gestes se transposent :
  - l'élimination journalisée qui extrait le certificat (`ns_cert.c`) ;
  - le recollement chinois de plusieurs premiers, la reconstruction rationnelle, puis la revérification exacte avec des `Fraction` (`experience/cert_rationnel.py`) ;
  - la vérification terme à terme, sans symétrie (`experience/verif_explicite.py`).
- **La difficulté de CYC-0091 tombe ici.** Le minorant y restait modulo p, faute de savoir exclure un premier exceptionnel. Ici le témoin dual de Xie est rationnel et explicite (lemme A.1 ci-dessous), donc le minorant vaut directement sur ℚ.

**Bilan.**
- **Ce que le carnet avait.** Le résumé de Xie, relu deux fois. La convention de degré n'y était pas tranchée : le cadrage T2 la donnait à lire avant de figer l'énoncé. Le carnet avait aussi le cas d = 2 par Kunisky et Yu : certificat déterminantiel de degré 6 et forme L_q, avec l'inférence d'un minorant 6 sur 𝔽_p pour p > 2.
- **Ce qu'il n'avait pas.** La preuve de Xie, son minorant pour tout ordre, la réduction aux trois modes actifs, le certificat de W, et le rôle de Landsberg et Manivel ou de Ballico et Bernardi.
- **Une phrase à corriger.** La fiche de Kunisky et Yu dit que le minorant de leur corollaire 2.21 ne distingue pas les tenseurs. C'est vrai, mais en sommes de carrés seulement. En Nullstellensatz, la forme de Xie donne le minorant d(R + 1), bien au-dessus du minorant trivial.

## Le théorème antérieur

**Source.** Ying Xie, « Recursive Reasoning Exploration: Mathematical Research through Evolving Reasoning Graphs (case study: An Exact Certificate-Degree Theorem for Two-Term Tensor Decompositions) », prépublication Xie 2026, arXiv:2611.02186v1 [cs.AI], 1er novembre 2026, lue dans sa version HTML.
- `[lu]` : section 5 et annexe A, par extraction de la page HTML. Le tableau 9 a été recopié intégralement.
- `[lu sur résumé]` : sections 1 à 4, 6 à 8, annexes B et C.

**Provenance.** Selon les remerciements, les arguments, les programmes de contrôle et le brouillon viennent d'un système d'IA (« GPT-6.0 Astra »). L'auteur a fait « an initial audit ». Le tableau 8 range la revue mathématique indépendante parmi les besoins. Aucune relecture par des pairs.

**Énoncé (théorème 5.1).** Pour T ∈ V₁ ⊗ ⋯ ⊗ Vₙ, Vᵢ espaces complexes non nuls de dimension finie, n ≥ 2 et rang complexe de T > 2, on a δ₂(T) = 3n.
- δ_R(T) est le minimum, sur les identités 1 = Σ_J h_J F_J, de max_J deg(h_J F_J), mesuré dans les paramètres d'origine.
- On a F_J = Σ_{r=1}^{R} Π_{i=1}^{n} x_{r,i,j_i} − T_J.
- Le théorème vaut pour toutes les dimensions, facteurs de dimension 1 compris.

**Hypothèses.** Le corps est ℂ (« All polynomial rings are over ℂ unless rational coefficients are specified », annexe A). Les variables sont libres, sans axiome booléen. Aucune hypothèse sur les dimensions.

**Architecture de la preuve** (annexe A, numérotation de Xie) :
- **A.1, forme à étiquettes distinctes.** δ_R(T) ≥ n(R + 1) pour tout T et tout R ≥ 1.
- **A.2, certificat par un aplatissement.** Si un aplatissement a un mineur (R + 1) × (R + 1) non nul, alors δ_R(T) ≤ n(R + 1).
- **A.3, équilibrage.** Les multiplicateurs se projettent sur le caractère trivial du tore {λ_{r,i} : Π_i λ_{r,i} = 1}, sans hausse de degré. Le degré minimal est donc un multiple de n.
- **A.4, identité de bord de degré 9.** C'est le tableau 9 : 19 lignes, pour S = e₀⊗I₂ + e₁⊗J₂ (tranches I₂ et le bloc de Jordan nilpotent J₂).
- **A.5, transfert, et corollaire A.6.** δ_R(T) ≤ (n/k)·δ_R(S) quand S est l'image de T par des applications linéaires sur k modes retenus et des formes linéaires sur les autres.
- **Cas B (section 5 et annexe A.5).** Si tous les aplatissements sont de rang ≤ 2, Landsberg et Manivel 2004 (théorème 5.1 de leur article, selon Xie) et Raicu 2012 placent T dans σ₂ de la variété de Segre. Ballico et Bernardi 2013 (corollaire 1 et notation 1) donnent alors, pour rang > 2, la forme tangente (équation 7 de Xie) :

  T = λ·v₁⊗⋯⊗vₙ + Σᵢ v₁⊗⋯⊗uᵢ⊗⋯⊗vₙ.

  On contracte vers trois modes actifs, puis un cisaillement mène à W₃, dont le certificat de degré 9 se transporte.

## Traduction dans le modèle du cycle

| Xie 2026 | CYC-0096 |
|---|---|
| ordre n | ordre d |
| x_{r,i,j} (étiquette r, mode i, coordonnée j) | V^{(t)}_{a,i} (mode t, coordonnée a, étiquette i) |
| F_J = Σ_r Π_i x_{r,i,j_i} − T_J | f_{a₁…a_d}, identique |
| δ₂(T), max deg(h_J F_J) | D_F(T), même convention, équations comprises |
| corps ℂ, rang complexe | corps F, rang sur F̄ |
| W_n = Σ_i e₀^{⊗(i−1)}⊗e₁⊗e₀^{⊗(n−i)} | W_d de l'énoncé, avec e₀ ↦ e₁ et e₁ ↦ e₂ |
| S (tranches I₂, J₂) | W après échange e₀ ↔ e₁ dans le troisième mode, avec la convention d'indices de l'énoncé |

La convention de degré de Xie est **exactement** celle de l'énoncé : le degré des produits, multiplicateurs compris. Elle ne donne pas le degré des seuls multiplicateurs, qui vaut 3d − d = 2d.

**Corps de définition `[déduction du bibliothécaire]`.**
- *Le degré ne dépend pas de l'extension.* Pour T à coefficients dans F, l'existence d'un certificat de degré ≤ D est un système linéaire à coefficients dans F, dont les inconnues sont les coefficients des g. Il a une solution sur F si et seulement s'il en a une sur toute extension. Donc D_F(T) = D_{F̄}(T) = D_K(T) pour toute extension K.
- *Le rang ne dépend pas du corps algébriquement clos.* Le rang sur ℚ̄ égale le rang sur ℂ : « rang ≤ 2 » est un système polynomial à coefficients dans ℚ̄, et ℚ̄ est algébriquement clos.
- *Conséquence.* Le théorème sur ℂ, appliqué à T rationnel, donne exactement la question 1 sur ℚ.

## Déduction de la cible, étape par étape

### 1. Minorant (lemme A.1) : vérifié, valable sur tout corps où p > R

**Définition.** Un monôme est admissible s'il porte, à chaque étiquette occupée r, exactement une variable de chaque mode. Il définit alors un multi-indice J_r. On pose :
- L(monôme admissible à t étiquettes occupées) = Π_r T_{J_r} / (R)_t, où (R)_t = R(R − 1)⋯(R − t + 1) ;
- L(1) = 1 ;
- L = 0 sur les autres monômes.

**Vérification `[refaite]`.** Soit M un monôme de degré ≤ nR − 1, donc à t ≤ R − 1 étiquettes occupées s'il est admissible.
- *M admissible.* M·Π_i x_{r,i,j_i} est admissible exactement quand r est libre. On compte R − t étiquettes libres, et (R)_{t+1} = (R)_t·(R − t). Donc L(M·Q_J) = (R − t)·T_J·L(M)·(R)_t/(R)_{t+1} = T_J·L(M), et L(M·F_J) = 0.
- *M non admissible.* M·(produit en r) ne peut être admissible que si M est vide en r et admissible ailleurs, c'est-à-dire admissible. Les deux termes sont donc nuls.

**Conclusion.** Un certificat de degré ≤ n(R + 1) − 1 a des multiplicateurs de degré ≤ nR − 1, et L l'envoie sur 1 = 0.

**Traduction pour le cycle.**
- L est rationnelle et explicite. Elle est nulle sur l'idéal tronqué au degré 3d − 1 et vaut 1 en 1. C'est exactement le « témoin dual rationnel » que demande l'énoncé, pour **tout** tenseur, quel que soit son rang.
- La seule condition est que (R)_t soit inversible pour t ≤ R, c'est-à-dire caractéristique 0 ou p > R. Pour R = 2 : **p ≥ 3**.
- Xie ne nomme pas de corps dans le lemme et ne relève pas cette condition.
- Contrôle exécuté : voir C2.

**Antécédent.** C'est la généralisation à tout ordre de la forme L_q de Kunisky et Yu 2026 (proposition 4.1 ; même poids (q − |S|)!/q! = 1/(q)_{|S|}), écrite pour T = I à l'ordre 2. Les deux prépublications ont deux jours d'écart (1er et 3 novembre 2026). Aucune ne cite l'autre. Xie attribue la sienne à un enregistrement interne (« RRE003:cp119-lower »). Le gabarit est celui des « designs » de Buss 1998 `[non lu]`.

### 2. Majorant, cas A (lemme A.2) : vérifié, valable sur tout corps

Si un aplatissement de T a un mineur 3 × 3 non nul, le télescopage ligne à ligne donne le certificat. Le même mineur de la matrice des Q_J est identiquement nul : c'est le produit d'une matrice 3 × 2 par une matrice 2 × 3, et l'identité vaut dans ℤ[x]. Chaque cofacteur contient au plus deux entrées de Q, donc est de degré ≤ 2d. On divise par le mineur de T, qui est dans F et non nul. C'est le certificat de Kunisky et Yu 2026 (section 4.1), étendu aux aplatissements. Il est valable dès que le mineur est inversible dans F, en toute caractéristique.

### 3. Parité de degré (lemme A.3) : vrai sur tout corps, sous une autre preuve

Xie fait la moyenne sur un tore et précise « in characteristic zero ». Sur un corps fini, on remplace la moyenne par une **graduation** :
- on gradue F[x] par les multidegrés par étiquette, modulo la diagonale (1, …, 1) ;
- chaque F_J et la constante 1 sont de degré nul ;
- la composante de degré nul d'un certificat est encore un certificat, de degré au plus égal.

Les monômes de degré nul ont, à chaque étiquette, les mêmes degrés dans les d modes. Donc D_F(T) ∈ dℤ.

`[Déduction du bibliothécaire]` Des multiplicateurs constants sont impossibles : les Q_J ont des supports disjoints, donc Σ c_J Q_J = 0 force c = 0. Il vient D_F(T) ≥ 2d sur tout corps.

### 4. Certificat de W en degré 9 (lemme A.4) : recalculé exactement, entier, valable sur tout corps

Le multiplicateur d'une ligne est κ·A(p, q), avec A(p, q) = (p⁽¹⁾q⁽²⁾ + p⁽²⁾q⁽¹⁾)/2. Le facteur 1/2 disparaît, parce que κ est pair, sauf à la première ligne, où A(1, 1) = 1. Contrôle C1 : la somme des 19 produits vaut exactement 1 dans ℚ[x]. Les multiplicateurs sont à coefficients **entiers**, équilibrés et de degré ≤ 6, et le degré maximal des produits est 9.

Conséquence : D_F(W) ≤ 9 sur **tout** corps, 𝔽₂ compris. On passe de S à W de l'énoncé en renommant c_{r,0} ↔ c_{r,1}. Xie ne signale pas ce caractère entier.

### 5. Transfert (lemme A.5, corollaire A.6) : vérifié, valable sur tout corps

**La substitution.** On pose :
- y_{r,1} = A₁x_{r,1}·Π_{i>k} ℓ_i(x_{r,i}) ;
- y_{r,j} = A_j x_{r,j} pour 2 ≤ j ≤ k.

Alors Q^S(y) = Φ(Q^T(x)), avec Φ = A₁⊗⋯⊗A_k⊗ℓ_{k+1}⊗⋯⊗ℓ_n. Si **S = Φ(T)**, chaque F^S_K(y(x)) est une combinaison linéaire des F^T_J(x).

**Le degré.** Un monôme équilibré de degré k·d_r à l'étiquette r devient un polynôme de degré d_r(n − k + 1) + (k − 1)d_r = n·d_r. Des multiplicateurs équilibrés de degré ≤ k(q − 1) donnent donc des produits de degré ≤ nq.

**Le sens.** Le sens S = Φ(T), où S est l'image de T, est bien celui qu'utilise Xie. Aucune hypothèse sur le corps.

### 6. Cas B : réduction à W, vérifiée sur tout corps, et entrée de σ₂, démontrée seulement en caractéristique nulle

**(i) Réduction à W, à partir de la forme tangente `[refaite]`.**
- *Normalisation.* On absorbe dans λ la composante de uᵢ selon vᵢ. Un mode est « actif » si uᵢ ∉ F̄vᵢ.
- *Deux modes actifs au plus.* T = (λv₁⊗v₂ + u₁⊗v₂ + v₁⊗u₂)⊗v₃⊗⋯, et une matrice 2 × 2 est de rang ≤ 2. Donc rang > 2 exige au moins trois modes actifs.
- *Trois modes actifs, la contraction.* On en retient trois. Sur un mode non retenu, on prend ℓᵢ(vᵢ) = 1, et ℓᵢ(uᵢ) = 0 si le mode est actif. Sur les modes retenus, on prend A_j : vⱼ ↦ e₀, uⱼ ↦ e₁. On obtient Φ(T) = λe₀^{⊗3} + W₃.
- *Le cisaillement.* e₁ ↦ e₁ − λe₀, sur le premier mode, tue le terme pur.

Tout est linéaire et vaut sur tout corps. Xie n'écrit ni l'absorption, ni les formes ℓᵢ, ni le développement du cisaillement.

**(ii) σ₂ = {rang ≤ 2} ∪ τ.** Ballico et Bernardi 2013 `[lu sur résumé]` traitent le rang sur la variété tangentielle, sur ℂ d'après la convention de Xie. Le fait que σ₂ d'une variété lisse soit la réunion des sécantes et des tangentes est classique. `[Inférence du bibliothécaire, non vérifiée en caractéristique p]` L'argument par éclatement de la diagonale ne semble pas dépendre de la caractéristique.

**(iii) « Tous les aplatissements de rang ≤ 2 ⇒ T ∈ σ₂ ».**
- Landsberg et Manivel 2004 `[lu sur résumé]` l'établissent ensemblistement pour tout nombre de facteurs. Leur résumé ne nomme pas le corps : ils travaillent sur ℂ, avec des outils de représentations. Je n'ai pas pu contrôler le numéro « théorème 5.1 » cité par Xie.
- Raicu 2012 donne la version idéale, en caractéristique nulle, d'après un extrait de moteur.
- Landsberg et Weyman 2007, et Oeding et Raicu 2014 pour la variété tangentielle, ne précisent pas de caractéristique dans leurs résumés.
- **Je n'ai trouvé aucun énoncé en caractéristique positive.** Une recherche dédiée n'a rendu que des résultats en caractéristique nulle.

### Bilan de la déduction

| Corps | Minorant 3d | Majorant 3d | Statut |
|---|---|---|---|
| ℚ (et ℂ) | A.1 | A.2, ou cas B via Landsberg et Manivel 2004 et Ballico et Bernardi 2013 | **déduction complète** à partir de théorèmes publiés en caractéristique 0 ; D_ℚ(T) = 3d pour tout T de rang > 2 sur ℚ̄ |
| 𝔽_p, p ≥ 3 | A.1, pour tout T | A.2 si un aplatissement est de rang ≥ 3 ; A.4 et A.5 si T a la forme tangente à trois modes actifs ou plus | complet pour ces deux classes ; **première implication non justifiée** : (iii) en caractéristique p |
| 𝔽₂ | **faux par cette voie** : (2)_1 = 2 = 0 | même chose qu'en caractéristique impaire, certificats entiers | D ∈ {2d, 3d} pour les témoins, ouvert |

**Le lemme qui manque en caractéristique p.** Soit T sur 𝔽̄_p, de rang > 2, dont tous les aplatissements sont de rang ≤ 2. Il faudrait montrer que T admet une contraction Φ(T) ∈ (𝔽̄_p²)^{⊗3} de rang 3.
- Pour d = 3, c'est vrai en toute caractéristique `[déduction du bibliothécaire]`. Les aplatissements de rang ≤ 2 ramènent T dans un format 2 × 2 × 2. Les faisceaux réguliers (I, M) avec M non diagonalisable donnent W. Les faisceaux singuliers vivent dans un format où un mode est de dimension 1, donc sont de rang ≤ 2. Le classement des faisceaux est celui de Bürgisser, Clausen et Shokrollahi 1997, chapitre 19 `[non lu ici]`.
- Pour d ≥ 4, il reste ouvert à ma connaissance.

## Les témoins de l'énoncé : rangs et valeurs que donne la déduction

Rangs `[déductions du bibliothécaire, valables sur tout corps algébriquement clos]` :
- *Rang limite et aplatissements.* Le rang limite majore le rang de chaque aplatissement, qui est semi-continu au sens de Zariski.
- *W.* Il est de rang 3 : une décomposition en deux termes rendrait diagonalisable M₁⁻¹M₂ = M₁M₂ = [[0, 0], [1, 0]], nilpotente non nulle, ce qui est impossible sur tout corps. Son rang limite est 2 : ((e₀ + te₁)^{⊗3} − e₀^{⊗3})/t = W + t(…) + t²e₁^{⊗3}, sans division par un entier.
- *W_d.* Il se contracte sur W, et le rang ne croît pas par une application linéaire. Donc rang > 2 et rang limite 2.

| Témoin | Rang sur F̄ | Rang limite | Cas | D sur ℚ et sur 𝔽_p (p = 3, 5, 7, p > 10⁶) | Certificat | Minorant |
|---|---|---|---|---|---|---|
| I₃ (d = 2) | 3 | 3 | A | 6 | déterminant (A.2), coefficients entiers | L (A.1), p ≥ 3 ; Kunisky et Yu 2026 |
| W (2×2×2) | 3 | 2 | B | 9 | tableau 9, entier | L, p ≥ 3 |
| W complété (2×2×3) | 3 | 2 | B | 9 | tableau 9 transféré : projection du troisième mode F³ → F² | L, p ≥ 3 |
| S (2×2×3) | 3 | 3 | A | 9 | mineur 3 × 3 de l'aplatissement selon a₃, de déterminant 1 sur les colonnes (11, 22, 12), valable sur tout corps | L, p ≥ 3 |
| ⟨3⟩ (3×3×3) | 3 | 3 | A | 9 | mineur 3 × 3 de déterminant 1 | L, p ≥ 3 |
| W₄ (2⁴) | > 2 (4 sur ℂ selon Ballico et Bernardi 2013) | 2 | B | 12 | tableau 9 transféré, ℓ(e₀) = 1 et ℓ(e₁) = 0 sur le quatrième mode | L, p ≥ 3 |

**Question 2.** Au format 2 × 2 × 3, W complété (rang limite 2) et S (rang limite 3) ont le même degré 9, sur ℚ et sur 𝔽_p pour p ≥ 3. **Le degré ne voit pas le rang limite** pour les tenseurs de rang > 2 : il vaut 3d pour tous. L'énoncé général est le théorème 5.1 lui-même, prouvé sur ℚ, et sur 𝔽_p dans les deux classes ci-dessus.

Ces valeurs sont des **déductions**, pas des calculs du bibliothécaire : les certificats et le minorant sont explicites, mais l'énoncé demande un contrôle exact par les explorateurs.

**Question 4 (r ≥ 3).**
- `[Déduction]` Les lemmes A.1 et A.2 donnent D = d(R + 1) dès qu'un aplatissement est de rang ≥ R + 1, en caractéristique 0 ou p > R. Exemple : ⟨4⟩ avec R = 3, D = 12 pour p ≥ 5.
- Le théorème 5.2 de Xie `[lu sur résumé]` traite le faisceau nilpotent (I_m, N), de rang limite m et de rang m + 1 : 3m + 3 ≤ δ_m ≤ 3m + 6. La valeur 3m + 3 est calculée pour m = 2, 3 en élimination rationnelle, et pour m = 4 modulo 1 000 003 puis relevée sur ℚ.
- La borne générale reste ouverte chez Xie. C'est le seul endroit où le rang limite pourrait laisser une trace sur le degré.

## Autres références examinées et leurs limites

- **Kunisky et Yu 2026** (arXiv:2611.05250) `[lu par le carnet]`. Le cas d = 2 complet sur ℝ en sommes de carrés : degré 2r + 2, certificat du Nullstellensatz et forme L_q. Il ne traite ni les tenseurs, ni le rang limite. Son minorant tensoriel (corollaire 2.21) est faible et ne vaut qu'en sommes de carrés.
- **Garlík et coauteurs 2026a** `[lu par le carnet]`. La taille en PCR sur 𝔽₂. Ni degré du Nullstellensatz à variables libres, ni tenseurs.
- **Kollár 1988** `[non lu, notice]`. Borne générale de degré exponentielle en le nombre de variables. Inutile ici.
- **Aliabadi et Friedland 2021** `[lu sur résumé, page ar5iv]`. Ils décident « rang > r » par le système linéaire du Nullstellensatz avec les bornes de Kollár, sur ℂ. Ils ne donnent aucun minorant. Xie les cite.
- **Landsberg et Manivel 2004, Landsberg et Weyman 2007, Raicu 2012, Oeding et Raicu 2014** `[lus sur résumé]`. Équations de σ₂ et de la variété tangentielle, en caractéristique nulle ou non précisée. Ils n'abordent pas le degré du Nullstellensatz.
- **Ballico et Bernardi 2013** `[lu sur résumé]`. Rang sur la variété tangentielle. Le rang de W_d vaut d sur ℂ.
- **Dépendance du degré à la caractéristique.** Grigoriev 1998 pour Tseitin, et Buss et coauteurs 1996 pour les principes de comptage, montrent que le degré du Nullstellensatz peut changer avec la caractéristique `[non lus ici, notices au registre]`. Ici, la seule étape qui en dépend est la division par (R)_t.
- **Galesi et coauteurs 2023**, cités par Xie : le principe du rang en calcul polynomial `[non lu]`.

## Fragilités de la preuve de Xie

1. **Lemme A.1, corps non nommé.** La forme divise par (R)_t et ne vaut que pour p > R. Le minorant est donc faux par cette voie sur 𝔽₂ pour R = 2. Sur ℂ, aucune erreur. Le lemme est attribué à un enregistrement interne (« RRE003:cp119-lower »), sans référence externe ni lien avec Kunisky et Yu 2026, quasi simultané.
2. **Lemme A.3, preuve par moyenne « in characteristic zero ».** Elle ne passe pas telle quelle à un corps fini. La graduation la remplace (étape 3).
3. **Section 5, cas B, et annexe A.5 : entrée de σ₂ en boîte noire.** Elle repose sur Landsberg et Manivel 2004 (« Theorem 5.1 ») et Raicu 2012, deux résultats de caractéristique nulle. Ni le corps ni le numéro ne sont discutés. La section 7 (limites) ne mentionne ni la caractéristique ni les corps finis.
4. **Annexe A.5, corollaire 1 et notation 1 de Ballico et Bernardi.** Ils sont utilisés sans énoncé recopié. L'équation 7 n'est pas affichée dans l'annexe : elle renvoie à la section 5.
5. **Section 5, cas B, normalisation.** « Rank greater than two requires at least three active modes, with uᵢ independent of vᵢ » suppose l'absorption, non écrite, des composantes de uᵢ selon vᵢ. Les formes ℓᵢ de la contraction ne sont pas données. Le cisaillement est affirmé sans développement. Je les ai refaits : c'est correct (étape 6 (i)).
6. **Lemme A.4, tableau 9.** Le certificat vient d'une recherche par ordinateur dont la méthode n'est pas décrite. Sa validité sur ℤ, donc sur tout corps, n'est pas dite. Mon recalcul confirme l'identité.
7. **Annexe B, artefacts non publiés.** Elle parle d'un « local companion package », sans URL. Hors du tableau 9, aucun certificat ni programme n'est rejouable de l'extérieur : certificats du théorème 5.2, contrôles du transfert jusqu'à n = 128, 288 identités de coefficients.
8. **Théorème 5.2 (faisceaux nilpotents).** Le majorant 3m + 6 repose sur une identité de commutateur NH − HN = N. Elle n'est contrôlée que par 112 substitutions exactes jusqu'à m = 8 `[lu sur résumé]`.
9. **Provenance.** Les preuves ont été produites par un système d'IA, l'auteur n'en a fait qu'un audit initial, et le tableau 8 range la revue indépendante parmi les besoins. Aucune relecture par des pairs.

## Contrôles exécutés

Les deux programmes sont écrits à neuf, en arithmétique exacte et sans bibliothèque tierce. Ils sont conservés dans le répertoire temporaire de session, hors du projet.
- **C1, tableau 9.** Les 19 lignes ont été recopiées depuis la page HTML. Le développement exact de Σ κ·A(p, q)·F_{αij} vaut 1. Les multiplicateurs sont à coefficients entiers, et le degré maximal des produits vaut 9.
- **C2, lemme A.1, n = 3, R = 2, T = W.** Le test porte sur 49 504 couples (monôme h de degré ≤ 5, équation J), avec L(1) = 1. On trouve L(h·F_J) = 0 dans tous les cas, sans aucune violation.

## Non vérifié

- Le numéro « théorème 5.1 » de Landsberg et Manivel 2004 et le corps exact de leur article : résumé seulement.
- La caractéristique de Raicu 2012 : extrait de moteur.
- La revue de Landsberg et Weyman 2007 : volume et pages non relevés.
- L'énoncé de Ballico et Bernardi 2013 : résumé seulement. Les pages 881–894 viennent de Xie, alors que la notice arXiv donne 881–984.
- σ₂ = sécantes ∪ tangentes en caractéristique p : inférence.
- Le classement des faisceaux 2 × 2 en toute caractéristique : déduction, non confrontée à une source lue.
- Les sections 1 à 4, 6 à 8 et les annexes B et C de Xie 2026, ainsi que le détail du théorème 5.2 : lus sur résumé par extraction.
- La valeur sur 𝔽₂ : non calculée.

## Sources

- Xie 2026, arXiv:2611.02186v1, https://arxiv.org/html/2611.02186v1 `[lu : section 5 et annexe A ; reste lu sur résumé]`.
- Kunisky et Yu 2026, arXiv:2611.05250 ; Garlík et coauteurs 2026a, arXiv:2608.08760 `[lus par le carnet, fiches du 11 décembre]`.
- Landsberg et Manivel 2004, arXiv:math/0311388, doi:10.1007/s10208-003-0115-9 `[lu sur résumé]`.
- Landsberg et Weyman 2007, arXiv:math/0601452 `[lu sur résumé]`.
- Raicu 2012, arXiv:1011.5867, doi:10.2140/ant.2012.6.1817 `[lu sur résumé]`.
- Oeding et Raicu 2014, arXiv:1111.6202, doi:10.1007/s13348-014-0111-1 `[lu sur résumé]`.
- Ballico et Bernardi 2013, arXiv:1210.7976, doi:10.1080/03081087.2012.716430 `[lu sur résumé]`.
- Aliabadi et Friedland 2021, arXiv:2002.07151, doi:10.1007/s42967-020-00103-4 `[lu sur résumé]`.
- Kollár 1988, doi:10.1090/S0894-0347-1988-0944576-7 `[non lu]`.
- Bürgisser, Clausen et Shokrollahi 1997 ; Grigoriev 1998 ; Buss 1996 ; Buss 1998 ; Galesi 2023 `[non lus ici]`.
- CSV d'attente : `memoire/bibliographie-a-integrer/2026-12-11-cyc96-litterature.csv` (7 travaux).
