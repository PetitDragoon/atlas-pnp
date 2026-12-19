# CYC-0089 · Seconde recherche, avec les mots de l’explorateur C

Auteur : direction, 7 décembre 2026, après ouverture simultanée des trois rapports. Index par le sens du 7 décembre 2026 à 13 h 24, postérieur à la dernière fiche modifiée.

## Questions et réponses

**Quelle est l’idée de C ?** Minorer le rang par un bloc triangulaire : une suite d’étiquettes sur laquelle I − M est triangulaire à diagonale 1 pour toute matrice admissible. C fabrique de longues suites avec une statistique lipschitzienne ψ des horaires : on garde les étiquettes où ψ(a) − ψ(d) ≥ R et on les trie par ψ(d). D’où c ≥ D·P[X − Y ≥ R], avec X et Y deux lois binomiales indépendantes.

**Le bibliothécaire l’avait-il retrouvée ?** Le principe, oui : son dépôt cite la borne par le plus grand sous-graphe induit acyclique (Bar-Yossef 2011, résumé seulement). La fabrication par une statistique lipschitzienne, non : il n’emploie que des ensembles indépendants A × D.

**Le carnet la contenait-il ?** Non. Seule la fiche de cadrage du 7 décembre mentionne un sous-graphe acyclique, par renvoi au dossier I.

## Requêtes et rendus

Par le sens (`mots_sens.py`, -k 10) :

1. « Une sous-matrice triangulaire à diagonale non nulle minore-t-elle le rang, comme un ensemble trompeur en complexité de communication ? » : résolution cap set par le rang, fiche 16, familles 090, 239, 321, 116, 067 et 126, résolution de la parité, cadrage de la route des blocs. Aucune ne construit un bloc triangulaire à partir d’un ordre sur des étiquettes.
2. « Ordonner des objets par une statistique lipschitzienne pour forcer des zéros au-dessus de la diagonale » : résolutions Riemann et nombres premiers, familles 190, 330, 300, 003, 285 et 356, blocage « indiscernables », thèse de Tate. Rapprochements de vocabulaire seulement.
3. « Inégalité de Paley–Zygmund pour minorer une queue de somme de pas symétriques » : familles 091, 090, 293, 055, 081, 006 et 306, veille pequalnp du 4 décembre, fiche 50, thèse de Tate. Aucune n’emploie l’inégalité pour une queue binomiale.

Par les mots (`memoire.py mots`) : « ensemble trompeur » rend la famille 173, sans rapport ; « fooling set » ne rend aucune fiche qui contienne les deux mots ; « triangulaire rang diagonale » rend la famille 254 et la résolution Riemann ; « Paley Zygmund » rend la famille 230 ; « lipschitzienne » rend six familles d’analyse et de géométrie ; « grappes » ne rend rien ; « sous-graphe acyclique » rend quatre familles sans rapport, le dépôt khanukov et la fiche de cadrage. `rg` dans `fiches/` : « fooling », « ensemble trompeur » et « Paley » n’apparaissent que dans la famille 230.

Littérature : pas de nouvelle recherche externe. Le dépôt `litterature` du cycle contient déjà la source du principe (Bar-Yossef 2011, borne du sous-graphe acyclique, lue à travers Golovnev 2018) et dit qu’aucun travail publié n’encadre ce rang. Les références que C donne de mémoire (Haemers, Kushilevitz et Nisan, Paley et Zygmund, Cramér) sont des outils généraux ; le dépôt `litterature` couvre le premier.

Verdict — retrouvée par la bibliographie

Portée du verdict : il vaut pour le principe du bloc triangulaire. La construction par une statistique lipschitzienne n’est ni dans le carnet ni dans les sources lues, et les explorateurs A et B l’ont trouvée aussi, séparément.

Test — l’idée vaut si la borne c ≥ D·P[X − Y ≥ R] est démontrée pour toute matrice admissible, si elle dépasse la borne par ensembles indépendants sur un cas calculé (R = 1 : N(N − 1)/2 contre N²/4), et si elle suffit à fixer l’ordre de E*(n). Elle serait réfutée par une matrice admissible de rang strictement inférieur à la taille d’un tel ensemble sur un petit cas.

## Références citées par C, de mémoire

Kushilevitz 1997 (ensembles trompeurs), Paley 1932 (inégalité du second moment), Cramér 1938 (grandes déviations) : lignes à ajouter par la direction dans `memoire/bibliographie-a-integrer/2026-12-07-cyc89-direction.csv`, avec la mention « de mémoire, à vérifier ».
