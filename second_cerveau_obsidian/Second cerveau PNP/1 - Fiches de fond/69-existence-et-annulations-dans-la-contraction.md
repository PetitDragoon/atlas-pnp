---
aliases:
  - "Que perd-on en gardant seulement la présence d’une contribution tensorielle ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/69-existence-et-annulations-dans-la-contraction.md"
---

# Que perd-on en gardant seulement la présence d’une contribution tensorielle ?

Statut — CYC-0069 clos au niveau 3 le 29 novembre 2026 pour le réseau direct à m≤5v. Piste de la contraction en pause. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-audit.md) · [C-441 à C-443](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-441) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0069.md)  
Relevé — 2026-11-29  
Mots-clés — réseau tensoriel direct, clause et égalité, déformation de Cauchy, support des jets, terme constant, récupération de Hermite, annulation de contributions signées, borne à densité fixe, C-427  
Concepts — contraction_tensorielle, comptage, decision, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 8)

## Questions et réponses

**Comment savoir si des contributions s’annulent quand on connaît seulement les positions où elles sont non nulles ?**
Deux calculs sur quatre fils ont les mêmes positions non nulles. En additionnant les quatre contributions avec leurs signes, on obtient pourtant un dans un cas et zéro dans l’autre.

**Quelle information sur le polynôme déformé permet de décider si la formule a une solution ?**
Savoir que le polynôme déformé $F$ n’est pas identiquement nul ne suffit pas à décider si $F(0)\ne0$. Dans la base $1,T,T^2,\ldots$, le coefficient de $T^0$ vaut $F(0)$. La présence du terme constant dans le support donne donc exactement le verdict. La difficulté est de déterminer cette présence à moindre coût.

**Que gagne le laboratoire en traitant les clauses avant la déformation ?**
Après suppression des variables pures, il suffit d’essayer les valeurs des variables dont un signe se répète. Après une nouvelle suppression des variables pures, une branche admet une solution exactement quand chaque composante du graphe des clauses a au moins autant d’arêtes que de sommets. Même sur une famille connexe, le branchement peut porter sur toutes les variables.

## En mots simples

Au départ, une contribution compte seulement si les choix faits aux deux bouts de chaque fil s’accordent. Quand on modifie le calcul, des choix incompatibles peuvent aussi donner une contribution. Deux formules peuvent alors faire apparaître des termes aux mêmes endroits. Pour l’une, les termes positifs et négatifs se compensent exactement. Pour l’autre, il reste une unité.

## Ce qui a débloqué

- **Familles** — transformation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Représenter le nombre de solutions par la valeur d’un polynôme à l’origine.
- **Sphère d’accueil** — algèbre
- **Outil** — Lire la valeur à l’origine dans le coefficient de degré zéro de la base des monômes — ancrage : « Dans la base $1,T,T^2,\ldots$, le coefficient de $T^0$ vaut $F(0)$. »
- **Hypothèse qui rend l’outil applicable** — À l’origine, les tables de clauses et d’égalité donnent un poids de zéro ou un à chaque configuration, et une configuration admise certifie l’existence d’une solution — ancrage : « À l'origine, la réalisation d'une configuration certifie OUI : les tables de clauses et d'égalité valent zéro ou un. »
- **Forme d’obstacle levé** — Il fallait décider si la valeur à l’origine était nulle alors qu’on savait seulement que le polynôme prenait une valeur non nulle ailleurs — ancrage : « Savoir que le polynôme déformé $F$ n’est pas identiquement nul ne suffit pas à décider si $F(0)\ne0$. »
- **Ce que l’outil ne donne pas** — Le critère ne réduit pas à lui seul le coût du calcul sur la classe entière.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

À l'origine, la réalisation d'une configuration certifie OUI : les tables de clauses et d'égalité valent zéro ou un. La déformation remplace l’identité entre deux bouts d’un fil par z=(W(T)X)_i et les facteurs z et 1−z. Ces facteurs n’imposent plus que les deux bits correspondent. Si l’on place les égalités de subdivision en lignes et qu’on somme d’abord exactement leurs deux mots, leur poids devient E(z,w)=(1−z)(1−w)+zw. Au centre d'interpolation retenu −1 les deux arguments valent 0 ou −1 : E vaut 1, 2 ou 5. Ainsi toute formule sans clause vide fournit au moins un échantillon non nul, même modulo la précision de travail et même si son compte à l'origine est zéro. [Règle, deux orientations et domaine de la réfutation](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0069-reponse.md)

Sur les deux DIMACS à cinq variables et huit clauses ternaires strictes, une inversion de signe change le nombre de solutions de 0 à 4 ; les incidences et les 66 fils restent identiques. Des copies disjointes donnent des racines effectivement actives. Dans un calcul d’étage sur quatre fils, (x)∧(¬y) et (x)∧(¬x) ont les mêmes 46 coefficients non nuls sur 48 et les quatre contributions de Hermite sont présentes des deux côtés. Leurs sommes signées valent 1 et 0. Le verdict exige que l’on distingue l’annulation à l’origine. Un résidu exact de la valeur finale modulo 2^{v+1} suffit. [Coefficients et sommes exacts](../../../laboratoire/07_EXPERIMENTS/CYC-0069/experience.md) · [Preuve du témoin strict](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0069.md)

Avant la déformation, on peut décider en poly(L+v)·2^b lorsque b désigne le nombre de variables dont une polarité se répète après suppression des variables pures. Une fois ces variables fixées et les nouveaux purs supprimés, les variables restantes sont des arêtes entre deux clauses de signes opposés. Chaque composante doit avoir au moins autant d’arêtes que de sommets pour pouvoir attribuer un littéral vrai à chaque clause. Les copies du témoin strict partageant seulement $x$ donnent une famille connexe avec $v=4t+1$, $m=8t$ et $b=v$. L’intersection des noms des clauses donne $x$. Les deux valeurs de $x$ ramènent la décision à deux appels à 2-SAT en temps linéaire sur la représentation par indices. [Contrôle des deux verdicts](../../../laboratoire/07_EXPERIMENTS/CYC-0069/controle_x_commun.py)

Sur la classe entière, la majoration reste poly(L+v)·2^{O(v/√log v)} en opérations binaires et espace polynomial. La conséquence asymptotique de C-427 reste identique. [Décideur sous condition et essais](../../../laboratoire/07_EXPERIMENTS/CYC-0069/orientations.md) · [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427) · [[1 - Fiches de fond/11-sat-sous-exponentiel|Référence de comptage]]

## Liaisons

- éprouve : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (éprouve le passage du comptage à la décision au sein du réseau tensoriel direct de)
- prolonge : [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement|Autoriser un modèle dans plusieurs feuilles réduit-il le prix de la sparsification ?]] (complète la comparaison avec le traitement tensoriel à densité bornée de)

## Liens Obsidian

- Concept : [[Concepts/Préserver les annulations pendant une contraction tensorielle|Préserver les annulations pendant une contraction tensorielle]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/69-existence-et-annulations-dans-la-contraction.md`](../../../fiches/69-existence-et-annulations-dans-la-contraction.md)
