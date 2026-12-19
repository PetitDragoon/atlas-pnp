---
aliases:
  - "Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?"
origine: "laboratoire"
releve: "2026-12-06"
source: "fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md"
---

# Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?

Statut — Blocage ouvert. La porte nommée le 6 décembre est déjà dans la littérature pour les clauses à deux littéraux (contrôle d’antériorité du 7 décembre 2026, section « Suite »). Pour les clauses à trois littéraux, CYC-0090 l’a fermée au niveau des paires sans variable commune le 8 décembre 2026 ([[2 - Constatations du laboratoire/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes|fiche du résultat]]). Les clauses qui se chevauchent n’ouvrent rien de plus : Koch 2023, Vollmeier 2025 et Ryan 2026, lus le 8 décembre, ne donnent que le branchement et l’inclusion-exclusion (section « Suite · les trois sources sur les chevauchements »). Bilan du lead de la route « Recombiner les blocs SAT à états partagés », terminé dans la nuit du 6 au 7 décembre 2026. Trois dossiers d’antériorité rendus par trois agents Claude Opus distincts, lus par le lead ; deux sondages du lead, non audités ; aucun cycle ouvert, rien au registre.  
Relevé — 2026-12-06  
Mots-clés — recollement des blocs, états partagés, relation d’interface, projection existentielle, écart avec le traitement direct, quasi-unanimité, peu de sous-puissances, largeur de porte dérobée, ps-largeur, d-DNNF structuré, rang de coupure, treillis de code, cohomologie, matroïde delta, tenseur de clause, rang de stabilisateur, phase quadratique, clauses mixtes, CNF-XOR, comptage, antériorité, transformation  
Concepts — barriere, recollement, compression, coupure, affine, comptage, decision, transfert

## Questions et réponses

**Quel ingrédient a manqué quand la route a été arrêtée ?** Un écart démontré. Les cycles 44 et 47 ont comparé « résumer chaque bloc par sa frontière, puis recoller » au traitement direct, sur deux familles que le direct résout déjà en temps linéaire. Il manquait une famille où recoller coûte moins que lire le fichier d’un seul tenant, avec le coût du direct établi et la découverte des blocs payée.

**Une transformation fournit-elle cet écart ?** Pour le recollement par frontières, non : quatre résultats publiés ferment cette forme, et le schéma lui-même est déjà publié sous le nom de largeur arborescente de porte dérobée. Pour la piste de comptage des fiches 17 et 19, oui en partie : en lisant chaque clause comme un tenseur, deux clauses à deux littéraux se comptent avec trois termes au lieu de quatre, quelle que soit la largeur du système de parités. Ce gain est déjà publié, et même dépassé : cinq termes pour trois clauses (Laakkonen 2022b ; Koch 2023).

**À quelle condition la porte tient-elle pour les clauses à trois littéraux ?** Il faut écrire deux clauses ternaires en moins de quatre termes faciles à sommer. La question est finie. Aucun théorème publié trouvé ne la tranche, et aucune barrière connue ne l’interdit. Le mémoire d’Oxford de 2022, lu le 7 décembre, ne traite que les clauses à deux littéraux.

## En mots simples

On coupe un grand problème en morceaux qui partagent quelques réglages. Chaque morceau dit quels réglages communs il accepte, puis on cherche un réglage qui convient à tous. Sur les cas essayés, lire le problème d’un seul tenant coûtait autant : le découpage n’apportait rien. Pour qu’il apporte quelque chose, il faudrait une façon courte de noter ce qu’un morceau accepte, qui reste courte quand on réunit des morceaux, sur des problèmes que la lecture directe ne sait pas traiter vite. Or les deux notations courtes connues ne se marient pas : dès qu’on autorise les deux ensemble, on peut tout écrire, et plus rien n’est court. Il reste une autre voie : ne plus résumer les morceaux, mais écrire chaque règle comme une somme de quelques objets faciles à additionner, et chercher les groupes de règles où cette somme a moins de termes que le produit des sommes.

## Ce qui manquait

Un énoncé d’écart en trois parts, qu’aucune affirmation du registre ne porte.

1. **Une représentation des relations d’interface** plus expressive que la 2-CNF et que l’affine, compacte, et stable par conjonction et par projection à coût polynomial. [C-333](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-333) montre que la 2-CNF ne suffit pas : une clause sur trois états partagés disparaît de ses projections sur deux états.
2. **Une famille où le direct ne suffit pas** : largeur d’incidence croissante, clauses réellement non linéaires, et un coût du traitement direct établi dans un modèle déclaré. C’est la cible écrite dans la [[1 - Fiches de fond/19-comptage-structure|fiche 19]]. Les deux familles des cycles 44 et 47 n’en sont pas : le 2-SAT et l’orientation d’arbre les résolvent en temps linéaire ([C-330 à C-332](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-330), [C-346 et C-347](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-346)).
3. **Le coût de découverte des blocs** compté dans le total, comme l’exigeait déjà la [[1 - Fiches de fond/17-clauses-mixtes|fiche 17]].

L’arrêt de novembre a suivi le critère fixé à l’ouverture de CYC-0047 : le comparateur direct atteint le même ordre de coût. Cause retenue aujourd’hui pour la forme d’origine, dans la liste fermée du laboratoire : « déjà connu dans la littérature ».

## Témoin

- **Cercles XOR.** La compilation directe des quartets et la compilation après projection des blocs coûtent toutes deux Θ(k+Qr) pour Q mots. [Bilan de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)
- **Arbres de clauses.** La projection par résolution et le comptage des incidences coûtent tous deux Θ(r2^h+Qr). [Bilan de CYC-0047](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md)
- **Clause ternaire sur trois états partagés.** Ses trois projections binaires acceptent 000, la clause le refuse. [C-333](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)
- **Sondage du lead, non audité.** La majorité ne préserve pas la clause ternaire positive (témoin 001, 010, 100) ; l’opération « au moins deux sur quatre » la préserve. « Exactement un sur trois » est la conjonction d’une parité et de trois clauses binaires, et la clause ternaire s’en déduit par conjonction et projection. Deux clauses binaires disjointes exigent quatre termes si l’on n’emploie que des indicatrices de sous-espaces affines (aucune écriture à trois termes parmi les 307 sous-espaces affines de F₂⁴). [Programme](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/sondage.py) · [Sortie](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/sondage.txt)
- **Second sondage du lead, non audité.** Avec une phase quadratique, trois termes suffisent pour deux clauses binaires. Le comptage par paires concorde avec l’énumération sur 600 instances mêlant parités et clauses binaires, dont 128 sans solution. À 14 clauses, il emploie 2 187 termes contre 16 384 pour l’inclusion-exclusion. [Programme](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/paires.py) · [Sortie](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/paires.txt)

