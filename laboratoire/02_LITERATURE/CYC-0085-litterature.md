# CYC-0085 · Littérature · Le profil des degrés deux et trois d'une fonction tirée dans Eₘ est-il proche de l'uniforme ?

Bibliothécaire du cycle, 4 décembre 2026 (Claude Opus 5.5). Phase 2, protocole 2. Lectures : `AGENTS.md`, `.claude/workflow-agentique.md`, `RESEARCH_PROTOCOL.md`, `spec.md` du cycle. Je n'ai lu ni `notes-direction.md`, ni `memoire/evaluation/`, ni le travail de l'explorateur C. Je n'ai téléchargé aucun fichier ni fait aucune opération git. Les pages web consultées sont des pages HTML publiques (arXiv `abs/`, ar5iv, ECCC), lues sans données du projet.

## En bref

- **Aucun antécédent publié ne donne la cible.** Je n'ai trouvé aucun résultat sur la loi des coefficients de bas degré, ou des valeurs sur un petit ensemble fixé de points, d'une fonction **tirée uniformément parmi les fonctions distinctes** de complexité de circuit au plus s. Je n'en ai pas trouvé non plus sur une quantité qui commanderait cette loi. Les recherches ont couvert la complexité, le pseudo-aléa, la cryptographie, la combinatoire des formules aléatoires, l'analyse sur le cube, la théorie des codes et la physique statistique des circuits aléatoires. Le carnet savait déjà que la question est ouverte, même pour **un seul** coefficient cubique (C-208), et que deux cycles de la même famille (C-145, C-169) ont buté sur elle.
- **Théorème le plus général retenu, pour une autre loi.** Brodsky et Hoory 2008 (théorème 1, corollaires 3 et 4), à la suite de Gowers 1996 : la composition de T permutations simples tirées au hasard est ε-proche, en variation totale, d'une permutation k-indépendante. La déduction est complète pour la **loi μ_T d'un circuit tiré au hasard** (§ 3) :
  TV(π₊μ_T, U_π) ≤ ε + binom(k, 2)·2^(−n), avec k = 1 + n + binom(n,2) + binom(n,3), et un support inclus dans E₂T.
  Avec T = O(n²k(nk + log(1/ε))) = O(n⁹) pour ε fixé, on a 2T ≤ m à partir d'un rang. C'est l'issue R2 (a) pour μ_T. Elle ne vaut pas pour ν.
- **Première implication non justifiée : passer de μ_T à ν, l'uniforme sur Eₘ.** La voie naturelle injecte une classe moins chère dans Eₘ, par G ↦ G∘P ou G ↦ G ⊕ H. Elle ne donne qu'une domination ν_π ≥ θ_k·U_π (au mieux), avec θ_k = |Eₘ₋ₖ|/|Eₘ|, et le mécanisme de C-488 borne θ_k par (Lₙ/N)^⌊k/n⌋ : c'est vide dès que k ≥ n·ω(1). Il manque l'un de ces deux ingrédients :
  - (i) une bijection de Eₘ sur elle-même, à coût conservé, qui brasse le profil ;
  - (ii) un contrôle de la multiplicité des descriptions, c'est-à-dire de la repondération par 1/multiplicité qui fait passer de μ à ν.
  Je n'ai trouvé ni l'un ni l'autre dans la littérature.
- **Deux remarques de traduction, à instruire par la démonstration** (inférences du bibliothécaire, non auditées) :
  - **Sous-ensembles bornés de coefficients.** Pour s coefficients fixés, le décalage k ≤ 3s < n échappe à C-488 (exposant ⌊k/n⌋ = 0). La question devient alors un **minorant** de |Eₘ₋ₖ|/|Eₘ| pour k borné. Aucune source ne le fournit.
  - **Issues (b) et (c).** L'événement « x₁ inessentielle » est un événement du profil de masse U_π au plus 2^(−(n−1)−binom(n−1,2)), et Q et K acceptent les fonctions qui le réalisent. Si ν(une variable inessentielle) ≥ δ sur une queue de longueurs, on obtiendrait Δₙ ≥ δ − o(1), et r_Q + r_K ≤ 2 − 2δ, ce qui fait témoigner les deux règles pour δ > 1/8. La seule borne que je sache écrire, ρₙ ≤ 1/(1 + (N/2)·σₙ), demande elle aussi un minorant de rapport (§ 5).

