---
aliases:
  - "Ce que la cristallographie et la tomographie permettent de tester sur SAT"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/43-cristallographie-tomographie-et-sat.md"
---

# Ce que la cristallographie et la tomographie permettent de tester sur SAT

Statut — Veille exploratoire, deux expériences finies reproductibles, trois transferts proposés.  
Relevé — 2026-11-28  
Mots-clés — cristallographie, homométrie, corrélations triples, tomographie discrète, parité gardée, glace, quartets, phylogénétique, stabilisateurs quantiques  
Concepts — affine, decision, compression, coupure, modele, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Savoir combien de variables deux ou trois équations partagent suffit-il pour décider si toutes les équations ont une solution commune ?** Sur quatorze bits, deux systèmes ont les mêmes recouvrements et les mêmes valeurs imposées aux équations. L’un est incompatible, l’autre admet cinq cent douze solutions.

**Les intersections de deux ou trois lignes déterminent-elles la compatibilité d’un système XOR circulaire ?** Sur 14 bits, deux motifs ont les mêmes 196 recouvrements triples ancrés et le même second membre. Le premier n’a aucune solution, le second en a 512.

**Quels certificats vérifient à la main les deux verdicts du témoin à 14 bits ?** Pour le motif A, la somme des équations 0, 1, 3 et 6 donne 0 = 1. Pour B, prendre x(0) = 1 et tous les autres bits nuls donne exactement le second membre.

## En mots simples

Deux systèmes d’équations peuvent donner les mêmes nombres de variables partagées quand on compare les lignes deux ou trois à la fois. Pourtant, pour les mêmes valeurs imposées, un système accepte des solutions et l’autre aucune. Dans une seconde expérience, on cherche quel fil commande une règle de parité. En fixant chaque fil à son tour et en gardant tous les choix encore possibles sur les autres, on reconnaît le fil de commande sur le bloc fourni.

## Ce qui a débloqué

- **Familles** — combinatoire, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Pour les deux systèmes circulaires, conserver les recouvrements de lignes et le second membre. Pour le bloc de clauses fourni, observer les deux relations obtenues en fixant chaque port.
- **Sphère d’accueil** — combinatoire et graphes, algèbre
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

### Compatibilité des équations circulaires

- **Outil** — Comparer les intersections triples pour chaque couple de décalages, de façon à couvrir tous les triplets de lignes. — ancrage : « Le contrôle compare les 196 intersections triples ancrées, ce qui couvre tous les triplets par translation. »
- **Hypothèse qui rend l’outil applicable** — Les deux systèmes ont le même second membre et coïncident sur tous les recouvrements triples comparés. — ancrage : « Sur 14 bits, deux motifs ont les mêmes 196 recouvrements triples ancrés et le même second membre. »
- **Forme d’obstacle levé** — Toute l’information conservée par ce résumé peut coïncider malgré des verdicts opposés. — ancrage : « La paire réfute la suffisance du résumé constitué des recouvrements de lignes jusqu’à trois et du second membre. »
- **Ce que l’outil ne donne pas** — Les motifs sont reliés par une réflexion alors que le second membre garde ses positions.

### Reconnaissance du port de garde

- **Outil** — Fixer chaque port dans ses deux états et vérifier la fermeture de chaque branche par la somme de trois mots modulo deux. — ancrage : « Pour chacun des quatre ports il fixe ce bit à 0 puis à 1. Une branche non vide est affine exactement quand le XOR, coordonnée par coordonnée, de trois de ses mots appartient toujours à la branche. »
- **Hypothèse qui rend l’outil applicable** — Le bloc est déjà découpé et sa relation sur le bord est connue par énumération exhaustive. — ancrage : « Le test reçoit le découpage certifié, énumère les 1 024 affectations des dix variables des 19 premières clauses et calcule leur bord commun avec les 55 autres. »
- **Forme d’obstacle levé** — Le port de garde se distingue des trois autres par la forme des deux branches obtenues lorsqu’on le fixe. — ancrage : « Le port 4 est le seul dont les deux branches sont affines. »
- **Ce que l’outil ne donne pas** — Le contrôle effectué énumère la relation du bloc et ne chiffre pas le coût d’une vérification sur une famille croissante.

