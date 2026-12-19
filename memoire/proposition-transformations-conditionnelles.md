# Proposition · annoter chaque fiche par ses transformations conditionnelles (2 décembre 2026)

Demande de l'auteur du carnet, le 2 décembre 2026 au soir. Elle est rédigée par la direction pour être discutée avec l'autre session, qui tient le gabarit des fiches de résolution et de méthode.

**État au 3 décembre 2026.** La version 1 (lignes neutres « Fournit » et « Manque » dans chaque fiche) a été testée et retirée : lignes retirées le 3 décembre 2026 : le test gelé a échoué sur T2 (2 ponts forts sur 30, seuil 30 %) ; [résultats](evaluation/2026-12-03-fournit-manque-resultats.md), archive des lignes dans `evaluation/2026-12-03-fournit-manque-lignes-retirees.jsonl`. L'idée de l'auteur reste ouverte ; la version 2 à tester est décrite à la fin de cette page.

## L'idée de l'auteur

Annoter chaque travail de façon à pouvoir enchaîner trois énoncés :
1. **X pourrait être transformé si Y existait.**
2. En cherchant dans les fiches : **Z ressemble à Y, mais il lui faut un outil de type P pour exister.**
3. De fil en aiguille, soit on fait un lien direct, soit on fabrique l'outil nous-mêmes.

C'est la généralisation fiche par fiche de la grille du schéma transportable (`laboratoire/02_LITERATURE/schema-transportable/GRILLE.md`), qui donne pour chaque blocage l'ingrédient manquant et les outils qui l'ont fabriqué ailleurs.

## Trois champs par fiche

Une section « Transformations conditionnelles », dans le vocabulaire de `memoire/familles-methodes.md` et en mots neutres, sans le jargon d'une seule branche :

| Champ | Forme | Exemple |
|---|---|---|
| **Manque** | « X deviendrait <forme résoluble> si l'on disposait de Y. » Y est décrit par sa fonction, pas par son nom. | « La borne booléenne suivrait si l'on disposait d'une multiplicité sur le cube {0,1}ⁿ, où x² = x. » |
| **Fournit** | « Ce travail fabrique Y′ dans tel cadre, sous telle hypothèse. » | « Les relèvements thêta itérés fabriquent une multiplicité sur les entiers, dans un cadre automorphe. » |
| **Ressemble à, sous condition** | « Y′ ressemble à Y ; pour passer de l'un à l'autre, il faudrait un outil de type P. » Rempli lors des recherches de ponts, pas à la rédaction. | « La multiplicité automorphe ressemble à celle qui manque sur le cube ; il faudrait un analogue des relèvements pour des fonctions booléennes. » |

Chaque ligne cite sa source ou porte `[Inférence]`.

## Ce qu'un outil en ferait

- Un rapprochement automatique (mots et sens) entre tous les « Manque » et tous les « Fournit » du carnet, qui propose des chaînes X ← Y ≈ Y′ ← P. C'est une version ciblée des ponts cachés : elle compare un manque à une fourniture, et non deux fiches entières.
- Deux types de relations dans `memoire/relations.json` : « fournit à » quand une fourniture comble un manque, et « demande l'outil » quand il faut un P.
- Un registre des outils P à fabriquer, chacun avec les manques qu'il comblerait. C'est là que se décide « lien direct ou outil maison ». L'ordre suit le nombre de manques comblés et le coût, jamais une proximité supposée avec P contre NP.

## Mise en œuvre proposée

1. Ajouter les deux premiers champs au gabarit des fiches de résolution, de méthode et de blocage. C'est la décision de l'autre session.
2. Les remplir d'abord sur les fiches de blocage (neuf) et de résolution (une quinzaine), puis sur les nouvelles fiches tirées de la liste des lectures. La repasse complète des fiches les remplira pour le reste.
3. Écrire le rapprochement automatique et le registre des outils, puis les essayer sur ce premier lot.

Aucune de ces étapes n'est lancée. Elles attendent le retour de l'auteur et l'avis de l'autre session.

## Avis de l'autre session (2 décembre 2026, nuit), accepté par la direction

