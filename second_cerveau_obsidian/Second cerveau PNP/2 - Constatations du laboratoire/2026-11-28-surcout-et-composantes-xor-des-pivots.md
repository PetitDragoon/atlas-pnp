---
aliases:
  - "Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-surcout-et-composantes-xor-des-pivots.md"
---

# Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?

Statut — Surcoût exact pour b★, comptage du secteur quaternaire et borne de population pour les pivots répartis. Le solde du complément à grands blocs reste ouvert au seuil de C-238.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, surcoût, composantes XOR, pivots répartis, entrées fictives, moments factoriels, marquage, grandes composantes, défaut de biais  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment borner la part des fonctions de coût limité pour lesquelles au moins une des entrées choisies appartient à un petit bloc indépendant ?** On compte les façons de marquer plusieurs composantes de même taille, puis on les remplace par un seul bloc en respectant le budget de portes. Le nombre de façons de retrouver les composantes d’origine borne leur fréquence. Un seul pivot dans un petit bloc suffit alors à limiter la contribution de la fonction au solde.

**Quel surcoût exact entraîne le masque b★ = xy ⊕ 1₀₀₀ sur un fond disjoint ?** Pour toute fonction multivariée H sur des entrées disjointes de x,y,z, la taille minimale de H ⊕ b★ vaut s(H)+4 en DAG binaires généraux, même avec partage des fils.

**À quelle hypothèse tient la différence entre le surcoût de quatre portes et le cas constant ?** Le fond de la formule doit dépendre d’au moins deux entrées pour le résultat multivarié. Avec un fond constant, la cible ne coûte que trois portes.

## En mots simples

Les entrées d’une fonction peuvent se répartir en blocs indépendants. Pour savoir si les petits blocs sont fréquents, on en marque plusieurs puis on les réunit en un seul sans dépasser le coût autorisé. On compte ensuite de combien de façons on aurait pu former ce nouveau bloc. Cela limite la proportion de cas où une entrée choisie rencontre un petit bloc. Le poids des cas qui restent dans les grands blocs doit encore être mesuré.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Compter les composantes marquées à l’aide du bloc connexe qui les remplace, puis en déduire une borne de population.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Fusionner les composantes marquées en une chaîne connexe dont le bloc est désigné dans l’image. — ancrage : « On marque r composantes, remplace leur somme par une chaîne connexe et désigne le nouveau bloc dans l’image. »
- **Hypothèse qui rend l’outil applicable** — Les composantes marquées peuvent être remplacées sans dépasser le budget de portes grâce à une coupe portant seulement sur leurs entrées. — ancrage : « La coupe des fils alimentés uniquement par les kr entrées garantit le budget M. »
- **Forme d’obstacle levé** — La rencontre d’un seul petit bloc par les pivots suffit pour borner la contribution de la population entière ainsi définie. — ancrage : « La même quantité borne en module la contribution de cette population à Z, même quand les autres pivots sont dans des blocs arbitraires. »
- **Ce que l’outil ne donne pas** — Après retrait des petites composantes, le solde dépend encore du poids des pivots répartis ou fictifs et des deux orientations dans les grands blocs communs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Surcoût et 96 incidences.** Dans les DAG binaires généraux, pour toute fonction multivariée H sur des entrées disjointes de x,y,z, écrire b★=xy⊕1₀₀₀. La taille minimale vérifie s(H⊕b★)=s(H)+4. Lorsque z n’alimente qu’un XOR, on choisit sa valeur en fonction de l’autre fil pour épingler la porte. La fonction substituée conserve les deux sections x=1 et y=1, ce qui donne le surcoût même si les fils du circuit optimal sont partagés. Les deux autres cas d’utilisation de z donnent quatre économies par restrictions. Pour un fond constant la cible coûte trois portes, et pour un fond littéral elle en coûte quatre. Les 96 incidences de CYC-0039 aboutissent à 48 tables distinctes, toutes dans l’orbite de b★. Pour s(H)=M−2, leur taille exacte est M+2 ; les 144 autres voisins sont à M+1. Dans les classes admissibles du cycle précédent, le solde est exactement 3f/5 pour une masse f dans la boule. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0041.md) · [[2 - Constatations du laboratoire/2026-11-28-masse-et-compensation-des-classes-fortes|Population d’origine]]

