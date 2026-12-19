# Rapport du lot 3-doi-isbn (chantier des citations sans ligne, 4 décembre 2026)

Registre d'attente : `memoire/bibliographie-a-integrer/2026-12-04-manquantes-3-doi-isbn.csv` (111 lignes). Aucune écriture dans `memoire/bibliographie.csv`, aucun import lancé.

## Nombres

| | Nombre |
|---|---|
| Citations du lot | 116 (100 DOI, 16 ISBN) |
| Lignes nouvelles | 91 |
| Lignes de complément | 20 (11 pour des DOI, 9 pour des ISBN) |
| Faux positifs | 0 |
| Citations sans ligne, car le travail a déjà son DOI complet au registre | 2 |
| Non vérifiées, en tout ou en partie | 2 |
| Erreurs de citation à corriger dans le carnet | 0 |
| Citations encore signalées par le contrôle | 7, toutes dues au motif qui tronque les DOI (voir plus bas) |

Certaines citations se regroupent : 116 citations donnent 111 lignes.
- Yannakakis, versions STOC 1988 et JCSS 1991 : une ligne, deux DOI.
- Vega 2024, prépublication et IPI Letters, même titre : une ligne, deux DOI.
- Aleksandrov, Kolmogorov et Lavrent'ev chez Dover, ISBN broché et eISBN : une ligne.
- Robertson et Seymour 1991, BIB-05783, et Haken 1985, BIB-07123 : pas de ligne. Ces deux travaux portent déjà le DOI complet au registre.

Contrôle final : `verifier_bibliographie.py --registre <ce registre> --manquants 1000`. Parmi les citations du lot, seules les 7 formes tronquées restent signalées.

## Sources de vérification

- DOI : API Crossref, ou DataCite pour les 4 articles LIPIcs et le dépôt KiltHub.
- Accès : API Unpaywall, appelée avec une adresse générique.
- ISBN : notices Crossref des livres ou de leurs chapitres, et Sudoc (`isbn2ppn`, puis la notice). Open Library n'a pas répondu (délai dépassé) et Google Books a refusé (quota).
- Kyritsis 2018 : page de l'article sur ijpam.eu.

Rien n'a été téléchargé et aucun PDF n'a été ouvert.

## Faux positifs

Aucun. Les 116 formes sont de vrais DOI ou ISBN.

Deux DOI désignent des **numéros entiers de revue**, pas des travaux :
- `10.1145/1944345` : Journal of the ACM, vol. 58, nº 2 ;
- `10.66311/3069-0706.01.01` : AIEEE Open Access, vol. 1, nº 1.

C'est `panorama-p-np/methode.md` qui les cite, comme des « notices Crossref ». Ils ont une ligne sans clé ni auteur, dont le titre est entre crochets, à la manière du catalogue OpenAlex du carnet. La direction peut préférer les retirer.

## Cas signalés : DOI tronqués par le motif du contrôle

Le motif `DOI` de `verifier_bibliographie.py` s'arrête à la première parenthèse fermante. Il ne décode pas non plus `%28` et `%29`. Les liens du carnet sont pourtant complets. Le DOI exact a été reconstitué à partir du fichier qui cite, puis vérifié chez Crossref :

| Forme coupée par le contrôle | DOI exact | Ligne |
|---|---|---|
| 10.1016/0095-8956(91 | 10.1016/0095-8956(91)90061-N | déjà au registre (BIB-05783), pas de ligne |
| 10.1016/0304-3975%2885%2990144-6 | 10.1016/0304-3975(85)90144-6 | déjà au registre (BIB-07123), pas de ligne |
| 10.1016/0022-0000(91 | 10.1016/0022-0000(91)90024-Y | Yannakakis 1991 |
| 10.1016/0020-0190(79 | 10.1016/0020-0190(79)90002-4 | Aspvall 1979 |
| 10.1016/S0096-3003(03 | 10.1016/S0096-3003(03)00176-0 | da Costa 2003 |
| 10.1016/S0304-3975(96 | 10.1016/S0304-3975(96)00217-4 | Andreev 1997 |
| 10.1016/0885-064X%2892%2990007-X | 10.1016/0885-064X(92)90007-X | Meer 1992 |

Les formes coupées n'ont pas été ajoutées comme identifiants, pour ne pas mettre de faux DOI au registre. Ces 7 citations disparaîtront si le motif accepte les parenthèses équilibrées et décode `%28` et `%29`. C'est à la direction de trancher.

## Non vérifiées, en tout ou en partie

- **eISBN 978-0-486-15787-0** (Aleksandrov et coll., Dover) : ni le Sudoc ni Crossref ne le trouvent, et Open Library ne répond pas. La notice reprend le carnet, qui l'a lu sur l'EPUB local, avec la mention « à contrôler ». La clé de contrôle de l'ISBN est valide. L'ISBN broché, lui, est vérifié au Sudoc.
- **ISBN-10 0-8218-3633-1** (Iwaniec et Kowalski) : la ligne BIB-03584 porte déjà l'ISBN-13 9780821836330, équivalent par conversion. L'ISBN-10 n'a pas été relu sur une notice en ligne.

## Erreurs de citation à corriger dans le carnet

Aucune : chaque identifiant désigne bien le travail que le texte décrit. Points à connaître :
- **Kyritsis 2018** : le DOI `10.12732/ijpam.v120i3.17` est imprimé par la revue, mais ni Crossref ni DataCite ne le résolvent (404). La notice repose sur la page de la revue.
- **Titres abrégés dans `repertoire-des-annonces.md`** : Jiang 2020, Malinina 2022, Louiz 2023 et Meo 2021 et 2023 y portent des titres résumés. Le registre suit Crossref et la remarque cite la forme du carnet.
- **Voinov 2023 et 2025** : le répertoire nomme aussi Meylis Rahmanov. Crossref ne nomme que Voinov, et range une affiliation parmi les auteurs.

## Ce qui m'a surpris

- **Des classiques manquaient au registre**, entre autres :
  - Fortnow 2009 et Cook 2003 ;
  - DPLL (1962), Davis et Putnam (1960), PPSZ ;
  - Karp et Lipton, Ladner sans DOI, Mulmuley et Sohoni ;
  - Khot 2002, Regev 2005, Raz et Tal ;
  - Håstad 1998, HILL 1999, Bennett et Gill.
- **La ligne BIB-07292 a des colonnes décalées** (Brandts, Wrochna et Živný) : Identifiants « ICALP 2020 », Accès « arXiv:1911.09065 », URL « gratuit ». La ligne de complément recopie ces valeurs telles quelles, comme le veut la consigne. La ligne mérite une réparation à l'import.
- **La colonne Identifiants de BIB-07047** (Beame et coll. 1992) porte le texte « à vérifier ». Le DOI y est ajouté à la suite.
- **Recouvrement avec le lot 1** : Xu et Zhou (`10.1007/s11704-025-50231-4`) y ont déjà une ligne. La mienne en recopie exactement les Clés, les Auteurs, l'Année, le Titre et les Identifiants, pour que l'import fusionne les deux.
- **Accès d'après Unpaywall** : beaucoup d'articles anciens de l'ACM et d'Elsevier sont en libre accès chez l'éditeur. Les PCSP de Ciardo et Krokhin ont une copie libre au dépôt d'Oxford.
