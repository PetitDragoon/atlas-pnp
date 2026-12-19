# Trois théorèmes de métacomplexité sont-ils retrouvables à partir de l’obstacle ?

Le 28 novembre 2026, trois questions ont été figées à 23 h 07, heure de Paris. Le premier relevé a eu lieu à 23 h 09, avant la rédaction des fiches. Le même test a été rejoué à 23 h 13 après synchronisation. L’atelier Obsidian retrouve les trois nouvelles fiches parmi ses douze résultats. La commande `memoire.py sens` en retrouve une. La dixième place du résultat sur les circuits est importante pour un lecteur qui ne regarde que les cinq premières réponses. [Questions et empreintes](2026-11-28-meta-complexite-questions.json) · [Relevé initial](2026-11-28-meta-complexite-avant.json) · [Relevé final](2026-11-28-meta-complexite-apres.json)

## Rangs observés

Chaque cellule « avant » donne le résultat en tête dont disposait alors le lecteur. Les trois fiches cibles étaient absentes des deux corpus. Chaque cellule « après » donne le rang de la nouvelle fiche pour la même question.

| Sujet | `memoire.py sens` avant | `memoire.py sens` après | Atelier vectoriel avant | Atelier vectoriel après |
|---|---|---|---|---|
| Barrière de localité | Magnification, 1ʳᵉ sur 265 réponses | **1ʳᵉ** sur 268 | Magnification, 1ʳᵉ (0,657) | **1ʳᵉ** (0,688) |
| Du cas moyen au pire cas pour la taille des circuits | Aucune réponse | **Aucune réponse** | Distinction de tables masquées, 1ʳᵉ (0,619) | **10ᵉ** (0,561) |
| Programmes courts et fonctions à sens unique | Aucune réponse | **Aucune réponse** | Masses des profils quadratiques et cubiques, 1ʳᵉ (0,571) | **1ʳᵉ** (0,615) |

### Barrière de localité

> Ma preuve compte les portes du circuit qui lit une table de vérité. Si on lui permet quelques tests arbitraires sur de petits groupes de bits, comment savoir si ma borne tient encore ?

