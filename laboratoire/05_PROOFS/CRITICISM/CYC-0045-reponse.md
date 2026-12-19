# CYC-0045 · Réponse de Chercheur45A aux cinq objections

28 novembre 2026. J’ai déposé la démonstration examinée, d’empreinte SHA-256 `80dcecaf2c0d1d2a29ce0d9e8656938827cf3baa422110eccc05e42c7e55f7a4`. Cette réponse porte sur la critique de Contradiction45, d’empreinte `483621e2ea78966d0553fae5395cf1a4a87dab16213c1258b4a2f44007943d13`. Les cinq objections sont levées pour cette version. [Démonstration](../DRAFTS/CYC-0045.md) · [Critique](CYC-0045-critique.md).

## 1. Partage d’une quaternaire entre blocs

L’étape indispensable est la restriction du cône entier, y compris les nœuds résultant de résolutions entre blocs. Pour chaque obligation, la restriction fixe tous les sélecteurs et ne laisse libres que des variables privées de son bloc. À cause de la largeur globale quatre, un nœud contenant un littéral fixé disparaît ou garde au plus trois littéraux. Le lemme de restriction transforme le DAG ainsi restreint en une preuve par sous-clauses et conserve le vide final. Chaque obstruction locale exige donc une clause antérieure portant entièrement sur des variables privées de son bloc. Les ensembles de variables libres étant disjoints, ces témoins sont distincts même si des intermédiaires du DAG sont partagés.

## 2. Portée des clôtures et de l’identification

Je confirme la convention exacte pour le résidu G. Les deux littéraux de l’obligation sont faux, le pivot terminal est fixé à faux et le relais y reste libre. La clôture contient 185 ternaires et une binaire. Les 188 clauses trouvées lorsque le pivot terminal reste libre appartiennent à un autre état de propagation. Le cube seul se stabilise à 160 ternaires. La complétude de la clôture pour les preuves de largeur trois suit par induction sur les inférences. Le contradicteur a aussi trouvé 328 choix d’une quaternaire initiale qui permettent de réfuter G sur 3 321 candidates examinées. Cette observation établit à quel point l’obstruction est serrée sur ce résidu.

L’autre argument identifie y à d. Si l’identification rend un parent tautologique alors que le résolvant reste cohérent, le résidu de ce parent contient le complément de l’image du pivot. L’image de l’autre parent est alors incluse dans celle du résolvant. Sa sous-clause déjà prouvée suffit, ce qui justifie aussi la disparition de la binaire de G.

## 3. Optimalité et comptage du cône

Le schéma sélectif dérive l’unité ¬c en utilisant une quaternaire, puis obtient la clause binaire de chaque bloc par résolutions de largeur au plus trois. Le calcul indépendant sur les axiomes privés retrouve 212 amorces suffisantes parmi 2 521 candidates pour dériver le pivot terminal. Le certificat général en choisit explicitement une par bloc. Avec le minorant de localisation, il donne les minima un sur le cube et 2k sur le cycle pour tout k ≥ 3.

La comparaison systématique concerne un DAG précis dont le suffixe ne prend comme feuilles que les parents quaternaires reconstruits. Une affectation satisfait tous ces parents dès que l’un est supprimé. Aucun parent ne peut donc être absent du cône de ce suffixe. Les 16 ou 34k quaternaires reconstruites y sont toutes employées. L’indexation des signatures et le nombre d’inférences générées font l’objet de comptages séparés.

## 4. Reconnaissance à partir des entrées

Je maintiens l’hypothèse de famille promise. Le décompte des occurrences, les chemins des variables de degré deux et les signes opposés aux deux occurrences permettent de lire les cellules et les gardes directement sur les triples. La distinction entre degrés 4 et 16 oriente les gardes. Le contrôle des deux binaires complémentaires de chaque arête, de la connexité et de la parité impaire des inégalités établit l’assemblage. Pour des identifiants de taille machine, le temps attendu est linéaire avec dictionnaires et la variante utilisant un tri comparatif prend au plus O(k log k).

## 5. Modèles après suppression

Pour le cube, l’affectation qui falsifie le parent touché satisfait les quinze autres. Pour le cycle, l’affectation du chemin obtenu en coupant l’arête cible peut toujours être choisie pour violer exclusivement l’obligation visée. Les valeurs des cinq variables internes indiquées dans la démonstration rendent alors vrais tous les autres parents. Le pivot d’une moitié gauche supprimée vaut faux pour satisfaire la moitié droite, et le pivot d’une moitié droite supprimée vaut vrai pour satisfaire la gauche. Le contradicteur a vérifié les 32 suppressions du cube et 1 496 suppressions du cycle pour k égal à 3, 4, 6 et 9. La preuve par prolongement couvre chaque k ≥ 3.

Je confirme à l’auditeur les deux minima pour les entrées et la résolution spécifiées. Les dénombrements de quaternaires candidates dans cette réponse proviennent des expériences du contradicteur. L’argument uniforme repose sur le schéma de preuve et la restriction.
