<!-- CYC-0087 · audit · 7 décembre 2026 · Claude Opus 5.5 (claude-opus-5-5) · auditeur, contexte neuf, distinct des explorateurs, du bibliothécaire, de la seconde recherche, du rédacteur, du contradicteur, du formaliseur et de la direction · pièces lues en entier (SHA-256) : 01_PROBLEM/cycle-0087/spec.md 6953aa9b1536… ; 05_PROOFS/DRAFTS/CYC-0087.md 6968f04ba400… (520 lignes) ; 07_EXPERIMENTS/CYC-0087/experience.md 67be686b822f… ; 05_PROOFS/CRITICISM/CYC-0087-critique.md 08e36e39c665… ; contradicteur/controles.py 71db022eddf8… et sorties_controles.txt ; 06_LEAN/CYC-0087/Certificat.lean b1e28526a8ea…4513d4 ; formalisation.md ae1fdd755460… ; cible.lean.txt bb8d8f682d74…7e9e ; cible-explication.md 0fe23836acde… ; redacteur/certificat_lean.py 4cec40631875… et outils.py a4c1aa35dd48… ; sorties/certificat_lean_k2_r1.txt 52221ef89277… ; reçu `labo.py lire CYC-0087 journal-lean` ; 00_GOVERNANCE/QUALITY_GATES.md 3bae03c47d3f… ; modèle de forme 05_PROOFS/CRITICISM/CYC-0088-audit.md (lecture seule) · lus en partie : 02_LITERATURE/CYC-0087-litterature.md e79a7d0cb38b… (§ 1, § 3.1, § 3.2, sources), CYC-0087-recherche-c.md (recherche par mots), fiche T3 du 6 décembre · pages web lues : arxiv.org/abs/1503.04680, arxiv.org/abs/0801.3788, arxiv.org/abs/2307.04652 (pages « abs » seulement, aucune donnée du projet dans les requêtes, aucun PDF) · non lus : explorations A, B, C, confrontation, notes de la direction, memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement, aucun dépôt, rien écrit hors de ce rapport, de 07_EXPERIMENTS/CYC-0087/auditeur/ et du CSV d'attente -->
# CYC-0087 · Audit de la démonstration : degré des réfutations algébriques de la 3-coloration sur M_r(C_{2k+1})

## Questions et réponses

**Le majorant sur 𝔽₂ mérite-t-il le niveau 4 ?** Oui. Lean 4.24.0 accepte `Certificat.lean` sans `sorry` ni importation, avec les trois axiomes admis. Le type de `Cyc87.majorant_F2` est la cible figée, mot pour mot ; je l'ai revérifié par une compilation séparée et par un contrôle négatif. Le codage des arêtes de la cible est bien M_r(C_{2k+1}) (programme indépendant, k, r ≤ 6). Le pas hors de Lean (identité en tout point entier ⇒ identité dans ℤ[x] ⇒ réduction modulo 2 égale à 1) est juste et documenté. Le minorant 3 reste au niveau 3.

**Les objections du contradicteur changent-elles un statut ?** Aucune ne renverse un énoncé. L'objection 1 (antériorité) est fondée : le résultat sur 𝔽₂ se déduit en une étape de De Loera, Hillar, Malkin et Omar 2010, au codage de Bayer, et Li, Lowenstein et Omar 2016 caractérisent le même degré sur GF(2). Le cycle l'avait lu lui-même (dossier de littérature). La phrase « ce qui est neuf » doit être récrite. L'objection 2 (monotonie par homomorphisme) est juste, et elle va plus loin que ne le dit la critique (question suivante).

**Que change la monotonie sur la diagonale ?** Beaucoup, sans répondre à la question 1. J'ajoute un repli de deux niveaux G_{k,r} → G_{k,r−2}, vérifié. Avec lui : la question 3 se ramène à la question 1, à un décalage d'indice près ; la question 1 sur ℚ équivaut à « D_r → ∞ », où D_r est la limite en k ; et, avec un homomorphisme G_{2,2} → G_{2,1} trouvé par calcul, **d_NS^ℚ(G_{k,r}) ≥ 5 pour tous k ≥ 2 et r ≥ 1**. Sur la diagonale, l'encadrement devient 5 ≤ d_NS^ℚ(G_{k,k−1}) ≤ k + 4. C'est une déduction de l'auditeur, à reprendre par le rédacteur et à faire relire.

## Ce que le carnet savait déjà

Requêtes tapées le 7 décembre 2026 :

