---
aliases:
  - "Cadrage C-496 · La borne de VP ≠ VNP tient-elle pour les circuits justes sur le cube dont le degré formel dépasse un peu n ?"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md"
---

# Cadrage C-496 · La borne de VP ≠ VNP tient-elle pour les circuits justes sur le cube dont le degré formel dépasse un peu n ?

Statut — Fiche de cadrage, écrite le 8 décembre 2026 par le lead de la route « Importer une séparation algébrique », à la demande de l'auteur du carnet (« Oui, cadre-le »). Aucun cycle n'est ouvert, et rien n'est inscrit au registre. Le cycle serait le CYC-0094, numéro à confirmer à l'ouverture. Le budget a été relu sur le texte d'OpenAI (copie locale, révision 3344da59). L'antériorité a été contrôlée par un bibliothécaire (Claude Opus, contexte neuf), sans PDF.
Relevé — 2026-12-08  
Mots-clés — Mission Floki, route « Importer une séparation algébrique », suite du cycle 88, C-496, VP ≠ VNP, OpenAI, branche d'étirement, rejeu, budget par requête, circuit fonctionnel, cube booléen, degré formel, degré syntaxique, profondeur multiplicative, dérivée de Hasse, repliement des exposants, Frobenius, caractéristique fixe, F₂  
Concepts — borne, transfert, modele

## Questions et réponses

**Que chercherait ce cycle ?** Il chercherait à repousser la limite trouvée au cycle 88. La preuve d'OpenAI vaut pour les circuits justes sur 0 et 1 tant que leur degré formel ne dépasse pas n. On voudrait savoir jusqu'où on peut aller au-delà : 2n, n·polylog n, ou n^(1+ε).

**Pourquoi est-ce une question courte et bien posée ?** Parce que la preuve ne lit le circuit qu'à un seul endroit, et que son budget a une marge qu'on peut mesurer. Chaque requête du rejeu coûte la taille d'un arbre d'analyse, c'est-à-dire n feuilles. Avec un circuit de degré D, elle coûterait D. Il s'agit donc de relire un budget, ligne à ligne, à des endroits précis du texte.

**Que ne donnera-t-il pas ?** Pas de borne booléenne générale : un circuit booléen de taille M peut avoir un degré formel 2^M. Le résultat resterait local, dans un modèle à degré borné. Sur F₂, ce modèle contient les circuits {∧ à deux entrées, ⊕} dont la profondeur en ∧ dépasse à peine log₂ n `[Inférence]`.

## En mots simples

Le navire d'OpenAI a traversé la mer algébrique. Le cycle 88 a montré qu'il accoste sur l'île des bits, mais seulement avec de petites embarcations : celles de degré au plus n. Au-delà, il ne reconnaît plus le bateau qu'il transporte.

Ce cycle mesurerait la taille de la plus grosse embarcation qu'il peut encore charger. Chaque passage se paie au tirant d'eau, c'est-à-dire au degré. Le texte garde une petite réserve de carburant, d'un facteur n^τ. La question est de savoir jusqu'où cette réserve permet d'aller, et si un autre poste du budget casse avant elle.

Une réparation de fortune existe déjà : on peut « replier » les exposants en trop, mais seulement s'il y en a très peu. Le cycle ne vaudrait que s'il fait mieux qu'elle.

