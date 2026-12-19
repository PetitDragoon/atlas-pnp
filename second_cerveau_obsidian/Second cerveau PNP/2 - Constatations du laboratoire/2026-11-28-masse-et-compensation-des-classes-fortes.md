---
aliases:
  - "Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-masse-et-compensation-des-classes-fortes.md"
---

# Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ?

Statut — Recensement complet au petit contrôle, compensation et plafonds démontrés sur des populations au rayon prescrit. Le solde entier de C-238 reste ouvert.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, classes fortes, solde signé, compensation entre classes, déséquilibre de parité, rareté, volume de la boule, couches alternées, dérivées triples  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment mesurer l’annulation de contributions positives et négatives quand on ne connaît exactement qu’une partie des groupes ?** On additionne les contributions avec leur signe pour les groupes mesurés et on borne séparément ce que les autres peuvent encore apporter. À quatre entrées et quatre portes, toute l’annulation observée sur les classes fortes se produit à l’intérieur de ces classes. À quarante-neuf entrées, une population certifiée présente aussi une annulation entre classes.

**Comment pondérer la différence de degrés entre parités dans une classe forte ?** Pour le triple fixé, sa contribution à Z vaut ρC/(8V_M). C est la différence signée entre les degrés totaux des deux parités et ρ le poids moyen des faces du représentant. Les contributions conservent leur signe à l’addition.

**Où se produisent les annulations dans le contrôle exhaustif à n = M = 4 ?** Les 102 classes fortes positives et les 12 nulles couvrent tout Z. Les annulations internes retirent 888/13 624 et le solde vaut 1 312/13 624. Aucune compensation supplémentaire ne se produit entre ces classes.

## En mots simples

Des contributions de sens opposé peuvent se compenser à l’intérieur de chaque groupe, puis entre groupes. Pour mesurer la seconde annulation, on additionne séparément ce qui reste du côté positif et du côté négatif. Au plus petit cas étudié, chacun des groupes retenus pour ce solde donne un total positif ou nul. Dans une population étudiée à plus grande taille, les deux signes apparaissent et la somme peut être calculée exactement. Le solde des groupes encore en dehors du calcul reste inconnu.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Séparer les contributions positives des modules négatifs pour mesurer exactement la compensation entre classes. — ancrage : « Si P et Q sont les contributions positives et les modules négatifs d’une population de classes, le gain de compensation entre classes vaut 2 min(P,Q). »
- **Hypothèse qui rend l’outil applicable** — Chaque classe forte est pondérée à triple fixé par sa différence signée de degrés et le poids moyen de ses faces. — ancrage : « Pour le triple I fixé, chaque classe de 256 corrections fournit une contribution ρC/(8V_M) à Z si elle est forte au sens de CYC-0034. C est la différence signée des degrés totaux des deux parités, ρ le poids moyen des faces du représentant. »
- **Forme d’obstacle levé** — Distinguer ce qui s’annule à l’intérieur des classes et ce qui s’annule entre elles au petit contrôle exhaustif. — ancrage : « Les annulations internes aux classes retirent 888/13 624 et celles entre classes zéro. »
- **Ce que l’outil ne donne pas** — Les populations certifiées couvrent une partie seulement des classes au rayon prescrit.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Unité de mesure.** Les circuits sont des DAG binaires généraux non uniformes à partage libre. Pour le triple I fixé, chaque classe de 256 corrections fournit une contribution ρC/(8V_M) à Z si elle est forte au sens de CYC-0034. C est la différence signée des degrés totaux des deux parités, ρ le poids moyen des faces du représentant. Le cardinal N des sources de la classe se divise par V_M. Le majorant K trie les 256 degrés entre 128 places paires et 128 impaires. Une partie de classes fortes non couverte J coûte au plus ∑_J |ρ|K/(8V_M), puis au plus ∑_J N/V_M. Si P et Q sont les contributions positives et les modules négatifs d’une population de classes, le gain de compensation entre classes vaut 2 min(P,Q). [[2 - Constatations du laboratoire/2026-11-28-solde-du-complement-par-degre|Identité et définition du reste]]

