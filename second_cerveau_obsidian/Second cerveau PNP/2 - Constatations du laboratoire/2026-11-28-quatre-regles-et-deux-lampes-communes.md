---
aliases:
  - "Quatre règles toutes reliées : quels groupes faut-il vraiment tester ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md"
---

# Quatre règles toutes reliées : quels groupes faut-il vraiment tester ?

Statut — Méthodes exactes sur un cercle de lampes d’ordre fourni  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, cercle, lampes, quadruple, recouvrement, cardinalité, règle commune, comptage, clauses signées, combinatoire, transformation, inclusion-exclusion  
Concepts — comptage, decision, compression, verification
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Pour compter les solutions d’une formule dont beaucoup de clauses peuvent échouer ensemble, faut-il examiner tous les groupes de clauses ?** Non quand les clauses partagent deux littéraux : si l’un d’eux est vrai, toutes sont satisfaites, sinon chaque clause impose sa troisième variable, et trois comptages suffisent. Quand les clauses forment tous les trios de huit variables marquées, elles disent seulement qu’au plus deux de ces variables sont fausses, et un compteur à trois valeurs suffit. En revanche, tester les groupes trois par trois ne suffit pas : quatre clauses peuvent échouer trois à trois sans pouvoir échouer ensemble.

**Faut-il essayer tous les groupes de quatre clauses quand vingt clauses ont deux littéraux en commun ?** Dans l’exemple, allumer A ou B satisfait déjà les vingt règles. Quand A et B sont éteintes, les vingt autres lampes doivent être allumées. Trois comptages sur le cercle de 44 lampes donnent ainsi 1 217 693 243 solutions.

**Si trois règles à la fois peuvent échouer, pourquoi la quatrième changerait-elle la réponse ?** Sur le cercle de dix lampes, chacun des quatre trios peut échouer sur un réglage. Pour faire échouer les quatre règles ensemble, il faudrait à la fois allumer et éteindre la lampe 3.

## En mots simples

Des variables sont rangées sur un cycle et trois voisines ne doivent jamais prendre la même valeur ; on ajoute des clauses et l’on veut compter les solutions. La méthode naturelle ajoute et retranche les cas où des groupes de clauses échouent ensemble, mais le nombre de groupes explose. Quand toutes les clauses partagent deux mêmes littéraux, ou qu’elles disent ensemble qu’au plus deux variables d’un ensemble sont fausses, on lit tout le groupe d’un coup avec quelques comptages simples. Regarder les clauses trois par trois ne suffit pas pour savoir si quatre peuvent échouer ensemble, car une variable peut être forcée dans deux sens opposés. Quand les clauses portent sur des variables toutes différentes, le développement peut garder un nombre de termes qui double à chaque clause.

## Ce qui a débloqué

- **Familles** — combinatoire, transformation
- **Sphère de départ** — complexité et algorithmes (comptage exact des modèles d’une 3-CNF sur un cercle d’ordre fourni)
- **Transformation** — remplacer l’énumération des groupes de règles par une lecture globale : deux lampes communes, ou la contrainte de cardinalité « au plus deux lampes marquées peuvent être éteintes ».
- **Sphère d’accueil** — combinatoire et graphes (inclusion-exclusion, contraintes de cardinalité)
- **Outil** — trois passages du compteur sur le cercle ; compteur à trois valeurs le long du cercle ; test de complétude des 56 trios avec leurs polarités. — ancrage : « Le programme vérifie que chaque trio figure bien parmi les clauses, avec les polarités attendues, puis parcourt le cercle en gardant un compteur à trois valeurs : zéro, une ou deux lampes marquées éteintes. »
- **Hypothèse qui rend l’outil applicable** — les règles ont une paire de lampes commune, signes compris, ou le bloc des 56 trios représente toute la liste des règles supplémentaires. — ancrage : « Non quand les clauses partagent deux littéraux : si l’un d’eux est vrai, toutes sont satisfaites, sinon chaque clause impose sa troisième variable, et trois comptages suffisent. Quand les clauses forment tous les trios de huit variables marquées, elles disent seulement qu’au plus deux de ces variables sont fausses, et un compteur à trois valeurs suffit. »
- **Forme d’obstacle levé** — il fallait compter sans former tous les groupes de règles qui peuvent échouer ensemble, alors qu’on savait seulement les traiter groupe par groupe. — ancrage : « La méthode naturelle ajoute et retranche les cas où des groupes de clauses échouent ensemble, mais le nombre de groupes explose. Quand toutes les clauses partagent deux mêmes littéraux, ou qu’elles disent ensemble qu’au plus deux variables d’un ensemble sont fausses, on lit tout le groupe d’un coup avec quelques comptages simples. »
- **Ce que l’outil ne donne pas** — le nombre de paires nécessaires peut faire croître le coût exponentiellement ; pour des règles portant sur des positions toutes différentes, le développement symbolique livré peut conserver $2^t$ termes pour $t$ règles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans ce laboratoire, toute suite de trois lampes voisines doit comporter au moins une lampe allumée et une lampe éteinte. Chaque règle supplémentaire peut éliminer des réglages. Relier deux règles signifie qu’il existe un réglage où les deux échouent. Le cycle précédent savait sélectionner les trios à compter à partir de ces liens. Que faire lorsque quatre règles sont toutes reliées ? [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles]]

