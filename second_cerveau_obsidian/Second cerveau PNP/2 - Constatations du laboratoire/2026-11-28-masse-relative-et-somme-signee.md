---
aliases:
  - "Quelle part du biais cubique les petites tailles peuvent-elles expliquer ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-masse-relative-et-somme-signee.md"
---

# Quelle part du biais cubique les petites tailles peuvent-elles expliquer ?

Statut — C-208 ouverte. Résultats circonscrits sur les volumes et la somme signée, audités sur papier.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, masse relative, déséquilibre signé, influence totale, petite taille, dictionnaire de fonctions, classes complètes  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment savoir si les fonctions calculables avec très peu de portes peuvent expliquer à elles seules un écart entre deux parités ?** Leur contribution signée en valeur absolue est au plus leur nombre divisé par le nombre total de fonctions au budget étudié. À cinquante-deux entrées, la part des fonctions de coût au plus douze est inférieure à deux puissance moins cent quatre-vingts dans la boule de rayon cent quatre. Reste à mesurer le solde des autres tailles.

**Comment reformuler le biais cubique par l’influence moyenne de la différence seconde ?** Sur les fonctions distinctes uniformes de la boule, si μ est l’influence totale moyenne de la différence seconde selon les deux premiers pivots, le solde normalisé vaut 1−2μ/(n−2). À n = 52, le seuil demande μ entre 95/4 et 105/4.

**Le faible volume des petits circuits suffit-il à certifier le seuil à 104 portes ?** À n = 52, V₁₂/V₁₀₄ est inférieur à 2⁻¹⁸⁰. Il faut encore majorer le solde des tailles restantes pour atteindre 1/20 sur la boule entière.

## En mots simples

On partage les fonctions en deux groupes selon le nombre de portes nécessaires pour les calculer. Même si toutes les fonctions du premier groupe avaient le même signe, leur contribution ne pourrait pas dépasser leur part dans l’ensemble. Pour mesurer cette part, on compte combien de descriptions courtes sont possibles et on construit beaucoup de fonctions distinctes dans le budget total. On montre ainsi que le premier groupe pèse très peu. Les annulations dans le second groupe décident encore du seuil recherché.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Combiner un dictionnaire de fonctions et un arbre de sélection pour minorer le nombre de fonctions au budget total. — ancrage : « Un dictionnaire de toutes les fonctions sur a variables et un arbre de sélection sur b autres variables injectent plus de 2^(M log₂ M/48) fonctions au budget M. »
- **Hypothèse qui rend l’outil applicable** — Le petit rayon est pris égal à la partie entière d’un cinq-cent-douzième du budget, pour chaque couple fixé aux grandes longueurs. — ancrage : « Pour chaque couple fixé et tout n assez grand, si s=⌊M/512⌋, alors |D_s|/V_M≤V_s/V_M<2^(−5M log₂ M/384). »
- **Forme d’obstacle levé** — Borner la contribution de tout sous-ensemble des petites tailles même lorsque ses signes s’ajoutent. — ancrage : « Elle contrôle aussi la contribution signée de tout sous-ensemble de E_s. »
- **Ce que l’outil ne donne pas** — La rareté démontrée porte sur les petites tailles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Population et seuil.** Soit Vᵣ le nombre de fonctions distinctes de n entrées calculables avec au plus r portes booléennes binaires générales. Posons t(F)=[x₁x₂x₃]F et Dᵣ=∑_{F∈Eᵣ}(−1)^t(F). Pour c≥1 et 0<β≤1/4 fixés, M=⌊2^(βn)/(cn)⌋−n−1 et k=⌊(n−2)/2⌋. C-208 demande |D_M|/V_M≤1/(4√k) à des longueurs recevables arbitrairement grandes. À toute longueur, les collisions C-169 au seuil X≤1/16 impliquent cette condition. Sur les deux cosets de quadratiques sur toutes les variables, la loi uniforme restreinte a un biais nul et X=2^(k−1)−1. Pour k≥2 ce témoin isole le rôle des rangs supérieurs. Le contrôle de ces rangs sur la boule entière aux mêmes longueurs demeure ouvert. [Cible](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Collisions et poids cubique]]

