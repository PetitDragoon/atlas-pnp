---
aliases:
  - "Résoudre les règles de lampes par quotas et borner les essais"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-solveur-quotas-et-branchements.md"
---

# Résoudre les règles de lampes par quotas et borner les essais

Statut — Algorithme implémenté et contrôlé sur les familles décrites ci-dessous  
Relevé — 2026-11-28  
Mots-clés — SAT, 3-SAT, quotas, glace, lampes, flot, branchement, budget  
Concepts — decision, modele, compression, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment décider si des contraintes de quantité peuvent toutes être satisfaites sans essayer chaque combinaison de valeurs ?** On regroupe les clauses équivalentes à un quota et on repère les variables qui peuvent répartir une unité entre deux destinations. Il suffit alors d’essayer les valeurs des variables restantes et de vérifier si chaque répartition peut être complétée. Le nombre de ces variables donne une borne sur les essais.

**Quand le solveur de quotas peut-il décider une composante par branchement et flot entier ?** Après la reconnaissance des quotas, il reste k variables à essayer. Chaque réglage laisse le flot répartir les unités. Le mode borné accepte la composante si k ≤ C⌊log₂ N⌋, soit au plus N^C feuilles pour C fixé.

**Que signifie INCONNU sur le cercle de dix clauses positives du test de quotas ?** Le plan demande dix choix, alors que N = 129 et C = 1 en autorisent sept. La formule admet le réglage tout allumé et le mode exact trouve un témoin à sa 148ᵉ feuille.

## En mots simples

Plusieurs règles peuvent exprimer ensemble une seule limite sur le nombre de choix autorisés. Certaines variables distribuent chacune une unité entre deux destinations possibles. Quand on fixe les autres, il reste à décider si ces unités peuvent être réparties dans les limites imposées. Le nombre de variables à fixer détermine le nombre maximal d’essais. Quand le budget est dépassé, la formule peut encore avoir une solution.

## Ce qui a débloqué

- **Familles** — décomposition, optimisation
- **Sphère de départ** — logique et preuve
- **Transformation** — Exprimer les groupes de clauses reconnus par des quotas et, à choix résiduels fixés, leur satisfaction par une répartition entière.
- **Sphère d’accueil** — optimisation
- **Outil** — Décider la faisabilité des quotas par un flot entier après fixation des variables à essayer. — ancrage : « Une fois ces choix faits, un calcul de flot entier cherche à répartir les unités tout en respectant tous les quotas de la composante. »
- **Hypothèse qui rend l’outil applicable** — Le nombre de variables à essayer dans chaque composante respecte le budget logarithmique fixé. — ancrage : « Une composante est admise si k ≤ C × ⌊log₂ N⌋. »
- **Forme d’obstacle levé** — Une fois les quotas reconnus, le coût des essais dépend du nombre de choix restants dans la composante. — ancrage : « Pour une composante ayant k variables à essayer, il reste au plus 2ᵏ réglages. »
- **Ce que l’outil ne donne pas** — La sélection gloutonne des groupes et de leur orientation peut épuiser le budget sur une formule satisfaisable.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur 100 lampes, écrivons pour chaque paire « au moins une des deux est allumée ». Cela donne 4 950 règles. Deux lampes éteintes violent la règle de leur paire. Réciproquement, avec au plus une lampe éteinte, chaque paire satisfait sa règle. Le programme retrouve cette équivalence à partir des clauses. Il peut alors traiter toutes les paires comme un seul quota.

## Utilisation

Depuis le dossier PNP, ces deux commandes reproduisent la démonstration et sa variante contradictoire. Les numéros négatifs désignent des lampes éteintes.

```sh
python3 -B experiences/solveur_quotas.py --demo
python3 -B experiences/solveur_quotas.py --demo --imposer -1 -2
```

Pour un fichier DIMACS, remplacer `--demo` par `--cnf chemin/vers/formule.cnf`. Pour le montage à deux sorties, donner à `--imposer` les deux numéros positifs des sorties. La réponse `SAT` fournit un réglage vérifié sur chaque clause d'origine et chaque observation. Un entier positif y représente une lampe allumée. Les variables déclarées qui ne figurent ni dans les clauses ni dans les observations sont libres. La réponse `UNSAT` établit l'impossibilité des réglages demandés. La réponse `INCONNU` signale que la recherche dépasserait le budget du mode choisi. L'option `--exact` autorise alors la poursuite jusqu'à une décision, avec un coût qui peut devenir exponentiel.

## Comment la garantie se calcule

