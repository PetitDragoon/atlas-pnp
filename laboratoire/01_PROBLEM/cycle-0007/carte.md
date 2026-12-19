# CYC-0007 · Carte des obligations

| Obligation | Difficulté | Épreuve adverse |
|---|---|---|
| Relier les fils à Y | Évaluer les deux vrais fils d’entrée de chaque porte du DAG. Un même choix de fil doit être utilisable sur toutes les ancres d’un groupe. | Fils identiques ou réutilisés, porte dont une seule entrée est constante sur Y mais varie hors de Y. |
| Produire des blocs admissibles | Après les restrictions antérieures, les fils peuvent être affines seulement sur la cellule atteinte. Expliquer pourquoi l’enveloppe de tout le bloc évite les NON. | Trois ancres peuvent engendrer un quatrième point NON alors que toute paire reste admissible. |
| Relier le volume et q | Un décompte de volumes demande des ensembles disjoints dans l’espace de toutes les tables. Les seules enveloppes d’une partition arbitraire de Y peuvent se rencontrer. | Deux branches redondantes, cellule vide, dernière équation de sortie, q+1 supérieur à N. |
| Décider les petits cas | Sur F₂, calculer les enveloppes puis certifier le minimum sur les partitions, indépendamment des circuits de test. | Sur trois variables, distinguer les 33 tables intermédiaires des 218 NON. Vérifier le partage sur le cas à six portes non affines du cycle précédent. |
| Évaluer la portée | Comparer le coût de circuits généraux avec les bornes en v et q. Traiter les plafonds de chacune et l’ordre des quantificateurs du transfert. | Même un grand nombre de classes ne force pas a priori un exposant supérieur à un. |
