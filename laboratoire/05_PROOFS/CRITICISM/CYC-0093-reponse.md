# CYC-0093 · Réponse du rédacteur à la critique et à la formalisation

Rédacteur (agent Claude Opus), 8 décembre 2026. Pièces lues en entier : la [critique](CYC-0093-critique.md), dont la section « Tests adverses » décrit les tests de `laboratoire/07_EXPERIMENTS/CYC-0093/contradicteur/`, le [rapport du formaliseur](../../06_LEAN/CYC-0093/formalisation.md). Version corrigée : [CYC-0093-v2](../DRAFTS/CYC-0093-v2.md) ; la [version 1](../DRAFTS/CYC-0093.md) est figée. Expérience : `laboratoire/07_EXPERIMENTS/CYC-0093/experience_v2.py`, compte rendu [CYC-0093-experience-v2](../../07_EXPERIMENTS/RESULTS/CYC-0093-experience-v2.md). Le programme du contradicteur n’a été ni exécuté ni relu ; ses résultats sont repris de la critique.

## Questions et réponses

**Les objections changent-elles un résultat démontré ?** Non. Les huit sont acceptées, sept en entier et une (O5) avec un complément. Aucune ne fait tomber une preuve. Le seul changement de fond porte sur le statut : les théorèmes 17 et 28 dépendent d’une prépublication et deviennent conditionnels.

**Quel est désormais l’écart démontré au sens de l’énoncé ?** Un facteur d’ordre log log n entre le plancher (avec Arora 2008, publié) et le majorant. Le plancher sans source, en n·(log log n)²/log n, ne dépend d’aucun théorème de séparation. L’écart √(log log n) n’est obtenu que sous la condition que le théorème 3 de Chang 2024 soit vrai.

**Qu’apporte la formalisation à la version 2 ?** Deux précisions sur le lemme 1 (une condition redondante, un ordre strict quelconque suffit) et une section 7 « Ce que Lean vérifie », qui reprend son rapport.

## Tableau

| | Objection | Sort | Où dans la version 2 |
|---|---|---|---|
| O1 | Chang 2024 est une prépublication, non autorisée par R2 (b) | acceptée | changements 1 ; « Questions et réponses » ; § 0 (nouvelle marque) ; § 3.4 (théorème 17 conditionnel) ; réponse à la question 2 ; § 4.5 (théorème 28 conditionnel) ; § 4.6 « Comparaison » ; § 5 ; § 6 ; obligations L12, L21 ; hypothèses ; ouvert ; portée |
| O2 | Le lemme 13 n’est pas le lemme 3.1 de Mendel 2007 ; identifiant | acceptée | § 3.2, paragraphe « Attribution » après le lemme 13 ; hypothèses ; références (arXiv:cs/0511084, vérifié) |
| O3 | C13 confond log₂ n et log₂ log₂ n ; deux phrases fausses | acceptée | `experience_v2.py` (C13 réécrit) ; § 4.3, contrôle du théorème 26 ; portée |
| O4 | Proposition 30 hors du modèle pour n = 3, 4, 5 | acceptée | § 4.7, proposition 30 (r = max(2, ⌊n/3⌋), tout n ≥ 1) ; C11 |
| O5 | La conséquence de la proposition 18 ne vaut que pour s ≤ ½ | acceptée, avec un complément | § 3.5, proposition 18 (iii) et « Conséquences » ; § 6 ; ouvert, point 4 |
| O6 | Marge numérique mal écrite au théorème 28 | acceptée | § 4.5, hypothèse n ≥ 34/(…) et étape réécrite |
| O7 | La question 2 demande une forme en R/Q | acceptée | § 3.2, corollaire 14′ ; réponse à la question 2 |
| O8 | Phrase de portée ambiguë | acceptée | portée |
| F1 | Lemme 1 : dist(a_u, d_u) ≥ R est redondante | acceptée | § 1, paragraphe « Ce qui est redondant », point (a) |
| F2 | Lemme 1 : un ordre strict quelconque suffit | acceptée | § 1, même paragraphe, point (b) |
| F3 | Lemme 13 (ii) : seules l’inégalité triangulaire et la symétrie servent | acceptée (déjà conforme) | § 3.2, paragraphe « Attribution » ; contrôle C15 |
| F4 | Dire ce que Lean vérifie | acceptée | § 7, nouvelle section |
| R1 | Erreur trouvée par le rédacteur : « r = 2 est le seul r » (exemple limite) | corrigée | § 6, item « r = 2 » |

## Détail

### O1 · Statut de Chang 2024 — acceptée

