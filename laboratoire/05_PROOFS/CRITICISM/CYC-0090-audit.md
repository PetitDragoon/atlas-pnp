# CYC-0090 · Audit (phase 8) : deux clauses ternaires demandent quatre termes élémentaires

Auditeur (agent Claude Opus, contexte neuf), 8 décembre 2026. Je n'ai écrit aucune pièce du cycle : ni exploration, ni démonstration, ni expérience, ni critique, ni formalisation. J'ai lu en entier les pièces suivantes : `QUALITY_GATES.md`, l'énoncé figé, la démonstration déposée (v1), la critique, la réponse du rédacteur, la version corrigée (v2), le rapport d'expérience, la formalisation et `Clauses.lean`, la confrontation et les notes de la direction (pour le plafond). J'ai comparé v1 et v2 ligne à ligne par `diff`. J'ai seulement consulté les sorties des programmes des autres intervenants, sans en exécuter ni en importer aucun. Mon code est neuf, en Python 3.14.8, avec la bibliothèque standard seule : [`audit_controles.py`](../../07_EXPERIMENTS/CYC-0090/audit/audit_controles.py), sortie [`sortie_audit.txt`](../../07_EXPERIMENTS/CYC-0090/audit/sortie_audit.txt). J'ai recompilé `Clauses.lean` avec le noyau fixé, sur une copie placée hors du dépôt. Je n'ai fait aucune opération git, aucun téléchargement et aucune recherche sur le web.

## Questions et réponses

**Les résultats du cycle tiennent-ils ?** Oui. J'ai relu à la main chaque preuve de la chaîne et je n'ai trouvé aucune erreur qui change un énoncé. La seule lacune de la v1 est O1. La v2 la répare en une phrase, et j'ai relu cette réparation ligne à ligne : elle est juste et ne s'appuie que sur la proposition 3.1. J'ai rejoué moi-même, avec mon propre code et en arithmétique exacte, le certificat de la seconde preuve, celui de la proposition 5.2, le certificat de la proposition E1 et les identités des paires à variables partagées : tout concorde.

**Quel niveau ?** Niveau 3 pour R(2, 2) = 3, pour R(C_j ⊗ C_k) = R_ℝ = 4, pour 4 ≤ R(2, 3) ≤ 5 et pour 5 ≤ R(3, 3) ≤ 8. Le texte validé est la v1 complétée par les corrections de la v2, c'est-à-dire le texte de la v2 (SHA-256 `95bc0fdf…`). Le niveau 4 est exclu : aucune cible Lean n'a été figée, et Lean ne connaît ni les termes ni le rang.

**Quelle décision recommander ?** Poursuivre, au niveau 3, en consignant la v2 comme correction mineure, sans cycle de révision. Aucun résultat ne dépend de la seule lacune O1 : la seconde preuve de la v1 (contraction et certificat) établit déjà le point 2 sans elle. C'est un résultat local, sur une méthode de comptage. Il n'a aucune portée directe sur P contre NP.

## Ce que le carnet savait déjà

Requêtes du 8 décembre 2026, depuis la racine :
- par les mots, `python3 -B memoire.py mots "classification écritures trois termes clause"` : aucune fiche ne contient tous les mots, et les plus proches sont sans rapport (familles OpenAI 025, 244, 379 ; fiche 23 ; cadrage T1) ;
- par le sens, `mots_sens.py --index ~/.cache/second-cerveau/pnp "deux clauses ternaires disjointes demandent-elles quatre termes stabilisateurs ?" -k 10` : en tête, la [fiche de cadrage](../../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md), section « La porte : tenseur de clause et rang de stabilisateur » ; ensuite des fiches sans rapport direct (supports SAT, 2-CNF minimale, contraction, règles ternaires, tore).

La section lue établit trois choses. L'identité de paire est publiée (Laakkonen 2022b ; Koch 2023). « Sans phase, quatre termes sont nécessaires » est un sondage. La largeur trois était ouverte. Le carnet ne contient encore aucune fiche sur les résultats de ce cycle. Il ne contient ni minoration, ni classification des écritures à trois termes. Le registre de littérature du cycle (bibliothécaire et seconde recherche) attribue le principe de rigidité par restriction à Chen 2018, pour le rang tensoriel, et la méthode du contrôle fini à Lovitz 2022. Je ne m'appuie sur aucune de ces sources, et je ne valide aucune affirmation de nouveauté (section 5).

## Pièces examinées

Les empreintes ont été recalculées le 8 décembre 2026. Celles de la spec, de la v1, de l'expérience, de la critique et de la formalisation coïncident avec les dépôts du journal (`labo.py journal CYC-0090`, événements 2864, 2915, 2944, 2949 et 2948).

| Pièce | SHA-256 |
|---|---|
| `01_PROBLEM/cycle-0090/spec.md` | `e889833d5934c3aa67c18f8a19184e7f425e4840b7835211b75537968d917967` |
| `05_PROOFS/DRAFTS/CYC-0090.md` (v1, déposée) | `5818081ff3572bb49ed280649f891c5997131ecbef3f12f5e31c4f507c9996ac` |
| `05_PROOFS/DRAFTS/CYC-0090-v2.md` (**texte validé**, non déposé) | `95bc0fdfe338eff706e9ac53e04d071ff8ac7a9bd74eeaee03421974c3956b68` |
| `05_PROOFS/CRITICISM/CYC-0090-critique.md` | `4285bdb8deb29ef81227a2059c7710bd3dd2c446ab8fa5897a79731e2ad29dc2` |
| `05_PROOFS/CRITICISM/CYC-0090-reponse.md` (non déposée) | `bda999063f00b8493759ec07a6dd7e5e8c279081ed9d56fe675d00cb53bd3959` |
| `07_EXPERIMENTS/RESULTS/CYC-0090-experience.md` | `3c1e3519abcb0e9842d2dfbe1fe06a020ad80f12220897c48ac53495ab11cfd1` |
| `06_LEAN/CYC-0090/formalisation.md` | `07f63bf6d5c49b811051cd84a6617564b3f113f8d64e7309b8c8db55fc0578c5` |
| `06_LEAN/CYC-0090/Clauses.lean` | `9c887d486d5749e687d2503f75ea782daee39b5683a182f3c78fa2911e940dbe` |
| `07_EXPERIMENTS/CYC-0090/audit/audit_controles.py` (auditeur) | `22e613423ff1fcefec64aede4ee570688560bbdcacc59ceb7b4fc6e3f08232cd` |
| `07_EXPERIMENTS/CYC-0090/audit/sortie_audit.txt` (auditeur) | `781cda92e11e46641821e13532044d9d0ff5030341dec8daa16106301fd6f180` |

