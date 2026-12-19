---
aliases:
  - "Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-solde-du-passage-au-rayon-prescrit.md"
---

# Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?

Statut — C-238 ouverte. Identité sur le passage entier, bornes de familles et contrôles finis.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, tailles minimales adjacentes, orientation, solde signé, volume de la boule, corrélation des faces, graphe des octets, minterme  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment borner la différence entre les nombres de passages de signes opposés lorsque le changement augmente la taille d’un circuit d’une seule porte ?** On regroupe les fonctions par classes et on compte, dans chacune, l’excès des arêtes issues d’une position paire sur celles issues d’une position impaire. Chaque excès reçoit un poids donné par la parité moyenne des faces. Les classes de faible poids ont une contribution totale bornée, et la somme signée des autres reste à contrôler.

**Comment normaliser les orientations du passage M vers M+1 pour l’ajout du monôme cubique ?** On soustrait le nombre de sources de bit cubique un de celui des sources de bit zéro, de taille minimale exactement M et de partenaire à M+1. On divise ce solde par le volume de la boule entière V_M.

**Que garantit la construction à partir des fonds de taille exactement M−2 ?** Si L compte ces fonds sur n−3 entrées, elle donne 9L sources positives et injecte n(n−1)L fonctions dans la boule. Le secteur contribue donc au plus 9/[n(n−1)] au solde normalisé.

## En mots simples

Une modification peut faire passer un calcul d’une taille à la taille suivante. On compte ces passages avec des signes opposés selon la valeur de départ. En regroupant les passages, on peut écrire leur différence comme une somme dans laquelle chaque groupe a son propre poids. Les groupes de faible poids ont ensemble une contribution limitée. Il reste à savoir si les autres se compensent suffisamment aux tailles demandées.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Décrire le passage entier par des arêtes entre deux couches du cube des octets et par la parité moyenne des faces de chaque classe.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Moyenner par translation sur les mintermes et sur les faces d’évaluation. — ancrage : « Les translations sur les pivots parcourent les huit mintermes et celles des entrées restantes déplacent la face d’évaluation. »
- **Hypothèse qui rend l’outil applicable** — Une fois la classe fixée, la restriction aux trois pivots détermine toute la fonction. — ancrage : « Dans la classe R(x,z)=F(x,z)⊕F(x,0), l’octet u=F(·,0) détermine F. »
- **Forme d’obstacle levé** — La contribution totale des classes de faible corrélation est bornée grâce au nombre maximal de sorties par position. — ancrage : « À τ=1/(48√k), les classes de |ρ_R|≤τ contribuent ensemble en valeur absolue au plus τ, car le degré d’un octet intérieur est au plus huit. »
- **Ce que l’outil ne donne pas** — L’identité laisse à évaluer la partie de forte corrélation au rayon prescrit.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans les circuits généraux à portes binaires, constantes gratuites et partage libre, chaque fonction distincte est comptée une fois. Écrivons V=V_M(n) pour le cardinal de la boule, T(F)=F⊕x₁x₂x₃ et S={F de taille minimale M dont TF a taille minimale M+1}. Le solde Δ=P₀−P₁ de S est positif pour une extrémité intérieure de coefficient cubique nul. Pour chaque c≥1, 0<β≤1/4 fixés, C-238 demande |Δ|/V≤1/(24√k) à des longueurs arbitrairement grandes, M=⌊2^(βn)/(cn)⌋−n−1≥n et k=⌊(n−2)/2⌋. [Énoncé](../../../laboratoire/01_PROBLEM/cycle-0027/spec.md)

**Familles aux deux coûts exacts.** Soit L le nombre de fonds sur n−3 entrées de taille exactement M−2. Pour M≥n≥4, le rapport A construit 9L fonctions positives et injecte n(n−1)L fonctions distinctes dans la boule. Le secteur contribue donc au plus 9/[n(n−1)] à Δ/V. Il est non vide au rayon prescrit de toute grande longueur de chaque couple fixé, et aux deux repères 49 et 52 de (1,1/4). À M=n, retirer les familles disjointes de B et C, respectivement 2(n−3) et 6(n−3) extrémités de chaque signe, conserve exactement Δ. Ces deux prolongements ont des tailles 52 et 53 quand le repère à 52 exige 104 et 105. Les trois rapports laissent libre le solde de leur complément. [Rapport A](../../../laboratoire/03_EXPLORATION/TEAM_A/CYC-0027.md) · [Rapport B](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0027.md) · [Rapport C](../../../laboratoire/03_EXPLORATION/TEAM_C/CYC-0027.md)

