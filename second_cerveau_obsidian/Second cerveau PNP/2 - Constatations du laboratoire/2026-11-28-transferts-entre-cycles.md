---
aliases:
  - "À quel moment une piste aurait-elle aidé une autre ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-transferts-entre-cycles.md"
---

# À quel moment une piste aurait-elle aidé une autre ?

Statut — Rétrospective des cycles CYC-0001 à CYC-0046, avec un rejeu fini sur le cercle de dix lampes  
Relevé — 2026-11-28  
Mots-clés — transferts entre cycles, chronologie, largeur arborescente, lampes, glace, Gap-MCSP, autarcie, recouvrements, Quigley  
Concepts — recherche, transfert, verification, decision, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment décider si des clauses disposées en boucle admettent une solution quand leur ordre est inconnu et que le premier test ne répond pas ?** Sur le témoin à dix variables, on choisit un arbre à partir des seules clauses et on y calcule les états compatibles. Les vingt et une clauses admettent une solution. Après l’ajout des sept autres combinaisons de signes sur le même trio, il n’en reste aucune.

**Quel outil antérieur décide le cercle à dix lampes qui faisait répondre INCONNU au cycle 24 ?** Le moteur du cycle 6 choisit un arbre à partir des clauses. Sans ordre circulaire fourni, il accepte les 21 clauses, puis rejette les 28 obtenues en ajoutant les sept autres combinaisons de signes sur le même trio.

**Quelle comparaison le cycle 19 aurait-il permis d’ajouter à l’expérience sur les 915 clauses du cycle 33 ?** Repérer les noms apparaissant dans une binaire puis certifier leurs occurrences retrouve 578 variables privées et les mêmes retraits que la méthode structurelle. Le cycle 36 a rejoué ce contrôle rétrospectif.

## En mots simples

Un premier test s’arrête sans décider si toutes les règles peuvent être satisfaites. On reprend exactement ces règles et on laisse un autre programme choisir dans quel ordre les traiter. Il établit que la première liste admet une solution et que la liste renforcée n’en admet aucune. Un comptage indépendant confirme les deux réponses. Le rejeu montre ce qu’on aurait pu tester à l’époque.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — logique et preuve
- **Transformation** — Pour le rejeu fini, partir des clauses seules et propager les états compatibles le long d’un arbre choisi sur ces clauses.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Choisir l’arbre à partir des clauses et calculer les états compatibles le long de cet arbre. — ancrage : « Dès le 27 novembre à 22 h 44, le sélecteur du cycle 6 savait choisir un arbre depuis les clauses et calculer les états compatibles le long de cet arbre. »
- **Hypothèse qui rend l’outil applicable** — Le rejeu reçoit les clauses du témoin sans indication sur leur ordre circulaire. — ancrage : « Sans ordre circulaire fourni, le moteur du 6 répond **OUI** sur les 21 clauses et **NON** après ajout des sept autres combinaisons de signes sur le même trio. »
- **Forme d’obstacle levé** — La question laissée sans réponse par le premier détecteur peut être tranchée sur le même témoin. — ancrage : « Le moteur SAT du cycle 6 savait déjà décider le témoin sur lequel le détecteur du cycle 24 s’est abstenu. »
- **Ce que l’outil ne donne pas** — Le rejeu mesure le coût sur ces deux entrées. La découverte de l’ordre circulaire et la garantie de coût associée sont apportées séparément dans le travail suivant.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le moteur SAT du cycle 6 savait déjà décider le témoin sur lequel le détecteur du cycle 24 s’est abstenu. Autre occasion vérifiable, une observation issue du cycle 19 aurait fourni au cycle 33 une comparaison plus simple sur son fichier principal. Dans le premier cas, le calcul a été rejoué pour ce bilan. Dans le second, le rejeu figure déjà dans le cycle 36.

Les heures sont celles de Paris. Elles proviennent des événements de création, dépôt et décision, ou de la première qualification pour les compléments postérieurs. Un emprunt est dit **documenté** si une pièce du projet rattache l’outil ou le résultat au bénéficiaire. Une **occasion rétrospective** indique à quelle étape l’appliquer. La ressemblance des arguments seule ne prouve aucune transmission. [Journal horodaté des cycles](../../../laboratoire/08_DECISIONS/labo.sqlite3) · [Registre des résultats](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md)

