---
aliases:
  - "Une même règle peut donner un grand déficit ou un seul quota"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-garantie-decoupage-et-quota.md"
---

# Une même règle peut donner un grand déficit ou un seul quota

Statut — Contre-exemple par famille explicite, avec vérification exhaustive aux petites tailles  
Relevé — 2026-11-28  
Mots-clés — SAT, couplage, déficit, cardinalité, quota, certificat, deux lampes  
Concepts — decision, modele, compression, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Pourquoi faut-il fixer beaucoup de variables pour couvrir les clauses par des variables distinctes alors que tous les choix admissibles ont une description courte ?** Lorsque chaque paire de variables porte une clause positive, la branche où toutes les variables fixées sont vraies conserve toutes les paires restantes. Le meilleur score en pire branche croît ainsi linéairement avec le nombre de variables. Pourtant, toutes ces clauses expriment ensemble qu’au plus une variable est fausse.

**Quel est le meilleur score de découpage et de déficit pour la clique de clauses positives sur p variables ?** Le minimum en pire branche vaut exactement p−3 pour p ≥ 3. Fixer p−3 variables laisse au pire un triangle dont le couplage couvre les trois clauses.

**Pourquoi ce mauvais score de couplage laisse-t-il pourtant une décision SAT simple ?** Les clauses de toutes les paires expriment un quota unique, au plus une variable éteinte. Le graphe complet des paires se reconnaît directement et les p+1 réglages vont du tout allumé au choix d’une seule extinction.

## En mots simples

Chaque règle exige qu’au moins une des deux variables d’une paire soit vraie. Quand toutes les paires sont présentes, cela revient à autoriser au plus une variable fausse dans tout le groupe. Si l’on traite les règles séparément, une branche conserve toutes les paires entre variables encore libres. Attribuer une variable différente à chaque règle devient alors coûteux. Lire la condition commune donne directement tous les choix possibles pour ce groupe.

## Ce qui a débloqué

- **Familles** — combinatoire, transformation
- **Sphère de départ** — logique et preuve
- **Transformation** — Comparer le coût du découpage sur les clauses brutes à la condition unique que leur ensemble impose sur le nombre de variables fausses.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Pour toute sélection de variables à fixer, examiner la branche où elles sont toutes vraies. — ancrage : « Toute sélection de r interrupteurs possède la branche où les r sont allumés. »
- **Hypothèse qui rend l’outil applicable** — Chaque paire de variables distinctes porte sa clause positive. — ancrage : « Pour chaque paire i,j, écrivons une clause (xᵢ ou xⱼ). »
- **Forme d’obstacle levé** — Établir le coût exact dans la pire branche, même sous le meilleur choix des variables à fixer. — ancrage : « Le meilleur score en pire branche vaut donc exactement p−3. »
- **Ce que l’outil ne donne pas** — Reconnaître un groupe complet ne garantit ni la compatibilité des groupes entre eux ni le coût du traitement de toutes les clauses.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Dans le [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|montage à deux lampes]], on demande s'il existe une solution avec les deux lampes allumées. On envisage de fixer un ensemble de r variables. Dans chaque branche on propage les clauses unitaires puis on sépare les composantes du graphe clauses–variables. Le déficit d'une composante est son nombre de clauses moins la taille d'un couplage maximum qui attribue à chaque clause couverte une variable distincte. On prend pour d le plus grand déficit, sur toutes les composantes et tous les réglages de ces r variables. Une branche résolue par contradiction ou formule vide contribue zéro. Une borne logarithmique sur r+d serait suffisante pour la stratégie étudiée. [Algorithme de Szeider](https://www.ac.tuwien.ac.at/files/pub/szeider-jcss-2004.pdf)

## La famille qui tranche la question sur les clauses brutes

Prenons p interrupteurs, p≥3. Pour chaque paire i,j, écrivons une clause (xᵢ ou xⱼ). Leur conjonction Fₚ signifie exactement « au plus un interrupteur éteint ». Deux interrupteurs éteints violent leur clause commune. Avec au plus un éteint, chaque paire contient un interrupteur allumé. Il y a p+1 réglages.