1. Propager les observations et les clauses à un seul littéral. Chercher les groupes complets de paires et les huit clauses qui imposent exactement deux littéraux vrais parmi quatre. Chaque groupe reconnu est équivalent au quota qui le remplace. Une clause ordinaire garde sa signification en imposant au moins un littéral vrai.
2. Séparer les groupes qui ne partagent aucune variable. Dans chaque composante, compter si besoin les littéraux faux d'un quota en adaptant ses bornes. Une variable présente dans deux quotas avec des signes opposés attribue alors une unité à l'un ou à l'autre. Une variable présente une seule fois peut aussi attribuer son unité à un collecteur. Les variables qui ne rentrent pas dans cette représentation sont inscrites dans la liste des choix à essayer. Si la propagation masque une structure et que des choix subsistent, le solveur compare ce plan à celui obtenu en reconnaissant d'abord les quotas dans la formule initiale.
3. Pour une composante ayant k variables à essayer, il reste au plus 2ᵏ réglages. Fixer une variable divise exactement par deux le nombre de réglages encore à considérer dans chacune des deux branches. Une fois ces choix faits, un calcul de flot entier cherche à répartir les unités tout en respectant tous les quotas de la composante. Une incompatibilité de bornes peut aussi suffire à écarter le réglage immédiatement.

La taille N employée dans le code vaut deux plus le nombre de clauses brutes, plus un bit de signe et la longueur binaire de chaque numéro de variable rencontré, répétitions et observations comprises. L'option `--exposant C` fixe le budget, avec C = 1 par défaut. Une composante est admise si k ≤ C × ⌊log₂ N⌋. Son nombre de feuilles est donc au plus égal à N élevé à la puissance C. Pour plusieurs composantes indépendantes, les nombres de feuilles s'additionnent. À exposant fixé, la préparation est polynomiale, de même que le travail par feuille. Le choix des groupes de clauses et de l'orientation est glouton. Un autre découpage peut donner un meilleur budget. [[2 - Constatations du laboratoire/2026-11-28-garantie-decoupage-et-quota|Condition de garantie étudiée dans le laboratoire]]

## Vérifications et limite

| Entrée | Résultat du programme |
| --- | --- |
| Les 4 950 paires sur 100 lampes | Un quota, aucun choix binaire, un calcul de flot. Forcer deux lampes éteintes donne `UNSAT`. |
| Les mêmes paires dans le montage à deux sorties, 29 702 clauses | Avec les deux sorties allumées, le solveur retrouve un quota et construit un réglage en un flot. |
| Le réseau de glace de 27 648 clauses, avec une flèche imposée | Les 3 456 quotas sont retrouvés. Un flot suffit pour compléter le réglage. |
| Dix clauses positives sur un cercle de dix lampes, chacune portant sur trois voisines consécutives | Le plan retient les dix lampes. Avec N = 129 et C = 1, la limite vaut sept. Le mode borné renvoie `INCONNU`. Le mode exact trouve un réglage à la 148ᵉ feuille examinée. |

Le cercle admet même le réglage « tout allumé », vérifiable à la main. Il montre qu'un échec du budget peut survenir sur une formule simple. Dans la sortie, `branches_testees` compte les feuilles examinées et `calculs_flot` compte les appels effectifs au calcul de flot. Quand tous les bits sont déjà fixés à une feuille, le contrôle des quotas suffit.

Le [banc de vérification](../../../experiences/essai_solveur_quotas.py) compare aussi les décisions à l'énumération exhaustive sur les 256 sous-ensembles des huit clauses ternaires signées sur trois variables et sur 250 formules aléatoires à graine fixée. Sur un petit réseau de glace, 32 jeux d'observations sont comparés à l'ancien solveur qui reçoit la géométrie. [Résultats enregistrés](../../../laboratoire/07_EXPERIMENTS/RESULTS/solveur-quotas.json)

```sh
python3 -B experiences/essai_solveur_quotas.py
```

Le [point d'entrée](../../../experiences/solveur_quotas.py) utilise le [lecteur DIMACS commun](../../../experiences/essai_localisation_parite.py), la [reconnaissance des quotas](../../../experiences/contraintes_quotas.py) et la [construction du flot](../../../experiences/orientation_quotas.py).

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-garantie-decoupage-et-quota|Une même règle peut donner un grand déficit ou un seul quota]] (implémente et mesure sur les clauses brutes une garantie de branchement proposée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-solveur-quotas-et-branchements.md`](../../../fiches/2026-11-28-solveur-quotas-et-branchements.md)
