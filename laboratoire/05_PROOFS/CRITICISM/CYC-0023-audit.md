# Audit indépendant de CYC-0023

**Avis favorable au niveau 3** pour la classification des prescriptions de zéro à cinq liaisons distinctes du réseau numéroté de période deux et pour l’exactitude du filtre augmenté sur ce domaine.

## Correspondance avec l’énoncé gelé

J’ai confronté l’énoncé, la démonstration, la critique indépendante, sa réponse, la relecture de formalisation et la fiche datée aux sources de l’expérience. Dans le constructeur historique, le site vaut 2(4k + 2y + x) + s et le bit désigne l’indice de la tête parmi les deux extrémités. Le bit 1 oriente de A vers B. L’application (x, y, k, s) ↦ (x, y, k, x ⊕ y ⊕ k ⊕ s) fournit les 16 sommets de Q₄. Les indices congrus à 1, 2, 3 et 0 modulo quatre changent respectivement x, y, k et h. Les six tranches représentent les trois premières coupes et leurs compléments. La moitié h = 1 vaut {1, 2, 4, 7, 8, 11, 13, 14} et son bord comprend exactement les huit multiples de quatre de 0 à 28.

## Comparaison aux orientations complètes

J’ai exécuté depuis la racine `python3 -B experiences/seuil_glace_periode_deux.py | cmp - laboratoire/07_EXPERIMENTS/RESULTS/CYC-0023-glace.json` avec `pipefail`. La commande s’est achevée avec le code 0. La sortie est identique octet par octet au fichier dont le SHA-256 est `591466102e216a34310ca3f2217977faa11af32dc4755a2bbfa0e951e3c024aa`.

Le produit des six choix de deux sorties à chacun des huit sites A représente chaque orientation équilibrée sur A une fois. Le contrôle des huit sites B en garde 2 970. L’oracle intersecte ensuite les ensembles de mots compatibles avec chaque lecture. L’ordre strictement croissant des indices, les deux signes et le contrôle de chaque total par 2ᵖ C(32,p) couvrent 7 061 121 masques, lecture vide comprise. Les nombres d’incompatibles aux six cardinaux successifs sont 0, 0, 0, 128, 7 904 et 237 312, soit 245 344.

Le filtre appelle directement `fermeture`, puis `projections` sur la fermeture réussie. L’expérience exécute ces verdicts sur chaque masque incompatible. Pour un masque prolongeable, on peut fixer une orientation complète témoin. À chaque étape, lorsque le quota d’un sens est atteint, cette orientation place toutes les arêtes restantes dans l’autre sens. Par induction, elle prolonge la fermeture et empêche toute contradiction locale. Sur chaque bord, les orientations libres du témoin compensent exactement le flux fixé. Il est donc correct de conclure à l’acceptation des masques prolongeables par les deux filtres.

## Minimum, famille des erreurs et correction

Le premier cardinal manqué est cinq. Le programme recueille les manques du filtre historique comme tuples ordonnés de couples (indice, bit). Il construit séparément les choix de cinq arêtes du quatrième bord dans chacun des deux sens, vérifie que les familles sont disjointes puis compare leur union à l’ensemble effectif des manques par égalité d’ensembles. Les 56 prescriptions entrantes et les 56 sortantes épuisent les 112 manques. Le contrôle supplémentaire utilise la même fermeture, une seule région et la valeur absolue de la différence entre nombres de flèches entrantes et sortantes. Sur chacun des 112 cas, cet écart vaut cinq et il reste trois arêtes libres. Aucun incompatible des six cardinaux ne passe le filtre augmenté.

J’ai également énuméré les ensembles de 1 à 8 sommets directement à partir des extrémités numérotées. Les huit minima de bord sont 4, 6, 8, 8, 10, 10, 10, 8. Les ensembles de huit sommets à bord d’au plus huit sont exactement les huit demi-cubes coordonnés. Un contrôle distinct des 448 prescriptions de cinq flèches concordantes sur les quatre coupes a retrouvé 336 rejets historiques sur les trois directions visibles, 112 acceptations sur la quatrième et 448 rejets après l’ajout.

## Objections et portée

La critique sur Hall est levée par le choix de l’ensemble des extrémités d’un lot d’arêtes libres et par l’égalité des totaux de places et d’arêtes. Pour un petit côté, le retrait d’un sommet entièrement résolu préserve l’excès par compensation de ses deux entrées et deux sorties. Les cas d’égalité à huit sommets conduisent aux moitiés coordonnées, en accord avec le contrôle direct ci-dessus. La relecture de formalisation retrouve aussi les incompatibilités en les engendrant par les coupes. La preuve mathématique relue et les deux modes de comptage portent sur la période 2, pour des masques non ordonnés de zéro à cinq liaisons distinctes, avec leurs signes. Une extension aux cardinaux supérieurs, à d’autres périodes ou au problème P contre NP reste ouverte. Le cycle ne comporte ni cible Lean gelée ni vérification par le noyau.
