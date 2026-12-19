# CYC-0088 · Carte des obligations

Direction de la route « Importer une séparation algébrique », 7 décembre 2026. La carte découpe la question figée en obligations vérifiables. Elle ne contient aucun verdict : elle dit ce qu'il faut établir, dans quel ordre, et ce qui ferait tomber chaque pièce.

## Ce que le carnet savait déjà et qui touche les obligations

Requêtes de la direction et du bibliothécaire (par les mots : « VP VNP rejeu étirement », « circuit fonctionnel cube booléen », « multilinéarisation idéal » ; par le sens : quatre questions sur la survie de la preuve d'étirement au cas fonctionnel, la différence entre bornes fonctionnelles et syntaxiques, les informations lues par le rejeu et la multilinéarisation modulo I). Fiches lues en entier : la fiche 12, « deux preuves de VP ≠ VNP par la méthode », la résolution VP ≠ VNP par la géométrie métrique, le blocage de la partie multilinéaire, le blocage du 6 décembre « lire une séparation algébrique sur les bits ».

- **Degré du circuit.** Le degré de [C] ne compte pas : l'homogénéisation de Strassen (Bürgisser 2024, prop. 2.2) donne les composantes de degré ≤ n en taille O(s·n²). Acquis du cycle 81. Touche O3 et O4.
- **Composante de degré n modulo I.** Tout polynôme homogène de degré n est la composante de degré n d'un élément de I ; c'est encore vrai pour Iᵐ si m ≤ n (constat 1 du 6 décembre, `[Inférence]`, **non relu**). Touche O4 : le constat doit être relu avant d'être utilisé comme témoin.
- **Relèvement générique.** Un relèvement générique « fonctionnel vers syntaxique » de coût polynomial contredirait VP ≠ VNP (constat 2 du 6 décembre ; forme forte connue : Hrubeš 2016). Touche O6.
- **Rôle de n dans les coûts.** Le cycle 81 a établi que c'est le degré visé n, et non celui du circuit, qui pilote les coûts de la preuve ; sa table des lignes où n intervient (l. 72 à 1301) reste valable. Touche O1 et O6.
- **Algébrisation.** Une relecture qui ne consulterait que des valeurs du circuit sur le cube, ou celles d'une extension de faible degré, algébriserait (`[Inférence]` du 6 décembre, sur Aaronson et Wigderson 2009). Touche O7.
- **Ce que le carnet ne savait pas.** Aucune fiche ne découpe les §§ 3–9 étape par étape selon les données lues du circuit. C'est l'objet du cycle.

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Lieux du circuit.** Recenser, dans les §§ 3–9 de la source fixée, chaque endroit où entre une donnée qui dépend du circuit supposé, en la séparant de ce qui ne dépend que du format universel (fixé par la taille et n), de la cible f_n ou du conseil. Donner la ligne. | — | ouverte | Un lieu omis ; une donnée attribuée au format, à la cible ou au conseil qui dépend en fait du circuit. |
| O2 | **Sortes.** Classer chaque lieu de O1 en V, E ou S (plusieurs si besoin), et dire pour chacun si la classe change entre caractéristique 0 et F₂. | O1 | ouverte | Un point d'évaluation mal classé (booléen ou non) ; une donnée formelle prise pour une valeur. |
| O3 | **Contrôle syntaxique.** Vérifier que chaque étape recensée tient pour un circuit syntaxique ([C] = f_n, ou composante de degré n égale à f_n). Signaler toute étape qui paraît fausse dès ce cas. | O1 | ouverte | Une étape qui ne tient pas déjà dans le cas syntaxique : elle sort de la comparaison et se signale à part. |
| O4 | **Verdicts fonctionnels.** Dans l'ordre logique de la preuve, pour chaque lieu de O1 : « tient » avec argument, « casse » avec un témoin (circuit fonctionnel explicite de petite taille, de préférence de la forme C + (Z² − Z)·Q), ou « tient après modification ». Désigner la première étape qui casse, ou démontrer que toutes tiennent. | O1, O2, O3 | ouverte | Un témoin qui n'est pas fonctionnel (désaccord sur un point du cube) ; un « tient » dont l'argument utilise en fait l'égalité formelle ; un ordre logique mal reconstitué (une étape plus en amont casse déjà). |
| O5 | **Dépendances en aval.** Pour chaque étape postérieure à la première cassure, dire si elle lit le circuit directement ou seulement à travers une étape antérieure, et donc si elle tombe avec elle. | O4 | ouverte | Une étape en aval qui lit le circuit par un autre canal que celui désigné. |
| O6 | **Réparation.** Pour l'étape qui casse : existe-t-il une modification qui la rétablisse pour les circuits fonctionnels (changer la donnée lue, le format, ou l'énoncé), et quel en est le coût en taille face au budget 2^(n^σ) ? Dire si ce manque a un nom dans la littérature. | O4, O5 | ouverte | Une réparation dont le coût dépasse le budget ; une réparation générique qui contredirait un résultat connu (relèvement générique, Hrubeš 2016). |
| O7 | **Conséquence et filtre.** Énoncé exact obtenu pour les circuits fonctionnels si une partie survit ; sa traduction sur F₂ en termes de circuits booléens (à un facteur polynomial près). Vérifier que cet énoncé n'algébrise pas, ou nommer l'étape non algébrisante qui le porte ; sinon l'énoncé est suspect. Dire son échelle exacte dans les classes de complexité. | O4, O6 | ouverte | Un énoncé dont toutes les étapes ne lisent que des valeurs (sur le cube ou sur une extension de faible degré) : il algébriserait, contre Aaronson–Wigderson. |
| O8 | **Expérience.** Programme en bibliothèque standard, pour n = 2 ou 3, qui construit deux circuits fonctionnels de f_n (dont un syntaxique) et calcule pour chacun la quantité lue par l'étape désignée en O4, recalculée depuis les définitions. Les constantes non explicites du texte sont des paramètres. | O4 | ouverte | Une quantité calculée qui n'est pas celle que lit l'étape ; un circuit qui ne coïncide pas avec f_n sur tout le cube (le programme doit le vérifier). |

## Ordre de travail suggéré

O1 et O2 ensemble, puis O3 ; O4 dans l'ordre du texte, en s'arrêtant pour témoigner à la première cassure ; puis O5, O6, O7 ; O8 en dernier. Si le texte ne permet pas d'isoler l'usage du circuit à une étape, le dire et donner la première étape où il devient illisible (réussite prévue par l'énoncé).

## Hors carte

La validité de la preuve d'OpenAI (on la prend comme annoncée), la branche sans raccourcissement (§ 2.1), toute conclusion sur P contre NP au-delà de O7.
