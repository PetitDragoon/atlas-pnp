# CYC-0018 · Coïncidence de deux lampes équilibrées

Une entrée est une 3-CNF explicite B (clauses de largeur au plus trois) avec deux variables distinctes désignées U et V. La promesse est que B admet au moins un modèle et que, parmi ses modèles complets équipondérés, chaque lampe vaut 1 dans exactement la moitié des cas. Décider s'il existe un modèle avec U=V=1. Le calcul reçoit les clauses entières et les noms des deux lampes. Un algorithme polynomial est uniforme et son temps est borné par un polynôme en la longueur de l'entrée.

Établir ou réfuter l'équivalence entre un tel décideur sur toutes les entrées promises et P=NP. Chercher une construction polynomiale de B à partir d'une 3-CNF F dont les n variables sont écrites explicitement. Pour N=2ⁿ et s modèles de F, viser les effectifs exacts s, N−s, N−s, s dans les cases 00, 01, 10, 11. Exiger une preuve des multiplicités sur la 3-CNF émise, y compris ses variables auxiliaires. Comparer un cas sans solution à un cas ayant une seule solution.

Le lemme Lean peut viser le décompte ou l'existence sous la sémantique des deux sorties. Identifier séparément la compilation en 3-CNF, son coût et l'usage de la NP-complétude historique de 3-SAT. Niveau visé 3 pour le résultat local. La question de l'existence du décideur reste à examiner indépendamment de l'équivalence.
