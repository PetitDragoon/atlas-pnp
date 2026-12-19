# Rapport du lot 2-arxiv-b (chantier des citations sans ligne, 4 décembre 2026)

Entrée : `.chantiers/2026-12-04-manquantes/lot-2-arxiv-b.tsv` (108 identifiants arXiv).
Sortie : `memoire/bibliographie-a-integrer/2026-12-04-manquantes-2-arxiv-b.csv` (108 lignes).
Aucune écriture dans `memoire/bibliographie.csv`, aucun import lancé.

## Nombres

| Catégorie | Nombre |
|---|---|
| Lignes nouvelles | 108 |
| Lignes de complément | 0 |
| Faux positifs | 0 |
| Notices non vérifiées | 0 |
| Erreurs de citation à corriger | 0 (4 discordances signalées plus bas, sans ligne trompeuse) |

## Méthode

- Métadonnées lues par l'API d'export arXiv (6 requêtes groupées) : titre, auteurs, date de la v1, résumé, référence de revue et DOI quand arXiv les déclare. Aucun PDF ouvert.
- Page `arxiv.org/abs` lue (historique des versions) pour 10 dépôts : retraits, dates atypiques, titres changés.
- Crossref interrogé pour deux travaux cités ailleurs avec l'année de la version publiée (Rothvoss 2017, Backurs et Indyk 2015).
- Le passage citant a été lu dans un ou deux fichiers par identifiant. Chaque fois, il décrit bien le dépôt arXiv désigné.
- Recherche dans `memoire/bibliographie.csv` par titre et par nom du premier auteur, à trois ans près : aucun de ces travaux n'y figure. Les rapprochements par titre étaient trompeurs, par exemple une critique de Quigley contre l'article de Quigley, ou Chen–Hirahara–Ren (arXiv 2309.12912) contre Li (arXiv 2310.17762).
- Les registres d'attente ne contiennent aucun des 108 identifiants. Seule exception : 2308.11611, mentionné en remarque de la ligne Katz 1980 (BIB-03784).

## Contrôle

`verifier_bibliographie.py --registre <ce registre> --manquants 1000` : les 108 identifiants du lot ne figurent plus parmi les manquants. Les manquants passent de 583 à 453 sur l'ensemble du carnet. Les clés « Rothvoss 2017 » et « Backurs 2015 », citées ailleurs, sont aussi retrouvées.

## Faux positifs

Aucun : les 108 identifiants désignent des dépôts arXiv existants.

## Non vérifiées

Aucune.

## Erreurs de citation et discordances (à examiner par la direction)

Je n'ai trouvé aucune erreur au sens strict de la consigne. Chaque identifiant renvoie au travail que le passage décrit, ou au lien que le répertoire des annonces recopie du collecteur. Dans `laboratoire/02_LITERATURE/panorama-p-np/repertoire-des-annonces.md`, quatre liens portent cependant un autre titre que la revendication de leur ligne :

- **1510.04225** (Anand) : le dépôt porte sur l'approximation des fonctions de comptage des nombres premiers. Le répertoire le lie à la revendication 015, de titre « Some consequences of defining mathematical objects constructively… » et de verdict P ≠ NP. La ligne d'attente décrit le dépôt réel et signale cet écart en remarque.
- **cs/0310060** (Feinstein) : la v20 du 13 juillet 2026 a changé le titre en « Machine-Checked Formalization of Earlier Arguments… Using Isabelle/HOL ». Le répertoire donne le titre de la revendication 011, « Evidence that P is not equal to NP ». La ligne porte le titre actuel et l'année de la v1 (2003).
- **1007.4257** (Katkov) : le répertoire cite la v2 sous un autre titre que celui d'arXiv. Le dépôt a été retiré par l'auteur en avril 2011 (v4).
- **1110.3189** (Plotnikov) et **2309.05689** (Dong et al., coécrit par Xu et Zhou) : ce sont des liens secondaires vers des travaux voisins de la revendication, pas son texte principal.

Autres faits utiles au carnet :

- **2107.07387** (Çivril, partie II) : arXiv l'a aussi retiré, avec une v14 du 21 juillet 2026. Le répertoire indique seulement « Premier dépôt retiré en juillet 2026 ».
- **2405.08051** (Deng) : retrait du 19 août 2026 confirmé (v3). Les v1 et v2 restent servies.
- **2308.11611** (traduction de Katz) : aucune version n'est servie. L'accès est noté « retiré par arXiv (aucune version servie) ».

## Choix de clés à signaler

- **1401.3868** : article de JAIR 40 (2011) déposé sur arXiv en 2014. Année 2011, clés « Atserias 2011, Atserias 2014 ».
- **de Rezende** (2007.02740, 2001.02144, 2411.14267) : les clés suivent la convention de BIB-07322, « Rezende AAAA, de Rezende AAAA ».
- **Ordre des noms incertain** : « Gao Ming » a les clés « Gao 2022, Ming 2022 », et « Han Xiao Wen » a « Han 2010, Wen 2010 ». « Frank Vega Delgado » a la clé « Vega 2010 ».
- **Rothvoss** : clés 2013, 2014 et 2017, avec les DOI de STOC 2014 et de JACM 2017 relevés sur Crossref. **Backurs** : clés 2014 et 2015, avec les DOI de STOC 2015 et de SICOMP 2018.

## Ce qui m'a surpris

- 55 des 108 identifiants sont cités par le répertoire des annonces P contre NP, dont 49 par lui seul. Beaucoup de ces dépôts ont été modifiés en 2026 : retitrage, retrait ou nouvelle version (cs/0310060, 2107.07387, 2405.08051, 2203.05022 en v13). Leur notice vieillit vite.
- arXiv date la v1 de 2406.08489 (Quigley) du 12 février 2024, alors que l'identifiant suggère juin 2024.
- Le répertoire de travail temporaire était partagé avec un autre agent : son fichier de métadonnées a d'abord écrasé le mien. J'ai refait la collecte dans un dossier propre au lot, et les données utilisées sont bien celles du lot 2-arxiv-b.
