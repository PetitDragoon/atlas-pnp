# CYC-0017 · Obligations de la piste par collisions

| Étape | Objet vérifiable | Point à éprouver |
|---|---|---|
| Loi de base | Dédupliquer les fonctions, compter toutes les paires ordonnées, diagonale comprise. | Un tirage de DAG pondère une fonction par son nombre de descriptions. |
| Projection | Considérer les ℓ=n−2 cubiques t₁₂ᵢ, leur poids total J, puis k coordonnées. Conditionnellement à J, décrire la restriction par tirage sans remise. | Les deux fonctions F et G sont indépendantes. Les coordonnées d’une même fonction peuvent rester corrélées. |
| Décomposition | Écrire X comme somme des carrés des biais de Walsh, pondérés par binom(k,r) pour les supports de taille r. Relier les deux premiers niveaux aux moments de J. | La borne supérieure requiert tous les ordres. Une obstruction sur un seul ordre peut suffire pour une minoration. |
| Calendrier | Éprouver une loi à poids total central, réalisable par circuits, à n=52, m=104. Tester si des marges à un bit équitables suffisent. | Une sous-famille explicite laisse ouverte la pondération des autres fonctions. |
| Portée logique | Vérifier le sens de l’inégalité entre variation totale et χ². | Un certificat qui échoue peut accompagner une petite variation totale. Une réfutation asymptotique doit couvrir une queue complète pour un même couple fixé. |
