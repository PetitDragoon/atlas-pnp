# Exploration C · Préparer un passage dans l’extérieur eulérien

## Objectif

Rechercher un lemme de transfert pour le décagone CYC-0056 et déterminer exactement où intervient le plafond huit. Contexte indépendant du 29 novembre 2026, famille Codex, énoncé figé et références de modèle qu’il désigne.

## Résultats connus

Le témoin CYC-0056 a pour support cyclique
\(D=(80,147,145,156,157,152,153,148,151,81)\).
Les deux faces de longueurs six et huit ont en commun le passage de deux liaisons \(72\! -\! 73\! -\! 74\), d’étiquettes 144 et 149. Quand ce passage est dirigé dans un sens ou dans l’autre, une des deux faces est immédiatement dirigée. Son retournement rend la seconde dirigée. Leur effet composé est exactement l’inversion de D. Une corde d’une liaison donne le même argument pour tout extérieur et aucune préparation n’est alors requise.

## Approche

Retirer toutes les liaisons de D du réseau orienté, en conservant d’abord la liaison observée 0. Le graphe restant est équilibré en tout sommet, puisque D retirait une entrée et une sortie à chacun de ses sommets. Ses arcs se partitionnent en circuits dirigés simples par extraction successive.

Si les deux liaisons du passage entrent en son milieu, elles appartiennent à des circuits distincts de cette partition. Il en va de même si elles en sortent toutes deux. Au plus un des deux circuits contient la liaison 0. Retourner l’autre circuit, entièrement extérieur et caché, dirige le passage. L’opération se renverse après les deux faces, car les deux faces prises ensemble ont alors modifié seulement D. Ce lemme vaut pour un cycle dirigé de longueur quelconque et un passage simple de deux liaisons extérieur et caché, sous les mêmes hypothèses d’équilibre et avec au plus une liaison protégée. Les deux faces doivent encore être assez courtes et le circuit de préparation assez court pour le plafond visé.

## Dérivation

Pour D et ce passage, **14 est la borne uniforme optimale sur la longueur du circuit simple de préparation lorsqu’on exige un seul retournement entièrement extérieur**. Ce résultat concerne la méthode qui prépare le passage, et admet des séquences de préparation de plusieurs retournements courts.

Pour vérifier la borne supérieure, supposer les deux flèches entrantes au milieu 73 par complémentation si nécessaire. Un chemin dirigé simple de 73 vers 72 ou 74 dans l’extérieur caché, suivi de la liaison qui ramène au milieu, fournit exactement le circuit voulu. Dans l’extérieur contenant encore la liaison 0, demander un bit 1 sur la moitié des incidences de chaque site équivaut à l’équilibre. La formule de vérification laisse libre la liaison 0 dans cette contrainte et la retire du graphe de propagation. Cela permet la complémentation sans changer le domaine de la borne. Les variables \(R_{t,v}\) marquent des ensembles qui contiennent le site 73 au temps 0, croissent, et contiennent au temps \(t+1\) tous les voisins sortants de leur ensemble au temps \(t\). Imposer \(\neg R_{13,72}\land\neg R_{13,74}\) est possible exactement si les deux distances dépassent 13. Un sens résulte de la propagation par récurrence, l’autre en prenant les vraies boules dirigées. La formule est insatisfiable avec preuve LRAT contrôlée par CaDiCaL. Un des deux circuits a donc longueur au plus 14.

Un état à lecture 1 et D dirigé dont les deux distances valent exactement 13 est

```text
ac566c966ca655c9533953a9a6a33aaa9a3c3c6cc559563cca53ac5395599593
```

Ce témoin interdit toute préparation par un seul mouvement extérieur de longueur au plus huit, et même de longueur au plus douze. Il admet pourtant deux octogones de préparation, d’étiquettes cycliques \((5,7,193,195,128,131,64,67)\) et \((128,146,144,162,160,178,176,130)\). Les deux faces puis les deux octogones dans l’ordre inverse réalisent le retournement exact en six pas. Le script vérifie les deux distances par parcours en largeur, ainsi que chaque mouvement et les 256 bits de l’arrivée.

## Hypothèses

Le témoin et sa borne 14 emploient le graphe étiqueté de période quatre. Le lemme de préparation par décomposition en circuits requiert seulement un extérieur équilibré, deux liaisons extérieures cachées consécutives à préparer et au plus une liaison protégée. Les deux arcs de D découpés par le passage doivent être simples, et former avec lui des cycles simples courts. L’argument de restauration suppose que la préparation ne touche aucune arête de D.

## Points de rupture

L’équilibre force un circuit extérieur dirigé, sans lui imposer le plafond huit. Le témoin de distance 13 aux deux extrémités réfute même une induction naïve par des circuits de préparation plus courts que D. Aucun résultat de séparation des composantes n’en découle. Une simulation uniforme de D par plusieurs préparations courtes demeure ouverte dans cette approche. La présence d’un passage de deux liaisons pour chaque support de longueur dix, et les longueurs de ses deux faces pour des cycles plus longs, demanderaient en outre des arguments distincts.

## Références

[Énoncé du cycle](../../01_PROBLEM/cycle-0071/spec.md) · [Témoin antérieur](../CYC-0056/a.md) · [Réseau](../../../experiences/reseau_glace.py) · [Vérificateur complet et régénération LRAT](c_exterieur.py).

## Prochaine expérience

Couvrir les orientations externes en énumérant des suites de plusieurs mouvements courts qui préparent le passage, avec restauration après retournement. Les paires d’états réfutant les catalogues bornés distingueront la difficulté de préparation de celle qui concerne le graphe entier.

## Confiance argumentée

La préparation eulérienne repose sur une décomposition finie et sur l’exclusion d’une unique liaison protégée. La borne précise 14 résulte d’un témoin direct et d’une formule de portée fixe régénérable avec contrôle de preuve. L’existence de six pas pour le témoin est vérifiée directement, sans prétention de minimalité dans le graphe complet.
