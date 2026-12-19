<!-- 2026-12-11 · seconde recherche (recherche-c) du cycle CYC-0096, phase 5 · seconde-recherche-cyc96, Claude Opus 5.5, contexte neuf · pièces lues : AGENTS.md, .claude/workflow-agentique.md, spec.md du cycle, CYC-0096-C.md en entier, CYC-0096-litterature.md en entier ; rapports A et B non lus -->

# CYC-0096 · Seconde recherche avec les mots de C

Chercheur de la seconde recherche (`seconde-recherche-cyc96`, Claude Opus 5.5), 11 décembre 2026, phase 5. Ce rôle est distinct de l'explorateur C, du bibliothécaire et de la direction. J'ai lu en entier l'énoncé figé, le [rapport de C](../03_EXPLORATION/CYC-0096-C.md) et le [dossier du bibliothécaire](CYC-0096-litterature.md). Je n'ai lu ni les rapports A et B, ni `notes-direction.md`.

Aucune opération git, aucun téléchargement, aucun lien PDF ouvert, aucun code tiers exécuté. Les requêtes web ne contiennent que des termes mathématiques. Les pages lues sont des notices arXiv (`abs/`) et un rendu HTML ar5iv.

Marques : `[lu]` pour un texte lu dans son rendu HTML, `[résumé seulement]` pour une notice ou un extrait de moteur, `[Inférence]` pour mes déductions.

## Questions et réponses

**Le phénomène de la caractéristique 2 vu par C est-il connu ? Le degré du Nullstellensatz des équations de décomposition en deux termes y tombe à 2d, au moyen d'une forme quadratique nulle sur les tenseurs de rang un.** Non, pas sous cette forme. Le carnet avait repéré le trou sans le combler. Le dossier du bibliothécaire note que le minorant de Xie divise par 2, donc ne vaut pas sur 𝔽₂, et laisse D ∈ {2d, 3d} ouvert. La fiche de Kunisky et Yu dit que le cas p = 2 n'est pas couvert. La littérature contient deux choses voisines. D'abord, le fait général qu'un degré du Nullstellensatz peut dépendre de la caractéristique : principes de comptage, Tseitin, 3-coloration. Ensuite, une quadrique de caractéristique 2 qui contient la variété de Segre, chez Havlicek, Odehnal et Saniga 2012. Aucune source ne donne de certificat ni de degré pour ce système sur 𝔽₂.

**Les autres pièces de C (graduation par niveaux, regroupement des modes, obstruction du niveau 1) sont-elles nouvelles ?** Non pour les deux premières. La graduation est le lemme A.3 de Xie, que le bibliothécaire a déjà réécrit comme une graduation valable sur tout corps. Le regroupement généralise le transfert A.5 de Xie. L'obstruction 2·TᵀCT = 0 est une preuve directe, au niveau 1, du minorant que donne la forme L de Xie. Le facteur 2 de C est exactement le (R)₁ = 2 par lequel cette forme divise. La réciproque (« seulement si car F ≠ 2 ») n'a été trouvée nulle part.

## Requêtes et résultats

### Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` date du 11 décembre à 17 h 03. La dernière fiche modifiée date de 16 h 49, donc l'index est à jour. Je ne l'ai pas reconstruit.