**Résultat de volume au bon budget.** Pour chaque couple fixé et tout n assez grand, si s=⌊M/512⌋, alors |D_s|/V_M≤V_s/V_M<2^(−5M log₂ M/384). Un dictionnaire de toutes les fonctions sur a variables et un arbre de sélection sur b autres variables injectent plus de 2^(M log₂ M/48) fonctions au budget M. Les descriptions topologiques de s portes donnent au plus 2^(M log₂ M/128) fonctions au petit rayon. La différence des logarithmes donne la borne relative. Elle contrôle aussi la contribution signée de tout sous-ensemble de E_s. Le même calcul impose un rayon r dans (s,M] où la couche des trois dernières tailles occupe au moins 1−M^(−1/96) de Eᵣ. L’excès signé de cette couche et la position exacte de r restent libres. [Confrontation, rapport A](../../../laboratoire/01_PROBLEM/cycle-0022/confrontation.md) · [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0022.md)

**Deux longueurs du couple (1,1/4).** À n=52 et M=104, le dénombrement à polarité de fil normalisée donne V₁₂/V₁₀₄<2⁻¹⁸⁰. Les paires connues couvrent une fraction supérieure à 2⁻¹¹⁷⁹, d’où |D₁₀₄|/V₁₀₄<1−2⁻¹¹⁷⁹. Le seuil requis est 1/20. À n=80 et M=13 026, le dictionnaire et le sélecteur coûtent ensemble au plus 6 285 portes. Les affectations des feuilles réalisent au moins 2⁸¹⁹² fonctions. Il en résulte V₂₅/V₁₃₀₂₆<2⁻⁷⁸²⁵. Le programme vérifie des inégalités de nombres entiers et une table témoin de 8 192 bits. [Source exécutable](../../../laboratoire/07_EXPERIMENTS/volumes_biais_cubique.py) · [Résultats](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt)

**Effet des signes.** Pour les classes R de trois pivots, ∑|d_R| est le reste minimum d’un appariement interne autorisant toutes les corrections impaires. |∑d_R| est le déséquilibre absolu de la population. Les comparer exige de préciser où d_R est compté. Prenons Q, les quadratiques sur les sept premières variables à n=52, et e₃ sur ces mêmes variables. Sur H=Q∪(e₃+Q), chaque signature est de signe pur. Le monôme x₁x₂x₄ de la signature sépare les deux familles. Elles ont même taille, donc ∑|d_R(H)|=2³⁰ et |∑d_R(H)|=0. Dans la boule entière, trois portes permettent d’ajouter x₁x₂x₃ aux 128 octets de chaque signature connue et de compléter sa classe. Ces classes contiennent ensemble 2³¹ fonctions et chacune y a d_R(E₁₀₄)=0. À 80 variables, le même raisonnement sur toutes les variables donne respectivement 2³²⁴² et 2³²⁴³ fonctions. [[2 - Constatations du laboratoire/2026-11-28-biais-cubique-et-paires|Appariement initial]] · [[2 - Constatations du laboratoire/2026-11-28-couplage-par-masques-cubiques|Comparaison des masques]]

**Voie directe et quantité manquante.** Pour tout n≥4, m≥1 posons d=n−2 et g_F(y)=⊕_{a,b}F(a,b,y). Les rapports B et C retrouvent Dₘ/Vₘ=1−2μ/d, où μ est l’influence totale moyenne de g_F pour F uniforme dans Eₘ. La moyenne tient compte du nombre de fonctions F ayant chaque image. Le seuil à 52 équivaut à μ∈[95/4,105/4]. En taille, il faut encore contrôler le solde de E_M privé de E_s. Si B_haut désigne le biais moyen de cette partie, |D_M/V_M−B_haut|≤2V_s/V_M. La contribution omise doit être comprise dans la marge pour conclure au seuil exact. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022-audit.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-biais-cubique-et-paires|Que reste-t-il du biais cubique après appariement des fonctions ?]] (borne au rayon exact la contribution des petites tailles au biais de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-couplage-par-masques-cubiques|Quels masques suffisent à apparier la boule à quatre entrées ?]] (sépare sur deux familles de signes opposés les deux sommes introduites dans)
- précise : [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Quelle loi suit le poids cubique dans toute la boule de circuits ?]] (exprime le premier moment en influences de la dérivée seconde de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-masse-relative-et-somme-signee.md`](../../../fiches/2026-11-28-masse-relative-et-somme-signee.md)
