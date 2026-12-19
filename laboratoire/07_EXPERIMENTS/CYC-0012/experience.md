# CYC-0012 · Campagnes sur les copies

Le plan de CYC-0006 reçoit les occurrences brutes. Le banc identifie le nœud à contrôler, vérifie ses indices de feuilles et le bord calculé à partir de l’arbre. Le compilateur reçoit le plan, ses occurrences et la géométrie, puis relit ces feuilles. Les origines des copies, les étiquettes du générateur et les modèles de contrôle restent dans le banc. La racine est interrogée séparément. [Programme](campagne.py) · [Règle](../../01_PROBLEM/cycle-0012/regle.md) · [Moteur](substitution.py)

## Ports copiés

Le banc reproduit le refus de CYC-0010 au bloc des ports copiés sur douze présentations. La règle de CYC-0012 retourne au même nœud une branche qui exige la garde et une autre qui exige la parité paire des données. Les assertions comparent les noms et les constantes des deux équations aux valeurs attendues, y compris après renommage. Les douze demandes à la racine retournent SAT et chaque modèle global annoncé est vérifié clause par clause. Les tailles 3, 4, 5 sont aussi contrôlées par DPLL sur tous les mots du bord dans les deux présentations, soit 224 mots dont 168 admis. [Relevés pour chaque nœud](mesures.json)

| Données | Clauses de la formule | Feuilles du bloc | Substitutions | Condensations | Clauses envoyées au dernier compilateur | XOR retrouvés |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 514 | 49 | 8 | 8 | 9 | 2 |
| 4 | 1 063 | 73 | 12 | 12 | 13 | 3 |
| 5 | 1 808 | 97 | 16 | 16 | 17 | 4 |
| 8 | 5 219 | 169 | 28 | 28 | 29 | 7 |
| 16 | 22 939 | 361 | 60 | 60 | 61 | 15 |
| 32 | 96 011 | 745 | 124 | 124 | 125 | 31 |

Une condensation projette les deux sélecteurs privés d’un paquet de quatre clauses et restitue une clause de la porte d’origine. Les quatre clauses ainsi reconstituées par porte composent une équation. Le prétraitement des ports historiques effectue trois tours, dont le dernier vérifie la stabilité. À 32 données en présentation initiale, il évalue 1 860 affectations de petites tables lors des condensations. La sortie finale contient deux lignes sur 33 coordonnées, sans résolution par paires. Les compteurs de tours et d’affectations mesurent des opérations différentes et ne donnent pas un temps machine.

## Copies signées et égalités déduites

Deux variantes exercent les conditions de succès. Dans la première, trois liens, dont deux oppositions, imposent que la copie finale retrouve le signe d’origine. À 16 données, 180 noms privés sont substitués. Dans la deuxième, deux quartets ternaires codent les équations s+h+k=0 et c+h+k=0. Le moteur déduit s=c, substitue une copie, puis élimine le paquet restant grâce à un témoin privé exclusif. À 16 données, il compte 60 substitutions, 60 paquets retirés et 60 condensations en quatre tours. Chacune des deux variantes passe les huit présentations testées et les huit demandes séparées à la racine. Pour ces deux séries, 96 et 32 mots ont respectivement été comparés exhaustivement à DPLL aux petites tailles. [Campagne et définitions des générateurs](campagne.py)

## Deux refus au même support de parité gardée

En remplaçant chaque implication d’égalité par deux ternaires avec une variable fraîche et des signes opposés, on empêche la reconnaissance des égalités par les paquets. Le modèle complet est vérifié et le moteur refuse au bloc. L’absorption locale de ces deux ternaires restaure l’implication et permet de réessayer. [Mesures de la règle gelée et de la réparation distincte](copies_cachees.md) · [Relevés](copies_cachees.json)

Un autre encodage calcule chaque bit de parité par trois portes, OU, ET, puis ET avec une entrée niée. Sur douze présentations de tailles 3, 4, 5, 8, 16, 32, la règle ne trouve aucune copie, aucun paquet ni aucune paire à condenser. Chaque nœud désigné et chaque racine refusent, malgré un modèle global vérifié. Aux tailles 3, 4, 5, 8 les deux présentations couvrent 1 248 mots du bord, dont 936 admis, en accord avec la parité gardée. Aux tailles 3 à 5, DPLL vérifie aussi pour chacune des 500 paires de noms hors garde examinées, en comptant les deux présentations, qu’un modèle les rend égaux et qu’un autre les rend différents. La preuve pour tout n≥3 utilise les coordonnées dont dépendent les fonctions des portes. [Preuve et géométrie](../../05_PROOFS/DRAFTS/CYC-0012.md) · [Données](mesures.json)

Le plus petit cas testé a 74 clauses au total et 19 feuilles dans le bloc. Son bord contient la garde et trois bits. Douze des seize mots sont admis, et chacun des quatre mots rejetés a tous ses voisins immédiats admis. Une clause qui en rejette un doit donc porter sur quatre variables. Le secours de largeur trois refuse déjà sur ce cas.

## Contrôle distinct de la projection

Un second programme énumère les modèles sur tous les noms bruts, puis les projette sur le bord demandé. Il couvre toutes les tables ternaires et leurs huit bords, plusieurs milliers de demandes sur des contraintes signées, des copies dont deux visibles équivalents, des contradictions, des constantes, les coordonnées inessentielles et un identifiant de 4 097 bits. Un cas signalé par la critique possède quatre clauses à deux sélecteurs communs et quatre autres noms au total. Sa projection est le OU des quatre ports. Le moteur respecte le plafond de trois et refuse la condensation. Sur 3 482 demandes, 1 855 résultats affines et 1 606 résultats en CNF concordent avec l’oracle sur 14 738 clés. Les 21 autres demandes produisent un refus. [Programme de contrôle](controles.py)

## Reproduction depuis la racine du projet

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0012/campagne.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0012/controles.py
```