## Deux occasions dont on peut contrôler l’effet

| Résultat disponible | Moment où il aurait servi | Vérification et portée |
|---|---|---|
| **6 → 24, puis 29.** Dès le 27 novembre à 22 h 44, le sélecteur du cycle 6 savait choisir un arbre depuis les clauses et calculer les états compatibles le long de cet arbre. | Le 28, dès que le cycle 24 a obtenu `INCONNU` sur le cercle à dix lampes avec la clause transversale (1, 4, 7), il pouvait passer le fichier au moteur du 6. Au gel du 29 à 11 h 23, ce moteur pouvait aussi servir de référence. | Sans ordre circulaire fourni, le moteur du 6 répond **OUI** sur les 21 clauses et **NON** après ajout des sept autres combinaisons de signes sur le même trio. Le pic est de **32 cases** dans les deux calculs. L’énumération donne **101 et 0 solutions**. Cela situe la limite du détecteur du 24. Le 29 apporte en plus la découverte du cercle et une garantie paramétrée par le nombre de clauses transversales. [[1 - Fiches de fond/32-choisir-arbre-et-supports\|Moteur du 6]] · [[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure\|Limite du 24]] · [Bilan du 29](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md) |
| **19 → 33, vérifié par 36.** Le complément C-203, enregistré le 28 à **2 h 06**, séparait en un parcours les variables selon leur présence dans une clause à deux littéraux. Le cycle 21 prenait déjà cette règle pour point de départ. | Au gel des trois méthodes de comparaison du cycle 33 à **11 h 52**, on pouvait ajouter une quatrième méthode. Sur le tore du 19, on proposait les variables absentes des clauses binaires. Sur le nouveau fichier, il fallait essayer celles qui y figurent, puis vérifier chaque clause touchée. | Le 36 a retrouvé **578 variables privées**, certifié **867 retraits sur 915** et laissé les mêmes **48 clauses**, sans recevoir les ports. Quatre clauses binaires d’attache supplémentaires font échouer cette règle seule. Le test aurait précisé quelle part du gain du 33 exigeait sa méthode structurelle. [C-203](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-203) · [Comparaison fixée au 33](../../../laboratoire/01_PROBLEM/cycle-0033/spec.md) · [Rejeu et limite au 36](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md) |

## Trois rapprochements entre pistes

| Source et moment utile | Décision que la source aurait éclairée | Ce que montre le cycle bénéficiaire |
|---|---|---|
| **Parités circulantes → lampes, au gel du 32 à 11 h 49.** Le complément C-136, rattaché au cycle 2 mais enregistré le 28 à **0 h 16**, donne deux câblages de 14 bits aux mêmes recouvrements de paires et de triplets de lignes. Ils ont **0 et 512 solutions**. | Chercher d’emblée deux cercles dont les statistiques par paires coïncident et dont les verdicts divergent. Le témoin ancien fournit un protocole de recherche. Il mesure les variables communes à des équations, alors que le 32 compte les réglages qui enfreignent ensemble des clauses. | Le 32 trouve deux cercles de six lampes ayant les mêmes **28** recouvrements par paires, avec **0 et 1 solution**. Le trio de règles 6, 7 et 8 les départage. Le transfert proposé concerne la construction du test adverse. [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat\|Témoin sur 14 bits]] · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles\|Témoin des deux cercles]] |
| **Triplets positifs du 8 → comptage des lampes, dès le bilan du 32, avant le 35.** Le 8 avait caractérisé exactement les états exclus par les triplets positifs présents sur un bord. Le 32 signale le cas où toutes les règles sur les trios de positions paires échouent ensemble. | Vérifier la présence de **tous** les triplets sur les positions marquées. Une fois cette vérification faite, satisfaire le groupe revient à autoriser au plus deux lampes marquées éteintes. Le compteur peut alors suivre zéro, une ou deux extinctions au fil du cercle. | Au 35, sur 16 lampes dont 8 marquées, le calcul retrouve **205 solutions** sans énumérer les **367 290 quadruplets** de règles. Supprimer une clause fait passer à **209**. L’adaptation proposée exige la complétude du bloc, que le 35 contrôle effectivement. [Preuve du 8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0008.md) · [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles\|Cas dense du 32]] · [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes\|Contrôle du 35]] |
| **Glace pondérée du 42 → blocs SAT du 44, dès l’ouverture à 16 h 20.** Le 42 était clos à **14 h 57**. Avec deux états locaux possibles, choisir un bit dans une composante fixe les autres par égalités ou oppositions. | Utiliser cette construction comme contrôle des interfaces affines. Pour un mot public fixé, propager l’état depuis une racine, puis vérifier que chaque liaison qui ferme un cycle redonne la valeur attendue. | Le 44 retrouve cette fermeture et la compile pour des lots de mots. Sa littérature cite les cycles 40 et 33. Le raisonnement sur la glace fournit un contrôle transversal possible pour les égalités et oppositions. La découverte des blocs dans les clauses et le coût de compilation des mots publics restent propres au 44. [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats\|Deux états dans la glace]] · [Points de départ déclarés du 44](../../../laboratoire/01_PROBLEM/cycle-0044/litterature.md) · [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite\|Fermeture et coûts]] |

