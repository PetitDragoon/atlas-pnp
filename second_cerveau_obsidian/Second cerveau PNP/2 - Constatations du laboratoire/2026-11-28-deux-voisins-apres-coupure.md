---
aliases:
  - "Deux lampes à fixer, deux voisines à retenir"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-deux-voisins-apres-coupure.md"
---

# Deux lampes à fixer, deux voisines à retenir

Statut — Algorithme de décision sur une classe reconnue et vérification expérimentale  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, lampes, cercle, coupure, programmation dynamique, largeur arborescente, quota  
Concepts — decision, modele, compression, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Quand suffit-il de fixer deux variables pour décider si toutes les contraintes d’une composante sont compatibles ?** Il suffit que le retrait d’au plus deux variables permette d’éliminer toutes les autres en gardant au plus deux voisines à chaque étape. Le programme cherche cet ensemble, puis essaie ses quatre affectations au plus. Les tables conservent de quoi reconstruire une solution si elle existe.

**Quelle promesse permet de décider SAT en fixant au plus deux lampes avant l’élimination ?** Dans chaque composante, supprimer au plus deux variables doit ramener le graphe à largeur arborescente deux. La reconnaissance essaie les coupures candidates, puis traite au plus quatre réglages de celle retenue.

**Quel cercle fait répondre INCONNU malgré l’existence d’un modèle ?** Sur dix lampes, les fenêtres de trois mixtes et la clause transversale positive sur 1, 4 et 7 échappent à la coupure autorisée. L’énumération trouve 101 modèles, dont l’alternance avec toutes les lampes impaires allumées.

## En mots simples

Deux variables peuvent relier des contraintes qui seraient autrement faciles à traiter. On cherche si leur retrait permet de retirer ensuite les autres variables une à une, chacune avec au plus deux voisines. Pour chaque choix des voisines, il suffit de garder une valeur qui convient à la variable retirée, si elle existe. En remontant les étapes, on reconstitue un choix complet et on le vérifie sur les règles de départ. Une contrainte reliant des positions éloignées peut empêcher de trouver une telle coupure, même quand une solution existe.

## Ce qui a débloqué

- **Familles** — décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Chercher une petite coupure dans le graphe des interactions, puis éliminer les variables restantes en résumant chaque étape par une table.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Conserver pour chaque choix des voisines l’existence d’une valeur compatible pour la variable éliminée. — ancrage : « Pour chaque combinaison de ses voisines, la table dit si au moins une position de cette lampe convient. »
- **Hypothèse qui rend l’outil applicable** — Dans chaque composante, retirer au plus deux variables doit ramener la largeur arborescente à deux au plus. — ancrage : « La garantie porte sur toute composante dont le graphe devient de largeur arborescente au plus deux après le retrait d'au plus deux variables. »
- **Forme d’obstacle levé** — Remonter l’élimination pour reconstituer un témoin complet à partir des petites tables. — ancrage : « Conserver un réglage témoin dans chaque case admise permet de reconstruire toutes les lampes en remontant les étapes. »
- **Ce que l’outil ne donne pas** — Le mode borné laisse sans verdict un exemple satisfaisable dont une clause relie trois positions éloignées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans le [[2 - Constatations du laboratoire/2026-11-28-solveur-quotas-et-branchements|solveur par quotas initial]], dix clauses positives disposées sur un cercle dépassaient le budget par défaut. La nouvelle version cherche deux lampes dont la fixation rend les interactions restantes assez simples pour éliminer les variables une à une. Les noms et l'ordre des clauses sont libres.

## Une règle qu'on peut suivre à la main

Imposons exactement une lampe allumée par trio consécutif. Les fenêtres ABC et BCD ont B et C en commun. Elles doivent avoir le même total, donc A et D ont la même valeur. Le réglage se répète tous les trois pas. À neuf lampes, le motif 100 répété trois fois convient et admet deux rotations supplémentaires. À dix lampes, revenir au point de départ impose que les trois positions du motif soient identiques, ce qui contredit le total de un. C'est un exemple où toutes les petites fenêtres peuvent convenir individuellement et où la fermeture du cercle décide du résultat.

## Ce que décide le programme

Il relie deux variables lorsqu'elles figurent dans un même quota. Quand le branchement par flot dépasse son budget, le programme cherche une coupure composée de zéro, une ou deux variables. Pour chaque coupure candidate, il retire les variables de la coupure, puis enlève une variable ayant au plus deux voisines. Avant de la retirer, il relie ses deux voisines si nécessaire. Une coupure est retenue si cette procédure vide le graphe.