## 1. Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` est daté du 4 déc. à 02 h 12 min 16 s. La dernière fiche modifiée, `2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif.md`, est du 4 déc. à 02 h 11 min 43 s. L'index est donc à jour et je ne l'ai pas reconstruit.

**Questions posées au carnet.**

1. Quelle est la loi des coefficients de bas degré d'une fonction de petite complexité de circuit ?
2. La distance à l'uniforme du profil de coefficients, sous l'uniforme de la boule de circuits, est-elle petite ?
3. Quelle masse les règles quadratique et cubique rejettent-elles sur les fonctions de Eₘ ?
4. Une fonction aléatoire de petite complexité est-elle indiscernable d'une fonction aléatoire (pseudo-aléa) ?

**Requêtes tapées et ce qu'elles ont rendu.**

| Requête | Rendu utile |
|---|---|
| Par le sens (`mots_sens.py … -k 10`), question 1 | Fiche 54 (loi du poids cubique dans la boule, rang 1), veille 192 et 186 (« Petits circuits · Quelle loi porte l'influence ? »), fiche 52, fiche 07 (magnification), blocage « partie multilinéaire », Hirahara 2018. |
| Par le sens, question 2 | Fiche 54 (rang 1), veille 167, 099, 273 et 304 (profils de CYC-0015 et CYC-0017), fiches 52, 50, 48 et 42. |
| Par le sens, question 3 | Fiche 48 (rang 1), fiches 42 et 52, fiche du cycle 84, fiche du blocage, « biais cubique et paires », fiche 38, « masse relative et somme signée », fiche 54. |
| Par le sens, question 4 | Veille Liu–Pass 2020 (rang 1), « marge stricte… support masqué », fiche 03 (preuves naturelles), Hirahara 2018, fiche du blocage (« Ce qui débloquerait »). |
| `memoire.py mots "profil cubique boule"` | Fiches 54, 52 et 48, puis des familles OpenAI hors sujet (354, 132, 152, 099…). |
| `memoire.py mots "loi coefficients circuits aléatoires"` | Fiche 36, familles OpenAI 232, 112, 238, 152 et 079 : rien sur la loi. |
| `memoire.py sens "la loi du profil … est-elle proche de l'uniforme"` | Fiches 48, 52, 54 et 50 ; familles 152, 084, 026 et 080 (« Comment le déséquilibre d'un coefficient cubique borne-t-il l'excès de collision ? »). |
| `grep` des cycles CYC-0022 et CYC-0027 dans `fiches/` | « Biais cubique et paires », « masse relative et somme signée », « solde du passage au rayon prescrit », « orientations 49-50 », « couplage par masques cubiques », « masse des sources à contrôles multiples ». |

**Lus en entier.** Fiche du blocage « critère faux à la seule longueur calculée » ; fiche du cycle 84 ; `CYC-0084-reponse.md` ; exploration B du cycle 84 ; dossier de littérature du cycle 84 ; `CYC-0011-reponse.md` ; `CYC-0011-contradiction.md` (définition des deux règles et témoin à 127 variables) ; C-090, C-093, C-129, C-130, C-133, C-488 et C-489 au registre ; fiches 48, 50, 52 et 54 ; veille 186 (section des petits circuits) ; dossiers de littérature des cycles 15, 17, 22 et 27 ; bilan de CYC-0022 (début).

**Ce que le carnet sait, pour ce cycle.**

- **La famille de cycles qui a buté sur la même loi.** CYC-0015 (C-145, profil mixte quadratique et cubique sur k = ⌊(n−2)/2⌋ indices) et CYC-0017 (C-169, collisions du profil cubique) sont clos au niveau 2, avec la conjecture ouverte. CYC-0022 (C-208, **un seul** coefficient t₁₂₃ à 1/(8√k) près de 1/2) et CYC-0027 (C-238, solde signé du passage M → M+1) sont ouverts eux aussi. Chaque fois, il manque la même chose : la pondération que l'uniforme sur Eₘ donne aux familles construites.
- **Outils déjà acquis.**
  - Symétrie par permutation des entrées : le profil, conditionné à son poids, est uniforme sur sa couche (fiche 52).
  - Involution x₂ ↦ x₂ ⊕ 1 : équilibre conditionnel des bits quadratiques là où le cubique vaut 1 (fiche 48).
  - Translation des entrées (pour m ≥ 1) : le poids cubique a la loi d'un nombre de changements autour d'un sommet uniforme (fiche 54). Le biais vaut 1 − 2μ/(n−2), où μ est l'influence totale moyenne d'une différence seconde (CYC-0022, rapport B).
  - Décomposition en classes complètes de corrections, et identité (1 − λ)·[…] (fiche 50).
  - Domination par θ (C-129), rendue vide par C-488.
- **Témoins de petite longueur.** Les deux implantations de CYC-0084 B donnent κ = 1600/1963 ≈ 0,815 à n = 4, j = 6, alors que θ = 0. À n = m = 4, la somme des deux écarts de CYC-0015 vaut 361/1703.
- **Sources déjà examinées.** Les cycles 15, 17, 22 et 84 ont examiné Diaconis et Freedman (échangeabilité finie), Paninski (collisions), Naor 1993 (petits biais), Oliveira, Pich et Santhanam 2021 (théorème 1.4), Cheraghchi et al. (générateurs locaux pour MCSP), Chow 2011, Jukna 2012 et O'Donnell 2014 (théorème 2.39). Aucune ne donne la loi sous l'uniforme de Eₘ.
- **Ce que le carnet n'avait pas.** Les résultats de k-indépendance des circuits réversibles aléatoires (Gowers 1996, Hoory 2005, Brodsky 2008, Gay 2025), la littérature des formules booléennes aléatoires (Savický 1990, Lefmann 1997, Chauvin 2004, Kozik 2008, Brodsky et Pippenger 2005) et la lecture « décalage k < n » de C-488 pour les sous-ensembles bornés. `rg -i "gowers 1996\|brodsky\|savick\|kozik\|reversible"` dans `fiches/` et `laboratoire/02_LITERATURE/` ne rend rien de pertinent.

## 2. Traduction de la cible, utile pour chercher

- **Le profil est une image linéaire de F sur la boule de rayon trois.** Posons B₃ = {1_T : |T| ≤ 3} ⊂ {0,1}ⁿ, de cardinal k = 1 + n + p + t. Alors a_S(F) = ⊕_{T⊆S} F(1_T), et π(F) = M·(F|_{B₃}), où M est surjective : la matrice est triangulaire, avec F(1_S) de coefficient 1 dans a_S. Donc **TV(ν_π, U_π) ≤ TV(loi de F|_{B₃} sous ν, U_{B₃})**. La cible découle d'une **k-indépendance approchée sur un ensemble fixé de k ≈ n³/6 points**. Pour les seuls coefficients quadratiques, on remplace B₃ par B₂.
- **Caractérisation de Fourier** (O'Donnell 2014, § 6.1, numéro de l'énoncé de mémoire). La loi de F|_D est uniforme si et seulement si E_ν(−1)^{⊕_{x∈T} F(x)} = 0 pour tout T ⊆ D non vide. C'est une reformulation, pas un résultat.
- **Translation** (carnet, CYC-0017 et CYC-0022). Pour m ≥ 1, ν_π est la loi de (D_S F(a))_{|S|∈{2,3}} pour F ~ ν et a uniforme : ce sont les dérivées discrètes d'ordre 2 et 3 en un point uniforme. La cible porte donc sur la **statistique locale moyenne** des fonctions de Eₘ.

## 3. Antécédent retenu : k-indépendance des circuits réversibles aléatoires

**Sources.**
- A. Brodsky et S. Hoory, « Simple permutations mix even better », *Random Structures & Algorithms*, 2008, doi:10.1002/rsa.20194 ; arXiv:math/0411098 (v1 novembre 2004, révisée en juin 2005).
  - Lu sur ar5iv : théorème 1, τ(ε) = Õ(n²k²·log(1/ε)) pour k ≤ 2^(n/50) ; théorème 2, 1/gap = O(n²k) pour k ≤ 2ⁿ − 2 ; corollaire 3, τ(ε) = O(n²k·(nk + log(1/ε))) pour tout k ≤ 2ⁿ − 2 ; corollaire 4, même nombre T de compositions pour une ε-proximité de la k-indépendance, y compris contre un adversaire adaptatif.
  - Numéro de volume et pages de revue non vérifiés.
- Antécédent : W. T. Gowers, « An almost m-wise independent random permutation of the cube », *Combinatorics, Probability and Computing* 5(2), 119–130, 1996. Notice lue dans la bibliographie de Brodsky 2008 ; texte non lu.
- Suites :
  - Hoory, Magen, Myers et Rackoff, « Simple permutations mix well », ICALP 2004 (doi:10.1007/978-3-540-27836-8_65), version de revue en 2005. Notice lue par recherche ; texte non lu.
  - He et O'Donnell 2024, arXiv:2404.14648 : profondeur n·Õ(k²) en architecture à voisins proches. La v4 est **retirée** ; le travail est fusionné dans Gay, He, Kocurek et O'Donnell 2025, arXiv:2502.07159 (profondeur √n·Õ(k³) en architecture plane). Résumés lus.

**Énoncé employé** (Brodsky 2008, définitions et corollaire 4, lus sur ar5iv).
- **Famille.** Les 16n(n−1)(n−2) permutations simples de {0,1}ⁿ de largeur deux, de la forme x_i ← x_i ⊕ g(x_j, x_k) avec i, j, k distincts et g l'une des seize fonctions binaires.
- **Loi.** P est la composée de T telles permutations, tirées uniformément et indépendamment.
- **Conclusion.** Pour tout k-uplet fixé (x₁, …, x_k) de points distincts, la loi de (P(x₁), …, P(x_k)) est à distance en variation totale au plus ε de l'uniforme sur les k-uplets de points distincts. Il suffit pour cela que T ≥ C·n²k(nk + log(1/ε)), où C est une constante absolue que je n'ai pas lue.

**Traduction dans le modèle du cycle.**

| Hypothèse de la source | Dans le cycle |
|---|---|
| Une porte simple, x_i ← x_i ⊕ g(x_j, x_k) | Deux portes de B₂ (g, puis XOR) ; le fil x_i est remplacé. |
| Sortie : la permutation entière | On garde la première coordonnée, F = P(·)₁, qui sort sur un fil gratuitement. Donc F ∈ E₂T. |
| Loi : T portes tirées au hasard (loi μ_T sur les descriptions) | **Pas l'uniforme sur Eₘ.** μ_T pèse chaque fonction selon le nombre de suites de portes qui la calculent. |
| k-uplet fixé de points distincts | D = B₃, k = 1 + n + p + t. |
| Constantes gratuites | Sans objet : elles agrandissent Eⱼ et ne changent rien au support. |

**Déduction complète pour μ_T.**
1. Par le corollaire 4, la loi de (P(x))_{x∈B₃} est à distance au plus ε de l'uniforme sur les k-uplets distincts.
2. Le k-uplet uniforme distinct est à distance au plus binom(k,2)·2^(−n) du k-uplet de points indépendants uniformes. Cette distance est la probabilité d'une collision.
3. La projection sur la première coordonnée ne fait pas croître la variation totale. Les premiers bits de k points indépendants uniformes sont uniformes sur {0,1}^k.
4. L'application linéaire surjective M envoie l'uniforme sur l'uniforme et ne fait pas croître la variation totale.

On obtient **TV(π₊μ_T, U_π) ≤ ε + binom(k,2)·2^(−n)**.

**Valeurs** (calcul de contrôle avec C = 1, (c, β) = (1, 1/4), ε fixé ; non versé au cycle). Avec T = n²k·nk = n³k², on a log₂(2T) = 56,0 à n = 103 (où log₂ m = 19,1), 69,9 à n = 300 (log₂ m = 66,8) et 73,6 à n = 400 (log₂ m = 91,4). Le support de μ_T entre donc dans Eₘ vers n ≈ 305, rang qui dépend de la constante C. Le terme binom(k,2)·2^(−n) vaut 2^(−69) à n = 103. Le théorème 1, plus économe, demande k ≤ 2^(n/50), ce qui n'est vrai qu'à partir de n ≈ 1 500.

**Ce que cela donne.** L'issue R2 (a) **pour la loi d'un circuit tiré au hasard**, avec une constante absolue non lue. Comme l'exige R3, une simulation par circuits tirés au hasard estime cette loi μ, pas ν.

## 4. Première implication non justifiée : de μ_T à ν

**(i) Les deux lois ne se comparent pas sans la multiplicité.** On a ν(f) = 1/|Eₘ| sur Eₘ, alors que μ_T(f) est proportionnel au nombre de descriptions de f. Pour obtenir ν à partir de μ, il faut repondérer chaque f par l'inverse de sa multiplicité. La source ne dit rien de la corrélation entre cette multiplicité et π(f). Les formules aléatoires montrent que l'écart peut être massif : dans le modèle des arbres ET/OU uniformes de taille → ∞, à nombre de variables fixé, Pr(f) ~ c_f·k^(−L(f)−1) (Kozik 2008, d'après Genitrini et Mailler, arXiv:1507.08448). La loi des descriptions se concentre donc sur les fonctions simples. ν supprime ce biais par définition, et la loi de ν reste inconnue.

**(ii) La voie par injection est fermée par le mécanisme de C-488.** On peut composer avec P. Pour une permutation P à T portes, G ↦ G∘P injecte Eₘ₋₂T dans Eₘ, puisque P se calcule sur ses n fils en 2T portes. Pour G équilibrée, (G∘P)|_{B₃} est proche de l'uniforme d'après le § 3. En moyennant sur P comme dans la preuve de C-129, on obtient au mieux ν_π ≥ θ₂T·(U_π − err), avec θ₂T = |Eₘ₋₂T|/|Eₘ| restreint aux G équilibrées. Le tableau des transports de la critique du cycle 84 (« autre écart d, exposant ⌊d/n⌋ : oui ») donne θ_k ≤ (Lₙ/N)^⌊k/n⌋. Pour k = 2T = O(n⁹), c'est 2^(−Ω(n⁹)) : **vide**. Il en va de même des sous-familles exactement k-indépendantes que Eₘ contient :
- polynômes de hachage, ou constructions d'Alon 1992 et de Naor 1993, de coût poly(n) ;
- classes complètes de corrections de CYC-0015.

Elles donnent une composante uniforme de poids |H|/|Eₘ| que rien ne minore (c'est le λ de la fiche 50).

**Conséquence.** Toute domination de la forme ν_π ≥ θ_k·U_π tirée d'une injection Eₘ₋ₖ → Eₘ est vide dès que k ≥ n·ω(1). [Inférence du bibliothécaire, qui ne fait qu'appliquer C-488 à un décalage quelconque.] Seules deux voies échappent à ce mur :
- **(a)** des bijections de Eₘ à coût conservé qui brassent le profil. Le carnet n'en connaît que le groupe hyperoctaédral des entrées et la négation de la sortie, pour m ≥ 1. Ce groupe ne brasse pas le profil : il le déplace au sens du § 2.
- **(b)** des décalages k < n, qui ne concernent que des sous-ensembles bornés de coefficients (§ 5).

## 5. Exemples limites de l'énoncé, vus de la littérature

- **Sous-ensemble borné de coefficients** (un u_{ij}, ou s coefficients). L'injection G ↦ G ⊕ H, avec H un polynôme sur ces s monômes, coûte au plus 3s portes. Elle donne la loi de ces s bits ≥ θ₃ₛ·U, comme dans C-129. Pour 3s < n, C-488 ne borne rien, car l'exposant ⌊3s/n⌋ vaut 0. Le comptage connaît log|Eⱼ| à O(j) près seulement (Shannon 1949, Lupanov 1958, Jukna 2012), et Chow 2011 donne une croissance, donc un **majorant** de |Eⱼ₋cn|/|Eⱼ|. **Aucune source ne minore |Eₘ₋ₖ|/|Eₘ| pour k borné.** Une seule ligne cubique compte n − 3 coefficients ; elle n'est pas bornée et retombe sous le mur.
- **Seuls les coefficients quadratiques.** La traduction et le § 3 restent identiques avec B₂ (k = 1 + n + p). La première implication manquante est la même.
- **Issues (b) et (c), par une variable inessentielle.** [Inférence du bibliothécaire, à vérifier par la démonstration.]
  - Soit ρₙ = |Eₘ(n−1)|/|Eₘ(n)| la masse sous ν de « x₁ inessentielle ». Fixer x₁ = 0, constante gratuite, montre que Eₘ(n−1) est exactement l'ensemble des fonctions de Eₘ qui ignorent x₁.
  - Sur cet événement, la ligne de x₁ est nulle dans G_u, de degré 0 ≤ 2, donc Q accepte. Pour i = 1, la ligne A est nulle, donc K accepte. Sous U_π, l'événement a masse 2^(−(n−1)−binom(n−1,2)).
  - L'injection (G, x₀) ↦ G ⊕ 1_{x₀}, de Eₘ₋ₙ(n−1) × {x₀ : x₀,₁ = 1} dans Eₘ(n) ∖ Eₘ(n−1), est injective. En effet, G est déterminée par la moitié x₁ = 0 du résultat. Elle donne ρₙ ≤ 1/(1 + (N/2)·σₙ), avec σₙ = |Eₘ₋ₙ(n−1)|/|Eₘ(n−1)|.
  - Conclure ρₙ → 0 demande σₙ·2ⁿ → ∞, donc un **minorant** du rapport à un minterme, alors que C-488 n'en donne qu'un majorant (σₙ ≲ Lₙ/2^(n−1)). À l'inverse, si ν(∃ i inessentielle) ≥ δ sur une queue de longueurs, alors Δₙ ≥ δ − o(1) (issue c) et r_Q + r_K ≤ 2 − 2δ, d'où l'issue (b) pour δ > 1/8.
  - La borne de la fiche 54, Pr[J > 0] ≤ m(m+1)/(n(n−1)), est triviale dans le régime m/n³ → ∞. Je n'ai trouvé aucune source sur la proportion des fonctions de complexité ≤ s qui dépendent de toutes leurs variables.
- **β petit, c grand.** Les références du § 3 ne dépendent pas de (c, β), sinon par la condition 2T ≤ m, qui recule avec c. La première implication manquante ne change pas.

## 6. Autres références examinées et leurs limites

| Référence | Ce qu'elle établit | Pourquoi elle ne s'applique pas |
|---|---|---|
| Gowers 1996 ; Hoory 2005 ; He et O'Donnell 2024 (retiré, fusionné) ; Gay 2025 | k-indépendance approchée des circuits réversibles aléatoires, sous diverses architectures. | Même limite qu'au § 3 : loi des descriptions tirées au hasard. |
| Savický 1990 | La loi de la fonction calculée par une formule aléatoire de profondeur i, construite par itération d'un connecteur, tend vers l'**uniforme sur toutes** les fonctions quand i → ∞, à n fixé. Résultat rapporté par Brodsky et Pippenger 2005 et par Mozeika 2009 ; texte non lu. | Régime saturé (taille ≫ 2ⁿ/n), loi des descriptions, n fixé. |
| Lefmann 1997 ; Chauvin 2004 ; Kozik 2008 ; Brodsky et Pippenger 2005 | Loi limite des arbres ET/OU uniformes de grande taille : Pr(f) ~ c_f·k^(−L(f)−1). | Mesure sur les descriptions, n fixé, taille → ∞. Elle montre seulement l'ampleur possible du biais de multiplicité. |
| Mozeika 2009 (physique statistique) | Formules aléatoires bruitées, transitions de phase. La croissance suit Savický, et les formules typiques calculent toutes les fonctions avec probabilité uniforme. | Régime de profondeur → ∞, loi des descriptions ; rien sur l'uniforme des fonctions distinctes. |
| Alon 1992 ; Naor 1993 | Espaces k-indépendants ou à petit biais, calculables par de petits circuits. | Ils fournissent des sous-familles exactement uniformes sur B₃ dans Eₘ, de poids inconnu (§ 4). |
| Razborov 1997 ; Santhanam 2020 (ITCS, « Pseudorandomness and the Minimum Circuit Size Problem ») | Sous une fonction pseudo-aléatoire, les fonctions **d'une famille échantillonnée** de petite complexité trompent tout test polynomial. Santhanam : l'existence de lois pseudo-aléatoires à support de complexité s(O(n)) équivaut à la difficulté en moyenne de MCSP ; conjecture d'universalité (résumé ECCC TR19-155 lu). | Résultats conditionnels, sur une loi échantillonnée, pas sur l'uniforme de Eₘ. Le résumé ne parle pas de l'uniforme des tables faciles. |
| O'Donnell 2014, ch. 9 (inégalités de niveau k ; numéro de mémoire) | Majorent le poids de Fourier de bas niveau d'un ensemble de densité α par (O(log(1/α)/k))^k. | Ici α = |Eₘ|/2^N et log(1/α) ≈ N : la borne est vide pour k ≥ 2. Le profil ne lit qu'un ensemble fixé, et les orbites du groupe hyperoctaédral sont trop petites pour moyenner. [Inférence] |
| Chow 2011 ; C-488 | Majorants de θ_k = |Eₘ₋ₖ|/|Eₘ|. | Mauvais sens pour minorer κ ; c'est ce qui ferme la voie par injection. |
| Shannon 1949 ; Lupanov 1958 ; Jukna 2012 | log|Eₘ| à O(m) près ; Lupanov pour β > 1. | Précision insuffisante pour un rapport de boules voisines. |

## 7. Ingrédient manquant et lectures proposées

**Ingrédient manquant, nommé.** Une estimation de la loi de F|_D, pour un ensemble D fixé de taille poly(n), sous l'**uniforme des fonctions distinctes** d'une boule de circuits dans le régime n³ ≪ m ≪ 2ⁿ/n. Il suffirait, de façon équivalente :
- de contrôler la **multiplicité des descriptions** en fonction du profil ;
- ou d'avoir un **minorant de rapports de boules voisines** |Eₘ₋ₖ|/|Eₘ| pour k < n ;
- ou de borner la masse ν des fonctions à variable inessentielle.

**Branches où chercher ensuite.** Je propose ces lectures pour `lectures-necessaires.md` ; je n'ai pas modifié ce fichier.
- Les **dénombrements fins des classes de complexité** de l'école russe : fonctions de complexité exactement s, fonctions qui dépendent essentiellement de toutes les variables (Lupanov, Nechiporuk, Lozhkin, Red'kin, Chashkin). Je n'en ai vérifié aucune ; la recherche du 4 décembre n'a rien rendu de précis.
- La **loi des fonctions calculées par des DAG uniformes sur les fonctions distinctes** dans la combinatoire analytique (suites de Genitrini, Gittenberger et Mailler sur les classes d'équivalence d'arbres, « quotient models »). Le modèle quotient de Genitrini et Mailler (arXiv:1507.08448) est le plus proche de « chaque fonction comptée une fois » parmi ce que j'ai vu, mais il porte sur des arbres, pas sur des DAG à partage.
- Le texte de Brodsky 2008, pour la constante absolue C du corollaire 3, si la direction veut un premier n explicite pour μ_T.

## Références

Toutes les citations ci-dessous sont marquées par leur degré de vérification.

- Alon 1992 · N. Alon, O. Goldreich, J. Håstad, R. Peralta, « Simple constructions of almost k-wise independent random variables », *Random Structures & Algorithms* 3(3), 289–304, 1992, doi:10.1002/rsa.3240030308 ; notice vérifiée (Crossref et page de l'auteur, par recherche) ; texte non lu.
- Brodsky 2008 · A. Brodsky, S. Hoory, « Simple permutations mix even better », *Random Structures & Algorithms*, 2008, doi:10.1002/rsa.20194 ; arXiv:math/0411098. Théorèmes 1 et 2, corollaires 3 et 4, lus sur ar5iv ; volume et pages non vérifiés.
- Brodsky et Pippenger 2005 · A. Brodsky, N. Pippenger, « The Boolean functions computed by random Boolean formulas or how to grow the right function », arXiv:cs/0302028. Résumé lu ; version de revue (*Random Structures & Algorithms*, 2005) de mémoire, non vérifiée.
- Chauvin 2004 · B. Chauvin, P. Flajolet, D. Gardy, B. Gittenberger, « And/Or trees revisited », *Combinatorics, Probability and Computing* 13(4–5), 475–497, 2004. Notice lue dans la bibliographie de Genitrini et Mailler (ar5iv 1507.08448).
- Chow 2011 · déjà au carnet (BIB-07072).
- Gay 2025 · W. Gay, W. He, N. Kocurek, R. O'Donnell, « Pseudorandomness properties of random reversible circuits », arXiv:2502.07159, v1 du 11 février 2025. Résumé lu.
- Genitrini et Mailler 2015 · A. Genitrini, C. Mailler, « Generalised and quotient models for random And/Or trees and application to satisfiability », arXiv:1507.08448. Introduction lue sur ar5iv (théorème 3, d'après Kozik) ; lieu de publication non relevé.
- Gowers 1996 · W. T. Gowers, « An almost m-wise independent random permutation of the cube », *Combinatorics, Probability and Computing* 5(2), 119–130, 1996. Notice lue dans la bibliographie de Brodsky 2008 ; texte non lu.
- He et O'Donnell 2024 · W. He, R. O'Donnell, « Pseudorandom permutations from random reversible circuits », arXiv:2404.14648, v1 du 23 avril 2024 ; v4 retirée le 12 février 2025, travail fusionné dans arXiv:2502.07159. Page `abs/` lue.
- Hoory 2005 · S. Hoory, A. Magen, S. Myers, C. Rackoff, « Simple permutations mix well », ICALP 2004, LNCS 3142, doi:10.1007/978-3-540-27836-8_65 ; version de revue en 2005 (*Theoretical Computer Science*), de mémoire, non vérifiée.
- Jukna 2012 · déjà au carnet (BIB-07005).
- Kozik 2008 · J. Kozik, « Subcritical pattern languages for And/Or trees », *Fifth Colloquium on Mathematics and Computer Science*, DMTCS Proceedings, 2008. Notice et énoncé lus chez Genitrini et Mailler ; pages non relevées.
- Lefmann 1997 · H. Lefmann, P. Savický, « Some typical properties of large AND/OR Boolean formulas », *Random Structures & Algorithms* 10, 337–351, 1997. Notice lue chez Genitrini et Mailler.
- Lupanov 1958 · déjà au carnet (BIB-07295).
- Mozeika 2009 · A. Mozeika, D. Saad, J. Raymond, « Computing with noise: phase transitions in Boolean formulas », *Physical Review Letters* 103, 248701, 2009, doi:10.1103/PhysRevLett.103.248701 ; arXiv:0908.3981. Résumé lu.
- Naor 1993 · déjà au carnet (BIB-04956).
- O'Donnell 2014 · déjà au carnet (BIB-05039) ; § 6.1 et ch. 9 cités de mémoire pour leurs numéros.
- Razborov 1997 · déjà au carnet (BIB-07217).
- Santhanam 2020 (ITCS) · R. Santhanam, « Pseudorandomness and the Minimum Circuit Size Problem », ITCS 2020, LIPIcs 151, 68:1–68:26, doi:10.4230/LIPIcs.ITCS.2020.68 ; ECCC TR19-155. Résumé ECCC lu. Attention : la clé « Santhanam 2020 » du carnet (BIB-07067) désigne un autre travail.
- Savický 1990 · P. Savický, « Random Boolean formulas representing any Boolean function with asymptotically equal probability », *Discrete Mathematics* 83(1), 95–103, 1990. Titre vérifié (résumé étendu de 1988, researchr), année rapportée par Brodsky et Pippenger ; volume et pages de mémoire, non vérifiés.
- Shannon 1949 · déjà au carnet (BIB-07296).
