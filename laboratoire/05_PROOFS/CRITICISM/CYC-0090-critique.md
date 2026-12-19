# CYC-0090 · Critique de la démonstration (contradicteur, phase 7)

Contradicteur (agent Claude Opus, contexte neuf), 7 décembre 2026. Je n'ai écrit ni les explorations, ni la démonstration, ni l'expérience. Lu : l'[énoncé figé](../../01_PROBLEM/cycle-0090/spec.md) et la [démonstration candidate](../DRAFTS/CYC-0090.md) en entier ; les programmes et sorties du rédacteur (`laboratoire/07_EXPERIMENTS/CYC-0090/redaction/`), en lecture seule. Je n'ai pas lu le rapport d'expérience de la phase 6 ni son dossier. Mes programmes sont neufs, en Python 3.14.8, bibliothèque standard, arithmétique exacte : `laboratoire/07_EXPERIMENTS/CYC-0090/critique/` (noté `cri/` ci-dessous). Ils n'importent le code du rédacteur qu'à deux endroits, signalés, pour comparer ses ensembles aux miens ou pour faire recertifier un de mes témoins par un second programme.

## Questions et réponses

**La démonstration contient-elle une faille qui invalide un de ses résultats ?** Non. Aucune objection bloquante. Je relève deux objections à corriger : une phrase manque dans l'argument des rôles (les trois restrictions doivent être deux à deux non proportionnelles avant d'appliquer la classification), et la portée de la section 11 est trop large dans une phrase. S'y ajoutent quatre objections de forme. La classification des écritures à trois termes de C₂ ⊗ C₂, pivot de la preuve principale, a été refaite ici par une autre réduction, un autre premier et une autre énumération : même résultat, deux écritures.

**La conclusion « quatre termes » tient-elle quand les deux clauses partagent des variables ?** Cela dépend du partage. Pour deux clauses ternaires qui partagent une seule variable, avec le même signe, le rang reste 4. Je le prouve de deux façons : à la main à partir des propositions 3.1 et 3.2, et par un certificat de contraction indépendant de la classification. En revanche, trois termes suffisent dans trois cas : si les clauses partagent deux variables, si une clause binaire partage une variable avec une ternaire, ou si la variable commune a des signes opposés. L'inclusion-exclusion donne quatre termes dans les deux premiers cas et trois dans le dernier.

**Qu'est-ce qui reste sans contre-épreuve de ma part ?** La minoration R(3, 3) ≥ 5 (proposition 6.1). Je ne l'ai pas recalculée. Je n'ai pas non plus rejoué les programmes des explorateurs.

## Ce que le carnet savait déjà

Requêtes lancées le 7 décembre 2026, depuis la racine, pour le cas extérieur seulement (le reste de mon travail porte sur la démonstration seule) :
- par les mots, `python3 -B memoire.py mots "clause variable commune rang stabilisateur"` : une fiche, [la fiche de cadrage du blocage](../../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md) ;
- par le sens, `mots_sens.py … "deux clauses qui partagent une variable s'écrivent-elles en moins de termes stabilisateurs ?" -k 6` : la même fiche en tête (section « La porte : tenseur de clause et rang de stabilisateur »), puis des fiches sans rapport direct (composantes privées, règles et lampes communes, tore).

La section lue dit ceci : l'identité de paire est publiée (Laakkonen 2022b) ; le gain des clauses binaires vient de la phase, puisque « sans phase, quatre termes sont nécessaires (premier sondage) » ; la largeur trois était ouverte. Le carnet ne dit rien des clauses qui partagent des variables. Le contrôle 4 ci-dessous certifie le fait du sondage (indicatrices seules : rang 4 pour C₂ ⊗ C₂, avec des coefficients complexes).

## 1. Objections

### O1 · À corriger · Théorème 3.3, étape 1, et proposition 5.1 : la non-proportionnalité des restrictions n'est pas dite

*Passage visé.* Étape 1 du théorème 3.3 : « Par la proposition 3.1, aucune n'est nulle (sinon F aurait au plus deux termes) ; c'est donc une écriture de F à trois termes. Par la proposition 3.2, l'ensemble {T_j ∘ (id × φ_W)} est 𝒦₁ ou 𝒦₂. » Même renvoi dans la proposition 5.1 (« Comme dans l'étape 1 du théorème 3.3 »).

*Argument.* La proposition 3.2 classe les écritures à trois termes deux à deux non proportionnels : le programme ne parcourt que des triplets de termes normalisés distincts, et deux termes proportionnels donneraient une écriture plus courte. Pour appliquer la proposition à une copie, il faut donc savoir que deux termes de la grande écriture, distincts sur X × Y, ne se restreignent jamais à des multiples d'un même terme. Sinon, leurs coefficients s'ajoutent sur la copie, et l'ensemble restreint n'a que deux éléments, ou un seul. Les étapes 2 et 3 supposent aussi que j ↦ T_j|copie est une bijection sur les trois éléments de 𝒦₁ ou de 𝒦₂ : le multiensemble des valeurs en (0, 0) et l'unicité de l'indice j₁ en dépendent. La rédaction ne le dit pas.