## Ce que le carnet savait déjà

Recherche par le sens (`mots_sens.py`, -k 10, index du 6 décembre 2026 à 21 h 19, postérieur à la dernière fiche modifiée) :

- « Quand recombiner des blocs SAT à états partagés donne-t-il un avantage démontrable sur le traitement direct du fichier ? » : fiches 64, 65 et 63, famille 211, concept « Décider la compatibilité de plusieurs relations sur des états partagés », familles 368 et 078, veille pequalnp A-167.
- « Quelle représentation conserve une contrainte collective sur trois états partagés sans perdre le verdict ni coûter exponentiellement ? » : fiches 63 et 64, familles 106 et 129, glace pondérée à trois états, veille CIKP 2008.
- « Quelle transformation vers les codes, les tenseurs, la cohomologie des faisceaux ou la largeur de graphe permet de recoller des solutions locales en une solution globale ? » : familles 089, 265 et 379, les quatre pistes de transformation, la résolution « taille par la largeur ».
- « Famille à largeur d’incidence croissante où des résumés affines après élimination de Gauss battent le prétraitement classique » : fiches 19, 16 et 17, familles 023 et 243.

Recherche par les mots (`memoire.py mots`) : « recollement états partagés » rend la fiche 64 et la veille A-167 ; « Feder Vardi polymorphisme largeur bornée » rend la fiche de la dichotomie des CSP ; « contraction tenseurs largeur » rend la fiche 11 et les familles 378 et 379 ; « largeur hyperarbre », « consistance locale globale », « holographique matchgates », « treillis code trellis » et « décomposition branche rang clique-width » ne rendent aucune fiche qui contienne tous les mots. `rg` ne trouve dans les fiches ni « hypertree », ni « Abramsky », ni « ps-width », ni « delta-matroïde », ni « stabilisateur » au sens du rang.

Lues en entier : fiches 14, 16, 17, 19, 23, 63, 64, 65, les [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes de transformation]], la [[2 - Constatations du laboratoire/2026-12-03-resolution-dichotomie-csp-par-l-algebre-universelle|dichotomie des CSP]], la [[3 - Veille OpenAI Math/openai-math-265|famille 265]], les bilans de CYC-0044 et CYC-0047, les entrées C-004, C-007, C-013, C-274, C-305, C-333 et C-348 de la mémoire des échecs, les [ponts des blocages](../../atelier_3d/Ponts%20des%20blocages.md), les [lectures nécessaires](../../../laboratoire/02_LITERATURE/lectures-necessaires.md), la norme du catalogue d’outils. Lues en partie : les [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|symétries des contraintes du carnet]], le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md), les fiches 26 et 28, le dépôt 45ck. La carte des transformations par code MSC est un tableau d’effectifs : elle a servi à nommer les sphères, pas à trier. `affirmations.py fragiles` : aucune affirmation fragilisée par ses appuis.

Bilan de cette recherche.

- Le carnet savait que la 2-CNF et les parités sont deux des six classes faciles de Schaefer 1978, et que ses succès tenaient à la forme des instances, jamais au type de contrainte (CYC-0072, fiche des symétries).
- Il savait qu’un grand rang de coupure coexiste avec un calcul facile (fiche 16), sans nommer la classe de représentations que ce rang borne.
- Il savait que la clique à variables privées remplit toutes les clés d’une grande coupure (fiche 23) et que l’ordre seul ne comprime pas un diagramme (fiche 14).
- Il ne savait pas que le schéma « îlots faciles reliés par des variables partagées » est publié, ni que la mesure « états à retenir à une coupure » a un nom, ni que ses deux îles ne peuvent pas partager une notation courte. Le dépôt 45ck parle d’îlots et de signatures sans donner ces sources.
- Aucun pont des blocages ne porte sur cette route : elle n’avait pas de fiche de blocage. Celle-ci la crée.

## Les transformations examinées

Sans tri a priori : huit sphères, chacune avec son outil, ce qu’il donne pour l’ingrédient et son antériorité. Les statuts de lecture sont dans la section « Sources ».

| Sphère d’accueil | Transformation | Outil et hypothèses | Effet sur l’ingrédient |
|---|---|---|---|
| Algèbre universelle | Remplacer un langage d’interfaces par les opérations qui le préservent | Baker et Pixley 1975 : une quasi-unanimité d’arité k+1 équivaut à « toute relation est déterminée par ses projections k-aires » `[de mémoire]`. Berman 2010 : peu de sous-puissances si et seulement si terme d’arête. Bulatov et Dalmau 2006, Idziak 2010 : algorithmes sur représentation compacte | Ferme la part 1 sous sa forme uniforme |
| Graphes, largeurs | Mesurer ce qui traverse une coupure d’une décomposition | Sæther 2015 : ps-largeur, #SAT en O(k³·s·(m+n)) si la décomposition est fournie. Grohe 2007, Marx 2010, Marx 2013 : la structure seule ne fait pas mieux que ces largeurs, sous ETH ou une hypothèse paramétrée | Nomme la mesure de la route ; ferme la forme « structure seule » |
| Classes hybrides | Îlots dans un langage facile, reliés par une porte dérobée de petite largeur | Ganian, Ramanujan et Szeider (Ganian 2017, théorèmes 1 et 2 ; Ganian 2016) : langage fini et traitable, coût paramétré par la largeur arborescente du torse, découverte comprise | Antériorité directe du schéma de la route ; pas d’écart avec le direct |
| Information, codes | Réaliser l’ensemble des solutions sur un graphe, les états sur les arêtes | Forney 2001, Muder 1988, Kashyap 2007, Kashyap 2009 ; Wiberg 1995 : un cycle gagne au plus une racine carrée sur le nombre d’états `[de mémoire]` ; Lafferty 1999 : treillis minimal égal à l’OBDD | Borne le gain d’un cercle ; l’écart démontré favorise Gauss |
| Topologie, faisceaux | Lire un recollement comme l’existence d’une section globale | Abramsky 2011, Abramsky 2012, Abramsky 2015 ; Ó Conghaile 2022 : cohérence locale plus obstruction de Čech ; Lichter 2025, théorème 1.3 : échec sur un CSP NP-complet pour tout niveau o(n), sans hypothèse | Retrouve la fermeture des cycles de la fiche 64 ; dit où la méthode s’arrête |
| Combinatoire, matroïdes | Variables comme arêtes, contraintes comme sommets | Feder 2001, Dalmau 2003, Kazda 2019 : deux occurrences par variable et contraintes en matroïdes delta, polynomial | Explique l’égalité de coût de la fiche 65 ; ferme cette famille |
| Communication | Lire une coupure comme un protocole à deux joueurs | Bova 2016, Pipatsrisawat 2010, Beame 2015, Amarilli 2020 : la taille des représentations structurées est minorée par des mesures de communication | Fournit le modèle de borne inférieure ; l’écart va dans le sens du direct |
| Algèbre tensorielle, information quantique | Lire une clause comme un tenseur et compter des termes stabilisateurs | Bravyi 2016, Bravyi 2019, Qassim 2021 : le rang d’un produit peut être inférieur au produit des rangs ; Ehrenfeucht 1990 : somme d’une phase quadratique en temps polynomial `[coupure de mémoire]` | Donne un écart pour les clauses binaires ; question ouverte pour les ternaires |

