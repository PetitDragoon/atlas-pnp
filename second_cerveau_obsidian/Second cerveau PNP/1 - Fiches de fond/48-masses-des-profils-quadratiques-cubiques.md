---
aliases:
  - "Combien de fonctions faciles ont le même profil quadratique et cubique ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/48-masses-des-profils-quadratiques-cubiques.md"
---

# Combien de fonctions faciles ont le même profil quadratique et cubique ?

Statut — CYC-0015 clos au niveau 2 le 28 novembre 2026. La conjecture asymptotique C-145 sur les fréquences des profils reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, masse des profils, quotient affine, masque quadratique, coefficient cubique, fonctions distinctes, orbite, variation totale  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment savoir si un bit vaut aussi souvent zéro que un lorsqu’on a déjà fixé une partie des coefficients de la fonction ?** On apparie les fonctions de même profil cubique en complémentant une entrée. Là où le coefficient cubique vaut un, cette opération échange les deux valeurs du bit quadratique. L’égalité des effectifs donne une probabilité conditionnelle d’un demi pour ce bit.

**Quelle involution équilibre certains coefficients quadratiques conditionnellement au profil cubique ?** Complémenter x₂ permute les fonctions de la boule pour m ≥ 1. La transformation conserve y et envoie le profil z sur z ⊕ y, ce qui apparie les fibres avec la même masse.

**L’équilibre bit par bit de z lorsque y est tout à un garantit-il une loi uniforme sur les profils ?** À n = 52, le profil y de 25 uns existe, et chaque bit de z y vaut un avec probabilité 1/2. Les fréquences conjointes de ces bits et la masse absolue de la fibre restent à déterminer.

## En mots simples

On rassemble les fonctions qui ont les mêmes valeurs pour une première liste de coefficients. Dans chaque groupe, changer le sens d’une entrée permet d’apparier les fonctions. Pour certaines positions de la seconde liste, ce changement échange zéro et un dans chaque paire. Ces deux valeurs apparaissent donc aussi souvent à chacune de ces positions. Il reste à savoir à quelle fréquence plusieurs valeurs apparaissent ensemble.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Apparier les fonctions par complémentation de la deuxième entrée et compter dans chaque fibre du profil cubique.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Complémenter la deuxième entrée définit une involution de l’ensemble des fonctions admissibles. — ancrage : « Pour m≥1, substituer x₂+1 à x₂ est une involution de Eₘ. »
- **Hypothèse qui rend l’outil applicable** — La fibre cubique est occupée et le coefficient cubique correspondant au bit étudié vaut un. — ancrage : « Pour chaque y de masse positive et chaque i tel que yᵢ=1, les fonctions avec Zᵢ=0 s’apparient bijectivement avec celles où Zᵢ=1, même après avoir fixé les bits de Z hors du support de y dans une fibre occupée. »
- **Forme d’obstacle levé** — L’équilibre d’un bit se démontre dans toute la fibre sans connaître sa fréquence absolue. — ancrage : « La bijection sur **toutes** les fonctions de cette fibre donne la probabilité 1/2 pour chacun des 25 bits. »
- **Ce que l’outil ne donne pas** — L’appariement compare les deux membres de chaque paire et laisse le poids des différentes paires indéterminé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**À l’ouverture du cycle, le 28 novembre 2026**, les identités sur papier attendaient l’examen du contradicteur et les calibrations finies étaient reproductibles. La fiche conserve ces calculs d’ouverture. À la clôture, l’audit a validé au niveau 3 sur papier les identités de distance et l’involution décrites ci-dessous. [Journal d’ouverture](../../../laboratoire/08_DECISIONS/RESEARCH_LOG.md) · [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Fiche 50 sur les effectifs et les fréquences]] · [Bilan de CYC-0015](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015.md)

**Lemme proposé.** Pour tout réel c≥1, tout réel β∈(0,1/4] et tout entier n₀≥4, il existe n≥n₀ avec m=⌊2^(βn)/(cn)⌋−n−1≥n tel que les deux distances ci-dessous, mesurées à ce même n, aient une somme au plus 1/4. Pour chaque couple fixé, m/n tend vers l’infini. L’ensemble Eₘ contient les fonctions distinctes calculables par un DAG général sur n entrées, d’au plus m portes binaires arbitraires, avec constantes gratuites et partage libre. Sous l’uniforme de Eₘ, ρ est la loi de (Z,Y), où Zᵢ et Yᵢ sont les coefficients de x₁xᵢ et x₁x₂xᵢ pour 3≤i≤k+2, k=⌊(n−2)/2⌋. Écrire Uₖ pour l’uniforme sur k bits et ρᵧ pour la marginale cubique. Les distances sont TV(ρ,Uₖ×ρᵧ) et TV(ρᵧ,Uₖ). [Énoncé figé](../../../laboratoire/01_PROBLEM/cycle-0015/spec.md)

**Comptage exact.** Poser A=|Eₘ| et K=2ᵏ. Relever s=|Y|, u=|Z∩Y| et v=|Z∖Y| en identifiant un vecteur à son support. Noter hₛᵤᵥ le nombre de fonctions de cette classe et Hₛ la somme à s fixé. Toute permutation des variables observées induit une bijection sur Eₘ. Deux profils étiquetés ayant les mêmes quatre effectifs u, s−u, v et k−s−v se correspondent par une telle permutation. Une classe contient donc L=binom(k,s)w profils de même masse, avec w=binom(s,u)binom(k−s,v).

