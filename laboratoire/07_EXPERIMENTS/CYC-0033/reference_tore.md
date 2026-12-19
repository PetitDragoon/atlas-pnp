# Clôture du témoin du tore à 9 884 occurrences

La clause `(4,11)` est impliquée par le fichier initial. Sous l’hypothèse ¬4, les clauses de la clique (1,4), (2,4), (3,4) forcent les trois entrées positives. Les occurrences 1 et 6 forcent 7 et 8. L’occurrence 8 impose ¬5, la 11 impose 9 et la 13 impose ¬10. La 18 force alors 6 et la 19 force 4. CaDiCaL trouve un modèle du fichier et conclut UNSAT aussi bien sous ¬4 que sous ¬4 ∧ ¬11. Ces contrôles portent sur les occurrences antérieures à l’ajout, même après permutation.

## Comptage et certification

Chaque ligne ci-dessous est une composante proposée. La notation des noms et numéros d’occurrence utilise le DIMACS canonique et commence à un.

| Score | Noms de la composante | Occurrences certifiées avant ajout | Après ajout |
|---:|---|---:|---:|
| 0 | 4 et 132–259 | 8 765 | 8 766 |
| 0 | 260 et 261 | 9 | 9 |
| 2 | 1, 2, 3, 7, 9, 10 | refus | refus |
| 2 | 262–265 | refus | refus |
| 3 | 5, 8 | refus | refus |
| 3 | 6 | refus | refus |
| 10 | H = 11–131 | 1 211 | 1 212 |

Les noms de H ont dix occurrences de chaque signe dans les couches du tore. Le pont ajoute une occurrence positive du nom 11. La paire ajoutée fait passer ses compteurs de (11,10) à (12,10) et ceux du nom 4 de (253,0) à (254,0). Le minimum reste égal à 10 et 0 respectivement. Le vérificateur du domaine H fourni confirme les indices 20–1 229, 1 238 et, après ajout, 9 885. Le vérificateur signe réellement tous les indices de chacun des domaines, y compris les occurrences communes à plusieurs domaines. Le pont appartient à H et au domaine {260,261}. L’ajout appartient à H et au domaine contenant le port 4.

| Occurrences | Méthode | Domaines certifiés | Union des retraits libres | Union avec les quatre ports protégés | Reste protégé |
|---:|---|---|---:|---:|---:|
| 9 884 | Comptage | Les trois domaines admis ci-dessus | 9 863 | 1 219 | 8 665 |
| 9 884 | Structure CYC-0030 | H | 1 211 | 1 211 | 8 673 |
| 9 885 | Comptage | Les mêmes trois | 9 864 | 1 220 | 8 665 |
| 9 885 | Structure CYC-0030 | Aucun candidat proposé | 0 | 0 | 9 885 |

La structure conserve la binaire ajoutée, qui contient l’unité acquise 4. Dans le noyau d’incidence, la coordonnée 4 est nulle puisque la somme des onze lignes de sa couche sur une orbite de translation la laisse seule. La ligne ajoutée impose ainsi que la coordonnée 11 soit nulle. Le rejeu vérifie la disparition de l’unique proposition structurelle H alors que son certificat sur les occurrences brutes demeure valide.

Les quatre ports historiques dans l’ordre sont 1, 2, 3 et 4. Sur les deux fichiers entiers et tous les résidus protégés, CaDiCaL accepte exactement 0111, 1011, 1101 et 1111 parmi les seize mots. Le retrait libre par comptage accepte aussi 0110, 1010, 1100 et 1110 car il traverse le port 4. La différence de projection rend observable la nécessité de protéger le bord.

La présentation signée de graine 3019 mélange les noms, leur polarité, les occurrences et l’ordre des littéraux. Les ports deviennent −103, −12, −76, −77. La paire ajoutée utilise les littéraux −77 et 78 et se trouve en position 7 208. Le certificat de H met 66 noms à vrai et 55 à faux dans cette présentation. Le reçu donne l’image signée de chaque nom, les couples de compteurs, les propositions, les témoins, les intervalles exacts des indices canoniques et l’empreinte des indices dans l’ordre du fichier soumis. [Reçu des quatre présentations et des archives](reference_tore.json)

## Reprise du périmètre de CYC-0030

Le comptage retrouve H sur les 12 présentations du générateur de croissance et sur les 8 présentations du générateur à directions adverses. Pour chaque taille archivée, le rejeu reconstruit le brut et le masqué, chacun en ordre canonique et sous le renommage signé archivé. Les 20 empreintes DIMACS concordent avec leurs reçus de CYC-0030. Ces 20 présentations correspondent à cinq triplets de paramètres. L’original canonique à 9 884 occurrences figure aussi parmi elles.

| Série | Paramètres (n,p,w) | Occurrences de H certifiées | Union protégée |
|---|---|---:|---:|
| Croissance | 3,5,2 | 251 | 255 |
| Croissance | 4,7,8 | 687 | 703 |
| Croissance | 5,11,12 | 2 179 | 2 203 |
| Directions adverses | 3,11,4 | 1 211 | 1 219 |
| Directions adverses | 4,13,8 | 2 367 | 2 383 |

Dans ce tableau, la protection couvre les n entrées et la garde du générateur. Les deux nombres restent identiques à travers les quatre présentations de chaque triplet. Le contrôle par le domaine attendu intervient après la découverte et les résultats sont limités à ces témoins finis.

Depuis la racine, `python3 -B laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.py` rejoue les 24 cas et compare le JSON produit au reçu. Le script utilise le CaDiCaL déjà archivé dans le projet. [Programme du rejeu](reference_tore.py)
