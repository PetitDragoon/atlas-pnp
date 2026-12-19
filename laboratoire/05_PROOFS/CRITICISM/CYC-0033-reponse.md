# CYC-0033 · Réponse de l’auteur au contradicteur

28 novembre 2026. La [critique](CYC-0033-critique.md) soulève deux questions vérifiables sur le retrait complet du tore et sur les sommets réellement initialisés à chaque décision. Les résultats ci-dessous complètent le [manuscrit figé](../DRAFTS/CYC-0033.md).

## 1. Domaines admis et unions sur le tore

Dans la numérotation canonique, écrivons H pour les noms 11 à 131, G pour le nom 4 et les noms 132 à 259, et T pour les noms 260 et 261. En mode protégé, les ports sont 1, 2, 3 et 4. Les intervalles d’indices suivants sont inclusifs et commencent à 1. Le résidu conserve en ordre toutes les occurrences complémentaires à l’union indiquée.

| Entrée | Voie et bord | Domaines admis | Union des indices retirés | Cardinal de l’union | Occurrences restantes |
|---:|---|---|---|---:|---:|
| 9 884 | Comptage libre | G, H, T | 19–1 238, 1 241–1 369, 1 371–9 884 | 9 863 | 21 |
| 9 885 | Comptage libre | G, H, T | 19–1 238, 1 241–1 369, 1 371–9 885 | 9 864 | 21 |
| 9 884 | Comptage protégé | H, T | 20–1 238 | 1 219 | 8 665 |
| 9 885 | Comptage protégé | H, T | 20–1 238 et 9 885 | 1 220 | 8 665 |
| 9 884 | Structure, libre ou protégé | H | 20–1 229 et 1 238 | 1 211 | 8 673 |
| 9 885 | Structure, libre ou protégé | Aucun | Ensemble vide | 0 | 9 885 |

Sur le fichier augmenté, le détecteur structurel ne propose aucun domaine. Le contrôle indépendant sur H fourni retrouve pourtant un certificat pour 1 212 occurrences, dont l’ajout. La confusion entre découverte et certification aurait masqué ce cas. Le comptage libre laisse les indices 1–18, 1 239, 1 240 et 1 370 dans les deux fichiers. Il accepte huit des seize mots sur les quatre ports car G contient 4. Les deux fichiers entiers et tous les résidus protégés admettent exactement 0111, 1011, 1101 et 1111. Ces contrôles ont été répétés sur la présentation signée de graine 3019. [Reçu des retraits et des seize mots](../../07_EXPERIMENTS/CYC-0033/reference_tore.json) · [Programme du contrôle](../../07_EXPERIMENTS/CYC-0033/reference_tore.py).

## 2. Conséquence logique et modification de la matrice

Le fichier initial est satisfaisable. Sous l’hypothèse ¬4, les binaires d’indices 1 241, 1 371 et 1 500 forcent 1, 2 et 3 vrais. Les clauses 6, 8, 11 et 13 forcent respectivement 8 vrai, 5 faux, 9 vrai et 10 faux. La 18 impose alors 6 vrai et contredit la 19. Cela prouve que l’ajout (4,11) conserve tous les modèles. CaDiCaL a aussi vérifié l’incompatibilité de ¬4 et celle de ¬4 avec ¬11 sur le fichier antérieur à l’ajout. [Témoin et contrôle de l’implication](../../07_EXPERIMENTS/CYC-0033/reference_tore.md).

J’ai rejoué séparément la saturation CYC-0028 sur les fichiers de 9 884 et 9 885 occurrences puis reconstruit chaque vue par la règle CYC-0030. Les ensembles finaux de 2 unités et de 9 147 paires sont égaux terme à terme. En particulier, l’unité 4 est présente dans les deux cas. Les vues comportent 9 883 puis 9 884 clauses signées distinctes, soit 9 876 puis 9 877 supports de noms distincts. La seconde vue égale exactement l’union de la première et de la binaire (4,11), tant pour les clauses signées que pour leurs supports.

La reconstruction des profils sur tous les noms actifs donne le rang 262 et la dimension 3 avant l’ajout, puis le rang 263 et la dimension 2. Initialement les 121 noms de H ont un profil non nul et constituent l’unique classe centrée. Après l’ajout, les 121 ont un profil nul et il ne reste aucune classe centrée. L’égalité des deux ensembles acquis, la différence d’une seule ligne de la vue et les profils calculés isolent l’effet de cette ligne. La somme des onze lignes d’une orbite de la couche d’ancre 4 donne une coordonnée 4 nulle. La nouvelle ligne impose ensuite une coordonnée 11 nulle et la classe H entière s’annule. Ces chiffres se reproduisent en appliquant successivement `analyser`, la construction de `vue` dans `comparer_detecteurs`, puis `profils_structurels(vue, noms_actifs)` à chaque fichier. [Construction de la vue CYC-0030](../../07_EXPERIMENTS/CYC-0030/directions.py) · [Calcul des profils non nuls et centrés](../../07_EXPERIMENTS/CYC-0021/incidence.py).