*Ce qui la lève.* Une phrase. Si deux restrictions étaient proportionnelles, on les fusionnerait en un seul terme, et F aurait une écriture à au plus deux termes, ce qui contredit la proposition 3.1. Les trois restrictions sont donc non nulles et deux à deux non proportionnelles, donc linéairement indépendantes (sinon F serait dans un plan engendré par deux d'entre elles). Leurs coefficients sont alors uniques, et j ↦ T_j|copie est une bijection sur les éléments de 𝒦₁ ou de 𝒦₂. Le résultat ne change pas : la réparation n'utilise que la proposition 3.1, déjà démontrée. C'est exactement le cas « deux termes qui se restreignent au même terme, coefficients qui s'ajoutent » qu'on m'a demandé d'éprouver : il est exclu par la proposition 3.1, mais la rédaction doit le dire.

### O2 · À corriger · Section 11 (portée) : une phrase dépasse le résultat, et une hypothèse du comptage reste tacite

*Passages visés.* (1) « Le corollaire 3.4 dit plus : il suffit d'une clause de largeur ≥ 3 dans la paire pour perdre le gain. » (2) « Une écriture de R(k, m) termes permet de compter les solutions de « parités + t clauses de largeur k, groupées par m » avec R(k, m)^{t/m} sommes polynomiales. » (3) « Rien sur les clauses qui partagent des variables ».

*Argument.* (1) Le corollaire 3.4 porte sur des paires de clauses sans variable commune. Lue pour une paire quelconque, la phrase est fausse. La clause ternaire (a ∨ b ∨ c) et la clause binaire (c ∨ d), qui partagent c avec le même signe, s'écrivent en trois termes : (a ∨ b ∨ c)(c ∨ d) = 1 − 1[c = d = 0] − 1[a = b = c = 0, d = 1]. L'inclusion-exclusion en donne quatre (`cri/sortie_c3_A.txt`, identité S2 ; rang exactement 3 par contraction, `cri/sortie_c3_CD.txt`). De même, deux clauses ternaires qui partagent deux variables avec les mêmes signes s'écrivent en trois termes : (a ∨ b ∨ c)(b ∨ c ∨ d) = 1 − 1[b = c = 0] + 1[a = 1, b = c = 0, d = 1] (S3, rang exactement 3). Il y a là un gain de la méthode par paires sur l'inclusion-exclusion, avec une clause ternaire dans la paire. (2) Le compte R(k, m)^{t/m} suppose les t clauses réparties en groupes de m clauses deux à deux sans variable commune à l'intérieur de chaque groupe (les groupes, eux, peuvent partager des variables, car le produit de deux termes est nul ou élémentaire, lemme 1.3). Pour une formule 3-SAT quelconque, une telle répartition n'existe pas toujours. Cette hypothèse vient de l'énoncé, mais la section 11 la reprend sans la nommer. (3) La dernière puce est exacte pour la démonstration. Le cas extérieur (section 5) montre qu'on peut désormais en dire plus.

*Ce qui la lève.* Écrire « dans une paire sans variable commune » dans la phrase (1). Nommer l'hypothèse de (2). Remplacer (3) par le bilan du cas extérieur : même rang 4 pour deux clauses ternaires qui partagent une seule variable de même signe (proposition E1 ci-dessous) ; trois termes pour deux variables partagées, pour une clause binaire et une ternaire avec une variable partagée, ou pour une variable partagée de signes opposés (dans ce dernier cas, l'inclusion-exclusion en donne déjà trois).

### O3 · De forme · Section 9, ligne « Blocs disjoints » : « Sans blocs disjoints, aucune de ces trois réductions ne s'écrit »

C'est trop fort pour la restriction. Si deux clauses ternaires partagent une seule variable c, avec le même signe, la restriction à l'hyperplan {c = 0} donne exactement C₂ ⊗ C₂. L'argument se prolonge alors, autrement qu'en recollant des copies (proposition E1). Il faudrait écrire : « sans blocs disjoints, la restriction aux copies X × W et la factorisation des contractions ne s'écrivent plus telles quelles ; pour une seule variable partagée, la restriction à un hyperplan suffit (cas extérieur) ».

### O4 · De forme · Section 6, remarque finale, et question 4 de l'énoncé

La remarque « la voie des rôles ne donne que cela (section 9) » renvoie à une section qui n'en parle pas : la section 9 est le tableau des hypothèses. Or l'énoncé demande explicitement : « Si l'on prouve R(3, 2) = 4, dire ce que la preuve donne pour m = 3 ». La démonstration y répond en une ligne : par restriction, la preuve donne seulement R(3, 3) ≥ 4. La minoration 5 vient d'un autre calcul. Il faudrait le dire dans le tableau de la section 7 (point 4), et dire pourquoi l'argument des rôles ne va pas plus loin. Il identifie trois termes par copie de C₂ ⊗ C₂ ; pour exclure une écriture à quatre termes de C₃^{⊗3}, il faudrait la liste des écritures à quatre termes de C₂ ⊗ C₂ ⊗ C₂ ou de C₂ ⊗ C₂, que personne n'a calculée.

### O5 · De forme · Section 3.2, contre-épreuve (2), et théorème 4.1, témoins positifs : le test des écritures plantées est faible