Toute sélection de r interrupteurs possède la branche où les r sont allumés. Il reste alors toutes les paires des q=p−r interrupteurs libres. Pour q≥3, les q(q−1)/2 clauses appartiennent à une seule composante. Un couplage peut couvrir exactement q clauses. En effet, en disposant les q interrupteurs sur un cercle, on attribue à chacun la clause qui le relie au suivant. Toutes ces clauses sont distinctes. Le déficit vaut donc q(q−3)/2. Pour q≤2 il est nul.

Pour q≥3, soustraire p−3 au score de cette branche donne (q−2)(q−3)/2, qui est positif ou nul. Pour q<3, r dépasse déjà p−3. Inversement, fixer p−3 variables suffit à atteindre le score p−3. Dans la branche tout allumé, le triangle restant a un couplage complet. Une variable éteinte force toutes les autres à s'allumer ; deux éteintes donnent une contradiction. **Le meilleur score en pire branche vaut donc exactement p−3.** La formule encodée explicitement a une longueur polynomiale en p, donc ce score dépasse toute constante fois le logarithme de sa longueur à partir d'une certaine taille.

Ce calcul vaut aussi pour le compilateur du laboratoire. Avec U=V=1, les quatre dernières clauses forcent la valeur de Fₚ à vrai. Les portes ET imposent alors que chaque sortie de porte OU soit vraie, et il reste exactement les clauses (xᵢ ou xⱼ). Le fil constant est lui aussi fixé. Choisir des auxiliaires de ce compilateur parmi les r variables ne peut pas améliorer l'optimum puisque la branche compatible les a déjà tous fixés. Le témoin réfute la borne du découpage décrit. La détection des littéraux purs, un algorithme de 2-SAT, ou la reconnaissance du quota exploitent des propriétés supplémentaires.

## Ce qui constituerait une garantie plus générale

Sur cette famille, une réécriture exacte remplace toutes les paires par une contrainte de capacité un sur les interrupteurs éteints. Lorsque le groupe de variables est donné, la présence de chaque paire se vérifie directement. Sur la famille isolée, il suffit de vérifier que le graphe simple des paires est complet. Cette représentation dite par paires et sa reconnaissance dans les solveurs sont connues. Les quotas de plusieurs groupes doivent encore pouvoir être satisfaits **simultanément** avec les autres règles. [Biere et al., SAT 2014](https://cca.informatik.uni-freiburg.de/papers/BiereLeBerreLoncaManthey-SAT14.pdf)

Une garantie uniforme demanderait un algorithme en temps polynomial qui construit les réécritures et le découpage pour toute entrée, une preuve de conservation de la réponse 11 et une borne sur le coût du calcul entier. Un certificat qui identifie les variables à fixer et les composantes permet de vérifier le budget sur un montage donné. Le trouver efficacement sur toutes les entrées est une obligation supplémentaire. Une formulation suffisante, pour un arbre où l'on choisit éventuellement des variables différentes suivant la branche, serait une mesure positive Φ calculable en temps polynomial : Φ à la racine au plus Nᴄ pour une constante universelle C, division par au moins deux lors de chaque choix dans chacune des deux branches, et 2ᵈ au plus Φ à la feuille pour le solveur résiduel. À profondeur r, ces inégalités donnent r+d≤C log₂ N. Cette formulation est une cible de preuve pour la méthode adaptative.

Le [contrôle reproductible](../../../laboratoire/07_EXPERIMENTS/CYC-0018/garantie_quota.py) vérifie la compilation et les 29 511 restrictions partielles de p=3 à 9 avec un couplage maximum effectif. Les minima successifs sont 0, 1, 2, 3, 4, 5 et 6. Les 1 016 réglages complets sur ces tailles vérifient aussi l'équivalence au quota.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0018/garantie_quota.py
```

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence]] (éprouve la recherche d'un découpage logarithmique après double allumage dans)
- compare : [[4 - Dépôts extérieurs/45ck-p-np-research|45ck/p-np-research — Ce que la structure d’une formule permet de résoudre]] (compare la clique de clauses positives qui défait la borne logarithmique du découpage à la famille clique dont la profondeur vers une largeur d’incidence fixée est rapportée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-garantie-decoupage-et-quota.md`](../../../fiches/2026-11-28-garantie-decoupage-et-quota.md)
