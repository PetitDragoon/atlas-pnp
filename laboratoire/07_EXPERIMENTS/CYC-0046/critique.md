# Relecture contradictoire de CYC-0046

**Verdict du 28 novembre 2026.** La version 1 établit le minimum huit pour le graphe entier en période quatre. La borne inférieure couvre les prescriptions initiales qui provoquent des déductions en cascade. Le certificat à huit passe tous les filtres demandés. Aucune correction scientifique n’est nécessaire.

La relecture porte sur la [proposition et sa démonstration](../../05_PROOFS/DRAFTS/CYC-0046.md), SHA-256 `e8ff4555df2936314a6b7aac6907d1a01c4bc73e096d940e4d129bd90f2fb912`, et sur son [énoncé](../../01_PROBLEM/cycle-0046/spec.md), SHA-256 `94b9ec948bdb55d7de43d57fead3c86ff0f0b1896620611f2d6ae1d7aeb37b7d`. J’ai utilisé ces deux pièces et reconstruit le graphe et le couplage pour le contrôle numérique.

## Objections à la borne inférieure

| Objection examinée | Résolution |
|---|---|
| Un défaut de Hall pourrait porter sur une seule place d’un site et empêcher de lire une coupe de sites. | Les deux places ont le même voisinage. Les réunir préserve le défaut strict. Les places et les liaisons sont en nombres égaux, donc Hall s’applique du côté des places. Parmi les liaisons touchant la rive, seules les sorties prescrites de son bord disparaissent du voisinage. Avec la 4-régularité, le défaut équivaut à plus de la moitié du bord en sorties initiales. Le bord est pair et compte au plus douze liaisons. |
| Deux fibres de la seconde famille pourraient se rejoindre à la fermeture périodique et produire un cycle plus long. | Pour une arête de type 2, la variation de y compense le changement du terme ajouté dans t. Pour le type 3, le changement de couche compense le changement de sous-réseau. Le parcours 2 puis 3 augmente k d’une unité entre deux sites A. Dans une fibre, les coordonnées x, t et k déterminent ce site A, donc le premier retour a lieu après quatre paires de pas. Le même raisonnement sur x donne la longueur huit de chaque cycle de la première famille. |
| Enlever six cycles bicolores pourrait séparer deux composantes monochromes de couleurs différentes. | Les huit classes d’intersection forment un cycle de classes de taille quatre. Six suppressions laissent au plus une classe vide. Chaque classe occupée garde une voisine occupée, et toute paire de classes consécutives occupées a toutes ses adjacences. Le graphe restant est connexe, y compris entre deux sommets d’une même classe. À x, y et k fixés, les deux sites portent les valeurs distinctes y et y + 1 de t, dans un ordre qui dépend de la parité de k. Chaque paire de cycles a donc au plus une intersection. L’autre couleur occupe au plus neuf sites. |
| La borne sur les petits côtés pourrait sous-estimer leurs arêtes internes, en particulier à huit sites. | Les six différences non nulles des trois voisins horizontaux sont distinctes modulo quatre. Les couches consécutives ont un seul niveau de voisins en commun, où l’un des deux sites A a un seul voisin. Les couches opposées n’ont aucun niveau commun. Le graphe biparti simple a donc maille au moins six. Dans une rive de sept sites, la petite part a au plus trois sites et la borne sur les paires donne au plus sept arêtes. À huit sites, le seul partage restant est 4 + 4 et dix arêtes demanderaient au moins huit paires de voisins pour six disponibles. À neuf sites, le partage critique 4 + 5 autorise au plus onze arêtes pour douze requises. Ces comptes s’appliquent aussi aux rives disconnexes. |
| Les liaisons internes inconnues au point fixe pourraient se concentrer sur moins de sites que leur nombre. | Toute partie d’une rive d’au plus six sites induit une forêt ou un cycle à six sites sans corde. Toute corde autorisée dans ce cycle biparti donnerait un carré. Ainsi, le nombre H de liaisons internes inconnues est au plus égal au nombre de sites qu’elles touchent. Chaque extrémité conserve au moins une place sortante disponible au point fixe. Pourtant les sorties de bord déjà imposées donnent une capacité sortante totale H + b/2 − O′ < H. Cela couvre aussi H = 0, les déductions extérieures et les déductions successives. |
| Le choix de la petite rive ou d’un représentant par symétrie pourrait oublier des masques. | Passer à la rive complémentaire transforme les sorties de bord en entrées. Renverser toutes les flèches échange les deux règles de fermeture et préserve l’existence d’un prolongement. L’ordre des deux parts dans le compte des paires est libre. Aucun quotient par translation ni par rotation n’intervient. |

## Contre-calcul sur les huit lectures

Pour le recalcul, j’ai numéroté un site par `2*(x+4*y+16*k)+s`. Pour la cellule de numéro `i=x+4*y+16*k`, l’arête `4*i+l` porte le type `l` de la preuve. Le bit zéro place la tête sur A et le bit un sur B. L’affectation opposée donne la queue.

Sur la rive `{3,9,10,11,34,40,42,43}`, je retrouve les neuf arêtes internes `20,21,22,70,71,81,83,84,87` et les six arêtes libres du bord `9,34,38,69,82,86`. Les huit lectures ont la queue dans la rive et la tête à l’extérieur. Leurs seize extrémités sont distinctes. Aucun site n’a deux incidences connues, donc la fermeture s’arrête immédiatement. Les seize places entrantes de la rive ont quinze liaisons candidates.

J’ai calculé un couplage de cardinal maximal par chemins augmentants, en partant des 256 liaisons et en dupliquant chaque site en deux places. Les têtes donnent 255 liaisons appariées. Un calcul séparé sur les queues donne aussi 255. Dans ce second calcul, la recherche alternée depuis la liaison non appariée atteint exactement les huit sites indiqués. Cette distinction entre têtes et queues explique comment le même ensemble intervient dans les deux certificats.

Dans le tableau, chaque case donne les comptes d’entrées et de sorties imposées. Le bord a la taille indiquée pour chacun des niveaux de la ligne.

| Fibre | Bord | Niveau 0 | Niveau 1 | Niveau 2 | Niveau 3 |
|---|---:|---|---|---|---|
| x | 32 | (0,0) | (0,2) | (2,0) | (0,0) |
| y | 32 | (0,0) | (0,0) | (0,0) | (0,0) |
| k | 32 | (0,1) | (0,1) | (1,0) | (1,0) |
| h | 64 | (0,4) | (4,0) | — | — |
| j | 32 | (0,0) | (4,0) | (0,4) | (0,0) |

Dans chaque fibre, les deux comptes restent au plus égaux à la demi-taille de son bord, condition nécessaire et suffisante pour équilibrer ce bord pris isolément. Les filtres sont donc franchis. La démonstration de la borne inférieure repose sur la seule fermeture, ce qui garantit sa validité après ajout de ces filtres. Le résultat se limite à la période et au graphe de l’énoncé.