L’objection est juste : R2 (b) dit « un théorème **publié** peut être cité », et la notice arXiv de 2410.21931 (relevée par le rédacteur sur l’API d’arXiv le 8 décembre 2026) ne donne aucune référence de revue. La version 1 le disait mais rangeait quand même les théorèmes 17 et 28 parmi les réponses.

Dans la version 2 :
- une nouvelle marque, **[conditionnel à Chang 2024, théorème 3, prépublication]**, porte sur les théorèmes 17 et 28 ; leur déduction est inchangée (le contradicteur la juge juste) ;
- § 3.4 et § 4.5 commencent par une phrase qui les sort de la réponse à R2 (b) et à la question 3 ; l’énoncé de la source est présenté comme une hypothèse, non comme une citation ;
- la réponse à la question 2 sépare : démontré sans source (corollaire 14′, théorème 14), démontré à partir d’un théorème publié (théorème 16), puis, hors de R2 (b), conditionnel (théorème 17) ;
- « Questions et réponses », § 4.6, § 5, « Ce qui reste ouvert » et « Portée » donnent l’écart démontré comme un facteur log log n (Arora 2008), et l’écart √(log log n) comme conditionnel ;
- le § 4.3 dit en gras que le plancher sans source ne dépend ni d’Arora 2008, ni de Chang 2024 ; seule l’existence d’une suite infinie de formules emprunte Brito 2022, publié (référence de revue vérifiée sur la notice arXiv).

Le théorème 27 repose sur Arora 2008, publié en revue mais dont la preuve n’est qu’esquissée dans l’article : la version 2 le dit à chaque endroit, comme la version 1.

### O2 · Attribution du lemme 13 — acceptée

La version 1 écrivait « le lemme est le lemme 3.1 de Mendel 2007, preuve comprise ». C’est inexact. D’après la relecture du contradicteur et de la seconde recherche, la source énonce, pour la même partition (rayon uniforme dans [Δ/4, Δ/2], permutation uniforme), la borne (|B(x, Δ/8)|/|B(x, Δ)|)^{16t/Δ} pour 0 < t ≤ Δ/8, avec une preuve par l’inégalité arithmético-géométrique. Le lemme 13 a une autre plage (ρ ≤ Δ/4), un autre exposant (8ρ/Δ) et un autre rapport (g(Δ/4 − ρ)/g(Δ/2 + ρ)) ; il est démontré dans le texte, par Jensen, sans appui sur la source. La version 2 le dit et attribue la partition à Calinescu, Karloff et Rabani. L’identifiant **arXiv:cs/0511084** a été vérifié par le rédacteur (titre, auteurs, référence J. Eur. Math. Soc. 9(2), 253–275, 2007, sur la notice arXiv). Les autres identifiants écrits dans la version 2 (math/0508154, 2410.21931, 1804.07808) ont été vérifiés de la même façon.

### O3 · Contrôle C13 — acceptée

La version 1 posait `ell = 2.0 ** e` et affichait e sous l’étiquette « log₂ n » : la grille était en λ = log₂ log₂ n. `experience_v2.py` parcourt log₂ n ∈ {12, 16, 64, 2^10, 2^16, 2^32, 2^64}, affiche ℓ et λ, et calcule le plus petit log₂ n à partir duquel l’hypothèse du théorème 26 tient : 12 pour θ ≈ 0,0539 (fausse à 11, comme le dit T5), 8 pour θ = 1 − √2/3. Les deux phrases sont corrigées : « l’hypothèse tient pour log₂ n ≥ 12 (θ ≈ 0,0539) » ; « ε_T ≈ 1,3·10⁻³ à log₂ n = 16, ≈ 6·10⁻⁶ à log₂ log₂ n = 16 ». La valeur 1,254·10⁻³ du contrôle concorde avec celle du contradicteur. Le rapport plancher implicite / plancher explicite passe de « 4,8 à 7,7 » à « 4,8 à 19 » sur la nouvelle grille, plus étendue vers les petites tailles.

### O4 · Proposition 30 — acceptée

r = max(2, ⌊n/3⌋), énoncé pour tout n ≥ 1. Pour n ≤ 5, r = 2 et la contrainte d’équilibre (au plus n variables par lettre) est vide ; pour n ≥ 6, la preuve de la version 1 s’applique. La borne devient E ≤ log₂(2(3n + 1)r) + 8, car 2n/r ≤ 8 (égalité à n = 8). C11 couvre n = 1 à 12.

### O5 · Proposition 18 — acceptée, avec un complément