## Transferts déjà documentés

| Passage | Moment et effet observé |
|---|---|
| **2 ↔ 3, du comptage à la borne sur les tables** | Le 27 à 21 h 55, le 3 s’ouvre pendant que la récurrence du 2 est encore candidate. Le 3 reprend son prototype, puis transmet à la branche P = NP une clique où toutes les clés restent positives sur chaque coupe. Même supprimer les zéros laisse un coût exponentiel pour qui écrit une entrée par clé, alors que la famille se compte en temps polynomial. Le 3 clôt à 22 h 06, le 2 à 22 h 07. [Transmission et essai sur le prototype](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md) |
| **13 → 16, de SAT à la glace** | Dès la littérature du 16, le 28 à 1 h 30, l’équipe reprend le projecteur du 13. Elle cache 24 variables et compare les réponses sur huit liaisons visibles au verdict d’un flot indépendant. Accord sur **256 réglages**, dont **66** prolongeables. Le projecteur donne un contrôle exhaustif à cette taille. [Emprunt annoncé](../../../laboratoire/01_PROBLEM/cycle-0016/litterature.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee\|Mesures]] |
| **10 → 18, de la parité cachée aux deux lampes** | À l’ouverture du 18, la difficulté de reconnaître une relation entre deux sorties d’une formule satisfaisable était connue. Le 18 ajoute la promesse que chaque lampe est allumée dans exactement la moitié des modèles, et fait porter l’information sur leur double allumage. Cette case conserve le nombre de solutions de la 3-CNF d’entrée. [[1 - Fiches de fond/39-detection-parite-masquee\|Limite du 10]] · [Emprunt et nouvelle obligation](../../../laboratoire/01_PROBLEM/cycle-0018/litterature.md) · [Résultat du 18](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0018.md) |
| **31 → 34 → 43, dans Gap-MCSP** | Au lancement du 34 à 12 h 01, le 31 avait réfuté un plafond imposé à chaque fonction et borné la fréquence des fonctions à nombreux contrôles. Le 34 pouvait isoler leur contribution, puis tenir compte du signe et du nombre réel de basculements des autres fonctions. Au gel du 43, les résultats des 34, 39 et 41 permettaient de comparer deux opérations sur le même total. Déplacer des classes d’une somme à l’autre laisse les bornes inchangées après réintégration. Apparier des contributions opposées les resserre sur huit types de classes à 49 entrées. La borne globale visée reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-masse-des-sources-a-controles-multiples\|Contre-exemple et borne du 31]] · [Reprise au 34](../../../laboratoire/01_PROBLEM/cycle-0034/litterature.md) · [Épreuve imposée au 43](../../../laboratoire/01_PROBLEM/cycle-0043/spec.md) · [Résultats du 43](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md) |
| **26 → 42, du réseau de glace au permanent** | Le calcul de prolongement du 26 avait donné un couplage et un permanent d’incidence. Dès sa revue de littérature, le 42 repère le sens de réduction encore nécessaire et construit un réseau pondéré pour chaque matrice d’entrée. Chaque permutation y a un prolongement unique. [Point de départ explicite](../../../laboratoire/01_PROBLEM/cycle-0042/litterature.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats\|Construction du 42]] |

## Deux décisions à l’ouverture des cycles 45 et 46

