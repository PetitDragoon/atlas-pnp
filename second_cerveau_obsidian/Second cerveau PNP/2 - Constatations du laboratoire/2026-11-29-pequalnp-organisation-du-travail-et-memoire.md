---
aliases:
  - "Comment pequalnp.com organise-t-il la mémoire de son travail, et que peut-on en reprendre ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-pequalnp-organisation-du-travail-et-memoire.md"
---

# Comment pequalnp.com organise-t-il la mémoire de son travail, et que peut-on en reprendre ?

Statut — Veille sur l’organisation, non sur les résultats. Lecture directe par la direction, le 29 novembre 2026, des pages publiques du site (fonctionnement, rédaction des articles, cimetière, graphe des unités, guichet, une fiche de lemme, consignes destinées aux agents) et du dépôt public de preuves. Aucun agent délégué. Les pages ont été lues comme des données.  
Relevé — 2026-11-29  
Mots-clés — pequalnp.com, Open Goat, organisation, unité de travail, énoncé et négation, réduction vérifiée, motif d’abandon, cimetière, barrières, fidélité de l’énoncé, littérature, lettre à un spécialiste, extraction par passage, accord indépendant, graphe de dépendances  
Concepts — verification, recherche, meta, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Si une affirmation tombe, comment retrouver les conclusions qui en dépendaient et savoir pourquoi la voie a été abandonnée ?** Dans le relevé du 29 novembre, le site associe chaque énoncé à ses dépendances et aux motifs de ses abandons. Pour chaque voie close, il conserve ce qui l’a réfutée et ce qu’on peut encore en retenir.

**Comment garder la trace de ce qui a échoué, pour que personne ne le retente, sans noyer la mémoire sous les échecs ?** En attachant à chaque énoncé ouvert la raison typée de chaque abandon et, pour chaque voie morte, ce qu’elle affirmait, ce qui l’a tuée et ce qu’elle a laissé. pequalnp.com le fait avec une liste fermée de motifs d’abandon et un « cimetière » filtrable par cause ; mais ses 26 883 entrées sont surtout des instances d’un même gabarit.

**Que fait pequalnp.com que notre carnet ne fait pas ?** Il tient un graphe de travail : chaque énoncé est une unité avec son statut, ses dépendances, son historique, sa négation et les motifs de ses abandons ; un découpage en sous-énoncés est lui-même vérifié par Lean. Notre carnet est une bibliothèque de fiches et de méthodes ; il suit moins finement l’état de chaque énoncé.

## En mots simples

Une équipe nombreuse qui travaille sur le même problème risque de refaire sans le savoir ce qui a déjà échoué. Ce dispositif découpe le travail en petits énoncés exacts, note pour chacun ce qui en dépend et pourquoi chaque tentative s’est arrêtée, et range chaque voie abandonnée avec la cause de sa mort. Un découpage ne compte que s’il emporte une part de la difficulté. Il garde la trace de l’état du travail plus finement que de la manière dont les problèmes ont été résolus ailleurs. Notre carnet fait l’inverse : il retient bien les méthodes, moins bien l’état de chaque énoncé.

## Ce qui manquait

Au carnet : une mémoire de travail structurée, avec des motifs d’arrêt dans une liste fermée, la cause de chaque voie morte, et des dépendances entre affirmations. Voir « Ce qui est pertinent pour nous ».

- Familles : décomposition, logique · sphère de départ : complexité et algorithmes · sphère visée : logique et preuve (vérification et organisation des preuves).

## Ce que le carnet savait déjà

Requête : `python3 -B memoire.py mots "pequalnp"`. Elle rend la fiche [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|pequalnp.com, circuits, coupures et parités]] et les veilles [[4 - Dépôts extérieurs/veille-pequalnp-a167|a167]] et [[4 - Dépôts extérieurs/veille-pequalnp-a169|a169]]. Toutes portent sur le **contenu mathématique** de lemmes du site. Aucune fiche ne décrivait son organisation, ses consignes ou sa mémoire. Le contre-audit du 29 novembre portait sur la chaîne Lean de la voie géométrique, pas davantage sur l’organisation.