La preuve de (iii) donne |Far_s| ≥ N²/2 pour tout s ≤ ½ (symétrie de Bin(k, ½)), pas seulement pour s = ¼ : la version 2 l’énonce ainsi, ce qui donne le plafond c_X/|Far_s| ≤ 2·N^{−t²/(4 ln 2)} pour tout s ≤ ½. La conséquence « l’échelle 1/√log N est la bonne » est restreinte à s ≤ ½. Pour s > ½, le chiffre du test T7 est repris et le point est ajouté à « Ce qui reste ouvert » (point 4), avec l’ingrédient manquant.

### O6 · Marge du théorème 28 — acceptée

L’hypothèse passe de n ≥ 33/(βθ√(ln Λ/Λ)) à n ≥ 34/(…), et l’étape est écrite : 1/n ≤ βθ√(ln Λ/Λ)/34, et 1/34 ≈ 0,0294 < 3/(4√2) − ½ ≈ 0,0303. Marge ≈ 9·10⁻⁴ au lieu de 3·10⁻⁵. Le contradicteur avait vérifié que la version 1 restait juste ; seule l’écriture était fausse.

### O7 · Forme en t = R/Q — acceptée

Corollaire 14′ : pour t ≤ s/4, c_X(R) ≥ ½·N^{−8t/s}·|Far_s(X)|, et une fraction constante 1/(2e) jusqu’à t = s/(8 ln N). Preuve en deux lignes : R ≤ sQ/4 ≤ m_s/4 et (R − 1)/m_s ≤ t/s. C’est la forme exacte de la question 2.

### O8 · Portée — acceptée

La phrase devient : « dans le modèle déclaré, aucun choix d’horaires ne donne un exposant E\*_libre = O(n^{1−δ}), pour aucun δ > 0, sur 𝓕(λ₀) ; cela ne dit rien des algorithmes de comptage hors de ce modèle ».

### Remarques du formaliseur

- **F1 (redondance).** Acceptée. Si dist(a_u, d_u) ≤ R − 1, alors a_u est dans B(d_u, R − 1) ∩ A(X), et la condition d’ordre donnerait ψ(a_u) < ψ(a_u). La version 2 garde la condition dans la définition, parce qu’elle dit pourquoi M[u, u] = 0, et précise qu’elle n’est pas une hypothèse indépendante (elle découle de la condition d’ordre et de la symétrie de dist).
- **F2 (ordre strict).** Acceptée. Seules la transitivité et l’irréflexivité servent ; c’est dit au lemme 1.
- **F3 (lemme 13 (ii)).** Acceptée ; le texte était conforme. La version 2 ajoute que la preuve n’emploie pas l’intégralité des distances, et le contrôle C15 le vérifie sur 14 métriques rationnelles non entières (1 185 cas, aucune violation), comme T1. Le formaliseur note que `protection` est écrit avec des distances entières : cela suffit pour le théorème 14 ; pour des distances réelles, le texte et C15 couvrent le cas, pas Lean. C’est dit au § 7.
- **F4 (ce que Lean vérifie).** Acceptée : § 7, qui renvoie à `SansCycle.lean` et reprend la liste du rapport (formalisé : cœur du lemme 1, corollaire 2, indépendance des colonnes sur tout anneau commutatif, restriction admissible, partie déterministe du lemme 13 et son enchaînement au théorème 14 ; non formalisé : le rang lui-même, toute la partie probabiliste, les lemmes de queue, les théorèmes cités, la question 3). Le rédacteur n’a pas recompilé le fichier.

### R1 · Erreur trouvée par le rédacteur en corrigeant

Dans les exemples limites, la version 1 disait que r = 2 est « le seul r » pour lequel le tirage équilibré n’améliore pas partout le tirage indépendant. Seuls 2 ≤ r ≤ 8 et m ≤ 30 ont été calculés, et la domination pour r ≥ 3 reste une conjecture. La version 2 restreint la phrase à ce qui a été calculé. Aucune preuve n’en dépendait.

## Ce qui n’a pas pu être réglé

- La preuve de Chang 2024 n’a été lue par personne, et la version longue de Lee 2005 n’a pas été ouverte : les constantes C, p, α, κ₀ restent non chiffrées, donc les seuils des théorèmes 27 et 28 aussi.
- La proposition 32 n’a pas de contrôle numérique ; le contradicteur n’en a vérifié que les constantes.
- L’optimalité de l’échelle pour s > ½ reste ouverte (O5).

## Références

Arora 2008, Chang 2024, Mendel 2007, Brito 2022, Lee 2005, Calinescu 2005 : voir les références de la [version 2](../DRAFTS/CYC-0093-v2.md).
