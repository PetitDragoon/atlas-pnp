# Rapport du lot 5-noms-b (citations « Nom année », seconde moitié) — 4 décembre 2026

Registre d'attente : `memoire/bibliographie-a-integrer/2026-12-04-manquantes-5-noms-b.csv` (105 lignes). Rien n'a été écrit dans `memoire/bibliographie.csv`, et l'import n'a pas été lancé.

## Nombres

| Catégorie | Nombre |
|---|---|
| Citations du lot | 125 |
| Lignes nouvelles | 95 (dont 3 pour des travaux réels cachés derrière un faux positif : Booth 1980, Traversa 2015, Oliveira 2024) |
| Lignes de complément | 10 (BIB-07272 Immerman, BIB-03601 Jahanjou, BIB-03642 Jerrum, BIB-03689 Kabanets, BIB-03706 Kahn–Kalai–Linial, BIB-07249 de la Vallée Poussin, BIB-05773 Roberson, BIB-07339 Savický, BIB-06125 Shor, BIB-06801 Williams) |
| Faux positifs | 22 formes (aucune ligne à leur nom) |
| Non vérifiées en ligne | 1 en entier (Parseval) ; 5 en partie (voir plus bas) |
| Erreurs de citation | 1 (Savický 1987) |

Yannakakis 1988 et Yannakakis 1991 partagent une même ligne. Contrôle final : `verifier_bibliographie.py --registre … --manquants 2000` ne signale plus aucune citation du lot, sauf les 22 faux positifs ci-dessous. Le nombre de manquantes passe de 581 à 437, en comptant les identifiants résolus en même temps.

Sources de métadonnées employées : Crossref (JSON), API arXiv (export.arxiv.org), API zbMATH, API Semantic Scholar (une seule réponse avant la limite de débit), pages d'éditeur ou de notice (ECCC, LIPIcs/Dagstuhl, IJCAI, AAAI, corroboration.org, page de Woeginger, page de cours de Waterloo). dblp répond par une page anti-robot : je ne l'ai pas contournée. Aucun PDF n'a été ouvert ni téléchargé.

## Faux positifs (aucune ligne à leur nom)

