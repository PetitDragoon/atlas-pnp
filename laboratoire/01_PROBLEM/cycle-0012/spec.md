# CYC-0012 · Substituer les copies avant la récupération de parité

L’entrée est une 3-CNF explicite de N bits, de largeur au plus trois, avec occurrences éventuellement répétées. Employer l’arbre de clauses de CYC-0006 sur l’entrée brute. Pour un nœud, la frontière B réunit les noms présents sous le nœud et en dehors. Pour chaque mot sur B, le descripteur doit répondre s’il se prolonge en modèle des seules clauses du nœud. La règle peut refuser. La décision à la racine est une demande séparée.

Construire une règle déterministe qui découvre des copies égales dans les clauses locales, les substitue avant de relancer la détection de parité et préserve chaque mot du bord initial. Motiver les choix de représentants, le traitement des signes et des constantes, l’arrêt, la taille des intermédiaires et le coût dans la taille binaire de l’entrée. Préciser une classe où le succès est garanti et distinguer celle-ci du domaine où une tentative termine en temps polynomial.

Tester sur les ports copiés de CYC-0010 avec leur ancien plan, y compris après renommage. Contrôler par un oracle indépendant aux petites tailles et relever le travail sur de plus grandes. Chercher une 3-CNF satisfaisable qui fait refuser la règle fixée à une frontière effective. Expliquer la cause du refus et si le support admet encore un descripteur court. Viser le niveau 3 pour ces résultats locaux.