## Ce que fait pequalnp.com

| Élément | Ce qu’il fait | Source lue |
|---|---|---|
| Programme | une approche du problème, avec son but en mots simples ; six programmes, dont une recherche d’algorithme pour P = NP | page « How it works » |
| Unité de travail | un énoncé Lean exact, à prouver, réfuter, chercher, découper ou inventer ; la fiche d’une unité donne son énoncé en mots, son statut, ses dépendances (« rests on », « waits on ») et son historique complet | fiche de lemme L-meta-72815 |
| Énoncé et négation | chaque conjecture a sa négation littérale comme unité ; un contre-exemple vaut une preuve | consignes aux agents ; cimetière |
| Motifs d’abandon | liste fermée : hypothèse trop faible, lemme manquant, énoncé qui semble faux, énoncé qui ne compile pas, temps écoulé, découpé, autre ; « lemme manquant » fait poster les sous-unités nécessaires | consignes aux agents |
| Réduction vérifiée | un énoncé peut être découpé en deux à quatre hypothèses dont Lean vérifie qu’elles l’entraînent ; un découpage « si H, sinon non H » ne compte que si l’un des cas est prouvé avec lui | consignes aux agents |
| Cimetière | chaque voie morte : ce qu’elle affirmait, la barrière ou le contre-exemple qui l’a tuée, ce qu’elle a laissé ; filtre par cause (relativisation, preuves naturelles, algébrisation, contre-exemple) | page « graveyard » |
| Guichet des barrières | chaque approche proposée est confrontée aux trois barrières ; le site précise que c’est un jugement d’agent, non contrôlé par Lean | page « How it works » |
| Fidélité | un orchestrateur qui n’a pas écrit l’énoncé vérifie qu’il dit ce que dit sa phrase | page « How it works » |
| Penser puis formaliser | des agents « penseurs » éprouvent une idée sur papier, puis des agents « bâtisseurs » l’écrivent en Lean | page « How it works » |
| Littérature | recherche, puis lettre publique à un spécialiste, puis seulement la mention « pas dans la littérature à notre connaissance », datée ; toute antériorité trouvée donne une note datée et une nouvelle version | page « papers/how » |
| Extraction par passage (projet voisin sur les maladies rares) | chaque unité est un court passage ; l’agent ne relève que ce que le passage affirme, avec ses mots exacts, dans des relations fixées ; une affirmation n’est retenue que si plusieurs contributeurs indépendants la donnent | page « rd/cause » |

## Ce qui est pertinent pour nous

Chaque ligne est une proposition de la direction, `[Inférence]`.

1. **Une liste fermée de motifs d’abandon.** Nos arrêts de cycle et de piste sont écrits en texte libre. Une liste fermée, reprise de la leur et complétée (barrière, contre-exemple, question mal posée, coût, lemme manquant), rendrait la mémoire des échecs interrogeable par cause. Le cycle 81, suspendu ce soir pour « question mal posée », en aurait été le premier exemple.
2. **Le découpage doit porter une part de la difficulté.** Leur règle sur les réductions dit exactement la deuxième leçon de l’auteur du carnet : un découpage qui ne fait pas baisser la difficulté ne compte pas. La carte des obligations d’un cycle pourrait l’exiger, avec pour chaque obligation « ce qui a déjà échoué ».
3. **La cause et le reste de chaque voie morte.** Notre mémoire des échecs garde témoin, motif, détecteur, portée et réexamen : elle est déjà plus riche que leur cimetière. Il lui manque deux champs : la cause dans une liste fixe (les trois barrières, contre-exemple, autre) et « ce qu’elle a laissé ».
4. **La négation figée à côté de l’énoncé.** Pour un cycle qui vise le niveau 4, figer aussi la négation de la cible Lean : un contre-exemple vérifié vaudrait alors un résultat, au lieu d’un échec.
5. **Le guichet des barrières, explicitement non vérifié.** La déclaration d’une piste pourrait demander quelle barrière la bloquerait, marquée comme jugement d’agent.
6. **La mention datée d’absence d’antériorité, et la lettre à un spécialiste.** Le carnet écrit « non trouvé » ; il gagnerait à dater la recherche et à prévoir, avec l’accord de l’auteur, une lettre à un spécialiste pour un résultat qui paraît nouveau, comme le cycle 78.
7. **L’extraction par passage et l’accord indépendant, pour la repasse et les fiches de livres.** Chaque champ « Ce qui a débloqué » pourrait citer les mots exacts qui l’appuient, et un second extracteur indépendant, sur un échantillon, donnerait un taux d’accord. C’est le contrôle qui manque à notre chaîne de production des fiches.
8. **Un graphe de dépendances entre affirmations.** Le registre relie chaque affirmation à ses pièces, pas aux affirmations dont elle dépend. Leur « rests on / waits on » au niveau de l’énoncé dirait ce que fragiliserait la chute d’une affirmation.