## Ce qui manquait

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes (complexité algébrique : branche d'étirement de VP ≠ VNP (OpenAI, §§ 3–9), qui lit les cases du motif de la composante de degré n (C-495))
- **Sphère d'accueil** — circuits sur F_p justes sur le cube et de degré formel ≤ D ; sur F₂, il contient les circuits {∧ à deux entrées, ⊕} de profondeur en ∧ ≤ log₂ D, et se rééquilibre en profondeur O(log s · log D) (Valiant 1983, `[de mémoire]`) `[Inférence]`
- **Ce qui est déjà acquis**
  - Seuil exact du cycle 88 (C-495, niveau 3) : la lecture au motif est juste si et seulement si le défaut de repliement est nul, en particulier pour un degré ≤ n.
  - Lemme B : la justesse sur le cube fixe la somme des coefficients de chaque support.
  - Proposition C′ (niveau 3, comme implication) : H1 (lemme 3.2 du texte) et H2 (lecture au motif) excluent tout circuit exact de taille ≤ 2^(n^σ), à constantes dans un petit corps, dont les cases du motif sont justes.
- **Ce qui manque** — une version du lemme de rejeu (lemme 3.2, l. 740–1300 environ) pour un format qui lit, pour chaque case, la somme des coefficients de son support sur tous les degrés ≤ D. Le cycle 88 l'a nommée H1′, sans la démontrer.

### Le budget, relu sur le texte

`[Inférence]` Relu par la direction le 8 décembre, sans preuve.

- **Échelles** (l. 834–836) : T = ⌊τ log n⌋, R = K₀^T, ξ = τ/3, X₀ = r·n^(1−ξ). On impose R, C_*^T et 2^T ≤ n^(10^(−7)), donc τ est au plus de l'ordre de 10^(−7). Tout facteur polylogarithmique fixe est absorbé dans O(n^(ξ/100)).
- **Coût d'une requête** (l. 863–864) : « One parse costs Õ(n) ». Avec des arbres à D feuilles, il deviendrait Õ(D), et le coût de l'algorithme d'une équipe passerait de Õ(rn) à Õ(rD).
- **Longueur chargée** (l. 1072–1078) : O(2^(−T))·Õ(rn) + O(V₀) = o(X₀), avec V₀ = Õ(r·n^(0,8)). Avec un coût Õ(rD), on obtient deux conditions :
  - D ≲ n^(1+2τ/3) pour le premier terme ;
  - D ≲ n^(1,2−τ/3) pour le second, si V₀ devient Õ(rD·n^(−0,2)) (compilation avec B = n^(0,2), l. 870), ce qui est plus faible.
- **Degré symbolique** (l. 1292) : Rr(2D − 1) ≤ L = r², sans effet pour D polynomial.
- **Ports d'un processeur** (l. 842–847) : les champs ont des tailles n^(0,2), n^(1−ξ)/R et B, qui ne dépendent pas de D. Seul le temps t de la RAM d'équipe en dépend.

Le budget laisse donc passer D = n·polylog n et D = n^(1+τ/2). Le gain d'exposant est infime, mais **D = 2n, ou c·n pour toute constante c, tient avec une marge confortable**. Reste à savoir si un autre passage du texte suppose le degré n ailleurs que dans ce budget. C'est l'obligation O2.

### Ce que Frobenius apporte, et ce qu'il n'apporte pas

C-496 associe deux choses : l'identité de Frobenius et le coût du degré. Pour un circuit **exact** à constantes dans F_p, donc pour le cas booléen sur F₂, C′ et le lemme R n'emploient ni les §§ 4–5 ni l'évaluateur de Kronecker (v2 du cycle 88, « Localisation corrigée »). Frobenius ne sert que pour des constantes dans une extension, ou pour des circuits de bord. **Le cœur du cycle est donc H1′, le budget.** Frobenius est une obligation secondaire.

### L'état initial : la réparation par repliement

`[Inférence de la direction]` Contrôlé sur de petits cas par le bibliothécaire (voir « Antériorité ») ; la preuve reste l'obligation O1 du cycle.

Soit C un circuit de taille s, de degré formel ≤ n + e, juste sur le cube. Sur une case du motif, un monôme de degré ≤ n + e porte au plus e exposants en trop. Pour un groupe i et un excédent κ, l'opérateur Z·D^(1+κ)_Z, où D^(1+κ) est la dérivée de Hasse d'ordre 1 + κ, envoie Z^(1+κ) sur Z et annule les autres monômes du groupe. Ce repliement marche en toute caractéristique, y compris 2, et chaque dérivée de Hasse d'un circuit coûte O(s·κ²). En sommant sur les choix d'au plus e groupes et de leurs excédents, on obtient un circuit dont les cases du motif sont justes, de taille s·2^(O(e·log n)). Par C′, cela donne la borne fonctionnelle pour **D ≤ n + o(n^σ / log n)**. C'est une fenêtre additive. Un résultat du cycle ne compte que s'il fait mieux, par exemple D = 2n.

## Question proposée pour le cycle (à figer)

> Soit p un premier fixé (p = 2 d'abord), et f_n le polynôme du texte d'OpenAI « VP and VNP are different » (révision 3344da59). Pour quelles fonctions D(n) peut-on démontrer qu'aucun circuit arithmétique à constantes dans F_p, de degré formel au plus D(n) et de taille au plus 2^(n^σ′) pour un σ′ > 0, n'est égal à f_n modulo l'idéal engendré par les Z² − Z ? On peut admettre les énoncés du texte qui ne dépendent pas de la forme du circuit supposé. Tout énoncé du texte dont la preuve utilise le degré n du circuit, ou le coût d'une requête, doit être réénoncé et redémontré. Cible : D(n) = 2n. Cible haute : D(n) = n^(1+ε) pour un ε > 0 explicite. État initial à dépasser : D(n) = n + o(n^σ / log n).

Selon le protocole 2, les méthodes pressenties restent dans les notes de la direction et hors de l'énoncé : le format par sommes de support, le budget des l. 1072–1078, Frobenius et le repliement par dérivées de Hasse. L'énoncé donne l'état initial comme un fait à vérifier, sans dire comment il s'obtient. C part de l'énoncé seul.

## Carte des obligations envisagée

| Obligation | Contenu | Pièce attendue |
|---|---|---|
| O1 | La réparation par repliement donne bien D ≤ n + o(n^σ / log n), en caractéristique 2 comprise | démonstration courte et expérience exacte sur petits cas |
| O2 | Table de toutes les occurrences de n dans les §§ 3–9 où entre le circuit supposé : coût d'une analyse, degré du format, nombre de groupes ou autre, avec la contrainte que chacune impose à D | table ligne à ligne |
| O3 | Énoncé de H1′ (rejeu au format par sommes de support, arbres à ≤ D feuilles) et sa preuve à partir des autres énoncés du texte, ou la ligne où elle casse | démonstration |
| O4 | Justesse du format sur un circuit fonctionnel de degré ≤ D (lemme B, reprise de C-495) | renvoi au cycle 88, à vérifier pour D > n |
| O5 | Constantes dans F_p seules, sans les §§ 4–5 (lemme R) ; constantes dans une extension par Frobenius, en secondaire | démonstration ; Frobenius en option |
| O6 | Le plus grand D atteint, comparé à l'état initial ; traduction booléenne sur F₂ (profondeur en ∧) | énoncé final et sa portée |

Lean : les énoncés algébriques (le repliement par Hasse sur de petits cas, le lemme B pour D > n) se formalisent. Le rejeu ne se formalise pas dans un cycle court. Le niveau visé est 3, comme au cycle 88.

## Ce que le carnet savait déjà

Requêtes du 8 décembre 2026 (`mots_sens.py -k 10`, mots et sens) :

- « Étendre une borne inférieure algébrique aux circuits fonctionnels de petit degré formel sur F₂ » : aux rangs 1 à 3, le [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|blocage du 6 décembre]], la [[2 - Constatations du laboratoire/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes|résolution de Ben-Or]] et le [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|blocage de la partie multilinéaire]], puis la fiche du cycle 88 au rang 8.
- « Frobenius en caractéristique p, chemins de comptage, coût par requête égal au degré » : les résolutions de Riemann par relevés thêta, de Deligne (Weil I) et de Stepanov–Bombieri, plusieurs familles de la veille OpenAI, et la fiche du cycle 88 au rang 9. Aucune ne traite le coût du rejeu.
- « Bornes inférieures pour les circuits de degré syntaxique borné ou fonctionnels sur le cube » : les mêmes fiches, puis la fiche 08 sur le comptage et les bornes.
- `memoire.py mots "degré formel fonctionnel"` : la fiche du cycle 88 et le blocage du 6 décembre seulement.