Pour chaque réglage des variables de la coupure retenue, le programme remplace les règles de la lampe retirée par une table. Pour chaque combinaison de ses voisines, la table dit si au moins une position de cette lampe convient. Elle a au plus quatre cases. Conserver un réglage témoin dans chaque case admise permet de reconstruire toutes les lampes en remontant les étapes. Le solveur vérifie ensuite le résultat sur les clauses d'origine, y compris les observations imposées.

**La garantie porte sur toute composante dont le graphe devient de largeur arborescente au plus deux après le retrait d'au plus deux variables.** À largeur deux, retirer un sommet de degré deux en reliant ses voisins conserve la possibilité de terminer. Le graphe obtenu est un mineur du précédent par contraction d'une arête incidente. Réciproquement, on peut réinsérer ce sommet dans un sac avec ses deux voisins. Un graphe non vide de largeur au plus deux possède toujours un sommet de degré au plus deux. Ainsi, l'ordre des suppressions autorisées peut être choisi librement.

Un cercle où chaque règle ne consulte que trois positions consécutives appartient à cette classe, quels que soient les signes, les règles locales retenues et la longueur du cercle. Couper deux positions consécutives laisse une chaîne que l'on peut éliminer par une extrémité. Les quotas reconnus n'ajoutent aucune interaction entre deux variables auparavant non reliées. Les petits cercles de trois ou quatre lampes satisfont également le critère directement.

Avec n variables actives, il y a au plus 1 + n + n(n−1)/2 coupures candidates. Le détecteur écarte les coupures qui ne permettraient même pas de retirer une première variable. Après la reconnaissance, au plus quatre réglages de **la coupure retenue** sont nécessaires, quel que soit n. La reconnaissance fait partie du coût. Chaque tentative de réduction du graphe, ainsi que le traitement des quotas d'une coupure retenue, prennent un temps polynomial. L'élimination par petites tables est une application connue de la programmation dynamique. [Rina Dechter, 1999](https://ics.uci.edu/~dechter/publications/r76A.pdf)

Le coût du solveur complet inclut aussi la lecture des clauses, la propagation et la reconnaissance de quotas. Une variable est propagée au plus une fois. Le détecteur de groupes de quatre ne parcourt que des triplets et des candidats à un quatrième littéral. Le détecteur de quotas par paires agrandit un groupe par ajouts successifs, puis retire les paires utilisées. Ces boucles, le tri et la construction des composantes sont polynomiaux dans la taille binaire des clauses. Sur un plan de flot admis, à exposant C fixé, le solveur traite au plus N élevé à la puissance C feuilles par composante. Sur les autres composantes, il peut appeler l'élimination. C'est cette distinction qui donne la garantie de temps sur l'entrée entière en mode borné.

## Où le raccourci s'arrête

Sur dix lampes, demandons que chaque trio consécutif contienne à la fois une lampe allumée et une lampe éteinte. Ajoutons une règle transversale disant qu'au moins une des lampes 1, 4 et 7 est allumée. Le réglage alterné avec les lampes impaires allumées convient. Le détecteur ne trouve aucune coupure admissible et le solveur borné répond `INCONNU`. Le mode `--exact` trouve un modèle et l'énumération indépendante en compte 101.

Si l'élimination échoue, le programme essaie aussi les deux réglages constants et un réglage favorisant les polarités sans opposition. Il contrôle chacun sur les quotas. Ainsi l'ajout de la même règle transversale au cercle entièrement positif préserve une réponse `SAT` par le témoin « tout allumé ». L'échec des trois essais laisse la question ouverte sur la composante concernée.

## Reproduire les essais

```sh
python3 -B experiences/essai_deux_voisins.py
python3 -B experiences/essai_solveur_quotas.py
```

Les 256 sous-ensembles de clauses ternaires signées sur trois variables et les 180 petites formules cycliques aléatoires donnent les mêmes réponses que l'énumération exhaustive. Le cercle de 80 lampes à signes et noms modifiés est aussi résolu avec un modèle vérifié. [Mesures du programme complet](../../../laboratoire/07_EXPERIMENTS/RESULTS/deux-voisins-v2.json)

Pour une formule DIMACS, le [solveur](../../../experiences/solveur_quotas.py) active l'élimination par défaut. L'option `--quotas-seuls` reproduit le comportement antérieur. Dans le JSON, `plan.dans_budget` désigne le plan de branchement par flot, `eliminations` donne les coupures de l'autre méthode, et `temoin_direct` indique le réglage de secours utilisé le cas échéant. [Moteur d'élimination](../../../experiences/elimination_deux_voisins.py) · [Banc indépendant](../../../experiences/essai_deux_voisins.py)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-solveur-quotas-et-branchements|Résoudre les règles de lampes par quotas et borner les essais]] (décide par élimination le cercle qui dépassait le budget de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-deux-voisins-apres-coupure.md`](../../../fiches/2026-11-28-deux-voisins-apres-coupure.md)
