<!-- CYC-0084, auditeur (phase 8). 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), contexte neuf, distinct de la direction, des explorateurs, du bibliothécaire, de la seconde recherche, du rédacteur, du contradicteur et du formaliseur. Pièces lues en entier, avec SHA-256 : spec.md 60890796856ef56c3188278878ce68cf576fa50b791c931dcb2b18854d19be13 ; carte.md 335588f60217e53e6af739df1fa9c41d692be0193129b8f7fe7389905c267d54 ; CYC-0084-confrontation.md 186d80b0d1584a0c5cc2d29a0ba7a0c46c74796c8ec40831f1a91ece97d8b0fc ; DRAFTS/CYC-0084.md fb3cd134febf3e42ce35415dec0c1545fbcf591d0c2b350ee300de81e751fabb ; CYC-0084-critique.md 538764591cbc0ce0ebabc098dea49ad1c4bc549db1b5f664355d0d8d660fae68 ; CYC-0084-reponse.md 12f5ae02b672e320a4f460379791f3b3df68ad4f9e2ebba43348914e1b9657b7 (non déposée au journal) ; RESULTS/CYC-0084-experience.md fd55efc56fc5b35293bdf3077b004b504724e3b813837e979019de32ce191b89 ; experience.py 0706cfdc99f8a20578e450fa50ae1c03d4f1f491233f93f3fa8358355af14b2f (non déposé) ; formalisation.md efdb99ad5c142ea7c3526c66902d447223a66b08f6a505187d6fbca88be99813 ; Pas.lean d1b34b40d5a4e054473422e8a05b70ac9e9e3271b1315bb57e87179f4963fbaa (non déposé, égal à l'empreinte déclarée par formalisation.md). Registre : C-090, C-093, C-128, C-129, C-130, C-133 ; pièces de CYC-0011 : spec.md, CYC-0011-reponse.md (passages sur θ et sur le comptage). Empreintes contrôlées sans lecture : CYC-0084-A.md, -B.md, -C.md. Source extérieure : page ar5iv d'arXiv:1101.3507 (Petridis 2012), énoncés 1.1, 1.2, 1.3 et proposition 2.1. Non lus : notes-direction.md, memoire/evaluation/, dossier de littérature et seconde recherche, dossier Médias. Aucune opération git, aucun téléchargement. Programme de recontrôle de l'auditeur : bloc-notes de session, audit/recontrole.py (bibliothèque standard). -->

# CYC-0084 · Rapport d'audit

## Questions et réponses

**Le résultat tient-il ?** Oui. Dans le modèle de CYC-0011, θₙ = |Eₘ₋d|/|Eₘ| ≤ (log₂|Eₘ|/2ⁿ)^binom(n,2) dès que m ≥ d. Pour tout c ≥ 1 et tout β ∈ (0, 1), θₙ tend donc vers zéro comme 2^(−(1−β)n³/2·(1−o(1))). J'ai relu chaque preuve ligne à ligne et je n'y ai trouvé aucune erreur. J'ai recalculé les nombres avec un programme indépendant, relancé l'expérience et recompilé le fichier Lean. Le niveau 3 est atteint, avec les corrections de portée que l'auteur a acceptées.

**Qu'est-ce qui a dû être corrigé ?** Seulement la portée. « Sous 1/4 à toute longueur admissible » ne vaut que pour β ≤ 14/15, ou pour n ≥ 2/(1−β). Le seuil 1/4 n'est pas celui des deux règles de C-133. Enfin, Θ doit devenir Ω pour C-129 et C-128. Les trois corrections sont levées par la réponse, et ses textes de remplacement sont justes. Ils restent toutefois hors de la pièce figée (voir § 4).

**Qu'est-ce que cela change pour le projet ?** La minoration θₙ(1 − o(1)) de C-133 devient vide face à tout seuil fixe. Les majorants 1 − θₙ de C-129 et 1 − |Eₘ₋₂ₚ|/|Eₘ| de C-128 deviennent asymptotiquement sans contenu. Rien n'est décidé sur Bₙ + Rₙ ni sur C-090, et rien ne touche P contre NP. C'est un résultat de comptage sur un sous-problème du critère de CYC-0011.

## 1. Concordance des empreintes avec le journal

`labo.py journal CYC-0084` (événements 2720 à 2741) : les empreintes de l'énoncé, de la carte, des explorations A, B et C, de la confrontation, de la démonstration, du rapport d'expérience, de la formalisation et de la critique concordent avec les fichiers sur disque.

Trois pièces que j'ai lues n'ont pas de dépôt au journal :
- la réponse de l'auteur, `CYC-0084-reponse.md` (12f5ae02…), qui se déclare elle-même « non déposée au registre » ;
- `Pas.lean` (d1b34b40…), dont l'empreinte est celle que déclare `formalisation.md`, qui est déposée ;
- `experience.py` (0706cfdc…), que le rapport d'expérience déposé désigne par son chemin, sans empreinte.

La démonstration déposée (fb3cd134…) est restée inchangée après la critique.

## 2. Contrôles

### Source

- **Petridis 2012.** Relu sur la page ar5iv d'arXiv:1101.3507.
  - Théorème 1.1 : dans un groupe abélien, pour A et B finis avec |A + B| ≤ α|A|, il existe X ⊆ A avec |X + hB| ≤ α^h|X|. La non-vacuité de X n'est pas écrite.
  - Théorème 1.2 : |kB − lB| ≤ α^(k+l)|A|, pourvu que k + l > 1.

  L'annexe A cite ces énoncés fidèlement. Elle évite le point du X non vide en passant par le théorème 1.2 avec k = h ≥ 2 et l = 0, et elle traite h = 1 à part. Dans (F₂)^N, −B = B, et kB − 0B = kB avec la convention 0B = {0}. Le contournement est correct. La référence de revue n'apparaît pas sur la page ; la ligne BIB-05477 la porte.
- **Autonomie de la preuve principale.** Le théorème 1, le théorème 2 et le théorème B ne citent aucun résultat extérieur. Les lemmes 1, 6, 7, 8 et 10 y sont démontrés. Les citations Harper 1964, O'Donnell 2014, Shannon 1949, Jukna 2012 et Chow 2011 ne servent qu'à l'antériorité. Seule l'annexe A dépend d'un théorème extérieur, celui de Petridis 2012, vérifié ci-dessus.

### Hypothèses et concordance du modèle (obligation O1)

- Le modèle de la démonstration (§ 0) est celui de `cycle-0011/spec.md` : fonctions distinctes, au plus j portes de B₂, sources 0 et 1 gratuites, sortie sur un fil.
- La démonstration permet à une porte de lire deux fois le même nœud. Cela ne change pas Eⱼ : une porte (φ, u, u) calcule ψ(u) = φ(u, u), qu'une porte (φ′, u, w) calcule aussi, avec φ′(u, v) = ψ(u) et w quelconque.
- La quantité θ de C-129 et de C-133 est exactement |Eₘ₋d|/|Eₘ|, avec d = 2p + 3·binom(n,3). Elle provient de l'injection G ↦ G + H de `CYC-0011-reponse.md` (deux portes par monôme quadratique, trois par monôme cubique), sous l'uniforme des fonctions distinctes de Eₘ (C-090 : « ν est l'image de l'uniforme des fonctions distinctes de Eₘ »). O1 est satisfaite.

### Logique, ligne à ligne

| Pièce | Contrôle | Verdict |
|---|---|---|
| Lemme 1 (isopérimétrie) | Identité s·log s − s₀·log s₀ − s₁·log s₁ = s·H(s₁/s) ; arêtes de direction k au plus min(s₀, s₁) = s₁ ; H(x) ≥ 2x sur [0, ½] par concavité ; cas s₁ = 0 | juste |
| Lemme 2 (minterme) | ℓᵢ = xᵢ ⊕ ¬x₀,ᵢ ; (u ⊕ a) ∧ (v ⊕ b) ∈ B₂ ; n − 1 portes pour n ≥ 2, plus un XOR qui peut lire une source ; version à t points par t applications | juste |
| Proposition 3 | Chaque F ∈ Eⱼ₋ₙ est de degré N dans le sous-graphe induit sur Eⱼ ; 2e(S) ≤ \|S\|·log₂\|S\| | juste |
| Proposition 3 bis | N\|S\| − e(S) arêtes touchent S, toutes internes à T ; lemme 1 sur S et sur T | juste |
| Lemme 4 (d = n·p) | n(n−1) + n(n−1)(n−2)/2 = n²(n−1)/2 ; prouvé aussi pour tout n dans `Pas.lean` (`identite`) | juste |
| Théorème 1 (itération) | Produit télescopique de p facteurs ; indice j = m − (i−1)n ≥ m − d + n ≥ n ; Eⱼ ⊆ Eₘ | juste |
| Variante (C-128) | 2p = (n−1)·n, donc n − 1 pas ; m ≥ 2p découle de m ≥ d | juste |
| Lemme 5 (n ≥ 15) | Table recalculée : ⌊2ⁿ/n⌋ < d + n + 1 pour n = 2 à 14, et 2 184 ≥ 1 591 à n = 15 | juste |
| Lemme 6 (circuits minimaux) | (i) rebranchement sur une source, qui n'a pas d'arc entrant ; (ii) les arcs nouveaux partent tous de g, donc un cycle donnerait h → w ⇝ g dans l'ancien graphe | juste ; le cas s = 0 et l'emploi de la sortie sur fil sont à déclarer (remarque 4, levée) |
| Lemme 7 (comptage) | 16^m·T^(2m+1) descriptions ; bourrage à m portes ; injection F ↦ description ; n + m + 2 = a + 1 | juste |
| Lemme 8 (m!) | Complétion : \|W\| < n + 2 + m ≤ 2^N, et W stable par ∧ et ⊕ contiendrait toutes les fonctions (forme normale algébrique) ; les m! étiquetages donnent des descriptions distinctes, puisque les fonctions des portes sont deux à deux distinctes | juste |
| Lemme 9 (persistance) | m > X − n − 2 ≥ q(n) − n − 2 = n³/2 ≥ d ; q(n+1)/q(n) ≤ (1 + 1/n)³ ; seuil n* = 1/(2^(β/4) − 1) | juste |
| Lemme 10 (k!) | Comparaison somme-intégrale, puis trapèzes sous ln concave | juste |
| Théorème 2, point 2 | 4m ≤ 2(2m+1) ; log₂(a+1) ≤ log₂ a + 1 ; 2m + 1 < 2a ; croissance de x(log₂ x + 3) ; 2X(log₂ X + 3) = (2β/c)·2^(βn)·(1 − εₙ) | juste |
| Théorème 2, point 3 | n ≥ 15 (lemme 5, qui demande c ≥ 1 et β ≤ 1) ; a ≥ 1 donne βn ≥ log₂(cn), d'où 1 − εₙ > 0 | juste |
| Corollaire 3 | n* ≈ 22,6 ; l'inégalité entière 16·2¹⁰³ ≥ (103·(103³ + 210))⁴ est vraie (recalculée) ; log₂(2β/c) = −1 ; 5 253·78,25 = 411 047,25 | juste |
| Théorème B (β = 1) | Terme à terme : log₂ m! ≥ m·log₂ m − (m−1)·log₂ e ; m·log₂(1 + (n+2)/m) ≤ (n+2)·log₂ e ; m·log₂ T ≤ a·log₂ a + log₂ e ; log₂ T ≤ n ; a ≤ N/(cn) | juste |
| Conséquence c = 1 | p·δₙ·log₂ e vaut 2,625 à n = 46 (recalculé) ; croissance pour n ≥ 44 | juste |
| Lemme D, β > 1 | k mintermes et k − 1 OU font kn − 1 ≤ nN − 1 portes ; m − d ≥ nN − 1 à partir d'un rang | juste |
| Théorème A (annexe) | A + G_p ⊆ Eₘ par le lemme 2 avec t = p et pn = d ; théorème 1.2 de Petridis ; hG_p ⊇ {1_S : \|S\| = hp} par découpage en h blocs ; hp ≤ N | juste |
| Lemmes 11 et 12 | (N − i)/(H − i) ≥ N/H ; τₖ₊₁/τₖ ≥ 1 si et seulement si k + 1 ≤ H, puisque H < N | juste |
| Corollaires A1 et A2 | U/h ≤ p et H < U + p ; U/h ≤ p·log₂ e et H < U·ln 2 + p ; ln(1 − y) ≥ −2y pour y ≤ ½ | juste |
| Asymptotique de l'annexe A | Dépend de ηₙ, marqué [Inférence] | non démontré, et correctement marqué |

### Contre-exemples et calcul indépendant

Mon programme (`audit/recontrole.py`, bibliothèque standard, 1,1 s, code 0) n'importe rien du cycle. a y est calculé en entiers exacts ; les logarithmes sont en double précision.

- **Premiers rangs et bornes.** Pour les cinq couples du tableau du § 1, je retrouve n₀, a, m, d, l'absence de trou sur 300 longueurs, et les colonnes « (Lₙ/N)^p », « point 2 » et « (Λ′/N)^p » au dixième près. À n = 103, la meilleure borne de l'annexe A donne −455 063,3 avec h = 16.
  - Pour (1, 3/4) et (1000, 1/4), ma colonne « meilleur h » est plus forte de 0,1 à 0,2 bit. J'emploie le binôme presque exact par lgamma, là où l'expérience prend un minorant sûr. L'écart va dans le sens prudent.
  - À (1000, 1/4), mon U est plus petit de 8 bits, pour une raison du même ordre : au-delà de 3 000, l'expérience encadre log₂ s! par le lemme 10.
- **β = 1, c = 1.** Pour n = 43 à 50, je retrouve δₙ, la condition m ≥ d, l'inégalité Λ′/N ≤ 1 − δₙ, et le premier n où θₙ < 1/4 par le théorème B, qui est 46.
- **Objection 1.** (1, 999/1000) est admissible pour n = 15 à 30. −log₂(14/15) = 0,0995. Pour (1, 1/4), on trouve n₂ = 109.
- **β > 1.** Les premiers rangs de la condition suffisante sont 44, 144 et 93.
- **Lemme 1.** Aucun échec sur 3 000 parties de {0,1}^k, pour k ≤ 10 : parties aléatoires et sous-cubes.
- **Petites longueurs.** Énumération par ensembles de fonctions des nœuds : |Eⱼ| = 4, 16, 16, 16 à n = 2, et 5, 38, 152, 232 à n = 3. Le lemme 2, la proposition 3 et le lemme 8 n'échouent jamais. C'est le même constat que la critique ; comme elle, je note que la borne est triviale à ces tailles.

### Relance de l'expérience

Commande, depuis `laboratoire/07_EXPERIMENTS/CYC-0084/` : `python3 -I experience.py`, sortie standard redirigée vers le bloc-notes de session.

- Code de sortie 0 ; durée 61,7 s réelles ; Python 3.14.8.
- La sortie ne diffère de `sorties/experience_sortie.txt` que par les durées. Le diff porte sur six lignes, toutes de durée.
- Aucune ligne d'échec, aucun « False », aucune décision « indécis ».
- **Effet de bord.** Le programme réécrit les sept sorties secondaires `sorties/b-*.txt` et `sorties/c-*.txt` (horodatées 02 h 01 à 02 h 02 le 4 décembre). Leurs lignes clés sont identiques à celles du rapport déposé. `experience_sortie.txt` n'a pas été touché.

### Formalisation

- **Compilation.** `Pas.lean` compile avec le code de sortie 0 et `-DwarningAsError=true`, sous deux noyaux :
  - Lean 4.24.0 de `.outils`, binaire 9544be23…, celui de la recette : 2,38 s réelles ;
  - Lean 4.36.0 d'elan : 2,97 s réelles.
- **Axiomes imprimés, identiques sous les deux noyaux.**
  - `identite`, `d_eq`, `iteration`, `theoreme1_reduit`, `d_103`, `corollaire_103` : propext et Quot.sound.
  - `pas_entier` : propext, Classical.choice et Quot.sound.
  - `a_103`, `certificat_103`, `certificat_103_serre` : aucun axiome.
- **Interdits.** Aucun `sorry`, `native_decide`, `admit`, `axiom` déclaré ni `implemented_by` (contrôle par `grep`).
- **Correspondance — sans objet.** Aucune cible n'a été figée (`figer-cible`), et le cycle vise le niveau 3. `theoreme1_reduit` et `corollaire_103` sont prouvés **sous l'hypothèse `pas`**. Cette hypothèse réunit le lemme 1, le lemme 2, la croissance de Eⱼ et la borne |Eₘ| ≤ 2^L. Elle demande le pas pour tout j ∈ [n, m], ce que la proposition 3 fournit. `pas_entier` montre que la forme entière 4^e ≤ s^s équivaut au lemme 1.
- **Ce qui est formellement établi.** L'identité d = n·p pour tout n, la réduction du théorème 1 à son pas, et l'arithmétique du cas n = 103 : θ₁₀₃ ≤ 2^(−412 241) avec L entier = 24 102 120. Les 330 bits d'écart avec 412 571 viennent du plafond ⌈log₂(a+1)⌉ = 20, et le formaliseur l'explique correctement. **Cette formalisation partielle ne relève pas le niveau.**

## 3. Objections de la critique, réponse et expériences

| nº | Objection | Expérience ou recalcul | Réponse | Verdict de l'audit |
|---|---|---|---|---|
| 1 | « Sous 1/4 dès n₀ pour tout β ∈ (0, 1) » non démontré | Témoin (1, 999/1000), n = 22 à 29, reproduit par l'auteur en arithmétique exacte ; j'ai vérifié l'admissibilité et la constante 0,0995 | Acceptée. Remplacement : log₂ θₙ ≤ −p·[(1−β)n − 1 − log₂ β], d'où toute longueur admissible si β ≤ 14/15, et toute n ≥ 2/(1−β) sinon | **Levée.** L'argument est juste : log₂(2β/c) ≤ 1 + log₂ β pour c ≥ 1, oₙ ≤ 0, n ≥ 15 = 1/(1 − 14/15), et p ≥ 105. Les deux textes de remplacement sont exacts. |
| 2 | Le seuil 1/4 n'est pas celui des deux règles | Pièces de CYC-0011 : le seuil 1/4 porte sur Bₙ + Rₙ (C-090), C-133 est une minoration de rejet, et C-093 rend uniformes les coefficients quadratiques sous η | Acceptée. Seuils 7/8 sur la masse commune et 7/4 sur r_Q + r_K ; une minoration de rejet ne peut que disqualifier les deux règles ; ζₙ remplace εₙ | **Levée.** Précision de lecture : « leur interdit de témoigner » signifie que **la somme des avantages de ces deux règles** est < 1/4. C'est exact, sans o(1) : l'avantage de Q est au plus 1 − r_Q, puisque Pr_η[Q] ≥ 0, et de même pour K. Cela ne borne pas Bₙ + Rₙ, qui est un maximum sur tous les DAG. Le budget des deux règles reste [Inférence] (C-130). |
| 3 | Θ suppose un minorant absent | — | Acceptée : « au moins 1 − 2^(−Ω(n³)) », et 1 − 2^(−Ω(n²)) pour C-128 | **Levée.** Les deux exposants découlent du théorème 2 et de sa variante. |
| 4 | Cas s = 0 et sortie sur fil (lemmes 6 et 8) | — | Acceptée, avec un texte ajouté | **Levée.** La convention fait partie du modèle de CYC-0011. |
| 5 | X non vide chez Petridis | Page ar5iv relue par l'audit : la non-vacuité n'est pas écrite, et la condition est k + l > 1 | Acceptée ; convention 0B = {0} déclarée | **Levée.** |
| 6 | Constante (ln 2)·β/c au rang des constantes démontrées | — | Acceptée, marquée [Inférence] | **Levée.** Remarque de l'audit : la constante β/c de la ligne « isopérimétrie, comptage par m! » n'est pas rédigée non plus pour β < 1. Elle se déduit toutefois en une ligne de l'inégalité intermédiaire de la preuve du théorème B, Λ′ₘ ≤ a(log₂ a + κ) + n + (n+3)·log₂ e, qui n'emploie que a + 1 ≤ 2ⁿ et m < a. À expliciter dans la version révisée. |
| 7 | Premier n en forme close | n₂ = 109 pour (1, 1/4), recalculé | Acceptée, avec la condition de monotonie n ≥ 4/(β·ln 2) | **Levée.** q(n) ≤ n³ pour n ≥ 2, et βn − 4·log₂ n croît sur [4/(β·ln 2), ∞). |
| 8 | Frontière β = 1 et c ≥ 1 | — | Acceptée ; β = 1 et c < 1 marqué [Inférence] (Lupanov 1958) | **Levée**, hors du domaine de l'énoncé. |

**Remarque propre à l'audit (β > 1).** Les « premiers rangs » 44, 144 et 93 sont ceux de la **condition suffisante** m − d ≥ nN − 1. θₙ peut valoir 1 plus tôt. Le rapport d'expérience l'écrit correctement ; la démonstration devrait le préciser. C'est sans effet sur l'énoncé, qui ne réclame qu'« à partir d'un rang ».

**Aucune objection n'est restée sans réponse.**

## 4. Énoncé retenu

**Corrections à reporter.** Les corrections acceptées vivent dans la réponse, non déposée, et non dans la démonstration figée. Pour que la version validée existe en une pièce, la direction doit :
- déposer la réponse ;
- produire une version révisée de la démonstration, qui reprenne les textes de remplacement des objections 1 à 8, la précision de la remarque 6 et celle sur β > 1 ;
- conserver l'original, selon le rôle décrit dans `AGENT_ROLES.md`.

L'énoncé ci-dessous est celui que je retiens.

**Énoncé (CYC-0084, avec corrections).** Modèle de CYC-0011 : base B₂, sources 0, 1, x₁, …, xₙ gratuites, sortie sur un fil, fonctions distinctes. Notations : N = 2ⁿ, p = binom(n,2), d = 2p + 3·binom(n,3) = n·p.

1. Pour tout n ≥ 2 et tout m ≥ d : |Eₘ₋d|/|Eₘ| ≤ (log₂|Eₘ|/N)^p. De plus, |Eₘ₋₂ₚ|/|Eₘ| ≤ (log₂|Eₘ|/N)^(n−1).
2. Pour c ≥ 1 et β ∈ (0, 1) réels, avec a = ⌊2^(βn)/(cn)⌋ et m = a − n − 1, et pour tout n tel que m ≥ d (ce qui force n ≥ 15) :
   - θₙ ≤ (Lₙ/N)^p, avec Lₙ = (2m+1)·log₂(a+1) + 4m ;
   - log₂ θₙ ≤ −p·[(1−β)n − log₂(2β/c) − oₙ], avec oₙ = log₂(1 − (log₂(cn) − 3)/(βn)), oₙ ≤ 0 et oₙ → 0.
   - Donc θₙ → 0, et log₂ θₙ ≤ −(1−β)·n³/2·(1 − o(1)).
3. **Persistance.** m ≥ d vaut pour tout n ≥ n₁ dès que n₁ ≥ 1/(2^(β/4) − 1) et 2^(βn₁) ≥ c·n₁·(n₁³/2 + n₁ + 2). Forme close : pour tout n ≥ n₂, où n₂ est le plus petit entier n ≥ 4/(β·ln 2) avec βn ≥ log₂ c + 4·log₂ n.
4. **Seuil 1/4.** log₂ θₙ ≤ −p·[(1−β)n − 1 − log₂ β]. Les bornes donnent donc θₙ < 1/4 :
   - à toute longueur admissible si β ≤ 14/15 ;
   - à toute longueur admissible n ≥ 2/(1−β), pour tout β < 1.

   Pour (1, 999/1000), les bornes du cycle ne décident pas n = 22 à 29. On ne sait rien de θₙ lui-même à ces longueurs.
5. **Cas témoin (1, 1/4).** n₀ = 103 (a = 547 879, m = 547 775, d = 541 059). On y a θ₁₀₃ ≤ 2^(−412 571), et θₙ ≤ 2^(−411 047) pour tout n ≥ 103.
6. **Annexe A** (Plünnecke, sous Petridis 2012, théorème 1.2). θ ≤ (|Eₘ₋d|/binom(N, hp))^(1/h) pour tout h ≥ 1 avec hp ≤ N. Valeur certifiée θ₁₀₃ ≤ 2^(−455 063).
7. **Cas limites, hors du domaine β ∈ (0, 1).**
   - β = 1, c ≥ 1 : théorème B. Pour c = 1, θₙ < 1/4 pour n ∈ [15, 20] et pour tout n ≥ 45 ; les longueurs 21 à 44 ne sont pas décidées.
   - β > 1 : θₙ = 1 à partir d'un rang.

**Ce qui reste [Inférence].**
- L'expression de ηₙ, donc la constante (ln 2)·β/c de l'annexe A en asymptotique. Les valeurs numériques, elles, sont calculées.
- β = 1 et c < 1 (Lupanov 1958, non relu).
- La version θ′ (d'après B, § 10, non redémontrée).
- Le budget des deux règles dans l'analyse de l'objection 2 (C-130).
- L'antériorité : Chow 2011, proposition 2, est connu par Jukna 2012 et par le bibliothécaire, non relu. L'absence d'emploi antérieur de Plünnecke–Ruzsa pour comparer des classes de circuits repose sur des recherches non exhaustives.

## 5. Portée

**Sur les affirmations du registre.**
- **C-133.** Reste vraie, et n'est pas réfutée. Sa minoration θₙ(1 − ζₙ) de la masse rejetée en commun devient vide face à tout seuil fixe. La condition de réexamen de la fiche du blocage est tranchée, et la réponse établit qu'elle était mal posée : mauvais seuil, mauvais sens. Je recommande de la reformuler comme le propose la réponse.
- **C-129.** Reste vraie. Son majorant 1 − θₙ vaut au moins 1 − 2^(−Ω(n³)) pour β < 1 : il devient asymptotiquement sans contenu.
- **C-128.** Même chose, avec 1 − 2^(−Ω(n²)).
- **C-090.** Inchangée, toujours conjecture. La voie « domination par θ » ne peut ni l'établir ni la réfuter. Savoir si les deux règles prolongées témoignent d'un dépassement sur une queue de longueurs demande une majoration de r_Q + r_K, et cette question reste ouverte.

**Sous-problème contre problème du millénaire.** Le résultat est un théorème de comptage sur une quantité du critère de CYC-0011. Il ne dit rien de Bₙ + Rₙ, de Gap-MCSP, ni de P contre NP. Il ne franchit aucune des barrières connues.

**Coût.** Audit : une session. Recalcul indépendant : 1,1 s. Relance de l'expérience : 61,7 s. Deux compilations Lean : moins de 3 s chacune. Aucun budget de calcul n'avait été fixé.

## 6. Verdict

- **Niveau atteint : 3.** La démonstration est complète en langage mathématique, revue par un contradicteur. Ses objections sont toutes levées. Le calcul indépendant de l'audit concorde, et la portée est précisée, sur l'énoncé du § 4.
- **Niveau 4 : non disponible.** Aucune cible Lean n'a été figée. `Pas.lean` ne prouve le théorème 1 que sous l'hypothèse `pas`.
- **Condition à remplir avant l'inscription au registre** : déposer la réponse et une version révisée de la démonstration qui intègre les corrections (§ 4).

## Références

- Chow 2011 · T. Y. Chow, « Almost-natural proofs », *J. Comput. Syst. Sci.* 77(4). Non relu ; antériorité seulement.
- Harper 1964 · L. H. Harper, « Optimal assignments of numbers to vertices ». Non relu ; antériorité du lemme 1.
- Jukna 2012 · S. Jukna, *Boolean Function Complexity*. Non relu ; rapporte Chow 2011 et Lupanov 1958.
- Lupanov 1958 · O. B. Lupanov, « A method of circuit synthesis ». Non relu ; cas β = 1, c < 1.
- O'Donnell 2014 · R. O'Donnell, *Analysis of Boolean Functions*, théorème 2.39. Non relu ; forme publiée du lemme 1.
- Petridis 2012 · G. Petridis, « New proofs of Plünnecke-type estimates for product sets in groups », arXiv:1101.3507. Théorèmes 1.1 et 1.2 relus sur ar5iv par l'audit.
- Plünnecke 1970 · H. Plünnecke, « Eine zahlentheoretische Anwendung der Graphtheorie ». Non lu.
- Ruzsa 1989 · I. Z. Ruzsa, « An application of graph theory to additive number theory ». Non lu.
- Shannon 1949 · C. E. Shannon, « The synthesis of two-terminal switching circuits ». Non lu ; origine du comptage.
