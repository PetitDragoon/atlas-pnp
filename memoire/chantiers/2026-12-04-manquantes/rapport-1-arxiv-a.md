# Rapport du lot 1-arxiv-a (chantier des citations sans ligne, 4 décembre 2026)

Entrée : `.chantiers/2026-12-04-manquantes/lot-1-arxiv-a.tsv` (109 identifiants arXiv).
Sortie : `memoire/bibliographie-a-integrer/2026-12-04-manquantes-1-arxiv-a.csv` (109 lignes plus l'en-tête).

## Nombres

| Catégorie | Nombre |
|---|---|
| Lignes nouvelles | 108 |
| Lignes de complément | 1 (BIB-07279, Ellenberg et Gijswijt, ajout de `arxiv:1605.09223`) |
| Faux positifs | 0 |
| Notices non vérifiées | 0 |
| Erreurs de citation à corriger dans le carnet | 0 |

Méthode : les 109 notices viennent de l'API d'export arXiv, en six requêtes groupées (titre, auteurs, dates de
première et de dernière version, résumé, référence de revue et DOI quand arXiv les donne). Aucun PDF n'a été
ouvert. Pour chaque identifiant, j'ai lu le passage qui le cite dans un ou deux des fichiers indiqués.
Le travail décrit correspond chaque fois à la notice. J'ai aussi cherché chaque travail dans
`memoire/bibliographie.csv` par le titre, le DOI et le nom du premier auteur. Une seule ligne existait déjà.

Contrôle final : `verifier_bibliographie.py --registre … --manquants 2000` ne liste plus aucun des
109 identifiants. Le nombre de citations manquantes passe de 583 à 446. Les clés « Nom année » du registre
résolvent aussi 28 citations par nom (voir plus bas).

## Faux positifs

Aucun : les 109 motifs sont de vrais identifiants arXiv.

## Notices non vérifiées

Aucune.

## Erreurs de citation à corriger dans le carnet

Aucune au sens de la consigne. Points à relire :

- **2611.21593.** `panorama-p-np/marges.md` cite volontairement la notice officielle pour signaler un identifiant
  détourné : un site secondaire l'affiche pour une annonce sur 3-SAT. La notice arXiv désigne bien Rana et coauteurs,
  « Electrostatic and magnetic control of the anomalous Josephson phase… », comme le dit le carnet. J'ai créé la ligne
  de ce travail de physique, avec une remarque. Elle n'est pas trompeuse, mais la direction peut préférer l'écarter.
- **0704.0514 (Hofman).** `repertoire-des-annonces.md` donne ce lien pour l'entrée 034 (Hofman), mais aussi
  en lien 2 de l'entrée 033 (Gubin). Le résumé arXiv ne mentionne pas Gubin. Ce lien vient du collecteur, et je
  ne l'ai pas contrôlé.

## Ce qui m'a surpris

- **BIB-07279 a des colonnes décalées.** Dans la bibliographie maîtresse, `arXiv:1605.09223` se trouve dans la
  colonne Accès. La colonne URL légale contient un DOI, et les colonnes suivantes sont toutes décalées. Le contrôle
  ne voyait donc pas l'identifiant. La ligne de complément le replace dans Identifiants. La ligne maîtresse
  reste à réparer par la direction.
- **Une clé résout par erreur une autre citation.** La clé « Brakensiek 2026 » de 2602.10368 satisfait aussi la
  citation « Brakensiek et al., 2026 » de `fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md`.
  Or cette citation désigne un autre travail, hexagonmath.org/2611.01095. Le lot par noms doit donc garder une
  ligne pour ce dernier, même si le contrôle ne le signale plus.
- **« Fiorini 2015 »** (`schema-transportable/jets/06-indiscernables.md`) désigne vraisemblablement la version
  de revue de 1111.0837. Ma ligne porte la clé Fiorini 2011. Je n'ai pas ajouté 2015 : la notice arXiv ne donne
  pas de référence de revue. Pour éviter un doublon, le lot par noms devrait plutôt écrire un complément de cette ligne.
- **Titres différents de ceux du répertoire.** Pour 1205.6658, le répertoire donne le titre initial ; le
  commentaire arXiv le confirme. Pour 1604.03758, la v4 indique un titre corrigé. Pour 1207.2171, le titre du
  répertoire diffère du titre actuel (v6) sans confirmation. Ces écarts sont signalés dans les Remarques.
- **Années.** 1107.0044 est un article de JAIR de 2004, déposé sur arXiv en 2011. L'année et la clé retenues
  sont 2004. Pour les autres prépublications, l'année est celle de la première version. Quand arXiv donne une
  référence de revue, j'ai ajouté une clé à l'année de la revue (Baake 2007, Beverland 2020, Filmus 2023,
  Feinstein 2019, Annila 2012, Plotnikov 2012, Xu 2025, Kirn 2026).
- **Dépôts retirés ou désavoués** (signalés dans les Remarques) : cs/0502030 et 2003.09791 sont retirés,
  2107.07386 est retiré en 2026. Pour 0711.2010, l'auteur reconnaît que l'algorithme est faux ; pour 2208.07327,
  il note que la conséquence ne suit pas.
- **Noms incertains.** Pour 1009.0884, l'ordre des noms de « Han Xiao Wen » est incertain, d'où les clés
  Wen 2010 et Han 2010. Pour quant-ph/0612001, le répertoire écrit « Rubens Ramos Viana » et arXiv
  « Rubens Viana Ramos ». Pour cs/0502030, arXiv écrit « Raju Renjit G » et le répertoire « Raju Renjit Grover » ;
  j'ai retenu la clé Renjit 2005.
- **Clés partagées.** Barron-Romero 2010 désigne deux dépôts de mon lot (1006.2218 et 1101.0160). Plusieurs
  clés existent déjà dans la bibliographie pour d'autres travaux (Kim 2012, Song 2014, Li 2018, Xu 2025,
  Müller 2025, Mottet 2025, Atserias 2019, Böhler 2003, Forbes 2016, Filmus 2020, Filmus 2023). J'ai vérifié
  que ce sont des travaux différents.