**Contrôle complet.** À n=M=4, p=2, les 102 classes fortes positives ont 5 608 sources. Les 12 nulles en ont 288. Aucune forte n’a un score négatif. Tout Z est ainsi couvert, sur une fraction 5 896/13 624 de la boule. Le solde vaut 1 312/13 624 avec une erreur nulle. Les annulations internes aux classes retirent 888/13 624 et celles entre classes zéro. Les valeurs ne supposent pas que chaque incidence soit positive. [Décompte exécutable](../../../laboratoire/07_EXPERIMENTS/rarete_compensation_classes.py) · [Sortie exacte](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt)

**Contre-épreuve au rayon prescrit.** À n=M=49, p=20, les 65 536 coûts sur quatre entrées permettent de relever le passage 6→7 du noyau, puis 49→50 après addition par XOR d’une chaîne de 43 entrées fraîches. La chaîne normalisée a entre 1 et 19 littéraux dans sa première couche, et les classes n’ont aucune composante qui force la sortie par 20 contrôles. Si A_d compte les partitions ordonnées de d variables dont le dernier bloc contient au moins deux variables, m=46·binom(45,2)·2^43·∑_{s=1}^{19}binom(43,s)A_{43−s}. Chaque type représente exactement m classes. Écrire θ=m/V₄₉. Le panel couvre 25 008θ≤0,000098007 de la boule. Ses fortes pèsent 10 192θ, soit 637/1563 de ses sources. Ses 60m positives apportent 436θ, ses 12m négatives retranchent 12θ et ses 182m faibles sont de capacité nulle. Les classes fortes ont toutes un déséquilibre effectif d’au moins 1/124 par source en valeur absolue après moyenne des adresses. La compensation entre classes vaut 24θ<9,406·10⁻⁸. La contribution exacte du panel est 424θ et sa prise en compte réduit la demi-largeur de l’ancienne borne par capacités de 784θ≤0,000003073. Le reste vaut au plus la somme de ses propres capacités, elle-même au plus |R|/V₄₉−25 008θ. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0039.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039-audit.md)

**Une population de signe connu.** Pour p≥3, sur des indices extérieurs disjoints, H=x(y OU g), s(g)=M−4. Les classes H⊕b(I) ont exactement 30 sources paires au coût M et entre 144 et 240 incidences vers M+1. Si f est leur fraction de la boule, leur contribution q est entre 3f/5 et f et leur capacité égale q. Les deux variables essentielles hors de la grande composante et une variable fictive sont les seuls candidats pour le triple. Le double comptage donne f≤6/[n(n−1)], raffiné à 19/9212 à n=49, M=49 et 2/1105 à n=52, M=104. Les constructions atteignent ces deux rayons et tous les rayons assez grands de chaque couple fixé c≥1, 0<β≤1/4. Leur coût exact garantit f>0. Il n’y a aucune annulation dans cette population. L’erreur sur les autres fortes est au plus τ−f si τ est leur masse totale avant retrait. Le panel précédemment mesuré à 49 lui est disjoint et permet un retrait supplémentaire. [Démonstration et rayons](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0039.md) · [Bilan chiffré](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md)

**Grandes longueurs.** Le codage des désaccords de toutes les dérivées triples avec leurs parités majoritaires couvre une fraction tendant vers un de la boule. Dans R, de masse r, la partie non couverte pèse au plus min(r,B_t/V_M), où B_t et t sont explicités dans la preuve. L’atténuation garantie δ sur le reste est collective à triple fixé, par symétrie avant la sélection des classes fortes. On a |Z|≤min(κ,r−δ(r−B_t/V_M)₊), κ désignant la somme des capacités normalisées des fortes. δ tend vers zéro exponentiellement pour le choix démontré. L’inégalité peut donc laisser intacte la meilleure borne antérieure. La quantité encore inconnue est le solde des fortes hors des populations certifiées, avec leur poids dans V_M. [Dérivation](../../../laboratoire/03_EXPLORATION/TEAM_C/CYC-0039.md) · [Obligation C-238](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-solde-du-complement-par-degre|Comment borner le solde des sources dont les contrôles sont absents ou masqués ?]] (précise la masse et les annulations du résidu de)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-masse-des-sources-a-controles-multiples|Quelle masse ont les sources dont les contrôles forcent de nombreuses incidences ?]] (prolonge le contrôle de masse par triple de)
- éprouve : [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?]] (vérifie les deux orientations au rayon prescrit de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-masse-et-compensation-des-classes-fortes.md`](../../../fiches/2026-11-28-masse-et-compensation-des-classes-fortes.md)