- `mots_sens.py -k 10`, « Un homomorphisme de graphes transporte-t-il une borne de degré du Nullstellensatz pour la 3-coloration d'un graphe à un autre ? » : fiche T3 du 6 décembre (rang 1, relue : elle annonce « aucun antécédent pour les graphes de Mycielski généralisés » et cite le degré ≥ 4 de De Loera 2009, que le bibliothécaire a corrigé) ; veilles OpenAI 106, 184, 133, 157, 160, 316 ; méthode polynomiale ; résolution de Kneser ; concept « transporter un résultat ». Aucune ne traite la monotonie du degré par homomorphisme, ni le repli de M_r.
- `memoire.py mots "homomorphisme Nullstellensatz"` : aucune fiche ne contient les deux mots ; les plus proches sont la fiche T3, la méthode polynomiale et des familles de la veille hors sujet.
- `memoire.py mots "Mycielski Lowenstein"` : fiche T3 et veille pequalnp du 6 décembre. Li, Lowenstein et Omar n'ont pas de fiche ; ils ont une ligne dans `memoire/bibliographie.csv` (BIB-07910).
- `affirmations.py fragiles` : aucune affirmation fragilisée. Le registre n'a pas encore d'entrée pour CYC-0087.

Ce que j'en tire : le carnet ne contenait ni le résultat sur 𝔽₂, ni la monotonie. En revanche, le **dossier de littérature du cycle** (§ 3.1) avait déjà lu De Loera 2010 (théorème 2.1) et Li 2016 (théorème 1.6), et en avait déduit le degré un de Bayer sur 𝔽₂ pour tout G_{k,r}. Cela fonde l'objection 1.

## Contrôles refaits

Machine : macOS, arm64, Python 3.14.8, Lean 4.24.0. Mes programmes sont dans `07_EXPERIMENTS/CYC-0087/auditeur/`, bibliothèque standard, code écrit à neuf sauf mention.

| Contrôle | Résultat | Temps |
|---|---|---|
| Empreinte de la cible `cible.lean.txt` | bb8d8f682d747db916e802c28f821587b2e58706e04af897a78b04223f207e9e : égale à l'attendu et au champ `sha256_cible` du reçu | — |
| Empreinte de la source `Certificat.lean` | b1e28526a8eae3b9271b9e3cde2cf92b7aa474adcc325d7f9a0431b4734513d4 : égale au champ `sha256` du reçu et à `formalisation.md` | — |
| Empreinte du binaire Lean | 9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437 : égale à `sha256_binaire` ; version « 4.24.0, arm64-apple-darwin23.6.0, commit 797c613eb9b6 » égale au reçu | — |
| Compilation `lean -DwarningAsError=true Certificat.lean` | code 0 ; seule sortie : `'Cyc87.majorant_F2' depends on axioms: [propext, Classical.choice, Quot.sound]` | 6,0 s réel |
| Recherche d'interdits (`sorry`, `admit`, `native_decide`, `decide +kernel`, `axiom`, `import`, `set_option`, `implemented_by`, `extern`, `unsafe`, `opaque`, `notation`, `macro`, `instance`) | aucune occurrence ; seule ligne avec « axioms » : le `#print axioms` final | — |
| Type de `majorant_F2` comparé au texte de la cible | identique, au saut de ligne final près | — |
| Correspondance reproduite (fichier temporaire : source, puis `def PnpCibleAudit : Prop :=` cible, puis `theorem PnpCorrAudit : PnpCibleAudit := @Cyc87.majorant_F2`) | code 0 ; mêmes trois axiomes | ≈ 6 s |
| Contrôle négatif de la correspondance (cible modifiée : `+ 1` remplacé par `+ 3` dans le membre de droite) | refusé : « Type mismatch » | — |
| Reçu `labo.py lire CYC-0087 journal-lean` | déclaration `Cyc87.majorant_F2`, axiomes {Classical.choice, Quot.sound, propext}, correspondance `PnpCorrespondance` acceptée ; conforme | — |
| Rejeu `redacteur/certificat_lean.py 6 6` | 36 couples, tous vrais (conditions de la cible, identité sur ℤ, degré 3, mod 2 = 1) ; n pair 4, 6, 8 : identité vraie ; « TOUT VRAI » | 0,44 s |
| Rejeu, sur ℚ, `C/ns_degre.py 2 1 0 5` | G_{2,1}, ℚ exact : degré 4 non (312 orbites, rang 289), degré 5 oui (829, rang 823) ; identique à la sortie du rédacteur hors lignes de temps | 0,6 s |
| `auditeur/audit_cyc87.py` (point 1) : codage des arêtes | la condition d'adjacence de la cible, recopiée littéralement, donne exactement les (2k + 1)(2r + 2) arêtes de M_r(C_{2k+1}) pour 1 ≤ k, r ≤ 6 ; aucune boucle ; aucun indice hors des sommets accepté ; relation symétrique ; codage des sommets bijectif sur {0, …, (r + 1)(2k + 1)} | inclus |
| Point 2 : certificat exporté G_{2,1} (575 termes) | relu ligne à ligne, conditions recodées, développement exact avec mes propres polynômes : somme = 2T(C₀) − 5, réduction mod 2 = 1, étiquettes {0, 1} seulement (S et A), degré des termes ≤ 3 | inclus |
| Point 3 : homomorphismes | C_{2k+1} → C_{2k'+1} et G_{k,r} → G_{k',r} pour 1 ≤ k' ≤ k ≤ 6, r ≤ 6 ; repli G_{k,r} → G_{k,r−2} pour k ≤ 6, 3 ≤ r ≤ 8 ; le certificat de degré 3 de G_{k,r} poussé par le repli reste valide pour G_{k,r−2} (conditions de la cible, somme 2T(C₀) − n, mod 2 = 1) pour (k, r) = (2, 3), (3, 4), (2, 5), (4, 4), (1, 3) | inclus |
| `auditeur/hom_recherche.py` : recherche d'un homomorphisme G_{k,r} → G_{k,r−1} | existe, témoin revérifié : G_{1,2} → G_{1,1}, G_{2,2} → G_{2,1}, G_{2,3} → G_{2,2}, G_{3,2} → G_{3,1} ; indécidé au plafond de 5 000 000 nœuds : G_{3,3} → G_{3,2}, G_{2,4} → G_{2,3}, G_{3,4} → G_{3,3}, G_{4,4} → G_{4,3}, G_{4,3} → G_{4,2} | < 3 min |
| Point 4 : degré NS par mon propre solveur (colorations partielles propres, quotient par B, U et A, élimination exacte, sans symétrie) | G_{1,1} : 3 sur 𝔽₂, 4 sur 𝔽₃, **4 sur ℚ** (fractions) ; G_{2,1} : 3 sur 𝔽₂ ; G_{3,2} : 3 sur 𝔽₂ (degré 2 : rang 1 177 sur 2 020 colonnes, non ; degré 3 : oui). Concorde avec le tableau du § 4 | 80 s en tout |
| G_{2,1} sur ℚ par mon solveur (fractions exactes, sans symétrie), degré 4 | **aucune réfutation** (15 424 colonnes, rang 14 701) : d_NS^ℚ(G_{2,1}) ≥ 5, retrouvé de façon indépendante. Degré 5 arrêté volontairement : la réfutation de degré 5 est déjà vérifiée par développement d'un certificat explicite (16 429 termes) et par les rangs de B et C | 714 s |
| Recherche d'homomorphisme dans `audit_cyc87.py` (point 3c, ordre en largeur, plafond 3 000 000) | mêmes témoins pour G_{1,2}, G_{2,2}, G_{1,3} ; G_{2,3} → G_{2,2} indécidé à ce plafond, puis trouvé par `hom_recherche.py` (filtrage des domaines) | 2 s |

