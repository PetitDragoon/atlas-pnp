---
aliases:
  - "Quels circuits distinguent le quotient affine après un masque quadratique ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/40-masque-quadratique-du-quotient-affine.md"
---

# Quels circuits distinguent le quotient affine après un masque quadratique ?

Statut — Conjecture de CYC-0011 ouverte. Contrôles finis reproduits par la direction. Résultats partiels sur papier à l’ouverture.  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, quotient affine, masque quadratique, avantage de distinction, syndrome, variation totale, taille totale  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Peut-on rendre tout un groupe de bits uniforme sans perdre de vue les différences qu’un circuit pourrait encore détecter ailleurs ?** Un masque quadratique rend simultanément uniformes les bits aux adresses de poids deux. Un circuit qui lit ces seuls bits ne distingue plus la loi masquée de l’uniforme. À grande longueur, le support entier n’occupe qu’une fraction infime des résidus possibles et le coût d’un test qui exploite cette rareté reste ouvert.

**Quel effet un masque quadratique homogène aléatoire a-t-il sur le syndrome affine ?** Après interpolation aux pivots, on ajoute les valeurs du polynôme quadratique au syndrome. À n = 64, ses 2 016 coordonnées de poids deux deviennent conjointement uniformes dans la loi intermédiaire η.

**Pourquoi les deux écarts de distinction doivent-ils être contrôlés à la même longueur ?** L’inégalité triangulaire additionne à n fixé les écarts entre la loi initiale et η, puis entre η et l’uniforme. Les deux maxima autorisent des circuits différents mais disposent chacun du même budget n·2ⁿ.

## En mots simples

On ajoute des bits tirés au hasard de façon à brouiller certaines positions de la table. À chacune des positions choisies correspond un tirage indépendant. Même en lisant toutes ces positions ensemble, on les voit donc comme des bits tirés à pile ou face. La table entière garde pourtant des contraintes, et le nombre de portes nécessaires pour les exploiter reste à déterminer.

## Ce qui a débloqué

- **Familles** — transformation, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Insérer entre le résidu initial et l’uniforme la loi obtenue en ajoutant un polynôme quadratique homogène aléatoire.
- **Sphère d’accueil** — probabilités
- **Outil** — À chaque adresse de poids deux, la translation lit le coefficient quadratique correspondant. — ancrage : « À l’adresse eᵢ+eⱼ, la translation vaut exactement le coefficient hᵢⱼ. »
- **Hypothèse qui rend l’outil applicable** — Les coefficients ajoutés sont des bits indépendants et uniformes. — ancrage : « On ajoute aux bits du syndrome les valeurs d’un polynôme quadratique homogène dont les coefficients binaires sont indépendants et uniformes. »
- **Forme d’obstacle levé** — Même un test qui lit ensemble toutes les adresses de poids deux perd son avantage résiduel. — ancrage : « Tout test lisant uniquement ces coordonnées, quelle que soit sa taille, a un écart résiduel nul. »
- **Ce que l’outil ne donne pas** — L’uniformité de cette projection laisse subsister une forte différence sur le support entier.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Question.** Chaque fonction distincte de Eₘ est équiprobable. Son syndrome après interpolation affine aux pivots 0,e₁,…,eₙ a pour loi ν. On ajoute aux bits du syndrome les valeurs d’un polynôme quadratique homogène dont les coefficients binaires sont indépendants et uniformes. On obtient une loi intermédiaire η. Écrire U pour l’uniforme sur les syndromes et d pour l’avantage absolu maximal des DAG binaires généraux d’au plus nN portes totales, N=2ⁿ. Le candidat demande d(ν,η)+d(η,U)≤1/4 à des longueurs arbitrairement grandes pour chacun des couples fixés c≥1 et 0<β≤1/4. Les deux maxima doivent convenir ensemble au même n et peuvent utiliser deux circuits différents. On exige m=⌊2^(βn)/(cn)⌋−n−1≥n, condition éventuelle pour chaque couple. [Énoncé gelé et négation](../../../laboratoire/01_PROBLEM/cycle-0011/spec.md)

