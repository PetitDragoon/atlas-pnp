---
aliases:
  - "Combien de fonctions réalisent chaque profil quand le budget croît ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/50-effectifs-et-frequences-des-profils.md"
---

# Combien de fonctions réalisent chaque profil quand le budget croît ?

Statut — Sous-résultats audités au niveau 3. Cycle au niveau 2 sur la conjecture de fréquence C-145, ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, masse des profils, classe additive complète, classe partielle, variation totale, collisions, multiplexeur, fonctions distinctes  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Si chaque profil est réalisé par beaucoup de fonctions, comment savoir lesquels sont les plus fréquents parmi toutes les fonctions admissibles ?** On regroupe les fonctions en classes de corrections. Chaque classe complète contribue une fois à chaque profil et sa contribution est donc uniforme. Le déséquilibre dépend de la proportion de fonctions dans les classes partielles et de la répartition des profils dans ces classes.

**L’abondance des fonctions dans chaque profil mixte entraîne-t-elle des fréquences presque uniformes ?** Une sous-famille construite conserve un logarithme d’effectif Θ(m log₂ m) dans chaque fibre et les deux symétries étudiées, alors que la somme des distances tend vers deux.

**Que sait-on effectivement sur les effectifs de profils à n = 52 et m = 104 ?** Chaque profil contient plus de 2²⁵⁰ fonctions distinctes grâce à des classes complètes de corrections. Le poids de ces classes dans la boule entière et le verdict de fréquence restent inconnus.

## En mots simples

Beaucoup de fonctions peuvent donner chacun des profils observés. Cela laisse ouverte la part de chaque profil dans l’ensemble des fonctions. Certaines fonctions se rangent en groupes qui contiennent exactement une représentante de chaque profil. Ces groupes contribuent à parts égales à tous les profils. Pour mesurer le déséquilibre total, il reste à connaître le poids et la répartition des groupes incomplets.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Partager les fonctions selon que leur classe de corrections est complète ou partielle et isoler la contribution des classes partielles.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Les corrections forment un espace qui parcourt une fois tous les profils. — ancrage : « Les 4ᵏ corrections forment un espace L qui visite chaque profil une fois. »
- **Hypothèse qui rend l’outil applicable** — On tire uniformément parmi les fonctions distinctes, de sorte qu’une classe complète donne le même poids à chaque profil. — ancrage : « Sous l’uniforme des fonctions distinctes, chaque classe complète contribue exactement une fois à chacun des profils. »
- **Forme d’obstacle levé** — Les classes complètes construites assurent simultanément de grands effectifs dans chaque profil au budget fixé. — ancrage : « Pour tout n assez grand et simultanément pour tout profil p de la projection mixte de CYC-0011, le logarithme binaire du nombre de fonctions de profil p est Θ(m log₂ m). »
- **Ce que l’outil ne donne pas** — De grands effectifs dans chaque profil restent compatibles avec des fréquences très inégales dans une sous-famille.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Quantificateurs et effectifs.** Pour chaque c≥1 et 0<β≤1/4 fixés, poser m=⌊2^(βn)/(cn)⌋−n−1 et k=⌊(n−2)/2⌋. Pour tout n assez grand et simultanément pour tout profil p de la projection mixte de CYC-0011, le logarithme binaire du nombre de fonctions de profil p est Θ(m log₂ m). On compte une fois chaque fonction réalisable avec au plus m portes binaires générales, avec partage libre. Chaque p prescrit les coefficients de x₁xᵢ et x₁x₂xᵢ, pour i=3,…,k+2. [Démonstration, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0015.md) · [Énoncé de fréquence](../../../laboratoire/01_PROBLEM/cycle-0015/spec.md)

**Construction.** Une correction qₚ de profil p coûte au plus k+2 portes. Les 4ᵏ corrections forment un espace L qui visite chaque profil une fois. Poser d=⌊log₂((m−k−3)/5)⌋ et M=2ᵈ. À partir d’un rang, M est d’ordre m et deux champs disjoints a,b de d bits tiennent hors des deux premières entrées. Pour toute application g sur M adresses, la fonction qui teste b=g(a) a profil nul. Un circuit fabrique les M indicatrices de b en 2M−3 portes et sélectionne la bonne selon a en 3(M−1) portes. Ajouter qₚ tient encore dans m portes. Les Mᴹ graphes distincts appartiennent à Mᴹ classes distinctes entièrement contenues dans Eₘ. Le codage topologique des circuits donne le majorant de même ordre logarithmique. Les constantes multiplicatives à l’intérieur du logarithme laissent inconnues les fréquences après division par |Eₘ|. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0015.md) · [Circuits vérifiés](../../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py)