**Mon solveur.** Il calcule si 1 ∈ I_d par l'image de I_d dans l'espace des colorations partielles propres de taille ≤ d. Le passage est exact : tout monôme m de degré ≤ d diffère de sa réduction (forme multilinéaire, nulle si deux couleurs sur un sommet ou une arête monochrome) d'un élément de I_d (lemme 0, axiomes U et A) ; les produits μ·B, μ·U, μ·A ont une image nulle ; il reste les lignes Σ_a [μ ∪ {v : a}] − [μ], pour |μ| ≤ d − 1 et v hors de μ. C'est la même mesure du degré que l'énoncé (deg(g_p·p) ≤ d).

## Correspondance entre la cible et l'énoncé du majorant

Énoncé français (théorème 1, partie majorant) : pour tous k, r ≥ 1 et tout corps F de caractéristique 2, d_NS^F(G_{k,r}) ≤ 3, au codage booléen (B), (S), (U), (A) de l'énoncé figé.

| Point | Cible | Jugement |
|---|---|---|
| Quantificateurs | ∀ k r, 1 ≤ k → 1 ≤ r → ∃ cert, (∀ t ∈ cert, conditions) ∧ ∀ x, somme = membre de droite | Le certificat précède x : c'est une identité uniforme, pas un témoin point par point. Les hypothèses k, r ≥ 1 sont celles de l'énoncé. Conforme. |
| Domaine | x : Nat → Fin 3 → Int, quelconque | Toutes les valeurs entières, pas seulement 0 et 1. C'est ce qui permet le pas vers ℤ[x]. Conforme. |
| Sommets | (v, i) ↦ i(2k + 1) + v, z ↦ (r + 1)(2k + 1) | Bijectif sur {0, …, (r + 1)(2k + 1)} (point 1 de mon programme). |
| Couleurs | Fin 3, a + 1 modulo 3 | Couleurs 1, 2, 3 de l'énoncé renommées 0, 1, 2. Sans effet. |
| Axiomes | étiquette 0 : S_u ; 1 : x_{u,a}x_{v,a} avec la condition d'adjacence ; 2 : x_{u,a}x_{u,b}, a ≠ b ; 3 : x_{u,a}² − x_{u,a} ; étiquette ≤ 3 imposée ; u < N pour toutes, v < N pour 1 | Ce sont exactement (S), (A), (U), (B). L'énoncé écrit (U) pour a < b ; a ≠ b donne les mêmes polynômes. Les arêtes codées sont celles de M_r(C_{2k+1}) (point 1). |
| Degré | longueur(m) + (1 si S, 2 sinon) ≤ 3 | deg(m·p) ≤ longueur(m) + deg p. Pour g_p = Σ des c·m d'un même axiome, deg(g_p·p) ≤ 3. Conforme à « deg(g_p·p) ≤ d ». |
| Monômes | sommets des monômes non bornés par N | Sans effet : une variable hors des sommets se remplace par 0 après réduction, ce qui ne touche ni les axiomes ni le degré. Le certificat du rédacteur n'en emploie d'ailleurs aucune. |
| Membre de droite | 2·Σ_{v<2k+1} Σ_a x_{v,a}x_{v+1 mod n, a+1} − (2k + 1) | C'est 2T(C₀) − (2k + 1), sur les sommets du niveau 0 codés 0, …, 2k. Conforme à la proposition 1.8. |
| Pas hors de Lean | (1) La cible donne Σ c·m·p = 2T(C₀) − n en tout point de ℤ^m, m fini (prolonger x par 0 ailleurs). Un polynôme de ℤ[x₁, …, x_m] nul sur ℤ^m est nul, car ℤ est intègre et infini (récurrence sur le nombre de variables). D'où l'égalité dans ℤ[x]. (2) La réduction ℤ[x] → 𝔽₂[x] est un morphisme d'anneaux ; elle envoie chaque axiome entier sur l'axiome de même nom, et le membre de droite sur −(2k + 1) ≡ 1. (3) 𝔽₂ ⊂ F pour tout corps de caractéristique 2. | Juste, et documenté deux fois (`cible-explication.md`, `formalisation.md` § 3). L'imparité de n ne sert qu'en (2) ; pour n pair, la réduction donne 0 et ne réfute rien, ce qui est cohérent (contrôle n = 4, 6, 8). |
| Ce que la cible ne dit pas | minorant ; d_PC ; autres corps | Déclaré par la cible-explication. d_PC ≤ d_NS est l'inégalité standard de l'énoncé. |