**Conséquence conditionnelle.** L’inégalité triangulaire appliquée à chaque DAG borne d(ν,U) par cette somme. La fixation des pivots transporte ensuite la majoration au même budget sur les tables de CYC-0009. Une preuve donnerait plus de N log₂ N portes à tout séparateur correct de Gap-MCSP aux longueurs retenues assez grandes. Le théorème de magnification exige pour son c universel un même ε>0 au seuil N^(1+ε) pour tout β>0 assez petit. [Transport audité](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009-audit.md) · [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

**Deux calibrations exhaustives.** À n=3, le syndrome a quatre bits aux adresses 3,5,6,7. Le premier test accepte quand leur parité est paire et qu’au plus un des trois premiers bits vaut 1. Huit portes suffisent. Le second prend leur XOR en trois portes. Pour chacune des deux comparaisons, son test atteint la distance de variation totale correspondante, calculée sur les seize syndromes. Les maxima affichés sont donc exacts sous le budget de 24 portes.

| m | B=d(ν,η) | R=d(η,U) | B+R | d(ν,U) |
|---|---:|---:|---:|---:|
| 1 | 1/2 | 1/2 | 1 | 3/4 |
| 2 | 5/38 | 3/38 | 4/19 | 13/76 |

Les deux sommes surestiment strictement l’écart direct. Les 38 puis 152 fonctions de base sont dédupliquées avant le tirage des huit masques. Depuis le projet, exécuter `python3 -B laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py` pour retrouver les quatre probabilités par calibration. À n=44, c=1, β=1/4 et m=1, le coefficient du plan de base devient uniforme après lissage, tandis que la parité du cube reste paire. Les témoins de CYC-0009 donnent donc B≥4767/9550 et R≥1/2, hors du régime m≥n. [Programme](../../../laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py) · [Sortie exacte](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-ouverture.txt) · [Témoin à n=44](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

**Ce que le masque efface à toute longueur.** À l’adresse eᵢ+eⱼ, la translation vaut exactement le coefficient hᵢⱼ. Conditionnellement à F, la projection de η sur toutes les adresses de poids deux est donc uniforme. Tout test lisant uniquement ces coordonnées, quelle que soit sa taille, a un écart résiduel nul. En revanche, l’ensemble des syndromes de η a un support de taille au plus |Eₘ|·2^binom(n,2). Le codage des portes et du fil de sortie donne log₂|Eₘ|=O(n·2^(βn)) pour les paramètres fixés. Dans l’espace de 2^(N−n−1) syndromes, l’indicatrice de ce support a une masse uniforme tendant vers zéro et une masse de un sous η. Ainsi la variation totale entre η et U tend vers un. Le coût du test qui exploite cette différence est l’une des obligations ouvertes. [Carte des obligations](../../../laboratoire/01_PROBLEM/cycle-0011/carte.md) · [Preuve du comptage des circuits intérieurs](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md)

**Un contrôle avec m croissant.** Soient J un ensemble de k adresses hors pivots et z un profil binaire sur J. Si m≥nk, alors

$$\Pr_{F\in E_m}[Q(F)|_J=z]\ \ge\ \frac{|E_{m-nk}|}{2^k|E_m|}.$$

En effet, à partir de G∈Eₘ₋ₙₖ, retourner ses bits aux seules adresses de J où le syndrome diffère de z préserve les pivots et impose le profil voulu. Une indicatrice d’adresse utilise n−1 portes B₂ pour n≥2, car chaque signe d’entrée se combine à la conjonction. Pour ℓ≥1 corrections, former leur disjonction puis un XOR avec G coûte au plus ℓn portes. Si ℓ=0, G convient directement. Pour chaque image, G est déterminée en dehors de J et a au plus 2ᵏ préimages. Le comptage donne la borne annoncée et garantit que tout profil est présent. Sa fréquence dépend du rapport des deux tailles de E.

Pour c=1, β=1/4, n=64, on a a=1024 et m=959. Les 2 016 coordonnées de poids deux sont conjointement uniformes sous η. Sous ν, tout profil sur 14 adresses fixées hors pivots est réalisable. En partant de zéro, la disjonction d’au plus 14 indicatrices utilise au plus 895 portes. Le programme a construit et évalué les DAG des profils nul, alterné et plein sur 14 adresses et les 65 pivots. Ce contrôle ne calcule pas le maximum sur les DAG de 64·2⁶⁴ portes. [Programme et décomptes](../../../laboratoire/07_EXPERIMENTS/masque_quadratique_quotient.py)

## Liaisons

- précise : [[1 - Fiches de fond/38-quotient-et-tests-tables-masquees|Que distingue un circuit sur les tables masquées de Gap-MCSP ?]] (sépare deux écarts de distinction sur les coordonnées construites dans)
- précise : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?]] (précise une majoration qui suffirait au transfert proposé dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/40-masque-quadratique-du-quotient-affine.md`](../../../fiches/40-masque-quadratique-du-quotient-affine.md)
