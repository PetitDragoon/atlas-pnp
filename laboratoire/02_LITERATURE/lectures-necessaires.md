# Les lectures dont le carnet a besoin · premier jet (2 décembre 2026)

## Questions et réponses

**Quels livres faut-il pour le travail sur les transformations ?** Ceux qui exposent un outil qui manque à un blocage du carnet, d'après la grille du schéma transportable (`schema-transportable/GRILLE.md`), et ceux qui documentent des transformations d'une branche à l'autre. L'ordre suit le nombre de blocages servis, puis l'accès libre, jamais une proximité supposée avec P contre NP.

**Faut-il acheter beaucoup ?** Probablement non. Plusieurs références sont publiées gratuitement par leurs auteurs. La colonne « Accès » sera remplie et vérifiée par une recherche ; tant qu'elle porte « à vérifier », rien n'est sûr.

## Déjà en main (dossier `bibliotheque/`, hors git ; voir son `INDEX.md`)

| Livre | Ce qu'il apporte | À ficher en premier |
|---|---|---|
| Wigderson, *Mathematics and Computation* (2019) | les ponts entre la complexité et les autres branches | ch. 13 en entier (ponts avec dix branches), puis ch. 5 (circuits, preuves naturelles), 6 (complexité des preuves), 12 (complexité arithmétique, VP et VNP, circuits multilinéaires), 4.3 (dichotomie des contraintes), 8.8 (structure contre pseudo-aléa) |
| Gowers et al. (dir.), *The Princeton Companion to Mathematics* (2008) | toutes les branches, avec des récits de résolution | V.24 (P contre NP), IV.20 (complexité), V.35 (conjectures de Weil), V.26 et III.80 (Riemann), V.25 et III.78 (Poincaré, flot de Ricci), IV.9 (représentations), III.27 et IV.11 (Fourier, analyse harmonique) |
| Aleksandrov, Kolmogorov, Lavrentiev (dir.), *Mathematics: Its Content, Methods and Meaning* (1963-1969) | les méthodes de chaque branche, à un niveau accessible ; aucune complexité | arrière-plan ; aide à nommer les sphères d'accueil |

## À chercher, par outil manquant