Dans `redaction/controles_3bits.py`, une écriture plantée compte comme « retrouvée » si le triplet est trouvé, mais aussi si une paire quelconque de ses termes ou un seul terme suffit à écrire la cible (`trouve = frozenset(js) in triplets or any(...) or bool(r1)`). De plus, les vecteurs plantés sont tirés modulo P, sans être des combinaisons à coefficients entiers de Gauss, et le lemme 1.7 ne s'y applique donc pas. Le témoin reste probant en pratique : les six triplets sont retrouvés, puisqu'une somme aléatoire de trois termes n'a presque jamais d'écriture plus courte. Mais le critère affiché est plus lâche que celui qu'on annonce. Aucune preuve n'en dépend. Le corriger demande de tester `frozenset(js) in triplets` seul.

### O6 · De forme · Références et attribution

(M3) attribue une écriture à cinq termes à Laakkonen 2022b « d'après le livrable de littérature ; je n'ai pas comparé les termes ». La fiche de cadrage du carnet l'attribue aussi à Koch 2023. Avant la validation, la rédaction devrait citer l'endroit exact de la source, ou dire « écriture à cinq termes trouvée par les trois explorateurs ; une écriture publiée existe d'après le carnet ».

### Ce que j'ai attaqué sans trouver d'erreur

