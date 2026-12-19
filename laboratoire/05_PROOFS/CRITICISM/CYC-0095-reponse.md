# CYC-0095 · Réponse du rédacteur à la critique et au formaliseur

Rédacteur du cycle (agent Claude Opus), 10 décembre 2026. Pièces : la [critique](CYC-0095-critique.md) (objections O1 à O9) et ses tests (`laboratoire/07_EXPERIMENTS/CYC-0095/contradicteur/`), le [rapport du formaliseur](../../06_LEAN/CYC-0095/formalisation.md). Version corrigée : [CYC-0095 v2](../DRAFTS/CYC-0095-v2.md) ; la [version 1](../DRAFTS/CYC-0095.md) n’est pas modifiée. Expérience : `experience_v2.py`, [compte rendu v2](../../07_EXPERIMENTS/RESULTS/CYC-0095-experience-v2.md).

## Questions et réponses

**Le théorème principal change-t-il ?** Non. Le plancher θn^{2/3}/29,1 − 1 tient ; seule la constante intermédiaire du cas 3 est corrigée (24576^{1/3} = 29,0739… au lieu de 29,07). Ce qui change, c’est la portée écrite : coût de type produit, famille 𝓕(λ₀), seuils pour la seule famille infinie λ₀ > 2√2.

**Une objection est-elle refusée ?** Non. Huit sont acceptées ; O5 est acceptée et va plus loin que demandé : j’ai démontré un minorant du schéma par horaires valable pour toute M₀ admissible, et il coïncide avec la valeur calculée sur les douze instances.

**Ai-je trouvé d’autres erreurs ?** Une, de même nature que O1 : trois constantes du tableau de recoupement du plancher en √n étaient arrondies par excès alors qu’elles minorent. Corrigées ; aucun énoncé n’en dépendait.

## Tableau

| Objection | Gravité (critique) | Sort | Où dans la version 2 |
|---|---|---|---|
| O1 · constante 29,07 | mineure | acceptée | théorème 13 (énoncé et cas 3) ; « Changements » ; C15 |
| O2 · type produit seulement | moyenne | acceptée | titre, « Questions et réponses », section 0 « Deux types de coût », théorèmes 11, 13, 20, propositions 17, 18, réponse à la question 2, section 6, « Portée » |
| O3 · famille du théorème 8.3 | moyenne | acceptée | théorème 13, « Ce que le théorème dit de la source », section 6 « La famille du théorème 8.3 » [ouvert], tableau des points ouverts |
| O4 · Fano, Petersen sans famille infinie | mineure | acceptée | section 0 « Familles infinies » (Nilli 1991, [cité, non relu]) ; théorème 13 ; C15 |
| O5 · petits cas contre trois M₀ | moyenne | acceptée, et réglée par une preuve | proposition 30 (nouvelle), méthode et tableau de la section 5, obligation L19 ; C18 |
| O6 · points ajoutés de la proposition 10 | mineure | acceptée | proposition 10, « Points ajoutés » |
| O7 · profil : familles uniformes | mineure | acceptée | proposition 16, section 3.3, écart 11, points ouverts |
| O8 · « S̄ ≈ √n » | mineure | acceptée | corollaire 14 |
| O9 · étapes 6 et 7, espaces non coordonnés | mineure | acceptée | C16, C17 ; marques du théorème 13 |

## Détail

**O1 (acceptée).** 24576^{1/3} = 29,0739…, et 29,07 est un arrondi par défaut d’une constante qui divise une minoration : E > θn^{2/3}/29,0739 n’entraîne pas E > θn^{2/3}/29,07 (témoin `temoin_29_07` du formaliseur). Le théorème 13 garde désormais 24576^{1/3} dans son minimum et note 29,07 < 24576^{1/3} < 29,08. La borne finale θn^{2/3}/29,1 − 1 était juste (29,1³ > 24576) et ne change pas. J’ai revu chaque arrondi dans le sens où il sert : 20,16 (≥ 8192^{1/3}, bon), 9,16 dans (θ²/768)^{1/3} = θ^{2/3}/9,157… (bon), 1,26·10⁴ comme seuil suffisant (bon), 1,15·10^{12} (approximation annoncée comme telle). **Autre erreur trouvée** : dans le tableau de recoupement de la section 3.1, 0,190, 0,191 et 0,093 arrondissaient par excès des constantes de minorants (0,1895 ; 0,1909 ; 0,0927) ; elles deviennent 0,189, 0,190 et 0,092. C15 contrôle les arrondis en entiers.