## Résultat

Les douze cycles clos étudient surtout la compression de blocs de clauses et la taille des circuits booléens. Les deux expériences ci-dessous réutilisent leurs questions. Le rapprochement avec d’autres sciences concerne le choix des observations qui révèlent ou effacent une contrainte. Les antériorités citées portent sur ces observations dans leur domaine d’origine. Les constats locaux sont postérieurs aux audits des cycles. [Tableau des cycles](../../../laboratoire/README.md) · [Programme reproductible](../../../experiences/projections_sat.py)

## Deux systèmes de parités aux mêmes recouvrements triples

Des structures dites homométriques ont la même autocorrélation. Le problème de reconstruction à partir des corrélations triples a aussi été étudié pour les ensembles cycliques. L’application proposée consiste à conserver le second membre d’un système de parités et à changer son motif de câblage. [Baake et Grimm](https://arxiv.org/abs/math/0610411) · [Keleti et Kolountzakis](https://arxiv.org/abs/math/0603415)

Sur 14 bits en cercle, l’équation d’indice t impose que le XOR des variables x(t−s), pour s dans le motif S, vaille b(t). Tous les indices sont pris modulo 14. Prendre A = {0,1,3,4,5,6,9}, B = {0,3,4,5,6,8,9} et b(t) = 1 exactement sur B. Pour chaque couple de décalages, les trois lignes correspondantes ont autant de variables en commun dans A que dans B. Le contrôle compare les 196 intersections triples ancrées, ce qui couvre tous les triplets par translation. Les décalages répétés incluent les intersections par paires.

L’énumération des 16 384 affectations pour chaque motif donne zéro solution pour A et 512 pour B. Deux certificats permettent de contrôler les verdicts à la main. Avec A, additionner modulo deux les équations 0, 1, 3 et 6 annule chaque variable et impose 0 = 1. Avec B, mettre le seul bit x(0) à 1 donne exactement le second membre demandé. À 12 bits, le programme reproduit aussi un exemple d’ordre deux avec zéro et seize solutions.

**Limite et priorité.** Les motifs à 14 bits sont reliés par la réflexion s ↦ 9−s, tandis que le second membre garde ses positions. La paire réfute la suffisance du résumé constitué des recouvrements de lignes jusqu’à trois et du second membre. Un solveur qui lit les équations entières peut appliquer Gauss. Le prochain test intéressant serait un témoin où des statistiques mêlant les lignes et le second membre coïncident aussi, avec les statistiques choisies avant la recherche. Ce contrôle prolongerait le [[1 - Fiches de fond/17-clauses-mixtes|témoin ancien sur l’indépendance deux à deux]].

## Retrouver par tomographie le bit qui active une parité

En tomographie discrète, des images distinctes peuvent avoir les mêmes sommes le long des lignes observées. Sur des bits, les mots de parité paire et ceux de parité impaire ont les mêmes projections dès que l’on omet au moins une coordonnée. Une observation complémentaire consiste à fixer successivement chaque port et à regarder la relation entière qui subsiste sur les autres. L’approximation des fonctions booléennes par enveloppe affine possède déjà sa propre littérature. [Hajdu et Tijdeman](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf) · [Henshall et al.](https://arxiv.org/abs/0804.0066)

Le [témoin de CYC-0012](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) contient 74 clauses. Le test reçoit le découpage certifié, énumère les 1 024 affectations des dix variables des 19 premières clauses et calcule leur bord commun avec les 55 autres. Il obtient douze mots distincts sur quatre bits. Pour chacun des quatre ports il fixe ce bit à 0 puis à 1. Une branche non vide est affine exactement quand le XOR, coordonnée par coordonnée, de trois de ses mots appartient toujours à la branche.

Le port 4 est le seul dont les deux branches sont affines. À 0 il reste les quatre mots de parité paire sur les trois données. À 1 les huit mots sont admis. Fixer l’un des trois autres ports donne six mots dans chacune des deux branches, alors qu’un espace affine binaire non vide a une taille puissance de deux. Le rôle du port 4 se déduit ainsi des observations. Le support initial et le refus du compilateur avaient déjà été établis. [[1 - Fiches de fond/41-substituer-les-copies-avant-parite|Résultat antérieur]]

**Contrôle adverse.** Deux clauses supplémentaires (x₁ ∨ x₂ ∨ u) et (¬u ∨ x₃ ∨ x₄), avec u privé et frais, interdisent le seul mot 0000 après projection. L’énumération porte ici sur 2 048 affectations. Dans la branche du port 4 fixé à zéro, les mots 011, 101, 110 ont toujours le même plan affine pour enveloppe. Leur XOR donne précisément le mot 000 qui manque. Le contrôle de fermeture rejette les quatre ports candidats sur l’instance modifiée.

**Priorité.** La formule de départ et son témoin adverse fournissent deux critères de réussite pour le même détecteur. On pourrait demander à un solveur des exemples qui élargissent l’enveloppe courante, puis vérifier que chaque mot de l’enveloppe se prolonge réellement. Il faudrait comparer au coût d’énumération sur de petits bords et établir le coût de cette seconde vérification sur une famille croissante. Le bloc est fourni dans le contrôle effectué ici. L’essai mesure une propriété du détecteur avec accès à la table exhaustive.

## Trois transferts encore à éprouver

- **Physique de la glace.** Dans le modèle à six sommets, quatre fils entourent chaque site et six configurations sont admises. Dans la convention où les configurations complémentaires ont des poids égaux et c désigne la paire alternée, l’identité a² + b² = c² permet un comptage exact par couplages sur un réseau planaire compatible. Tester deux blocs aux mêmes configurations autorisées, de multiplicités (3,4,5) et (3,4,6), puis chercher des signatures admissibles sur un lot indépendant de petits blocs de clauses. L’intérêt pour le comptage exact dépend de la fréquence des blocs, de la géométrie de leur assemblage et du coût d’extraction des multiplicités. [Ferrari et Spohn](https://arxiv.org/abs/cond-mat/0605406) · [Cai et Gorenstein](https://theoryofcomputing.org/articles/v010a007/)
- **Phylogénétique.** Chifman et Kubatko comparent les trois partages d’un groupe de quatre espèces et utilisent un critère de rang pour inférer une branche. Pour les variables d’une formule, essayer les trois partages de quatre bits sur plusieurs fixations des autres bits. En déduire un ordre et le comparer à celui obtenu par le graphe des clauses, sur le nombre de nœuds du diagramme de décision et le temps total. Le laboratoire dispose déjà de formules où le choix de l’ordre ou de l’arbre change le coût de calcul. [Chifman et Kubatko](https://doi.org/10.1093/bioinformatics/btu530) · [[1 - Fiches de fond/29-fusion-projection-diagrammes-sat|Diagrammes du laboratoire]]
- **Information quantique.** Les stabilisateurs d’un état quantique suggèrent d’examiner les translations des adresses d’une table booléenne. Compter les directions a pour lesquelles f(x) XOR f(x+a) est affine en x. Ajouter un masque quadratique conserve la réponse pour chaque a, puisque la différence du masque est affine. Aux petites tailles de CYC-0011, comparer la distribution de ce nombre entre les fonctions distinctes de petits circuits et les tables uniformes. Pour la question du cycle, il faudrait aussi construire le circuit qui effectue le test dans le budget annoncé. [Beverland et al.](https://arxiv.org/abs/1904.01124) · [[1 - Fiches de fond/42-deux-avantages-au-meme-n|Masque et loi de référence]]

Depuis la racine du projet, `python3 -B experiences/projections_sat.py` rejoue les deux expériences. Aucun cycle supplémentaire n’a été ouvert et aucun budget d’appels n’a été réservé pour les prolongements.

## Liaisons

- précise : [[1 - Fiches de fond/41-substituer-les-copies-avant-parite|Substituer les copies privées avant de retrouver la parité]] (identifie par les tranches affines le port de garde du témoin de)
- compare : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (compare des systèmes aux mêmes recouvrements triples pour prolonger le contrôle des dépendances de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/43-cristallographie-tomographie-et-sat.md`](../../../fiches/43-cristallographie-tomographie-et-sat.md)