### Ce que ferment les quatre premiers résultats

**Les deux îles ne se marient pas.** La route a trouvé deux notations courtes : la 2-CNF (stable par majorité) et l’affine (stable par x ⊕ y ⊕ z). Un langage d’interfaces qui contient les deux et reste stable par conjonction contient « exactement un sur trois », qui est une parité plus trois clauses binaires. Par projection, il contient alors la clause ternaire, puis toute clause, puis toute relation booléenne. Il y a 2^(2ⁿ) relations d’arité n : aucune notation ne les écrit toutes en taille polynomiale. `[Inférence du lead, contrôlée par le sondage pour les deux premières étapes ; la suite est le résultat classique de Schaefer 1978.]` Le bibliothécaire C arrive à la même fermeture par une autre voie : une telle classe avec un test de vide polynomial donnerait P = NP. La part 1 de l’ingrédient, sous forme uniforme, n’existe donc pas. Les seules classes booléennes à notation compacte sont celles à quasi-unanimité (2-CNF, et les clauses positives de largeur k avec implications, déterminées par leurs projections k-aires) et l’affine `[caractérisation booléenne de mémoire, à vérifier dans Creignou 2008]`. La projection d’une CNF de Horn peut coûter exponentiellement (Liberatore 2020, section 5.6). Une piste latérale subsiste, non lue : les plongements de Mal’tsev dans un domaine plus grand (Lagerkvist 2017).

**La structure seule est déjà optimale.** La ps-largeur de Sæther 2015 compte, à une coupure, les ensembles de clauses qu’une affectation satisfait exactement : c’est la mesure des « clés positives » des fiches 23 et 26. Sous ETH, on ne bat pas ces largeurs par la structure seule (Marx 2010, Marx 2013 ; Lokshtanov 2010 sous SETH). Amarilli 2020 donne des bornes inférieures sans hypothèse dans un modèle déclaré, les circuits DNNF structurés.

**Le schéma de la route est publié.** Chez Ganian 2017, une porte dérobée forte est un ensemble de variables dont toute affectation laisse une instance d’un langage facile ; le torse relie les voisins de chaque îlot ; le problème est traitable à paramètre fixé par la largeur arborescente du torse, et la découverte l’est aussi. C’est « blocs à états partagés puis recollement », avec la découverte comptée. Les hypothèses excluent les langages infinis : pour SAT, il faut des clauses de longueur bornée `[déduction du bibliothécaire A]`. Aucun théorème n’y sépare la méthode par blocs d’une méthode directe.

**Là où un écart est démontré, il favorise le direct.** Résumer un bloc par une table sur sa frontière, puis recoller, c’est construire une représentation « rectangulaire » le long d’une coupure. Le rang de la matrice de communication minore la taille de ces représentations `[forme exacte de mémoire]`. Les systèmes de parités de la fiche 16 ont un rang exponentiel sur toutes les coupures équilibrées : toute méthode par tables y est exponentielle, et Gauss, qui recombine des lignes à travers la coupure, est polynomial. La fiche 16 demandait « la classe de représentations dont ce rang borne le coût » : ce sont les OBDD, SDD et d-DNNF structurés.

**Deux familles de la route sont des cas de classes connues.** La famille des arbres de la fiche 65 a deux occurrences opposées par variable : l’élimination d’une telle variable remplace deux clauses par leur résolvante sans jamais grossir `[classique, de mémoire]`, et le cadre général est celui des matroïdes delta (Feder 2001, Kazda 2019). La fermeture des cycles de la fiche 64 est le calcul d’une obstruction de Čech sur le graphe des blocs.

### La porte : tenseur de clause et rang de stabilisateur

**La transformation.** L’inclusion-exclusion de la fiche 17 écrit l’indicatrice d’une clause comme 1 − d, où d vaut 1 quand la clause est fausse. L’ensemble « clause fausse » est un sous-espace affine. Chaque clause coûte donc deux termes, et t clauses en coûtent 2ᵗ. Dans le vocabulaire de l’information quantique, c’est une décomposition de rang deux du tenseur de la clause en termes « stabilisateurs » : une indicatrice de sous-espace affine multipliée par une phase quadratique. Un terme de cette forme se somme sur les solutions d’un système de parités en temps polynomial, quelle que soit la largeur du système. La question de la « piste à discuter » du carnet, quelles combinaisons garder quand on réunit deux groupes de clauses, devient : le rang d’un produit de clauses est-il inférieur au produit des rangs ? C’est ce mécanisme qui fait gagner Bravyi 2016 et Qassim 2021 sur d’autres tenseurs.

**Ce qui est vérifié, pour les clauses à deux littéraux.** Posons v = 1 − 2d. Pour une clause binaire, d est le produit de deux formes affines, donc v = (−1)^d est une phase quadratique. Alors, pour deux clauses :

(1 − d₁)(1 − d₂) = ½ − d₁d₂ + ½ v₁v₂.

