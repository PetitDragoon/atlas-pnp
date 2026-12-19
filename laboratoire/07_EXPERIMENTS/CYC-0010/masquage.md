# Parité gardée masquée et condensation locale

Pour tout entier n ≥ 3, la règle gelée refuse au nœud forcé d’une 3-CNF satisfaisable. Le support de ce nœud reste la parité gardée de CYC-0008. Il admet les deux branches affines « a = 1 » et « la somme des x est paire ». L’échec se produit dans la reconnaissance de l’encodage, puis dans le secours en CNF de largeur trois.

## Construction et modèle

On reprend les n entrées x, les n−1 fils privés correspondant aux sommes partielles successives et la clause binaire (a ∨ ¬z) sur la dernière somme z. Chaque clause ternaire (l₁ ∨ l₂ ∨ l₃) de la chaîne est remplacée par quatre clauses, avec deux variables t et s propres à cette occurrence.

| t | s | Seule clause qui impose un littéral ancien | Condition |
|---|---|---|---|
| 0 | 0 | (l₁ ∨ t ∨ s) | l₁ |
| 0 | 1 | (l₂ ∨ t ∨ ¬s) | l₂ |
| 1 | 0 | (l₃ ∨ ¬t ∨ s) | l₃ |
| 1 | 1 | (l₃ ∨ ¬t ∨ ¬s) | l₃ |

La projection existentielle des quatre clauses restitue exactement l’ancienne clause. L’indépendance des paires permet de choisir un prolongement pour chaque occurrence. Le bloc possède L = 2n + 8(n−1) noms et 16(n−1)+1 clauses. À l’extérieur, une clique de L+1 noms contient les x, le garde a et des noms frais. Pour chaque paire de la clique, on ajoute la disjonction positive des deux noms. La formule entière possède un modèle explicite. On fixe tous les noms de la clique à 1, on calcule chaque somme partielle par XOR et on choisit pour chaque paire la première ligne du tableau dont le littéral est vrai.

## Présence du bloc dans l’arbre sélectionné

Tant qu’il reste un privé, ses voisins appartiennent aux L noms du bloc. Éliminer un privé ne crée des arêtes qu’entre ces noms. Son degré reste donc au plus L−1, tandis que chaque nom extérieur ou de bord a au moins L voisins dans la clique intacte. Le choix de degré minimum élimine tous les privés en premier, pour tout départage des noms. La largeur induite vaut L grâce à la clique restante. Si elle dépasse le seuil du sélecteur, la clique forme un cœur de degré supérieur au seuil et le sélecteur conserve ce même ordre. Si elle est sous le seuil ou l’atteint, le sélecteur conserve directement le plan.

Les privés induisent un graphe connexe. Dans chaque gadget les sélecteurs sont adjacents entre eux et au fil de sortie de la porte. Dès la deuxième porte, ils touchent aussi le fil de sortie précédent. Chaque clause du bloc contient un privé, et aucune clause extérieure n’en contient. L’élimination d’un sommet d’un graphe privé connexe relie entre eux ses voisins privés restants. Tout seau privé transmet donc son sous-arbre à un seau privé ultérieur jusqu’au dernier. Ce dernier seau réunit toutes et seulement les feuilles du bloc. Son bord est exactement l’ensemble des x et de a. Ce raisonnement donne un nœud sur tout l’intervalle n ≥ 3, y compris après renommage et permutation des occurrences.

## Refus de la règle gelée

Dans un gadget, chaque ensemble de trois noms porte au plus deux clauses. Les sélecteurs ne sont utilisés nulle part ailleurs. Il faudrait quatre clauses d’une même parité sur un triplet pour obtenir une équation. Le groupe binaire de la garde contient une seule des deux clauses nécessaires. Tous les sélecteurs ont leurs deux signes, et chaque fil de parité les a aussi dans les encodages des portes. Aucune variable privée pure ne disparaît. Les 16(n−1)+1 clauses touchent le privé, donc le compilateur passe au secours de CYC-0008.

