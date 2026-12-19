# Rapport du lot 4-noms-a (citations « Nom année », A à H), 4 décembre 2026

Registre d'attente : `memoire/bibliographie-a-integrer/2026-12-04-manquantes-4-noms-a.csv` (61 lignes).
Aucune écriture ailleurs, aucun import lancé. Sources de métadonnées consultées : API Crossref (JSON),
API DataCite (JSON, pour les actes LIPIcs), API d'export arXiv, API theses.fr, pages de notice (ECCC,
Numdam, Hexagon, eCommons de Cornell, London Mathematical Society), le billet de S. Aaronson du 8 novembre 2010
et celui de R. J. Lipton du 8 août 2010. Aucun PDF ouvert, aucun téléchargement. dblp a répondu par un
contrôle anti-robot : je ne l'ai pas contourné. Open Library et la page de l'AMS n'ont pas répondu.

## Nombres

| Sort des 125 citations | Nombre |
|---|---|
| Lignes nouvelles écrites (pour 53 citations ; Fournier 2001 désigne deux travaux) | 54 |
| dont lignes au même titre et à la même première clé qu'une ligne du lot 3, que l'import fusionnera (Abrams 1998, Bryant 1986, Gamarnik 2017) | 3 |
| Lignes de complément | 7 |
| dont compléments du registre maître (BIB-00063, BIB-01175, BIB-01209, BIB-02134, BIB-02135) | 5 |
| dont compléments de lignes en attente (lot 1 : Fiorini 2011 ; lot 2 : Karlin 2020) | 2 |
| Citations déjà couvertes par les registres des lots 1 et 2 (aucune ligne écrite) | 29 |
| Citations couvertes par le lot 3 (ma ligne, identique en titre, clés et identifiants, retirée) | 18 |
| Faux positifs (aucune ligne) | 18 |
| Lignes non vérifiées en ligne (statut « cité ») | 5 |
| Erreurs de citation à corriger dans le carnet | 3 |

Contrôle : `verifier_bibliographie.py` avec les registres des lots 1 à 4 ne signale plus, pour ce lot, que les
18 faux positifs. Avec mon seul registre, les 47 citations couvertes par les lots 1 à 3 restent signalées
manquantes, ce qui est attendu.

Lignes retirées parce que le lot 3 les porte déjà à l'identique : Arora 1996 (complément de BIB-00301),
Arthur 2013, Aspvall 1979, Barahona 1982, Bennett 1981, Berman 1977, Davis 1960, Davis 1962, Downey 1995,
Feige 2002, Fortnow 2009, Garey 1976, Garey 1977, Gioan 2007, Guinand 1948, Håstad 1998, Håstad 1999, Held 1962.

## Faux positifs

| Forme relevée | Passage en cause | Travail réel et sa ligne |
|---|---|---|
| Addison-Wesley 2011 | CYC-0085-C : « *The Art of Computer Programming*, vol. 4A, … Addison-Wesley, 2011 » | Knuth 2011, BIB-07298 |
| Apply 1986 | CYC-0004 : « Bryant, algorithme Apply, 1986 » | Bryant 1986, ligne de ce lot et du lot 3 |
| Behrend, Chowla–Selberg 1949 | acces-aux-travaux : « PNAS (Behrend, Chowla–Selberg 1949) » | Behrend 1946 (BIB-00604) ; Chowla 1949 (lot 3) |
| Bourbaki 1948 | acces-aux-travaux : « Séminaire Bourbaki 1948–1951, exposé 1 » | Chevalley 1952, BIB-06998 (voir les erreurs ci-dessous) |
| Bourbaki 1972 | acces-aux-travaux : « Séminaire Bourbaki 1972/73, exposé no 430 » | Bombieri 1974, BIB-06994 |
| Bourbaki 1973 | acces-aux-travaux : « Bombieri “Bourbaki 1973” » | Bombieri 1974, BIB-06994 |
| Bourbaki 1994 | acces-aux-travaux : « Séminaire Bourbaki 1994/95, exposé no 795 » | Bost 1996, BIB-00969 |
| Budapest 1953 | acces-aux-travaux : « *Eine neue Methode in der Analysis…*, Budapest, 1953 » | Turán 1984 (lot 3) ; l'édition allemande de 1953 n'a pas de ligne |
| Combinatorica 1988 | carte du 1er décembre : « Tardos (Combinatorica 1988) » | Tardos 1988, BIB-06420 |
| Combinatorica 1990 | fiche du degré du certificat : « *Approximate inclusion-exclusion*, Combinatorica, 1990 » | Linial 1990, BIB-07318 |
| Combinatorica 1992 | CYC-0080-sources : Cai, Fürer, Immerman, « Combinatorica, 1992 » | Cai 1992, BIB-01207 |
| Combinatorica 1996 | même fiche : « *Inclusion-exclusion: exact and approximate*, Combinatorica, 1996 » | Kahn 1996, BIB-07314 |
| Computing 2021 | PAPERS_INDEX : « Oliveira, Pich et Santhanam, Theory of Computing, 2021 » | Oliveira 2021, BIB-05057 |
| Corroboration 2017 | répertoire des annonces : titre de section « Complément de Corroboration, 2017–juillet 2026 » | aucun travail |
| Corvallis 1977 | acces-aux-travaux : Howe, « θ-series and invariant theory », actes de Corvallis | **sans ligne** : R. Howe, 1979, doi:10.1090/pspum/033.1/546602 (Crossref), pages 275–285 |
| Elsevier 2004 | acces-aux-travaux : « M. L. Mehta, *Random Matrices*, 3e éd., Elsevier, 2004 » | **sans ligne** : Mehta 2004, ISBN 9780120884094 (Crossref) |
| Gould, Dover 1999 | acces-aux-travaux : « trad. S. H. Gould, Dover, 1999 » | Aleksandrov 1999 (lot 3) |
| Grigoriev, Håstad 2017 | 06-indiscernables : liste « BGIP, Grigoriev, Håstad 2017, Razborov–Smolensky » | Grigoriev 2001 (BIB-02980) et Håstad 2017 (ligne de ce lot) |

