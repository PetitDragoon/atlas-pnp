# Théorèmes de fermeture · Contre quel théorème déjà démontré une issue « facile » peut-elle buter, dans toutes les branches ?

Statut — Dossier de littérature, sans cycle. Recherche lancée le 9 décembre 2026 à la demande de l'auteur du carnet (« Oui, cherche »), rédigée le 11 décembre par le lead de la route « Recombiner les blocs » (Claude). Quatre bibliothécaires distincts (agents Claude Opus, contextes neufs, web seul, pages de résumé seulement) ; trois ont été coupés par la limite d'usage avant leur dernière lecture. Le lead a relu trois résumés sur arXiv. Aucun contradicteur, rien au registre. Les rapprochements sont des `[Inférence]`. Suite du même jour : les deux sources appelées pour la route des blocs, Williams 2018b et Liu 2026c, ont été téléchargées avec l'accord de l'auteur (« Oui, télécharge ») et lues par le lead ; la section « Suite » remplace ce que les sections antérieures en disaient d'après les seuls résumés.  
Relevé — 2026-12-11  
Mots-clés — théorème de fermeture, pari à deux issues, hiérarchie en temps non déterministe, diagonalisation, principe des tiroirs dual, évitement d'image, témoins faciles, loi de transfert algorithme vers borne, E^NP, temps exponentiel symétrique, accélération de Gödel, cohérence finitaire, principe de réflexion, arithmétique bornée, bornes fonctionnelles, dimension d'évaluation, système de preuve idéal, rang stabilisateur, combinaisons linéaires de fonctions simples, point fixe, Milnor–Thom, Bézout, disjonction d'ensembles, relèvement, cône de lumière, conjecture τ ; cible explicite contre modèle général  
Concepts — barriere, borne, transfert, meta, modele

## Questions et réponses

**Existe-t-il, dans une branche quelconque, un théorème démontré qui ferme l'une de nos quatre routes ?** Non. Aucune source lue ne donne un théorème contre lequel l'issue « la mesure est petite » d'une de nos routes viendrait buter à l'échelle voulue. En revanche, pour chaque route, la recherche dit où une fermeture existe déjà et où elle s'arrête.

**Quelles sortes de théorèmes de fermeture existent, et jusqu'où vont-elles ?** Trois familles. Le comptage et la diagonale (hiérarchies, tiroirs) atteignent les circuits booléens généraux, mais la fonction difficile vit alors dans une très grande classe, jamais dans NP. Les invariants (dimension, degré, topologie, information, localité) donnent des fonctions explicites, mais contre des objets restreints. L'autoréférence en logique ferme des théories, pas des systèmes de preuve propositionnels.

**Qu'est-ce que cela change pour le carnet ?** Quatre choses. Une ligne de la fiche du 9 décembre est corrigée : le pari à deux issues a déjà été joué pour des sommes de termes voisins des nôtres (Williams 2018b). La loi qui transporte un exposant de comptage vers une taille de circuit est écrite, comme déduction à vérifier. La fermeture « à la Gödel » est démontrée fausse pour les preuves propositionnelles. Une prépublication du 1er décembre donne une constante explicite pour le rang stabilisateur.

## En mots simples

On cherchait le mur contre lequel un raccourci viendrait se briser. On a visité tous les ports, et on a trouvé trois sortes de murs.

Le premier est un mur de comptage : il n'y a pas assez de petits circuits pour toutes les fonctions. Il arrête tous les bateaux, même les plus gros, mais on ne sait pas où il se dresse : la fonction difficile existe quelque part dans un océan immense, on ne peut pas la nommer.

Le second est un mur de mesure : un degré, une dimension, une forme. Celui-là, on sait exactement où il est, mais il n'arrête que les petites embarcations.

Le troisième est le mur de Gödel : un système ne peut pas se juger lui-même. Il tient pour les grandes théories, mais il s'effondre au niveau où nous travaillons : les systèmes de preuve propositionnels prouvent sans peine leur propre cohérence.

Personne n'a de mur qui soit à la fois nommé et infranchissable pour les gros bateaux. C'est le même constat, vu de l'autre côté.

## Ce que le carnet savait déjà

Inventaire fait le 9 décembre 2026, avant les bibliothécaires.

- **Fiches de résolution (trente lues par leurs lignes « Familles » et « Outil »).** La dernière marche est presque toujours l'un de ces énoncés : une hiérarchie ou une diagonalisation ([Williams](../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md), [MA_EXP](../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md), [VP ≠ VNP](../../fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md)) ; « un polynôme non nul a peu de racines » ([Kakeya](../../fiches/2026-11-29-resolution-kakeya-sur-les-corps-finis.md), [Stepanov](../../fiches/2026-12-03-resolution-stepanov-bombieri.md), [IP = PSPACE](../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md)) ; un argument de dimension ou de rang ([parité](../../fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md), [cap set](../../fiches/2026-11-29-resolution-cap-set-par-le-rang.md), [minrang](../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md)) ; l'entrelacement de Cauchy ([sensibilité](../../fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md)) ; Borsuk–Ulam ([Kneser](../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md)) ; Milnor–Thom ([arbres algébriques](../../fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md)) ; le lemme des tournesols ([clique monotone](../../fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md)).
- **Catalogue d'outils (`grep` sur `memoire/catalogue-outils.csv`).** Sept lignes « hierarchy theorem » ; les deux théorèmes d'incomplétude (dont OUT-20830, OUT-20831) ; dix-sept lignes sur les principes de réflexion des systèmes de preuve (Krajíček 2019, dont OUT-20490 : prouver la réflexion d'un système, c'est le simuler) ; quarante-huit lignes sur l'automatisabilité ; les arguments de comptage (OUT-01902, OUT-15675).
- **Absents des fiches et du catalogue le 9 décembre** : l'évitement d'image, la longueur des preuves de cohérence, l'évasivité par point fixe, le nombre de racines réelles (Khovanskii, conjecture τ), l'incomplétude de Chaitin. Le registre maître avait déjà les notices de Kahn 1984, Ben-Or 1983, Korten 2021 et Li 2023.
- **Fiches voisines.** La [fiche du 9 décembre](../../fiches/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus.md) nomme l'ingrédient. L'[inventaire des transformations globales](../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md), écrit le même jour par l'orchestration, pose trois lois, dont « arithmétiser remplace il existe par la somme vaut et mène au comptage modulaire ». Le [cadrage T1](../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md) nomme l'uniformité.