- **Proposition 3.1 (R(2, 2) ≥ 3 par les supports).** J'ai repris chaque cas. Supports de toutes tailles : 16, 8, 4, 2 et 1 sont couverts par le cas 1 (un support plein) et par les trois sous-cas du cas 2 (|A₂| ≤ 2, = 4, = 8). Supports égaux : A₂ = A₁ hyperplan est exclu par la réunion (8 < 9) ; A₁ = A₂ = espace relève du cas 1. Termes proportionnels : dans le cas 1, ψ serait constant, donc égal à κ sur P, ce qui est exclu. Coefficients nuls : exclus d'emblée, car F n'est pas multiple d'un terme (9 points). Les contraintes (i) et (ii) sont justes : en un point d'un seul support, F vaut c_j g_j ≠ 0. (F1) et (F2) sont justes. Dans le cas |A₂| = 8 non parallèle, N est bien l'intersection de deux hyperplans affines non parallèles, et l'argument de la somme de trois points de A₁ ∩ A₂ est juste. Dans le cas 1, la réduction à xᵀBy = 1 sur les 9 couples est juste, car Q₁ = Q₂ = 0 vient de l'unicité de la forme réduite, et la contradiction est juste.
- **Valeurs des deux classes et argument des rôles (théorème 3.3).** J'ai recalculé à la main les 18 valeurs du tableau de la section 3.3 : toutes sont justes. L'invariance par id × N, N ∈ GL(2, 2), est juste, car δ et v ne dépendent que de « u = 0 ». L'étape 2 est juste : les multiensembles {−1, ½, ½} et {1, −½, −½} diffèrent. L'étape 3 l'est aussi : un seul −½ en (x₀, 0) dans chaque type. Le passage « pour tout y » de l'étape 4 l'est également : tout y, y compris 0, est dans un plan linéaire W, et le signe de la tranche ne dépend que du type, qui est commun à toutes les copies. La seule lacune est O1.
- **Lemme 1.6.** Juste : c/κ réel par la valeur en 0, ℓ = 0 par la réalité, puis l'unicité de la forme réduite et le monôme x₁⋯x_k.
- **Lemme 1.4 et corollaire 1.5.** J'ai vérifié les trois cas : support d'un seul côté, projection injective, direction contenant e. Le sous-cas λ = 1 est juste : (1 + i)(−i) = 1 − i, et (−i)^b = i^{β₀} i^β (−1)^{β₀β} (−1)^{β ⊕ β₀}. Les contractions employées sont celles annoncées : sommes sur y₂, y₃ pour C₂ ⊗ C₃, et pour C₃^{⊗3}, multiplication par 1[x₃ = y₃ = 0] puis sommes, comme dans `redaction/controles_3bits.py`. Leurs valeurs (0, 3, 3, 3, 0, 4, 4, 4), (1, 2, 2, 4, 2, 4, 4, 8) et (3, 6, 6, 12, 4, 8, 8, 16) se recalculent à la main.
- **Lemmes 1.7 et 1.8.** Justes. P = 1 000 000 009 est premier et ≡ 1 (mod 4). L'argument par la norme de l'idéal est juste. Les bornes de Hadamard sont justes : 36 864, 38 400, 64 000 et 2 560 000, toutes inférieures à P. Dans le lemme 1.8, les hypothèses (pas d'écriture plus courte ; f, g₁, …, g_s indépendants) sont bien établies avant usage : « écritures à 2 termes : 0 » dans le même parcours pour s = 1 ; « rang > 3 » et « paires avec Ψ₃ ∈ ⟨g₁, g₂⟩ : 0 » pour s = 2. Si f était proportionnel à g₁, le programme s'arrêterait sur une erreur (« famille liée ») au lieu de continuer en silence.
- **Majorations.** Chaque terme de (M1) à (M4) est élémentaire au sens exact de l'énoncé : δ ⊗ 1, δ ⊗ δ, δ^{⊗3} et 1 sont des indicatrices de sous-espaces ; v ⊗ v = (−1)^{δ(x) + δ(y)}, avec δ(x) = (1 + x₁)(1 + x₂) de degré 2, a ℓ = 0 et q de degré 2. Les développements sont justes.
- **Cohérence entre la définition et l'ensemble énuméré.** Mon énumération est faite par un autre procédé : le paramétrage des supports affines (forme de Dehaene 2003), au lieu de la définition littérale. Elle donne pour n = 1 à 4 exactement les mêmes ensembles que `redaction/termes.py` : 6, 60, 1 080 et 36 720 termes, dont respectivement 2, 4, 8 et 16 termes de support réduit à un point (`cri/sortie_c1.txt`). La normalisation (valeur 1 au plus petit point du support) choisit un représentant par droite. Les scalaires sont absorbés.

## 2. Contre-épreuves indépendantes des étapes calculées

| Étape | Rédacteur | Contradicteur (`cri/`) | Résultat |
|---|---|---|---|
| Énumération des termes, n ≤ 4 | définition littérale, `termes.py` | paramétrage, `outils_c.py` ; comparaison des ensembles | égaux (`sortie_c1.txt`) |
| Proposition 3.2 (classification de C₂ ⊗ C₂) | premier terme parmi les 25 245 termes non nuls en p₀, sans symétrie, P = 10⁹ + 9, 1 104 s sur 8 processus | premier terme parmi les **957 représentants d'orbites de tous les termes** sous G d'ordre 72 (GL(2, 2)² et l'échange), puis fermeture par G ; P₂ = 998 244 353 ; revérification exacte dans ℚ(i) ; 57 s sur 6 processus (`c2_classification_orbites.py`) | 0 écriture à deux termes ; exactement 2 écritures à trois termes, 𝒦₁ et 𝒦₂ (`sortie_c2.txt`) |
| Théorème 4.1 (R(C₂ ⊗ (3, 4)) ≥ 4) | 1 080 termes, sans symétrie | mêmes 1 080 termes par paramétrage, P₂, autre code | rang 1 : 0 ; 2 termes : 0 ; 3 termes : 0 ; 6,3 s (`sortie_c1.txt`) |
| Proposition 5.2 ((1, 2)^{⊗3}) | idem | idem | 0, 0, 0 ; 6,5 s |
| Témoins C₂ ⊗ (1, 2) et C₂ ⊗ (3, −1) | 2 triplets chacun | idem | 2 triplets chacun, revérifiés en exact |
| Proposition 6.1 (R(3, 3) ≥ 5) | A et rédacteur | **non refait** | — |

La complétude de ma réduction se démontre ainsi. G fixe F et envoie termes sur termes (lemme 1.2 (a)). Toute écriture W contient un terme g. Il existe σ ∈ G qui envoie g sur le représentant de son orbite, et σ(W) est une écriture qui contient ce représentant. Elle est donc trouvée quand ce représentant sert de premier terme, et W est retrouvée par la fermeture. Le compte de 957 orbites est aussi celui de l'explorateur C (`explorateur-c/sortie_classe_2_2.txt`, cité par la démonstration). La méthode des collisions (lemme 1.8) est commune aux deux calculs : c'est le seul ingrédient partagé, et je l'ai vérifiée à la main.

## 3. Hypothèses de la construction réellement utilisées, et leur retrait

| Hypothèse | Étape où elle sert |
|---|---|
| H1. Blocs disjoints (f est un produit tensoriel) | Théorème 3.3, étape 1 (la copie X × W porte exactement C₂ ⊗ C₂) ; proposition 5.1 (neuf copies) ; factorisation des contractions Ψ, φ^{⊗3}, Ψ₃ |
| H2. Largeurs : j, k ≥ 2 et max(j, k) ≥ 3 | k ≥ 2 : couverture de Y par des plans W ; k ≥ 3 : lemme 1.6 à l'étape 4 ; seconde preuve : valeur 3 = 2² − 1 |
| H3. La clause vaut exactement 1 − δ (constante 1) | Proposition 3.2 (classification de cette cible précise) ; valeurs du tableau ; contraction (3, 4) |
| H4. q de degré ≤ 2 | Lemme 1.6 (moteur) ; lemme 1.4 (iii) ; cas 1 de la proposition 3.1 |
| H5. ℓ linéaire, lue comme entier | Lemmes 1.1 à 1.3 ; cas 1 de la proposition 3.1 ; lemme 1.6 (ℓ = 0 par la réalité) |
| H6. A affine | Proposition 3.1 tout entière ; proposition 5.1 (somme de trois points du support) |
| H7. Coefficients complexes, rang exact | Lemme 1.7 (décisions sur ℚ(i), donc sur ℂ) ; partout |
| Signes des littéraux | Aucune (translation), tant que les blocs sont disjoints |

### Retrait de H1 : les clauses partagent des variables

C'est le cas extérieur de la section 5. Bilan :

| Paire (variables a, b, c, d, e) | Inclusion-exclusion | Rang | Pièce |
|---|---|---|---|
| S1 : (a ∨ b ∨ c)(c ∨ d ∨ e), une variable commune, même signe | 4 | **4** | proposition E1 (à la main, à partir de 3.1 et 3.2) ; `sortie_c3_B.txt` ; certificat de contraction indépendant, `sortie_c3_CD.txt` et `sortie_c5.txt` |
| S1op : (a ∨ b ∨ c)(¬c ∨ d ∨ e), une variable commune, signes opposés | 3 (ensembles des zéros disjoints) | **3** | identité, `sortie_c3_A.txt` ; minoration par contraction, `sortie_c3_CD.txt` |
| S3 : (a ∨ b ∨ c)(b ∨ c ∨ d), deux variables communes, mêmes signes | 4 | **3** | identité 1 − 1[b = c = 0] + 1[a = 1, b = c = 0, d = 1] ; minoration par contraction |
| S2 : (a ∨ b ∨ c)(c ∨ d), ternaire et binaire, même signe | 4 | **3** | identité 1 − 1[c = d = 0] − 1[a = b = c = 0, d = 1] ; minoration par contraction |
| S2op : (a ∨ b ∨ c)(¬c ∨ d) | 3 | **3** | identité ; minoration par contraction |

La conclusion « quatre termes » s'étend donc au partage d'une seule variable de même signe. Elle tombe dès que le partage est plus fort ou qu'un signe s'oppose.

### Retrait de H2 : largeurs différentes

Déjà couvert par le corollaire 3.4 pour j, k ≥ 2. Pour j = 1, C₁ = 1[x = 1] est un terme, donc R(C₁ ⊗ C_k) = R(C_k) = 2. Le tableau est complet : rang 2 si min(j, k) = 1, rang 3 si j = k = 2, rang 4 sinon.

### Retrait de H7 : coefficients réels, ou termes réels

Les minorations se transportent sans calcul, puisque R ≤ R_ℝ. Les majorations (M1) à (M4) sont réelles. Donc R_ℝ(3, 2) = 4 et R_ℝ(2, 2) = 3. Restreindre les termes aux termes réels avec des coefficients complexes ne change rien non plus : 𝒦₁ est réelle et (M2) aussi.

### Retrait de H4–H5 dans l'autre sens : indicatrices affines seules (sans phase)

Les minorations se transportent (moins de termes permis), et (M2) n'emploie que des indicatrices : rang 4 pour C_j ⊗ C_k, j, k ≥ 2. Pour la largeur deux, la classification dit déjà que 𝒦₁ et 𝒦₂ contiennent chacune un terme v, qui n'est pas une indicatrice. Je l'ai recertifié directement : parmi les 307 indicatrices de 𝔽₂⁴, C₂ ⊗ C₂ n'a aucune écriture à au plus trois termes, même avec des coefficients complexes (`cri/sortie_c4.txt`, partie (a)). Sans phase, le gain des clauses binaires disparaît aussi. Cela confirme le « premier sondage » de la fiche de cadrage.

### Retrait de H4 vers le haut : termes de phase cubique permis

Le résultat tombe à 3. Avec w = (−1)^δ sur 𝔽₂³, qui est une phase cubique, on a C₃ ⊗ C₃ = ½ − δ ⊗ δ + ½ w ⊗ w (`cri/sortie_c3_A.txt`). L'identité vaut pour toute largeur, puisque C = (1 + w)/2 et δ = (1 − w)/2. La minoration 3 subsiste. Le cas 2 de la proposition 3.1 n'emploie que les supports. Dans le cas 1, avec q de degré ≤ 3, il faudrait q′ = 1_P, dont la forme réduite (x₁ + x₂ + x₁x₂)(y₁ + y₂ + y₁y₂) contient x₁x₂y₁y₂, de degré 4. Donc R_cubique(C_j ⊗ C_k) = 3 pour j, k ≥ 2. De même, la forme générale de (M3) donne R_cubique(3, 3) ≤ 5. L'hypothèse « degré ≤ 2 » est donc exactement celle qui fait passer de 3 à 4. La démonstration le dit (lemme 1.6) ; le retrait le confirme.

### Retrait de H3 : C_k remplacé par a − δ, a ≠ 1

- **Largeur 2.** Pour tout a, (a − δ) ⊗ (a − δ) = (a² − a/2) · 1 ⊗ 1 + (a/2) · v ⊗ v + (1 − 2a) · δ ⊗ δ (vérifié pour cinq valeurs de a, `cri/sortie_c3_A.txt`, et par un développement d'une ligne en (δ(x), δ(y))). Le rang est donc au plus 3. L'analogue de 𝒦₂ n'existe que pour a ∈ {0, 1} : il faudrait 2α = a² et 2α = a.
- **Largeur 3, seconde preuve (contraction).** On restreint le premier bloc à x₃ = 0 et on somme le second sur y₂ et y₃, ce qui donne (a − δ)|V₂ ⊗ (4a − 1, 4a) (`cri/sortie_c3_CD.txt`, partie D). Le certificat donne un rang ≥ 4 pour a ∈ {2, 3, −1, 1/3, −1/2, i, 1 + i}, donc R((a − δ)^{⊗2}) = 4 pour ces valeurs, avec l'inclusion-exclusion pour la majoration. La contraction **échoue** pour a = 1/2 (rang 2), a = 1/4 (rang 2, le facteur (4a − 1, 4a) devient (0, 1)) et a = 3/4 (rang 3). Pour ces valeurs, la seconde preuve ne transporte rien.
- **Largeur 3, preuve principale (rôles).** Elle se transporte à une valeur de a dès que deux conditions sont réunies sur 2 + 2 bits : aucune écriture à deux termes, et pour seule écriture à trois termes l'analogue 𝒦₁(a) ci-dessus. Le terme a/2 · v ⊗ v se reconnaît alors à sa valeur −a/2 en (x₀, 0), distincte de a² − a/2 et de 0 dès que a ≠ 0. Sa tranche x = 0 vaut −(a/2)(−1)^δ, qui est cubique en largeur 3 : la contradiction est la même. Il faut aussi a ≠ 1/2, sinon a² − a/2 = 0 et 𝒦₁(a) n'a que deux termes. Les classifications sur 2 + 2 bits (`cri/sortie_c4.txt`, `cri/sortie_c6.txt`, représentants d'orbites, 60 à 95 s par valeur ; cibles multipliées par q² si a = p/q) donnent :
  - a ∈ {2, 3, −1, 1/3, 3/4, i} : aucune écriture à deux termes, et une seule écriture à trois termes, 𝒦₁(a), avec les coefficients prévus. Par exemple, pour a = 3/4 et la cible ×16, les coefficients sont 3, 6, −8 sur 1 ⊗ 1, v ⊗ v, δ ⊗ δ. L'argument des rôles se transporte tel quel. Donc R((a − δ)^{⊗2}) = 4 en largeur 3 pour ces valeurs, **y compris a = 3/4, où la contraction de la seconde preuve échoue**.
  - a = 1/4 : deux classes, 𝒦₁(1/4) et une seconde, {1 ⊗ 1, δ ⊗ v, v ⊗ δ}, avec les coefficients 1, −4, −4 pour la cible ×16. À la main, cette seconde forme n'existe que pour a = 1/4 : il faut α = a², β = −a et −4β = 1. Les multiensembles des valeurs en (0, 0) diffèrent ({8, −1, 2} contre {1, 4, 4}). Dans chaque type, un seul terme a une tranche x = 0 multiple de v : celui qui vaut −2 en (x₀, 0) dans 𝒦₁, et celui qui vaut 0 en (x₀, 0) dans la seconde classe, −4 δ ⊗ v, de tranche −4 v(y). L'argument se transporte : R = 4 pour a = 1/4, **autre valeur où la contraction échoue**.
  - a = −1/2 : deux classes, 𝒦₁(−1/2) et {δ ⊗ 1, 1 ⊗ δ, v ⊗ v}, avec les coefficients 4, 4, 1 pour la cible (1 + 2δ)^{⊗2}. Cette seconde forme n'existe que pour a = ±1/2. Les multiensembles en (0, 0) diffèrent ({8, 2, −1} contre {4, 4, −1}), et dans chaque type le terme v ⊗ v se reconnaît à une valeur unique en (x₀, 0) (1 contre −1). L'argument se transporte.
  - Bilan : pour chaque valeur testée de a ∉ {0, 1/2}, la preuve principale se transporte, au prix d'une classification sur 2 + 2 bits (environ une minute). Une preuve pour tout a à la fois demanderait une classification paramétrée : **étape ouverte**. La preuve principale est donc plus robuste que la seconde, qui échoue en a = 1/4 et en a = 3/4.
- **a = 1/2.** En largeur 3, (1/2 − δ) = ½ (−1)^δ, et le produit est une seule phase cubique de 6 variables : rang ≤ 4 par (1 − 2δ)^{⊗2}. Aucune des deux preuves ne donne de minoration au-delà de ce que fournit la contraction (rang 2). L'étape reste ouverte ici.

## 4. Garanties examinées

### 4.1 La conclusion mathématique (les quatre points de la section 7)

| Point | Garantie | Transfert, contre-exemple ou étape ouverte |
|---|---|---|
| 1. R(2, 2) = R_ℝ(2, 2) = 3 | tient, à la main | Preuve reprise cas par cas (section 1). |
| 2. R(C_j ⊗ C_k) = R_ℝ = 4, j, k ≥ 2, max ≥ 3 | tient | Deux preuves. La principale demande O1 (une phrase). Classification et certificat Ψ recalculés indépendamment. S'étend au partage d'une variable de même signe (E1), et à a − δ pour chaque valeur testée de a ∉ {0, 1/2} (preuve principale). Ne s'étend pas aux phases cubiques (rang 3), ni au partage de deux variables (rang 3). |
| 3. 4 ≤ R(2, 3) ≤ R_ℝ(2, 3) ≤ 5 | tient | Proposition 5.1 vérifiée pas à pas : un seul terme nul en chaque point intérieur, connexité des neuf copies, support plein de T_{j*} ; même lacune O1. Certificat (1, 2)^{⊗3} recalculé. |
| 4. 5 ≤ R(3, 3) ≤ 8 | tient sous réserve du calcul | Majoration vérifiée. Minoration non recalculée par moi : elle repose sur deux programmes (A et rédacteur). La question de l'énoncé « que donne la preuve de R(3, 2) = 4 pour m = 3 » n'a pas de réponse explicite (O4). |

### 4.2 Ce que le résultat dit du comptage « parités + clauses »

- **Ce qu'il interdit.** Un gain de la méthode « écrire chaque groupe de deux clauses en termes élémentaires, puis développer le produit », quand les groupes sont des paires de clauses de largeur ≥ 3 sans variable commune. Avec E1, l'interdiction s'étend aux paires de clauses ternaires qui partagent une seule variable de même signe.
- **Ce qu'il n'interdit pas.** (i) Les paires qui partagent deux variables (S3), ou une ternaire et une binaire qui se touchent (S2) : trois termes, contre quatre pour l'inclusion-exclusion de la paire. Sur une formule dont les clauses se répartissent en telles paires, la méthode donne 3^{t/2} sommes. Les formules 3-SAT générales n'ont pas cette forme. (ii) Les groupes de trois clauses ou plus : R(3, 3) ≥ 5 laisse ouvert un gain jusqu'à 5^{t/3} ≈ 1,71^t, comme la démonstration le dit. (iii) Le rang approché, et les écritures de la formule entière d'un seul tenant, que la démonstration écarte justement.
- **La phrase « R(3, 2) = 4 interdit un gain » est donc exacte pour les paires disjointes, trop forte pour les paires quelconques** (O2).

### 4.3 Coût et reproductibilité des certificats

- Classification de C₂ ⊗ C₂. Rédacteur : 1 104 s de temps réel sur 8 processus (6 096 s de calcul). Un premier lancement s'est bloqué sur une machine chargée et a été relancé entièrement. Contradicteur : 57 s sur 6 processus (322 s de calcul), grâce à la réduction par orbites, dont la complétude est démontrée en section 2. Les deux sont reproductibles : ordre des termes déterministe (tri), aucune graine aléatoire dans les certificats, Python 3.14.8.
- Certificats à trois bits : environ 6 s chacun, dans les deux codes.
- Proposition 6.1 : 665 s sur 8 processus chez le rédacteur ; non rejouée.
- Le certificat de contraction de S1 (section 5) passe en 4,5 s avec le code du rédacteur et dans le lot de 200 contractions de `c3_cas_exterieurs.py` (303 s sur 5 processus pour les parties C et D).
- Ce qui est admis de mes programmes : la conformité du code aux énoncés (lemme 1.8, réduction par orbites). Les décisions modulo P₂ sont exactes par le lemme 1.7, sous les bornes de Hadamard vérifiées par assertion dans le code. Chaque écriture trouvée est revérifiée en exact.

## 5. Cas extérieur : deux clauses ternaires qui partagent une variable

**Proposition E1.** Soit f(a, b, c, d, e) = (a ∨ b ∨ c)(c ∨ d ∨ e) = C₃(a, b, c) · C₃(c, d, e). Alors R(f) = R_ℝ(f) = 4.

*Majoration.* Inclusion-exclusion : f = 1 − 1[a = b = c = 0] − 1[c = d = e = 0] + 1[a = b = c = d = e = 0]. Quatre indicatrices de sous-espaces, coefficients ±1.

*Minoration, première preuve (à la main, à partir des propositions 3.1 et 3.2).* Supposons f = T₁ + T₂ + T₃, avec des T_j multiples de termes. Soient H₀ = {c = 0} et H₁ = {c = 1}. Sur H₀, en coordonnées x = (a, b), y = (d, e), f vaut C₂(x) C₂(y) = F. Par la proposition 3.1 et l'argument de O1, les trois restrictions à H₀ sont non nulles et deux à deux non proportionnelles. Par la proposition 3.2, elles forment 𝒦₁ ou 𝒦₂.
1. Le terme T₁ qui se restreint à ±δ ⊗ δ a un support A₁ affine avec A₁ ∩ H₀ = {0}. Donc dim A₁ ≤ 1, et A₁ ∩ H₁ a au plus un point.
2. Les deux autres termes se restreignent à des termes de module ½. Un terme a un module constant sur son support, donc T₂ et T₃ valent 0 ou sont de module ½ en chaque point.
3. Sur H₁, f = 1. En chacun des ≥ 15 points p ∈ H₁ ∖ A₁, T₂(p) + T₃(p) = 1 avec |T₂(p)|, |T₃(p)| ∈ {0, ½} : nécessairement T₂(p) = T₃(p) = ½.
4. Soit T l'un des deux termes dont la restriction contient un facteur v : ½ v ⊗ v dans 𝒦₁, ½ v ⊗ 1 dans 𝒦₂. Sur H₀, T(x, 0) = ½ (−1)^{s(x)}, avec s = δ(a, b) + δ(d, e) ou s = δ(a, b). T est non nul sur les 16 points de H₀ et sur au moins 15 points de H₁ : son support a ≥ 31 points, il est plein. Le calcul du lemme 1.4 (iii), avec e la direction de c, donne alors T(x, 1) = T(x, 0) · i^λ · (−1)^{r(x)}, avec λ ∈ {0, 1} et r affine.
5. En un point de l'étape 3, ½ = ½ (−1)^{s(x)} i^λ (−1)^{r(x)}. Donc i^λ est réel, λ = 0, et s(x) + r(x) = 0 en au moins 15 des 16 points de 𝔽₂⁴.
6. Or s + r est une fonction booléenne de degré ≤ 2 dont la forme réduite contient le monôme ab, puisque δ(a, b) = 1 + a + b + ab et que r est affine. Elle est donc non nulle. Une fonction non nulle qui s'annule en au moins 15 points sur 16 est l'indicatrice d'un point, de forme réduite de degré 4. Contradiction. ∎

*Minoration, seconde preuve (contraction et certificat, sans la classification).* On garde (a, c, d), on somme sur b, et on somme sur e avec les poids (1, i), c'est-à-dire qu'on multiplie par le terme i^{e} (lemme 1.3) puis qu'on somme (lemme 1.4). On a Σ_b C₃(a, b, c) = 1 si a = c = 0, et 2 sinon. On a C₃(c, d, 0) + i · C₃(c, d, 1) = i si c = d = 0, et 1 + i sinon. La contraction vaut donc g(a, c, d) = s(a, c) · r(c, d), soit, dans l'ordre u = a + 2c + 4d : (i, 2i, 2 + 2i, 2 + 2i, 1 + i, 2 + 2i, 2 + 2i, 2 + 2i). Le calcul se refait à la main. Certificat : rang 1 : 0, écritures à 2 termes : 0, écritures à 3 termes : 0, par deux codes. Le mien (`c3_cas_exterieurs.py`, partie C, P₂) et celui du rédacteur (`redaction/controles_3bits.ecritures_3`, P = 10⁹ + 9, son énumération), importé en lecture seule par `c5_temoin_S1.py`. Borne de Hadamard : ‖g‖² = 47, et 47 · 8³ = 24 064 < P₂ < P. Donc R(g) ≥ 4, et R(f) ≥ 4 par le corollaire 1.5 étendu à la multiplication par un terme. Quatre choix de variables gardées donnent la même contraction (`cri/sortie_c5.txt`). Avec les poids réels seuls (évaluation, somme, somme alternée), les 40 contractions distinctes de S1 ont un rang au plus 3 (`cri/sortie_c7.txt`). Le poids complexe est donc nécessaire dans ce lot. C'est un usage effectif du facteur 1 + i du lemme 1.4.

*Contre-épreuve calculée de la première preuve.* `c3_cas_exterieurs.py`, partie B, sortie `cri/sortie_c3_B.txt`. Par force brute sur les 1 065 025 termes de 𝔽₂⁵ dont le support A vérifie A ∩ H₀ = {0} ou A ∩ H₀ = H₀ (les seuls possibles), on liste les prolongements de chacun des cinq termes de 𝒦₁ et 𝒦₂. Il y en a 65 chacun, comme le prévoit le calcul à la main : 1 + 16 · 4 pour le point, 1 + 2 · 32 pour les termes de support plein. Aucun des 2 × 65³ triplets ne somme à 1 sur H₁. Durée : 14 s.

**Les autres partages** (S1op, S2, S2op, S3) ont trois termes : identités exactes, chaque terme testé élémentaire (`cri/sortie_c3_A.txt`). Leur rang est exactement 3 par une contraction de rang 3 (`cri/sortie_c3_CD.txt`, partie C : 200 contractions distinctes sur les cinq objets).

**Bilan du cas extérieur.** La conclusion « quatre termes » s'étend à deux clauses ternaires qui partagent une variable avec le même signe, et la preuve des rôles s'y prolonge par restriction à un hyperplan. Elle tombe à trois dès que le partage porte sur deux variables, qu'une clause est binaire, ou que les signes s'opposent sur la variable commune.

## 6. Pièces

Dossier `laboratoire/07_EXPERIMENTS/CYC-0090/critique/` :
- `outils_c.py` : énumération par paramétrage, clés modulo P₂ = 998 244 353, résolution exacte dans ℚ(i), lemme des collisions ;
- `c1_enumeration_et_3bits.py` → `sortie_c1.txt` : égalité des ensembles de termes avec le rédacteur (n ≤ 4) ; certificats Ψ, (1, 2)^{⊗3} et témoins ;
- `c2_classification_orbites.py` → `sortie_c2.txt` : classification de C₂ ⊗ C₂ par représentants d'orbites ;
- `c3_cas_exterieurs.py` → `sortie_c3_A.txt` (identités), `sortie_c3_B.txt` (prolongement, S1), `sortie_c3_CD.txt` (contractions ; famille a − δ) ;
- `c4_retraits.py` → `sortie_c4.txt` : indicatrices seules ; classification de (a − δ)^{⊗2} sur 2 + 2 bits ;
- `c5_temoin_S1.py` → `sortie_c5.txt` : contraction de S1 retrouvée, recertifiée par le code du rédacteur ;
- `c6_retraits_a.py` → `sortie_c6.txt` : classification pour a = 3/4, 1/4, −1/2.
- `c7_S1_poids_reels.py` → `sortie_c7.txt` : contractions de S1 à poids réels seuls (rang ≤ 3).

## Références

- Laakkonen 2022b : identité de paire et écriture à cinq termes pour trois clauses binaires, d'après la démonstration et la fiche de cadrage ; non relu par moi.
- Koch 2023 : cité par la fiche de cadrage pour les cinq termes ; non relu.
- Dehaene 2003 : forme paramétrée des termes (support affine, phase linéaire et quadratique), employée pour mon énumération ; l'égalité avec la définition de l'énoncé est vérifiée par programme pour n ≤ 4 et se démontre par le lemme 1.2 ; non relu.