**Différences entre v1 et v2** (`diff` complet relu). Elles se limitent aux huit changements que la v2 annonce en tête : la phrase O1 du théorème 3.3 et son renvoi dans la proposition 5.1, le corollaire 1.5 étendu à la multiplication par un terme, (M3) et les références (O6), les contre-épreuves des sections 3.2 et 4, la section 6.1 et le point 4 du tableau 7 (O4), la ligne « Blocs disjoints » de la section 9 (O3), la section 11 et la nouvelle section 11.1 (O2). Aucun énoncé des sections 2 à 7 ne change.

## 1. Hypothèses et correspondance avec l'énoncé figé

**Définitions.** La démonstration reprend mot pour mot la définition de l'énoncé. Un terme est 1_A · i^ℓ · (−1)^q, avec A un sous-espace affine non vide, ℓ une forme linéaire lue comme entier et q de degré au plus 2. Les termes réels sont ceux où ℓ = 0. R admet des coefficients complexes, et R_ℝ demande des termes et des coefficients réels. C_k = 1 − δ₀, et C_k^{⊗m} est le produit sur des blocs disjoints. La démonstration n'ajoute aucune hypothèse. Elle traite les littéraux de signe quelconque par translation (lemme 1.2 (a)), comme l'énoncé l'admet.

**Quantificateurs.** Les quatre points de la section 7 répondent aux questions de l'énoncé :
- question 1 : R(3, 2) = 4, au corollaire 3.4, renforcé en R(C_j ⊗ C_k) = 4 pour j, k ≥ 2 et max(j, k) ≥ 3 ;
- question 2 : R(2, 3) ∈ {4, 5}, sans valeur exacte, ce qui est une réponse partielle ;
- question 3 : R_ℝ(3, 2) = 4 et 4 ≤ R_ℝ(2, 3) ≤ 5, par R ≤ R_ℝ et des majorations réelles ;
- question 4 : aucun m n'est connu avec R(3, m) < 2^m, et aucune constante c < 2 n'est démontrée. Pour m = 3, la preuve de R(3, 2) = 4 ne donne que R(3, 3) ≥ 4 (v2, section 6.1). La borne 5 vient d'un autre calcul.

La question 4 n'avait pas de réponse explicite en v1 (objection O4). Elle en a une en v2.

**Les objets calculés sont-ils ceux de l'énoncé ?** Oui. Je l'ai contrôlé de quatre façons.
- *Énumération.* Les comptes 6, 60, 1 080 et 36 720 (n = 1 à 4) sont obtenus par plusieurs programmes. L'énumération littérale du rédacteur et celle de l'expérimentateur suivent la définition. Celle du contradicteur passe par un paramétrage, et ses ensembles sont égaux à ceux du rédacteur (`critique/sortie_c1.txt`). Les explorateurs A, B et C ont chacun leur propre module (confrontation, « Prémisses communes »). Ma propre énumération, littérale (A : parties non vides stables par x + y + z ; ℓ : 2ⁿ formes ; q : 2^{1+n+n(n−1)/2} polynômes ; valeur i^{ℓ+2q}), donne 3, 11 et 51 sous-espaces affines et 6, 60 et 1 080 termes, dont 4, 24 et 240 à valeurs réelles, pour n = 1, 2 et 3 (`audit/sortie_audit.txt`, partie 1). Les comptes réels coïncident avec ceux de l'expérimentateur (`experience/sorties/e1.txt`).
- *Scalaires.* Tous les programmes énumèrent les termes à un scalaire près, normalisés en un point du support. C'est sans perte, puisque les coefficients complexes absorbent les scalaires.
- *Phases i^ℓ.* Elles sont énumérées partout. Les certificats valent donc pour le rang complexe, et pour le rang réel par R ≤ R_ℝ.
- *Exactitude.* Les décisions modulo P = 10⁹ + 9 (rédacteur) ou P₂ = 998 244 353 (contradicteur) sont exactes sous les bornes de Hadamard du lemme 1.7, que j'ai recalculées : 36 864, 38 400, 64 000, 2 560 000 et 24 064, toutes inférieures à P₂. L'expérimentateur et moi travaillons en entiers de Gauss exacts, sans premier. Une remarque mineure : `redaction/cas_e1.py` imprime la borne en flottants (`47.00000000000001`). La borne est contrôlée avec une large marge, et aucune décision n'en dépend.

## 2. Objections du contradicteur, réponses et expériences

| Objection | Levée par la réponse ? | Ce que disent les expériences |
|---|---|---|
| O1 · non-proportionnalité des restrictions | **Oui**, réparation juste (relue ci-dessous) | Sans objet : c'est une étape de raisonnement. La classification qu'elle permet d'appliquer est confirmée par quatre programmes (section 3.4). |
| O2 · portée de la section 11 | **Oui** : phrase restreinte, hypothèse du compte nommée, section 11.1 ajoutée | Identités et minorations refaites par le rédacteur (`redaction/sortie_cas_partages.txt`), par le contradicteur (`critique/sortie_c3_A.txt`, `sortie_c3_CD.txt`) et par moi (`audit/sortie_audit.txt`, parties 4 et 6) : concordance. |
| O3 · « aucune de ces trois réductions » | **Oui** (section 9 corrigée) | E1 confirme que la restriction à {c = 0} suffit pour une variable partagée. |
| O4 · question 4 pour m = 3 | **Oui** (section 6.1) | R(3, 3) ≥ 5 : (1, 2) ⊗ (1, 2) ⊗ (3, 4) est confirmé sans symétrie par l'expérimentateur (`experience/sorties/recherche-E7.txt`, niveau 4 : 0 écriture). |
| O5 · témoins plantés lâches | **Oui** pour le constat ; nouveaux témoins stricts (`redaction/sortie_temoins_stricts.txt` : 6/6 dans chacune des trois parties) | Mes témoins stricts : 6 triplets plantés sur 6, chacun retrouvé lui-même (`audit/sortie_audit.txt`, partie 5). Ceux de l'expérimentateur sont plantés à 3 et à 4 termes (`experience/sorties/controle-plante-*.txt`). |
| O6 · attribution de l'écriture à cinq termes | **Oui** : l'attribution est dite « d'après la fiche de cadrage, non relue » | Sans objet. L'identité à cinq termes est vérifiée par Lean (`cinq_termes`) et par l'expérimentateur (E8). |