## Deux lampes communes permettent de lire tout un groupe d’un coup

Imaginons vingt règles. Chacune dit « A ou B ou ma lampe particulière doit être allumée ». Le programme peut retrouver A et B dans les clauses écrites en vrac. Il tient compte du signe : demander que A soit allumée et demander qu’elle soit éteinte sont deux conditions différentes.

Si A ou B est allumée, les vingt règles sont satisfaites. Si A et B sont éteintes, il faut que les vingt autres lampes soient toutes allumées. Ce raisonnement donne trois comptages simples.

| Configurations comptées sur le cercle de 44 lampes | Nombre |
|---|---:|
| Tous les réglages autorisés par le cercle | 1 568 397 606 |
| Parmi eux, ceux où A et B sont éteintes | 350 704 367 |
| Parmi ces derniers, ceux où les vingt autres lampes désignées sont allumées | 4 |

Il reste **1 217 693 243 solutions**. Les 4 845 groupes de quatre règles peuvent tous échouer ensemble sur le même réglage alterné. Ce calcul lit les vingt règles et utilise trois passages du compteur sur le cercle. Il n’a besoin d’énumérer aucun quadruplet.

Lorsque plusieurs paires de lampes sont nécessaires, le programme prend une clause encore libre et essaie ses trois paires de valeurs. Une couverture par des paires doit utiliser au moins l’une des trois. Après la détection, le calcul réunit les fixations identiques et élimine celles qui se contredisent. Le nombre de paires nécessaires peut faire croître le coût exponentiellement. Le prototype limite cette recherche à deux paires par défaut, et, en cas d’échec, reprend toutes les clauses avec le comptage exact par fusion des fixations.

## Un autre raccourci lorsqu’aucune paire ne suffit

Sur un cercle de seize lampes, marquons huit positions. Écrivons, pour chacun des 56 trios de positions marquées, « au moins une de ces trois lampes doit être allumée ». Toutes ces règles ensemble disent simplement **« au plus deux lampes marquées peuvent être éteintes »**. Le programme vérifie que chaque trio figure bien parmi les clauses, avec les polarités attendues, puis parcourt le cercle en gardant un compteur à trois valeurs : zéro, une ou deux lampes marquées éteintes. Un chemin qui en atteint trois est écarté.

Le comptage trouve **205 solutions**, sans former les 367 290 quadruplets de règles. Si on retire la règle sur les lampes 1, 3 et 5, quatre réglages supplémentaires deviennent possibles. Le total passe à **209**. Remettre une copie d’une autre règle donne à nouveau 56 lignes mais laisse le total à 209. Le test de complétude reconnaît cette différence. Ce raccourci reconnaît le bloc lorsqu’il représente toute la liste des règles supplémentaires. [Encodages de contraintes de cardinalité, Carsten Sinz](https://www.carstensinz.de/papers/CP-2005.pdf)

## Pourquoi trois par trois ne suffit pas

Les deux anciens cas d’abstention ont été rejoués. À six lampes, le quadruplet est vide et **13 des 20** réglages satisfont les règles. À cinq lampes, le quadruplet contient le réglage `00101` et **5 des 10** réglages satisfont les règles. Le dessin des quatre règles est complet dans les deux cas.

À dix lampes, on a construit quatre règles telles que chacun des quatre trios peut échouer ensemble. Les nombres de réglages correspondants sont 5, 3, 2 et 1. Pour faire échouer les quatre règles à la fois, il faudrait que les lampes 1 et 2 soient éteintes et que les lampes 4 et 5 soient allumées. Les deux premières obligent la lampe 3 à être allumée. Les deux dernières l’obligent à être éteinte. Le quadruplet est donc impossible. Inverser un seul signe rend le quadruplet possible sur cinq réglages.

Pour des règles à trois lampes portant sur des positions toutes différentes d’une règle à l’autre, chaque sous-ensemble peut au contraire imposer une fixation distincte et réalisable. Le développement symbolique livré peut alors conserver $2^t$ termes pour $t$ règles. C’est une limite de l’algorithme étudié. Le problème général P contre NP reste ouvert.

Pour reproduire le banc depuis la racine du projet, exécuter

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0035/essai.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json
```

[Programme](../../../laboratoire/07_EXPERIMENTS/CYC-0035/groupes.py) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md) · [Bilan des cinq agents](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0035-audit.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (traite le premier cas de quatre règles laissé ouvert par)
- résout : [[2 - Constatations du laboratoire/2026-11-28-garantie-decoupage-et-quota|Une même règle peut donner un grand déficit ou un seul quota]] (reconnaît un quota de deux lampes en complément de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md`](../../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)