## Trois familles de fermeture

`[Inférence]` du lead, à partir des quatre rapports. Sans classement par proximité avec P contre NP : le tableau dit ce que chaque famille a déjà fermé, et à quel prix.

| Famille | Théorèmes de fermeture | Ce qu'elle a déjà fermé | Son prix |
|---|---|---|---|
| Comptage et diagonale | hiérarchie en temps non déterministe (Cook 1973, Seiferas 1978, Žák 1983) ; diagonalisation de Kannan 1982 ; principe des tiroirs dual, rendu constructif par l'évitement d'image (Kleinberg 2021, Korten 2021) | des circuits booléens généraux : le temps exponentiel symétrique exige des circuits de taille 2ⁿ/n (Chen 2024, Li 2023, inconditionnel) ; NEXP hors de ACC⁰ ; E^NP sans circuits linéaires si l'ETH est fausse (Jahanjou 2013) | la fonction difficile n'est pas nommée : elle vit dans E^NP, NEXP ou plus haut, jamais dans NP |
| Invariants | racines d'un polynôme, dimension (Razborov 1987, Smolensky 1987), degré d'une variété (Strassen 1973, Baur 1983), composantes connexes (Ben-Or 1983), point fixe (Kahn 1984), disjonction d'ensembles (Kalyanasundaram 1992, Razborov 1992), cône de lumière (Bravyi 2018) | des fonctions explicites, contre des objets restreints : arbres de décision, protocoles, profondeur constante, circuits monotones, plans sécants ; circuits arithmétiques généraux à l'échelle n log n seulement | l'invariant sature : un degré plafonné par n, le logarithme d'un invariant topologique, un cône de lumière qui couvre tout dès la profondeur log n |
| Autoréférence | second théorème de Gödel ; bornes sur la longueur des preuves de cohérence (Pudlák 1986) ; non-démontrabilité de la cohérence en arithmétique bornée (Paris 1987, Buss 1995) ; Arteche 2025 | des théories, uniformément en leur niveau | elle ne descend pas au propositionnel : Frege prouve sa propre cohérence en taille polynomiale (Cook 1975, Buss 1991) |

Aucune source lue ne montre un théorème qui ait à la fois une cible explicite et un modèle général. Le survol de Wigderson 2019 classe les bornes par branche et n'en mentionne aucun (rapport T).

## Route par route

### Recombiner les blocs : le pari a déjà été joué à côté de nous

- **Ce qui existe.** Williams 2018b prouve des bornes sur le nombre de termes d'une combinaison linéaire réelle de fonctions simples. Résumé relu par le lead le 11 décembre : il existe des fonctions du temps quasi polynomial non déterministe qui exigent un nombre superpolynomial de polynômes de degré borné sur 𝔽_p, pour tout premier p, et une fonction de E^NP qui en exige 2^{Ω(n)}. D'après le rapport A, la fermeture est la hiérarchie en temps non déterministe, alimentée par un algorithme d'analyse plus rapide que l'exhaustif et par les témoins faciles.
- **Ce que cela corrige.** La fiche du 9 décembre disait que le compteur par termes « ne bute sur rien » et « ne se branche pas » sur le schéma de Williams. C'est faux pour une classe voisine : sommer un terme en temps polynomial est exactement l'algorithme d'analyse que ce schéma demande. `[Inférence]` Nos termes ne sont pas couverts par le résumé : ils portent un support affine 1_A, qui est un polynôme de degré non borné, et une phase i^ℓ. Savoir si les « outils génériques » de l'article s'y étendent est une question de lecture.
- **Le prix.** La cible est une fonction de E^NP, pas une formule explicite. Le rapport A ajoute une remarque juste : un produit de clauses disjointes a un rang exponentiel alors que son compte est trivial, donc une borne sur le rang ne ferme rien pour une CNF nommée. C'est le constat du [blocage de la route](../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md), retrouvé de l'extérieur.
- **Bornes sur le rang, état relu.** Rang exact : linéaire ou presque (Peleg 2022, Lovitz 2022, Labib 2022). Rang approché : quadratique à un logarithme près (Mehraban 2024, Sinha 2026). Rang exact exponentiel : deux prépublications non relues par des pairs, Ryan 2026 (constante non calculée) et Liu 2026c (résumé relu par le lead : 2^{n/384} pour T^{⊗n}, et 2^{0,0656 n} pour tout produit de n états purs non stabilisateurs). Le résumé ne dit pas si les facteurs peuvent porter plusieurs qubits. *Tranché par la lecture du texte, voir « Suite » : oui, donc m clauses disjointes exigent au moins 2^{0,0656 m} termes, sous les mêmes conditions.* À comparer au plafond 2^{m/3} de la méthode des prix calculé par le lead le 8 décembre et à la conjecture de doublement C-518.

