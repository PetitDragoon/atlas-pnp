# Confrontation des trois enveloppes
Les trois rapports comparent la maille 1/(2^p|E_m|) à la même δ_k et ramènent exactement l’échec à un côté de lecteur couvrant tout le support. On prend les deux valeurs de sortie sans payer une inversion supplémentaire. La densité de cette couverture demeure la quantité à minorer pour tous les circuits.

| Rapport | Ligne qui utilise le lecteur ordinaire | Garantie démontrée et reste |
|---|---|---|
| A | §Dérivation 1, fixer le premier opérande d’une porte B₂ rend sa sortie affine. | Un côté non vide contient un plat de codimension ≤q+1 pour q portes non affines dans le cône. Aucun prix supérieur à n2ⁿ n’est obtenu. Une porte-oracle à K entrées garde K−1 opérandes. |
| B | §Dérivation 2, le même branchement construit un arbre adaptatif de parités de profondeur ≤q+1. | Les mots du support de poids ≤t rencontrent chaque cellule de rang ≤t. Une couverture de profondeur affine d a densité ≥2^−max(0,d−t). Les couvertures plus profondes restent à traiter. L’arbre du prédicat oracle a une grande profondeur même si le lecteur le paie une seule porte. |
| C | §Dérivation, sous-modèle ordinaire, substitution des portes en ordre inverse. | Une substitution B₂ multiplie par deux fils au plus et élève le degré d’au plus un après multilinéarisation, y compris avec partage. Un côté non vide de degré e a densité ≥2^−e. Le coût d’un oracle n’encadre pas son degré. |

La direction retient B, le filtre de degré de C et la contre-épreuve stricte A à K fils. Pour amplifier le rayon t, partager une bibliothèque d’indicatrices par blocs de variables dans le producteur. Préciser aussi le minorant pour tous les lecteurs par recouvrement des supports et ce qu’apporterait une famille standard de fonctions pseudo-aléatoires sûre contre des observateurs non uniformes. Cette dernière hypothèse doit rester explicite.
