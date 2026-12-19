---
aliases:
  - "Quelle loi suit le poids cubique dans toute la boule de circuits ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/54-loi-du-poids-cubique-dans-la-boule.md"
---

# Quelle loi suit le poids cubique dans toute la boule de circuits ?

Statut — Résultats circonscrits audités au niveau 3 sur papier. CYC-0017 clos au niveau 2 sur la conjecture C-169, ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, poids cubique, sensibilité locale, collision cubique, face constante, couplage maximum, variables essentielles, énergie moyenne  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment calculer la fréquence des coïncidences entre deux profils quand chaque fonction est comptée une seule fois ?** On groupe les profils complets selon leur nombre de coefficients non nuls. La symétrie des directions donne alors la fréquence de chaque préfixe. Pour deux tirages indépendants, il faut mettre au carré ces fréquences après avoir mélangé les fonctions.

**Comment la différence seconde d’une fonction booléenne décrit-elle le poids de sa ligne cubique ?** Pour m ≥ 1, translater les entrées conserve la boule de circuits. Le poids a donc la loi du nombre de voisins où change la différence seconde en un sommet uniforme, avec fonction elle aussi tirée uniformément.

**Pourquoi faut-il mélanger les lois des fonctions avant de calculer leur énergie de collision ?** À n = m = 4, l’énergie moyenne par translation vaut 1023/1703, alors que l’excès de collision après mélange vaut 149769/2900209, inférieur à 1/16. Les orbites se compensent.

## En mots simples

Chaque fonction compte une fois, même si plusieurs circuits la calculent. On veut savoir à quelle fréquence deux fonctions tirées au hasard donnent le même début de profil. On peut d’abord compter les directions dans lesquelles une valeur change autour d’un point. La répartition de ce nombre détermine alors les fréquences recherchées. Deux groupes de fonctions peuvent favoriser des profils différents, si bien que les coïncidences fréquentes dans chaque groupe deviennent rares une fois les groupes mélangés.

## Ce qui a débloqué

- **Familles** — invariants, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Lire le poids des coefficients cubiques comme un nombre de changements autour d’un sommet choisi au hasard.
- **Sphère d’accueil** — probabilités
- **Outil** — Exploiter la bijection sur les fonctions donnée par la translation des entrées. — ancrage : « Cela vient de la bijection induite sur les fonctions par translation des entrées. »
- **Hypothèse qui rend l’outil applicable** — Avec au moins une porte autorisée, la population de fonctions reste stable quand on translate les entrées. — ancrage : « Pour m ≥ 1, translater les entrées conserve la boule de circuits. »
- **Forme d’obstacle levé** — Il fallait obtenir la loi du poids cubique sur toute la boule en observant les variations locales de la différence seconde. — ancrage : « Pour m≥1, la loi de J est celle du nombre de voisins d’un sommet uniforme où h change de valeur, lorsque F est également uniforme dans la boule. »
- **Ce que l’outil ne donne pas** — Les effectifs de deux familles construites et l’énergie moyenne ne tranchent pas le seuil demandé pour la population entière.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Population étudiée.** Pour des entiers n≥4 et m≥0, Eₘ(n) contient une fois chaque fonction de n entrées réalisable avec au plus m portes binaires générales, avec constantes gratuites et partage libre. Poser ℓ=n−2, k=⌊ℓ/2⌋, K=2ᵏ, et relever le vecteur complet des ℓ coefficients de x₁x₂zᵢ. J en est le poids et Y le préfixe de k bits. Deux tirages uniformes indépendants F,G dans la boule, avec remise, définissent X=K Pr[Y(F)=Y(G)]−1. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

**Loi exacte.** La différence seconde h(z)=⊕ᵤ,ᵥ F(u,v,z) a pour coefficients linéaires le vecteur complet. Pour m≥1, la loi de J est celle du nombre de voisins d’un sommet uniforme où h change de valeur, lorsque F est également uniforme dans la boule. Cela vient de la bijection induite sur les fonctions par translation des entrées. Si Pⱼ=Pr[J=j], chaque profil étiqueté y de poids s a probabilité pₛ=∑ⱼPⱼ binom(ℓ−k,j−s)/binom(ℓ,j), par permutation des directions. Ainsi X=K∑ₛbinom(k,s)pₛ²−1. Le carré vient après le mélange des fonctions. Si q_F est la loi du profil de F par translation seule, l’énergie moyenne K E_F∑q_F²−1 dépasse X de K E_F∑(q_F−p)². [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md) · [[1 - Fiches de fond/52-collisions-du-profil-cubique|Lien avec les biais de parité]]