**O2 (acceptée).** Les planchers de coût emploient ρ_t ≤ E, que seul le type produit garantit. La version 2 le dit dans le titre, les « Questions et réponses », chaque énoncé de plancher, la réponse à la question 2 et la portée. Une sous-section de la section 0 dit ce qui vaut aussi pour le type « programmation dynamique » : tout ce qui ne parle pas du coût (lemmes 1 à 5, fait 6, question 1, structure du schéma par horaires, critères), la majoration (κ_DP ≤ κ), et le corollaire 14 lu sur les paramètres, qui exclut la conception de la section 9 quel que soit le type. Ce qui ne vaut pas : les planchers de coût, parce que dans le type DP un grand ρ_t ne coûte rien et w_t ≤ ρ_t peut être bien plus petit. Le plancher au-delà de √n pour le type DP est marqué [ouvert].

**O3 (acceptée).** Le théorème 13 est démontré sur 𝓕(λ₀), pas sur la 3-CNF aléatoire du théorème 8.3 de la source (par F⋆ ou par les feuilles de la sparsification). La section 6 nomme ce qu’il faudrait : un lemme de coupe pour cette famille, à degrés bornés (au moins c·M − c′·s occurrences étrangères pour tout partage en groupes de taille ≤ s) ; F⋆ contient des cycles de 2-clauses et cette coupe n’y est pas démontrée [ouvert]. Le document ne parle plus de dépasser « le plancher publié » sans dire la famille ; il dit « au-dessus des planchers connus sur 𝓕(λ₀) » (théorème 11 ; théorème 8.1 de la source par la largeur d’arbre).

**O4 (acceptée).** La section 0 dit que seule λ₀ > 2√2 décrit une famille infinie (Brito 2022), que 𝓕(λ₀) est finie pour λ₀ < 2√2 par la borne d’Alon–Boppana (Nilli 1991, [cité de mémoire par le contradicteur, non relu ; publié]), et donc que θ ≤ 0,0572 + o(1) pour toute suite infinie. Fano et Petersen sont présentés comme des graphes isolés ; les seuils 1,2·10⁹ et 4,9·10⁹ sont retirés de l’énoncé du théorème 13. C15 les affiche encore, étiquetés « graphe isolé, aucune famille infinie ».

**O5 (acceptée, réglée par une preuve).** J’ai suivi la seconde voie proposée. La proposition 30 minore ρ^min_t du schéma par horaires pour **toute** M₀ admissible : la somme, sur les groupes, du plus grand ensemble sans cycle d’occurrences éloignées et étrangères (arcs o → o′ si dist(d_{e_o}, a_{v_{o′}}) ≤ R_s − 1). La preuve emploie que ces occurrences ne perdent pas leur variable (σ_o = 0) et que leurs coefficients hors du groupe de la clause sont constants et ne sont non nuls que le long d’un arc (propositions 22 et 25). C18 calcule ce minorant exactement : il est égal à la valeur des trois M₀ essayées sur les douze instances de B. Les valeurs « horaires : max ρ^min » sont donc exactes pour toute M₀, et l’écart strict avec le modèle vaut pour toute M₀ sur dix instances. L’explication de l’écart, que la critique trouvait limitée aux pertes, est réécrite à partir de cette proposition. Les colonnes ρ^C et Σ ρ^min restent annoncées « pour les trois M₀ essayées ».

**O6 (acceptée).** La proposition 10 donne la conception aux points ajoutés pour la récupération : un seul groupe {v_1, …, v_k, z}, toutes les clauses affectées à ce groupe, 𝓡 = 0. La condition (3) y est vide et la famille n’y est pas logée ; elle l’est donc en exactement m points (le test T5 du contradicteur le vérifie).

