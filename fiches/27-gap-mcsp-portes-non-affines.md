# Un circuit qui distingue les tables faciles peut-il utiliser peu de portes non affines ?

Statut — Fiche d’ouverture de CYC-0005, énoncé gelé et références du lemme candidat  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, complexité multiplicative, certificat de parité, circuit général, porte non affine, table de vérité  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Combien de portes non affines faut-il pour distinguer les tables qui ont un petit circuit de celles qui exigent un grand circuit ?** Pour une table de N bits, la minoration visée à l’ouverture était N−o(N) aux seuils étudiés. L’idée était de fixer, autour d’une table que le circuit doit accepter, des équations qui forcent sa réponse. Le nombre de tables ainsi acceptées devait contraindre celui des portes non affines du circuit.

**Que compte la quantité q(D) dans la minoration candidate pour Gap-MCSP ?** D lit la table entière et sépare les deux classes promises. q(D) compte ses portes binaires extérieures non affines sur F₂. La taille du circuit intérieur sert à classer chaque table.

**Quel test de petite taille vérifie la convention de promesse avec une porte intérieure ?** À n = 3, a = 0 et b = 1, il y a 5 tables OUI, 33 hors promesse et 218 NON. Les trois projections et les deux constantes utilisent zéro porte.

## En mots simples

Un circuit produit les valeurs d’une table et un autre lit la table entière pour la classer. On cherche combien de portes du second échappent au calcul affine. Partant d’une table à accepter, on voudrait garder la même réponse sur tout un ensemble dont on sait compter les éléments. Si cet ensemble était trop grand, il contiendrait une table que le circuit doit rejeter.

## Ce qui manquait

À l’ouverture, la minoration restait candidate. Il fallait appliquer l’argument à un point que tout séparateur accepte, même si deux séparateurs répondent différemment hors de la promesse. La fiche renvoie ensuite à la preuve obtenue.

- Familles : algébrisation, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : algèbre

## Résultat

Le résultat issu de cette exploration est consigné dans la [fiche de preuve](30-certificats-affines-gap-mcsp.md) et les [contre-exemples aux renforcements](31-partage-certificats-gap-mcsp.md).

Le circuit intérieur calcule la fonction décrite par une table t de N = 2ⁿ bits. Le circuit extérieur D lit t et distingue les tables de taille intérieure au plus a des tables de taille strictement supérieure à b. Toutes les portes binaires sont disponibles avec partage libre. Le cycle cherche à minorer q(D), le nombre de portes extérieures non affines sur F₂. [Énoncé, quantificateurs et critères de réfutation](../laboratoire/01_PROBLEM/cycle-0005/spec.md)

Un certificat de parité fixe la réponse sur toutes les entrées satisfaisant un système d’équations affines. Pour une fonction totale f et un point prescrit, la littérature relie la codimension d’un tel certificat à la profondeur d’un arbre de décision par parités, puis au nombre de portes ET augmenté de un dans une réalisation avec XOR et NON. Les résultats portent sur des circuits à sorties réutilisables. [Chistopolskaya et Podolskii, lemmes 3 et 5](https://eccc.weizmann.ac.il/report/2018/174/revision/1/download/) · [Boyar, Find et Peralta, §6](https://pmc.ncbi.nlm.nih.gov/articles/PMC4957665/)

Pour appliquer ce résultat, on demande un certificat passant par une table OUI pour toute complétion correcte de la promesse. Un candidat à la minoration est q(D) ≥ N−1−⌊log₂ M(n,b)⌋, où M(n,b) est le nombre de tables de taille intérieure au plus b. Aux seuils de magnification, le gain visé ici est une minoration N−o(N). La prémisse du théorème 1.4 exige un exposant 1+ε commun à tous les β suffisamment petits. Toute tentative d’additionner les coûts de plusieurs certificats devra contrôler quelles portes du DAG ils utilisent en commun. [Carte des obligations](../laboratoire/01_PROBLEM/cycle-0005/carte.md) · [Théorème de magnification](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

**Contrôle de convention.** Pour n = 3, a = 0 et b = 1, une énumération de la direction donne 5 tables OUI, 33 tables hors promesse et 218 tables NON. Les sorties de taille zéro sont les trois projections et les deux constantes. En ajoutant une porte, les fonctions de taille au plus un sont les deux constantes, six littéraux et dix fonctions dépendant effectivement de chacun des deux arguments pour chacune des trois paires, soit 38 tables. Le lemme prédit au moins deux portes extérieures non affines sur cet exemple. Le calcul vérifie les trois ensembles d’entrées. [Conventions du cycle](../laboratoire/01_PROBLEM/cycle-0005/spec.md)