Avant l’ajout, la fiche de magnification recommandait déjà de chercher l’étape qui dépend des portes ordinaires. L’étage des oracles et le nombre d’appels de la construction étudiée restaient à préciser. Après l’ajout, `sens` affiche « Une porte de faible arité lit-elle seulement quelques bits de la table ? ». La réponse explique qu’un seul fil peut porter la parité d’un grand nombre de bits. Un agent qui a seulement borné le nombre de bits bruts consultés sait déjà qu’il doit vérifier cette différence. [Fiche initiale](../../fiches/07-magnification.md) · [Question retrouvée](../../fiches/veille-barriere-localite/README.md#questions-et-réponses)

En ouvrant la première note de l’atelier, l’agent peut comparer la promesse, les coûts et l’emplacement des portes. Le lecteur construit utilise un nombre linéaire d’oracles en parallèle, immédiatement au-dessus des parités. Pour C-091, la formule du théorème 2 a d’autres seuils. L’examen de la construction adaptée montre l’obligation qui subsiste après fixation des pivots. Pour invoquer le maximum de C-090, il faudrait encore réaliser le lecteur du quotient avec des portes ordinaires dans le budget de $n2^n$. La note permet de conclure que l’application directe reste injustifiée. [Comparaison du séparateur](../../fiches/veille-barriere-localite/README.md#jusquoù-cette-barrière-atteint-elle-le-séparateur-de-c-091-)

### Du cas moyen au pire cas pour la taille des circuits

> Je sais estimer le nombre de portes sur la plupart des tables tirées par mon générateur. À quelles conditions cela me donne-t-il une estimation pour une table choisie sans hasard ?

Avant l’ajout, le premier résultat vectoriel décrivait la loi de tables faciles masquées et un test pour les distinguer de l’uniforme. Après l’ajout, il garde sa première place. La note donnant les hypothèses du théorème est lisible au dixième rang. Le tableau « Les deux problèmes reliés » et les deux inégalités qui le suivent permettent de décider. Il faut un algorithme polynomial sur les tables complètes, une probabilité de verdict faux d’au plus $1/8$ sur **chaque** table et une borne sur la masse **uniforme** des tables où l’abstention est fréquente. Une bonne estimation sur les sorties du seul générateur laisse ces garanties à établir. L’exemple privé produit même une fonction à deux portes sur laquelle le test se trompe. Avec la question figée, `sens` ne donne aucun passage exploitable. [Fiche initiale](../../fiches/36-distinction-tables-masquees-gap-mcsp.md) · [Conditions de la réduction](../../fiches/veille-hirahara-2018/README.md#les-deux-problèmes-reliés)

### Programmes courts et fonctions à sens unique

> Sur des chaînes tirées au hasard, je n’arrive pas à trouver la longueur du plus court programme qui les imprime assez vite. Quelle fréquence d’échec faudrait-il prouver pour en déduire une fonction facile à calculer et difficile à inverser ?

Avant l’ajout, le premier résultat vectoriel étudiait les fréquences de profils de fonctions. Après l’ajout, le premier résultat est la fiche Liu–Pass. Son paragraphe « Ce que quantifie le théorème 3.1 » permet de trancher. Pour la réciproque, il suffit d’un temps polynomial positif fixé et d’un même polynôme $p$ tel que toute heuristique probabiliste polynomiale se trompe sur la valeur exacte avec probabilité **strictement supérieure à $1/p(n)$** à toute longueur suffisamment grande pour cette heuristique. La chaîne est uniforme et le hasard de l’heuristique intervient aussi. L’échec observé d’un seul algorithme laisse le quantificateur universel à démontrer. La note distingue aussi cette fréquence d’échec de la marge additive en bits. Avec la question figée, `sens` ne donne aucun passage exploitable. [Fiche initiale](../../fiches/48-masses-des-profils-quadratiques-cubiques.md) · [Quantificateurs et deux implications](../../fiches/veille-liu-pass-2020/README.md#ce-que-quantifie-le-théorème-31)

## Conditions de mesure et contrôles

Les rédacteurs ont travaillé sans les trois formulations ni les classements. L’empreinte SHA-256 du fichier de questions est `6472413bb3caf19f38ad2eb1c0fa35572acd5007c1887e25295801ce7140029d` dans les deux relevés. Les questions sont conservées dans ce dossier d’évaluation. Aucune ne figure textuellement dans les 499 fiches indexées. Il n’y a eu qu’une formulation par sujet.

* **Recherche par sens.** La fonction utilisée par la commande `memoire.py sens` classe des fiches par concepts et par proximité avec leurs questions-réponses. Les rangs comptent les fiches rendues, avant les renvois entre fiches. Le moteur affiche au mieux le libellé de la question correspondante. Le lecteur ouvre la fiche pour lire la réponse. Les deux index du projet passent de 496 à 499 fiches. Les 496 notices de l’index par sens présentes au départ sont identiques après l’ajout.
* **Atelier Obsidian.** Le moteur local `bge-m3` classe des notes entières. Les douze couples identifiant-score renvoyés par l’atelier ont été contrôlés sur sa matrice pour chaque requête. Les passages évalués ci-dessus ont été lus dans la note effectivement proposée. Les scores affichés sont arrondis au millième. Le corpus vectoriel passe de 518 à 523 notes. La synchronisation a également intégré deux fiches déjà présentes dans l’index du projet au premier relevé, sur la restriction de Gap-MCSP entre longueurs et sur la paire signée du cercle caché. Les rangs décrivent les deux états réels du coffre. [Relevé initial](2026-11-28-meta-complexite-avant.json) · [Relevé final](2026-11-28-meta-complexite-apres.json)
* **Index et confidentialité.** Pour chaque sujet, le texte intégral du `README.md` a été comparé au corps de l’index par mots SQLite. Les trois questions-réponses de chaque fiche sont présentes dans l’index par sens et dans le coffre. Les trois notes figurent dans le manifeste vectoriel. Les titres, exemples, questions et références des trois `PUBLICABLE.md` ont été relus. Leurs 39 liens renvoient exclusivement à des publications ou notices publiques. Les trois textes ne contiennent ni identifiant de cycle, ni chemin local, ni rapprochement privé. Les notices publiables et les documents d’évaluation sont hors des corpus de recherche.