**Contrôle à 49.** Les noyaux de coûts 4 et 5 prolongés par une partition des 45 dernières entrées ont exactement les coûts 49 et 50. Avec B₄₅ le nombre de ces partitions, le secteur d’ouverture a 2 896 B₄₅ extrémités positives et 1 584 B₄₅ négatives. Son solde interne vaut 41/140 de son effectif. Sa contribution au solde divisé par V₄₉ est comprise strictement entre 0 et 2⁻⁶⁰. Parmi les 736 extrémités de B et C, seize y figurent déjà, huit de chaque signe. A est disjointe des trois autres populations. Leur union apporte donc (9L+1 312 B₄₅)/V₄₉, strictement entre 0 et 3/784+2⁻⁶⁰. L’excès des autres fonctions demeure inconnu aux deux repères. [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Famille d’ouverture]] · [Contrôle par programme](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt)

**Identité du passage entier.** Écrire x pour les trois pivots et z pour les autres entrées. Dans la classe R(x,z)=F(x,z)⊕F(x,0), l’octet u=F(·,0) détermine F. Dans le cube des octets, prendre les arêtes joignant les deux couches de coûts M et M+1. C_R est le nombre d’arêtes issues d’un octet intérieur de poids pair moins celui des arêtes issues d’un octet intérieur de poids impair. Poser ρ_R=moyenne en z de (−1)^|R(·,z)|. Les translations sur les pivots parcourent les huit mintermes et celles des entrées restantes déplacent la face d’évaluation. Il en résulte Δ/V=(8V)⁻¹∑_R ρ_R C_R. À τ=1/(48√k), les classes de |ρ_R|≤τ contribuent ensemble en valeur absolue au plus τ, car le degré d’un octet intérieur est au plus huit. Il reste la somme **signée** des classes de |ρ_R|>τ. Hors calendrier, sur la boule entière à n=M=4, la première part est nulle et la seconde vaut 164/1703. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0027.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-experience.md)

**Condition de poursuite.** Une majoration en valeur absolue de cette seconde part par τ au rayon effectif, sur des longueurs arbitrairement grandes pour chaque couple fixé, suffirait pour C-238. Dans chaque classe de forte corrélation, apparier les arêtes d’orientations opposées en laisse |C_R|. Une injection de ⌈6√k⌉ copies de chacune de ces arêtes restantes dans E_M suffirait également. Construire un décodage pour des circuits généraux tout en respectant le budget M demeure ouvert. C-238 traite un des six termes du biais C-208. Pour C-169, les collisions imposent aussi des contraintes de rang supérieur. [[2 - Constatations du laboratoire/2026-11-28-masse-relative-et-somme-signee|Mémoire du biais et de ses rangs]] · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027-audit.md)

**Double comptage à taille inchangée.** Pour chacun des q=binom(n,3) triples de pivots, le nombre J d’arêtes restantes est le même par permutation des entrées. Si m(F) compte les couples (triple, minterme) restants de source F, alors ∑_{F∈E_M}m(F)=qJ. Une borne par source m(F)≤q/(6√k) suffirait pour J/(8V)≤τ. Cette borne, ou un décompte des contributions exceptionnelles qui donne la même majoration en moyenne, reste une question ouverte sur les circuits de taille effective M(n). [Proposition de suite](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Dans quel sens traverse-t-on la frontière de 49 à 50 portes ?]] (déduit le solde de l’union après comptage des recouvrements avec la famille de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-masse-relative-et-somme-signee|Quelle part du biais cubique les petites tailles peuvent-elles expliquer ?]] (isole par classe le reste signé du premier des six passages de)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-couplage-par-masques-cubiques|Quels masques suffisent à apparier la boule à quatre entrées ?]] (raffine les classes des trois pivots en un graphe entre deux couches de coûts de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-solde-du-passage-au-rayon-prescrit.md`](../../../fiches/2026-11-28-solde-du-passage-au-rayon-prescrit.md)