### Accélérer 3-SAT : la loi de transfert, et ce qui lui manque

- **Lu.** Jahanjou 2013, corollaire 3 : si l'ETH est fausse, E^NP n'a pas de circuits de taille linéaire ; les auteurs disent le point déjà connu de Williams 2013. Corollaire 6 : 3-SAT en cⁿ avec c < 2^{1/7} donne une fonction de E^NP qui exige 3n portes. Fermeture : la hiérarchie en temps non déterministe.
- **Déduit par le bibliothécaire C, non lu dans une source.** La transformation de Tseitin change un circuit de taille s à n entrées en une 3-CNF à n + s variables, avec le même nombre de solutions. Un comptage en 2^{e(N)} donne donc l'analyse des circuits de taille s en 2^{e(n+s)}, et le schéma demande e(n + s) ≤ n − ω(log n). La borne obtenue pour E^NP est la fonction réciproque de l'exposant, à une constante près :

| Exposant e(N) du comptage | Taille de circuit exclue pour E^NP |
|---|---|
| εN pour tout ε (ETH fausse) | linéaire (seul cas lu) |
| N/√log N | n·√log n (c'est le point de la [fiche 08](../../fiches/08-comptage-bornes.md)) |
| N/log N | n·log n |
| N^{2/3} | n^{3/2} (calcul du lead avec la même formule) |
| √N | n² |
| N^δ | n^{1/δ} |

- **Lecture.** `[Inférence]` Tant que l'exposant reste une puissance de N, la borne reste polynomiale. La ligne N^{2/3} est celle du schéma hypothétique de la [fiche du 11 décembre](../../fiches/2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee.md) de la route 3-SAT.
- **Ce qui manque, nommé par la littérature.** Passer de E^NP à NEXP pour ces tailles demanderait le lemme des témoins faciles (Impagliazzo 2002) à l'échelle linéaire : Jahanjou 2013 le pose comme problème ouvert. Murray 2018 l'a pour NP et le temps quasi polynomial, à taille fixée.
- **Autour.** Variantes du transfert : Ben-Sasson 2014, Chen 2019b, Chen 2020b (bornes presque partout, par une hiérarchie rendue constructive, Fortnow 2016), Chen 2020c, Williams 2024. La classe S₂E a déjà la borne maximale sans condition (Chen 2024, Li 2023), par des preuves qui relativisent selon leur résumé : une borne pour E^NP est donc nouvelle par la classe, pas par la taille. De mémoire du bibliothécaire : la meilleure borne explicite générale est d'environ 3,1 n (Li 2022c) ; les bornes temps–espace pour SAT (Fortnow 2000, Fortnow 2005, Williams 2008) ferment par la hiérarchie alternée, avec une limite démontrée (Buss 2015).
- **Pourquoi rien ne descend à NP (rapport C, de mémoire).** Kannan 1982, Karp 1980, Kabanets 2004, Santhanam 2009, Vinodchandran 2005 : la fermeture exige une classe assez grande pour diagonaliser contre toute taille fixée. Limites connues : Aaronson 2009, Aydınlıoğlu 2018, Williams 2016 ; Ilango 2023 pour l'évitement d'image, sous hypothèses.

### Importer une séparation algébrique : des fermetures sur les valeurs, en petite profondeur seulement

- **Ce qui existe.** Des bornes « fonctionnelles », qui ne lisent que les valeurs sur le cube, et qui concluent par un argument de dimension : Forbes 2016 (*Functional lower bounds*, profondeurs 3 et 4, lemme 4.3 lu sur la page HTML par le bibliothécaire A), Grigoriev 1998 et Grigoriev 2000 (profondeur 3 sur corps fini), Kumar 2015 et Armand 2026 (profondeur 5 sur petit corps fini), Govindasamy 2022 et Behera 2026 (preuves algébriques de profondeur constante, par Limaye 2021).
- **Où cela s'arrête.** Au degré individuel borné, ou au plus poly(log log n) (Hakoniemi 2024). D'après Forbes 2016, une borne fonctionnelle assez forte en profondeur 4 donnerait déjà #P hors de ACC⁰.
- **Une barrière publiée.** Hakoniemi 2024, résumé relu par le lead : la méthode fonctionnelle « ne peut conduire à aucune borne » pour une instance booléenne difficile, une CNF par exemple, contre un système de preuve assez fort. La raison n'a pas été lue.
- **Une déduction à faire relire par la route algébrique.** Le [blocage du 8 décembre](../../fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md) demande, pour tout circuit booléen de taille M, un représentant de degré Õ(n) et de taille poly(M). `[Inférence]` du bibliothécaire A, reprise par le lead, trouvée dans aucune source : un polynôme de petite taille et de petit degré se calcule en petite profondeur (réduction de profondeur de Valiant 1983, citée de mémoire). Sur 𝔽₂, l'inclusion demandée ferait donc tomber tous les petits circuits dans la profondeur log². Ce n'est pas une contradiction, mais c'est un effondrement : l'issue « le représentant existe » a un prix connu.
- **Le reste.** Hrubeš 2016 est conditionnel. Razborov–Smolensky et le degré approché (Bun 2017) lisent des valeurs mais plafonnent au degré n. Strassen 1973, Baur 1983, Ben-Or 1983, les conjectures τ (Koiran 2011, Koiran 2015, Bürgisser 2009) lisent le polynôme formel ou une variété.

### Montrer qu'une réfutation est longue : Gödel ne ferme pas au niveau propositionnel

- **Démontré, contre l'intuition.** Frege et Frege étendu ont des preuves de taille polynomiale de leur propre cohérence (Cook 1975, Buss 1991 ; de mémoire du bibliothécaire L, confirmé par un extrait). Frege de profondeur d, et déjà Res(log), prouve ses propres bornes inférieures pour le principe des tiroirs (Davis 2026, résumé lu). Il n'y a donc pas de second théorème de Gödel pour les preuves propositionnelles.
- **Ce qui est uniforme en le niveau, mais pour des théories.** S^i_2 ne prouve pas la cohérence des preuves faites de formules de niveau i, pour tout i (Buss 1995, extraits secondaires). Toute théorie assez forte laisse échapper une borne quadratique vraie en résolution (Arteche 2025, résumé lu). Con_T(n) a des preuves de longueur polynomiale et aucune de longueur inférieure à n^ε (Pudlák 1986, Pudlák 1987, d'après Freund 2020). Accélérations non récursives : Buss 1994, Ehrenfeucht 1971, Parikh 1971.
- **La hiérarchie de réflexion n'a qu'une marche démontrée.** Res(2) prouve la réflexion de la résolution, qui ne la prouve pas elle-même en taille polynomiale (Atserias 2004, Garlík 2019). Pour Frege de profondeur d contre d + 1 : rien trouvé, la question est présentée comme ouverte. Garlík 2024 : Res(k) n'a pas la disjonction faisable.
- **Un pari à deux issues déjà publié.** Santhanam 2021b : des formules de borne inférieure itérées, où chaque niveau dit qu'il n'y a pas de preuve courte du précédent. Lu 2026 (résumé lu) : une famille de formules qui, sans condition, n'a pas de preuves AC⁰[p]-Frege de taille polynomiale à une infinité de tailles ; soit ce sont des tautologies dures, soit ce ne sont pas des tautologies. Santhanam 2021b n'a pas été ouvert (limite d'usage).
- **Du côté algébrique.** Prouver qu'une fonction n'a pas de circuit de taille s exige un degré de sommes de carrés presque linéaire en s (Austrin 2023). Rien trouvé sur un système algébrique qui réfuterait en bas degré ses propres réfutations de bas degré.
- **Conditionnel.** La non-automatisabilité dépend de P ≠ NP à tous les niveaux (Atserias 2019, de Rezende 2021, Papamakarios 2024, Arteche 2026). Indémontrabilité de bornes : Razborov 1995, Pich 2019, Pich 2021b, Chen 2025b ; générateurs : Razborov 2015 ; système optimal : Krajíček 1989, Joosten 2007. Yanofsky 2003 unifie les diagonales ; aucune application à la longueur des preuves n'a été trouvée.

### Les autres branches, par type d'objet fermé

| Branche | Théorème de fermeture | Objet de calcul contre lequel il a conclu | Sources |
|---|---|---|---|
| Topologie | point fixe d'une action de groupe ; lemme de Sperner | arbres de décision (évasivité) ; protocoles distribués | Kahn 1984, Miller 2011 ; Herlihy 1999, Borowsky 1993, Saks 1993 |
| Géométrie réelle | Milnor–Thom, nombres de Betti | arbres de décision algébriques, à l'échelle n log n | Ben-Or 1983, Yao 1997, Björner 1992 |
| Géométrie algébrique | Bézout ; images de bas degré | circuits arithmétiques généraux à n log n ; profondeur bornée | Strassen 1973, Baur 1983 ; Raz 2010, Narayanan 2026 |
| Information | incompressibilité | machine à un ruban | Paul 1979, Li 2008 |
| Communication | disjonction d'ensembles ; relèvement | protocoles ; extensions de polytopes ; circuits monotones ; plans sécants | Kalyanasundaram 1992, Razborov 1992 ; Fiorini 2015 ; Karchmer 1990, Raz 1992 ; Göös 2015, Garg 2018, Pudlák 1997 |
| Analyse | concentration de Fourier, influences | circuits de profondeur constante | Linial 1993, Kahn 1988 |
| Physique | cône de lumière, jeux non locaux, Lieb–Robinson | circuits classiques de profondeur constante, jusqu'à AC⁰[p] | Bravyi 2018, Watts 2019, Grilo 2024, Hsieh 2025, Grier 2026 ; Bravyi 2006 |
| Nombre de racines réelles, hauteurs | Descartes, Khovanskii ; conjectures τ | rien d'inconditionnel : les cas démontrés ne suffisent pas | Khovanskii 1991, Koiran 2015, Bürgisser 2009, Alekseev 2020 |

Aucune source lue ne montre une fermeture venue d'une autre branche contre des circuits booléens généraux ni contre Frege (rapport T, qui l'a cherché expressément). Deux relevés récents à vérifier : Guo 2026b annonce n² log log n pour le permanent avec division valide, en s'appuyant sur un manuscrit d'OpenAI ; Zhang 2026b majore la complexité de multiples de factorielles, sans lien établi avec l'hypothèse d'Alekseev 2020.

## Suite · lecture de Liu 2026c et de Williams 2018b (route des blocs)

Deux PDF téléchargés depuis arXiv le 11 décembre 2026, texte extrait par Ghostscript. Liu 2026c est lu en entier (8 pages). Williams 2018b est lu pour le résumé, les sections 1 à 3, l'énoncé du théorème 6.1, la conclusion et l'annexe A ; les sections 4 et 5 (seuils, ReLU) et la preuve du théorème 6.1 ne sont pas lues.

### Liu 2026c : les facteurs peuvent porter plusieurs qubits

- **Théorème 1.** Sous le théorème A (points spectraux euclidiens plans, prépublication OpenAI 2026 du 24 novembre) : χ(T^{⊗n}) ≥ 2^{n/384} pour tout n. Le ressort est l'inégalité (2) du texte : pour un point spectral à trois parties dont les paires valent au plus 2^{2/3}, χ(ψ) ≥ 2^{−(a+b+c)/3}·ϕ(ψ), par la forme normale des états stabilisateurs à trois parties (Bravyi 2006b). Le témoin est un état préparé avec 64 copies de T.
- **Proposition A.1.** Sous le théorème B (Li 2026b) et le théorème C (Vassilevska Williams 2026) : pour n états purs non stabilisateurs, « chacun sur un nombre fini de qubits », (1/n)·log₂ χ ≥ a − 1/2 + 1/(16a) = 0,0656…, avec a = log₂(4/3). La preuve ramène d'abord chaque facteur à un seul qubit par des opérations stabilisatrices avec post-sélection, qui ne font pas monter χ (Reichardt 2005, annexe B).
- **Réponse à la question posée.** Oui, les facteurs peuvent porter plusieurs qubits. `[Inférence]` du lead, par simple application : m clauses sans variable commune, de largeur k ≥ 2, exigent au moins 2^{0,0656 m} termes élémentaires. Contrôle à la main de la réduction : en projetant toutes les variables d'une clause sauf une sur l'état uniforme, il reste le vecteur (2^{k−1} − 1, 2^{k−1}), soit (1, 2) pour k = 2, qui n'est proportionnel à aucun des six vecteurs stabilisateurs d'un qubit.
- **Ce que cela donne pour la route.** Un premier minorant chiffré, c_k ≥ 0,0656 pour toute largeur, face aux majorants c₂ ≤ 0,774 et c₃ ≤ 1. Il ne tranche pas l'hypothèse de doublement C-518. La borne compte les facteurs et ne voit pas leur largeur : elle ne distingue pas une clause binaire d'une clause ternaire.
- **Statut.** Tout est conditionnel à des textes non relus par des pairs. `[Inférence]` Au point t = 1, le théorème C donne l'exposant 9/4 pour la multiplication des matrices : la constante 0,0656 repose donc sur la valeur annoncée par OpenAI, que le carnet suit dans la [famille 107](../../fiches/openai-math-107/README.md). Les auteurs déclarent que le théorème 1 a été obtenu par un modèle d'IA et vérifié par eux. Liu 2026c cite Ryan 2026 comme travail concurrent, à constante non explicite, ce qui recoupe la lecture du 8 décembre.

### Williams 2018b : le théorème général s'applique à nos termes réels, pas sa version exponentielle

- **Théorème 1.5.** Soit C une classe de fonctions du cube vers ℝ, de description polynomiale, évaluables en temps polynomial. Si la « somme-produit » de k ≤ 4 fonctions de C (la somme sur le cube de leur produit) se calcule en temps n^{O(1)}·2^{n−εn}, alors pour tout k il existe une fonction de NP sans combinaison linéaire réelle de n^k fonctions de C, et une fonction du temps non déterministe n^{α(n)} sans combinaison de taille polynomiale.
- **La fermeture.** Le lemme 3.1 change l'hypothèse « l'évaluation des circuits s'écrit en peu de termes » en un algorithme non déterministe qui certifie qu'un circuit n'a pas de solution, plus vite que l'exhaustif. Murray 2018 en tire la contradiction. Pour la version E^NP (théorème 3.3), le texte nomme la hiérarchie en temps non déterministe (Seiferas 1978, Žák 1983) et la réduction locale de Jahanjou 2013.
- **Application à nos termes.** `[Inférence]` du lead, à faire relire. Les termes réels 1_A·(−1)^q vérifient les hypothèses : ils contiennent les projections, le produit de deux termes est un terme, et la somme d'un terme sur le cube est polynomiale (Ehrenfeucht 1990). Donc, pour tout k, une fonction de NP n'a pas de combinaison réelle de n^k termes stabilisateurs réels. Deux points restent à vérifier. La proposition 1, qui rend les coefficients finis, est écrite pour des fonctions à valeurs 0 ou 1 ; la borne de Hadamard qu'elle emploie vaut aussi pour des entrées −1, 0, 1. Et le test « la combinaison est booléenne » (théorème 3.1) emploie f²(1 − f)² ≥ 0, vrai pour des réels : la phase i^ℓ demanderait une version complexe, absente de l'article.
- **Ce qui ne se transporte pas.** La version exponentielle (théorème 3.3) exige que la classe soit close par composition avec des fonctions de quelques bits. `[Inférence]` Une phase quadratique composée ainsi devient de degré plus élevé : nos termes ne sont pas clos. Williams obtient la clôture en prenant tous les degrés constants, au prix d'un algorithme en 2^{n − n/O(d)} (théorème 6.1). Pour des phases quadratiques sans support, son théorème 1.4 s'applique tel quel : une fonction de E^NP en exige 2^{αn}. Un support 1_A de codimension r coûte 2^r phases.
- **Ce que l'auteur dit du cas quadratique.** Dans la conclusion : compter les racines d'un polynôme quadratique est polynomial, ce qui « devrait » donner des bornes pour des fonctions de P, voire pour la fonction ET, « mais nous n'avons pas encore pu les prouver ». L'hypothèse visée est le principe d'incertitude quadratique (Filmus 2014) : ET sur n variables exigerait 2^{εn} phases quadratiques. Connu en 2018 : n/2, par le théorème de Chevalley et Warning (Chevalley 1935 ; théorème A.1, communiqué par Lovett). Depuis : Mehraban 2024 et Sinha 2026, d'après leurs résumés.
- **Une barrière signalée dans l'article (page 7).** Tout circuit de taille linéaire et de profondeur logarithmique s'écrit comme combinaison de 2^{O(n/log log n)} polynômes sur 𝔽₂ de degré n^ε, par la réduction de profondeur de Valiant. L'auteur y voit une limite naturelle aux bornes exponentielles dès que le degré n'est plus constant.

### Ce que ces deux lectures changent

1. **Dans le modèle « somme de termes stabilisateurs », les deux familles de fermeture coexistent.** La hiérarchie (Williams 2018b) vaut pour toute la classe, mais sa cible est une fonction de NP qu'on ne nomme pas, et sa borne est polynomiale. L'invariant (points spectraux, Liu 2026c) nomme sa cible, un produit de clauses par exemple, et donne une borne exponentielle, mais sous des prépublications non relues. C'est le tableau des trois familles, vu dans un seul modèle.
2. **Rien ne rouvre la route.** La borne sur les clauses disjointes dit que l'écriture coûte cher sur une formule dont le compte est immédiat. Elle borne l'écriture, pas le problème : c'est déjà le constat du blocage.
3. **Une question de lecture reste, sans cycle proposé** : le théorème 1.5 s'étend-il aux termes à phase i^ℓ ? Elle se tranche en relisant la preuve du théorème 3.1 avec des conjugués.

## Verdict

1. **La recherche ne rouvre aucune route.** Elle ne trouve pas de théorème de fermeture utilisable tel quel. La route « Recombiner les blocs » reste arrêtée.
2. **L'ingrédient est précisé.** `[Inférence]` Ce qui manque n'est pas « un théorème de fermeture » en général, il y en a beaucoup. C'est un théorème qui ait à la fois une cible nommée dans NP et un modèle général. Les hiérarchies ont le modèle sans la cible ; les invariants ont la cible sans le modèle.
3. **Ce constat rejoint deux autres du carnet par un autre chemin** : la troisième loi de l'inventaire du 9 décembre (l'arithmétisation mène au comptage, pas à NP) et l'uniformité du cadrage T1. Les trois ont été écrits par des sessions de la même famille de modèles : la convergence ne vaut pas confirmation.

## Ce que la recherche laisse d'utilisable

- Une correction pour la fiche du 9 décembre (route des blocs, ci-dessus).
- La table de transfert exposant vers taille, à vérifier sur la source (Williams 2013 en entier).
- Quatre faits démontrés que le carnet n'avait pas : S₂E exige des circuits presque maximaux ; Frege prouve sa propre cohérence en taille polynomiale ; un système de profondeur bornée prouve ses propres bornes pour les tiroirs ; la méthode fonctionnelle a une barrière publiée.
- Un pari à deux issues publié en complexité des preuves (Santhanam 2021b, Lu 2026), à lire par la route des preuves.
- Une conséquence à faire relire par la route algébrique (représentants de bas degré et profondeur log²).
- Une constante explicite annoncée pour le rang stabilisateur (Liu 2026c), qui touche une condition de réexamen de la route des blocs.

## Lectures appelées

Ajoutées à la [liste des lectures](lectures-necessaires.md). Presque toutes n'existent qu'en PDF : leur téléchargement attend l'accord de l'auteur.

- **Route des blocs** : Williams 2018b et Liu 2026c, **lus le 11 décembre** (section « Suite »). Restent à lire, cités par eux : Li 2026b et Vassilevska Williams 2026 (les deux théorèmes dont dépend la constante 0,0656) ; Bravyi 2006b (forme normale à trois parties) ; Williams 2018c (compter les racines d'un polynôme quadratique) ; les sections 4 à 6 de Williams 2018b.
- **Route 3-SAT** : Williams 2013 en entier (énoncé paramétré pour E^NP) ; Jahanjou 2013, corollaires 2, 3 et 6 ; Chen 2020b.
- **Route des preuves** : Santhanam 2021b ; Lu 2026 ; Davis 2026 en entier ; Arteche 2025 ; Atserias 2004 et Garlík 2019 (la marche de réflexion) ; Pudlák 1986.
- **Route algébrique** : Hakoniemi 2024, section sur la barrière ; Forbes 2016, lemmes 4.3 et 4.8.
- **Vue d'ensemble** : de Rezende 2022, signalé comme la synthèse la plus proche d'un classement par étape de fermeture ; Aaronson 2017, section « Ironic Complexity Theory » ; Miller 2011.

## Non vérifié

- Trois bibliothécaires sur quatre ont été coupés par la limite d'usage. Dans le rapport C, les hiérarchies fines, les bornes temps–espace, les arguments gagnant-gagnant et les barrières sont donnés de mémoire. Dans le rapport L, Santhanam 2021b n'a pas été ouvert. Dans le rapport A, la raison de la barrière de Hakoniemi 2024 n'a pas été lue.
- La table de transfert au-delà du cas linéaire est une déduction. L'énoncé paramétré de Williams 2013 pour E^NP n'a pas été lu.
- La conséquence « représentant de bas degré, donc profondeur log² » n'a été trouvée dans aucune source.
- Liu 2026c et Ryan 2026 ne sont pas relus par des pairs et s'appuient sur des prépublications d'OpenAI. Les théorèmes A, B et C dont dépend Liu 2026c n'ont pas été lus à leur source (OpenAI 2026, Li 2026b, Vassilevska Williams 2026). L'application aux clauses est une déduction du lead, avec un contrôle à la main et sans relecteur.
- Williams 2018b : l'application du théorème 1.5 aux termes stabilisateurs réels est une déduction du lead, non relue. Les sections 4 et 5 et la preuve du théorème 6.1 ne sont pas lues. Le théorème 2.5, pris de Murray 2018, n'a pas été relu à sa source.
- Hors Liu 2026c, aucune source n'a été lue en entier pour ce dossier. Toutes les lectures sont des résumés, des pages HTML partielles ou des extraits de moteur ; le détail par travail est dans le registre en attente.
- Les trois familles et le verdict sont une lecture du lead, sans contradicteur.
- Lieux de publication incertains : Garlík 2019, Alekseev 2020, Arteche 2025, Arteche 2026, Lu 2026, Papamakarios 2024.

## PDF seulement, non ouverts

Relevés par les bibliothécaires, aucun n'a été téléchargé.

- **Hiérarchies et transferts** : Williams 2013 (version de l'auteur) ; survol de Williams pour l'ICM ; thèse de Lijie Chen ; transparents de Viola sur Jahanjou 2013 ; Murray 2018 et Williams 2024 (ECCC).
- **Logique** : Pudlák 1986 ; chapitre de Pudlák sur la longueur des preuves ; Razborov 1995 ; Krajíček 1989 ; Papamakarios 2024 ; Santhanam 2021b ; exposé de Krajíček sur une mesure de complexité des preuves fondée sur la complexité de Kolmogorov.
- **Algèbre** : textes complets de Forbes 2016 (*Proof complexity lower bounds*), de Kumar 2015, de Grigoriev 1998, de Liu 2026c, de Peleg 2022.
- **Autres branches** : Ben-Or 1983 ; Herlihy 1999 ; Linial 1993 ; de Rezende 2022 ; Aaronson 2017 ; Bürgisser 2009.

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, écrit les quatre missions, relu trois résumés (Williams 2018b, Liu 2026c, Hakoniemi 2024), relevé vingt-neuf notices sur arXiv et ECCC, et rédigé. Quatre bibliothécaires distincts : L (logique et preuves), A (algèbre et rang), C (hiérarchies et transferts), T (autres branches). Aucun contradicteur, aucun auditeur.
- **Coûts mesurés.** L : 128 157 tokens, 49 appels d'outils. A : 119 329 tokens, 37 appels. C : 103 905 tokens, 27 appels. T : 114 134 tokens, 40 appels. Total des quatre : 465 525 tokens. La consommation de la session du lead n'est pas mesurée.
- **Téléchargements.** Deux PDF, avec l'accord de l'auteur donné le 11 décembre : Williams 2018b (arXiv 1802.09121, 251 Ko, 23 pages) et Liu 2026c (arXiv 2612.02236v1, 422 Ko, 8 pages), rangés chacun dans un dossier neuf de `bibliotheque/` et inscrits à son index. Texte extrait par `gs -dSAFER -sDEVICE=txtwrite`, lu par le lead seul.
- **Accès des bibliothécaires.** Aucun téléchargement, aucun fichier du projet lu par les bibliothécaires, aucune donnée du projet dans une requête, aucun code tiers exécuté. Les requêtes tapées sont dans les rapports, repris dans la conversation du lead.
- **Biais.** Les quatre bibliothécaires, le lead et les auteurs des fiches voisines sont de la même famille de modèles.

## Relations proposées à l'orchestration

Non écrites dans `relations.json`. Source de chaque ligne : la fiche `2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus`, dont ce dossier est la suite.

- vers `08-comptage-bornes` : « précise la loi de transfert entre l'exposant du comptage et la taille de circuit exclue pour E^NP, par déduction à vérifier, au-delà du seul point donné dans »
- vers `2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide` : « rapproche le prix des théorèmes de fermeture, cible nommée ou modèle général, de la troisième loi énoncée dans »
- vers `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran` : « complète par quatre faits lus sur la réflexion et la cohérence des systèmes de preuve, et par un pari à deux issues publié, le cadrage de »
- vers `2026-12-08-blocage-grouper-les-requetes-du-rejeu` : « précise qu'un représentant de bas degré et de petite taille pour tout circuit entraînerait un effondrement en petite profondeur, déduction à relire, pour »
- vers `2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee` : « compare l'exposant n^{2/3} du schéma hypothétique à la taille de circuit qu'il exclurait pour E^NP d'après la loi de transfert, pour »
- vers `2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct` : « précise que le pari à deux issues est déjà joué pour des sommes de termes voisins, et relève une constante annoncée pour le rang, ce qui touche une condition de réexamen de »

## Sources

Statuts : `[résumé]` page de résumé lue par un bibliothécaire ; `[HTML]` page de texte partiellement lue ; `[extraits]` extraits de moteur de recherche ; `[mémoire]` non ouvert ; `[lead]` résumé relu par le lead le 11 décembre 2026. Le détail est dans [le registre en attente](../../memoire/bibliographie-a-integrer/2026-12-11-route-blocs-fermeture.csv) (65 lignes) et dans le registre maître.

- **Comptage et diagonale.** Williams 2013 `[extraits]` ; Jahanjou 2013 `[résumé, HTML]` ; Ben-Sasson 2014 `[résumé]` ; Murray 2018 `[extraits]` ; Chen 2019b `[HTML]` ; Chen 2020b `[résumé]` ; Chen 2020c `[résumé]` ; Williams 2024 `[extraits]` ; Cook 1973, Seiferas 1978, Žák 1983, Fortnow 2016 `[mémoire]` ; Kleinberg 2021, Korten 2021 `[mémoire]` ; Ren 2022 `[résumé]` ; Chen 2024, Li 2023 `[résumé]` ; Fortnow 2000, Fortnow 2005, Williams 2008, Buss 2015 `[mémoire]` ; Kannan 1982, Karp 1980, Impagliazzo 2002, Kabanets 2004, Santhanam 2009, Vinodchandran 2005 `[mémoire]` ; Aaronson 2009, Aydınlıoğlu 2018, Williams 2016, Ilango 2023, Li 2022c `[mémoire]`.
- **Logique et preuves.** Buss 1994 `[HTML]` ; Pudlák 1986, Pudlák 1987 `[extraits]` ; Freund 2020 `[résumé]` ; Ehrenfeucht 1971, Parikh 1971 `[mémoire]` ; Paris 1987, Buss 1995 `[extraits]` ; Krajíček 1989 `[extraits]` ; Joosten 2007 `[résumé]` ; Cook 1975, Buss 1991 `[mémoire]` ; Atserias 2004 `[résumé]` ; Garlík 2019, Garlík 2024 `[résumé]` ; Atserias 2019 `[résumé]` ; de Rezende 2021, Papamakarios 2024 `[extraits]` ; Arteche 2025, Arteche 2026 `[résumé]` ; Davis 2026 `[résumé]` ; Razborov 1995 `[extraits]` ; Pich 2019 `[résumé]` ; Pich 2021b `[extraits]` ; Chen 2025b `[résumé]` ; Razborov 2015, Austrin 2023 `[résumé]` ; Santhanam 2021b `[extraits]` ; Lu 2026 `[résumé]` ; Yanofsky 2003 `[résumé]` ; Krajíček 2019 `[catalogue du carnet]`.
- **Algèbre et rang.** Forbes 2016 (deux articles) `[résumé, HTML]` et `[extraits]` ; Grigoriev 1998, Grigoriev 2000 `[extraits]` ; Kumar 2015 `[extraits]` ; Armand 2026 `[résumé, lead]` ; Govindasamy 2022 `[extraits]` ; Hakoniemi 2024 `[résumé, lead]` ; Behera 2026 `[résumé]` ; Limaye 2021 `[mémoire]` ; Hrubeš 2016 `[résumé]` ; Razborov 1987, Smolensky 1987 `[mémoire]` ; Bun 2017 `[résumé]` ; Peleg 2022 `[résumé]` ; Lovitz 2022, Labib 2022 `[extraits]` ; Mehraban 2024, Sinha 2026 `[résumé]` ; Liu 2026c `[lu en entier par le lead]` ; Ryan 2026 `[lu par le lead le 8 décembre]` ; Williams 2018b `[lu par le lead : sections 1 à 3, théorème 6.1, conclusion, annexe A]` ; Koiran 2011 `[extraits]`.
- **Cités par les deux textes lus, non ouverts.** Li 2026b, Vassilevska Williams 2026, Bravyi 2006b, Reichardt 2005, OpenAI 2026 (par Liu 2026c) ; Murray 2018, Tell 2018, Filmus 2014, Williams 2018c, Chevalley 1935, Ehrenfeucht 1990 (par Williams 2018b ou pour son application).
- **Autres branches.** Kahn 1984 `[extraits]` ; Miller 2011 `[résumé]` ; Ben-Or 1983, Yao 1997, Björner 1992 `[extraits]` ; Herlihy 1999, Borowsky 1993, Saks 1993 `[extraits]` ; Paul 1979, Li 2008 `[encyclopédie]` ; Kalyanasundaram 1992, Razborov 1992 `[extraits]` ; Fiorini 2015 `[résumé]` ; Karchmer 1990, Raz 1992 `[extraits]` ; Göös 2015, Garg 2018 `[résumé]` ; Pudlák 1997 `[extraits]` ; Linial 1993, Kahn 1988 `[extraits]` ; Bravyi 2018, Watts 2019, Grilo 2024, Hsieh 2025, Grier 2026, Bravyi 2006 `[résumé]` ; Strassen 1973, Baur 1983 `[extraits]` ; Guo 2026b, Zhang 2026b, Narayanan 2026 `[résumé]` ; Koiran 2015, Alekseev 2020 `[résumé]` ; Bürgisser 2009, Raz 2010 `[extraits]` ; Khovanskii 1991 `[mémoire]` ; Wigderson 2019 `[HTML]` ; Aaronson 2017, de Rezende 2022 `[non ouverts]`.

## Pièces

[Fiche du 9 décembre](../../fiches/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus.md) · [Registre en attente](../../memoire/bibliographie-a-integrer/2026-12-11-route-blocs-fermeture.csv) · [Liste des lectures](lectures-necessaires.md) · [Blocage de la route des blocs](../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md) · [Lecture sur les chevauchements](route-blocs-2026-12-08-chevauchements.md) · [Barrières retournées](barrieres-retournees.md)