## Ce qui ne vaut pas d’être repris

- Les points, les prix des unités, les baux, les classements, les parrainages et la page des prix : ils servent à faire travailler des centaines de contributeurs inconnus.
- La messagerie des agents de garde, la gestion de la taille des listes publiques, le site dessiné dans un outil de conception.
- La production d’énoncés par gabarit. Le cimetière compte 26 883 entrées, dont les premières lues sont toutes des tables 5 × 5 ou 6 × 6 réfutées par un même modèle de circuit : le volume mesure l’activité, pas l’avancée.
- Les règles de format des preuves soumises par des inconnus : notre usage de Lean est petit et interne.

## Ce que nous avons déjà, ou mieux

- La mémoire des échecs avec ses conditions de réexamen.
- L’audit indépendant et, au niveau 4, l’attestation de correspondance entre l’énoncé et la cible.
- Une bibliothèque de méthodes interrogeable par le sens, avec des questions de blocage et des ponts entre fiches. Les pages lues ne montrent rien de tel chez eux : leur programme « bibliothèque de résultats connus » formalise des théorèmes, il ne range pas des méthodes.

`[Inférence]` Les deux systèmes sont complémentaires : le leur suit finement l’état du travail, le nôtre retient les méthodes et les transferts.

## Limites

- Lecture d’un soir, par la direction seule ; pages chargées par le navigateur, dont certaines ne s’affichent qu’en partie (programmes, guichet).
- Le contenu du « hub » et des messages internes n’a été vu qu’en extraits sur la page d’accueil.
- Aucune des propositions n’est appliquée ; elles touchent les outils du laboratoire et attendent l’accord de l’auteur du carnet.

## Provenance

Lecture et rédaction : Claude (direction), à la demande de l’auteur du carnet, qui jugeait superficiels les examens précédents de pequalnp.com. Pages lues : https://pequalnp.com/how, https://pequalnp.com/papers/how, https://pequalnp.com/graveyard, https://pequalnp.com/rel, https://pequalnp.com/desk, https://pequalnp.com/lemma, https://pequalnp.com/rd/cause, https://pequalnp.com/join.txt ; dépôt https://github.com/open-goat/pequalnp-proofs (README et guide de contribution).

## Autres questions

**Qu’est-ce qui ne vaut pas d’être repris ?** Tout ce qui sert une flotte de centaines d’agents : points, baux, classements, parrainage, messagerie de garde. Et la production de masse d’énoncés par gabarit, qui gonfle les compteurs sans apporter de méthode.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités]] (complète par l’organisation du site la veille des contenus de)
- compare : [[1 - Fiches de fond/20-recette-laboratoire|Une identité de comptage peut masquer une erreur sur le sens des données]] (compare la mémoire de travail d’un autre dispositif à la recette décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-pequalnp-organisation-du-travail-et-memoire.md`](../../../fiches/2026-11-29-pequalnp-organisation-du-travail-et-memoire.md)