| Forme repérée | Passage en cause | Travail réel et état |
|---|---|---|
| Kinokuniya, Tokyo 1969 | « Kyoto Univ. 2, Kinokuniya, Tokyo, 1969 » (acces-aux-travaux.md) | éditeur et lieu ; Kubota 1969, déjà BIB-04078 |
| Letters 1980 | « Information Processing Letters, 1980 » (CYC-0083-C.md) | revue ; Booth 1980, **ligne nouvelle** |
| Logic 1979 | « Journal of Symbolic Logic, 1979 » (PAPERS_INDEX.md) | revue ; Cook–Reckhow 1979, traité par le lot 4 (« Cook 1979 ») |
| Press 1997 | « Cambridge University Press, 1997 » (lectures-necessaires.md) | éditeur ; Bump, *Automorphic Forms and Representations*, absent du registre, ISBN traité par le lot 3 |
| Press 2006 | « Cambridge University Press (2006) » (CYC-0084-C.md) | éditeur ; Tao–Vu, déjà BIB-06403 |
| Press 2008 | « Princeton University Press, 2008 » (acces-aux-travaux.md) | éditeur ; Gowers (dir.), déjà BIB-07002 |
| Press 2014 | « Cambridge University Press, 2014 » (lectures-necessaires.md) | éditeur ; O'Donnell, déjà BIB-05039 |
| Press 2019 | « Cambridge University Press, 2019 » (lectures-necessaires.md) | éditeur ; Krajíček, déjà BIB-07009 |
| Press 2021 | « IOS Press, 2021 » (lectures-necessaires.md) | éditeur ; Buss–Nordström, déjà BIB-01195 |
| Riesz 1952 | « tome supplémentaire dédié à M. Riesz (1952) » (acces-aux-travaux.md) | dédicataire ; Weil 1952, **ligne nouvelle** |
| Rutgers 2013 | « (Rutgers, 2013 ; … » (lectures-necessaires.md) | université ; Kopparty 2013, déjà BIB-07007 |
| Science 2012 | « Logical Methods in Computer Science, 2012 » (CYC-0083-C.md) | revue ; Barto–Kozik 2012, déjà BIB-06963 |
| Symposium, Katata 1983 | « (Taniguchi Symposium, Katata, 1983) » (acces-aux-travaux.md) | colloque et lieu ; Kudla 1984, déjà BIB-07163 |
| Tokyo 1961 | « Publ. Math. Soc. Japan 6, Tokyo, 1961 » (acces-aux-travaux.md) | lieu ; Shimura–Taniyama 1961, déjà BIB-06115 |
| Waterloo 2024 | « Les notes de Waterloo (2024, Théorème 1, … » (CYC-0081-sources.md) | université ; notes de Rafael Oliveira, **ligne nouvelle** (Oliveira 2024) |
| Wiley-Interscience 1984 | « Wiley-Interscience, 1984, xvi+584 p. » (acces-aux-travaux.md) | éditeur ; Turán, *On a New Method of Analysis…*, ISBN traité par le lot 3 |
| Ising, Lucas 2014 | « encodages d'Ising, Lucas, 2014 » (marges.md) | sujet en tête ; Lucas 2014, DOI traité par le lot 3 |
| Memcomputing, Traversa 2015 | « Memcomputing, Traversa et al., 2015 » (marges.md) | sujet en tête ; Traversa 2015, **ligne nouvelle** |
| Postsélection, Aaronson 2004 | « Postsélection, Aaronson, 2004–2005 » (marges.md) | sujet en tête ; Aaronson 2004, traité par le lot 4 et l'arXiv par le lot 1 |
| Lupanov, Boppana 1997 | « Lupanov, Boppana 1997, Samorodnitsky 2007 » (jets/03-somme-signee.md) | deux travaux distincts ; Lupanov 1958 déjà BIB-07295, Boppana 1997 traité par le lot 4 |
| Siegel, Deligne 1974 | « formule de masse de Siegel, Deligne 1974 » (fiche résolution Riemann) | énumération ; Deligne 1974, déjà BIB-06999 (la formule de Siegel, citée sans année, n'est pas traitée ici) |
| Weil 1974 | « Deligne, conjectures de Weil (1974) » (bibliothèque transversale) | nom dans le titre ; Deligne 1974, déjà BIB-06999 |

Pour faire taire ces formes, la direction peut reformuler le texte (par exemple « Lucas, 2014 » sans le sujet en tête) ou ajouter les mots à `NON_AUTEURS`. Je n'ai touché à aucun des deux.

## Notices non vérifiées ou vérifiées en partie

- **Parseval 1799** : notice reprise telle que le carnet la donne (acces-aux-travaux.md, qui l'a vérifiée sur MacTutor). Je n'ai trouvé aucune source de métadonnées en ligne. Statut « cité ».
- **Lerch 1897** : zbMATH/JFM 28.0193.03 donne une traduction anglaise du titre, la revue, le volume et les pages. Le titre français et le prénom viennent de ma mémoire. Le rapprochement avec Chowla–Selberg vient du carnet.
- **Mignon et Ressayre 2004** : la notice Crossref n'a pas de titre. Le titre et la page finale viennent de ma mémoire.
- **Swart 1986** : la seule source est le registre corroboration.org (auteur, Guelph, 1986/87, trois versions). Il ne donne ni titre précis ni numéro de rapport.
- **Pich et Santhanam 2023** : seule la version revue de 2026 (JACM, DOI 10.1145/3801091) est vérifiée. La version de 2023 citée par le carnet n'a pas été identifiée.
- **Impagliazzo et Wigderson 1997** : Crossref donne le titre court. Le sous-titre « derandomizing the XOR lemma » vient de ma mémoire. Il est signalé dans la ligne.

## Erreurs de citation à corriger dans le carnet

- **Savický (1987)** dans `jets/03-somme-signee.md` (lignes 36 et 97) : zbMATH ne connaît aucune publication de Savický de 1987 sur ce sujet. Le résultat décrit paraît au MFCS 1988 (LNCS 324) et dans *Discrete Mathematics* 83 (1990). La clé « Savický 1987 » a été ajoutée en complément de BIB-07339, et la remarque le signale.
- Ce n'est pas une erreur, mais à savoir : dans `panorama-p-np/bornes.md`, le lien arXiv 2303.01016 qui précède la ligne Pich–Santhanam désigne Atserias, Buss et Müller, pas Pich et Santhanam. Il appartient bien à la ligne précédente, mais la proximité peut tromper un lecteur.

## Ce qui m'a surpris

- Le motif rate les auteurs dont le nom contient un caractère hors de sa classe, ou une particule. Il ne retient alors que le dernier coauteur : « Stankiewicz 2019 » (le š d'Olšák), « Meierhöfer 2025 » (le ł de Błasiok), « Segoufin 2016 » (le K de McKenzie), « Wolf 2012 » (de Wolf), « Melkebeek 2002/2010 » (van Melkebeek), « Poussin 1896 », « Tarjan 1979 », « Zhou 2023 » (Ke Xu). J'ai ajouté ces clés de coauteur aux lignes du bon travail.
- Les travaux du lot recoupent beaucoup les lots 1 à 4, par identifiant. Par arXiv (lots 1 et 2) : Kim, Kirn, Rass, Tamta, Krokhin, Loff, Michno, Pang, Ficak, Neuen, Shao, Xu–Zhou, Fiorini, Lokshtanov, Samer, Schindler, Quigley, Beame, Stoian, Spielman. Par DOI (lot 3) : Hunter, Kounias, Levin, Yannakakis 1991, Xu–Zhou, Aspvall, Iwasawa, PPSZ, Karmarkar, Valiant 2008, Khot, Karp–Lipton, Regev, Kaye, Meer 1992, Stockmeyer 1983, Raz–Tal, Scheder–Steinberger. Par nom (lot 4) : Aspvall 1979, Fiorini 2015. J'ai repris le titre exact de Crossref ou d'arXiv et mis l'identifiant dans chaque ligne, pour que l'import fusionne. Les doublons restent possibles si un autre lot choisit une autre première clé (année arXiv ou année de revue).
- Les notes de Waterloo sont de Rafael Oliveira, pas d'Igor C. Oliveira, déjà présent au registre.
- La collection de Woeginger a été révisée pour la dernière fois le 26 septembre 2016. Dans « 1986–2016 », 1986 est la date de la plus ancienne annonce (Swart). La forme « Woeginger 1986 » est gardée comme clé secondaire.