| Outil | Blocages ou cycle servis | Ouvrage candidat | Accès |
|---|---|---|---|
| Analyse de Fourier sur le cube, influences | cycle 82 ; point d'appui, longueur 49, somme signée | O'Donnell, *Analysis of Boolean Functions* (2014) | [PDF de l'auteur](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf) (lien lu sur la [page de l'auteur](https://www.cs.cmu.edu/~odonnell/) ; même texte sur [arXiv 2105.10386](https://arxiv.org/abs/2105.10386)) ; gratuit ; vérifié : Cambridge University Press, 2014, ISBN 9781107038325 (relié, d'après la page de l'éditeur) ; le fichier PDF lui-même n'a pas été ouvert |
| Barrières, circuits, comptage inductif | toute longueur, témoin par oracle, magnification | Arora et Barak, *Computational Complexity: A Modern Approach* (2009) | [page du livre](https://theory.cs.princeton.edu/complexity/) avec brouillon PDF ; gratuit (brouillon seulement) ; vérifié : Cambridge University Press, ISBN 9780521424264 (année 2009 non écrite sur la page) |
| Circuits monotones et non monotones | indiscernables, magnification | Jukna, *Boolean Function Complexity* (2012) | [page de l'auteur](https://web.vu.lt/mif/s.jukna/boolean/index.html) ; payant (Springer, ISBN 978-3-642-24507-7, prix non affiché) ; vérifié : la page offre en libre le chapitre 1, le chapitre 9 (circuits monotones) et une ancienne version du texte (« Early draft », `bool-V7.pdf`, 587 p., contre 617 p. pour le livre) ; la version courante demande un courriel à l'auteur. La page renvoie aussi à la tentative de N. Blum ([arXiv 1708.03486](https://arxiv.org/abs/1708.03486) : la v1 de 2017, qui annonçait P ≠ NP, est fausse ; la v3 de 2020 est un autre article, sur les limites de la méthode d'approximation) et à [une note sur la fonction de Tardos](https://web.vu.lt/mif/s.jukna/boolean/tardos.html), qui réfute cette tentative ; vérifié le 2 décembre 2026 |
| Complexité des preuves, Tseitin, sommes de carrés, pivot de Gauss | indiscernables, recouvrements | Krajíček, *Proof Complexity* (Cambridge University Press, 2019, ISBN 9781108416849) | [page de l'éditeur](https://www.cambridge.org/core/books/proof-complexity/80BDF46F373753B475550D04F58098A3) ; payant (171,56 € affiché) ; vérifié |
| Circuits arithmétiques, multilinéaires | partie multilinéaire | Saptharishi, *A survey of known lower bounds in arithmetic circuits* (dépôt public, README du 31 mars 2015, mis à jour depuis) | [dépôt GitHub](https://github.com/dasarpmar/lowerbounds-survey) ; gratuit (licence CC BY-NC-SA 4.0) ; vérifié pour le dépôt et sa licence ; PDF compilé dans les versions publiées du dépôt : [v9.0.3, 10 juillet 2021](https://github.com/dasarpmar/lowerbounds-survey/releases/tag/v9.0.3), fichier `main.pdf` ; les envois suivants ne changent qu'une citation et un correctif de 2026. Copie locale dans `bibliotheque/04-circuits-arithmetiques/`, hors git, le 2 décembre 2026 |
| Crible de Selberg, problème de parité, formule explicite | recouvrements, somme signée | Friedlander et Iwaniec, *Opera de Cribro* ; Iwaniec et Kowalski, *Analytic Number Theory* | [AMS, Opera de Cribro](https://www.ams.org/coll-57) (Colloquium Publications 57, 2010, ISBN 978-0-8218-4970-5) et [AMS, Analytic Number Theory](https://bookstore.ams.org/COLL/53) (Colloquium Publications 53, 2004, ISBN 0-8218-3633-1) ; payants (brochure *Opera de Cribro* : 99 $ d'après une recherche) ; non vérifié : les pages de l'AMS refusent l'accès automatique (403), identifiants et prix lus dans des fiches de libraires |
| Méthode de Stepanov | partie multilinéaire, somme signée ; preuve de Riemann | Schmidt, *Equations over Finite Fields: An Elementary Approach* (1976) | [Springer, LNM 536](https://link.springer.com/10.1007/BFb0080437) (ISBN 978-3-540-07855-5) ; payant ; non vérifié : la page Springer renvoie vers une connexion, prix non vu |
| Correspondance thêta, représentation de Weil | partie multilinéaire ; preuve de Riemann | Bump, *Automorphic Forms and Representations* (Cambridge University Press, 1997, ISBN 9780521658188 en broché) ; notes de cours libres sur la correspondance thêta | [page de l'éditeur](https://www.cambridge.org/core_title/gb/121063) ; payant ; non vérifié : page de l'éditeur en erreur 403, ISBN lu dans la copie des mentions légales de Cambridge et des fiches de libraires |
| Problèmes à promesse, polymorphismes | cycle 82 ; point d'appui | survol de Krokhin et Opršal (arXiv 2208.13538, déjà lu par le carnet) | [arXiv 2208.13538](https://arxiv.org/abs/2208.13538) ; gratuit ; vérifié : « An invitation to the promise constraint satisfaction problem », 29 août 2022 |
| Bornes sur l'influence totale des polymorphismes ; suites de fonctions équilibrées d'influence non bornée | cycle 82, conjecture C2 (C-485) | recherche faite le 3 décembre 2026 : [dossier C2](C2-influence-sources.md), 33 travaux. Candidats : Bhangale, Khot, Liu et Minzer (arXiv 2411.15136) pour (H1) ; Dinur, Friedgut et Regev (GAFA 2008) pour les juntes approchées d'ensembles indépendants ; KKL, Bourgain–Kalai et Kelman et al. pour un test de contre-exemple par symétrie transitive. Manque encore : une borne uniforme d'influence pour une classe non monotone définie par une relation ; une junte approchée pour hypergraphes à corrélation parfaite | voir le dossier (accès par source) |
| Flot de Ricci et Poincaré | transformations d'une branche à l'autre | Morgan et Tian, *Ricci Flow and the Poincaré Conjecture* (2007) | [PDF du Clay Mathematics Institute](https://www.claymath.org/wp-content/uploads/2022/03/Ricci-pdf.pdf) (lien lu sur la [page du Clay](https://www.claymath.org/resource/ricci-flow-and-the-poincare-conjecture/)) et [arXiv math/0607607](https://arxiv.org/abs/math/0607607) (493 pages, version de mars 2007) ; gratuit ; vérifié : Clay Mathematics Monographs 3, AMS, 2007, ISBN 978-0-8218-4328-4 (relié) ; le PDF du Clay n'a pas été ouvert |

Les ouvrages candidats sont tirés de la mémoire de la direction : la recherche doit confirmer qu'ils existent sous ce titre, et en proposer de meilleurs s'il y en a.

## Propositions de la recherche

Meilleurs choix trouvés, tous gratuits. Chaque lien a été ouvert, sauf mention contraire.

- **Complexité des preuves, sommes de carrés, Sherali-Adams** : Fleming, Kothari et Pitassi, *Semialgebraic Proofs and Efficient Algorithm Design* (Foundations and Trends in TCS 14, 2019), [ECCC TR19-106](https://eccc.weizmann.ac.il/report/2019/106/) ; téléchargement libre, licence non affichée. Ne traite pas Tseitin ni la résolution : pour ceux-là, les notes de cours de Jakob Nordström, [cours DD2442 (KTH, automne 2016)](https://www.csc.kth.se/utbildning/kth/kurser/DD2442/semteo16/), page ouverte le 2 décembre 2026 : chaque leçon a ses notes en PDF. Pour Tseitin et la résolution : le [chapitre 4 de la thèse de Nordström](https://www.csc.kth.se/utbildning/kth/kurser/DD2442/semteo16/Ch4PlusRefs.pdf) (« Proof Complexity and Resolution », 0,8 Mo), la leçon 3 sur la borne de Tseitin ([notes rédigées](https://www.csc.kth.se/utbildning/kth/kurser/DD2442/semteo16/scribenotes/ScribeNotesLec03.pdf), 0,9 Mo ; [notes manuscrites](https://www.csc.kth.se/utbildning/kth/kurser/DD2442/semteo16/lecturenotes/NotesLec03.pdf), 20 Mo) et la leçon 21 sur Tseitin en Frege de profondeur bornée ([notes manuscrites](https://www.csc.kth.se/utbildning/kth/kurser/DD2442/semteo16/lecturenotes/NotesLec21.pdf), 11 Mo). Synthèse plus récente : S. Buss et J. Nordström, « Proof Complexity and SAT Solving », *Handbook of Satisfiability*, 2ᵉ éd., IOS Press, 2021, [PDF sur la page de Nordström](https://www.jakobnordstrom.se/docs/publications/ProofComplexityChapter.pdf) (0,7 Mo). Liens vérifiés le 2 décembre 2026, contenu non lu.
- **Circuits arithmétiques, partie multilinéaire** : Shpilka et Yehudayoff, *Arithmetic Circuits: A Survey of Recent Results and Open Questions* (Foundations and Trends in TCS, 2010), [PDF](https://www.cse.iitk.ac.in/users/nitin/courses/CS748-2024-25-I/pdfs/survey-SY10.pdf) ; la table des matières contient « Multilinear Circuits and Formulas » ; l'éditeur et la licence n'ont pas été vérifiés. Plus récent : Saptharishi, [Recent Progress on Arithmetic Circuit Lower Bounds](https://www.tcs.tifr.res.in/~ramprasad/assets/pubs/lowerbounds_beatcs.pdf) (fichier récupéré, titre d'après la recherche).
- **Crible** : Heath-Brown, [Lectures on sieves](https://arxiv.org/abs/math/0209360) (arXiv, 2002, notes de cours de Bonn) ; Kowalski, [Sieve in discrete groups, especially sparse](https://arxiv.org/abs/1207.7051) (titre lu dans une recherche, page non ouverte). À essayer avant d'acheter *Opera de Cribro*.
- **Méthode de Stepanov** : Kopparty, « The Weil bounds », [notes du cours Topics in Finite Fields](https://sites.math.rutgers.edu/~sk1233/courses/finitefields-F13/weil.pdf) (Rutgers, 2013 ; fichier récupéré, contenu non relu : d'après la recherche, deux preuves élémentaires, dont celle de Stepanov) ; Kedlaya, [chapitre 5 de ses notes *Weil cohomology in practice*](https://kskedlaya.org/weil-cohom/chapter-5.html) (cours du 14 octobre 2019, « Two approaches to RH for curves » : méthode de Bombieri-Stepanov, puis seconde preuve de Weil ; page ouverte le 2 décembre 2026). Ces notes n'existent qu'en pages web : le site n'offre pas de PDF. Pour une copie locale, imprimer la page en PDF depuis le navigateur. Remplacent Schmidt en première lecture.
- **Correspondance thêta** : Kudla, [Notes on the local theta correspondence](https://www.math.utoronto.ca/~skudla/castle.pdf) (1996, notes non publiées, fichier récupéré, titre d'après la recherche ; traite le cas local, pas le cas global ni Siegel-Weil). Plus récent : [Lectures on local theta correspondence](https://arxiv.org/abs/2511.07849) (titre d'après une recherche, page non ouverte).


## Ajouts du 3 décembre 2026 (soir) : lectures restées en résumé pendant les barrières retournées et les seize fiches de résolution

Textes premiers que les agents n'ont pu lire qu'en source secondaire ou en résumé (accès refusé, payant ou non tenté). Ils servent le [filtre des barrières](barrieres-retournees.md) et la grammaire des transformations. Accès à vérifier avant tout achat.

| Travail | Pourquoi | Ce qui a été lu à la place |
|---|---|---|
| Baker, Gill et Solovay 1975 | énoncé exact de la relativisation, monde témoin | Fortnow 1994, Aaronson et Wigderson 2009, Arora et Barak (brouillon), Wigderson 2019 |
| Razborov et Rudich 1997 | hypothèses exactes des preuves naturelles (largeur, constructivité, utilité) | mêmes sources secondaires |
| Impagliazzo, Kabanets et Kolokolova 2009 | approche axiomatique de l'algébrisation | résumé |
| Williams 2016 et Chow 2011 | constructivité inévitable contre NEXP ; propriétés presque naturelles | résumés |
| Selberg 1949 ; Furstenberg 1977 ; Gowers 2001 | textes premiers de trois fiches de résolution | Erdős 1949, Tao, Green, recensions zbMATH |
| Lovász 1978 (archive ouverte, refus de lecture automatique) | fiche Kneser par Borsuk–Ulam | Ziegler, Matoušek et Ziegler, recension |
| Dinur 2007 ; Laumon 1987 ; Ben-Or 1983 ; Ben-Sasson et Wigderson 2001 | textes premiers de quatre fiches | manuels (Arora et Barak, Krajíček, Jukna), Kedlaya |

## Ajouts du 4 décembre 2026 (test des corbeaux)

- **Harper 1964, Bernstein 1967, Hart 1976** : l'inégalité isopérimétrique des arêtes du cube. C'est l'ingrédient décisif du corbeau de la longueur 49 ; le juge l'a ajouté de mémoire, et aucune des trois sources n'est dans la bibliothèque. À lire avant tout cycle sur cette piste.
- **Filmus 2024 (« Hitting »), Iwama 1989, Fleming 2022, Linial 1990** : antériorité et limites du corbeau des recouvrements (contrôle du 4 décembre). Le découpage en sous-cubes est un système publié ; la question ouverte du blocage est la version approchée Q_d < 1 sur le cercle, où Fleming 2022 est le plus proche. À lire avant tout cycle sur le blocage 5.
- **Blocages sans corbeau** (seuil de magnification, somme signée, toute longueur, indiscernables, partie multilinéaire, témoin par oracle) : les 41 sources du catalogue ne livrent rien à cette méthode. Leurs manques précis sont dans `memoire/evaluation/2026-12-03-corbeaux/manques.json`. Prochaine étape adaptative : chercher, pour chacun, les branches où l'ingrédient a pu être levé, et cataloguer en priorité ces sources.

## Ajouts du 4 décembre 2026 (bilan du cycle 84)

- **Ingrédient qui manque au blocage de la longueur 49, après le cycle 84** : un majorant de la masse réellement rejetée r_Q + r_K par les deux règles (coefficients de degrés 2 et 3 de la forme normale algébrique) sous la loi uniforme sur Eₘ, ou un minorant de la constante de domination κ. Branches à fouiller : distribution des coefficients de la forme normale algébrique (ou de Fourier) des fonctions calculées par de petits circuits ; pseudo-aléa contre les tests de degré borné ; Chow 2011 en entier (preuves presque naturelles), où le même mécanisme de croissance sert.
- **Plünnecke–Ruzsa (Petridis 2012 ; Tao 2006)** : l'outil de la seconde preuve du cycle 84. `[Inférence]` Mathlib a un dossier de combinatoire additive (Cauchy–Davenport y figure, d'après un fichier de pequalnp) ; vérifier si Plünnecke–Ruzsa y est, avant toute formalisation au niveau 4.
- **Circuits à négations limitées** (veille pequalnp du 4 décembre, lemme L115547) : retrouver la littérature publiée sur le nombre de portes NON nécessaires pour la clique, pour situer le lemme (antériorité) avant d'en faire une fiche de méthode.

## Ajouts du 4 décembre 2026 (bilan du cycle 85)

- **Ingrédient qui manque, nommé par le cycle 85** : un énoncé propre aux circuits sur la boule Eₘ, au régime n³ ≪ m ≪ 2ⁿ/n. Soit la stabilité de Eₘ par addition d'une forme aléatoire de degrés 2 et 3 (M1 : η₂₃(Eₘ) → 1), soit la proportion des fonctions qui dépendent de toutes leurs variables (M2 : ρₙ = o(1/n)). Le cardinal, l'isopérimétrie et les symétries sont démontrés insuffisants (C-490). Chercher dans toutes les branches où une telle stabilité a pu être établie.
- **Dénombrements fins de l'école russe** (Lupanov, Nechiporuk, Lozhkin, Red'kin, Chashkin) : fonctions de complexité exactement s, fonctions qui dépendent essentiellement de toutes leurs variables. Proposé par le bibliothécaire du cycle 85 ; aucune source vérifiée.
- **Modèles quotients des arbres ET/OU** (Genitrini et Mailler 2015, Kozik 2008, Chauvin 2004) : le plus proche de « chaque fonction comptée une fois », mais sur des arbres, pas sur des DAG à partage. Lire pour voir si la technique se transporte aux DAG.
- **Brodsky 2008, texte complet** : la constante absolue du corollaire 3, si une reprise veut un premier n explicite pour la loi μ_T (hors sujet pour ν, mais utile au contrôle).
- **Multiplicité des circuits minimaux** (hypothèse H_rep de l'explorateur C) et **recâblage par permutation des types de portes** : aucune source connue ; chercher en synthèse logique (dénombrement des circuits optimaux, Knuth 2011, § 7.1.2) et en combinatoire analytique.
- **Pseudo-aléa statistique des vues locales** : Razborov 1997, Santhanam 2020b (lois pseudo-aléatoires à support de petite complexité), pour situer un éventuel écart persistant du profil face à la barrière des preuves naturelles.

## Ajouts du 6 décembre 2026 (bilan du cycle 86)

- **Ingrédient qui manque, nommé par le cycle 86** : la loi de la densité de F sur la sphère de rayon 3, dens_{S₃(0)}(F), sous l'uniforme ν des fonctions distinctes de complexité ≤ m (conjecture H, C-493). Si une fonction typique est déséquilibrée, Δₙ → 1 et η₂₃(Eₘ) → 0 ; sinon la question revient à la stabilité η₂₃ (C-490). Chercher dans toutes les branches où l'on a établi la loi d'une statistique locale sous l'uniforme d'objets **distincts** et non sous une loi de descriptions : graphes non étiquetés contre étiquetés, modèle planté contre aléatoire (Achlioptas 2008, Bapst 2017), contiguïté (Janson 1995).
- **Théorème des quasi-puissances (Hwang 1998 ; Flajolet 2009, chapitre IX)** et **Drmota 2009** : théorème central limite de log r sur la tranche de lecture unique, que les trois explorateurs prolongent au régime m comme une inférence. Lire avant tout cycle qui voudrait Λ → 1 au niveau m.
- **Kuznetsov 1958 et Golumbic 2011** : unicité de la forme canonique des fonctions de lecture unique, admise par B et contrôlée à N ≤ 5 par C. Le texte premier n'est pas lu ; volume et pages à vérifier.
- **Lee 2019 ; Chamon 2025** : cités par le bibliothécaire du cycle 86 pour les chaînes de recâblage et la mesure sur les descriptions ; non lus.
- **Références de l'explorateur C données de mémoire** (Hayes 1975, Gurvich 1977, Karchmer 1993, Hwang 1998, Valiant 1984) : importées le 6 décembre avec la mention « à vérifier ».

## Ajouts du 6 décembre 2026 (route « Montrer qu'une réfutation est longue », cadrage)

- **Ingrédient qui manque, nommé par le cadrage de la route des preuves** : une borne uniforme en le niveau du système (profondeur, degré, type de ligne). Une famille sans preuve Frege courte connue est aussi nécessaire : les familles déjà bornées en profondeur bornée (tiroirs, Tseitin, Kneser–Lovász) ont des preuves Frege courtes et restent sous le seuil exp(n^{ω(1/d)}). [Fiche de cadrage](../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md)
- **Seuil de profondeur** : Filmus, Pitassi et Santhanam 2011 (texte complet), Håstad et Risse 2025 (exposant exact de la version finale), Davis et Robere 2026.
- **Générateurs de complexité des preuves (transformation T2)** : Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004 ; Razborov 2015 ; Khaniki 2022 ; Pich et Santhanam 2019. Ces quatre travaux sont à ficher avant tout cycle sur T2 ; Krajíček 2019, chapitre 19, est déjà dans la bibliothèque.
- **Structures pseudofinies et forcing (transformation T1)** : Krajíček 2011 ; Krajíček 2019, chapitre 20 (dans la bibliothèque, lemmes 20.1.6 et 20.2.3). Complété le 7 décembre 2026 par le [cadrage T1](../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md), à lire avant d'ouvrir le cycle : Riis 2026 (arXiv:2611.07280, sections 1 et 11, version HTML) ; Krajíček 2000 (énoncé du critère d'Euler, payant) ; Máté 1990 (reformulation de NP contre coNP par la 3-coloration, payant) ; Simons et al. 2016 (indice des Mycielski généralisés).
- **Ingrédient qui manque au cycle T1 (CYC-0091, confrontation du 8 décembre 2026)** : des designs de degré croissant en caractéristique impaire pour la 3-coloration des G_{k,r}, c'est-à-dire des mesures signées cohérentes sur 𝔽_p qui ne voient pas la torsion d'ordre 2 du plan projectif en dessous d'un degré c·g, où g est la maille impaire. Branches à fouiller : degré de Tseitin modulo 2 en caractéristique impaire en fonction de la largeur du graphe, réductions de bas degré vers la 3-coloration, cohérence cohomologique en CSP, faisceaux et contextualité à valeurs dans un anneau, fonctions de hauteur sur les surfaces non orientables. Recherche confiée au bibliothécaire le 8 décembre ; dossier attendu : `CYC-0091-ingredient-designs.md`. [Confrontation](../03_EXPLORATION/CYC-0091-confrontation.md)
- **Après la clôture du cycle T1 (CYC-0091, 8 décembre 2026)** : l'ingrédient se précise en L_𝒫(d), relever les pas en couleurs de façon cohérente à toute distance ([fiche de blocage](../../fiches/2026-12-08-blocage-relever-les-pas-vers-les-couleurs.md)). Branche nouvelle, les processus finiment dépendants : Holroyd et Liggett 2016 (lue en partie par la route des preuves : ne tranche pas le cas signé ; lire la fin du texte, au-delà de la proposition 10), Holroyd, Hutchcroft et Levy 2018 (cycles finis), Holroyd 2023 (symétrisation) ; Holroyd, Schramm et Wilson 2017 est déjà lu par la route des preuves (sections 7 et 8).
- **Degré de la 3-coloration (transformation T3)** : Romero et Tunçel 2022 (preuve complète, pour voir si « voisinages forêts » peut devenir « voisinages biparts ») ; Conneryd et ses coauteurs, 2023 (idée nouvelle pour les grandes mailles) ; résultats expérimentaux de De Loera, Lee, Margulies et Onn sur les graphes de Mycielski ; Stiebitz 1985 (notice à contrôler).

## Ajouts du 6 décembre 2026 (route « Recombiner les blocs SAT à états partagés », bilan du lead)

Pièce : [fiche de blocage de la route](../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-06-route-blocs.csv`.

- **Ingrédient qui manque, nommé par le bilan de la route des blocs** : un écart démontré entre « résumer chaque bloc par sa frontière puis recoller » et le traitement direct du fichier. Sous cette forme il est exclu ou déjà publié. Sous la forme « rang d'un produit de clauses inférieur au produit des rangs », il est vérifié par sondage pour les clauses à deux littéraux et ouvert pour trois. Chercher dans toutes les branches où l'on borne le nombre de termes simples d'un produit tensoriel : rang de stabilisateur, rang tensoriel et rang de bord, sommes de caractères sur les corps finis.
- **À lire avant tout cycle sur la porte** : Laakkonen 2022b, mémoire d'Oxford « Graphical Stabilizer Decompositions For Counting Problems » (non lu, PDF seulement : téléchargement à autoriser ; peut contenir le résultat). Puis Bravyi 2016 et Qassim 2021 en entier (mécanisme du gain sur un produit), Bravyi 2019 (étendue, ce que le rang approché ne donne pas), Peleg 2022 et Lovitz 2022 (bornes inférieures de rang exact).
- **Somme d'une phase quadratique sur F₂** : Ehrenfeucht 1990 en entier, pour l'énoncé exact de la coupure entre degré deux (polynomial) et degré trois (#P-complet), donnée de mémoire dans la fiche.
- **Le problème mixte lui-même** : Arvind 2021 (SAT dans un sous-espace, décision, autre paramètre) ; Jain 2026 (comptage en nombre de clauses, bornes sous SETH) ; Laakkonen 2022 (comptage par calcul graphique, sans parités).
- **Antériorité du schéma de la route** : Ganian 2017 et Ganian 2016 en entier (largeur arborescente de porte dérobée, archipels ; fin des deux articles non lue) ; Gaspers 2017 ; Cooper 2017 (classes hybrides ; la propriété du triangle brisé y est à vérifier).
- **Mesure des états à une coupure et bornes inférieures** : Sæther 2015 (ps-largeur) ; Amarilli 2020, Bova 2016, Pipatsrisawat 2010 et Beame 2015 (représentations structurées et communication ; forme exacte de la borne par le rang non relue).
- **Notations compactes des relations** : Baker et Pixley 1975, Jeavons 1998 et Berman 2010 (énoncés donnés de mémoire) ; Creignou 2008 pour la liste des classes booléennes à quasi-unanimité ; Lagerkvist 2017 pour les plongements de Mal'tsev, seule ouverture relevée côté langage.
- **Recollement sans projection** : Forney 2001, Kashyap 2009 et Wiberg 1995 (réalisations d'un code sur un graphe, borne en racine carrée pour un cycle, énoncé non relu).
- **Où s'arrête le recollement par cohomologie** : Lichter 2025 en entier ; Ó Conghaile 2022 ; Gkantzounis 2026.
- **Deux occurrences par variable** : Feder 2001, Dalmau 2003 et Kazda 2019, pour situer la famille des arbres de la fiche 65.

## Ajouts du 7 décembre 2026 (test de la conjecture H)

- **Ingrédient qui manque, nommé par le test** : un échantillonneur de la loi uniforme des fonctions de complexité **exacte** k pour n = 7 à 10. Les proxys par réduction locale laissent passer 63 à 71 % de circuits non minimaux, et ils biaisent vers le déséquilibre. La repondération par r suffit sur des circuits vraiment minimaux.
- **Synthèse exacte par satisfiabilité (Kojevnikov 2009 ; Haaswijk 2020 ; Knuth 2011, § 7.1.2)** : certifier la minimalité d'un circuit tiré, et savoir jusqu'à quelle taille c'est faisable. À lire avant de reprendre le test ; références données de mémoire, à vérifier.
- **Échantillonner l'uniforme sur des objets distincts quand on ne sait tirer que des descriptions** : chercher dans toutes les branches, par exemple les graphes non étiquetés par rapport aux étiquetés, les échantillonneurs de Boltzmann sur des classes quotients, ou la méthode de rejet par le nombre de représentants. C'est le même ingrédient que M2 du cycle 85, vu du côté expérimental.

## Ajouts du 7 décembre 2026 (route « Accélérer 3-SAT », cadrage)

Pièce : [fiche de blocage de la route](../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-07-route-3sat.csv`. Dossiers des quatre bibliothécaires dans `route-3sat-2026-12-07/`.

- **Ingrédient qui manque, nommé par le cadrage de la route 3-SAT** : un schéma de comptage dont l'exposant soit d'ordre log n sur les 3-CNF expansives. Dans la voie par interpolation du manuscrit d'octobre, deux contraintes tiennent l'exposant à n/√log n : le degré R de la déformation doit dépasser l'écart-type √Q d'une loi binomiale à Q épreuves, et le nombre Q de points est plafonné à l'ordre de log n parce que les r^{2Q} étiquettes doivent toutes être peuplées. Chercher dans toutes les branches où l'on sait rendre une statistique plus concentrée qu'une binomiale, ou imiter une alternance de signes à degré plus bas : schémas d'association à peu de distances, codes et designs (Delsarte), théorie de l'approximation, codage d'index, rigidité matricielle.
- **À lire avant tout cycle sur les mesures partagées** : Dias 2026 en entier (l'annexe C n'est pas lue ; section 9 pour la borne d'absorption à une ligne de mesure) ; Majdoddin 2026 en entier (sections 4 et 5 non lues) ; le manuscrit d'OpenAI ligne à ligne pour l'équation des trois coûts et les lemmes de paramètres, lus jusqu'ici à travers un résumeur.
- **Minrang et codage d'index** : Bar-Yossef 2011 et Haemers 1979 (définitions exactes, données de mémoire) ; Lubetzky 2009, Alon 2008c et Blasiak 2013 (écarts entre codes linéaires scalaires, vectoriels et non linéaires) ; Golovnev 2018 (graphes aléatoires) ; Golovnev 2021, Haviv 2019 et Haviv 2018b (graphes de type Kneser) ; Codenotti 2000 (rang minimal à support prescrit).
- **Rigidité et interpolation des signes** : Alman 2017 (antécédent cité par le manuscrit), Dvir 2019, Dvir 2020, Alman 2021, Kivva 2021, Alman 2025, Alman 2026 ; Smolensky 1987 pour l'argument de dimension sur la parité.
- **Isopérimétrie de Hamming** : Harper 1966 et Marton 1996, énoncés exacts ; ils bornent ce que l'argument d'indépendance peut donner.
- **Zéros et comptage approché (piste fermée pour la décision, à garder en veille)** : Barvinok 2016, chapitre 2 (dépendance du nombre de coefficients en l'épaisseur de la bande, connue par une synthèse secondaire) ; Barvinok 2017 ; Barvinok 2019 ; Patel 2017 ; Liu 2026b (texte non lu ; énoncé exact de la difficulté) ; Bezáková 2016 (constante lue par citation) ; Liu 2026 pour les zéros des k-CNF.
- **Tenseurs et rang de bord** : Christandl 2020 (dimension de lien de bord, exemples vus par extraits) ; Austrin 2017 (modèle et planchers) ; Bini 1980 et le chapitre 15 de Bürgisser, Clausen et Shokrollahi 1997 (énoncé exact du passage de la dégénérescence à l'exact) ; Efremenko 2018 et Garg 2019 (barrières des méthodes de rang) ; Chen 2026 (réfutation de la conjecture de la couverture d'ensembles).
- **Exposés simplifiés, en PDF seulement** : O'Donnell 2026 et Kintali 2026. Téléchargement à autoriser ; ils peuvent contenir une autre lecture de la construction des mesures.

## Ajouts du 7 décembre 2026 (route « Recombiner les blocs », après lecture du mémoire de Laakkonen)

Corrige la ligne « À lire avant tout cycle sur la porte » des ajouts du 6 décembre pour cette route. Pièce : [section « Suite » de la fiche de blocage](../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-07-route-blocs-complement.csv`.

- **Laakkonen 2022b, lu en partie** (téléchargement autorisé par l'auteur du carnet ; copie dans `bibliotheque/11-information-quantique-et-tenseurs/`) : le gain en largeur deux est déjà publié (deux clauses binaires en trois termes, trois en cinq, #2SAT en 2^(0,7740 m)). Restent à lire les chapitres 1 à 5, et les diagrammes sur l'image, que l'extraction de texte ne rend pas.
- **Ingrédient qui manque après cette lecture** : une écriture de deux clauses à trois littéraux en moins de quatre termes stabilisateurs, ou la preuve qu'il en faut quatre. Chercher dans la simulation classique des portes à plusieurs contrôles (Toffoli, CCZ).
- **À lire avant tout cycle sur cette question** : Koch 2023 en entier (sections 3 à 5 et annexes non lues ; tenseur « étoile » égal au tenseur de la clause binaire, portes à plusieurs contrôles) ; Codsi 2022 (non lu, accès à vérifier) ; Kissinger 2022 en entier.

## Ajouts du 7 décembre 2026 (route « Importer une séparation algébrique », bilan du cycle 88)

Pièce : [fiche du cycle 88](../../fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md). Notices nouvelles dans `memoire/bibliographie-a-integrer/2026-12-07-route-algebrique-cyc88.csv`.

- **Ingrédient qui manque, nommé par le cycle 88** : une conversion « circuit juste sur le cube → circuit de défaut de repliement nul » propre à f_n, de coût ≤ 2^(n^σ), ou un traitement par lots de r évaluations booléennes d'un circuit de taille M en Õ(rn). Sans l'un ou l'autre, la branche de rejeu d'OpenAI ne s'applique pas aux circuits booléens arithmétisés (C-498). Chercher dans toutes les branches où un objet formel a été remplacé par ses valeurs sans perte de coût : multilinéarisation et repliement en complexité algébrique, mais aussi évaluation d'extensions de faible degré (PCP, sommes de contrôle), interpolation creuse, et « batch evaluation » des circuits.
- **À lire en entier avant de reprendre la voie** : Hrubeš 2016 (ECCC TR15-067 ; perte exacte de la multilinéarisation en fonction de la borne de VNP, et si elle dit quelque chose d'une conversion vers un circuit de défaut nul plutôt que vers le représentant multilinéaire) ; Forbes, Kumar et Saptharishi 2016 (mesure d'évaluation décalée, lemme 4.3, seul gabarit de borne fonctionnelle) ; Grigoriev et Razborov 2000 (bornes dans l'algèbre des fonctions 𝔽_q^N → 𝔽_q).
- **Pour Q4 (C-497)** : la classe des parties set-multilinéaires de VP. Chercher les résultats sur l'extraction de composantes set-multilinéaires (Raz 2013 et Limaye, Srinivasan et Tavenas 2021 pour la set-multilinéarisation à petit degré ; le critère de Valiant 1979 pour les coefficients) et sur l'extraction de coefficients avec des variables témoins liées à une partition. Une construction de f_n dans cette classe mettrait en défaut la lecture de la l. 743 ou le § 6 d'OpenAI.
- **Pour C-496 (caractéristique fixe)** : relire les §§ 4–5 d'OpenAI en caractéristique p fixe (déformation et résidus avec l'identité de Frobenius), et les budgets du lot (l. 754, 863–864, 1072–1078) pour fixer la classe de degré couverte.

## Ajout du 7 décembre 2026 (route « Recombiner les blocs », après lecture du mémoire de Codsi)

- **Codsi 2022, lu en partie** (téléchargement autorisé ; copie dans `bibliotheque/11-information-quantique-et-tenseurs/codsi-2022/`) : il porte sur les circuits de Clifford et de portes T et ne traite ni la clause binaire ni la clause ternaire. L'antériorité du cas ternaire n'est couverte par aucune des trois sources lues (Laakkonen 2022b, Koch 2023 en partie, Codsi 2022). Reste à lire pour clore : sections 3.3 à 6 et annexes de Koch 2023.

## Route des preuves · cycle 87 (7 décembre 2026) : un design de degré croissant sur ℚ

Blocage : le degré de réfutation de la 3-coloration des G_{k,r} vaut 3 sur 𝔽₂ ; sur ℚ, 5 ≤ degré ≤ min(2k + 4, r + 5). Il manque un design de degré croissant à dénominateurs pairs (lemme L(d), [fiche](../../fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md)).

- Li, Lowenstein et Omar 2016 (arXiv:1503.04680) : critère exact du degré 1 sur GF(2) ; à lire en entier (PDF, accord de l'auteur requis) pour fixer l'antériorité sur 𝔽₂.
- Grigoriev 2001 et Buss, Grigoriev, Impagliazzo et Pitassi 2001 : pseudo-distributions et designs pour Tseitin modulo p, modèle d'une fonctionnelle qui dépend de la caractéristique.
- Designs du principe de comptage modulo q (Buss et coauteurs) : construction de designs à dénominateurs imposés.
- Modèle de Potts antiferromagnétique à 3 états sur les surfaces non orientables (zéros de la fonction de partition) : source possible de l'annulation de signe globale que le design doit reproduire. Branche hors complexité, à chercher.
- Simons 2016 (arXiv:1601.04642) et Tardif 2001 : graphe exponentiel K₃^H et certificats linéaires sur ℤ ; à relire pour une version de degré.

## Ajouts du 7 décembre 2026 (bilan du cycle 89)

Pièce : [fiche du cycle](../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-07-cyc89-*.csv`.

- **Ingrédient qui manque, nommé par le cycle 89** : une anticoncentration pour la loi uniforme sur un ensemble d'horaires K ⊂ [r]^Q équilibré en chaque position (r ≥ 3) : une fonction lipschitzienne sur K dont les écarts dépassent R avec probabilité au moins e^{−κR²/Q}, pour R entre √Q et une fraction de Q (C-510). L'équilibre ne contrôle que les marges d'ordre un, donc la variance, pas les queues. Chercher dans toutes les branches où l'on minore un « diamètre observable » ou une isopérimétrie inverse : concentration de la mesure et ses réciproques, inégalités de Sobolev logarithmiques sur les tranches et multitranches (Filmus 2022), codes à peu de poids et designs (Delsarte), théorie des petites déviations.
- **À lire avant de conclure sur la nouveauté de l'encadrement du rang (PDF seulement, téléchargement à autoriser)** : O'Donnell 2026 et Kintali 2026 (exposés simplifiés) ; Majdoddin 2026, sections 4.3 à 5 ; Bar-Yossef 2011, texte original (borne du sous-graphe acyclique, lue jusqu'ici à travers Golovnev 2018).
- **Énoncés cités sans être relus** : McDiarmid 1989 (plafond des ensembles indépendants) ; Marton 1996 et Harper 1966 (forme isopérimétrique) ; Plotkin 1960 (limite de la construction par codes en caractéristique 2) ; Haemers 1978 ou Haemers 1979, référence à trancher.
- **Questions finies laissées ouvertes** : c(3, 2, 2), qui vaut 8 ou 9 (un outil de borne inférieure au-delà du plus grand ensemble acyclique : rang de Haemers, dualité) ; la constante de l'exposant de ln(D/c), entre r²/(2(r² − 1)) et 1 pour r pair.

## Ajouts du 7 décembre 2026 au soir (cycle 89, lecture des sources en PDF)

Pièce : [dossier P](route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md). Fichiers dans `bibliotheque/12-comptage-sat-et-codage-d-index/`.

- **Lus, par recherche de termes et passages** : O'Donnell 2026, Kintali 2026, Majdoddin 2026 (sections 4.8 et 5), Bar-Yossef 2011 (théorèmes 1, 2, 3 et 8). Aucun ne contient la borne inférieure du cycle 89. La ligne « à lire avant de conclure sur la nouveauté » du bilan du cycle est donc soldée pour ces quatre sources.
- **Reste à lire sur l'image** : les formules exactes des théorèmes de Bar-Yossef 2011 et du théorème 5.1 d'O'Donnell 2026 ; l'extraction de texte les abîme.
- **Question nouvelle, pour un bibliothécaire** : la borne du sous-graphe acyclique de Bar-Yossef 2011 vaut pour des codes non linéaires. Le plancher du cycle 89 s'étend-il à des mesures non linéaires entre groupes ? Chercher du côté du codage d'index non linéaire (Lubetzky 2009, Alon 2008c, Blasiak 2013) et dire ce que l'exigence du schéma de comptage impose réellement aux mesures.

## Ajouts du 7 décembre 2026 au soir (fiches des quatre documents de la route 3-SAT)

Fiches : [codage d'index par le minrang](../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md) · [ETH vue comme un permanent creux](../../fiches/2026-12-07-resolution-eth-vue-comme-un-permanent-creux.md) · [preuve simplifiée par remplacement spectral](../../fiches/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral.md) · [seuils et limites de la contraction](../../fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md).

- **Lus en entier sur l'image** : Bar-Yossef 2011 (16 p.), O'Donnell 2026 (20 p.), Kintali 2026 (22 p.). **Lu presque en entier** : Majdoddin 2026 (46 pages sur l'image, 10 en texte seulement, dont les tableaux 10 et 12). La ligne « reste à lire sur l'image » de la section précédente est soldée pour ces documents.
- **Haemers 1978 et Haemers 1979** : deux textes distincts, tous deux cités par Bar-Yossef 2011 (origine du minrang en 1979, propriété d'encadrement en 1978). Référence tranchée : garder les deux.
- **Travaux antérieurs à verser**, d'après les quatre fiches : Barvinok 1996 (permanent de petit rang) ; Ben-Dor 1993 et Valiant 1979 (du comptage au permanent) ; Birk 2006 (codage à la demande) ; Lubetzky 2009 (codes non linéaires meilleurs que le minrang) ; Christandl, Vrana et Zuiddam (fonctionnelles quantiques, outil des limites de Majdoddin 2026) ; Szeider 2026 (seuil de la route principale d'OpenAI). Listes complètes dans `codage-d-index-minrang-travaux-anterieurs.md` et `seuils-contraction-3sat-travaux-anterieurs.md`.
- **Question ouverte pour un bibliothécaire, précisée** : la borne acyclique de Bar-Yossef 2011 est énoncée pour des bits. Existe-t-il une version sur grand alphabet, ou pour des mesures entières, qui dirait si le plancher du cycle 89 vaut aussi pour des mesures non linéaires ?

## Ajouts du 8 décembre 2026 (bilan du cycle 90, route « Recombiner les blocs »)

Pièce : [fiche du résultat](../../fiches/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-07-cyc90-litterature.csv`, `…-cyc90-b.csv` et `…-cyc90-recherche-c.csv`.

- **Ingrédient qui manque, nommé par le cycle 90** : un mécanisme qui fasse gagner sur des groupes de trois clauses ternaires ou plus (5 ≤ R(3, 3) ≤ 8), ou la preuve de l'hypothèse de doublement (C-518), qui fermerait la largeur trois pour de bon. Chercher dans toutes les branches où l'on sait qu'un rang de produit est strictement multiplicatif, ou strictement sous-multiplicatif : rang tensoriel et rang de bord, rang de stabilisateur, rang de matrices de communication.
- **À lire pour le doublement** : Chen 2018 (rang de W ⊗ W par tranches et unicité, le plus proche de la méthode de C) ; Christandl 2018 et Shitov 2019 (le rang tensoriel n'est pas multiplicatif : un contre-exemple au doublement est plausible) ; Alexeev 2011 et Landsberg 2016 (méthode de substitution) ; Kruskal 1977 (unicité des décompositions, cité de mémoire par la seconde recherche).
- **À lire pour les petits cas** : Lovitz 2022 en entier (théorème 4.1 et sa méthode de contrôle fini) ; Lovitz 2023 et Heimendahl 2021 (relevés par la seconde recherche, non lus par la direction).
- **Reste non lu de l'antériorité** : sections 3.3 à 6 et annexes de Koch 2023 (page tronquée par l'outil, version publiée payante) ; Vollmeier 2025, chapitre 4, source la plus susceptible de traiter une boîte H ternaire d'après le bibliothécaire ; Ryan 2026 (minoration exponentielle annoncée, appuyée sur un théorème Lean déclaré non contrôlé).

## Ajouts du 8 décembre 2026 (lecture sur les chevauchements, route « Recombiner les blocs »)

Pièce : [compte rendu de lecture](route-blocs-2026-12-08-chevauchements.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-08-route-blocs-chevauchements.csv`.

- **Lus, à retirer du reste non lu** : Koch 2023 en entier (aucune clause à trois littéraux, chevauchements traités par branchement) ; Vollmeier 2025, chapitres 4 à 7 (cinq décompositions d'états étoiles, même règle de coupe) ; Ryan 2026, page du dépôt et texte (le Lean n'est pas lu).
- **Ingrédient qui manque, précisé** : la valeur des constantes c₂ et c₃ de Ryan 2026, R(k, m) ≥ 2^{c_k·m}. Avec le prix employé par sa preuve, la méthode plafonne à 2^{m/3} pour m clauses ternaires (calcul du lead, non relu) : elle ne tranche pas l'hypothèse de doublement (C-518).
- **À lire pour calculer un prix sur un tenseur de clause** : OpenAI 2026, « Euclidean geometry in the asymptotic spectrum of tensors » (BIB-05143), théorèmes 1.1 et 4.3 et la proposition sur l'extension exacte, employés par Ryan 2026 ; chercher aussi, dans le spectre asymptotique de Strassen, les fonctionnelles calculables (fonctionnelles de support, fonctionnelles quantiques de Christandl, Vrana et Zuiddam, déjà relevées par la route 3-SAT).
- **À lire pour l'antériorité de l'inclusion-exclusion restreinte aux clauses violables ensemble** : Iwama 1989 et Lozinskii 1992, présents dans la bibliographie, non lus.
- **Relevés sans lecture** : Reichardt 2005 (réduction à un qubit), Sutcliffe 2024 (choix de la coupe par poids), Jeandel 2018 (CCZ en deux triangles), Williams 2018b (représenter une fonction par peu d'exponentielles de formes quadratiques ; notice de mémoire, clé à trancher).
- **Diagrammes à relire sur l'image** : annexe B de Koch 2023 ; décompositions (67) à (71) de Vollmeier 2025.

## Ajouts du 8 décembre 2026 (cadrage de C-510, route « Accélérer 3-SAT »)

Pièce : [fiche de cadrage](../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md). Dossiers : [G](route-3sat-2026-12-08/G-metriques-de-type-negatif.md) et [H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-08-route-3sat-g.csv` et `2026-12-08-route-3sat-h.csv`.

- **Ingrédient qui manque, précisé** : une séparation « à petite mesure » dans une métrique de type négatif à N points, c'est-à-dire deux parties de mesure μ à distance d'ordre Q·√(log(1/μ)/log N). Le théorème publié ne donne que le cas μ constant.
- **À lire sur la source avant de figer un énoncé** : Lee 2005 (PDF seulement ; l'énoncé en 1/√log n lui est attribué) ; Arora 2009, version de revue (PDF seulement ; savoir si elle intègre Lee 2005) ; Arora 2008, section 3 en entier (théorème 3.1, ensembles nuls aléatoires) ; Manurangsi 2018, théorème 3.7 et sa preuve.
- **À lire pour extraire des constantes** : Rothvoss 2016, théorèmes 4 à 7 (le texte le plus court).
- **À lire pour la version fine** : Chang 2024 (croissance locale) ; Naor 2005 (diamètre observable) ; Arora 2011 (reformulation du théorème de structure).
- **À lire pour dépasser l'ensemble sans cycle** : Blasiak 2010 et sa version longue Blasiak 2013 (programmes linéaires d'entropie, à symétriser) ; Asgarli 2025 (bornes orientées du type Caro–Wei, l'énoncé publié le plus proche de la borne par moyenne).
- **Relevé sans rapport direct** : Goenka 2026 (prouveurs pour #SAT creux ; ne parle pas des mesures partagées).

## Ajouts du 8 décembre 2026 (route « Importer une séparation algébrique », ingrédient du cycle 88)

Dossier : [ingrédient](route-algebrique-2026-12-08/ingredient.md). Fiche : [grouper les requêtes du rejeu](../../fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-08-route-algebrique-ingredient.csv`.

- **Ingrédient qui manque, précisé** : pour tout circuit de taille M sur 2n bits, un représentant (pas forcément multilinéaire) de degré Õ(n) et de taille poly(M) ; autrement dit l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M) `[Inférence]`. Aucune source lue ne la traite.
- **Lu en entier** : Hrubeš 2016 (version ECCC TR15-067). Il ne fait obstacle à aucune échelle du rejeu.
- **À chercher** : les bornes sur le degré des représentants modulo p de fonctions de petite taille de circuit (méthode polynomiale de Razborov–Smolensky prise à l'envers, degré « faible » au sens du comptage avec conseil) ; tout analogue en blocs binaires de l'extraction liée du corollaire 2 de Hrubeš (pour Q4, C-497).
- **À lire sur la source** : Uhlig 1992 (énoncé exact du coût des copies) ; Williams 2016b, CCC, section sur la vérification groupée (degré par requête) ; Bürgisser 2024, exemple qui suit la proposition 3.1.

## Ajouts du 8 décembre 2026 (bilan du cycle 93, route « Accélérer 3-SAT »)

Pièce : [fiche du cycle](../../fiches/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-08-cyc93-litterature.csv` et `2026-12-08-cyc93-recherche-c.csv`.

- **Ingrédient qui manque, précisé** : une borne sur le minrang d'un ensemble d'étiquettes qui tienne compte de la taille de l'alphabet imposée par l'équilibre, de la forme N^{−O(t²/log r)} ; ou une construction d'horaires libres qui gagne le facteur log log n (C-537).
- **À lire en entier, preuve comprise, pour lever une condition** : Chang 2024 (prépublication ; son théorème 3 donnerait le plancher en (log log n)^{3/2}) ; Lee 2005, version longue (PDF seulement ; preuve du théorème 3.1 d'Arora 2008, qui n'y est qu'esquissée).
- **Lus sur leurs pages, à retirer du reste non lu pour leurs énoncés** : Arora 2008 (théorème 3.1), Manurangsi 2018 (théorème 3.7), Rothvoss 2016 (théorèmes 4 et 6), Brito 2022 (théorème 4), Mendel 2007 (lemme 3.1), Miller 2013 (algorithme 2, lemmes 4.2 et 4.4).
- **À lire pour chiffrer des constantes** : Rothvoss 2016 en entier ; Brito 2022, preuve et vitesse de convergence de ε_n.
- **À lire pour la question de l'alphabet** : Krauthgamer 2005 et Naor 2021 (remplissage des partitions de ℓ₁ et ℓ₂, relevés par la seconde recherche) ; Filtser 2019 (décompositions à remplissage).
- **Relevés sans lecture** : Agarwal 2019 (codage d'index sur graphes de disques), Pourmoradnasseri 2016 (minrang de motifs aléatoires), Barak 2011 (rang des matrices de dessins) ; aucun ne s'applique au rang étudié.

## Ajouts du 9 décembre 2026 (cadrage « hors des horaires », route « Accélérer 3-SAT »)

Pièce : [fiche de cadrage](../../fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md). Dossiers : [D](route-3sat-2026-12-09/D-modele-de-dias-et-lima.md) et [K](route-3sat-2026-12-09/K-contraction-de-l-annexe.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-09-route-3sat-d.csv` et `2026-12-09-route-3sat-k.csv`.

- **Ingrédient qui manque, précisé** : une borne de rigidité pour une matrice de polynômes de degré ≤ R qui vaut l'identité en zéro, quand le motif des cases libres change d'un point à l'autre ; ou une conception du modèle de Dias et Lima meilleure que le schéma par horaires.
- **À relire sur la source avant de figer un énoncé** : Dias 2026, définition 5.1, lemme 6.2, modèle de coût et section 9 (lus jusqu'ici à travers un outil qui résume ; un exposant de l'annexe B reste à trancher).
- **À lire pour l'outil** : Wilkening 2008 (forme de Smith locale, théorème 7) et Gohberg 1982 ; Tanner 2019 et Kumar 2020 (rigidité matricielle) ; Cohen 1989 (complétion de rang minimal à motif imposé).
- **À lire pour le critère dual** : Neely 2011 (codage d'index dynamique), Cadambe 2008 et Bresler 2014 (alignement d'interférences) ; un texte de référence sur le dual des codes de Reed–Solomon.
- **Lu en entier, à retirer du reste non lu** : l'annexe de contraction du manuscrit d'OpenAI (deux fichiers TeX publics), par le bibliothécaire K.
- **À lire pour la contraction** : Meinardus 1954 et Hardy 1918 (partitions pondérées), Bhargava 1997 (p-ordres), Strassen 1988 (spectre asymptotique) ; Liu 2020b (comptage planaire sous #ETH, relevé sans lecture).
- **Après l'inventaire des transformations globales (9 décembre 2026)** : l'ingrédient qui manque est une lecture de la structure locale d'un calcul qui garde le quantificateur existentiel, sans le convertir en somme ([fiche](../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md)). À lire en PDF, avec l'accord de l'auteur : Beals 1998 (séries de Laurent classées par complexité), la version 1 de Brown 2023 (Brown, Freedman, Lin et Susskind, note sur le flot de Ricci), le livre de Poizat 1995. À chercher dans les branches où l'existence est native : élimination des quantificateurs, semi-anneaux idempotents et déquantification de Maslov, corps réels clos ; Jukna 2012 pour les circuits tropicaux.

## Ajouts du 10 décembre 2026 (bilan du cycle 95, route « Accélérer 3-SAT »)

Pièce : [fiche du cycle](../../fiches/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-09-cyc95-litterature.csv`, `2026-12-10-cyc95-a.csv`, `2026-12-10-cyc95-contradicteur.csv` et `2026-12-10-cyc95-direction.csv`.

- **Ingrédient qui manque, précisé** : pour aller au-delà de n^{2/3} dans le modèle de Dias et Lima, une inégalité de rang conjointe, qui emploie que les espaces de mesure sont les mêmes pour toutes les familles d'occurrences ; ou, à l'inverse, un schéma qui suit le profil « groupes de taille n^{2/3}, de l'ordre de √(s·log n) lignes par groupe » (C-547).
- **Lu sur la source, à retirer du reste non lu pour ses énoncés** : Dias 2026, définition 5.1, sections 5.1, 5.2, 6, 8 et 9 (direction, bibliothécaire, contradicteur, auditeur ; preuves des théorèmes 8.1 et 8.3 non lues).
- **À lire pour transporter le plancher à la 3-CNF aléatoire** : Dias 2026, annexe A (expansion de la formule aléatoire et de sa version à occurrences bornées) ; un texte sur la coupe des formules aléatoires à degrés bornés.
- **À lire pour une inégalité conjointe** : Wilkening 2008 en entier (forme de Smith locale) ; Cohen 1989 (complétion de rang minimal) ; les travaux d'alignement d'interférences relevés par le bibliothécaire (Wang 2010 et Jafar 2012, notices seulement).
- **Cités sans lecture, à vérifier** : Nilli 1991 (limite du trou spectral d'une famille infinie ; DOI de mémoire) ; Hoeffding 1963 ; Turán 1941 (notice de mémoire).

## Ajouts du 11 décembre 2026 (cadrage de l'intervalle entre n^{2/3} et n/√log n, route « Accélérer 3-SAT »)

Pièce : [fiche de cadrage](../../fiches/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md). Dossiers : `route-3sat-2026-12-11/S-puissances-symboliques-et-ordre-d-annulation.md` et `N-non-rigidite-et-concentration-matricielle.md`. Notices dans `memoire/bibliographie-a-integrer/2026-12-11-route-3sat-s.csv` et `2026-12-11-route-3sat-n.csv`.

- **Ingrédient qui manque, précisé** : un polynôme, non nul en la matrice d'incidence, dont la somme des ordres d'annulation le long des variétés des matrices admises dépasse celle de tout produit de déterminants de familles ; ou des formes qui réalisent une conception par plans parallèles ; ou un argument qui ne soit pas un comptage de zéros le long de la courbe.
- **À lire sur la source première** : De Concini 1980 et Bruns 1988 (puissances symboliques des idéaux déterminantiels ; seul le survol Bruns 2003 a été lu, section 2).
- **À lire en entier** : Hà 2020 (somme d'idéaux en variables disjointes ; théorème 3.4 et corollaire 3.8 lus) ; Bisui 2026 (idéaux invariants emboîtés) ; Gesmundo 2016 après sa section 5 (équations des variétés de rigidité).
- **Résumés seulement, à lire** : Bocci 2016 (programme linéaire du cas monomial) ; Kumar 2020 (degré des équations des matrices non rigides) ; Kivva 2021 ; Friedman 1993 ; Paturi 2004.
- **Lus, à garder sous la main pour un cycle** : Tropp 2012 (Chernoff et Bernstein matriciels) ; Dvir 2009 (proposition 6 et lemme 8 : multiplicités) ; Dao 2018 (section 2 : Zariski–Nagata) ; Mittal 2021 (rigidité par blocs, autre motif) ; Kumar 2009 (la rigidité n'est pas semi-continue).
- **Clés ambiguës au registre maître, signalées par le bibliothécaire N, à trancher à l'import** : Valiant 1977, Shokrollahi 1997, Dvir 2019.

## Ajouts du 11 décembre 2026 (théorèmes de fermeture, route « Recombiner les blocs »)

Ingrédient nommé par la [fiche du 9 décembre](../../fiches/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus.md) : un théorème déjà démontré contre lequel l'issue « la mesure est petite » vient buter. Recherche dans toutes les branches : [dossier du 11 décembre](route-blocs-2026-12-11-theoremes-de-fermeture.md). Aucune source n'y a été lue en entier ; presque toutes n'existent qu'en PDF, et leur téléchargement attend l'accord de l'auteur. Ordre : par route, puis par disponibilité, jamais par proximité supposée avec P contre NP.

- **Route des blocs, à lire en entier** : Williams 2018b (les outils génériques couvrent-ils des termes à support affine et à phase i^ℓ ?) ; Liu 2026c (les facteurs du produit peuvent-ils porter plusieurs qubits, et quelle constante pour des clauses ?).
- **Route 3-SAT, à lire sur la source** : Williams 2013 (énoncé paramétré pour E^NP, pour vérifier la table de transfert exposant vers taille) ; Jahanjou 2013 (corollaires 2, 3 et 6) ; Chen 2020b ; Chen 2024 et Li 2023 (évitement d'image, borne maximale pour le temps exponentiel symétrique).
- **Route des preuves, à lire** : Santhanam 2021b et Lu 2026 (pari à deux issues publié) ; Davis 2026 en entier ; Arteche 2025 ; Atserias 2004 et Garlík 2019 (la seule marche démontrée de la hiérarchie de réflexion) ; Pudlák 1986 ; Buss 1995.
  - *11 décembre 2026, route des preuves* : Santhanam 2021b et Lu 2026 **lus en entier** (PDF téléchargés avec l'accord de l'auteur, copies dans `bibliotheque/03-complexite-des-preuves/`). Fiches : [formules itérées](../../fiches/2026-12-11-resolution-formules-de-borne-inferieure-iterees.md) et [AC⁰[p]-Frege et bornes de profondeur constante](../../fiches/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md). Restent : Davis 2026, Arteche 2025, Atserias 2004, Garlík 2019, Pudlák 1986, Buss 1995, et pour T2 Pich 2019 (barrière), Grochow 2018 (IPS) et Atserias 2020.
  - *11 décembre 2026, cadrage T2* ([fiche](../../fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md)) : étape 0 avant tout cycle T2 — Garlík 2026a (arXiv:2608.08760, principe du rang faible), Garlík 2026b (arXiv:2610.33938, principe du rang tensoriel), Kunisky 2026 (arXiv:2611.05250, degré SoS 2r+2), Khaniki 2022 (ECCC TR22-023), Pich 2019 (barrière, ORA). Manque nommé : une borne de taille pour le principe du rang en caractéristique impaire.
    - *Fait le 11 décembre au soir* : les cinq lus en entier (PDF téléchargés avec l'accord de l'auteur, copies dans `bibliotheque/03-complexite-des-preuves/`), une fiche chacun (`fiches/2026-12-11-resolution-principe-du-rang-faible-…`, `…-meta-mathematiques-…`, `…-degre-sos-…`, `…-generateurs-de-nisan-wigderson-…`, `…-barriere-de-pich-et-santhanam`). Restent à lire pour T2 : Xie 2026 (convention de degré, avant de figer la question (a)), Galesi 2023, Razborov 1998.
    - *12 décembre 2026, CYC-0096 clos niveau 3* : question (a) fermée (D = 3d hors caractéristique 2, 2d en caractéristique 2, le degré ne voit pas le rang limite). Xie 2026 lu en HTML (section 5, annexe A). Restent pour (b1) et (b2) : Galesi 2023, Razborov 1998, et une source sur la classification de σ₂ en caractéristique p (pour contrôler la nouveauté du lemme de contraction C-553) ; pour r ≥ 3 (C-559), le faisceau nilpotent de Xie (théorème 5.2).
    - *15 décembre 2026, cadrage T2 (b)* ([fiche](../../fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md)) : manque nommé, le domaine exact du degré du principe du rang sur 𝔽_p et l'énoncé PCR en caractéristique ≠ 2. Galesi 2023 et Razborov 2015 *téléchargés et lus le 15 décembre* (passages décisifs) : minorant n/2 + 1 sur tout corps confirmé (théorème 3.5), degré exact non traité ; conséquences PCR en caractéristique ≠ 2 confirmées (théorèmes 2.18 à 2.20). En option : Buss 2001 (déjà en copie locale) et Impagliazzo 2023.
    - *16 décembre 2026, cycle 98 (Q-b2)* ([fiche](../../fiches/2026-12-16-le-degre-du-principe-du-rang-chute-hors-de-la-caracteristique-par-la-retenue-de-lucas.md)) : manque nommé, une preuve de la chute aux n + 1 = m·p^T (conjecture C1, C-576) et le contrôle de nouveauté de la retenue de Lucas (C-571). Beame 1998 *téléchargé et lu le 16 décembre* (copie de l'auteur, § 7 et 8) : le mécanisme de la retenue y est déjà, pour le principe des tiroirs bijectif en variables booléennes (lemme 8.7, degré p^ℓ − 1 ; proposition 8.6) ; seul le transport au principe du rang reste candidat. En option : Riis 1993 (thèse, source de la construction). Ensuite, pour le même seuil n! en théorie des invariants : Zubkov 1996, Domokos 2003, Rydh 2007 (payants ou en PDF). Notices dans `memoire/bibliographie-a-integrer/2026-12-16-cyc98-litterature.csv` et `2026-12-16-cyc98-recherche-c.csv`.
- **Route algébrique, à lire** : Hakoniemi 2024 (section sur la barrière de la méthode fonctionnelle) ; Forbes 2016, *Functional lower bounds* (lemmes 4.3 et 4.8) ; Valiant 1983 (pour relire la conséquence « bas degré et petite taille, donc petite profondeur »).
- **Vue d'ensemble, à lire** : de Rezende 2022 (signalé comme la synthèse la plus proche d'un classement par étape de fermeture) ; Aaronson 2017 (section « Ironic Complexity Theory ») ; Miller 2011 (évasivité par point fixe).
- **Relevés sans lecture, à vérifier avant tout usage** : Guo 2026b (borne pour le permanent avec division, appuyée sur un manuscrit d'OpenAI) ; Zhang 2026b ; Narayanan 2026 ; Grier 2026.
- **Clés proposées pour des homonymes, à trancher à l'import** : Guo 2026b, Zhang 2026b, Chen 2019b, Chen 2020b, Chen 2020c, Chen 2025b, Pich 2021b, Santhanam 2021b, Li 2022c, Liu 2026c.
- **Lus le 11 décembre 2026 (téléchargés avec l'accord de l'auteur)** : Liu 2026c en entier ; Williams 2018b (sections 1 à 3, théorème 6.1, conclusion, annexe A). Résultat dans la section « Suite » du [dossier](route-blocs-2026-12-11-theoremes-de-fermeture.md). **Restent à lire, cités par eux** : Li 2026b et Vassilevska Williams 2026 (dont dépend la constante 0,0656) ; Bravyi 2006b ; Williams 2018c ; Tell 2018 ; Filmus 2014 ; les sections 4 à 6 de Williams 2018b.

Après la passe ciblée sur l'objet manquant (11 décembre 2026, fiche `2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler`) : l'ingrédient qui manque est un semi-anneau idempotent que peu de chaînes ne séparent pas, à éléments courts. À lire, avec l'accord de l'auteur pour tout téléchargement : Grigoriev et Podolskii 2020 (Schwartz–Zippel tropical), Kostolányi 2024 (classes NP[S]), Pachter et Sturmfels 2004 (propagation de polytopes), Hrubeš et Yehudayoff 2021, Martin, Rardin et Campbell 1990, Aydınlıoğlu et Bach 2018 (relativisation affine), et les travaux qui citent Beals et Thakur 1998.

## Ajouts du 11 décembre 2026 (route « Importer une séparation algébrique », bilan du cycle 94)

Fiche : [la borne d'étirement au-delà du degré n](../../fiches/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-09-route-algebrique-cyc94.csv`.

- **Ingrédient qui manque, précisé** (C-550) : pour dépasser n^(1+τ), il faudrait un traitement par lots dont le coût par requête ne dépend pas du degré formel, ou une réduction de degré bon marché sur le cube (de n^(1+ε′) à n^(1+ε)).
- **À chercher** : réductions de degré de polynômes sur le cube booléen à perte de taille contrôlée (degré « sémantique » contre degré formel, en caractéristique fixe) ; évaluation groupée exacte de circuits de degré non borné.
- **À lire sur la source** : Hakoniemi 2024, théorème 65 (barrière de la méthode fonctionnelle ; seule la page /abs/ a été lue) ; Andreev 1987 (cité de mémoire par l'explorateur B).

## Ajouts du 15 décembre 2026 (route « Importer une séparation algébrique », étude de faisabilité sur OpenAI 382)

Fiche : [la géométrie arithmétique des tenseurs ne passe pas au booléen](../../fiches/2026-12-15-la-geometrie-arithmetique-des-tenseurs-ne-passe-pas-au-booleen.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-15-route-algebrique.csv`.

- **Ingrédient qui manque, reformulé** : une lecture d'un circuit booléen qui ne soit ni fonctionnelle (elle se ramène alors à la table de f) ni perturbée sans contrôle par l'idéal du cube. La réduction de degré générale est exclue sous P/poly ⊄ NC²/poly : seule une forme restreinte (de n^{1+ε′} à n^{1+ε}) reste à chercher.
- **À lire sur la source** :
  - Fenner, Fortnow et Kurtz 1994 (définition de LWPP, oracles, faiblesse pour PP), pour confirmer que la relaxation produit des projections coïncide avec LWPP/poly ;
  - Hrubeš 2016 en entier (2-CNF monotones, toute caractéristique), seconde épreuve des transformations par polynôme formel ;
  - Valiant 1979, le calcul du permanent modulo 2^k ;
  - Skyum et Valiant 1985, les projections booléennes ;
  - Mahler 1958.
- **À chercher** : réductions de degré sur 𝔽₂ restreintes à une fenêtre (n^{1+ε′} → n^{1+ε}) sans effondrement de profondeur ; lectures « mixtes » d'un circuit qui ne soient ni des morphismes de l'algèbre des fonctions du cube ni des parties d'une expression formelle.

## Ajouts du 15 décembre 2026 (bilan du cycle 97, prolongement idempotent masqué en boîte noire)

Fiche : [le prolongement masqué reste muet en boîte noire](../../fiches/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte.md). Notices dans `memoire/bibliographie-a-integrer/2026-12-15-cyc97-litterature.csv` et `2026-12-15-cyc97-recherche-c.csv`. Aucun PDF n'a été ouvert pendant le cycle : les affirmations C-560 à C-567 sont « candidat », et aucune ne peut être dite nouvelle avant ces lectures.

- **Ingrédient qui manque** : la piste est close comme outil local. Ce qui manque n'est pas une preuve mais l'antériorité, et une description intrinsèque du nombre maximal d'indices distingués.
- **À lire sur la source, par ordre d'utilité** :
  - Hunt, Rosenkrantz et Bloniarz 1987, *SIAM J. Comput.* 16(1), p. 129-148 (payant) : la réduction pour les treillis contient-elle un terme qui absorbe les monômes croisés ? Décide l'originalité du masque ;
  - Buhrman et de Wolf 2002, survol des arbres de décision (version gratuite de l'auteur) : y a-t-il une formule exacte de la complexité aléatoire de la fonction OU à erreur ε, du type (N − q)/(2N − q) ?
  - Scheinerman et Ullman 1997, *Fractional Graph Theory*, proposition 1.3.4 et chapitre 1 : la réduction κ_q = C_q/N sous transitivité, connue seulement par une citation ;
  - Reith 2003b, MFCS 2003 (payant) : réduction pour les formules monotones ;
  - Chang et coauteurs 1994, *JCSS* 49(1) (version gratuite de l'auteur) : borne quantitative du vérificateur face à l'oracle aléatoire, à rapprocher de la région (c, s) ;
  - Juma, Kabanets, Rackoff et Shpilka 2009, ECCC TR07-125 (gratuit) : la sommation en boîte noire sur un corps ;
  - Ditor 1984, *Discrete Math.* 48(1) : § 4, définition de la largeur ;
  - Salem et Spencer 1942 (gratuit) et Gasarch, Glenn et Kruskal (gratuit) : ensembles sans progression de trois termes, pour le lien avec ν sur les singletons de 𝒫(ℤ_m).
- **À chercher** : les travaux qui citent Bloniarz, Hunt et Rosenkrantz 1984 (aucun index de citations n'a été consulté) ; un énoncé publié de la valeur exacte d'un jeu de recherche et de cachette avec réponses confondues (Alpern et Gal 2003 est le voisin le plus proche).

## CYC-0100 · Incomparables et restrictions de la promesse, 19 décembre 2026

Il manque un argument qui conserve la difficulté de séparation sur une partie choisie par des coupes monotones économiques. Les recherches « monotone circuit complexity promise clique vs coloring monotone interpolation » et « monotone circuits slice monotone extension promise boolean functions layers » conduisent au relèvement en complexité de la communication et aux calculs par couches. Lire la preuve du [théorème 3 de de Rezende et Vinyals](https://doi.org/10.4230/LIPIcs.CCC.2025.36) sur clique contre coloration. La borne porte sur toute la promesse. Une fibre peut supprimer les témoins d’un côté, donc on ne peut lui appliquer directement le résultat. Confronter au [lemme 5.1 de Kardeş](https://arxiv.org/html/2612.00464v1#S5) sur les bandes de largeur constante. Question de réexamen uniquement, sans ouverture de cycle.

## 19 décembre 2026 · Simulation monotone par traces (CYC-0099)

**Ingrédient manquant.** Transformer tout petit décideur signé de F₃ en un circuit qui admet peu de groupes de traces compatibles, à coût total inférieur au minorant monotone. Il faudrait une propriété spécifique des tables libres, perdue sur les tables de parité.

**Recherche ciblée.** « monotone Boolean CSP constraint satisfaction circuit lower bounds CSP dichotomy » et « monotone circuit complexity SAT CNF satisfiability negation simulation » ont conduit à [Cavalar 2023, théorèmes 1.5 et 5.8](https://eccc.weizmann.ac.il/report/2023/069/download/). Étudier en détail les réductions du §5.3 pour distinguer taille et transport des traces. La dichotomie classe la taille monotone et ne fournit pas la transformation demandée. [Kardeş 2026](https://arxiv.org/abs/2612.00464) compte les portes NON, une autre mesure. Comparer les séparations de signes de [Jukna 2018, §4](https://eccc.weizmann.ac.il/report/2018/154/download/) aux groupes compatibles de la preuve. L’obstruction de [Göös 2019, théorème 1](https://doi.org/10.4230/LIPIcs.ITCS.2019.38) exclut la généralisation affine. Reprise seulement sur un mécanisme d’extraction qui distingue ces domaines.
