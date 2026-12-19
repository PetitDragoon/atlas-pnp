# CYC-0094 · Carte des obligations

Direction de la route « Importer une séparation algébrique », 9 décembre 2026. La carte découpe la question figée en obligations vérifiables. Elle ne donne aucun verdict. Elle dit ce qu'il faut établir, dans quel ordre, et ce qui ferait tomber chaque pièce.

## Ce que le carnet savait déjà et qui touche les obligations

Requêtes de la direction du 8 décembre 2026, avec `mots_sens.py -k 10`, par les mots et par le sens :
- « Étendre une borne inférieure algébrique aux circuits fonctionnels de petit degré formel sur F₂ » ;
- « Frobenius en caractéristique p, chemins de comptage, coût par requête égal au degré » ;
- « Bornes inférieures pour les circuits de degré syntaxique borné ou fonctionnels sur le cube » ;
- `memoire.py mots "degré formel fonctionnel"`.

Fiches relues en entier : la fiche du cycle 88, le blocage de la partie multilinéaire, la résolution de Ben-Or. Le dossier du bibliothécaire de ce cycle complète cette section. Celui-ci (`laboratoire/02_LITERATURE/CYC-0094-sources.md`) rédige une preuve de l'état initial et situe la première implication qui manque, pour la voie du rejeu, à l'algorithme par lots des l. 854–866.

- **Où n intervient dans le texte** (cycle 81, `laboratoire/02_LITERATURE/CYC-0081-sources.md`, § 2). Une table relève les l. 72 à 1301 où intervient le degré visé n. Elle a été établie pour une autre question : faire varier le degré de la cible. C'est un point de départ pour O2, mais il faut la relire. Ici, c'est le degré du **circuit** qui change, et la cible reste de degré n. Touche O2.
- **Lecture au motif, lemme B, proposition C′, lemme R** (cycle 88, niveau 3, C-495) : on les utilise sans les redémontrer. Touche O1, O3 et O4.
- **Seuil exact** (C-495). La lecture au motif est juste si et seulement si le défaut de repliement est nul, en particulier pour un degré ≤ n. Elle casse dès n + 1 : c'est le témoin de l'énoncé. Touche O1 et O6.
- **Conversion vers le représentant multilinéaire** (Hrubeš 2016). Elle est exclue avec une perte polynomiale. Ce n'est pas le cas visé ici : le degré y est non borné, et la conversion se fait vers le représentant multilinéaire. Touche O6.
- **Ingrédient du 8 décembre** (fiche `2026-12-08-blocage-grouper-les-requetes-du-rejeu`). Le rejeu paie le degré par requête, et aucun traitement par lots connu ne fait mieux pour un degré non borné. Touche O3 et O6.

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **État initial.** Démontrer, ou réfuter, que la borne fonctionnelle vaut pour D(n) = n + o(n^σ / log n). Donner le coût exact en taille et la condition sur l'excédent e = D − n. Le résultat doit valoir en caractéristique 2. | C′ | preuve rédigée par le bibliothécaire (`CYC-0094-sources.md`, lemme H et théorème 0), à éprouver | Une construction qui ne marche pas en caractéristique p ; un coût qui dépasse 2^(n^σ) pour e = o(n^σ / log n) ; un monôme du motif mal traité, par exemple mixte dans un groupe. |
| O2 | **Inventaire.** Recenser chaque énoncé ou passage des §§ 3–9 dont l'énoncé ou la preuve dépend du degré du circuit supposé, de la forme de son application d'analyse, du degré de celle-ci en les paramètres ou du coût d'une requête. Donner la ligne et la contrainte imposée à D(n). Distinguer ces dépendances de celles qui ne portent que sur le degré n de la cible. | — | ouverte | Une occurrence omise ; une contrainte attribuée à la cible qui dépend en fait du circuit, ou l'inverse. Points à examiner au minimum : l. 290–298, 310–326, 336, 754, 731–732, 842–847, 856–870, 1072–1078, 1271, 1292. |
| O3 | **Rejeu modifié.** Énoncer la version du lemme de rejeu (l. 310–326) adaptée au cas étudié, puis la démontrer à partir des énoncés du texte qui ne changent pas, en reprenant chaque contrainte de O2. Ou bien désigner la ligne où la preuve casse. | O2 | ouverte | Une contrainte de O2 non vérifiée ; une étape qui utilise l'homogénéité ou le degré exact 2n − 1 de l'application d'analyse sans qu'on l'ait relevée. |
| O4 | **Identification.** Pour un circuit juste sur le cube, à constantes dans F_p, de degré ≤ D(n), montrer que la donnée lue par la version modifiée coïncide avec celle de f_n. Montrer aussi que la conclusion du théorème d'étirement s'en déduit, sans le lemme d'évaluation au bord (l. 328–335). | O3, C′ | ouverte | Un circuit fonctionnel de degré ≤ D pour lequel la donnée lue diffère ; un usage caché des §§ 4–5. |
| O5 | **Taille.** Calculer la taille admise. Elle peut être plus petite que 2^(n^σ), par exemple à cause de l'homogénéisation en O(s·D²) ou d'une perte en poly(D). En déduire σ′ et la plus grande D(n), et comparer à l'état initial O1. | O3, O4 | ouverte | Une perte qui ramène σ′ à 0 ; une D(n) qui ne dépasse pas l'état initial. |
| O6 | **Limite.** Pour la plus grande D(n) atteinte, nommer la contrainte qui empêche d'aller plus loin, et dire si elle tient au texte ou à la méthode. Dire où la réponse s'arrête pour un degré non borné. | O5 | ouverte | Une contrainte annoncée comme limite qui se relâche en fait. |
| O7 | **Portée.** Dire ce que l'énoncé final devient sur F₂, et quelle classe booléenne il couvre (en profondeur, en degré), sans la surestimer. Analyser les barrières. | O5 | ouverte | Une classe annoncée qui contient des circuits de degré > D(n). |
| O8 | **Expérience et Lean.** Écrire un programme en bibliothèque standard qui contrôle sur de petits n, en caractéristiques 2 et 3, les identités algébriques de O1 et de O4, depuis les définitions. Formaliser en Lean les lemmes algébriques sur de petits cas. | O1, O4 | ouverte | Une identité contrôlée qui n'est pas celle qu'emploie la preuve ; un cas qui échoue. |

## Ordre de travail suggéré

1. O1, qui fixe la barre à dépasser.
2. O2, en entier, avant tout calcul de budget.
3. O3, puis O4 et O5.
4. O6 et O7.
5. O8, à côté de O1 et de O4.

Si une contrainte de O2 empêche tout progrès au-delà de O1, le dire avec sa preuve : c'est une réussite prévue par l'énoncé.

## Hors carte

La validité de la preuve d'OpenAI, la branche sans raccourcissement (§ 2.1), la caractéristique 0 avec des constantes non entières, les circuits de bord, et toute conclusion sur P contre NP au-delà de O7.
