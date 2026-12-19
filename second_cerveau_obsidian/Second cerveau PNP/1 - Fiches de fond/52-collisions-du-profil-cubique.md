---
aliases:
  - "Deux fonctions faciles ont-elles trop souvent le même profil cubique ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/52-collisions-du-profil-cubique.md"
---

# Deux fonctions faciles ont-elles trop souvent le même profil cubique ?

Statut — CYC-0017 clos au niveau 2 le 28 novembre 2026. La conjecture asymptotique C-169 sur les collisions du profil cubique reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, collision cubique, profil cubique, poids de Hamming, biais de parité, variation totale, fonctions distinctes  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment calculer la fréquence à laquelle deux fonctions donnent les mêmes bits sur les positions observées, même si ces bits dépendent les uns des autres ?** On compte les bits valant un sur toute la ligne de coefficients. À nombre fixé, les permutations rendent équiprobables tous les mots de ce poids. On mélange ces possibilités pour obtenir la probabilité de chaque profil observé, puis on la met au carré pour comparer deux tirages indépendants.

**Comment calculer l’excès de collisions du profil cubique à partir du poids total ?** Par permutation des n−2 directions, le mot complet conditionné à son poids est uniforme sur sa couche. La loi du préfixe s’obtient en mélangeant ces couches, puis on compare deux tirages indépendants avec remise.

**Des coordonnées cubiques individuellement équitables suffisent-elles au seuil de collision 1/16 ?** Sur la sous-famille des vecteurs de poids central, les coordonnées sont équitables mais corrélées. À n = 52, m = 104, le terme d’ordre deux vaut déjà 300/2401, au-dessus du seuil.

## En mots simples

