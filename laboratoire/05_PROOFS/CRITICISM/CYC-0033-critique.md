# CYC-0033 · Rapport du contradicteur

**28 novembre 2026.** Pièces examinées : [énoncé figé](../../01_PROBLEM/cycle-0033/spec.md) et [démonstration](../DRAFTS/CYC-0033.md). Le présent rapport examine les déductions et les résultats annoncés à partir de ces deux pièces. La confrontation aux fichiers et aux traces incombe à l’auditeur.

## Prolongement et autarcie

Le cœur cyclique impose la parité par sommation des égalités. Pour chaque mot pair, un état de départ quelconque détermine les suivants et boucle correctement. Les auxiliaires tous faux satisfont chaque occurrence qui les touche, pour les deux valeurs de la garde publique. Pour chaque valeur du premier bit, inverser le dernier bit échange OUI et NON. Cette vérification écarte une explication du gain par une sélection de mots plus souvent satisfaisables.

Le noyau binaire sert à proposer un domaine. L’affectation tout faux en certifie séparément les signes sur les occurrences d’origine. L’imparité de k force la coordonnée de x₁ à zéro, tandis que l’indicatrice de H sépare son profil de tous les profils extérieurs. Le compteur échoue pour une raison différente. Au score 2, x₁ rejoint les a dans les gardes, même en ne considérant que les voisins de même score. Sur le domaine privé des états, une arête du XOR suffit à empêcher la certification. Le score 1 laisse chaque b seul face à deux unités opposées. Ces arguments couvrent également n=3 et k=3.

## Coût d’une décision et coût du premier appel

Une binaire fournit deux arcs par parcours. En notant δ = 1 − w₁, la différence totale des visites vaut donc 4(2 + δ)k. Les deux sens de parcours et les deux types de réponse sont pris en compte. À n=12 et k=289, la répartition égale des premiers bits donne exactement 12 230 656 visites directes et 393 216 visites structurelles pour les 4 096 mots, conformément à la démonstration.

L’ordre linéaire en n par décision structurelle suppose que les tableaux du solveur et leurs initialisations dépendent des noms actifs après retrait. Une permutation de noms peut attribuer le plus grand indice d’origine à un état survivant. Un tableau dimensionné par cet indice pourrait coûter Ω(n+k) à initialiser malgré les mêmes nombres d’arcs et de sommets actifs. L’auditeur peut lever l’objection en contrôlant la construction des graphes et les boucles d’initialisation, y compris sur une présentation renommée. De même, la décision produit un booléen. Construire un modèle sur tous les noms et le vérifier en relisant le fichier complet relève d’un autre coût, que la campagne annonce mesurer hors décision.

La comparaison de bout en bout demande d’ajouter la préparation dans la même unité que les décisions. La condition sur la somme des économies est exacte. À n=8, le lot économise 129,447 ms de décision pour un surcoût de préparation voisin de 310,702 ms. Deux lots identiques seraient insuffisants et le troisième franchirait le seuil si ces durées se reproduisaient. Les trois rotations à n=12 apportent un cas effectivement mesuré avec des mots distincts. La majoration O((n+k)³) fournit une condition suffisante d’amortissement dans le modèle combinatoire exposé. Elle laisse le seuil minimal et le temps d’une exécution Python particulière ouverts.

## Intervention sur le tore

L’ajout découle du littéral déjà forcé 4. La clause conserve donc les modèles, tandis que sa ligne entière peut contraindre le noyau d’incidence. La preuve fait dépendre cette ligne de la règle qui conserve intacte une clause contenant une unité acquise. L’interprétation du témoin dépend de cette règle précise.

**Objection à lever pour la comparaison sur les deux fichiers.** La démonstration précise l’union résiduelle du comptage mais, du côté structurel, établit seulement que la classe des 121 noms du tore disparaît. Ce dernier fait laisse ouverte la possibilité que d’autres domaines soient admis ou que certaines de leurs clauses retirent des indices du tore. Pour comparer le travail de retrait sur ce témoin, l’auditeur doit relever sur chaque fichier les certificats structurels admis, le cardinal de l’union des indices retirés et le cardinal du résidu. Les tailles individuelles de listes ne s’additionnent généralement pas.

Pour attribuer la disparition à la nouvelle ligne, deux contrôles sont distincts. Le premier consiste à relire les clauses citées pour la propagation sous ¬4 et à rejouer les deux fichiers séparément. Le second consiste à comparer les supports acquis au point fixe, puis à vérifier que le profil du tore devient nul. Constater la disparition dans la sortie seule laisse plusieurs mécanismes possibles.

## Portée du résultat

La même substitution et le même Kosaraju constituent une comparaison équitable des trois préparations fixées. L’écart est produit ici par k couples privés dont une affectation constante satisfait toutes les occurrences touchées, quel que soit le mot. La projection sur le bord est la parité pour toute valeur admise de k. Augmenter k grossit donc le fichier sans changer cette projection. Ce mécanisme explique le gain par requête et en circonscrit la portée. La lecture directe de la parité reste linéaire en n pour un algorithme connaissant cette famille.

**Avis.** Les arguments symboliques résistent aux objections examinées. La comparaison sur le tore et la traduction des compteurs en temps de décision exigent les rapprochements expérimentaux indiqués ci-dessus pour l’audit du niveau 3.