Le support du bloc obtenu après projection accepte exactement les mots pour lesquels a vaut 1 ou la somme des x est paire. Toute clause non tautologique impliquée par ce support doit contenir a positivement. En effet, la tranche a = 1 est universelle. De plus, une clause impliquée doit contenir chacune des n entrées x. S’il en manque une, fixer a à 0 et falsifier ses autres littéraux laisse ce bit disponible pour compléter en parité paire. Toute clause non triviale d’une CNF exacte sur le bord a donc une largeur d’au moins n+1. Une CNF sans clause accepte trop de mots, et la clause vide en exclut trop. Comme le secours serait exact en cas de succès, il doit refuser pour tout ordre des noms privés dès n = 3.

Dans la présentation canonique à n = 3, le nœud 486 contient les 33 feuilles du bloc. L’élimination du nom 5 rencontre les clauses (¬12 ∨ ¬11 ∨ 5) et (¬14 ∨ ¬13 ∨ ¬5). Leur résolvante a les quatre littéraux ¬14, ¬13, ¬12, ¬11. Ces numéros sont des identifiants du témoin enregistré.

## Réparation expérimentale sur la coupe initiale

Le prétraitement reçoit les clauses du bloc et le bord du nœud initial. Il groupe les noms privés selon la liste exacte de leurs indices d’occurrence. Lorsqu’exactement deux noms possèdent la même liste de quatre indices et qu’au plus trois autres noms figurent dans ces clauses, il projette la paire par une table d’au plus 32 affectations. Si la projection interdit exactement un mot sur les autres noms, la clause qui interdit ce mot remplace les quatre clauses. Les noms choisis n’apparaissent dans aucune autre clause du bloc. Des paires distinctes ne peuvent partager une clause de largeur trois, car celle-ci devrait contenir les quatre noms des deux paires. Ces substitutions préservent ainsi la projection conjointe. Le travail de table est au plus 32 essais sur quatre clauses par paire, en plus du coût polynomial du groupement des occurrences.

Dans cette famille, les t et s d’un gadget ont précisément ses quatre occurrences. Chaque fil privé de la chaîne apparaît au moins huit fois dans les gadgets de sa porte de sortie, où son littéral l₃ est dupliqué. La procédure retrouve donc toutes les paires, puis toutes les clauses initiales. La règle gelée appelée sur ces clauses et **le même bord** reconnaît n−1 paquets et rend le descripteur à deux branches. Elle n’a pas reçu le modèle global ni la liste des paires attendues. La comparaison avec les clauses d’origine sert au contrôle après condensation. Ce prétraitement reste extérieur à la règle gelée.

## Mesures et reproduction

La présentation I est canonique. La présentation R permute les noms et les occurrences et inverse les littéraux de chaque clause. Chaque nœud a été recherché par ses feuilles dans le véritable plan CYC-0006 puis son bord a été vérifié. Pour n ≤ 6, un DPLL indépendant sur les clauses masquées brutes vérifie chaque mot de bord. Le script compare ces réponses à la parité gardée et au descripteur réparé. Toutes les instances du tableau ont aussi passé le contrôle direct du modèle global sur leurs clauses.

| n | Clauses globales | Nœuds I / R | Clauses mixtes | Essais locaux par présentation | Mots admis / examinés par présentation |
|---:|---:|---|---:|---:|---|
| 3 | 286 | 486 / 343 | 33 | 120 | 12 / 16 |
| 4 | 577 | 1017 / 1017 | 49 | 180 | 24 / 32 |
| 5 | 968 | 1739 / 1370 | 65 | 240 | 48 / 64 |
| 6 | 1 459 | 2661 / 1618 | 81 | 300 | 96 / 128 |
| 8 | 2 741 | 5096 / 4305 | 113 | 420 | — |
| 16 | 11 869 | 22767 / 16972 | 241 | 900 | — |
| 32 | 49 325 | 96342 / 93288 | 497 | 1 860 | — |

Les quatorze exécutions observent zéro paquet avant condensation, une résolvante de largeur quatre au premier refus du secours local, puis deux branches après réparation. Le nombre d’essais locaux compte les affectations effectivement évaluées par la condensation, avec arrêt au premier prolongement. Le modèle global certifie la satisfaisabilité indépendamment d’une éventuelle décision du compilateur à la racine.

Depuis la racine du projet, lancer `python3 -B laboratoire/07_EXPERIMENTS/CYC-0010/masquage.py`. Les mesures détaillées et les résolvantes par présentation figurent dans [masquage.json](masquage.json). Le générateur, le prétraitement et les contrôles se trouvent dans [masquage.py](masquage.py).