Fiches relues en entier : le blocage de la partie multilinéaire, la résolution de Ben-Or et la fiche du cycle 88.

Ce qu'elles apportent :
- Le blocage de la partie multilinéaire nommait déjà la « bande intermédiaire » : des corrections Σ(x² − x)·Q de degré limité. Ce cycle en est la version précise, avec le degré formel comme paramètre.
- Ben-Or montre une transformation qui réussit en payant le degré en variables. Elle bute, elle aussi, sur la nature discrète du cube.

Aucune fiche ne relit le budget du rejeu, et aucune ne donne la fenêtre additive du repliement.

## Antériorité

Contrôle du 8 décembre 2026 par un bibliothécaire (Claude Opus, contexte neuf), sur des pages HTML et des résumés, sans PDF. Dossier : [cadrage-c496-anteriorite.md](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-08/cadrage-c496-anteriorite.md). Sept notices sont dans `memoire/bibliographie-a-integrer/2026-12-08-route-algebrique-cadrage-c496.csv`.

- **Bornes fonctionnelles** : aucune n'est connue pour des circuits de profondeur quelconque, à aucun degré formel au-dessus de n. Au-delà de la profondeur 4, la seule est celle de Hakoniemi 2024 (théorème 44, `[lu par extraits]`). Elle vaut en profondeur constante, avec un degré individuel O(log log n), en caractéristique 0 ou grande. Sur F₂, rien n'est connu au-delà de la profondeur 3 (Grigoriev 2000, `[de mémoire]`).
- **Repliement** : aucun coût publié pour replier un excès e. La set-multilinéarisation connue (Raz 2013, Limaye 2021, Forbes 2024) coûte une exponentielle du nombre de blocs, ici n.
- **Suites du texte d'OpenAI** : une seule, Raz 2026, sur les circuits non commutatifs. Aucune ne traite le cas fonctionnel, booléen ou non homogène. Le texte n'a pas été révisé depuis le 24 novembre.
- **Théorème le plus général** : aucun ne donne la cible, même pour D = n + 1. La meilleure chaîne disponible est « étirement + C′ + repliement ». Pour le rejeu, le gabarit le plus proche est Williams 2016b. La première étape à prouver est H1′, avec la validation des feuilles par leur support.
- **Contrôle du repliement** : il est correct en caractéristique 2 et en 3 sur tous les cas testés (script du bibliothécaire, porte par porte, comparé au représentant multilinéaire). Il répare le témoin du cycle 88, et le motif redevient faux au degré n + e + 1, comme prévu. Son coût est C(2n + e, e)·poly(n). C'est une construction du carnet, pas de la littérature.
- **Fenêtre de nouveauté** : face à la littérature, tout résultat pour D ≥ n + 1 serait nouveau. Face au carnet augmenté du repliement, un résultat n'est nouveau qu'au-delà de D = n + Θ(n^σ / log n). Pour D = 2n, le repliement coûterait environ 2^(2,75·n), et aucun antécédent ne couvre ce cas.
- **À signaler** : Hakoniemi 2024 remplit en partie la première condition de réexamen du [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|blocage de la partie multilinéaire]] (« une classe au-delà de la profondeur 4 »), avec un degré individuel borné et hors de F₂.