Trois termes au lieu de quatre : une constante, l’indicatrice d’un sous-espace affine, une phase quadratique. En groupant les clauses par paires, on compte les solutions de « parités + t clauses binaires » avec 3^⌊t/2⌋ · 2^(t mod 2) sommes polynomiales, contre 2ᵗ. L’identité se vérifie sur les quatre valeurs de (d₁, d₂). Le sondage la contrôle sur 600 instances. Sans phase, quatre termes sont nécessaires (premier sondage) : le gain vient de la phase.

**Hypothèses et limites.**

- Il faut que d et (−1)^d soient tous deux sommables. C’est vrai en largeur deux. En largeur trois, (−1)^d est une phase cubique, dont la somme est #P-difficile `[coupure degré 2 contre degré 3 : Ehrenfeucht 1990, de mémoire]`.
- Le gain porte sur la base d’une exponentielle en t, le nombre de clauses non affines. Il ne dépend pas de la largeur du système de parités : c’est la part 2 de l’ingrédient, sur la famille « parités de largeur quelconque + clauses binaires », avec une découverte de coût nul.
- Pour le #2SAT sans parités, le branchement fait beaucoup mieux (1,1740^m d’après Laakkonen 2022, qui cite ce record). Le résultat ne vaut que par la présence des parités, qui défont le branchement sur les variables.
- **Antériorité établie le 7 décembre 2026** (section « Suite ») : l’identité de paire est l’équation (6.33) de Laakkonen 2022b, et la borne publiée est meilleure que celle du sondage. Le bibliothécaire B n’avait trouvé publié ni l’énoncé « parités + t clauses » sous ce paramètre, ni une borne exacte sous 2ᵗ : le mémoire n’existait qu’en PDF et n’avait pas été ouvert. Arvind 2021 traite la décision voisine sans ce paramètre.
- Le rang approché (étendue 16/9 pour le tenseur voisin CCZ, Bravyi 2019) ne donne ni comptage exact ni décision : son erreur est additive.

**Ce qui reste ouvert.** Deux clauses ternaires s’écrivent-elles en trois termes stabilisateurs ? Le lead a seulement établi qu’aucun troisième terme n’existe dans l’espace symétrique engendré par 1 et d `[calcul à la main, non relu]`. Les bornes inférieures connues sur le rang exact sont linéaires (Peleg 2022, Lovitz 2022) : elles n’excluent rien. Sous SETH, Jain 2026 exclut un (2 − ε)^m pour le #SAT de largeur non bornée : un gain ne peut exister qu’à largeur bornée.

## Filtre des barrières

Le filtre des [barrières retournées](../../../laboratoire/02_LITERATURE/barrieres-retournees.md) dit quelles barrières une transformation devra encore affronter ; il ne classe pas. Toutes les transformations de cette fiche produisent des algorithmes ou des classifications, pas une séparation de classes.

| Transformation | F1 · oracle | F2 · prolongement | F3 · propriété |
|---|---|---|---|
| Algèbre universelle, largeurs, classes hybrides, matroïdes delta, faisceaux | Sans objet pour un algorithme ; chaque méthode lit la description des contraintes, ce qui ne relativise pas | Sans objet : aucune borne de circuits visée | Sans objet |
| Codes et communication, employés comme modèle de borne inférieure | Sans objet : modèle restreint déclaré | Sans objet | Les bornes portent sur des représentations structurées, loin des classes à fonctions pseudo-aléatoires : hors du champ de Razborov et Rudich `[Inférence]`. Les étendre aux circuits généraux y entrerait |
| Tenseur de clause et rang de stabilisateur | Sans objet pour la borne supérieure ; l’identité lit l’ensemble « clause fausse », donc la description | Sans objet pour l’algorithme. L’outil emploie plus que le degré : la structure affine exacte de « clause fausse » | Sans objet côté algorithme. Une preuve qu’aucun gain n’existe demanderait une borne inférieure de rang : statut face à la barrière inconnu |

F4 (portes locales) est sans objet : aucune magnification n’est visée.

## Verdict

**La route reste arrêtée dans sa forme d’origine**, résumer chaque bloc par sa frontière puis recoller. L’ingrédient manquant, sous cette forme, est exclu ou déjà publié : pas de notation commune aux deux îles, structure seule déjà optimale, schéma publié par Ganian, Ramanujan et Szeider, écart démontré en faveur du direct.

**Verdict du 6 décembre, avant lecture du mémoire.** Une transformation rouvrait une voie étroite sur la piste de comptage des fiches 17 et 19 : lire chaque clause comme un tenseur et chercher un rang de produit inférieur au produit des rangs, avec pour appui l’identité ci-dessus.

**Verdict révisé le 7 décembre.** La transformation est réelle et documentée, mais son gain en largeur deux est déjà publié. Elle entre au second cerveau comme un outil importé, pas comme une découverte. Cause, dans la liste fermée du laboratoire : « déjà connu dans la littérature ». La ligne « Recombiner les blocs » du tableau du carnet ne change pas.

**Aucun cycle n’est ouvert, et le lead n’en recommande pas maintenant.** Une seule question justifierait un cycle court de portée locale : deux clauses à trois littéraux s’écrivent-elles en moins de quatre termes stabilisateurs ? Le mémoire Codsi 2022, lu depuis, ne répond pas ; les sections 3.3 à 6 de Koch 2023 restent à lire et reviennent au bibliothécaire du cycle. Si l’auteur du carnet ouvre ce cycle, il suit le protocole 2 : piste déclarée par `pilotage.py piste --methode-de` en citant cette fiche, C scellé en parallèle du bibliothécaire, agents distincts pour chaque rôle. Plafond proposé : neuf appels, soit 1,1 à 1,2 million de tokens d’après le coût mesuré de CYC-0080. Critère d’arrêt proposé : arrêter si l’antériorité couvre le cas ternaire, ou si deux clauses ternaires exigent quatre termes et qu’aucun regroupement plus grand n’a de mécanisme nommé.

## Suite · ce que dit le mémoire de Laakkonen (7 décembre 2026)

Contrôle d’antériorité fait par le lead avec l’accord de l’auteur du carnet pour le téléchargement. Non audité.

**Source.** T. Laakkonen, *Graphical Stabilizer Decompositions For Counting Problems*, mémoire de MSc, université d’Oxford, 2022 (Laakkonen 2022b). Fichier téléchargé depuis la page de l’encadrant à Oxford, rangé dans `bibliotheque/11-information-quantique-et-tenseurs/`, hors git. Texte extrait par Ghostscript : les nombres de termes et les coefficients se lisent, les diagrammes non. Résumé, table des matières, pages 26 à 27, chapitres 6 et 7 et conclusion lus ; le reste non.