**Identité de fréquences.** Écrire λ pour la proportion des fonctions de Eₘ dont la classe modulo L est complète. Sous l’uniforme des fonctions distinctes, chaque classe complète contribue exactement une fois à chacun des profils. Lorsque λ<1, appeler σ la loi conditionnelle de la projection sur les fonctions restantes et U l’uniforme sur k bits. Alors, au même n,m, la somme des deux écarts vaut
$$
(1-\lambda)\bigl[\mathrm{TV}(\sigma,U\times\sigma_Y)+\mathrm{TV}(\sigma_Y,U)\bigr].
$$
Pour λ=1, les distances sont nulles. Ainsi λ≥7/8 suffit, et λ≥|Eₘ₋ₖ₋₃|/|Eₘ| dès m≥k+3. Une preuve de C-145 pourrait exploiter des compensations entre classes partielles, même avec une faible proportion de classes complètes. [Comparaison de A, B et C](../../../laboratoire/01_PROBLEM/cycle-0015/confrontation.md) · [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Calculs d’ouverture]]

**Un témoin qui départage les méthodes.** Pour n=m=4, les 13 624 fonctions forment 760 classes complètes de quatre éléments et des classes partielles. La somme exacte des deux écarts vaut 361/1703<1/4, pour λ=380/1703<7/8. Les deux divergences du χ² valent 22445/355927 et 149769/2900209. Leurs racines sont respectivement inférieures à 13/50 et 6/25, ce qui certifie aussi le seuil par la méthode de A. L’essai réfute la nécessité de λ≥7/8 pour les boules de circuits en général. Son budget est hors du calendrier en c et β à quatre variables. Il faudrait un argument propre aux longueurs du calendrier pour y établir ou réfuter une réciproque particulière. [Énumération et classes](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-experience.md) · [Vérification indépendante des deux moments à partir des effectifs](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-collisions.md)

**Longueur admissible.** Au point c=1, β=1/4, n=52, m=104, chaque profil contient au moins 106 ∑_{j=0}^{38} binom(1301,j)>2²⁵⁰ fonctions. Les choix d’au plus 38 monômes quadratiques hors projection, d’un terme linéaire optionnel et d’une constante sont distincts dans leur forme multilinéaire. Chaque choix donne une classe complète. Le verdict de fréquence à cette longueur reste inconnu. [Témoin à 104 portes et nombre entier](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-classes.txt)

**Ce que perd le passage aux logarithmes.** Le contradicteur conserve intégralement ⌊√H⌋ classes parmi les H=Mᴹ classes de graphes et retient seulement le graphe de profil zéro dans chacune des autres. Les champs d’adresse peuvent être placés hors des indices observés. Cette sous-famille de la boule respecte les deux symétries et l’ordre Θ(m log₂ m) dans chaque fibre, alors que la somme des distances tend vers 2. À n=64, c=1, β=1/4, le budget est m=959 et chaque fonction construite admet un circuit d’au plus 668 portes. L’effectif de la fibre zéro vaut 2⁸⁹⁶ et celui de chacune des autres 2⁴⁴⁸. Le complément dans Eₘ pourrait compenser ce déséquilibre. [Contre-exemple du contradicteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0015.md) · [Calcul exact à 64 variables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-contradiction.md)

**Portée pour la séparation.** C-145 demande que la somme des deux distances soit au plus 1/4 à des longueurs arbitrairement grandes pour chaque couple fixé. Sa réfutation demanderait une violation stricte à toutes les longueurs d’une queue pour un même couple. Même un succès sur cette projection laisserait à traiter les autres tests du quotient dans le budget n·2ⁿ de CYC-0011, puis à obtenir le seuil N^(1+ε) de magnification pour N=2ⁿ. [[1 - Fiches de fond/42-deux-avantages-au-meme-n|Critère de CYC-0011]] · [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

[Rapport de décision](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015.md) · [Audit indépendant](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015-audit.md)

## Liaisons

- précise : [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Combien de fonctions faciles ont le même profil quadratique et cubique ?]] (calcule les effectifs et teste une condition suffisante sur les masses proposées dans)
- précise : [[1 - Fiches de fond/42-deux-avantages-au-meme-n|À quelle longueur les deux tests de Gap-MCSP distinguent-ils ensemble ?]] (quantifie chaque fibre de la projection mixte construite dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/50-effectifs-et-frequences-des-profils.md`](../../../fiches/50-effectifs-et-frequences-des-profils.md)
