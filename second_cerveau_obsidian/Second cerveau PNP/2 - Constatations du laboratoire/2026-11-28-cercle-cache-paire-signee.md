---
aliases:
  - "Un cercle caché se reconnaît aux deux signes de ses fenêtres"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-cercle-cache-paire-signee.md"
---

# Un cercle caché se reconnaît aux deux signes de ses fenêtres

Statut — Théorème mathématique et compteur exact depuis le DIMACS entier  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, comptage exact, cercle caché, codegré, DIMACS, paire de littéraux signés, coût binaire, clause dissidente, combinatoire, construction, inclusion-exclusion  
Concepts — comptage, verification, compression
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment compter exactement les solutions d’une formule qui impose, sur un cycle de variables dont l’ordre n’est pas donné, que trois voisines ne prennent jamais la même valeur ?** On retrouve d’abord les trios du cycle : chacun interdit à la fois tout vrai et tout faux, ce qui donne une clause entièrement positive et une entièrement négative sur les mêmes trois variables. Deux variables sont voisines exactement lorsqu’elles appartiennent ensemble à deux de ces trios, pour un cycle de cinq variables ou plus. Si toutes les autres clauses partagent une même paire de littéraux signés, on compte tous les mots du cycle, on retranche ceux où cette paire est fausse, puis on réintroduit parmi eux ceux qui satisfont les obligations restantes.

**Que retrouve le compteur sur le fichier brouillé à 44 lampes ?** Le parcours du cercle est vérifié, puis le programme redécouvre la paire 10 et 15. Il retrouve les 1 217 693 243 modèles attendus à partir d’un fichier de 108 clauses.

**Que devient la méthode si une règle perd un littéral ?** Le cercle reste identifiable, et le reste peut présenter une nouvelle paire commune ou une seule exception à isoler. On compte alors sans l’exception, puis on retranche les solutions qui la violent. Sur sept lampes, le certificat ternaire est refusé et le calcul avec l’exception trouve les 20 solutions vérifiées par énumération.

## En mots simples

Une formule contient, mêlée à d’autres clauses, une contrainte cyclique : sur un cycle de variables dont l’ordre n’est pas donné, trois voisines ne prennent jamais la même valeur. Pour compter les solutions, il faut d’abord retrouver ce cycle à partir des clauses en vrac. Chaque trio du cycle laisse une trace reconnaissable, une clause toute positive et une toute négative sur les mêmes variables, et les voisins se lisent ensuite aux trios qu’ils partagent. Le risque est que les autres clauses imitent cette trace ; c’est exclu quand elles partagent toutes deux mêmes littéraux. Le compte se fait alors en ajoutant et en retranchant quelques comptes simples sur le cycle.

## Ce qui a débloqué

- **Familles** — combinatoire, construction
- **Sphère de départ** — complexité et algorithmes (comptage exact des modèles d’une 3-CNF depuis le DIMACS entier)
- **Transformation** — reconstruire le cercle caché à partir des paires de clauses uniformes opposées et du codegré, puis ramener le compte à des comptes sur le cercle par inclusion-exclusion autour de la paire de littéraux commune.
- **Sphère d’accueil** — combinatoire et graphes (codegré, inclusion-exclusion)
- **Outil** — lecture des supports de fenêtre ; voisinage par appartenance commune à deux supports ; compte par addition et retranchement autour de la paire commune, ou de l’exception isolée. — ancrage : « Deux variables sont voisines exactement lorsqu’elles appartiennent ensemble à deux de ces trios, pour un cycle de cinq variables ou plus. Si toutes les autres clauses partagent une même paire de littéraux signés, on compte tous les mots du cycle, on retranche ceux où cette paire est fausse, puis on réintroduit parmi eux ceux qui satisfont les obligations restantes. »
- **Hypothèse qui rend l’outil applicable** — cercle de cinq lampes ou plus ; toutes les règles supplémentaires ont une paire de littéraux signés en commun, ce qui les empêche de former à elles seules deux clauses opposées sur un autre trio, ou bien le reste présente une seule exception à isoler. — ancrage : « Si toutes les règles supplémentaires ont une paire de littéraux signés en commun, elles ne peuvent former à elles seules ces deux clauses opposées sur un autre trio. On lit donc directement tous les supports de fenêtre. Deux lampes sont voisines exactement lorsqu’elles appartiennent ensemble à deux de ces supports, pour un cercle de cinq lampes ou plus. »
- **Forme d’obstacle levé** — il fallait compter les solutions sans connaître l’ordre du cycle, à partir des seules clauses mélangées dans le fichier. — ancrage : « Pour compter les solutions, il faut d’abord retrouver ce cycle à partir des clauses en vrac. »
- **Ce que l’outil ne donne pas** — la fiche ne traite que le cas d’une paire commune et celui d’une seule exception.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une fenêtre de trois lampes consécutives interdit à la fois `000` et `111`. Dans le fichier, cela donne une clause entièrement positive et une entièrement négative sur les mêmes trois lampes. Si toutes les règles supplémentaires ont une paire de littéraux signés en commun, elles ne peuvent former à elles seules ces deux clauses opposées sur un autre trio. On lit donc directement tous les supports de fenêtre. Deux lampes sont voisines exactement lorsqu’elles appartiennent ensemble à deux de ces supports, pour un cercle de cinq lampes ou plus. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0060.md)

Le parcours du cercle est vérifié, puis on enlève ses deux clauses uniformes par fenêtre et on intersecte les règles restantes avec leurs signes. Lorsque les deux littéraux communs sont faux, chaque règle oblige sa troisième lampe à prendre une valeur précise. Le compte final additionne tous les mots du cercle, retranche ceux où le centre est faux, puis réintroduit parmi eux ceux qui satisfont toutes ces obligations. Sur le fichier brouillé à 44 lampes, le programme redécouvre la paire 10 et 15 et retrouve les **1 217 693 243** modèles attendus. [Fichier de 108 clauses et commande](../../../laboratoire/07_EXPERIMENTS/CYC-0060/experience.md)

Si une règle perd un littéral et garde le second, le cercle reste identifiable. Le reste peut présenter une nouvelle paire commune, ou une seule exception à isoler. Dans ce dernier cas, on calcule le nombre de solutions sans l’exception, puis on retranche les solutions qui la violent. Sur sept lampes, une règle devenue binaire fait refuser le certificat ternaire et le calcul avec l’exception trouve les 20 solutions vérifiées par énumération. [Cas de perte littérale](../../../laboratoire/07_EXPERIMENTS/CYC-0060/perte_par_suppression-7.cnf)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-cercle-cache-et-regles-transversales|Retrouver un cercle caché et décider ce que ses règles supplémentaires permettent]] (précise quand aucun support parasite ne peut tromper le reconnaisseur de)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes|Quatre règles toutes reliées : quels groupes faut-il vraiment tester ?]] (prolonge au DIMACS anonyme le comptage par paire signée de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-cercle-cache-paire-signee.md`](../../../fiches/2026-11-28-cercle-cache-paire-signee.md)