- **Deux clauses binaires, trois termes.** Équations (6.32) et (6.33), page 71 : le produit de deux tenseurs de clause binaire s’écrit avec trois termes stabilisateurs, de coefficients ½, ½ et ±1. C’est l’identité de cette fiche. Le mémoire précise que (6.33) avait déjà été trouvée à la main par John van de Wetering.
- **Trois clauses binaires, cinq termes.** Équations (6.34) et (6.35), pages 71 et 72, trouvées par recherche automatique (recuit simulé, d’après la méthode de Bravyi 2016). La base par clause passe de √3 ≈ 1,7321 à 5^(1/3) ≈ 1,7100.
- **Théorème 7.1, pages 75 et 76.** Le #2SAT se compte en O(poly(n, m) · 2^(0,7740 m)) par ces décompositions. L’auteur conclut que l’algorithme, tel quel, n’est pas efficace face au branchement sur les variables.
- **Les deux îles.** Pages 26 et 27, le mémoire rappelle que des formules mêlant 2-CNF et clauses XOR équivalent aux 3-CNF : c’est le constat « les deux îles ne se marient pas » de cette fiche.
- **Ce que le mémoire ne traite pas.** Ni les formules mêlant parités et clauses, ni une décomposition pour les clauses à trois littéraux.

**Seconde source.** Koch 2023 (« Speedy Contraction of ZX Diagrams with Triangles via Stabiliser Decompositions », page de résumé et introduction de la version HTML lues par un agent) : le tenseur « étoile », de matrice [[1,1],[1,0]], est le tenseur de la clause binaire ; l’article annonce un exposant β ≈ 0,774 par étoile dans un diagramme dont le reste est de Clifford. Applications lues : circuits à portes à plusieurs contrôles ; ni comptage ni #2SAT. Une seconde lecture, plus longue (sections 2 et 3 en grande partie, sections 4 à 6 et annexes non lues), confirme l’antériorité : l’article attribue ses décompositions (D2) et (D3), d’exposants 0,792 et 0,774, à un travail antérieur sur le comptage en calcul ZH, et ne donne, dans les parties lues, aucune décomposition directe d’une porte à trois pattes.

**Troisième source.** Codsi 2022 (« Cutting-Edge Graphical Stabiliser Decompositions for Classical Simulation of Quantum Circuits », mémoire de MSc, Oxford, 2022 ; téléchargé le 7 décembre avec l’accord de l’auteur du carnet ; table des matières, section 4.2, pages 35, 40 et 54 et annexe A.1 lues). Il porte sur les circuits de Clifford et de portes T. Son « état étoile » est une porte T entourée de portes T (définition 12, page 31) : ce n’est pas l’étoile de Koch 2023. La porte de Toffoli n’y apparaît que deux fois, sans décomposition (pages 40 et 54). Il ne traite donc ni la clause binaire ni la clause ternaire.

**Conséquence.** Les parités sont la partie stabilisatrice d’un tel diagramme. Compter « parités + t clauses binaires » en 2^(0,774 t) · poly est donc un corollaire immédiat de ces décompositions `[Inférence du lead : aucune des deux sources lues ne l’énonce]`. Le sondage du 6 décembre, 3^(t/2) ≈ 2^(0,7925 t), est moins bon que le publié. Il garde une valeur : un contrôle indépendant de (6.33), par un programme qui ne doit rien au calcul graphique.

**Ce qui reste ouvert après lecture.** La largeur trois. Aucune des trois sources lues ne donne une écriture de deux clauses ternaires en moins de quatre termes. Passer par les étoiles ne tranche pas : une clause ternaire est la somme, sur une variable auxiliaire a munie du signe (−1)^a, de trois étoiles (1 − xa)(1 − ya)(1 − za), et la décomposition publiée de trois étoiles coûte cinq termes, contre deux pour l’écriture directe `[calcul du lead, quatre lignes, non relu]`. Le rang de trois clauses binaires est au plus cinq ; rien de lu ne dit s’il vaut quatre.

## Suite · le cycle CYC-0090 (8 décembre 2026)

Cycle ouvert sur accord direct de l’auteur du carnet, protocole 2, clos au niveau 3. [[2 - Constatations du laboratoire/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes|Fiche du résultat]] · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0090-audit.md) · [C-515 à C-518](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-515)

- **Réponse à la question restée ouverte.** Deux clauses sans variable commune dont l’une a trois littéraux ou plus exigent exactement quatre termes élémentaires. La condition de réexamen « deux clauses ternaires en trois termes » est donc tranchée par la négative (C-517, réfutée).
- **Ce qui reste.** Trois clauses ternaires coûtent entre cinq et huit termes. L’hypothèse de doublement (C-518) donnerait huit, et 2^m pour m clauses. Les paires de clauses qui se recouvrent ont des identités à trois termes pour des raisons élémentaires.
- **Décision.** Le critère d’arrêt de la piste est atteint. La route reste arrêtée. Aucun nouveau cycle n’est engagé ; la question « le produit de deux clauses binaires et d’une ternaire a-t-il rang six ? » est notée comme question de réorientation.

## Suite · les trois sources sur les chevauchements (8 décembre 2026)

Lecture demandée par l’auteur du carnet, faite par le lead seul dans le navigateur de la session, sans téléchargement. [Compte rendu](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-08-chevauchements.md) · [contrôle exact](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06/chevauchements.py)