Je n'ai trouvé aucune hypothèse omise ni aucune partie de la conclusion oubliée. La cible n'admet pas de lecture plus faible que l'énoncé : toute liste qui la satisfait est, par définition, une réfutation de degré ≤ 3 à coefficients entiers.

## Les objections du contradicteur, une à une

| Objection | Rapprochement avec les expériences et mes contrôles | Verdict |
|---|---|---|
| 1 · Antériorité sur 𝔽₂ | Page « abs » d'arXiv:1503.04680 lue : Li, Lowenstein et Omar donnent une caractérisation combinatoire des graphes que NulLA certifie non 3-coloriables à sa première itération, sur GF(2), pour le système polynomial de De Loera et coauteurs `[résumé seulement]`. Le dossier de littérature du cycle (§ 3.1, `[lu]`) avait déjà tiré de De Loera 2010, théorème 2.1, le degré un de Bayer sur 𝔽₂ pour tout G_{k,r}, par la quadrangulation projective, et un transport vers le codage booléen en degré constant. La page « abs » d'arXiv:0801.3788 ne mentionne pas les graphes de Mycielski ; le dossier dit les avoir lus dans le texte (Mycielski classiques, pas M_r(C_{2k+1})). | **Fondée, à lever** par une récriture. Elle ne change aucun statut de vérité : le théorème 1 est prouvé de façon autonome. Elle change la revendication de nouveauté (§ 5 « Ce qui est neuf », § 10) : sur 𝔽₂, le degré borné est une déduction directe de De Loera 2010 et de Youngs 1996, au codage de Bayer. Ce qui est propre au cycle : le codage booléen, la valeur exacte 3 avec le minorant du lemme 1.1 pour tout graphe, le certificat entier explicite de n(54r + 61) termes n'employant que (S) et (A), et sa forme Lean. Ajouter Li 2016 au § 10. Corriger aussi la liste d'auteurs de Gujgiczer 2023 (il manque Rohini S, d'après la page « abs »). |
| 1 bis · « Contraste démontré » | Ma déduction de monotonie donne d_NS^ℚ ≥ 5 pour tous k ≥ 2, r ≥ 1 (section suivante). | Le mot « démontré » est **justifié a posteriori** pour un écart constant (3 contre au moins 5), si la déduction est reprise. Il ne l'est pas comme contraste de croissance. À récrire dans ce sens. |
| 2 · Monotonie par homomorphisme | Vérifiée à la main (ci-dessous) et par programme (points 3a, 3b, 3b' ; `contradicteur/controles.py`, point 3, rejoué par le contradicteur). | **Fondée, à lever**, et elle **change des statuts** : réponse à la question 3, forme de L(d), minorant sur ℚ (section suivante). |
| 3 · Libellé de la proposition 2.4, point 2 | `colonne_k.py` (lecture à rebours) rejoué par le rédacteur et le contradicteur : vrai pour r ≤ 6, n = 3, 5, 7. | Fondée, mineure, **à lever** par la phrase proposée. Aucun statut ne change. |
| 4 · T_r et d_loc non définis | `dloc.py`, sorties `dloc_r3.txt` et `dloc_r3_inverse.txt` : pour r = 3, les deux classes de bipartition (au retournement global près) refusent le degré 5, le choix par défaut accepte 6. | Fondée, **à lever**. Avec d_loc défini comme minimum sur les bipartitions, d_loc^{𝔽₃}(3) = 6 reste juste. |
| 5 · Obstruction 3-adique | — | Fondée, **à lever** par la phrase proposée. |
| 6 · Statuts de trois valeurs | Tableau du § 4 et § 2.3 : D_col(4) = 8 n'est calculé que modulo 1 000 003 ; d_PC^ℚ(G_{3,2}) = 4 n'a qu'un minorant substitut. | Fondée, **à lever** : écrire « r + 4 atteint pour r = 3 (exact) ; pour r = 4, modulo p seulement » et « d_PC^ℚ(G_{3,2}) ≤ 4 (démontré), = 4 modulo p ». |
| 7 · Hypothèse de corps du lemme 2.5 | Lemme 2.3 (valeurs de K : multiples impairs de 3, |K| ≤ 2r + 3) rejoué par `colonne_k.py`. | Fondée, **à lever** (garantie perdue, pas une faute). |

### La monotonie, vérifiée, et ce qu'elle change

**Lemme (monotonie).** Si φ : G → H est un homomorphisme de graphes, alors d^F(H) ≤ d^F(G), pour NS et pour PC, sur tout corps. *Preuve.* La substitution σ : x_{v,a} ↦ x_{φ(v),a} est un morphisme d'anneaux qui ne fait pas croître le degré. Elle envoie (B), (S), (U) de G sur (B), (S), (U) de H, et x_{u,a}x_{v,a} (uv arête) sur x_{φu,a}x_{φv,a}, axiome (A) de H puisque φu φv est une arête. Une réfutation Σ g_p·p = 1 devient Σ σ(g_p)·σ(p) = 1, de même degré au plus. En PC, chaque règle est transportée ligne à ligne. ∎ [vérifié]

**Trois familles d'homomorphismes.**
1. *En k* (contradicteur) : C_{2k+1} → C_{2k'+1} pour k ≥ k', et M_r est fonctoriel ((v, i) ↦ (φ(v), i), z ↦ z), d'où G_{k,r} → G_{k',r}. [vérifié, k ≤ 6]
2. *Repli de deux niveaux* (auditeur) : pour r ≥ 3, ψ(v, i) = (v, i) si i ≤ r − 2, ψ(v, r − 1) = (v, r − 3), ψ(v, r) = (v, r − 2), ψ(z) = z définit G_{k,r} → G_{k,r−2}. Les arêtes croisées entre les niveaux r − 2 et r − 1 vont entre r − 3 et r − 2 ; celles entre r − 1 et r vont entre r − 3 et r − 2 ; z(v, r) va sur z(v, r − 2). [démontré ici ; vérifié pour k ≤ 6, r ≤ 8, avec transport de certificats] Cette construction est élémentaire et sans doute connue ; je ne l'ai pas sourcée.
3. *Un niveau, petits cas* (auditeur, calcul) : G_{1,2} → G_{1,1}, G_{2,2} → G_{2,1}, G_{2,3} → G_{2,2}, G_{3,2} → G_{3,1}. Témoins revérifiés arête par arête. Les autres cas testés restent indécidés au plafond.

**Conséquences** (déductions de l'auditeur, chacune en deux lignes à partir des trois familles) :
- *(i) Croissance en k et en r par pas de 2.* d^F(G_{k,r}) croît avec k à r fixé, et avec r de deux en deux à k fixé.
- *(ii) La diagonale croît par pas de 2.* G_{k+2,k+1} → G_{k,k+1} → G_{k,k−1}, donc d^F(G_{k,k−1}) ≤ d^F(G_{k+2,k+1}). Chaque sous-suite de même parité de k est croissante.
- *(iii) Question 1 sur ℚ ⇔ D_r → ∞.* Posons D_r = lim_k d_NS^ℚ(G_{k,r}), qui existe et vaut au plus r + 5 (suite croissante bornée). Si d_NS^ℚ(G_{k,k−1}) → ∞, alors D_{k−1} ≥ d_NS^ℚ(G_{k,k−1}) → ∞. Si D_r → ∞, alors pour k ≥ k_r (rang où D_r est atteint) et k − 1 ≥ r de même parité, G_{k,k−1} → G_{k,r} → G_{k_r,r}, donc la diagonale dépasse D_r. Le lemme L(d) se récrit donc : « pour tout d, il existe r tel que G_{k,r} ait un design de degré d pour tout k assez grand ».
- *(iv) Question 3 ⇔ question 1, à un décalage près.* Si d^F(G_{k,k−1}) ≥ f(k), alors pour tout r ≥ k − 1 : si r ≡ k − 1 (mod 2), G_{k,r} → G_{k,k−1} donne f(k) ; sinon r ≥ k et G_{k,r} → G_{k,k} → G_{k−1,k} → G_{k−1,k−2} donne f(k − 1) (k ≥ 3). Donc d^F(G_{k,r}) ≥ min(f(k), f(k − 1)). La réponse du § 5 (« une minoration valable pour tout r ≥ k − 1 n'est pas exclue ; aucune n'est démontrée ») reste vraie, mais la question 3 n'est plus une question séparée. La phrase « A n'a pas d'homomorphisme G_{k,r} → G_{k,k−1} » est à remplacer : il en existe un dès que r ≡ k − 1 (mod 2).
- *(v) Un minorant uniforme sur ℚ et sur 𝔽₃.* Pour k ≥ 2 : si r est impair, G_{k,r} → G_{k,1} → G_{2,1} ; si r est pair, G_{k,r} → G_{k,2} → G_{2,2} → G_{2,1}. Avec d^ℚ(G_{2,1}) = d^{𝔽₃}(G_{2,1}) = 5 (rang exact ; solveurs de B et de C, et le mien sur ℚ sans symétrie, qui refuse le degré 4), **d_NS^ℚ(G_{k,r}) ≥ 5 et d_NS^{𝔽₃}(G_{k,r}) ≥ 5 pour tous k ≥ 2, r ≥ 1.** De même, d^ℚ(G_{1,r}) ≥ 4 pour tout r. Avec le théorème 2 (b) : **d_NS^ℚ(G_{k,1}) = d_NS^ℚ(G_{k,2}) = 5 pour tout k ≥ 2.** Sur la diagonale : 5 ≤ d_NS^ℚ(G_{k,k−1}) ≤ k + 4 pour k ≥ 4, et = 5 pour k = 2, 3. Sur 𝔽₃ : 5 ≤ d_NS^{𝔽₃}(G_{k,1}) ≤ 6 pour tout k ≥ 2.
- *(vi) Les substituts se propagent aussi.* Si « G_{4,3} ≥ 6 » (modulo deux premiers) devenait exact sur ℚ, il vaudrait pour tous les G_{k,r} avec k ≥ 4 et r ≥ 3 impair, donc pour la diagonale aux k pairs ≥ 4. Le premier test de la suite devient « D_3 ≥ 6 ? », que G_{4,3} suffit à trancher.
- *(vii) PC.* Le même transport vaut, mais d_PC^ℚ(G_{2,1}) = 3 : aucun minorant au-delà de 3 n'en sort.

Ces déductions n'ont pas été relues par un tiers. Je les donne comme matière pour la version suivante de la démonstration, au statut « démontré + calcul fini, à relire », et non comme un résultat validé par cet audit.

## Réserves restantes

Aucune n'atteint la preuve du majorant sur 𝔽₂.

1. **Nouveauté sur 𝔽₂** (objection 1) : récrire le § 5 et le § 10 comme indiqué ; citer Li 2016 ; corriger les auteurs de Gujgiczer 2023. La fiche durable du cycle ne doit pas présenter le degré borné sur 𝔽₂ comme neuf.
2. **Monotonie absente** (objection 2 et section précédente) : les réponses aux questions 1 et 3 sur ℚ, le lemme L(d) et le § 8 sont à récrire. Le minorant sur ℚ passe de 3 à 5 pour k ≥ 2, sous réserve de relecture de la déduction (v).
3. **Objections 3 à 7** : corrections de rédaction et de statut, sans effet sur les niveaux.
4. **Valeur d_loc^{𝔽₃}(3) = 6** : un seul calcul de rang (687 s), non rejoué par le contradicteur ni par moi, certificat non extrait. La borne d_NS^{𝔽₃}(G_{k,3}) ≤ 11 repose sur ce seul calcul.
5. **Colonne 𝔽_{1000003}** : ce sont des valeurs exactes pour ce corps, pas pour ℚ. Le texte le dit ; le gras de « d_PC^ℚ(G_{3,2}) = 4 » est à retirer (objection 6).
6. **Le pas hors de Lean** est standard et écrit, mais il n'est pas formalisé (pas de théorie des polynômes sans Mathlib). Cela ne bloque pas le niveau 4 selon les règles : la cible est la proposition figée, et l'auditeur contrôle ce pas.

## Niveau par partie

| Partie | Niveau | Motif |
|---|---|---|
| **Majorant sur 𝔽₂** : d_NS^F(G_{k,r}) ≤ 3 pour tous k, r ≥ 1, F de caractéristique 2 (donc d_PC ≤ 3) | **4** | Proposition 1.8 démontrée, critiquée ; cible figée (bb8d8f68…7e9e) ; Lean 4.24.0 accepte `Cyc87.majorant_F2` avec propext, Classical.choice et Quot.sound ; reçu du registre conforme ; correspondance établie ci-dessus ; codage des arêtes contrôlé indépendamment ; pas hors de Lean juste et documenté. La réserve d'antériorité porte sur la nouveauté, pas sur la preuve. |
| **Minorant 3** (lemme 1.1, corollaires 1.2 et 1.3 ; tout graphe, tout corps) | **3** | Preuve complète, refaite par le contradicteur, contrôlée aléatoirement sur quatre corps ; mon solveur confirme l'échec du degré 2 sur G_{1,1}, G_{2,1}, G_{3,2}. Non formalisé. |
| **Théorème 1 complet** (= 3 pour NS et PC, caractéristique 2) | **3** | Majorant au niveau 4, minorant au niveau 3 : l'égalité prend le plus faible. |
| **Théorème 2 (a)** (composition) | **3** | Preuve courte et juste ; contrôlée par `colonne_k.py`. |
| **Théorème 2 (b)** (≤ 5 pour r ≤ 2, caractéristique ≠ 2, 3) | **3** | Démontré + calcul fini : certificats entiers de K² − 9 imprimés et vérifiés par développement, rejoués par le contradicteur. Fait fini établi exhaustivement. |
| **Théorème 2 (c)** (min(2k + 4, r + 5) ; PC min(2k + 3, r + 4)) | **3** | Lemme 2.5 juste ; hypothèse de corps à élargir (objection 7). |
| **Proposition 2.6** (≤ 4r + 7 sur tout corps ; 6 et 8 pour r = 1, 2) | **3** | Preuve générale juste ; certificats entiers composés et vérifiés dans ℤ[x]. |
| Proposition 2.6, cas r = 3 sur 𝔽₃ (d_loc = 6, borne 11) | **2** | Un seul calcul de rang, non rejoué, certificat non extrait (réserve 4). |
| **Proposition 3.1** (obstruction 2-adique, et p-adique en général) | **3** | Preuve courte, juste, générale. |
| **Lemme L(d)** | **1** (ouvert, piste argumentée) | La forme est à récrire avec D_r (conséquence iii). Ses contraintes « nécessairement » restent justes. |
| **Tableau des petits cas**, valeurs exactes (𝔽₂ partout ; 𝔽₃ : G_{1,1}, G_{2,1}, G_{3,1}, G_{4,1}, G_{2,2}, G_{3,2} ; ℚ : G_{1,1}, G_{2,1}, G_{3,2}) | **3** (faits finis) | Rangs exacts par deux solveurs écrits séparément (B, C), rejoués par le rédacteur ; G_{1,1} sur 𝔽₂, 𝔽₃ et ℚ, G_{2,1} et G_{3,2} sur 𝔽₂, et le minorant d^ℚ(G_{2,1}) ≥ 5, retrouvés par mon solveur sans symétrie. La réduction par orbites emploie des groupes d'ordre inversible (contrôlé par le contradicteur). |
| Tableau, colonne 𝔽_{1000003} et « G_{4,3} ≥ 6 » | exact pour 𝔽_p ; **pour ℚ : indice seulement** (1) | Un calcul modulo p ne prouve rien sur ℚ, ni dans un sens ni dans l'autre. |
| Déductions de l'auditeur (monotonie, repli, minorant 5 sur ℚ) | proposé **2**, à relire | Démonstrations écrites ici, vérifiées par programme ; pas de relecture séparée. |

## Références

| Clé | Œuvre | Usage dans cet audit | Lecture |
|---|---|---|---|
| De Loera 2010 | De Loera, Hillar, Malkin et Omar, *Recognizing graph theoretic properties with polynomial ideals*, Electronic Journal of Combinatorics 17 (2010), R114, arXiv:1002.4435 | antériorité sur 𝔽₂ (théorème 2.1) | non lu ; d'après le dossier de littérature `[lu]` |
| Li 2016 | Li, Lowenstein et Omar, *Low degree Nullstellensatz certificates for 3-colorability*, arXiv:1503.04680 (v1, 16 mars 2015) ; Electronic Journal of Combinatorics 23 (1), 2016 | antériorité sur GF(2) | page « abs » lue `[résumé seulement]` |
| De Loera 2008 | De Loera, Lee, Malkin et Margulies, *Hilbert's Nullstellensatz and an algorithm for proving combinatorial infeasibility*, ISSAC 2008, arXiv:0801.3788 | essais NulLA sur 𝔽₂ | page « abs » lue `[résumé seulement]` ; la mention des graphes de Mycielski vient du dossier |
| Youngs 1996 | Youngs, *4-chromatic projective graphs*, Journal of Graph Theory 21 (1996) | quadrangulation projective | non lu ; d'après le dossier |
| Gujgiczer 2023 | Gujgiczer, Naserasr, Rohini S et Taruni, *Winding number and circular 4-coloring of signed graphs*, arXiv:2307.04652 | auteurs à corriger dans la démonstration | page « abs » lue `[résumé seulement]` |
| Buss 2001 | Buss, Grigoriev, Impagliazzo et Pitassi, *Linear gaps between degrees for the polynomial calculus modulo distinct primes* | objection 1 bis (écarts de degré selon la caractéristique) | non lu ; d'après la critique |

Programmes de l'auditeur : `07_EXPERIMENTS/CYC-0087/auditeur/audit_cyc87.py` (SHA-256 1ee70ae68b4d0fd9a341d1246350e90b8f97a15ffe28c3b8a36c2867ee6ef4b8) et `07_EXPERIMENTS/CYC-0087/auditeur/hom_recherche.py` (SHA-256 fab3096569558905019c969ad4548428c841a1766e83983f0d94b9167a96a276), sorties dans `auditeur/sorties/`. Fichiers de correspondance temporaires dans le dossier de session (`scratchpad/audit87/Corr.lean`, `CorrNeg.lean`), non conservés.

Source — OK. Aucun verdict ne repose sur un théorème extérieur : le théorème 1 se prouve de façon autonome (le Fait admis ne sert plus), et De Loera 2010 n'est qu'un contrôle croisé, cité sous ses vraies hypothèses (codage de Bayer, 𝔽₂) ; la revendication de nouveauté sur 𝔽₂ est à récrire et Li 2016 (arXiv:1503.04680, page « abs » lue) à citer, réserve 1, sans effet sur la validité.
Logique — OK. Lemme 1.1, corollaires 1.2 et 1.3, lemmes 1.4 à 1.7, proposition 1.8, lemme 2.1, proposition 2.4, théorème 2, lemme 2.5, proposition 2.6 et proposition 3.1 conservent leurs quantificateurs ; le passage « identité entière ⇒ réfutation sur 𝔽₂ » est juste ; les réponses aux questions 1 et 3 sur ℚ sont vraies mais incomplètes faute de la monotonie (réserve 2).
Hypothèses — OK. Codage booléen figé respecté, degré mesuré par deg(g_p·p), domaine k, r ≥ 1 ; le certificat n'emploie que (S) et (A) ; l'imparité de n ne sert qu'à la réduction modulo 2 ; les hypothèses de corps de chaque énoncé sont explicites (élargissement possible, objection 7) ; rien n'est affirmé sur P contre NP.
Contre-exemple — OK. Critique indépendante faite ; cas limites attaqués (k = 1 avec triangles, r = 1, n pair qui donne 0 modulo 2, orientation opposée, arête fictive refusée) ; codage des arêtes et certificat exporté refaits par un programme indépendant ; valeurs exactes de G_{1,1} (𝔽₂, 𝔽₃, ℚ), G_{2,1} et G_{3,2} (𝔽₂), ainsi que d_NS^ℚ(G_{2,1}) ≥ 5 (degré 4 refusé, fractions exactes), retrouvées par un solveur écrit à neuf ; homomorphismes vérifiés arête par arête.
Formalisation — OK. Lean 4.24.0 (commit 797c613eb9b6, binaire 9544be237d91…b437) accepte `Certificat.lean` (SHA-256 b1e28526a8eae3b9271b9e3cde2cf92b7aa474adcc325d7f9a0431b4734513d4) avec `-DwarningAsError=true`, code 0, en 6 s ; `Cyc87.majorant_F2` dépend de propext, Classical.choice et Quot.sound seulement ; aucun sorry, admit, native_decide, axiom, import ni set_option ; sortie et empreintes égales au reçu du registre.
Correspondance — OK. Cible relue de SHA-256 bb8d8f682d747db916e802c28f821587b2e58706e04af897a78b04223f207e9e, égale au type de `Cyc87.majorant_F2` (compilation séparée acceptée, cible altérée refusée) ; ordre ∀ k r ≥ 1, ∃ certificat, ∀ x entier ; sommets (v, i) ↦ i(2k + 1) + v et z ↦ (r + 1)(2k + 1), arêtes égales à M_r(C_{2k+1}) pour k, r ≤ 6 par programme indépendant ; axiomes (S), (A), (U), (B) ; degré longueur + deg ≤ 3 ; membre de droite 2T(C₀) − (2k + 1) ; pas hors de Lean (ℤ^m ⇒ ℤ[x] ⇒ réduction modulo 2 égale à 1, puis tout corps de caractéristique 2) juste et documenté.
