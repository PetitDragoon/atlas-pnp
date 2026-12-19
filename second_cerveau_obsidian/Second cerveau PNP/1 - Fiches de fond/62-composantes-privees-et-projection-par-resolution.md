---
aliases:
  - "Retrouver le bloc gardé quand le contexte contient des binaires"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/62-composantes-privees-et-projection-par-resolution.md"
---

# Retrouver le bloc gardé quand le contexte contient des binaires

Statut — CYC-0038 clos au niveau 3 le 28 novembre 2026, découverte et projection sur le cycle à deux attaches.  
Relevé — 2026-11-28  
Mots-clés — copie extérieure, contexte binaire, composante privée, séparation des ports, garde commune, projection existentielle, résolution binaire, coût de découverte, coût de projection  
Concepts — coupure, compression, decision, verification, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment isoler un groupe de clauses quand les contraintes à deux termes apparaissent aussi dans le reste de la formule ?** On retire les variables visibles du graphe des cooccurrences et on examine séparément chaque groupe de variables internes encore reliées. Dans la famille étudiée, les clauses du groupe recherché rencontrent trois variables visibles et toutes ses clauses à trois termes en ont exactement une en commun. Un lien entre une variable interne du groupe et une variable interne du reste peut les réunir.

**Pourquoi chercher les composantes privées avant de projeter le bloc attaché par résolution ?** Une copie d’état z = y₁ fait échouer le regroupement des noms présents dans une binaire. Supprimer les ports du graphe brut de cooccurrence puis reprendre les occurrences de chaque composante permet de tester sa signature propre.

**Que devient le support de trois ports quand une implication est retirée ?** Après fixation de la garde et résolution des deux 2-CNF, le triplet 010 devient admis et le support passe à sept lignes. Le raccourci par composantes équilibrées refuse cette tranche.

## En mots simples

La présence d’une clause à deux termes ne suffit plus à repérer un bloc si le reste du fichier en contient aussi. On met de côté les variables visibles pour voir quels groupes de variables internes restent reliés. On revient ensuite aux clauses de chaque groupe pour lire quelles variables visibles elles touchent. Sur la famille étudiée, cette lecture distingue le bloc même si de nouvelles clauses à deux termes sont ajoutées ailleurs. Un seul lien entre deux variables internes de groupes différents peut faire disparaître cette séparation tout en conservant les mêmes solutions visibles.

## Ce qui a débloqué

- **Familles** — décomposition, logique
- **Sphère de départ** — logique et preuve
- **Transformation** — Découper le graphe sur les variables privées avant de tester les ports de chaque composante et de projeter le bloc retenu.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Calculer les composantes privées dans le graphe des clauses, après retrait des sommets publics. — ancrage : « Retirer les sommets publics du graphe de cooccurrence des **clauses brutes**, puis calculer toutes les composantes de privés. »
- **Hypothèse qui rend l’outil applicable** — Le bloc candidat doit toucher trois ports et comporter des binaires et des ternaires, avec un seul port commun à toutes ses ternaires. — ancrage : « La signature retenue exige trois ports, au moins une binaire et une ternaire, et exactement un port commun à toutes ses ternaires. »
- **Forme d’obstacle levé** — Il fallait distinguer le bloc attaché du contexte après la copie d’un état extérieur. — ancrage : « Sur le témoin à un état copié, on retrouve 578 privés, 871 indices et les trois ports. »
- **Ce que l’outil ne donne pas** — Une égalité avec un état du contexte peut fusionner les groupes et faire échouer le critère de reconnaissance.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Une copie d’état rend visible la limite du regroupement de CYC-0036. Ajouter les deux binaires qui imposent z=y₁ au fichier de 919 clauses fait entrer les noms y₁ et z dans le domaine historique. Une occurrence XOR incidente à y₁ contient un autre état privé extérieur à ce domaine. Le localiseur historique refuse. La copie d’un port déjà attaché peut au contraire faire accepter un domaine trop grand. Les deux cas gardent la même relation sur les mots publics. [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Méthode historique]] · [Fichier entier à 921 clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0038/cycle-12-copie-etat.cnf)

Retirer les sommets publics du graphe de cooccurrence des **clauses brutes**, puis calculer toutes les composantes de privés. Reprendre les indices d’origine de chaque composante et les ports publics qu’ils rencontrent. La signature retenue exige trois ports, au moins une binaire et une ternaire, et exactement un port commun à toutes ses ternaires. La composante de l’anneau attaché a cette signature. La composante des états XOR contient des ternaires sur des ports différents et toute nouvelle composante créée uniquement avec des binaires manque de ternaires. Pour le générateur de CYC-0036, on retrouve ainsi l’unique domaine attendu après tout ajout de clauses binaires qui ne mentionne aucun de ses privés. La garantie couvre les binaires entre états XOR, ports et nouveaux privés, y compris les contextes devenus incompatibles. Sur le témoin à un état copié, on retrouve 578 privés, 871 indices et les trois ports. [Règle exécutable](../../../laboratoire/07_EXPERIMENTS/CYC-0038/blocs.py)

Sur une 3-CNF générale, cette règle rend toutes les composantes qui satisfont la signature. Deux anneaux identiques à privés disjoints sur les mêmes ports en donnent deux. Un pont d’égalité entre l’état y₁ et le site a₁ relie le bloc et le contexte en une composante qui échoue au test de garde. Ce pont conserve pourtant tous les mots publics, car la valeur initiale du cycle XOR est libre pour tout mot admis. La correction du remplacement par la relation projetée tient à l’absence des privés éliminés dans le reste des occurrences. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0038.md)

Sur l’objet déjà localisé, la référence de la fiche 28 fixe la garde, élimine les privés par résolution dans chacune des deux 2-CNF, puis réunit leurs supports selon la garde. Elle retrouve x₁ ∨ (x₂=x₃), comme la tomographie. Enlever une implication autorise le triplet 010 et la référence calcule exactement ce nouveau support de sept lignes. Le raccourci par composantes équilibrées refuse cette tranche. Sur le fichier canonique à 921 occurrences, le projecteur historique examine 421 656 clauses aux pivots. Dans la tranche libre, ses examens sont au moins (k−2)(k−1) pour k couples privés. Ce coût tient à sa relecture de la formule pour chaque variable éliminée. [[1 - Fiches de fond/28-supports-sat-par-resolution|Fiche 28]] · [Recompter les examens](../../../laboratoire/07_EXPERIMENTS/CYC-0038/balayages.py) · [Bilan et temps mesurés](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 7).** Coquille d'accord corrigée dans « Résultat » : « incident » devient « incidente ». Rien d'autre ne change.

## Liaisons

- précise : [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Retrouver trois ports par les binaires et projeter la relation du cycle attaché]] (précise la condition de découverte du bloc de)
- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (applique après séparation des ports la projection exacte par résolution de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/62-composantes-privees-et-projection-par-resolution.md`](../../../fiches/62-composantes-privees-et-projection-par-resolution.md)