On veut savoir à quelle fréquence deux tirages indépendants donnent la même suite de bits sur les positions observées. Sur la ligne entière, on peut échanger les positions sans changer les chances de tirage. Les suites qui ont le même nombre de bits à un sont donc aussi probables les unes que les autres. Si l’on connaît la fréquence de chacun de ces nombres, on peut calculer exactement la fréquence des coïncidences sur les positions observées. C’est cette répartition qui reste à déterminer.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la loi de toute la ligne de coefficients par la loi de son poids, puis compter les collisions sur les premières positions.
- **Sphère d’accueil** — probabilités
- **Outil** — Mélanger les lois uniformes à poids fixé avant de comparer deux tirages indépendants. — ancrage : « Par permutation des n−2 directions, le mot complet conditionné à son poids est uniforme sur sa couche. La loi du préfixe s’obtient en mélangeant ces couches, puis on compare deux tirages indépendants avec remise. »
- **Hypothèse qui rend l’outil applicable** — Les permutations des entrées observables préservent l’ensemble des fonctions et son tirage uniforme. — ancrage : « Toute permutation de ces ℓ entrées envoie les fonctions de Eₘ bijectivement sur Eₘ. »
- **Forme d’obstacle levé** — La probabilité d’un profil se calcule en conditionnant sur le poids total, même si ses bits sont corrélés. — ancrage : « Conditionnellement à J=j de masse positive, le vecteur complet est donc uniforme parmi les mots de poids j. »
- **Ce que l’outil ne donne pas** — Les calculs dans des sous-familles ne fixent pas la pondération sous le tirage uniforme de toutes les fonctions admissibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**À l’ouverture du cycle, le 28 novembre 2026**, les identités et les témoins sur papier attendaient l’examen du contradicteur et les contrôles finis étaient reproductibles. La fiche conserve ces calculs d’ouverture. À la clôture, l’audit a validé au niveau 3 sur papier la réduction des collisions à la loi du poids cubique. [Journal d’ouverture](../../../laboratoire/08_DECISIONS/RESEARCH_LOG.md) · [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Fiche 54 sur la loi du poids cubique]] · [Bilan de CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Lemme figé.** Pour tout c≥1, tout β∈(0,1/4] et tout n₀≥4, existe-t-il n≥n₀ avec m=⌊2^(βn)/(cn)⌋−n−1≥n et X=K Pr[Y(F)=Y(G)]−1≤1/16 ? F et G sont indépendantes et uniformes sur toutes les fonctions distinctes réalisables avec au plus m portes binaires générales et partage libre, diagonale comprise. On a k=⌊(n−2)/2⌋ et K=2ᵏ. Y désigne les coefficients de x₁x₂xᵢ pour i=3,…,k+2. Le seuil implique TV(loi(Y),Uₖ)≤1/8 par Cauchy–Schwarz. Pour régler C-145 par cette répartition du budget d’erreur, l’écart quadratique conditionnel doit également être ≤1/8 sur les mêmes longueurs. Une violation stricte du seuil de collision à toute longueur assez grande pour un couple fixé réfuterait seulement le certificat choisi. [Énoncé](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Comparaison des pistes et sources primaires](../../../laboratoire/01_PROBLEM/cycle-0017/litterature.md)

**Réduction exacte au poids d’une ligne de coefficients.** Prendre ℓ=n−2 et relever les ℓ coefficients t₁₂ᵢ, i=3,…,n. Soit J leur poids total. Toute permutation de ces ℓ entrées envoie les fonctions de Eₘ bijectivement sur Eₘ. Conditionnellement à J=j de masse positive, le vecteur complet est donc uniforme parmi les mots de poids j. Si un profil étiqueté y des k premières positions est de poids s, sa probabilité est
$$
p_s=\sum_{j=0}^{\ell}\Pr[J=j]\,\frac{\binom{\ell-k}{j-s}}{\binom{\ell}{j}},\qquad
X=K\sum_{s=0}^k\binom{k}{s}p_s^2-1 .
$$
Une binomiale hors domaine vaut zéro. Le carré s’applique après mélange sur j et avant la somme sur les étiquettes. La loi du poids J, sous les fonctions distinctes de la boule entière, reste à estimer. [Carte des obligations](../../../laboratoire/01_PROBLEM/cycle-0017/carte.md)

Pour un sous-ensemble R de r coordonnées observées, poser bᵣ=E[(−1)^(∑_{i∈R}Yᵢ)]. L’échangeabilité permet de ne garder que r. En sommant les caractères de Y(F)⊕Y(G), on obtient K lorsque les deux profils sont égaux et zéro autrement. L’indépendance donne donc X=∑_{r=1}^k binom(k,r)bᵣ². Avec J fixé, le numérateur du biais est ∑ⱼ (−1)ʲ binom(J,j)binom(ℓ−J,r−j) et son dénominateur est binom(ℓ,r). Pour r=1, b₁=E[ℓ−2J]/ℓ. Pour r=2, le carré de la somme des ℓ signes contient ℓ termes diagonaux égaux à un et ℓ(ℓ−1) termes ordonnés distincts. Ainsi b₂=(E[(ℓ−2J)²]−ℓ)/(ℓ(ℓ−1)). Pour k≥2, le candidat requiert déjà k b₁²+binom(k,2)b₂²≤1/16 à toute bonne longueur. À n=52 cela impose |E[J]−25|≤5/4 et |E[(J−25)²]−25/2|≤2450/(16√300) sous la loi réelle. Il s’agit de conditions nécessaires à cette longueur. [Calcul rationnel des deux représentations](../../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py)

**Contrôle sur la boule entière.** À n=m=4, les 13 624 fonctions se répartissent par poids J en 5080, 6560 et 1984. Sur la coordonnée observée, les deux masses ont pour numérateurs 8360 et 5264. Il y a exactement 97 599 296 paires ordonnées en collision et X=149769/2900209<1/16. L’énumération vérifie aussi à n=6 pour m=1,2 les excès 3 et 969691/373321. Les trois calculs par étiquettes, par poids total et par biais concordent. Ces budgets sont hors du calendrier en c,β. [Sorties reproductibles](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt) · [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Énumération auditée du cycle 15]]