### O1 relue ligne à ligne (v2, théorème 3.3, étape 1)

1. « Par la proposition 3.1, aucune n'est nulle (sinon F aurait au plus deux termes). » Juste. Si une restriction était nulle, F serait somme de deux multiples de termes, ce que 3.1 exclut.
2. « Si deux d'entre elles étaient multiples d'un même terme, on les fusionnerait en un seul terme (leurs coefficients s'ajoutent), et F aurait une écriture à au plus deux termes. » Juste. La somme de deux multiples d'un même terme g est un multiple de g, éventuellement nul. F serait alors combinaison d'au plus deux termes, ce que 3.1 exclut (ni multiple d'un terme, ni somme de deux).
3. « Les trois restrictions sont donc linéairement indépendantes (sinon F serait dans le plan engendré par deux d'entre elles). » Juste. Trois vecteurs non nuls deux à deux non proportionnels et liés engendrent un plan, que deux quelconques d'entre eux engendrent aussi. F serait alors combinaison de deux termes.
4. « Ses coefficients sont uniques, et j ↦ T_j ∘ (id × φ_W) est une bijection de {1, 2, 3} sur les trois éléments de l'écriture. » Juste. Les trois fonctions sont distinctes. L'ensemble {T_j ∘ (id × φ_W)} a donc trois éléments, et la proposition 3.2 s'applique telle qu'elle est énoncée : à des ensembles de trois termes deux à deux non proportionnels, coefficients compris.

La réparation suffit aux étapes 2 et 3, qui en ont besoin : le multiensemble des trois valeurs en (0, 0), puis un indice j₁ unique de valeur −½ en (x₀, 0). La proposition 5.1 renvoie à cette phrase, et la proposition E1 aussi. La réparation n'emploie que la proposition 3.1, démontrée à la main. **Je la tiens pour complète.**

Remarque sur Lean. L'hypothèse `ChaqueCopie` de `Clauses.lean` fait varier l'ordre par la permutation `perm p`. Elle **suppose** donc la bijection que O1 démontre. La formalisation, qui porte sur la v1, ne comble pas la lacune et ne l'avait pas relevée ; elle n'en est pas fausse pour autant.

### O2 : portée corrigée, et identités vérifiées par mon propre calcul

Mon programme reconstruit chaque fonction de paire à partir de sa définition (produit de clauses, avec ¬c lu comme 1 − c). Il compare chaque identité sur toutes les valeurs, puis teste que chaque terme est l'indicatrice d'un sous-espace affine, c'est-à-dire une partie non vide stable par x + y + z (`audit/sortie_audit.txt`, partie 6). Résultats :

| Paire | Identité | Points | Tailles des supports | Verdict |
|---|---|---|---|---|
| S1op : (a ∨ b ∨ c)(¬c ∨ d ∨ e) | 1 − 1[a = b = c = 0] − 1[c = 1, d = e = 0] | 32 | 32, 4, 4 | juste, termes affines |
| S2 : (a ∨ b ∨ c)(c ∨ d) | 1 − 1[c = d = 0] − 1[a = b = c = 0, d = 1] | 16 | 16, 4, 1 | juste, termes affines |
| S2op : (a ∨ b ∨ c)(¬c ∨ d) | 1 − 1[a = b = c = 0] − 1[c = 1, d = 0] | 16 | 16, 2, 4 | juste, termes affines |
| S3 : (a ∨ b ∨ c)(b ∨ c ∨ d) | 1 − 1[b = c = 0] + 1[a = 1, b = c = 0, d = 1] | 16 | 16, 4, 1 | juste, termes affines |
| S1 (E1), inclusion-exclusion | 1 − 1[a = b = c = 0] − 1[c = d = e = 0] + 1[a = … = e = 0] | 32 | 32, 4, 4, 1 | juste, termes affines |

J'ai aussi refait les minorations R ≥ 3 des quatre premières paires. Les contractions sont calculées par mon code à partir des fonctions, puis je cherche une écriture à au plus deux termes parmi les 1 080 termes (partie 4). Je trouve les valeurs annoncées : (0, 1, 1, 1, 2, 2, 2, 2) pour S2, (0, 1, 2, 2, 2, 2, 2, 2) pour S3, et (0, 1 + i, 1 + i, 1 + i, i, i, i, i) pour S1op et pour S2op. Aucune n'a d'écriture à au plus deux termes, donc R = 3 pour ces quatre paires. Pour S1, la contraction de E1 vaut (i, 2i, 2 + 2i, 2 + 2i, 1 + i, 2 + 2i, 2 + 2i, 2 + 2i) et n'a aucune écriture à au plus trois termes (partie 3). Donc R(S1) = 4.

**Lecture de la portée corrigée.** La phrase « dans une paire sans variable commune, il suffit d'une clause de largeur ≥ 3 pour perdre le gain » est exacte. L'hypothèse du compte R(k, m)^{t/m}, des groupes de m clauses deux à deux sans variable commune, est nommée et attribuée à l'énoncé. Pour S1op et S2op, le rang 3 n'est pas un gain : l'inclusion-exclusion de la paire n'a que trois termes non nuls, puisque δ₁δ₂ = 0. Le texte le dit. Pour S2 et S3, le gain d'un terme sur l'inclusion-exclusion (4 termes non nuls) est réel. La v2 le restreint justement aux formules dont les clauses se répartissent en telles paires. Je n'ai rien trouvé de trop large dans la section 11 de la v2.

## 3. Vérification des preuves (texte de la v2)

### 3.1 Proposition 3.1 : R(2, 2) ≥ 3 à la main

J'ai relu chaque cas sans trouver de faute.
- *(F1)* Le compte 4 si c = 1, et 4 + 2 − 1 = 5 si c = 0 avec (α, β) ≠ 0, est juste.
- *(F2)* Juste. Un plan affine contenu dans Z qui contiendrait (x, 0) et (0, y), x, y ≠ 0, contiendrait aussi (x, 0) + (0, y) + p ∉ Z pour chacun des trois types de troisième point p.
- *Contraintes (i) et (ii)* : justes.
- *Cas 1* : justes. A₂ est plein, parce qu'il contient 0 et une base. Le quotient ψ est un multiple de terme (lemme 1.3). On a ℓ = 0, parce que φ = 1 sur Z, qui contient une base. La décomposition q′ = Q₁(x) + Q₂(y) + xᵀBy suppose la constante rangée dans Q₁, avec Q₂(0) = 0. Cette convention est implicite, mais elle est sans conséquence, puisque q′(0) = 0. Enfin, une forme linéaire non nulle sur 𝔽₂² a un noyau non trivial.
- *Cas 2* : |N| = 8 − |A₂ ∩ H′| ≤ 5. Les sous-cas |A₂| ≤ 2, = 4 et = 8 couvrent toutes les tailles possibles hors de l'espace entier. Dans le sous-cas A₂ = H′, Z serait vide. Dans le sous-cas non parallèle, l'argument de la somme de trois points donne (0, 0) ∈ A₁ ∩ A₂, alors que (0, 0) ∈ N.

Lean vérifie (F1), la forme bilinéaire et l'énoncé exhaustif `cas1_exhaustif` (section 4).

### 3.2 Lemme 1.6 (phase cubique) et lemmes 1.1 à 1.3

Le lemme 1.6 est juste. Le support est plein. La valeur en 0 donne c/κ réel. La réalité de i^ℓ en chaque point donne ℓ = 0. Il reste δ = q + constante, ce que l'unicité de la forme réduite et le monôme x₁⋯x_k de degré k ≥ 3 interdisent. Contrôle de l'auditeur, version complexe pour k = 3 : (−1)^{δ₀} n'est proportionnelle à aucun des 1 080 termes de 𝔽₂³ (`audit/sortie_audit.txt`, partie 2). Les lemmes 1.1 à 1.3 sont justes : la règle i^{a⊕b} = i^a i^b (−1)^{ab}, la composition affine, le produit et le conjugué i^{−ℓ} = i^ℓ (−1)^ℓ.

### 3.3 Lemme 1.4 (somme sur une variable) et corollaire 1.5 (contraction)

J'ai suivi les trois cas.
- *(i)* Un seul hyperplan rencontré : la somme est une évaluation.
- *(ii)* Projection injective : τ est affine, et x ↦ (x, τ(x)) donne la bonne fonction, y compris hors de A′, où les deux membres sont nuls.
- *(iii)* Direction contenant e : g(x, 1) = g(x, 0) i^λ (−1)^{b(x)}, avec b affine, parce que q(x, 1) − q(x, 0) est de degré ≤ 1. Pour λ = 0, 1 + (−1)^b = 2 · 1_{b=0}. Pour λ = 1, 1 + i(−1)^b = (1 + i)(−i)^b ; je le vérifie pour b = 0 et b = 1. Enfin, (−i)^b = i^b (−1)^b se développe par le lemme 1.1 en un terme de support plein.

Le corollaire 1.5 en découle par linéarité. Son extension en v2, la multiplication par un terme, découle du lemme 1.3. Elle ne sert qu'à la section 11.1 et à E1. Le lemme est en outre contrôlé par le rédacteur sur 881 280 cas pour n ≤ 3 (`redaction/sortie_controles_3bits.txt`), et par B sur 900 720 cas (confrontation). **Aucune étape ne m'a échappé.**

### 3.4 Argument des rôles (théorème 3.3, v2), corollaire 3.4 et proposition 5.1

- *Étape 1* : juste avec O1 (section 2). L'invariance des six termes par id × N, N ∈ GL(2, 2), est juste, puisque δ, 1 et v ne dépendent que de « u = 0 ».
- *Étapes 2 et 3* : justes. Mon calcul indépendant du tableau de la section 3.3 donne les 18 valeurs et les six tranches annoncées (`audit/sortie_audit.txt`, partie 7). Dans 𝒦₁, les valeurs en (0, 0) sont −1, ½, ½ ; dans 𝒦₂, 1, −½, −½. En (x₀, 0), un seul −½ par type. Les tranches valent −½ v(y) pour ½ v ⊗ v, et ½ v(y) pour ½ · 1 ⊗ v.
- *Étape 4* : juste. Tout y ∈ 𝔽₂ᵏ, y compris 0, est dans un plan linéaire. Le signe ne dépend que du type, qui est commun à toutes les copies. La tranche est la composée de T_{j₁} avec y ↦ (0, y), donc un multiple de terme (lemme 1.2), ce que le lemme 1.6 interdit pour k ≥ 3.
- *Corollaire 3.4* : juste. On échange les blocs, puis on restreint C_j à un plan linéaire, ce qui donne C₂. (M2) fournit la majoration réelle.
- *Proposition 5.1* : juste. En un point intérieur d'une copie, un seul terme s'annule (valeurs 0, ½, ½ dans les deux types ; partie 7). Le point (x, y, z), tous non nuls, est intérieur aux trois copies qui le contiennent, et les neuf copies sont reliées entre elles. Le support de T_{j*} contient (0, 0, z₀) pour les trois z₀ non nuls, donc leur somme (0, 0, 0). Il contient aussi (x₀, 0, 0) (copie {x₀} × Y × Z) et (0, y₀, 0) (copie X × {y₀} × Z). C'est donc 𝔽₂⁶ entier, alors que T_{j*} s'annule aux points intérieurs. Contradiction.
- *Proposition E1 (contradicteur, reprise en v2, section 11.1)* : juste. Le terme de rôle ±δ ⊗ δ a un support A₁ avec A₁ ∩ {c = 0} = {0}, donc de dimension ≤ 1. Les deux autres termes ont un module constant ½ sur leur support, d'où T₂ = T₃ = ½ en au moins 15 points de {c = 1}. Le terme à facteur v a alors un support plein. Le lemme 1.4 (iii) donne λ = 0, puis une fonction s + r de degré ≤ 2, qui contient le monôme ab, devrait s'annuler en 15 points sur 16. C'est impossible : elle serait nulle, ou l'indicatrice d'un point, de degré 4.

### 3.5 Maillons certifiés par calcul : nombre d'implémentations indépendantes

| Maillon | Implémentations concordantes | Pièces |
|---|---|---|
| Énumération des termes, n ≤ 3 | 7 : A, B, C, rédacteur, contradicteur, expérimentateur, **auditeur** | confrontation ; `redaction/sortie_termes.txt` ; `critique/sortie_c1.txt` ; `experience/sorties/e1.txt` ; `audit/sortie_audit.txt` |
| Énumération, n = 4 (36 720) | 6 (tous sauf l'auditeur) | idem |
| Proposition 3.2 : exactement 𝒦₁, 𝒦₂ | 4 : C (orbites, confirmation en flottants), rédacteur (exact modulo P, sans symétrie), contradicteur (orbites, P₂, exact), expérimentateur (exact, sans symétrie ni premier) | `explorateur-c/sortie_classe_2_2.txt` ; `redaction/sortie_classification_c2c2.txt` ; `critique/sortie_c2.txt` ; `experience/sorties/recherche-C2xC2.txt` |
| Théorème 4.1 : R(C₂ ⊗ (3, 4)) ≥ 4 | 5 : A, rédacteur, contradicteur, expérimentateur (E4), **auditeur** | `explorateur-a/sortie_certificat_r32.txt` ; `redaction/sortie_controles_3bits.txt` ; `critique/sortie_c1.txt` ; `experience/sorties/recherche-Psi.txt` ; `audit/sortie_audit.txt` |
| R(3, 2) ≥ 4 par la contraction de B, (1 − δ) ⊗ (2 − δ) | 2 : B, expérimentateur (E5) | `explorateur-b/rang4_ab_1_2_sans_symetrie.out` ; `experience/sorties/recherche-E5.txt` |
| Proposition 5.2 : R(φ^{⊗3}) ≥ 4 | 4 : A, rédacteur, contradicteur, **auditeur** ; variante (1, 2) ⊗ (1, 2) ⊗ C₂ : B et expérimentateur (E6) | `explorateur-a/sortie_contractions_c2_3bits.txt` ; `critique/sortie_c1.txt` ; `experience/sorties/recherche-E6.txt` ; `audit/sortie_audit.txt` |
| Proposition 6.1 : R(Ψ₃) ≥ 5 | 3 : A, rédacteur, expérimentateur (E7). La démonstration n'en compte que deux, parce que le rédacteur n'avait pas lu l'expérience. | `explorateur-a/sortie_produits_c3_complexe.txt` ; `redaction/sortie_r33_rang4.txt` ; `experience/sorties/recherche-E7.txt` |
| E1 : contraction de rang ≥ 4 | 3 : contradicteur, rédacteur, **auditeur** | `critique/sortie_c3_CD.txt`, `sortie_c5.txt` ; `redaction/sortie_cas_e1.txt` ; `audit/sortie_audit.txt` |
| S1op, S2, S2op, S3 : R ≥ 3 | 3 : contradicteur, rédacteur, **auditeur** | `critique/sortie_c3_CD.txt` ; `redaction/sortie_cas_partages.txt` ; `audit/sortie_audit.txt` |

Ce que ces concordances ne couvrent pas : la méthode des collisions (lemme 1.8, ou ses variantes chez l'expérimentateur et chez moi) est commune à tous les codes. Je l'ai relue à la main : (a), (b) et (c), avec l'hypothèse « pas d'écriture plus courte » établie dans le même parcours. Elle est juste.

### 3.6 Contrôle rejoué par l'auditeur

Programme : `audit/audit_controles.py`, sortie `audit/sortie_audit.txt`, 66,4 s sur un seul processus. Mes choix sont indépendants de ceux des autres intervenants.
- *Entiers de Gauss.* Couples d'entiers Python, sans premier, sans flottant et sans symétrie.
- *Méthode.* Pour chaque premier terme g₁, je prends deux colonnes pivots P, Q avec D = det[[f_P, f_Q], [g₁_P, g₁_Q]] ≠ 0. J'envoie chaque terme d'indice supérieur sur Q(g) = g_P U − g_Q V + D g, application linéaire de noyau span(f, g₁). Les droites des images sont regroupées par une forme canonique exacte : multiplication par le conjugué de la première coordonnée non nulle, puis division par le pgcd des parties.
- *Rejet ou retenue.* Pour chaque paire de même droite, h = Q(t)_k · t′ − Q(t′)_k · t ∈ span(f, g₁). Le coefficient α de f dans h se lit par Cramer sur (P, Q). Si α = 0, la paire est une relation entre trois termes et elle est écartée. Si α ≠ 0, c'est une écriture.
- *Complétude.* Dans toute écriture à trois termes de plus petit indice g₁, les deux autres termes ont des images non nulles et proportionnelles. Une image nulle donnerait exactement une écriture à deux termes.

Résultats (parties 3 et 5) :
- **Ψ = C₂ ⊗ (3, 4) = (0, 3, 3, 3, 0, 4, 4, 4)**, recalculée à partir de C₂ ⊗ C₃, et aussi à partir de C₃ ⊗ C₃ avec x₃ = 0 (les deux coïncident) : aucune écriture à 1, 2 ou 3 termes parmi les 1 080. Il y a 65 520 paires candidates, toutes des relations entre trois termes. C'est le compte de l'expérimentateur (`recherche-Psi.txt`), qui ne dépend pas de la cible.
- φ^{⊗3} = (1, 2, 2, 4, 2, 4, 4, 8) et la contraction de E1 : aucune écriture à au plus trois termes.
- Témoins positifs : C₂ ⊗ (1, 2) et C₂ ⊗ (3, −1) ont chacun deux écritures à trois termes, revérifiées par élimination exacte sur ℚ(i). Six triplets plantés, à coefficients entiers de Gauss non nuls dans [−3, 3] + i[−3, 3] (graine 20261208), sont tous retrouvés eux-mêmes : 6 sur 6.

Je n'ai pas rejoué la classification sur quatre bits, ni la recherche à quatre termes de la proposition 6.1.

## 4. Formalisation

**Recompilation.** J'ai compilé une copie de `Clauses.lean` (SHA-256 identique) dans un dossier temporaire, par la commande de la recette : `lean -DwarningAsError=true Clauses.lean`, avec le noyau 4.24.0 (binaire SHA-256 `9544be23…cbb437`, celui que déclare la formalisation). Le code de sortie est 0, en 14,3 s. La sortie comprend 33 lignes de `#print axioms`, identiques ligne à ligne à celles de `formalisation.md`. Je n'y trouve ni `sorry`, ni `admit`, ni `native_decide`, ni `axiom`, ni `implemented_by`. Sur les 33 déclarations, 26 n'emploient aucun axiome, six emploient `propext` et `Quot.sound`, et `role_ecriture` emploie `propext` seul. `Classical.choice` n'apparaît pas.

**Ce que Lean établit exactement.**
- *Identités point par point, en entiers.* (M1), 𝒦₂, (M2) pour (3, 3) et pour (2, 3), (M3) et sa variante, (M4) sous forme factorisée.
- *Valeurs des contractions* : Ψ, φ^{⊗3}, Ψ₃ et (1 − δ) ⊗ (2 − δ).
- *Lemme 1.6 réel à trois bits* : aucun des 128 polynômes de degré ≤ 2 n'égale δ₀, et (−1)^{δ₀} ≠ κ(−1)^q pour κ entier.
- *Le cœur abstrait des étapes 2 à 4.* Si, sur chacun des sept plans de 𝔽₂³, trois fonctions entières forment 𝒦₁ ou 𝒦₂ dans un ordre quelconque (`ChaqueCopie`), alors une tranche vaut ±(−1)^{δ₀} (`roles`), et elle n'est κ(−1)^q pour aucun κ entier (`roles_cubique`).
- *Proposition 3.1, faits finis* : (F1), `bilineaire` et `cas1_exhaustif`.

**Ce qui reste hors de Lean.**
- les définitions du terme et du rang, et les lemmes 1.1 à 1.5 : rien n'y garantit que la contraction ne fait pas croître le rang ;
- l'énumération des termes ;
- la classification (proposition 3.2), qui entre comme hypothèse `ChaqueCopie`, laquelle suppose de plus la bijection de O1 ;
- tous les certificats exhaustifs et les lemmes 1.7 et 1.8 ;
- (F2) et le cas 2 de la proposition 3.1 ;
- le lemme 1.6 sur ℂ : support plein, c/κ réel, ℓ = 0 ;
- le passage à k ≥ 3, et la proposition 5.1.

**Correspondance.** Aucune cible n'a été figée par `figer-cible` : il n'y a ni empreinte de cible ni rapprochement à établir. Le reçu de `controler-lean` porte sur `Cyc90.roles_cubique`, un énoncé abstrait plus faible que le théorème 3.3. Le niveau 4 est exclu pour tous les résultats.

## 5. Statut, résultat par résultat

**Texte validé.** C'est la v1 déposée (`5818081f…`) complétée par les corrections de la v2, c'est-à-dire le texte de la v2 (`95bc0fdf…`). La v1 seule suffit pour (i), pour (ii) par la seconde preuve (théorème 4.1), pour (iii) par la proposition 5.2 et pour (iv). La preuve principale de (ii) et la proposition 5.1 demandent la phrase O1 de la v2. (v) et (vi) ne figurent que dans la v2, section 11.1, et dans la critique.

- **(i) R(2, 2) = R_ℝ(2, 2) = 3.** Validé, **niveau 3**. Majoration (M1) à la main, vérifiée par Lean (`paire`) ; minoration à la main (proposition 3.1), relue par le contradicteur et par moi.
- **(ii) R(C_j ⊗ C_k) = R_ℝ(C_j ⊗ C_k) = 4 pour j, k ≥ 2, max(j, k) ≥ 3, clauses sans variable commune.** Validé, **niveau 3**, par deux preuves indépendantes.
  - *Preuve des rôles (v2)* : à la main, à partir de la classification 3.2, certifiée par quatre programmes.
  - *Preuve par contraction (v1)* : la contraction est démontrée à la main ; le certificat R(Ψ) ≥ 4 est obtenu par cinq programmes, dont le mien.
  - *Majoration* : (M2), vérifiée par Lean.
- **(iii) 4 ≤ R(2, 3) ≤ R_ℝ(2, 3) ≤ 5.** Validé, **niveau 3**. Majoration (M3) vérifiée par Lean ; minoration à la main par 5.1 (avec O1) et par le certificat 5.2 (quatre programmes, dont le mien). La valeur exacte n'est **pas établie**.
- **(iv) 5 ≤ R(3, 3) ≤ R_ℝ(3, 3) ≤ 8.** Validé, **niveau 3**, comme fait fini dont l'exhaustivité est établie (lemmes 1.7 et 1.8) après une contraction démontrée à la main. Le certificat R(Ψ₃) ≥ 5 est obtenu par trois programmes (A, rédacteur, expérimentateur) ; je ne l'ai pas rejoué. La valeur exacte n'est **pas établie**. Il n'y a pas de preuve à la main de la borne 5.
- **(v) Portée pour le comptage « parités + clauses », corrigée par O2.** Validée comme **lecture de portée** : ce n'est pas un théorème nouveau. Le compte R(k, m)^{t/m} vaut sous l'hypothèse, nommée, de groupes de clauses deux à deux sans variable commune ; il repose sur le fait admis par l'énoncé, la sommabilité d'un terme sur un système de parités. Pour les paires sans variable commune de largeur ≥ 3 : 4^{t/2} = 2^t, aucun gain. Pour des formules réparties en paires de type S2 ou S3 : 3^{t/2}. Pour des triplets sans variable commune : un gain au plus jusqu'à 5^{t/3}, sans dire s'il existe.
- **(vi) Cas à variables partagées du contradicteur.**
  - R(S1) = R_ℝ(S1) = 4, pour une variable commune de même signe. Validé, **niveau 3**, hors énoncé figé. Preuve à la main E1, relue par le rédacteur et par moi ; certificat de contraction par trois programmes, dont le mien.
  - R = 3 pour S1op, S2, S2op et S3. Validé, **niveau 3**, hors énoncé figé. Identités vérifiées à la main et par trois programmes, dont le mien ; minorations par contraction certifiées par trois programmes, dont le mien.
  - Ces deux résultats doivent recevoir leurs propres affirmations au registre, avec la portée « cinq paires de clauses, rien sur d'autres motifs de partage ni sur des groupes plus grands ».

**Ce qui reste ouvert, ou n'est PAS établi.**
- la valeur exacte de R(2, 3), 4 ou 5 ;
- la valeur exacte de R(3, 3), entre 5 et 8 ;
- l'existence d'un m ≥ 2 avec R(3, m) < 2^m, et toute constante c < 2 ;
- l'hypothèse de doublement de C, R(ψ ⊗ C_k) = 2R(ψ), qui reste une **conjecture**. Sa première épreuve est R(C₂ ⊗ C₂ ⊗ C₃) = 6, alors que seul 4 ≤ R(C₂ ⊗ C₂ ⊗ C₃) ≤ 6 est connu ;
- le **rang approché** (étendue stabilisatrice, approximation additive), dont rien n'est dit ;
- une preuve à la main de la classification 3.2 ;
- les cas de (a − δ)^{⊗2} pour tout a à la fois (critique, retrait de H3) : seules des valeurs isolées ont été testées, et a = 1/2 reste ouvert ;
- la **nouveauté**. Que 𝒦₁ et 𝒦₂ soient les seules écritures à trois termes, et le théorème R(C_j ⊗ C_k) = 4, ne sont retrouvés ni dans le carnet ni dans la littérature lue par la seconde recherche (confrontation). Le rédacteur n'a pas lu Laakkonen 2022b ni Koch 2023. Je ne valide aucune affirmation de nouveauté : elle demanderait la lecture des sources en entier.

**Portée.** C'est un résultat local : le rang exact de petits tenseurs, et une porte fermée pour une méthode de comptage, au niveau des paires de clauses sans variable commune. Il ne dit rien des autres méthodes de comptage, des formules 3-SAT générales, ni de P contre NP.

## 6. Recommandation à la direction

**Décision recommandée : poursuivre, niveau 3** pour les points (i) à (iv), avec les réserves de la section 7.

**La correction O1 : correction mineure, pas de cycle de révision.** Quatre raisons, tirées des règles du laboratoire.
1. Aucun résultat n'a encore été validé. La règle « toute modification d'un résultat validé passe par une nouvelle version auditée » (AGENTS.md ; `QUALITY_GATES.md`, « les révisions d'un résultat validé se font dans un autre cycle ») ne s'applique pas.
2. La v2 ne modifie aucun énoncé (diff relu). Elle ajoute une justification déduite d'une proposition démontrée dans la v1, et cette justification est relue ici, en audit.
3. Aucun point ne dépend de la seule lacune : la seconde preuve de la v1, par contraction, établit le point 2 sans O1, et la proposition 5.2 le point 3.
4. Le registre n'accepte plus de démonstration à la phase 8. Le précédent de CYC-0089 (décision « poursuivre », réserves consignées dans l'errata de la v2) s'applique.

**Je recommande de citer, dans le motif de `labo.py decider`, les empreintes de la v2 (`95bc0fdf…`) et de la réponse (`bda99906…`)**, pour que le texte validé soit identifiable alors que seule la v1 est figée.

**Suite de la piste.** Le critère d'arrêt déclaré est atteint : « R(3,2) = 4 est établi et aucun regroupement plus grand n'a de mécanisme nommé ». Je recommande de ne pas rouvrir la piste de comptage par termes stabilisateurs pour les clauses ternaires sans variable commune, sauf sur une des questions de réorientation déjà nommées : R(C₂ ⊗ C₂ ⊗ C₃) = 6 ? R(2, 3) = 4 ? R(3, 3) < 8 ? Les paires S2 et S3, qui gagnent un terme, n'ouvrent une voie que si une famille de formules se répartit naturellement en telles paires. Ce n'est pas le cas des formules 3-SAT générales.

**Inscriptions au registre à prévoir.** Ce point revient à la direction ; je n'ai rien écrit au registre. Il faut une affirmation par point (i) à (iv), une pour R(S1) = 4 et une pour le rang 3 des quatre autres paires. Chacune portera ses pièces (section 8) et son origine de relecture, `interne`. Les dépendances à déclarer : 3.3 et 5.1 dépendent de 3.1 et de 3.2 ; E1 dépend de 3.1, de 3.2 et de O1.

## 7. Faiblesses de procédure

1. **Une seule famille de modèles.** Toutes les pièces ont été produites par des agents Claude Opus : explorations, démonstration, expérience, critique, formalisation, et le présent audit. Les implémentations concordantes du tableau 3.5 sont indépendantes par le code et par le contexte, pas par la famille de modèles. Une erreur de raisonnement commune à cette famille, sur la définition des termes ou sur le lemme des collisions par exemple, ne serait pas détectée. Pour toute communication extérieure, je recommande une relecture d'une autre famille ou humaine. Elle porterait en priorité sur la proposition 3.1, sur le lemme 1.8 et sur l'un des programmes de classification. Les relectures de ce cycle s'inscrivent avec l'origine `interne`.
2. **Incident de machine partagée.** L'expérimentateur déclare avoir tué, par une commande trop large (`kill` sur les lignes contenant « multiprocessing »), les dix processus de travail du calcul `classification_c2c2.py 10` du rédacteur (rapport d'expérience, « Incident à signaler »). La démonstration décrit le même premier lancement comme « bloqué après 70 blocs […] sur une machine surchargée », sans nommer cette cause. Les deux récits sont compatibles, mais la v1 et la v2 auraient dû citer l'incident. Le résultat n'est pas touché, pour deux raisons :
   - la sortie retenue vient d'un second lancement complet : « blocs : 200 ; déjà faits (reprise) : 0 », « premiers termes traités : 25245 ; égal à S : True » (`redaction/sortie_classification_c2c2.txt`) ;
   - trois autres classifications indépendantes concordent (C, contradicteur, expérimentateur).

   Les temps mur de l'expérience et de la classification ont été mesurés sur une machine partagée : ce ne sont pas des références.
3. **Plafond de coût dépassé.** La direction avait fixé neuf appels, soit 1,1 à 1,2 million de tokens d'après CYC-0080 (`01_PROBLEM/cycle-0090/notes-direction.md`). D'après le journal du registre et les pièces, il y a eu au moins onze interventions : bibliothécaire, explorateurs A, B et C, seconde recherche, rédacteur, expérimentateur, formaliseur, contradicteur, réponse et v2 du rédacteur, et cet audit. Je n'ai pas mesuré la consommation en tokens, qui reste **inconnue** pour moi. Le dépassement est à inscrire au bilan avec les consommations rapportées, comme le demande `QUALITY_GATES.md`.
4. **Pièces non déposées.** La v2 et la réponse ne sont pas figées au registre. Leurs empreintes, ci-dessus, sont le seul lien entre le texte validé et le cycle (section 6).
5. **Compte des contre-épreuves sous-estimé.** La section 10 de la démonstration compte deux programmes pour la proposition 6.1 ; il y en a trois avec E7. Elle mêle aussi la classification et le certificat Ψ dans « quatre programmes (A, B, C et le rédacteur) ». C'est sans conséquence, mais le tableau 3.5 doit servir de référence.

## 8. Tableau final

| Résultat | Statut | Niveau | Pièces |
|---|---|---|---|
| (i) R(2, 2) = R_ℝ(2, 2) = 3 | validé (v1 suffit) | 3 | v2 § 2 (M1), § 3.1 ; Lean `paire`, `F1`, `bilineaire`, `cas1_exhaustif` ; critique § 1 ; audit § 3.1 |
| (ii) R(C_j ⊗ C_k) = R_ℝ = 4, j, k ≥ 2, max ≥ 3, sans variable commune | validé : preuve des rôles en v2 (O1), preuve par contraction dès la v1 | 3 | v2 § 3.2–3.4, § 4 ; `redaction/sortie_classification_c2c2.txt`, `critique/sortie_c2.txt`, `experience/sorties/recherche-C2xC2.txt`, `explorateur-c/sortie_classe_2_2.txt` ; certificat Ψ : `explorateur-a/sortie_certificat_r32.txt`, `redaction/sortie_controles_3bits.txt`, `critique/sortie_c1.txt`, `experience/sorties/recherche-Psi.txt`, `audit/sortie_audit.txt` ; Lean `quatre_termes`, `roles_cubique` |
| (iii) 4 ≤ R(2, 3) ≤ R_ℝ(2, 3) ≤ 5 | validé ; valeur exacte ouverte | 3 | v2 § 2 (M3), § 5 ; `explorateur-a/sortie_contractions_c2_3bits.txt`, `critique/sortie_c1.txt`, `audit/sortie_audit.txt` ; E6 ; Lean `cinq_termes` |
| (iv) 5 ≤ R(3, 3) ≤ R_ℝ(3, 3) ≤ 8 | validé ; valeur exacte ouverte ; pas de preuve à la main de la borne 5 | 3 | v2 § 2 (M4), § 6, § 6.1 ; `explorateur-a/sortie_produits_c3_complexe.txt`, `redaction/sortie_r33_rang4.txt`, `experience/sorties/recherche-E7.txt` ; Lean `huit_termes`, `psi3_vecteur` |
| (v) Portée du comptage, corrigée par O2 | validée comme lecture de portée, pas un théorème nouveau | 3, sur la base de (ii) et de (vi) | v2 § 11, § 11.1 ; critique O2 ; réponse O2 |
| (vi-a) R(S1) = R_ℝ(S1) = 4, une variable commune de même signe | validé, hors énoncé figé | 3 | critique § 5 (E1) ; `critique/sortie_c3_B.txt`, `sortie_c3_CD.txt`, `sortie_c5.txt` ; `redaction/sortie_cas_e1.txt` ; `audit/sortie_audit.txt` (parties 3 et 6) |
| (vi-b) R = 3 pour S1op, S2, S2op, S3 | validé, hors énoncé figé | 3 | critique § 3 ; `critique/sortie_c3_A.txt`, `sortie_c3_CD.txt` ; `redaction/sortie_cas_partages.txt` ; `audit/sortie_audit.txt` (parties 4 et 6) |
| Valeur exacte de R(2, 3), de R(3, 3) ; hypothèse de doublement ; rang approché ; c < 2 | non établi | — | v2 § 10 |
| Formalisation | 33 déclarations recompilées, axiomes admis ; aucune cible figée | — (niveau 4 exclu) | `Clauses.lean`, `formalisation.md` ; recompilation de l'auditeur, § 4 |

**Niveau global recommandé : 3.** Décision recommandée : **poursuivre**, la v2 étant consignée comme correction mineure.

## Références

- Laakkonen 2022b : identité de paire et écriture à cinq termes pour trois clauses binaires, d'après la fiche de cadrage ; non lu par l'auditeur.
- Koch 2023 : écriture à cinq termes pour trois clauses binaires, d'après la fiche de cadrage ; non lu par l'auditeur.
- Lovitz 2022 : méthode du contrôle fini, antécédent de la seconde preuve, d'après la confrontation ; non lu, non employé comme appui.
- Chen 2018 : rigidité par restriction pour le rang tensoriel, d'après la seconde recherche ; non lu, non employé comme appui.
- Dehaene 2003 : forme paramétrée des termes, employée par le contradicteur pour son énumération ; non lu, non employé par l'auditeur.