Sous la loi d’origine, la classe a pour masse hₛᵤᵥ/A. Le masque quadratique uniformise Z indépendamment de Y et lui donne la masse wHₛ/(KA). Pour la comparaison marginale, la classe |Y|=s passe de Hₛ/A à binom(k,s)/K sous l’uniforme. Dans chaque classe les différences ont le même signe. Les deux distances valent donc D₁/(2KA) et D₂/(2KA), où

$$D_1=\sum_{s,u,v}|K h_{suv}-wH_s|, \qquad D_2=\sum_s|KH_s-\tbinom{k}{s}A|.$$

Le seuil entier est 2(D₁+D₂)≤KA. Le regroupement donne binom(k+3,3) classes, y compris les classes vides. Le calcul de leurs effectifs exige encore de compter les fonctions. [Carte des obligations](../../../laboratoire/01_PROBLEM/cycle-0015/carte.md) · [Sources et comparaison avec la voie des collisions](../../../laboratoire/01_PROBLEM/cycle-0015/litterature.md)

**Une égalité de masses en régime croissant.** Pour m≥1, substituer x₂+1 à x₂ est une involution de Eₘ. Pour chaque porte qui lit directement x₂, on compose sa table binaire avec la complémentation sur chaque entrée concernée. Si la sortie est directement x₂, son complément coûte une porte. Écrire F=F₀+x₂F₁ avec F₀,F₁ indépendants de x₂. La substitution donne (F₀+F₁)+x₂F₁. Elle transporte donc la fibre (z,y) sur (z⊕y,y). En particulier hₛᵤᵥ=hₛ,ₛ₋ᵤ,ᵥ. Pour chaque y de masse positive et chaque i tel que yᵢ=1, les fonctions avec Zᵢ=0 s’apparient bijectivement avec celles où Zᵢ=1, même après avoir fixé les bits de Z hors du support de y dans une fibre occupée. La probabilité conditionnelle vaut exactement 1/2.

À c=1, β=1/4, n=52, on a m=104 et k=25. La fonction x₁x₂(x₃+⋯+x₂₇) réalise (0²⁵,1²⁵) avec 24 XOR et deux ET. Le programme relit ses 50 coefficients avant et après substitution. Le témoin prouve que le conditionnement Y=1²⁵ a une masse positive. La bijection sur **toutes** les fonctions de cette fibre donne la probabilité 1/2 pour chacun des 25 bits. La fréquence absolue de Y=1²⁵ et les dépendances entre les bits restent à estimer. [Programme reproductible](../../../laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py) · [Sortie conservée](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

**Contrôle par énumération.** À n=6, toutes les tables de vérité réalisables avec au plus une ou deux portes sont dédupliquées. Le calcul sur les seize profils étiquetés et celui sur les dix classes donnent les mêmes valeurs.

| m | Fonctions | TV(ρ,Uₖ×ρᵧ) | TV(ρᵧ,Uₖ) | Somme |
|---:|---:|---:|---:|---:|
| 1 | 164 | 107/164 | 3/4 | 115/82 |
| 2 | 2 444 | 1425/2444 | 1705/2444 | 1565/1222 |

Les deux essais dépassent 1/4 et ont m<n. Ils vérifient le calcul des fréquences hors du domaine du lemme. [Effectifs des vingt classes des deux essais](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

**Échec d’une inférence d’indépendance.** Prendre k=2 et Y uniforme. Pour y≠11, tirer Z uniformément. Pour y=11, attribuer aux quatre valeurs de Z les poids (3,1,1,3)/8. Cette loi a support plein, est invariante par permutation des indices et par (z,y)↦(z⊕y,y). Les deux bits sont équitables sachant Y=11, mais la probabilité de Z=11 y vaut 3/8. Ce témoin abstrait réfute la déduction de l’indépendance à partir de ces symétries. Pour Eₘ, il reste à déterminer la masse relative des différentes paires {z,z⊕y} dans une même fibre cubique. [Vérification du témoin](../../../laboratoire/07_EXPERIMENTS/masses_profils_mixtes.py)

**Portée et abandon.** Les deux distances sont les maxima exacts sur les tests qui ne lisent que cette projection. CYC-0011 montre que tous ces tests tiennent dans le budget extérieur individuel n·2ⁿ. Leur somme minore Bₙ+Rₙ. Un dépassement strict de 1/4 à toute longueur suffisamment grande pour un couple fixé réfuterait le candidat et le critère de CYC-0011. Une preuve positive ne réglerait que la projection. Même le critère général de CYC-0011 donnerait à ces longueurs un minorant strict N log₂ N, avec N=2ⁿ. Le seuil N^(1+ε) de la magnification vers P ≠ NP reste ouvert. [[1 - Fiches de fond/42-deux-avantages-au-meme-n|Résultat audité de CYC-0011]] · [[1 - Fiches de fond/40-masque-quadratique-du-quotient-affine|Masque quadratique et quotient]] · [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

## Liaisons

- précise : [[1 - Fiches de fond/42-deux-avantages-au-meme-n|À quelle longueur les deux tests de Gap-MCSP distinguent-ils ensemble ?]] (calcule par orbites les deux distances sur la projection étudiée dans)
- prolonge : [[1 - Fiches de fond/40-masque-quadratique-du-quotient-affine|Quels circuits distinguent le quotient affine après un masque quadratique ?]] (prolonge en amont, en appariant les fibres du profil avant lui, le masque quadratique de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/48-masses-des-profils-quadratiques-cubiques.md`](../../../fiches/48-masses-des-profils-quadratiques-cubiques.md)