- **La question.** Le cycle 90 avait vu trois termes au lieu de quatre pour deux clauses qui se chevauchent. Ce gain se cumule-t-il sur une formule entière, et vient-il de la phase quadratique ?
- **Réponse.** Non aux deux. Les trois cas s’écrivent en trois indicatrices de sous-espaces affines, sans phase : c’est l’inclusion-exclusion de la fiche 17, dont un terme s’annule ou fusionne. Son cumul sur une formule est le comptage restreint aux ensembles de clauses violables ensemble (Iwama 1989, Lozinskii 1992, non relus) : c’est le traitement direct, pas un écart avec lui.
- **Koch 2023, lu en entier.** Aucune clause à trois littéraux n’y est décomposée en produit. Les chevauchements y sont traités par une seule règle : m étoiles sur la même araignée donnent deux termes, ce qui revient à fixer la variable partagée (lemme 2). Ses décompositions (D4) et (D5) portent sur trois clauses binaires qui ont chacune une variable isolée : quatre termes.
- **Vollmeier 2025, chapitres 4 à 7.** Cinq décompositions du même type (cinq états en six termes, quatre en cinq), la même règle de coupe, et un constat : sur des circuits denses en portes à plusieurs contrôles, l’identité de paire peut nuire. Aucun théorème de cumul.
- **Ryan 2026, dépôt et texte lus, Lean non lu.** Pour tout vecteur non stabilisateur, le rang exact des puissances croît exponentiellement, avec une constante non calculée. Une clause de largeur au moins deux n’est pas un terme élémentaire, donc R(k, m) ≥ 2^{c_k·m} avec c_k > 0. Ces formules sans variable commune se comptent pourtant par un simple produit : le nombre de termes ne mesure pas la difficulté du comptage.
- **Limite de la méthode de Ryan 2026, calculée par le lead et non relue.** Sa preuve passe par un « prix » des tenseurs (spectre asymptotique, OpenAI 2026). Avec ce prix, elle donne au mieux 2^{N/9} termes pour une fonction de N bits, soit 2^{m/3} pour m clauses ternaires. Elle ne peut donc pas démontrer l’hypothèse de doublement (C-518).
- **Décision.** La question des chevauchements est close par cause « déjà connu ». La route reste arrêtée et aucun cycle n’est proposé.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une écriture de deux clauses ternaires en trois termes sommables, ou la preuve qu’il en faut quatre.
- Une borne sur des groupes de plus de deux clauses binaires : le rang de trois clauses est-il 4, 5 ou 6 ?
- Une représentation qui garde les variables internes au lieu de les projeter, comme les réalisations de Forney 2001, avec un coût de recollement borné.
- Un plongement des relations d’interface dans un langage de Mal’tsev sur un domaine plus grand (Lagerkvist 2017).
- Familles : algébrisation, décomposition · sphère de départ : complexité et algorithmes · sphère visée : algèbre, information.

## Conditions de réexamen

- **Condition remplie le 7 décembre 2026** : le mémoire Laakkonen 2022b donne déjà l’identité de paire et une borne sous 2ᵗ pour le tenseur de la clause binaire. La porte, en largeur deux, relève de la veille.
- **Close le 8 décembre 2026** : Koch 2023, lu en entier, ne donne aucune écriture de deux clauses ternaires ; la question a été tranchée par CYC-0090, pas par la littérature.
- Une valeur ou un encadrement des constantes c₂ et c₃ de Ryan 2026 (R(k, m) ≥ 2^{c_k·m}) : c₃ < 1 réfuterait l’hypothèse de doublement, c₃ = 1 la confirmerait à la limite. *Relevé du 11 décembre 2026 : Liu 2026c, prépublication du 1er décembre non relue par des pairs, annonce 2^{0,0656 n} pour tout produit de n états purs non stabilisateurs (résumé seul lu). Si les facteurs peuvent porter plusieurs qubits, ce serait un premier minorant chiffré, c_k ≥ 0,0656, très loin de 1 : il ne tranche pas le doublement. Lecture appelée ; la condition reste ouverte. **Lu en entier le même jour** (PDF téléchargé avec l’accord de l’auteur) : la proposition A.1 vaut pour des facteurs « sur un nombre fini de qubits », ramenés à un qubit par Reichardt 2005. `[Inférence]` Donc R(k, m) ≥ 2^{0,0656 m} pour toute largeur k ≥ 2, sous trois textes non relus par des pairs (OpenAI 2026, Li 2026b, Vassilevska Williams 2026). La borne compte les clauses sans voir leur largeur ; c₃ reste quelque part entre 0,0656 et 1. [Dossier](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md)*
- Un audit infirme l’identité de paire, le programme ou l’étape « somme d’une phase quadratique en temps polynomial ».
- **Tranchée le 8 décembre 2026 par CYC-0090** : deux clauses ternaires sans variable commune ne s’écrivent pas en trois termes. Restent des conditions de réexamen : une écriture de trois clauses ternaires en sept termes ou moins ; une écriture de C₂ ⊗ C₂ ⊗ C₃ en cinq termes.
- Un théorème sépare, dans un modèle déclaré, une méthode par blocs d’une méthode directe sur une famille à clauses non linéaires : la forme d’origine de la route se rouvre.
- Une classe hybride polynomiale, reconnaissable, de largeur non bornée et de langage NP-complet est exhibée (la propriété du triangle brisé est à vérifier, signalée de mémoire par le bibliothécaire A).

## Lectures appelées