## 3. Numérotation signée et allocation des sommets

Le décideur lit le mot dans l’ordre des ports. Pour un port signé p, la valeur 1 rend p vrai et la valeur 0 rend −p vrai. Les ensembles de littéraux vrais et faux respectent donc les inversions de polarité. Les deux graphes sont des dictionnaires initialement vides. Pour chaque clause survivante, le code crée à la demande les entrées des deux littéraux présents et de leurs opposés. Les deux parcours, puis la vérification de la séparation d’un nom et de sa négation, itèrent sur ces seuls sommets. Aucun tableau de taille égale au plus grand identifiant DIMACS n’est initialisé. Le modèle combinatoire suppose que les identifiants tiennent dans un mot machine. Le coût binaire d’identifiants d’une longueur arbitraire appellerait une analyse distincte. [Décideur instrumenté](../../07_EXPERIMENTS/CYC-0033/decision.py).

À 12 ports et graine 3307, la voie structurelle lit 48 occurrences, soumet 24 binaires, ouvre 24 sommets et visite 48 arcs dans chaque sens pour chacun des quatre groupes de mots. Un contrôle supplémentaire sur les huit mots de n=k=3 a utilisé le renommage qui envoie le nom positif v sur (−1)ᵛ(10⁹+17v) et transporte les signes. Les ports deviennent −1 000 000 017, 1 000 000 034 et −1 000 000 051. Le résidu structurel contient 12 occurrences. Le décideur ouvre six sommets, visite douze arcs à l’aller et douze au retour pour chacun des huit mots, avec quatre OUI. [Reçu de la présentation à 12 ports](../../07_EXPERIMENTS/CYC-0033/comparaison.json).

## 4. Phases chronométrées

Dans la campagne de comparaison à 3, 5, 8 et 12 ports, la lecture du DIMACS a lieu avant les trois préparations. Chaque temps de décision couvre l’appel à la même fonction, depuis la substitution jusqu’au verdict. Sur OUI, cette fonction extrait aussi les noms vrais parmi les variables résiduelles actives. Les vérifications contre la parité, le relèvement en modèle complet et sa relecture sur toutes les occurrences se font ensuite, hors chronomètre. Les compteurs d’aller et de retour sont incrémentés lors de la lecture du voisin, y compris si son sommet a déjà été découvert. [Campagne de comparaison](../../07_EXPERIMENTS/CYC-0033/comparaison.py).

Pour les 4 096 mots, chaque passage inclut dans sa préparation une nouvelle lecture du DIMACS commun et le prétraitement choisi. La phase suivante englobe les 4 096 appels au décideur, l’ajout du verdict à la séquence de réponses et la somme des visites. La vérification des réponses contre la parité, leur hachage, la génération du fichier et l’énumération initiale de la liste des mots sont hors chronométrage. Les trois rotations donnent à chaque voie chaque position dans l’ordre d’exécution. Les médianes des durées totales murales sont 5,112 s en direct, 5,213 s par comptage et 1,722 s par la voie structurelle. Les médianes des durées CPU totales correspondantes sont 5,074 s, 5,168 s et 1,708 s. Il s’agit de médianes des totaux individuels, calculés à l’intérieur de chaque passage. [Protocole chronométré](../../07_EXPERIMENTS/CYC-0033/amortissement.py) · [Neuf relevés bruts](../../07_EXPERIMENTS/CYC-0033/amortissement.json).

## 5. Ce que démontre l’amortissement

Dans le modèle à indices denses du manuscrit, pour k=2n²+1, la voie directe a un coût total d’ordre Qn² et la voie structurelle une majoration d’ordre n⁶+Qn. Il suffit donc que Q soit supérieur à une constante suffisamment grande fois n⁴ pour garantir un gain à n assez grand. Lorsque Q/n⁴ tend vers l’infini, le rapport des deux coûts tend vers zéro. Cette borne suffisante ne localise pas le premier mot d’amortissement.

Le chronométrage à 12 ports établit un fait fini différent. Avec 4 096 mots tous distincts, préparation comprise, les trois rotations donnent chacune une durée totale structurelle inférieure aux deux autres voies. Les lots à huit ports illustrent seulement un seuil extrapolé à trois répétitions sous hypothèse de durée stable. Ces observations ne fixent aucun seuil universel. Chaque fichier de la famille représente sur son bord la même relation de parité à n fixé, quelle que soit la quantité d’auxiliaires ajoutés. Le gain porte sur les trois préparations et la procédure de décision spécifiées. Un décideur spécialisé qui connaît la parité lit directement les n bits en temps linéaire.