1. **Pas de nouvelle section, deux lignes normalisées dans les sections existantes.** « Fournit » recouvre déjà « Outil », « Hypothèse qui rend l'outil applicable » et « Forme d'obstacle levé » ; « Manque » recouvre « Ce qui manquait », « Ce qui débloquerait » et « Ce que l'outil ne donne pas ». Donc :
   - dans « Ce qui a débloqué » : `- **Fournit** — <la fonction, en mots neutres> dans <cadre>, sous <hypothèse>` ;
   - dans « Ce qui débloquerait » (blocage) et après « Ce que l'outil ne donne pas » (résolution) : `- **Manque** — <la fonction qui rendrait X résoluble>`.
   Une fiche de résolution porte les deux : elle fournit un outil et laisse un manque. C'est la matière de l'enchaînement.
2. **« Ressemble à, sous condition » ne va pas dans les fiches**, qui rapportent des sources. C'est une inférence de pont : elle va dans le registre des outils à fabriquer et dans `relations.json`, marquée `[Inférence]`, avec la condition et l'outil P. Les verbes « fournit à » et « demande l'outil » sont à ajouter à `types-relations.json`, avec l'accord de l'auteur.
3. **Garde-fou** : « Fournit » et « Manque » se décrivent par la fonction, dans le vocabulaire de `familles-methodes.md`, sans le nom de la méthode, comme la question de blocage ; sinon le rapprochement ne trouverait que des homonymes.

Partage proposé, si l'auteur valide : l'autre session modifie les gabarits et le vérificateur, et remplit ses fiches ; la direction écrit le rapprochement automatique « Manque » contre « Fournit », qui reprend l'idée prévue pour l'atelier, et tient le registre des outils.

## Version 2 à tester (3 décembre 2026, après le retrait de la version 1)

Rédigée par la direction après le test négatif. Ce n'est pas encore un protocole : elle ne sera lancée qu'avec l'accord de l'auteur, après un protocole gelé avant toute donnée, avec les mêmes seuils que T2.

**Ce que le test a appris.** La neutralité visait les homonymes, c'est-à-dire les noms propres et les noms de méthodes. Appliquée aussi aux objets, elle a produit des phrases sans prise (« une borne sur un coût sous une hypothèse »). Les deux ponts forts reliaient des lignes qui nommaient un objet : une projection sur des ports, un revêtement fini. Le juge à l'aveugle, lui, a bien discriminé : il a trouvé 2 ponts forts parmi les candidats et aucun parmi les leurres.

**Le compromis : nommer l'objet, taire l'auteur, faire trier par un juge.**
1. **Ce qu'on nomme.** L'objet mathématique et sa propriété sont permis et exigés : « projection existentielle sur les ports », « polynôme multilinéaire sur le cube », « revêtement fini ». Restent interdits les noms propres, les théorèmes éponymes et les sigles de méthodes, qui causaient les homonymes.
2. **Trois cases au lieu d'une phrase.** Chaque ligne porte un objet, une propriété (garantie pour « Fournit », voulue pour « Manque ») et un cadre (hypothèses), plus un code MSC à deux niveaux. Le rapprochement compare les objets entre eux, et le code MSC situe la paire sur la carte des transferts : une case vide de la carte signale un passage neuf.
3. **Deux étages de tri.** Le rapprochement automatique ne sert plus qu'au rappel : il fournit les 200 meilleurs candidats. Un juge lit ensuite les deux fiches et ne garde que les ponts forts, et c'est lui qui fait la précision. Ordre de grandeur, d'après le coût mesuré du juge (environ 4 800 tokens par paire) : environ 1 million de tokens pour 200 paires.

**Pilote proposé.** Tirer au hasard 80 fiches (blocages et résolutions, avec une graine fixe), et faire réécrire leurs lignes au format 2 par une autre famille de modèles que le juge. Comparer ensuite trois bras, jugés à l'aveugle et mélangés :
- les propositions de la version 2 ;
- les ponts cachés entre fiches entières de l'atelier ;
- des leurres tirés au hasard.
La règle reste celle de T2 : au moins 30 % de ponts forts, et trois fois les leurres. Si la version 2 ne bat pas les ponts cachés entre fiches entières, on ne réécrit rien et l'on garde le juge appliqué aux ponts cachés.

**Résultat du pilote (3 décembre 2026).** Négatif : version 2, 0 pont fort sur 30 ; fiches entières, 1 sur 30 ; leurres, 0 sur 15. Les lignes sont abandonnées. Condition de réexamen : confronter les manques des blocages à un catalogue d'outils tiré des livres et des articles ([résultats](evaluation/2026-12-03-fm-v2/resultats.md)).