**Par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 10`) :

| Requête | Ce qu'elle a rendu |
|---|---|
| « Le degré du Nullstellensatz change-t-il en caractéristique 2 ? » | 1. [Kunisky et Yu](../../fiches/2026-12-11-resolution-degre-sos-des-principes-du-rang.md) (questions et réponses). 2. Cadrage T1. 3. [Fiche du cycle 87](../../fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md) (« Ce que le carnet savait déjà »). 4. Cadrage T2 (corrections du soir). 5. Blocage « une borne qui tombe ». 6. Méthode polynomiale. 7. [Garlík et coauteurs](../../fiches/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md), section « La caractéristique 2 ». 8. Pont vers Tseitin. 9 et 10. Familles 209 et 040, hors sujet. |
| « forme quadratique nulle sur les tenseurs de rang un et certificat de degré 2d » | Kunisky et Yu (« Comment la preuve marche »), cadrage T2, « le degré du certificat croît avec le cercle », tenseur de clause, méta-mathématiques des bornes algébriques, familles 006, 095 et 251, fiche de fond 69. Aucune fiche ne parle d'une quadrique nulle sur les tenseurs de rang un. |
| « graduation par blocs de rang un, le degré est un multiple de d » | Kunisky et Yu (étape 2 : parité (X, Y) ↦ (−X, −Y)), familles 192, 270, 135, 184 et 210, blocage « lire une séparation algébrique sur les bits », Garlík et coauteurs, bilan du 9 décembre. Rien sur une graduation par étiquette. |
| « obstruction modulo 2 : un facteur 2 interdit un certificat en caractéristique impaire » | Familles 307, 320, 294, 309 et 021. Puis « deux minima sur base 2CNF », cadrage T1 (« Ce que le carnet savait déjà », qui renvoie à l'obstruction 2-adique du cycle 87), « le degré du certificat croît avec le cercle », cadrage T2. |

**Par les mots** :
- `memoire.py mots "caractéristique 2 Nullstellensatz"` rend huit fiches : cadrage T1, pont vers Tseitin, cycle 87, Kunisky et Yu, cadrage T2, formules itérées, méta-mathématiques et Garlík et coauteurs. S'y ajoute la famille 201, hors sujet.
- `memoire.py mots "Segre"` ne rend rien. `rg -il segre fiches/` ne rend rien non plus.
- `memoire.py mots "mineurs principaux"` ne trouve aucune fiche qui contienne les deux mots. `rg -l "σ₂" fiches/` ne rend rien.
- `memoire.py mots "forme quadratique"`, `"forme polaire"` et `"graduation"` rendent des fiches de Gap-MCSP, de profils quadratiques et des familles de veille, sans rapport avec la question.
- `rg -n "2-adique|dénominateur pair" fiches/` rend la fiche du cycle 87 (« Obstruction 2-adique : tout design de degré ≥ 3 sur ℚ a un dénominateur pair », démontré) et le cadrage T1, qui la reprend.

**Lues en entier** : la fiche de Kunisky et Yu. **Lus en partie** : la section « La caractéristique 2 » de Garlík et coauteurs, les passages du cadrage T2 sur la caractéristique, l'en-tête et le résultat de la fiche du cycle 87.

**Ce que le carnet avait, pièce par pièce.**
- *Le trou de la caractéristique 2.* La fiche de Kunisky et Yu dit que le cas p = 2 n'est couvert « ni par l'article ni par l'inférence ». Son minorant ne vaut que pour p > r et p ≠ 2.
- *Le dossier du bibliothécaire de CYC-0096 l'a repéré précisément, et c'est la réponse au point 3 de la consigne.* Il écrit que la forme L de Xie (lemme A.1) divise par (R)_t et exige donc p > R, soit p ≥ 3 pour deux termes. Il conclut que le minorant est « faux par cette voie » sur 𝔽₂. Il remarque aussi que les majorants sont entiers et valent sur 𝔽₂. Son tableau laisse « D ∈ {2d, 3d} pour les témoins, ouvert » et sa liste « Non vérifié » se termine par « la valeur sur 𝔽₂ : non calculée ». Il a donc vu que la preuve ne passe pas sur 𝔽₂, sans dire si l'énoncé y tombe, ni construire le certificat de degré 2d.
- *Le même motif dans un autre problème.* Au cycle 87, la 3-coloration des Mycielski généralisés se réfute en degré 3 sur 𝔽₂. Sur ℚ, tout témoin dual de degré ≥ 3 doit avoir un dénominateur pair. Le carnet a donc déjà rencontré la paire « témoin dual qui divise par 2 / certificat plus court sur 𝔽₂ ». Le cycle 96 en donne un second exemple, sur un système sans axiome booléen.
- *La graduation et le transfert.* Le dossier contient le lemme A.3 de Xie (moyenne sur un tore, « in characteristic zero ») et sa réécriture par une graduation valable sur tout corps (étape 3), avec D ∈ dℤ et D ≥ 2d. C'est le lemme 1 de C. Le dossier contient aussi le transfert A.5 et le corollaire A.6, qui gardent k modes et contractent les autres en les multipliant dans le premier mode (étape 5). Le lemme 4 de C, qui regroupe les modes selon une partition quelconque, en est la forme générale.
- *Ce qu'il n'avait pas.* Le certificat de degré 2d sur 𝔽₂. Le critère par une forme quadratique q nulle sur les tenseurs de rang un, avec B(T, ·) = 0 et q(T) ≠ 0. La forme close q = σ₂ pour I₃. L'observation que le certificat entier de W de degré 9 a ses termes de niveau 2 à coefficients pairs, et se réduit modulo 2 au certificat de degré 6.

### Recherche web

| Requête | Rendu |
|---|---|
| Nullstellensatz degree characteristic 2 lower bound depends on characteristic | Moshkovitz et Yu (Nullstellensatz effectif sur un corps fini, dépendance en la taille du corps) ; Riis 2026 (arXiv:2611.07280, notice lue : minorants linéaires en caractéristique positive, sans distinction 2 / impair, sans tenseurs) ; IPS en caractéristique positive. Rien sur un système tensoriel. |
| quadrics vanishing on Segre variety characteristic 2 equations | **Havlicek, Odehnal et Saniga 2012** (arXiv:1006.4492) et des exposés de Havlicek de 2013 (« A note on Segre varieties in characteristic two », non ouverts, liens PDF). |
| secant variety Segre equations positive characteristic set-theoretic flattenings | Landsberg et Manivel 2004, Landsberg et Weyman 2007, Raicu 2012, tous en caractéristique 0 (déjà au dossier). Rien en caractéristique positive. |
| Nullstellensatz certificate tensor rank decomposition degree lower bound field characteristic | Galesi et coauteurs 2023 (isomorphisme de tenseurs, degré Ω(n) sur tout corps), Aliabadi et Friedland 2021 (déjà au dossier). Aucun degré qui dépende de la caractéristique. |
| polynomial calculus degree rank principle XY=I characteristic two Galesi Grochow Pitassi She | Galesi et coauteurs 2023 (degré PC ≥ r/2 + 1 sur tout corps), Garlík et coauteurs 2026a (PCR sur 𝔽₂, taille), Kunisky et Yu 2026, Andrews et Forbes (notice lue, hors sujet). Rien sur un degré qui tombe en caractéristique 2. |
| "tensor rank" polynomial calculus degree lower bound characteristic dependent field | Mêmes sources, plus le principe du rang tensoriel sur 𝔽₂ (tenseurs diagonaux, taille). Rien. |
| Nullstellensatz degree matrix rank principle characteristic 2 lower degree than characteristic zero determinant certificate | **Li, Lowenstein et Omar 2016** : au codage de Bayer, le degré du Nullstellensatz d'un graphe non 3-coloriable est minimal sur GF(2) parmi les GF(p) `[résumé seulement]`. Pitassi et Robere 2018 (relèvement du degré au rang), hors sujet. Aucun certificat déterminantiel plus court en caractéristique 2. |
| quadratic form characteristic 2 not determined by polar bilinear form radical defective quadratic form | Notes et articles sur les formes quadratiques en caractéristique 2. La forme polaire y est alternée, et le radical de q peut être strictement plus petit que celui de sa forme polaire. C'est le fait classique, exposé dans Elman 2008 (Elman, Karpenko et Merkurjev). |
| secant variety equations characteristic 2 Segre rank two tensors arbitrary field | **Conca, De Negri et Stojanac 2020** (arXiv:1910.08733, notice lue) : idéaux des variétés sécantes de P¹ × P^{a−1} × P^{b−1} en toute caractéristique. Le reste est en caractéristique 0 ou sans rapport (Seigal et Sturmfels, notice lue par erreur d'identifiant). |
| Hilbert Nullstellensatz degree tensor decomposition two terms border rank exact certificate degree 3n | Xie 2026 lui-même, et Aliabadi et Friedland 2021. Aucune autre source sur ce degré. |
| Conca De Negri Stojanac secant varieties Segre arbitrary characteristic | Confirmation des références de Conca et coauteurs 2020. |

Onze recherches. Pages lues : notice et rendu ar5iv d'arXiv:1006.4492, notices d'arXiv:1910.08733, 2611.07280, 2112.00792 et 1609.09245 (cette dernière lue par erreur, hors sujet).

### Ce que la recherche établit, partie par partie

**1. Graduation par niveaux (D = (K + 1)d).** Elle est déjà dans le carnet : lemme A.3 de Xie, et graduation du bibliothécaire (étape 3 du dossier), valable sur tout corps. Kunisky et Yu en ont la forme la plus simple à l'ordre 2, la parité (X, Y) ↦ (−X, −Y). C ajoute la description explicite des monômes de degré 0 comme produits de blocs u_b et w_c, et la réduction par le tore diagonal maximal pour le calcul.

**2. Obstruction du niveau 1 : 2·TᵀCT = 0.**
- *Le sens « car F ≠ 2 ⇒ D ≥ 3d » est connu.* C'est le lemme A.1 de Xie, sous une autre preuve. `[Inférence]` La forme L de Xie, restreinte au niveau 1, donne au monôme admissible à une étiquette occupée le poids T_J/(2)₁ = T_J/2. Le facteur 2 qui tue la contradiction de C est ce même dénominateur. Les deux preuves échouent donc au même endroit, et le dossier l'avait signalé.
- *Le sens « car F = 2 ⇒ le niveau 1 peut suffire » n'a été trouvé nulle part.* Il n'y a aucune trace d'un degré 2d sur 𝔽₂ pour ce système, ni chez Xie (sur ℂ seulement), ni chez Kunisky et Yu (sur ℝ), ni dans la littérature sur les variétés sécantes.
- *Le motif général est classique.* Le degré du Nullstellensatz dépend de la caractéristique pour les principes de comptage modulo q (Buss 1996 et Buss 2001), pour Tseitin (Grigoriev 1998) et pour la 3-coloration au codage de Bayer, où GF(2) donne le plus petit degré (Li, Lowenstein et Omar 2016). Tous ces systèmes ont des axiomes booléens, ce qui n'est pas le cas ici.

**3. Le critère de la caractéristique 2 (forme quadratique q nulle sur les tenseurs de rang un, B(T, ·) = 0, q(T) ≠ 0).**
- *Le ressort algébrique est classique.* En caractéristique ≠ 2, q(T) = B(T, T)/2, donc B(T, ·) = 0 force q(T) = 0. En caractéristique 2, la forme polaire est alternée et ne détermine plus q. Un vecteur peut alors être dans le radical de B sans annuler q (Elman 2008, par Elman, Karpenko et Merkurjev, partie sur la caractéristique 2) `[cité, non relu ici]`. Le critère de C est cette dissociation, appliquée à l'espace des quadriques qui s'annulent sur la variété de Segre.
- *L'antécédent géométrique le plus proche est Havlicek, Odehnal et Saniga 2012* `[lu : théorème 1 et proposition 1, rendu ar5iv]`.
  - Sur un corps de caractéristique 2 et pour m ≥ 2, ils construisent dans (F²)^{⊗m} une quadrique régulière Q qui contient la variété de Segre et que son stabilisateur laisse invariante.
  - La forme polaire de Q est la forme symplectique produit [·, ·] = det ⊗ ⋯ ⊗ det. La preuve que Q s'annule sur les tenseurs décomposables utilise le cardinal 2^{m−1} et la caractéristique 2.
  - Pour m = 2, Q est x₀₀x₁₁ + x₀₁x₁₀, c'est-à-dire le déterminant.
  - `[Inférence]` En caractéristique impaire et pour m impair, [·, ·] est alternée, donc n'est la forme polaire d'aucune quadrique. C'est le même obstacle que celui de C.
- *Ce que leur quadrique ne donne pas.* `[Inférence]` Q est régulière, donc B(T, ·) = 0 n'arrive que pour T = 0 : elle ne fournit pas le certificat de C. Le q de C pour W (somme de trois mineurs) et pour I₃ (σ₂) est dégénéré, avec T dans le radical de sa forme polaire. Havlicek et coauteurs ne parlent ni de Nullstellensatz, ni de certificat, ni de rang de tenseur.
- *La forme close q = σ₂ pour I₃* n'a pas d'antécédent trouvé. `[Inférence]` Sa forme polaire en X vaut tr(X)tr(Y) − tr(XY), soit (n − 1)tr(Y) en X = Iₙ. Elle s'annule en caractéristique 2 exactement quand n est impair, et σ₂(Iₙ) = n(n − 1)/2 vaut 1 modulo 2 pour n ≡ 3 (mod 4). L'argument porte donc tel quel sur I₃, mais pas sur toute matrice identité. Pour une matrice de rang ≥ 3 quelconque, C passe par la restriction à I₃ (lemme 3).

**4. Regroupement des modes.** Il est déjà dans le carnet, sous la forme particulière du transfert A.5 de Xie, que le dossier a vérifié sur tout corps. Le lemme 4 de C autorise une partition quelconque des modes. Il permet ainsi de remonter le certificat de 𝔽₂ en degré 2d depuis I₃ et W. Cet usage pour le cas de la caractéristique 2 est nouveau ; l'outil ne l'est pas.

**5. Prolongement de C pour r ≥ 3 (chute du degré si et seulement si car F ≤ r).** `[Inférence]` C'est exactement la condition sous laquelle la forme L de Xie cesse d'exister : (R)_t est inversible pour tout t ≤ R − 1 si et seulement si R! l'est, c'est-à-dire p > R. Les calculs de C (I₄ : 6 sur 𝔽₂ et 𝔽₃, 8 sur 𝔽₅, 𝔽₇ et ℚ) tombent précisément sur cette frontière. Aucune source ne l'énonce.

**6. Lemme L en caractéristique p (d ≥ 4).** Je n'ai trouvé aucun énoncé en caractéristique positive pour d ≥ 4, comme le bibliothécaire. Conca, De Negri et Stojanac 2020 traitent en toute caractéristique les formats 2 × a × b, c'est-à-dire d = 3 seulement, que C a déjà réglé par les faisceaux.

Verdict — non retrouvée après la seconde recherche

Précision par partie. Pour le cœur de l'idée, rien n'a été retrouvé : le certificat de degré 2d sur 𝔽₂, par une forme quadratique nulle sur les tenseurs de rang un, de forme polaire qui annule T, avec q(T) ≠ 0, et la conséquence que l'énoncé « 3d » est faux sur 𝔽₂ (D = 2d). Le carnet avait vu le trou (dossier du bibliothécaire : division par 2 dans le lemme A.1, D ∈ {2d, 3d} ouvert sur 𝔽₂), sans le combler. Les pièces d'appui sont déjà dans le carnet : la graduation (lemme A.3 de Xie, réécrit par le bibliothécaire), le transfert (A.5), dont le regroupement est la généralisation, et le minorant en caractéristique ≠ 2 (A.1), dont l'obstruction 2·TᵀCT = 0 est une autre preuve au niveau 1. Les antécédents les plus proches viennent de la bibliographie : le degré du Nullstellensatz dépend de la caractéristique en général (Buss 2001, Grigoriev 1998, Li, Lowenstein et Omar 2016), et une quadrique de caractéristique 2 contient la variété de Segre, mais elle est régulière et ne donne pas de certificat (Havlicek, Odehnal et Saniga 2012).

Test — L'idée vaut ce que valent quatre contrôles. (1) Le contradicteur revérifie à la main le certificat de I₃ sur 𝔽₂ : σ₂ s'annule coefficient par coefficient sur les matrices de rang un, σ₂(I₃) = 3 ≡ 1, et sa forme polaire en I₃ vaut 2·tr ≡ 0. Il recompile, avec un programme à lui, les 13 et 28 termes des certificats de I₃ et de W, et contrôle que le rang de W et de I₃ reste 3 sur 𝔽̄₂. (2) L'énoncé du cycle porte sur 𝔽_p sans exclure p = 2 : la réponse à la question 1 devient « faux pour p = 2 ». Xie, qui travaille sur ℂ, n'est pas réfuté. Il faut le dire ainsi dans le bilan. (3) Prédiction falsifiable pour r ≥ 3 : le degré tombe sous (r + 1)d si et seulement si car F ≤ r, frontière qui coïncide avec l'existence de la forme L de Xie. Tester I₅ (r = 4) sur 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇, comme C le propose : une chute sur 𝔽₅, ou une absence de chute sur 𝔽₃, réfuterait le lien. (4) Généralité du critère en caractéristique 2 : chercher un tenseur de rang > 2 sur 𝔽̄₂ qui ne se restreigne ni à I₃ ni à W, et vérifier que D reste 2d. Sinon, le critère ne vaut que par transport.

## Sources

- Ying Xie, 2026, « Recursive Reasoning Exploration: Mathematical Research through Evolving Reasoning Graphs (case study: An Exact Certificate-Degree Theorem for Two-Term Tensor Decompositions) », prépublication arXiv:2611.02186v1 `[lu par le bibliothécaire, non relu ici]`.
- Dmitriy Kunisky et Xifan Yu, 2026, « The sum-of-squares complexity of linear-algebraic principles », prépublication arXiv:2611.05250 `[lu par le carnet, fiche du 11 décembre]`.
- Michal Garlík, Svyatoslav Gryaznov, Hanlin Ren et Iddo Tzameret, 2026, « The Weak Rank Principle: Lower Bounds and Applications », Garlík et coauteurs 2026a, prépublication arXiv:2608.08760 `[lu par le carnet]`.
- Hans Havlicek, Boris Odehnal et Metod Saniga, 2012, « On invariant notions of Segre varieties in binary projective spaces », Designs, Codes and Cryptography 62, p. 343–356, arXiv:1006.4492, doi:10.1007/s10623-011-9525-x `[lu : théorème 1 et proposition 1, rendu ar5iv]`.
- Aldo Conca, Emanuela De Negri et Željka Stojanac, 2020, « A characteristic free approach to secant varieties of triple Segre products », Algebraic Combinatorics 3 (5), p. 1011–1021, arXiv:1910.08733, doi:10.5802/alco.115 `[résumé seulement]`.
- Elman 2008 : Richard Elman, Nikita Karpenko et Alexander Merkurjev, *The Algebraic and Geometric Theory of Quadratic Forms*, AMS Colloquium Publications 56, 2008 `[cité, non relu ici]`.
- Buss 2001 : Sam Buss, Dima Grigoriev, Russell Impagliazzo et Toniann Pitassi, « Linear Gaps between Degrees for the Polynomial Calculus Modulo Distinct Primes », Journal of Computer and System Sciences 62 (2), p. 267–289, 2001 `[cité, non lu ici]`.
- Samuel R. Buss, Russell Impagliazzo, Jan Krajíček, Pavel Pudlák, Alexander A. Razborov et Jiří Sgall, 1996, « Proof complexity in algebraic systems and bounded depth Frege systems with modular counting », Computational Complexity 6 `[cité, non lu ici]`.
- Dima Grigoriev, 1998, « Tseitin's tautologies and lower bounds for Nullstellensatz proofs », FOCS 1998, p. 648–652 `[cité, non lu ici]`.
- Bo Li, Benjamin Lowenstein et Mohamed Omar, 2016, « Low degree Nullstellensatz certificates for 3-colorability », Electronic Journal of Combinatorics 23 (1), arXiv:1503.04680 `[résumé seulement, lu par le carnet au cycle 87]`.
- Nicola Galesi, Joshua A. Grochow, Toniann Pitassi et Adrian She, 2023, « On the algebraic proof complexity of Tensor Isomorphism », CCC 2023 `[résumé seulement]`.
- Søren Riis, 2026, « Degree profiles of uniform polynomial consequences: Linear lower bounds for Nullstellensatz and Polynomial Calculus », prépublication arXiv:2611.07280 `[résumé seulement, hors sujet]`.
- Landsberg et Manivel 2004 (arXiv:math/0311388) et Aliabadi et Friedland 2021 (arXiv:2002.07151), cités par le dossier du bibliothécaire et retrouvés ici sans rien de neuf `[résumé seulement]`.
- CSV d'attente : `memoire/bibliographie-a-integrer/2026-12-11-cyc96-recherche-c.csv` (Havlicek 2012, Conca 2020, Riis 2026).