**Test à marges équitables.** Prendre les fonctions x₁x₂∑ᵢvᵢxᵢ sur tous les vecteurs v de poids central parmi les ℓ bits, les deux poids adjacents si ℓ est impair. Chaque fonction coûte au plus |v|+1 portes dès |v|≥1. Toutes sont distinctes. Sous l’uniforme de cette sous-famille, chaque bit cubique est équitable, mais b₂ vaut −1/(ℓ−1) si ℓ est pair et −1/ℓ sinon. Pour c=1, β=1/4, n=52, m=104, le seul terme d’ordre deux vaut 300/2401>1/16. Pour chaque couple admis et tout n assez grand, le budget contient la sous-famille et ce terme tend vers 1/8. La sous-famille démontre la limite d’un argument par les marges. Son poids effectif dans la boule entière reste inconnu. [Sortie à 52 et 53 variables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

**Petite variation et grandes collisions au budget exact.** Pour k≥4 poser r=⌊k/4⌋. Prendre une fois chacune des K² corrections q(z,y)=x₁(L_z+x₂L_y) de CYC-0015. Elles forment une classe complète et leur loi jointe est uniforme. Dans k autres entrées W, hors des deux pivots et des k entrées observées, former les K²−1 polynômes non nuls L_a(W)+x₁L_b(W). L’unicité des coefficients les distingue et chacun a profil (0,0). Prendre les S=K²/2ʳ premiers selon l’ordre 1≤a+Kb≤S. La correction coûte au plus k+2 portes et le nouveau polynôme au plus 2k. La famille est donc dans Eₘ dès m≥n. Le renommage des indices observés la préserve, de même que x₂↦1+x₂, qui envoie la correction (z,y) sur (z⊕y,y) et fixe les termes ajoutés.

Avec α=S/(K²+S)=1/(1+2ʳ), la loi cubique est (1−α)Uₖ+αδ₀. Sa variation totale vaut α(1−1/K). Son excès de collision vaut (K−1)α², ce qui découle aussi de bᵣ′=α pour chaque parité non triviale d’ordre r′. Le premier écart de C-145, TV(loi(Z,Y),Uₖ×loi(Y)), vaut également α(1−1/K), puisque les deux lois ont une composante uniforme commune et que leurs résidus sont δ₀₀ et Uₖ×δ₀. Pour tout couple c,β fixé, à toute longueur assez grande, cette famille tient au budget, sa somme de variations tend vers zéro et son excès de collision diverge. À n=52, m=104, chaque variation vaut (1−2⁻²⁵)/65 et X=(2²⁵−1)/65². Le témoin sépare la condition suffisante de sa réciproque, y compris pour la somme des écarts. La pondération particulière donnée par l’uniforme de Eₘ reste l’objet du lemme. [Programme et témoins de circuits](../../../laboratoire/07_EXPERIMENTS/collisions_cubiques.py) · [Valeurs à 52 et 64 variables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-ouverture.txt)

**Portée extérieure.** Le profil cubique est conservé par le masque quadratique de CYC-0011. Une borne pour tous les événements de cette projection ne contrôlerait encore qu’une partie des tests du quotient à n·2ⁿ portes. Pour appliquer la magnification, il resterait à atteindre la borne extérieure N^(1+ε) avec les quantificateurs du théorème 1.4, N=2ⁿ. [Bilan de CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md) · [Oliveira, Pich et Santhanam](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

## Liaisons

- précise : [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Combien de fonctions réalisent chaque profil quand le budget croît ?]] (distingue la variation de la collision sur les classes des profils étudiées dans)
- précise : [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Combien de fonctions faciles ont le même profil quadratique et cubique ?]] (isole la marginale cubique de la projection mixte définie dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/52-collisions-du-profil-cubique.md`](../../../fiches/52-collisions-du-profil-cubique.md)