**Tous les fonds disjoints.** Les monômes mixtes de la forme normale algébrique définissent les composantes XOR sur les variables essentielles. Les 72 types forts à 49, avec leurs 10 192 sources par unité de multiplicité, sont inclus dans le secteur où les trois pivots sont dans la même composante de taille quatre. La dérivée suivant le bit extérieur du noyau justifie même la connexité sur chacune des 256 positions de chaque type. Avant les filtres dépendant du triple, le double comptage donne une masse ≤4⌊n/4⌋|S_M|/[binom(n,3)V_M] à I fixé. C’est aussi une erreur maximale si l’on omet ce secteur entier. Les coefficients aux deux repères sont 6/2303 et 1/425. La somme signée déjà connue sur une partie doit être incluse une seule fois. [Relevé reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt) · [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Identité du passage]]

**Un seul pivot suffit pour la borne de moments.** Si c_k est le nombre de composantes de taille k et a_k le nombre de fonctions connexes et essentielles, normalisées en zéro sur k variables, on a, pour F uniforme sur la boule entière, 2≤kr≤n et M≥n,

    E binom(c_k,r) ≤ (2/r!) [a_k/(2^k k!)]^r E c_{kr}.

On marque r composantes, remplace leur somme par une chaîne connexe et désigne le nouveau bloc dans l’image. La coupe des fils alimentés uniquement par les kr entrées garantit le budget M. Le décodeur paie le choix d’un bloc de l’image et la partition de son support. La masse des triples rencontrant un singleton essentiel est ≤0,160967 ou ≤0,154543 aux repères 49 ou 52. Pour b_n=⌊log₂ log₂ n⌋−3, la masse où **au moins un** pivot rencontre un bloc essentiel de taille ≤b_n est O((log log n)² n^{-5/8})=o(n⁻¹ᐟ²). La même quantité borne en module la contribution de cette population à Z, même quand les autres pivots sont dans des blocs arbitraires. Le complément peut conserver une grande masse. [Preuve et calcul des moments](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041.md) · [Expérience de codage et de comptage](../../../laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py)

**Grands blocs et reste signé.** Dans la boule à 49 et 52, la fraction sans aucun bloc de taille ≥5 est respectivement <1/256 et <1/512. Ces plafonds proviennent d’un comptage des tables à composantes bornées et des arbres ET/OU réduits à signes libres. Pour un seuil b, si ε majore la masse sans un tel bloc et r₀=|R|/V_M, la masse répartie ou avec pivot fictif à I fixé est ≤r₀−binom(b,3)(r₀−ε)₊/binom(n,3). À chaque couple fixé et au rayon prescrit, un choix b=βn−O(log n) donne une borne ≤1−β³+o(1). Toutes les sources réparties ou à pivot fictif ont un poids de parité +1 ; avec au moins deux fictifs, leur degré est zéro. Sur la strate des grands blocs communs, l’approximation par un cubique donne une atténuation collective, exponentiellement insuffisante au seuil. Après retraits disjoints, une masse restante m_A de triples réunis et m_B de triples répartis ou fictifs laisse l’intervalle [−m_A,m_A+m_B]. En prenant u=⌊n^{2/3}⌋, les blocs communs de taille ≤u coûtent O(n⁻²ᐟ³). Après retrait également des sources dont un pivot touche un bloc de taille ≤b_n, le solde restant se réduit, à o(n⁻¹ᐟ²) près, à la contribution positive des répartis ou à une fictive, plus les deux orientations signées des grands blocs communs. Les masses pondérées par j/(8V_M) à ces longueurs demeurent à déterminer. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041-audit.md) · [C-238](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-masse-et-compensation-des-classes-fortes|Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ?]] (établit le coût des 96 partenaires et généralise les noyaux de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-solde-du-complement-par-degre|Comment borner le solde des sources dont les contrôles sont absents ou masqués ?]] (décompose par composantes le solde des sources de)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?]] (étend le double comptage sur les triples de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-surcout-et-composantes-xor-des-pivots.md`](../../../fiches/2026-11-28-surcout-et-composantes-xor-des-pivots.md)
