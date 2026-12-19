---
aliases:
  - "Combien de clauses de largeur quatre faut-il pour exposer une contradiction binaire ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-deux-minima-sur-base-2cnf-minimale.md"
---

# Combien de clauses de largeur quatre faut-il pour exposer une contradiction binaire ?

Statut — Théorème mathématique de CYC-0054, avec certificats finis de réfutation et de retrait  
Relevé — 2026-11-28  
Mots-clés — 2-SAT, 3-SAT, minimalité par suppression, clause vide, largeur de résolution, DAG, restriction, cœur partagé, pivot neutre  
Concepts — decision, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Quand plusieurs clauses indispensables participent à une contradiction, combien de clauses à quatre littéraux faut-il réellement utiliser dans la preuve ?** On ne compte que les clauses distinctes dont dépend la contradiction finale, dans une réfutation de largeur au plus quatre. Un cœur complet partagé permet de payer une seule clause de largeur quatre pour toutes ses obligations. Dans la construction où seul le pivot est commun, il en faut une par obligation.

**Pourquoi la minimalité de la base binaire permet-elle de minorer le nombre de clauses quaternaires ?** Pour chaque clause, il existe une affectation qui rend celle-ci seule fausse. Elle efface les gardes des autres clauses et laisse un système qui ne se réfute pas en largeur trois. La clause de largeur quatre ainsi exigée ne peut servir à deux cœurs distincts dont les variables libres se recoupent en un nom au plus.

**Quel coût les certificats vérifient-ils et quelle autre mesure reste ouverte ?** Sur la base de quatre clauses en deux variables, les deux réfutations fournies utilisent respectivement deux et quatre clauses distinctes de largeur quatre. La preuve générale laisse ouverte la longueur minimale des réfutations pour les deux familles. [Portée de la preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0054.md)

## En mots simples

On mesure le nombre de clauses à quatre termes dont dépend la contradiction finale. Pour savoir si l’une d’elles est indispensable, on choisit des valeurs qui mettent une seule règle de départ en défaut. Ce qui reste impose alors l’emploi d’une clause à quatre termes. Quand deux groupes ont au plus une variable en commun, cette clause ne peut pas compter pour les deux. En revanche, les règles rattachées au même groupe complet peuvent toutes réutiliser la même clause.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — logique et preuve
- **Transformation** — Isoler chaque obligation par une affectation de la base pour compter les clauses de largeur quatre, puis construire une réfutation qui atteint ce compte.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Restreindre la preuve à une seule obligation en effaçant les gardes des autres règles. — ancrage : « Cette affectation efface les gardes des autres règles. »
- **Hypothèse qui rend l’outil applicable** — La suppression de chaque règle rend la base satisfaisable. — ancrage : « On peut la rendre seule fausse, car supprimer cette règle rend la base satisfaisable. »
- **Forme d’obstacle levé** — Empêcher qu’une même clause de largeur quatre soit comptée pour deux cœurs distincts. — ancrage : « Deux cœurs différents ont au plus un nom libre en commun. Une clause qui a besoin de quatre noms ne peut compter pour les deux. »
- **Ce que l’outil ne donne pas** — La mesure porte sur les clauses de largeur quatre parmi les ancêtres de la clause vide, dans les deux constructions spécifiées.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Soit une 2-CNF contradictoire dont chaque clause est indispensable. Pour chacune de ses m clauses, une garde la relie aux quatre axes d’un cœur. Dans une réfutation de largeur globale au plus quatre, le minimum de clauses quaternaires distinctes parmi les ancêtres du vide vaut **g** si les obligations se partagent g cœurs complets. Il vaut **m** si leurs axes sont privés et si les blocs partagent uniquement le pivot de la cellule −+−+. [Définition des deux constructions et preuve générale](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0054.md)

## Pourquoi la forme du cercle peut disparaître

Choisissons la règle que nous voulons éprouver. On peut la rendre seule fausse, car supprimer cette règle rend la base satisfaisable. Cette affectation efface les gardes des autres règles. La portion qui reste à réfuter est toujours le même petit système. Son certificat de fermeture interdit une réfutation de largeur trois. Il faut donc une clause de largeur quatre sur les variables restées libres. Deux cœurs différents ont au plus un nom libre en commun. Une clause qui a besoin de quatre noms ne peut compter pour les deux. [Restriction du DAG](../../../laboratoire/06_LEAN/CYC-0051/Restriction.lean) · [Obstruction locale](../../../laboratoire/06_LEAN/CYC-0051/Obstruction.lean)

Dans l’autre sens, une seule clause de largeur quatre suffit à déduire les quatre unités d’un cœur. Toutes les obligations de ce cœur s’en servent. Une fois les clauses de la base retrouvées, éliminer une variable combine au plus deux littéraux restants. La contradiction finale se déduit donc en largeur deux. Une unité est une clause d’un littéral. Si la base contient le vide, elle se réduit à cette obligation unique et on l’encode aussi. Les deux minima valent alors un. [Portée de la preuve Lean antérieure](../../../laboratoire/07_EXPERIMENTS/CYC-0054/transfert-lean.md)

## Un exemple en deux variables

Les quatre règles possibles sur x et y interdisent respectivement 00, 01, 10 et 11. Le partage en deux parties donne 76 axiomes et le pivot unique en donne 136. Le banc fournit pour chaque axiome un modèle qui falsifie cet axiome et satisfait toutes les autres règles. Il fournit aussi les deux réfutations complètes de coûts deux et quatre. [Données et vérification](../../../laboratoire/07_EXPERIMENTS/CYC-0054/experience.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-partage-interne-et-deductions-quaternaires|Quand une déduction à quatre lampes peut servir plusieurs règles]] (généralise à toute 2-CNF minimale les deux minima du cercle de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-lean-deux-minima-quaternaires|Lean vérifie combien de clauses de largeur quatre sont nécessaires sur deux cercles de 3-SAT]] (utilise le lemme de restriction et le certificat local vérifiés dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-deux-minima-sur-base-2cnf-minimale.md`](../../../fiches/2026-11-28-deux-minima-sur-base-2cnf-minimale.md)