Ajoutées à la [liste des lectures](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : Laakkonen 2022b (lu en partie le 7 décembre ; chapitres 1 à 5 restants) ; Koch 2023 en entier ; Codsi 2022 (lu en partie le 7 décembre, hors sujet pour les clauses) ; Bravyi 2016 et Qassim 2021 en entier ; Ehrenfeucht 1990 ; Ganian 2017 et Ganian 2016 en entier ; Sæther 2015 ; Baker et Pixley 1975, Berman 2010 et Creignou 2008 ; Lagerkvist 2017 ; Forney 2001 et Wiberg 1995 ; Lichter 2025 ; Arvind 2021. Lus le 8 décembre : Koch 2023 en entier, Vollmeier 2025 (chapitres 4 à 7), Ryan 2026 (texte, sans le Lean). Appelés par cette lecture : OpenAI 2026 sur le spectre asymptotique des tenseurs, pour le calcul d’un prix sur un tenseur de clause ; Iwama 1989 et Lozinskii 1992, pour l’antériorité de l’inclusion-exclusion restreinte.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `64-recollement-des-blocs-et-decision-par-parite` : « précise l’ingrédient qui a manqué à l’arrêt des cercles XOR, un écart démontré avec le traitement direct, et montre que 2-CNF et affine n’ont pas de notation commune, ce qui borne »
- vers `65-projection-des-arbres-de-clauses` : « précise pourquoi le direct égale la projection sur les arbres : deux occurrences opposées par variable placent la famille dans une classe polynomiale connue, celle de »
- vers `17-clauses-mixtes` : « prolonge l’inclusion-exclusion sur clauses mixtes par les décompositions publiées en termes stabilisateurs, trois termes pour deux clauses binaires et cinq pour trois, qui abaissent la base de »
- vers `19-comptage-structure` : « précise la cible d’une famille à largeur croissante : parités de largeur quelconque et clauses binaires, où des décompositions déjà publiées battent la référence de »
- vers `16-coupures-affines` : « relie le rang de coupure aux représentations structurées qu’il borne, OBDD, SDD et d-DNNF, que l’élimination de Gauss contourne, ce que laissait ouvert »
- vers `2026-11-29-symetries-des-contraintes-du-carnet` : « s’appuie sur le classement de Schaefer des contraintes du carnet pour montrer que les deux îles faciles de la route engendrent ensemble toutes les relations, à partir de »
- vers `23-largeur-clique-privee` : « rapproche les clés positives d’une coupure de la ps-largeur publiée, mesure exacte des états à retenir, employée sans ce nom dans »

## Provenance, coûts et limites

- **Rôles.** Le lead a interrogé le carnet, nommé l’ingrédient, écrit les deux sondages et cette fiche. Trois bibliothécaires distincts (agents Claude Opus, contextes neufs, web seul, aucun fichier du projet) ont contrôlé l’antériorité : A pour l’algèbre universelle, les largeurs et les classes hybrides ; B pour les tenseurs et le rang de stabilisateur ; C pour les codes, les faisceaux, les matroïdes delta et la communication. Aucun contradicteur ni auditeur : rien ici n’a le statut d’un résultat de cycle.
- **Coûts mesurés.** Bibliothécaire A : 121 830 tokens, 40 appels d’outils, 5 min 12 s. B : 118 795 tokens, 35 appels, 7 min 24 s. C : 130 815 tokens, 45 appels, 5 min 18 s. Total des trois : 371 440 tokens. La consommation de la session du lead n’est pas mesurée. Sondages : moins de quinze secondes de calcul.
- **Une même famille de modèles** a produit les trois dossiers, les sondages et la fiche : biais commun possible.
- **Suite du 7 décembre.** Un téléchargement, autorisé par l’auteur du carnet : le mémoire Laakkonen 2022b (1,6 Mo, empreinte SHA-256 c5ec8ec0…71e9e6). Deux lectures web de Koch 2023 par un agent : 106 317 tokens (4 appels, 1 min 6 s), puis 248 125 tokens (7 appels, 2 min 56 s) pour une lecture plus longue, restée partielle car la page est surtout du balisage de formules. Total mesuré des agents sur les deux jours : 725 882 tokens. Second téléchargement autorisé : le mémoire Codsi 2022 (1,4 Mo, empreinte SHA-256 688a59d8…dfe733).
- **Suite du 8 décembre.** Lecture des trois sources par le lead seul, dans le navigateur de la session : six pages ouvertes, aucun téléchargement, aucun sous-agent, aucun second lecteur. Un contrôle exact de moins d’une seconde. Coût en tokens non mesuré.
- **Accès.** Aucun autre téléchargement, aucune donnée du projet dans une requête, aucun code tiers exécuté. A a ouvert huit pages et lancé 26 recherches ; B, 16 pages et 17 recherches ; C, 6 pages et 32 recherches.

## Non vérifié

- Énoncés exacts de Baker et Pixley 1975, de Jeavons 1998 et de Feder 1998 ; caractérisation booléenne « terme d’arête si et seulement si quasi-unanimité ou affine ».
- Énoncé exact de la borne en racine carrée (Wiberg 1995, Shany 2000, Halford 2006) et de la borne de rang pour les SDD et d-DNNF structurés.
- Cas SAT à deux occurrences par élimination de Davis et Putnam ; coupure degré deux contre degré trois d’Ehrenfeucht 1990, et numéro du rapport.
- Chapitres 1 à 5 du mémoire Laakkonen 2022b, et ses diagrammes, illisibles dans le texte extrait (à relire sur l’image) ; diagrammes de l’annexe B de Koch 2023 et diagrammes de Vollmeier 2025, non lus sur l’image ; preuve et fichiers Lean de Ryan 2026, non relus ; plafond 2^{N/9} de la méthode des prix, calcul du lead sans relecture ; chapitres 1 à 3 et 5 à 9 de Codsi 2022 ; rang exact de deux tenseurs CCZ ; lieu de publication de Lovitz 2022 et de Montanaro 2017 ; constante de Huang 2019.
- Fin des deux articles de Ganian, Ramanujan et Szeider, lus sur leurs 100 000 premiers caractères ; volume de Sæther 2015 ; pages de Bova 2016.
- Records classiques en nombre de clauses (Hirsch, Yamamoto, Chu, Xiao et Zhang ; Wang et Gu ; Zhou et coauteurs) : chiffres lus dans d’autres articles, sources non ouvertes, non versées à la bibliographie.
- Non consultés : Bova et coauteurs à SAT 2015, Razgon, Slivovsky et Szeider sur la largeur de clique, les arbres de portes dérobées de Samer et Szeider, Cohen et coauteurs sur les motifs interdits, Kschischang et Sorokine, Hliněný et Whittle, Kolaitis et Vardi, Markov et Shi, O’Gorman, Dudek et coauteurs sur les tenseurs, Bravyi et Gosset, Holant et portes d’appariement (Valiant ; Cai, Lu et Xia).

## Sources

Statuts : `[lu]` page ouverte par le bibliothécaire (résumé, notice ou texte partiel), `[résumé seulement]` notice ou extrait de recherche. Le détail par travail est dans [la bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-06-route-blocs.csv).

- **Algèbre universelle.** Baker et Pixley 1975 `[résumé seulement]` ; Jeavons 1998 `[résumé seulement]` ; Feder 1998 `[résumé seulement]` ; Berman 2010 `[résumé seulement]` ; Idziak 2010 `[résumé seulement]` ; Bulatov et Dalmau 2006 `[résumé seulement]` ; Creignou 2008 `[résumé seulement]` ; Liberatore 2020 `[lu en partie]` ; Lagerkvist 2017 `[résumé seulement]` ; Schaefer 1978 `[de mémoire]`.
- **Largeurs.** Grohe 2007, Marx 2010, Marx 2013 `[résumé seulement]` ; Sæther 2015 `[lu, résumé]` ; Samer 2010, Fischer 2008, Ganian 2013, Paulusma 2016 `[résumé seulement]` ; Amarilli 2020 `[lu, résumé]` ; Lokshtanov 2010 `[résumé seulement]` ; Alekhnovich 2011, Brault-Baron 2015 `[résumé seulement]`.
- **Classes hybrides.** Ganian 2016 `[lu en partie]` ; Ganian 2017 `[lu en partie]` ; Gaspers 2017 `[résumé seulement]` ; Cooper 2017 `[lu, résumé]`.
- **Codes.** Forney 2001, Muder 1988, Lafferty 1999, Kashyap 2008, Kashyap 2007, Kashyap 2009, Koetter 2003, Wiberg 1995, Shany 2000 `[résumé seulement]` ; Calderbank 1999 `[lu, notice]` ; Halford 2006 `[lu, résumé]`.
- **Faisceaux et cohérence.** Abramsky 2011, Abramsky 2012, Abramsky 2015 `[résumé seulement]` ; Ó Conghaile 2022 `[lu, résumé]` ; Lichter 2025 `[lu, introduction]` ; Gkantzounis 2026 `[lu, résumé]` ; Berkholz 2017, Brakensiek 2020, Ciardo 2023, Dalmau 2024, Barto 2014 `[résumé seulement]` ; Atserias, Bulatov et Dalmau 2007 `[résumé seulement]` ; Atserias 2009 `[résumé seulement]`.
- **Matroïdes delta.** Feder 2001, Dalmau 2003, Dvořák 2015, Kazda 2019, Tovey 1984 `[résumé seulement]`.
- **Communication et topologie.** Bova 2016, Pipatsrisawat 2010, Beame 2015, Ďuriš 2004 `[résumé seulement]` ; de Colnet, Szeider et Zhang (IJCAI 2024, déjà cité par la fiche 19, ligne BIB-01806) `[lu, résumé]` ; Krokhin 2023, Schnider 2024, Meyer 2025, Gopalan 2009 `[résumé seulement]`.
- **Tenseurs et rang de stabilisateur.** Laakkonen 2022 `[lu]` ; Laakkonen 2023 `[résumé seulement]` ; Laakkonen 2022b `[lu en partie : résumé, p. 26-27, chapitres 6 et 7, conclusion]` ; Koch 2023 `[lu en entier le 8 décembre, diagrammes (D1) à (D6) sur l’image]` ; Vollmeier 2025 `[lu : chapitres 4, 5 et 7, section 13]` ; Ryan 2026 `[lu : page du dépôt et texte ; Lean non lu]` ; OpenAI 2026 `[énoncé seulement, d’après Ryan 2026]` ; Iwama 1989, Lozinskii 1992 `[non lus]` ; Codsi 2022 `[lu en partie : table des matières, section 4.2, p. 35, 40, 54, annexe A.1]` ; de Beaudrap 2020 `[lu, résumé]` ; Biamonte 2015, Kourtis 2019 `[résumé seulement]` ; Bravyi 2016 `[résumé seulement]` ; Bravyi 2019 `[lu en partie]` ; Qassim 2021 `[lu, résumé]` ; Kissinger 2022, Peleg 2022, Lovitz 2022, Mehraban 2024 `[résumé seulement]` ; Sinha 2026, Labib 2026, Huang 2019 `[lu, résumé]` ; Dawson 2005, Montanaro 2017 `[lu, résumé]` ; Ehrenfeucht 1990 `[lu, page de résumé]` ; Arvind 2021 `[lu, résumé]` ; Lokshtanov 2017, Dinur 2021 `[résumé seulement]` ; Jain 2026 `[lu, résumé]`.

## Pièces

[[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Fiche 64]] · [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Fiche 65]] · [[1 - Fiches de fond/17-clauses-mixtes|Fiche 17]] · [[1 - Fiches de fond/19-comptage-structure|Fiche 19]] · [[1 - Fiches de fond/16-coupures-affines|Fiche 16]] · [[1 - Fiches de fond/14-limites-compression|Fiche 14]] · [Mémoire des échecs, C-333 et C-348](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) · [Sondages](../../../laboratoire/07_EXPERIMENTS/route-blocs-2026-12-06) · [Bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-06-route-blocs.csv) · [Complément du 7 décembre](../../../memoire/bibliographie-a-integrer/2026-12-07-route-blocs-complement.csv) · [Lecture du 8 décembre sur les chevauchements](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-08-chevauchements.md) · [Bibliographie du 8 décembre](../../../memoire/bibliographie-a-integrer/2026-12-08-route-blocs-chevauchements.csv)