**O7 (acceptée).** La proposition 16 est restreinte aux familles produit à probabilité uniforme ; sa preuve emploie E X_h = E Y_h, qui en dépend. Les familles produit à probabilités π_v adaptées aux groupes passent dans les points ouverts, avec les familles non aléatoires.

**O8 (acceptée).** La phrase « √n groupes, donc S̄ ≈ √n » est retirée. Le corollaire 14 renvoie directement au théorème 13 : la conception de la section 9 aurait s_t, ρ_t et q_t tous Õ(√n), ce que le théorème interdit sur 𝓕(λ₀) pour n grand. Le corollaire est énoncé sur les paramètres (voir O2).

**O9 (acceptée).** Deux contrôles ajoutés, plus un pour O5. C16 rejoue les étapes 3 à 8 sur 18 grandes conceptions concrètes (n = 150 à 450), avec les lois marginales exactes de X_h − Y_h : groupes légers, minoration de l’étape 7, conclusion de l’étape 8. Limite dite dans le compte rendu : à ces tailles, la plupart des conceptions tombent au cas 3, et les minorations y sont négatives, donc vérifiées sans mordre ; le cas 2 n’est pas atteint. C17 rejoue les lemmes 3 et 4 et l’étape 1 sur 12 vrais schémas à espaces non coordonnés (34 tels espaces, 35 316 familles, 204 déterminants) : aucun échec, le lemme 4 est atteint avec égalité pour 12 familles. Les marques du théorème 13 citent C16 et C17.

**Section 9 de la source.** Comme le note le contradicteur, elle est au conditionnel. La version 2 le dit : le théorème 13 tranche, sur 𝓕(λ₀) et pour le type produit, une question que les auteurs laissent ouverte, et ne contredit aucune de leurs affirmations.

## Remarques du formaliseur

- **Constante 29,07** : même point que O1, accepté. Le formaliseur l’établit par `arrondi_29_07` (2907³ < 24576·10⁶ < 2908³) et `temoin_29_07` ; `arrondi_29_1` confirme la borne finale.
- **Ce que Lean vérifie** : la version 2 a une section de ce nom, qui reprend sa liste : arithmétique du lemme 3, double comptage, tiroirs pondérés, partie positive (loi uniforme finie), étapes 6 à 8 sur ℚ avec max(1, √λ) remplacé par une variable, constantes et arrondis, corollaire 8 et tourniquet, chute de rang 2 × 2. Non formalisés : le lemme 1 en dimension k, les lemmes 2, 4, 5, le fait 6, le rang par blocs lui-même, toutes les probabilités, l’étape 5, le lemme C, le modèle et 𝓕(λ₀).
- **Remarques sans erreur** (double comptage valable sans « variables distinctes » ; étape 2 sans D_t ≥ 0 ; π > 0 implicite ; θ ≤ S̄ au cas 1) : notées ; elles ne demandent aucun changement d’énoncé. π > 0 et π ≤ ⅓ au cas 1 étaient dits dans la preuve (étapes 0 et 8).
- **Étapes 6 à 8 sur ℚ et non sur ℝ** : la démonstration travaille avec θ réel (θ = 1 − λ₀/3) ; les calculs Lean n’emploient que les opérations d’un corps ordonné et se transportent, mais ce transfert n’est pas écrit en Lean. Rien à changer dans la démonstration.

## Ce que je n’ai pas réglé

- Le plancher sur la famille du théorème 8.3 de la source (lemme de coupe pour F⋆) et le plancher pour le type DP : [ouverts].
- Nilli 1991 et Brito 2022 : cités, non relus.
- Les colonnes ρ^C et Σ ρ^min du schéma par horaires ne sont minorées que pour les trois M₀ essayées ; C18 ne porte que sur max_t ρ^min.
- Dans C16, le cas 2 du théorème 13 n’est atteint par aucune conception tirée.
