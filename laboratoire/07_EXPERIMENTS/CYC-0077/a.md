# CYC-0077 · Exploration indépendante A

## Objectif

Relier à P les états de la fibre sous plafond douze. J’obtiens une couverture exhaustive dans la tranche où toutes les arêtes de type 0 pointent de A vers B et où au plus un des six feuillets décrits ci-dessous est immobilisé par les mouvements internes. Cette tranche totalise **495 133 075 383 096 173 507 722 467 606 528 états étiquetés**. Les détours utilisent des arêtes de type 0 libres. La question portant sur toute la fibre demeure ouverte.

## Résultats connus

Dans le graphe caché, un désaccord se décompose en cycles dirigés par égalité des degrés entrants, comme dans la proposition 4.10 de Gioan. Ces cycles peuvent dépasser douze. Le résultat de mobilité de CYC-0075 garantit un premier mouvement dans chaque état. Une composante commune demande des chemins avec des points d’arrivée contrôlés.

## Approche

Supprimer provisoirement **toutes** les arêtes de type 0. Les types 1, 2 et 3 forment six graphes cubiques isomorphes (les feuillets), chacun de 36 sites A, 36 sites B et 108 arêtes. En effet l’indice de feuillet d’un site A est \(x+y+(k\bmod2)\) modulo six, et celui d’un site B est \(x+y+1-(k\bmod2)\). Les incidences 1, 2 et 3 conservent l’indice. La recherche depuis le site 0 atteint 72 sites et les translations en y donnent une partition. Si tous les bits de type 0 valent 1, les bits 1 restants constituent un couplage parfait indépendamment dans chaque feuillet. P utilise le couplage des arêtes de type 1.

Dans un feuillet, un mouvement interne retourne un cycle simple dirigé de longueur au plus douze entièrement constitué des types 1, 2 et 3. Un feuillet **immobilisé** désigne un couplage qui n’admet aucun tel mouvement. C’est une propriété locale vérifiable sur ses 342 cycles, indépendante de la connexité globale demandée.

## Dérivation

1. À chaque A le générateur choisit une arête, sans répéter de sommet B. Les ensembles A et B de même taille assurent le couplage parfait à chaque feuille de l’énumération. L’ordre du prochain A dépend uniquement du choix partiel. Chaque couplage est donc produit une seule fois. Le parcours des cycles depuis leur plus petit sommet sans répétition, avec une seule orientation de lecture, donne 36 hexagones, 108 décagones et 198 dodécagones. Un cycle est dirigé pour les deux motifs alternés. Les parcours en largeur classent 281 268 couplages en 21 composantes internes. Douze sont des singletons. Les 281 256 autres couplages appartiennent à neuf classes, dont celle de P (219 372 éléments). Dans chacune des neuf classes l’intersection des couplages est vide. On peut ainsi préparer l’absence de n’importe quelle **arête individuelle**. La classe de P contient aussi le couplage de toutes les arêtes de type 3.

2. En couche 1 ou 2, les types 0 et \(t\), avec \(t\in\{1,2\}\), forment des lignes cycliques de longueur douze. Chacune utilise une arête de type \(t\) dans chacun des six feuillets et évite l’arête observée. Si ces six arêtes sont absentes des couplages, le tour est dirigé car les types 0 sont tous à 1. Son retournement ajoute une arête \(e\) dans chaque feuillet, et met à zéro les six types 0 du tour. On peut également effectuer deux tours, l’un dans la couche 1 et l’autre dans la couche 2. Ils sont disjoints. Écrivons \(H\) pour la ou les deux arêtes ajoutées dans le feuillet actif.

3. Le programme cherche tous les trajets internes possibles depuis chaque couplage augmenté \(M\cup H\), avec \(M\cap H=\varnothing\). À chaque pas, il teste l’alternance effective sous les bits courants. Une arrivée qui contient à nouveau \(H\) permet de défaire les tours dans l’ordre inverse. En effet, dans les autres feuillets, toutes les arêtes ajoutées par les tours sont restées présentes. Dans le feuillet actif, enlever \(H\) restaure les quotas d’un couplage parfait. Les suites de mouvements de préparation effectuées dans les cinq auxiliaires peuvent aussi être défaites. Ce procédé relie donc deux classes du feuillet actif en restaurant **bit pour bit** le reste de l’état initial. Les suites de préparation du feuillet actif à l’intérieur de chaque classe permettent de concaténer les transitions depuis tout représentant.