## Liaisons

- précise : [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Comment décider avec de nombreux états partagés entre blocs ?]] (précise l’ingrédient qui a manqué à l’arrêt des cercles XOR, un écart démontré avec le traitement direct, et montre que 2-CNF et affine n’ont pas de notation commune, ce qui borne le recollement par interfaces de)
- précise : [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Quand un arbre de clauses se résume-t-il à une clause de frontière ?]] (précise pourquoi le direct égale la projection sur les arbres : deux occurrences opposées par variable placent dans une classe polynomiale connue la famille de)
- prolonge : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (prolonge par les décompositions publiées en termes stabilisateurs, trois termes pour deux clauses binaires et cinq pour trois, l’inclusion-exclusion sur clauses mixtes de)
- précise : [[1 - Fiches de fond/19-comptage-structure|Quelle amélioration viser sur le comptage de clauses et de parités ?]] (précise par une famille à largeur croissante, parités de largeur quelconque et clauses binaires, où des décompositions déjà publiées battent la référence, la cible posée dans)
- compare : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (relie le rang de coupure aux représentations structurées qu’il borne, OBDD, SDD et d-DNNF, que l’élimination de Gauss contourne, question laissée ouverte dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-symetries-des-contraintes-du-carnet|Le carnet a-t-il réussi grâce au type de contrainte ou à la forme de l’instance ?]] (s'appuie sur le classement de Schaefer des contraintes du carnet pour montrer que les deux îles faciles de la route engendrent ensemble toutes les relations, à partir de)
- compare : [[1 - Fiches de fond/23-largeur-clique-privee|Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?]] (rapproche de la ps-largeur publiée, mesure exacte des états à retenir à une coupure, les clés positives de)
- précise : [[2 - Constatations du laboratoire/2026-12-08-deux-clauses-ternaires-exigent-quatre-termes|Deux clauses à trois littéraux se comptent-elles en moins de quatre termes sommables ?]] (précise que les trois cas de rang trois avec chevauchement s'écrivent sans phase, par inclusion-exclusion)
- compare : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (rapproche le rang exponentiel d'un système facile du nombre exponentiel de termes pour des clauses sans variable commune (Ryan 2026))

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md`](../../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md)