Deux travaux réels se cachent derrière un faux positif et n'ont de ligne dans aucun registre : Howe 1979
(« θ-series and invariant theory ») et Mehta 2004 (*Random Matrices*, 3e éd.). Je ne les ai pas ajoutés,
la consigne excluant toute ligne pour un faux positif. À créer si la direction le souhaite.

## Lignes non vérifiées en ligne

- **Berkowitz 1982** : titre et support donnés de mémoire (rapport technique de Toronto). Crossref ne l'a pas.
- **Bertini 1882** : le carnet présente lui-même l'attribution comme une hypothèse non retrouvée.
- **Fagin 1974** : titre et actes (SIAM-AMS Proceedings 7) de mémoire. Ni Crossref ni DataCite.
- **Fortnow 1989** : thèse du MIT, titre de mémoire. Le DSpace du MIT était indisponible.
- **Deolalikar 2010** : le billet de Lipton confirme l'annonce et sa date. Je n'ai pas relevé le titre exact du manuscrit.

Quatre identifications reposent sur le contexte, car le carnet ne donne pas de titre. Les métadonnées ont
été vérifiées, mais le choix du travail reste à confirmer :
- Aaronson 2010 : billet « State of circuit lower bounds now slightly less humiliating » ;
- Dawar 2007 : Dawar et Richerby, CSL 2007 ;
- Dyer 2000 : « The complexity of counting graph homomorphisms », où il faudra vérifier le « lemme 3.2 » cité ;
- Guruswami 2022 : STOC 2022, matrices de Kikuchi.

## Erreurs de citation à corriger dans le carnet

1. `laboratoire/02_LITERATURE/acces-aux-travaux.md`, ligne « Riemann pour les courbes (Weil) ». Le lien Numdam
   `SB_1948-1951__1__53_0` est présenté comme l'exposé 1 de A. Weil. Selon la notice Numdam, c'est
   l'exposé no 9 de **Claude Chevalley**, du même titre, publié dans le volume de 1952. Ce travail est déjà au
   registre sous BIB-06998 (Chevalley 1952).
2. `laboratoire/02_LITERATURE/panorama-p-np/fondements-et-frontieres.md` cite « Bogdanov et Trevisan,
   2000–2006 ». La plus ancienne version retrouvée date du FOCS 2003. J'ai gardé « Bogdanov 2000 » comme clé
   supplémentaire, avec une remarque.
3. Au même endroit, `acces-aux-travaux.md` note que les pages de Berndt–Evans 1981 ne sont pas confirmées.
   D'après Crossref, il s'agit des pages 107–129 de Bull. AMS 5(2). C'est une correction à reporter, pas une faute.

## Ce qui m'a surpris

- **Les collisions de clés.** Le contrôle compte « Brakensiek 2026 » comme présente parce que le lot 1 a créé
  une ligne pour un autre travail de 2026 (Brakensiek, Ciardo, Guruswami, Potechin, Živný). La prépublication
  Hexagon *Approximate Coloring Is a Promise CSP* (2611.01095v1), centrale pour le cas nº 16, restait donc
  sans ligne. Je l'ai créée. Le contrôle par « Nom année » ne distingue pas deux travaux du même auteur la
  même année : un « présent » ne garantit pas que le bon travail soit au registre. Autre point : arXiv
  2611.01095 désigne un travail sans rapport.
- **Les noms composés coupés par le motif.** Oveis Gharan devient « Gharan 2020 », El Alaoui devient
  « Alaoui 2019 ». J'ai ajouté ces formes comme clés aux bonnes lignes : Karlin 2020 (lot 2) et Wein 2019.
- **Un doublon entre les lots 1 et 5 pour Fiorini et al.** Le lot 1 a une ligne de première clé « Fiorini 2011 »,
  le lot 5 une ligne de première clé « Fiorini 2015 ». Le titre est le même, mais l'import ne les fusionnera
  pas. Mon complément ajoute « Fiorini 2015 » à la ligne du lot 1. La direction devra garder une seule des
  deux lignes.
- **Les recoupements entre lots.** 47 des 125 citations par nom étaient déjà couvertes par les lots fondés
  sur les identifiants, car le même passage porte souvent un lien arXiv ou DOI. Il vaudrait mieux traiter
  les identifiants d'abord, puis seulement les noms restants.