4. Pour un tour par étape, 24 choix d’arête active sont testés, sur les types 1 et 2 des couches 1 et 2. Quand les cinq auxiliaires sont dans des classes non singletons, tous les choix sont disponibles d’après le point 1. L’union des relations de passage relie 15 classes à celle de P, dont les neuf non singletons. Lorsqu’un des cinq auxiliaires est immobilisé, sa position relative parmi cinq et son couplage parmi douze fixent quelles lignes demeurent disponibles. En effet chaque ligne rencontre cet auxiliaire sur une arête déterminée. Le programme écarte chaque ligne dont cette arête est occupée, avant le calcul de connexité. Dans chacun des **60 cas**, les neuf classes non singletons rejoignent encore celle de P. Les autres auxiliaires peuvent préparer indépendamment l’absence de leur unique arête.

5. Dans un état qui possède au plus un feuillet immobilisé, régler les cinq ou six feuillets non immobilisés dans la classe de P, l’un après l’autre, par le point 4. S’il reste un singleton, chacun des cinq auxiliaires appartient maintenant à la classe de P. On peut les préparer simultanément dans le couplage de type 3. Leurs arêtes de types 1 et 2 sont alors toutes disponibles pour un double tour. Dans le feuillet actif, l’union des relations de double tour atteint **les 21 classes**, après les 15 premières paires testées (ordre des étiquettes croissantes, d’abord l’arête en couche 1). Régler enfin chaque représentant de la classe de P sur le couplage de type 1 par mouvements internes. La somme \(281256^6+6\cdot12\cdot281256^5\) compte exactement les états de départ couverts par cet énoncé.

## Hypothèses

Période six, réseau étiqueté du générateur, bit 0 de A vers B. Le secteur couvert exige tous les types 0 à 1 **aux extrémités** du chemin. La seule lecture à maintenir pendant les détours est le bit d’étiquette 0. Les deux couches choisies évitent cette lecture par construction. Seuls les tours choisis et les cycles simples des feuillets sont nécessaires à cette couverture.

## Points de rupture

Il reste **13 517 165 808 962 106 837 405 696** états à au moins deux feuillets immobilisés dans la seule tranche « tout type 0 à 1 », ainsi que tous les états à type 0 non uniforme hors couvertures antérieures ou indépendantes. La préparation simultanée d’une paire d’arêtes dans une classe non singleton ne suit pas de l’absence de toute arête forcée. Le double tour final est pour cette raison utilisé avec cinq auxiliaires dans la classe de P, où le couplage vertical rend toutes les paires compatibles. La fragmentation du sous-graphe interne en 21 classes ne sépare aucune paire dans la fibre complète.

## Références

[Gioan, proposition 4.10 et hypothèses du cycle](../../01_PROBLEM/cycle-0077/litterature.md) · [Générateur de la glace](../../../experiences/reseau_glace.py) · [CYC-0075](../../05_PROOFS/DRAFTS/CYC-0075.md). Le calcul des passages par produits de classes s’apparente à celui des secteurs verticaux en période quatre, avec un autre découpage du réseau et de nouveaux tests de disponibilité. [CYC-0056](../../05_PROOFS/DRAFTS/CYC-0056.md)

## Prochaine expérience

À partir de deux feuillets immobilisés, distinguer les positions relatives des deux couplages et déterminer les tours préparables simultanément dans les autres. Pour sortir de la tranche à type 0 uniforme, représenter les états par les six mots de feuillets et les marges de chaque sommet induites par les types 0 retournés. La question à résoudre est alors le raccordement de ces marges à un profil déjà couvert.

## Confiance argumentée

La couverture est un lemme local avec vérificateur exécutable, dont les tables sont reconstruites depuis les incidences étiquetées avec Python standard et C++17. Une relecture indépendante doit contrôler le relèvement du double tour et le test des 60 disponibilités. Commande depuis la racine : `python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/a_feuillets.py`. [Construction des feuillets et des tours](a_feuillets.py) · [Énumération et contrôle des passages](a_feuillets.cpp)