Verdict : pas d'antécédent pour la cible. Le repliement entre dans le cycle comme base démontrable (O1). Le cœur du cycle reste H1′, et toutes les contraintes du budget sont à vérifier, pas seulement celle de la l. 1077.

## Rapport aux barrières

- **Le résultat visé est local.** C'est une borne dans un modèle à degré formel borné, conditionnelle aux énoncés admis du texte d'OpenAI. Il ne touche ni ⊕P ⊄ P/poly ni P contre NP.
- **Algébrisation** `[Inférence]` : la classe couverte reste définie par un degré, comme les modèles algébriques. Le résultat ne franchit donc pas la barrière ; il ne prétend pas le faire.
- **Preuves naturelles** : sans objet pour une borne de cette forme, qui vise une famille précise f_n.

## Décision de recherche

- **Si le cycle réussit (D = 2n ou mieux)**, le seuil n du cycle 88 n'est pas propre à la preuve : il vient du budget, et ce budget a une marge. L'ingrédient de la route se confirme : ce qui bloque, c'est le degré, pas le fait de n'être juste que sur le cube. La question suivante serait de savoir quelles familles booléennes naturelles ont des représentants de degré n^(1+ε) et de petite taille. C'est le versant « petit degré » de l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M) (fiche [[2 - Constatations du laboratoire/2026-12-08-blocage-grouper-les-requetes-du-rejeu|grouper les requêtes du rejeu]]).
- **Si le cycle échoue** (une occurrence de n hors du budget qui ne se relâche pas), la cause sera inscrite dans la mémoire des échecs, C-496 sera réfutée ou bornée, et la route passera en veille. Q4 (C-497) resterait la seule question ouverte.
- **Dans les deux cas**, on garde la table O2 : elle dit quelles données du circuit la preuve d'OpenAI consomme, et à quel prix.

## Coût prévu

Trois explorations (A, B, C), un rédacteur, un contradicteur, un formaliseur Lean pour les lemmes algébriques, un auditeur, plus le bibliothécaire déjà engagé : environ huit à dix appels d'agents Opus et une à deux reprises. Estimation : 1,2 à 1,6 million de tokens, d'après les 2,11 millions mesurés au cycle 88, dont l'énoncé était plus large. Ce chiffre est un budget, pas une mesure.

## Pièces

[[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|Fiche du cycle 88]] · [Démonstration v2 du cycle 88](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md) (sections « Objection 3 » et « R4 ») · [Ingrédient du 8 décembre](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-08/ingredient.md) · texte d'OpenAI, copie locale `laboratoire/02_LITERATURE/veille-vp-vnp/sources-openai/Paper.tex`

Références : OpenAI 2026 (révision 3344da59), Hrubeš 2016, Forbes 2016 (Forbes, Kumar et Saptharishi), Bürgisser 2024, Hakoniemi 2024, Raz 2026, Williams 2016b, Forbes 2024, Valiant 1983.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|La branche de rejeu de VP ≠ VNP ne lit le circuit qu'une fois, en structure, et ne s'applique pas aux circuits justes seulement sur le cube (cycle 88)]] (prolonge la question du seuil n : borne visée pour les circuits justes sur le cube de degré formel D > n)
- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (précise la bande intermédiaire par le degré formel, avec une base additive par repliement de Hasse)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-08-blocage-grouper-les-requetes-du-rejeu|Blocage · Peut-on grouper les requêtes booléennes du rejeu de VP ≠ VNP pour presque rien ?]] (s'appuie sur le constat que le rejeu paie le degré par requête)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md`](../../../fiches/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md)