- **8 → 45, Quigley.** Au gel du 45 à 16 h 32, on disposait déjà du motif à pivot privé du 8. Éliminer le pivot entre (a ∨ b ∨ h) et (¬h ∨ c ∨ d) redonne une clause à quatre littéraux. Ce motif fournit un test unitaire de reconstruction sur clauses mélangées. Le minimum du 45 porte sur les clauses de largeur quatre réellement utilisées parmi les ancêtres de la clause vide dans tout graphe de résolution admissible. Vérifier un pivot ou compter toutes les clauses reconstruites laisse cette obligation ouverte. [Motif exact du 8](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0008.md) · [Règle d’élimination](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0008.md) · [Énoncé du 45 dans le registre](../../../laboratoire/08_DECISIONS/labo.sqlite3)
- **23 et 26 → 46, minimum de lectures dans la glace.** Au gel du 46 à 16 h 31, le 23 fournissait une méthode exhaustive et un minimum de **cinq en période deux**. Le 26 fournissait un témoin à **huit en période quatre** dont chaque retrait rétablit un prolongement. Le 46 a explicitement utilisé ces deux acquis pour cibler les prescriptions initiales de zéro à sept lectures, y compris celles qui déclenchent des déductions en cascade. Les symétries utilisées pour éliminer des cas doivent être justifiées sur le réseau de période quatre. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Classification du 23]] · [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin du 26]] · [Énoncé du 46](../../../laboratoire/01_PROBLEM/cycle-0046/spec.md)

## Reproduire le croisement des cycles 6 et 24

Depuis la racine du dépôt, ce calcul soumet les clauses seules au sélecteur du 6. Son oracle vérifie chaque nœud. Une énumération indépendante compte ensuite les solutions de la formule entière. Les colonnes sont le nombre de clauses, le verdict, la largeur de l’ordre choisi, le pic de cases par table et le nombre de solutions. [Affirmation du rejeu rétrospectif](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-059) · [Entrée historique](../../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf) · [Sélecteur](../../../laboratoire/07_EXPERIMENTS/CYC-0006/regle.py) · [Exécuteur et oracle local](../../../laboratoire/07_EXPERIMENTS/CYC-0006/executer.py)

```sh
python3 -B - <<'PY'
from itertools import product
from pathlib import Path
import sys

racine = Path("laboratoire/07_EXPERIMENTS")
sys.path[:0] = [str(racine / "CYC-0006"), "experiences"]
from essai_localisation_parite import lire_dimacs
from executer import executer, geometrie
from regle import selectionner

original = lire_dimacs(racine / "CYC-0029" / "temoin-10.cnf")
trio = (1, 4, 7)
variantes = [tuple(s * v for s, v in zip(signes, trio))
             for signes in product((-1, 1), repeat=3)]
for clauses in (original, original + [c for c in variantes if c not in original]):
    plan = selectionner(clauses)
    mesures = executer(clauses, plan, geometrie(clauses, plan), variables_oracle=10)
    solutions = sum(
        all(any(mot[abs(v) - 1] == (v > 0) for v in c) for c in clauses)
        for mot in product((False, True), repeat=10)
    )
    print(len(clauses), mesures["verdict_sat"], plan.largeur_induite,
          mesures["enregistrements_max"], solutions)
PY
```

Sortie observée le 28 novembre 2026.

```text
21 True 5 32 101
28 False 5 32 0
```

## Liaisons

- éprouve : [[1 - Fiches de fond/32-choisir-arbre-et-supports|Choisir l’arbre des clauses et éprouver le choix du format de SAT]] (éprouve sur le cercle à une transversale le sélecteur de)
- éprouve : [[2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure|Deux lampes à fixer, deux voisines à retenir]] (rejoue avec le moteur du cycle 6 le témoin hors du domaine du détecteur de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-autarcies-par-occurrences-binaires|Retrouver les auxiliaires du tore et de l’anneau dans le DIMACS entier]] (précise à quel moment le banc du cycle 33 pouvait reprendre le critère de)
- compare : [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Ce que la cristallographie et la tomographie permettent de tester sur SAT]] (rapproche les tests par paires sur les lampes du témoin de parités circulantes de)
- compare : [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats|Deux états locaux se factorisent, trois suffisent pour le permanent]] (rapproche la fermeture des égalités dans les blocs SAT du cas de la glace à deux états de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-transferts-entre-cycles.md`](../../../fiches/2026-11-28-transferts-entre-cycles.md)