**Effectifs par poids.** Pour tout n≥4, m≥n, poser H=4Mℓ |Eₘ₋ₙ(n−1)|, où Mℓ compte les couplages maximums des ℓ indices. Chaque mot cubique complet a au moins H réalisations dans la boule. Pour chaque couplage, les produits sur ses paires donnent les termes quartiques de F après multiplication par x₁x₂. La translation fixe les bits cubiques dans les paires. Le sommet libre en dimension impaire reçoit son bit par un terme linéaire de h. Un fond g indépendant de x₁ se récupère en fixant x₁=0. La famille construite contient donc exactement H binom(ℓ,j) fonctions de poids j. Elle fournit une composante binomiale de poids 2^ℓH/|Eₘ(n)| dans la loi entière.

Une deuxième famille regroupe les fonctions constantes sur au moins une face zᵢ=0. Pour m≥n, elle a cardinal L=2∑_{s=1}^ℓ(−1)^{s+1}binom(ℓ,s)|Eₘ₋ₛ(n−s)|. Soit B le nombre de fonctions dans Eₘ₋₁(n−1) dont le coefficient x₁x₂ vaut 1. La famille contient exactement L−2ℓB fonctions de poids 0 et 2ℓB de poids 1. Toutes les autres couches y sont vides. À partir de ℓ=4, les deux familles sont disjointes, car un terme quartique de couplage survit sur chaque face. En notant A=|Eₘ(n)|, on en déduit pour toute la boule
$$
A P_j\ \ge\ H\binom{\ell}{j}+\mathbf1_{j=0}(L-2\ell B)+\mathbf1_{j=1}\,2\ell B.
$$
À n=52 et m=104, chaque mot de 50 bits compte plus de 2²⁹³ réalisations. Le minorant entier par mot est 4·49!!·104·∑_{r=0}^{26}binom(1275,r). Le nombre total de fonctions dans la boule et les effectifs du complément des familles construites restent inconnus à cette longueur. [Preuve des deux comptages](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md) · [Circuits et sortie entière](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-poids.txt)

**Vérifications et réfutations de réciproques.** À n=m=4, les poids 0,1,2 ont exactement 5080, 6560 et 1984 réalisations. Les faces en apportent 448,448,0. La fibre Y=0 contient 8360 fonctions. Le recouvrement entre les fonctions ignorant x₁ et celles constantes sur la face cachée compte 32 éléments. L’énergie moyenne 1023/1703 dépasse 1/16, alors que X=149769/2900209 est inférieur au seuil. À n=52, les fonctions x₁x₂(w·z) ont chacune une énergie maximale par translation et leur tirage uniforme a X=0. Cette contre-épreuve est une sous-famille du calendrier. Pour déduire les collisions d’une forte énergie moyenne, il faudrait aussi contrôler les compensations entre les orbites. [Expérience exhaustive](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0017.md) · [Vérification des recouvrements](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-contradiction.md)

**Quand le budget change avec n.** Dans toute la boule, un poids positif exige que les deux pivots soient essentiels. Le support essentiel est échangeable et comporte au plus m+1 variables. Par conséquent Pr[J>0]≤m(m+1)/(n(n−1)). Pour m=o(n), on obtient Pr[J=0]→1 et X/(K−1)→1. Le calendrier du candidat, m=⌊2^(βn)/(cn)⌋−n−1 avec c≥1, 0<β≤1/4 fixés, impose m/n→∞. Pour le résoudre, il manque une borne sur les fréquences Pⱼ assurant X≤1/16 à des longueurs arbitrairement grandes pour chaque couple fixé, ou une violation stricte à toute grande longueur d’un même couple. La conséquence positive serait TV(loi(Y),Uₖ)≤1/8 à ces longueurs. Il resterait l’écart quadratique de C-145, puis les autres tests du quotient et le seuil extérieur de magnification. [Réponse du rédacteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0017-reponse.md) · [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Loi du cycle précédent]] · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

[Audit indépendant du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017-audit.md)

## Liaisons

- précise : [[1 - Fiches de fond/52-collisions-du-profil-cubique|Deux fonctions faciles ont-elles trop souvent le même profil cubique ?]] (décompose par faces et par couplages la loi de poids proposée dans)
- précise : [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Combien de fonctions réalisent chaque profil quand le budget croît ?]] (compte les composantes binomiales du vecteur cubique complet au-delà du profil projeté de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/54-loi-du-poids-cubique-dans-la-boule.md`](../../../fiches/54-loi-du-poids-cubique-dans-la-boule.md)
