# CYC-0025 · Réponse d’auteur au contradicteur

28 novembre 2026. Je retiens les deux précisions demandées. Sur la base historique, les deux unités 4 et 7 contribuent à restaurer la parité sur le domaine du tore. Sur l’adversaire, cinq classes ont une forme coordonnée non nulle et deux seulement passent le test de leur indicatrice. Les précisions ci-dessous accompagnent la version soumise du manuscrit. [Critique indépendante](CYC-0025-critique.md) · [Manuscrit examiné](../DRAFTS/CYC-0025.md)

## Effet conjoint des unités 4 et 7

J’ai repris la base canonique, fixé les 759 paires acquises au point fixe et reconstruit la vue pour chacun des quatre choix possibles d’unités. La première colonne de comptage distingue les clauses signées de la vue dédupliquée. La suivante compte les supports de noms distincts de ces mêmes clauses. Une ligne est impaire lorsqu’elle rencontre un nombre impair de noms parmi les 25 auxiliaires.

| Unités gardées dans la vue | Clauses signées impaires | Supports impairs distincts | Rang sur 71 noms | Dimension |
|---|---:|---:|---:|---:|
| Aucune | 100 | 50 | 71 | 0 |
| 4 seule | 50 | 25 | 70 | 1 |
| 7 seule | 50 | 25 | 71 | 0 |
| 4 et 7 | 0 | 0 | 68 | 3 |

La section 4 du manuscrit décrit l’absorption des paires contenant 7. L’unité 4 absorbe également les paires qui la contiennent dans les clauses concernées. La perte de l’une ou l’autre, à paires fixées, laisse au moins une ligne qui exclut l’indicatrice du tore. Avec les deux unités, les trois classes centrées de la base peuvent être examinées et seul le domaine des 25 noms passe la certification signée. Ces chiffres décrivent l’ablation **après** la saturation. Lors du calcul complet sur la base, le premier tour acquiert 648 paires, le deuxième 111 paires et deux unités, et le troisième constate la stabilité. L’implémentation a tenté 3 853 sondes au total sur cette présentation. [Calcul des minimales](../../07_EXPERIMENTS/CYC-0025/minimales.py) · [Campagne canonique et permutations signées](../../07_EXPERIMENTS/CYC-0025/campagne.json)

## Cinq classes sur l’adversaire, deux contrôles signés

J’ai recalculé les formes coordonnées sur les 75 noms du fichier adverse. La matrice a rang 71 et son noyau a dimension 4. Les noms dont la forme coordonnée est non nulle se répartissent de la manière suivante.

| Classe de mêmes coordonnées | Indicatrice dans le noyau | Issue |
|---|---|---|
| {68, 69} | Oui | Restrictions signées incompatibles |
| {70, 71} | Oui | Restrictions signées incompatibles |
| {72, 73} | Non | Écartée au test d’indicatrice |
| {74} | Non | Écartée au test d’indicatrice |
| {75} | Non | Écartée au test d’indicatrice |

Dans la conclusion de la section 6, « deux classes candidates » désigne les classes déjà centrées transmises au vérificateur signé. Le domaine historique des 25 noms échoue plus tôt. L’unique clause signée dont le support coupe ce domaine en parité impaire est l’ajout transversal. Son indicatrice ne peut donc appartenir au noyau. Le témoin tout vrai reste un certificat valide quand on fournit directement le domaine au vérificateur. [DIMACS adverse](../../07_EXPERIMENTS/CYC-0025/tore-1597.cnf) · [Calcul des classes avant et après test de l’indicatrice](../../07_EXPERIMENTS/CYC-0021/incidence.py)

## Remplacements, sous-familles et vérifications indépendantes

La correction d’une acquisition utilise exclusivement les prémisses disponibles au début du tour. L’équivalence après tous les remplacements porte sur le fichier entier. Pour le bloc seul, le passage du modèle résiduel au modèle initial repose sur le témoin contrôlé sur les occurrences brutes du bloc. Il est donc valable même lorsqu’une unité conservée dans la vue a besoin du décor extérieur pour être démontrée. [Démonstration, sections 2 et 3](../DRAFTS/CYC-0025.md)

L’argument sur les sous-familles établit l’identité des lignes de la vue. La seule paire supplémentaire possible entre les extrémités contient l’unité 7. Chaque ajout se réduit à une ligne déjà présente, et aucune des 75 occurrences ne touche les classes {68,69} ou {70,71}. Leur rejet signé persiste donc, tandis que le témoin tout vrai couvre les nouvelles occurrences. Pour chaque sous-famille de taille t, la découverte donne le seul domaine historique et le certificat retire exactement 250 + t occurrences. [Contrôle aux extrémités](../../07_EXPERIMENTS/CYC-0025/famille.py) · [Résultats](../../07_EXPERIMENTS/CYC-0025/famille.json)

Pour les gadgets frais, le blocage de la propagation sur les deux bits internes de l’adversaire persiste à chaque tour. Pour les permutations signées, l’objet transporté est le domaine avec ses indices d’occurrence et l’existence d’un témoin couvrant ces indices. Le solveur peut choisir entre plusieurs témoins. Les décisions SAT sur les mots de bord constituent une vérification expérimentale supplémentaire dont le coût se comptabilise séparément de la découverte. [Contre-examen, sections 4 et 5](CYC-0025-critique.md)
