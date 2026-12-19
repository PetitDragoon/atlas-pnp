# Passe « objet manquant » · N, bibliothécaire : antériorité des énoncés de G-B et G-C, et bibliographie de G-C

Statut — Remise de l'agent N (Claude Opus, contexte neuf), 11 décembre 2026. Carnet interrogé par les mots et par le sens, puis recherche web sur les pages de résumé (arXiv, ECCC, Dagstuhl, éditeurs, notices). Aucun PDF ouvert, aucun fichier téléchargé. Les preuves de G-B et G-C ne sont pas vérifiées ici : un autre agent s'en charge. « Non trouvé » ne veut jamais dire « nouveau ».  
Relevé — 2026-12-11  
Mots-clés — antériorité, semi-anneau, provenance, NP[S], Kostolányi, Schwartz–Zippel tropical, Grigoriev–Podolskii, polynômes de treillis, Marichal, Lubell, algébrisation, relativisation affine, polytope de Newton, propagation de polytopes, Martin–Rardin–Campbell, Balas, Kaibel–Loos, éléments complémentés, Golan, Coppersmith–Grossman, Shende–Prasad–Markov–Hayes, Birget, multiplicité, cône tangent  
Concepts — barriere, transfert, meta, modele, verification

## Questions et réponses

**Les énoncés de G-B et G-C sur les lectures dans un semi-anneau sont-ils déjà publiés ?** Pour la plupart, leurs briques le sont, pas leurs énoncés assemblés. La factorisation par ℕ[X] (G-C 1(a)) est publiée (Green, Karvounarakis et Tannen 2007). Tous les autres énoncés ont un voisin publié, sauf la conjecture 2.4 de G-C, le lemme du cône tangent (G-C 5.2) et l'identité des sensibilités (G-C 5.4), que je n'ai pas trouvés.

**Existe-t-il un « Schwartz–Zippel tropical » qui contredise ou devance les théorèmes B, T et 2.2 ?** Il existe un analogue publié, d'une autre nature. Grigoriev et Podolskii 2020 bornent le nombre de *racines tropicales* (maximum atteint deux fois) d'un polynôme de degré d sur Sⁿ par |S|ⁿ − (|S| − d)ⁿ. Cette borne permet à un polynôme non nul de s'annuler sur presque tout Sⁿ, ce qui va dans le sens de G-B et G-C. Mais leur notion est l'annulation tropicale d'un seul polynôme, pas l'égalité de deux fonctions. Je n'ai trouvé ni code de Reed–Muller idempotent, ni épreuve de somme sur un semi-anneau idempotent.

**La référence Martin, Rardin et Campbell 1990, porteuse pour K-N2, est-elle juste ?** Oui pour la notice : R. Kipp Martin, Ronald L. Rardin et Brian A. Campbell, *Polyhedral characterization of discrete dynamic programming*, Operations Research 38(1), 1990, p. 127–138, doi:10.1287/opre.38.1.127. Le contenu, lu sur le résumé et dans une citation secondaire, est une description polyédrale des programmes dynamiques par des flots dans un hypergraphe. Elle est intègre sous une hypothèse d'« ensembles de référence ». G-B l'invoque pour les circuits avec partage : il faut encore vérifier que cette hypothèse est remplie, PDF non ouvert.

## Ce que le carnet savait déjà

Recherche par le sens, `python3 -I ~/.claude/skills/second-cerveau-ia/scripts/mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 10`, 11 décembre 2026 :
- « semi-anneau idempotent tropical test d'identité de polynômes Schwartz-Zippel » : familles de veille OpenAI 141, 047, 058, 036, 177, 207, 107, 195, 205, et la fiche IP = PSPACE. Aucune ne traite d'identité de polynômes tropicaux ou idempotents.
- « classes de complexité sur semi-anneau NP[S] provenance comptage pondéré » : famille 107, « formes de P contre NP », famille 036, le dépôt 45ck, la glace, la magnification. Rien sur NP[S] dans les fiches. En revanche, le rapport [GA-bibliotheque.md](GA-bibliotheque.md) de cette passe a déjà relevé Kostolányi, Eiter et Kiesel, Badia et coauteurs, et la provenance de Green, Karvounarakis et Tannen.
- « polytope de Newton circuit somme de Minkowski complexité d'extension programmation dynamique » : famille 109, la résolution VP ≠ VNP par la géométrie métrique, pequalnp (portes non cliques), la parité hors de AC⁰[p]. Rien sur une lecture des circuits par polytopes.
- « groupe engendré par les portes réversibles Toffoli groupe alterné Barrington » : familles 253, 279, 327, 149, fiche 49 (parité par groupes de portes, sans rapport : lue, elle traite de clauses), fiche 58.

Par les mots (`grep` dans `fiches/`, `laboratoire/02_LITERATURE/`, `memoire/bibliographie.csv`) : « Kostolányi », « Coppersmith », « Rardin », « Podolskii », « tropical », « idempotent ».
- L'inventaire du 9 décembre a déjà proposé la lecture du calcul réversible dans Alt(2ⁿ) : transformation T3 de [C-sans-carnet](../inventaire-transformations-globales-2026-12-09/C-sans-carnet.md), distance dans un graphe de Schreier. [E1](../inventaire-transformations-globales-2026-12-09/E1-anteriorite-B-C.md) l'a jugée « voisine » de Birget 2007 et des groupes de Thompson. La proposition 6 de G-C reprend ce dictionnaire en remplaçant la distance par le couple ombre et tranche.
- Le registre maître contient déjà Coppersmith et Grossman 1975, Aydınlıoğlu et Bach 2018, Birget 2004, 2006 et 2007, Helfgott et Seress 2014, Kassabov 2007, Gowers 1996, Brodsky et Hoory 2008, Megiddo et Papadimitriou 1991, Tardos 1988, Zaslavsky 1975, Schwartz 1980, Zippel 1979, Loomis et Whitney 1949, Kayal 2012, Dvir 2009.
- Il ne contient pas Martin, Rardin et Campbell 1990, ni Grigoriev et Podolskii 2020, Marichal 2006, Golan 1999, Pachter et Sturmfels 2004, Hrubeš et Yehudayoff 2021, Kaibel et Loos 2010.

En bref : le carnet avait Kostolányi et la provenance (par GA, le même jour), et la lecture par Alt(2ⁿ) (inventaire). Il n'avait rien sur le Schwartz–Zippel tropical, les polynômes de treillis, la propagation de polytopes ni les éléments complémentés d'un semi-anneau.

## Tableau des verdicts

| Énoncé | Verdict | Source la plus proche | Écart |
|---|---|---|---|
| G-B, théorème A (la somme ne lit que ι(N) ; ∃ exactement ⇔ idempotence) | voisin publié | Kostolányi 2024 ; Green, Karvounarakis et Tannen 2007 ; congruences de ℕ classiques | NP[𝔹] = NP, NP[ℕ] = #P, NP[𝔽₂] = ⊕P sont publiés ; la trichotomie « compte exact, compte modulaire, idempotent » et l'équivalence « garder ∃ exactement ⇔ 1 ⊕ 1 = 1 » ne sont pas énoncées telles quelles dans ce que j'ai lu |
| G-C, prop. 1(a) (factorisation par ℕ[X]) | publié | Green, Karvounarakis et Tannen 2007 | aucun : ℕ[X] y est le semi-anneau de provenance universel |
| G-C, prop. 1(b) (∃ ⇔ idempotence) | voisin publié | comme A | même écart que A |
| G-C, prop. 1(c) (négation fidèle ⇒ algèbre de Boole) | voisin publié | Golan 1999, chap. 5 ; Furusawa et Struth 2014 ; Stone 1936 | les éléments complémentés forment une algèbre de Boole : publié dans d'autres cadres ; la conclusion « la lecture ne voit plus que la fonction » non trouvée |
| G-C, prop. 1(d) (𝔹[X], monômes fantômes) | voisin publié | Green 2011 (𝔹[X] dans la hiérarchie de provenance) | 𝔹[X] y est étudié pour l'inclusion de requêtes, pas pour les circuits |
| G-C, prop. 1(e) (la relation manquante est la résolution) | non trouvé | — | requêtes plus bas |
| G-B, théorème B et corollaire B′ | voisin publié | Grigoriev et Podolskii 2020 | autre notion (racines tropicales) ; mélanges additifs non trouvés |
| G-B, proposition T (pas de Schwartz–Zippel dans max-plus) | voisin publié | Grigoriev et Podolskii 2020, § 4 | ils comptent les racines d'un polynôme ; T compare deux fonctions de sommes booléennes différentes |
| G-B, théorème C (treillis distributif : transparence, coût 2^N) | voisin publié | Stone 1936, Birkhoff 1937 (représentation) | (C1) et (C2) sont la représentation classique ; (C3) et (C4) non trouvés |
| G-C, prop. 2 (théorèmes 2.1 et 2.2) | voisin publié | Marichal 2006 ; Lubell 1966 | Marichal donne la loi d'un polynôme de treillis en variables indépendantes ; « distance = mesure de Lubell du désaccord » non trouvé |
| G-C, conjecture 2.4 (pas de Reed–Muller idempotent) | non trouvé | — | requêtes plus bas |
| G-B, théorème E (extension sommatoire, moitié facile) | voisin publié | Aaronson et Wigderson 2008 ; Impagliazzo, Kabanets et Kolokolova 2009 ; Aydınlıoğlu et Bach 2018 | la moitié facile est publiée pour les extensions de bas degré et pour les oracles affines ; la forme « toute convention calculable en espace polynomial, sur tout semi-anneau » est une généralisation directe, non trouvée telle quelle |
| G-B, construction K-N (polytopes de Newton, enveloppe de la réunion et somme de Minkowski) | voisin publié | Pachter et Sturmfels 2004 ; Hrubeš et Yehudayoff 2021 ; Jukna 2016 ; Balas 1979 ; Martin, Rardin et Campbell 1990 ; Kaibel et Loos 2010 ; Yannakakis 1991 | le semi-anneau des polytopes et sa propagation le long d'un calcul somme-produit sont publiés ; les morphismes ev_x par faces de l'orthant, ∃ comme complémentarité et la « barrière de tropicalisation » non trouvés |
| G-C, prop. 6 (ombres et tranches dans Alt(2^N)) | voisin publié | Coppersmith et Grossman 1975 ; Shende, Prasad, Markov et Hayes 2003 ; Bennett 1973 ; Birget 2004, 2006 ; inventaire T3 | le dictionnaire mot ↔ circuit est publié ; la paire « ombre (projection) contre tranche » comme reformulation de NP contre P/poly non trouvée |
| G-C, lemmes 5.2 et 5.4 (cône tangent, Unique-SAT, sensibilités) | non trouvé | voisins : Valiant et Vazirani 1986 ; Dvir, Kopparty, Saraf et Sudan 2009 ; Sauermann et Wigderson 2020 | requêtes plus bas |

## Détail par énoncé

### G-B, théorème A, et G-C, proposition 1(a) et 1(b)

- **Kostolányi 2024** (*Weighted Automata and Logics Meet Computational Complexity*, Information and Computation 301, article 105213 ; [arXiv:2312.10810](https://arxiv.org/abs/2312.10810)) [résumé, et section 4 lue par GA]. NP[S] est défini par des machines de Turing pondérées sur S, et NP[𝔹] = NP. GA relève NP[ℕ] = #P, NP[𝔽₂] = ⊕P, MOD_kP par ℤ/kℤ, OptP par max-plus (section 4). Kostolányi montre aussi que FP[S] = NP[S] passe aux semi-anneaux quotients. C'est le cadre de A.
- **Green, Karvounarakis et Tannen 2007** (*Provenance semirings*, PODS 2007) [résumé relevé par GA]. ℕ[X] est la provenance la plus générale : tout calcul somme-produit se factorise par lui. C'est exactement G-C 1(a). L'identité (A1) de G-B, « la somme sur les points booléens vaut ι(N) », en est le cas particulier où l'on évalue chaque variable dans {0, 1}.
- **Congruences de ℕ** (A2). Un monoïde monogène est ℕ ou un monoïde cyclique d'indice t et de période q : c'est classique en théorie des semigroupes. Je n'ai pas rouvert de manuel pour en donner la source exacte.
- **Écart.** Je n'ai lu nulle part l'équivalence « garder ∃ exactement ⇔ 1 ⊕ 1 = 1 » posée comme un critère sur les lectures, ni la trichotomie de G-B (A3 à A5). Ses pièces sont élémentaires. GA note en plus qu'aucun de ces travaux ne traite de relativisation.

Requêtes : « Kostolányi Weighted automata and logics meet computational complexity NP[S] semiring » ; « Green Containment of conjunctive queries on annotated relations B[X] Why(X) PosBool ».

### G-C, proposition 1(c) à 1(e)

- **Golan 1999** (*Semirings and their Applications*, Kluwer ; chapitre 5, « Complemented Elements in Semirings », p. 59–63, doi:10.1007/978-94-015-9333-5_5) [notice seulement]. Le chapitre étudie les éléments complémentés d'un semi-anneau. Je n'ai pas lu son énoncé.
- **Furusawa et Struth 2014** (*Concurrent Dynamic Algebra*, [arXiv:1407.5819](https://arxiv.org/abs/1407.5819)) [extrait relevé par le moteur]. Dans leurs trioïdes, les éléments complémentés sont idempotents. Ils montrent que sommes et produits d'éléments complémentés le restent, et en tirent une algèbre de Boole. C'est l'argument de 1(c), points 1 et 2, dans un cadre voisin.
- **Stone 1936** : la séparation par les homomorphismes vers 𝔹 (points 3 et 4).
- **Green 2011** (*Containment of conjunctive queries on annotated relations*, Theory of Computing Systems ; ICDT 2009) [résumé]. 𝔹[X], Why(X), PosBool(X) et Lin(X) y sont rangés dans une hiérarchie sous ℕ[X]. C'est le semi-anneau de 1(d), étudié pour l'inclusion de requêtes conjonctives.
- **1(e), « la relation manquante est la résolution »** : non trouvé. Requêtes : « complemented elements of a commutative idempotent semiring form a Boolean algebra » ; « Green Containment of conjunctive queries B[X] Why(X) PosBool provenance semiring hierarchy ». Aucune page lue ne relie un quotient de 𝔹[X] par x ⊕ x̄ = 1 à la règle de résolution.

### G-B, théorème B, corollaire B′, proposition T

- **Grigoriev et Podolskii 2020** (*Tropical Combinatorial Nullstellensatz and Sparse Polynomials*, Foundations of Computational Mathematics 20, p. 753–781, doi:10.1007/s10208-019-09431-1 ; [arXiv:1706.00080](https://arxiv.org/abs/1706.00080), titre de la v1 : « … and Fewnomials Testing » ; résumé étendu à FCT 2017) [HTML ar5iv lu en partie].
  - Une racine tropicale est un point où le maximum est atteint par au moins deux monômes (section 2).
  - Leur « analogue tropical du lemme de Schwartz–Zippel » (section 4, théorème 7 et corollaire 8) borne le nombre de racines sur Tⁿ par |T|ⁿ − (|T| − d)ⁿ, contre d|T|^{n−1} dans le cas classique.
  - Ils traitent aussi les ensembles de test universels pour les polynômes creux.
- **Écart avec T.** La borne de Grigoriev et Podolskii laisse un polynôme tropical non nul de degré d s'annuler (au sens tropical) sur une fraction 1 − (1 − d/|T|)ⁿ de Tⁿ, proche de 1. C'est l'esprit de T : pas d'amplification. Mais T porte sur l'*égalité de deux fonctions* max-plus dont les sommes booléennes diffèrent, pas sur la racine tropicale d'un polynôme. L'énoncé de T, et l'argument par croissance des applications additives d'une chaîne (B), ne sont pas dans les parties lues.
- **Ce qui borde le sujet.** Grigoriev et Podolskii 2012 (*Complexity of tropical and min-plus linear prevarieties*, [arXiv:1204.4578](https://arxiv.org/abs/1204.4578), notice lue, revue non relevée) : l'équivalence de deux systèmes linéaires tropicaux se ramène aux jeux à paiement moyen, dans NP ∩ coNP (d'après le résumé relevé par le moteur).

Requêtes : « tropical polynomial identity testing max-plus polynomials equivalence complexity Grigoriev Podolskii » ; « Schwartz-Zippel lemma tropical polynomials idempotent semiring analogue » ; « interactive proof sum-check over semiring idempotent tropical arithmetization » (rien : la page la plus proche est une épreuve de somme approchée sur des structures métriques, ePrint 2025/2152, hors sujet).

### G-B, théorème C, et G-C, proposition 2 (théorèmes 2.1 et 2.2)

- **Marichal 2006** (*Cumulative distribution functions and moments of lattice polynomials*, Statistics & Probability Letters 76, p. 1273–1279) [notice et résumé]. Il donne en forme close la fonction de répartition et les moments d'un polynôme de treillis en variables aléatoires indépendantes, statistiques d'ordre comprises. Le théorème 2.1 de G-C calcule P[f♯(x) ≠ g♯(x)] pour x uniforme sur [0,1]ⁿ. C'est un calcul de même nature, dont Marichal donne l'outil, mais pas la formule « chaîne aléatoire qui rencontre D ».
- **Lubell 1966** : l'argument des chaînes maximales aléatoires, que G-C cite lui-même.
- **Stone 1936, Birkhoff 1937, Dilworth 1950** : représentation et décomposition en chaînes, utilisées par G-B (C1, C4) et G-C (2.2).
- **Écart.** La lecture « la distance de deux extensions de treillis est la mesure de Lubell de l'ensemble de désaccord », et son contraste avec Schwartz–Zippel, ne sont pas trouvés. Les énoncés (C3) et (C4) de G-B ne le sont pas non plus.

Requêtes : « Marichal Cumulative distribution functions and moments of lattice polynomials » ; « Schwartz-Zippel lemma tropical polynomials idempotent semiring analogue ».

### G-C, conjecture 2.4 · « pas de Reed–Muller idempotent »

**Non trouvé.** Requêtes :
- « tropical Reed-Muller codes OR "idempotent semiring" codes minimum distance max-plus evaluation codes » : seulement des codes d'évaluation classiques ;
- « interactive proof sum-check over semiring idempotent tropical arithmetization » ;
- « Schwartz-Zippel lemma tropical polynomials idempotent semiring analogue ».

Le voisin le plus proche est Grigoriev et Podolskii 2020. Leur borne de racines tropicales est compatible avec la conjecture dans le cas tropical, mais elle porte sur une autre notion de désaccord. Elle ne la démontre pas : les deux énoncés ne sont pas comparables tels quels.

### G-B, théorème E

- **Aaronson et Wigderson 2008** (*Algebrization: A New Barrier in Complexity Theory*, [ECCC TR08-005](https://eccc.weizmann.ac.il/report/2008/005/), STOC 2008 ; ACM TOCT 1(1), 2009) [résumé]. La machine simulatrice reçoit l'extension de bas degré de l'oracle. P contre NP demande des techniques non algébrisantes. Le résumé ne dit pas comment est construit l'oracle de la moitié facile. G-B dit que c'est par un oracle PSPACE-complet, ce que je n'ai pas lu (PDF non ouvert).
- **Impagliazzo, Kabanets et Kolokolova 2009** (*An axiomatic approach to algebrization*, STOC 2009) [notice seulement, déjà au registre maître].
- **Aydınlıoğlu et Bach 2018** (*Affine Relativization: Unifying the Algebrization and Relativization Barriers*, [ECCC TR16-040](https://eccc.weizmann.ac.il/report/2016/040), ACM TOCT 10(1), 2018, doi:10.1145/3170704) [résumé]. Les oracles affines sont l'image de la fonction caractéristique d'un langage par un code correcteur particulier. Le résumé n'évoque pas P contre NP : il nomme NEXP contre P/poly parmi les énoncés sans preuve affinement relativisante.
- **Écart.** Un oracle affine est l'image d'une table par un code linéaire, donc une somme pondérée sur les points de l'oracle : c'est une convention sommatoire au sens R2 de G-B, sur un corps. Le théorème E l'étend à tout semi-anneau et à toute convention calculable en espace polynomial. Sa preuve suit la moitié facile de Baker, Gill et Solovay. La généralisation n'est pas trouvée telle quelle, mais le mécanisme est publié.

Requêtes : « Aydinlioglu Bach Affine relativization: unifying the algebrization and relativization barriers » ; page ECCC TR08-005.

### G-B, construction K-N et la référence Martin, Rardin et Campbell

- **Semi-anneau des polytopes.** Le polytope de Newton d'un produit est la somme de Minkowski, celui d'une somme à coefficients positifs est l'enveloppe de la réunion.
  - Pachter et Sturmfels 2004 (*Parametric inference for biological sequence analysis*, PNAS, doi:10.1073/pnas.0406011101 ; [arXiv:q-bio/0401033](https://arxiv.org/abs/q-bio/0401033)) [résumé] en font un algorithme : la « propagation de polytopes », analogue polyédral de l'algorithme somme-produit, calcule le polytope de Newton d'une observation porte par porte. C'est le dictionnaire de K-N, appliqué aux modèles graphiques.
  - Hrubeš et Yehudayoff 2021 (*Shadows of Newton Polytopes*, CCC 2021, LIPIcs 200, 9:1–9:23, doi:10.4230/LIPIcs.CCC.2021.9) [résumé] bornent la taille des circuits arithmétiques monotones par la « complexité d'ombre » du polytope de Newton : le nombre maximal de sommets d'une projection plane. C'est une borne inférieure de circuits obtenue par la lecture polytope, donc le voisin le plus proche de l'usage visé par K-N.
  - Jukna 2016 (*Tropical Complexity, Sidon Sets, and Dynamic Programming*, SIAM J. Discrete Math. 30(4), p. 2064–2085, doi:10.1137/16M1064738) [résumé] : la plupart des programmes dynamiques sont des circuits tropicaux.
- **Formulations étendues pour ⊕ et ⊗.**
  - Balas 1979 (*Disjunctive programming*) : enveloppe d'une réunion de polyèdres.
  - **Martin, Rardin et Campbell 1990** (*Polyhedral characterization of discrete dynamic programming*, Operations Research 38(1), p. 127–138, doi:10.1287/opre.38.1.127) [résumé, notices INFORMS et RePEc ; PDF non ouvert]. Notice exacte : les trois auteurs, le titre, la revue et l'année que donne G-B sont justes. Le cadre général de programmes dynamiques discrets fournit une description polyédrale de chaque modèle, par un changement de variables. Une citation secondaire, relevée par le moteur dans le panorama de Kaibel 2011 (*Extended Formulations in Combinatorial Optimization*, Optima 85 ; [arXiv:1104.1023](https://arxiv.org/abs/1104.1023), texte non ouvert), précise le résultat : positivité et contraintes de flot décrivent l'enveloppe des vecteurs caractéristiques d'hyperchemins, sous une condition d'ensembles de référence sur les nœuds.
  - Kaibel et Loos 2010 (*Branched polyhedral systems*, IPCO 2010) [résumé] généralisent à la fois Balas et Martin, Rardin et Campbell.
- **État de la référence porteuse.** La référence existe et va dans le sens de K-N2 (⇒, circuits) : un circuit avec partage est un hypergraphe orienté acyclique dont les hyperchemins sont les arbres d'analyse. Mais la condition d'ensembles de référence est une hypothèse. Elle sert à l'intégrité dans l'espace des hyperarcs. Que la *projection* sur les littéraux donne exactement P_C pour un circuit quelconque, partage et x ∧ x compris, reste à vérifier sur le texte. `[Inférence de N, à faire vérifier]` Une formulation par flots, où une porte ⊗ transmet son flux entier à ses deux entrées, semble donner directement une formulation étendue de taille O(s) de P_C. Ce point relève du vérificateur des preuves, pas de l'antériorité.
- **Non trouvé.** Les morphismes ev_x par intersection avec les faces F_x de l'orthant (K-N1), la lecture de ∃ comme contrainte de complémentarité suivie d'une projection, la « barrière de tropicalisation » et l'énoncé « NP ⊄ NC¹ ⇔ tout polytope qui représente SAT a une complexité d'extension superpolynomiale ». La difficulté des problèmes linéaires de complémentarité, que G-B dit classique, est bien publiée : Chung 1989 (*NP-completeness of the linear complementarity problem*, JOTA 60, p. 393–399) [notice MaRDI].

Requêtes : « Martin Rardin Campbell 1990 Polyhedral characterization of discrete dynamic programming » ; « extension complexity Newton polytope monotone arithmetic circuit Minkowski sum convex hull union extended formulation circuit size » ; « "polytope circuits" OR "circuits of polytopes" convex hull union Minkowski sum lower bounds » ; « Kaibel Loos branched polyhedral systems » ; « Newton polytope polynomial computed by monotone arithmetic circuit of size s extension complexity at most O(s) Hrubeš Yehudayoff shadows » ; « polytope propagation Pachter Sturmfels » ; « Chung 1989 NP-completeness of the linear complementarity problem ».

Un voisin de plus, relevé par le moteur et non lu : Hertrich et Loho définissent une « complexité d'extension virtuelle » par sommes de Minkowski P + Q = R, à propos de réseaux de neurones. Je ne l'inscris pas au CSV, faute de notice.

### G-C, proposition 6 · ombres et tranches

- **Coppersmith et Grossman 1975** (*Generators for certain alternating groups with applications to cryptography*, SIAM J. Appl. Math. 29(4), p. 624–627, doi:10.1137/0129051) [notice et résumé]. Le résultat porte sur les permutations engendrées par une famille de chiffrements par blocs, qui forment le groupe alterné. **Correction d'attribution.** L'énoncé précis « NOT, CNOT et Toffoli engendrent toutes les permutations paires de {0,1}^N, sans fil auxiliaire » est dans Shende, Prasad, Markov et Hayes 2003 (*Synthesis of reversible logic circuits*, IEEE TCAD 22(6) ; [arXiv:quant-ph/0207001](https://arxiv.org/abs/quant-ph/0207001)) [extraits relevés par le moteur]. Coppersmith et Grossman sont l'antécédent de théorie des groupes.
- **Bennett 1973** : calcul réversible à auxiliaires propres (lemme 6.1).
- **Birget 2004 et 2006** (*Circuits, coNP-completeness, and the groups of Richard Thompson*, [arXiv:math/0310335](https://arxiv.org/abs/math/0310335), publié sous le titre *Circuits, the groups of Richard Thompson, and coNP-completeness*, IJAC 16(1), 2006, p. 35–90) [résumé]. Birget simule les circuits par des éléments du groupe de Thompson–Higman G₃,₁, et obtient un groupe de présentation finie à problème du mot coNP-complet. Avec Birget 2007 (distorsion et permutations à sens unique), relevé par E1, c'est le voisin le plus proche d'une lecture « P contre NP par mots de groupe ».
- **Inventaire, transformation T3** : même dictionnaire dans Alt(2ⁿ), mesuré par une distance de Schreier.
- **Écart.** Le couple « ombre = projection existentielle de g·H, tranche = restriction », et l'équivalence « NP ⊆ P/poly ⇔ toute ombre courte est une tranche courte », ne sont pas trouvés. G-C dit lui-même que le contenu est une reformulation de NP contre P/poly.

Requêtes : « Coppersmith Grossman 1975 Generators for certain alternating groups » ; « Aaronson Grier Schaeffer The classification of reversible bit operations Toffoli even permutations alternating group » ; « Shende Prasad Markov Hayes Synthesis of reversible logic circuits even permutation NCT » ; « Birget Circuits, coNP-completeness, and the groups of Richard Thompson ».

### G-C, lemmes 5.2 et 5.4 · ordre d'annulation et cône tangent

**Non trouvé.** Voisins :
- Valiant et Vazirani 1986 pour l'isolement ;
- Dvir, Kopparty, Saraf et Sudan 2009 pour les multiplicités ;
- une littérature récente sur l'annulation d'ordre élevé aux sommets du cube : Sauermann et Wigderson 2020, *Polynomials that vanish to high order on most of the hypercube* ([arXiv:2010.00077](https://arxiv.org/abs/2010.00077), notice lue), et Ghosh, Kayal, Nandi et Venkitesh 2023 sur les couvertures par hyperplans et polynômes à multiplicité ([arXiv:2307.16881](https://arxiv.org/abs/2307.16881), notice lue).

Ces travaux bornent le degré d'un polynôme qui s'annule à un ordre donné sur le cube. Aucun ne relie l'ordre en un sommet au nombre de témoins d'un OU arithmétique, ni le premier jet à Unique-SAT. Requête : « "order of vanishing" OR "multiplicity" at Boolean cube vertex equals number of satisfying assignments witnesses product polynomial tangent cone hyperplane arrangement Unique-SAT ».

## Références corrigées

Registre joint : [2026-12-11-passe-n.csv](../../../memoire/bibliographie-a-integrer/2026-12-11-passe-n.csv). Une ligne par travail cité dans ce rapport ou dans GC-sans-carnet.md, avec les références « de mémoire » de G-B.

**Corrections de fond (4).**
1. **G-C, « Maslov et Litvinov (années 1990) »** → Litvinov et Maslov 1998, *The correspondence principle for idempotent calculus and some computer applications*, dans *Idempotency* (J. Gunawardena éd.), Cambridge University Press, p. 420–443 ; [arXiv:math/0101021](https://arxiv.org/abs/math/0101021). Litvinov est le premier auteur.
2. **G-C, « travaux de Marichal sur les intégrales de Sugeno, vers 2009 »** → pour le théorème 2.1, le travail pertinent est Marichal 2006, *Statistics & Probability Letters* 76. Le prolongement aux polynômes de treillis pondérés (intégrales de Sugeno) est Marichal 2008, *Weighted lattice polynomials of independent random variables*, Discrete Applied Mathematics 156(5), p. 685–694 ([arXiv:0707.0953](https://arxiv.org/abs/0707.0953)).
3. **G-C, Coppersmith et Grossman 1975** : notice juste, attribution à préciser. L'énoncé « NOT, CNOT, Toffoli engendrent Alt(2^N) pour N ≥ 4 » est démontré sous cette forme par Shende, Prasad, Markov et Hayes 2003.
4. **G-C, Dvir 2008** : la prépublication date de 2008 ([arXiv:0803.2336](https://arxiv.org/abs/0803.2336)), l'article de 2009 (*Journal of the AMS* 22(4), p. 1093–1097).

**Compléments et confirmations (G-B, « de mémoire »).**
- Martin, Rardin et Campbell 1990 : confirmé, pages et DOI ajoutés, hypothèse des ensembles de référence signalée.
- Jukna 2016 : titre confirmé, SIAM J. Discrete Math. 30(4), p. 2064–2085, doi:10.1137/16M1064738.
- Göös, Kamath, Sotiraki et Zampetakis : arXiv:1912.04467 (décembre 2019), CCC 2020, LIPIcs, article 19.
- Aaronson et Wigderson : 2008 pour ECCC et STOC, 2009 pour ACM TOCT ; les deux clés sont inscrites.
- Les autres références de G-B (Stone, Birkhoff, Rådström, Balas, Yannakakis, Fiorini et coauteurs, Rothvoss, Khachiyan, Jerrum et Snir, Statman, McKinsey et Tarski, Glivenko, Kripke, Chevalley, Warning, Papadimitriou, Kolokoltsov et Maslov, Impagliazzo, Kabanets et Kolokolova) sont reprises du registre de G-B. Leurs notices concordent avec ce que je connais, mais je ne les ai pas rouvertes sur le web. Le CSV les marque « non revérifié par N ».

**Références de G-C confirmées sans changement** (notice consultée ici ou déjà au registre maître avec la même notice) : Green, Karvounarakis et Tannen 2007 ; Tardos 1988 ; Jerrum et Snir 1982 ; Lubell 1966 ; Megiddo et Papadimitriou 1991 ; Valiant et Vazirani 1986 ; Zaslavsky 1975 ; Schwartz 1980 ; Zippel 1979 ; Kayal 2012 ; Bennett 1973 ; Toffoli 1980 ; Kassabov 2007 ; Gowers 1996 ; Helfgott et Seress 2014 ; Barrington 1989 ; Coppersmith et Grossman 1975 (notice) ; Lang et Weil 1954 ; Loomis et Whitney 1949 ; Hall 1935 ; Edmonds 1965. Les autres (Lovász 1983, Orlik et Solomon 1980, Adiprasito, Huh et Katz 2018, Nisan et Wigderson 1996, Barrington et Thérien 1988, Kozen 1997, Krohn et Rhodes 1965, Razborov et Rudich 1997, Brodsky et Hoory 2008) sont inscrites avec leur notice connue et le statut « notice non rouverte par N ».

## Limites

- **Aucun PDF ouvert.** Les verdicts « voisin publié » reposent sur des résumés, des notices et des extraits relevés par le moteur de recherche. Trois sources décideraient le mieux :
  - Martin, Rardin et Campbell 1990 : l'hypothèse des ensembles de référence ;
  - Grigoriev et Podolskii 2020, section 4 : la comparaison exacte avec T ;
  - Aaronson et Wigderson 2008 : la construction de la moitié facile.
- **Recherche bornée.** Une vingtaine de requêtes, en anglais. Je n'ai interrogé ni MathSciNet ni zbMATH. Les littératures de bases de données (provenance) et de recherche opérationnelle (formulations étendues) sont vastes. Un énoncé « non trouvé » peut y figurer sous un autre vocabulaire.
- **Pas de vérification des preuves.** Je ne juge pas la justesse des énoncés de G-B et G-C, seulement leur antériorité. L'inférence sur la formulation par flots (K-N) est signalée comme telle.
- **Biais.** Je suis un modèle de la même famille que G-B et G-C. Plusieurs notices de références anciennes viennent de ma mémoire et sont marquées comme telles dans le CSV.
- **Contrôle bibliographique.** `verifier_bibliographie.py --registre memoire/bibliographie-a-integrer/2026-12-11-passe-n.csv` sur GC-sans-carnet.md et ce rapport : 89 citations repérées, 88 présentes, 1 signalée. C'est un faux positif : la phrase de G-C « Megiddo–Papadimitriou et Papadimitriou 1994 » est lue comme une seule citation dont la clé serait « Megiddo 1994 ». Les deux travaux ont leur ligne (Megiddo 1991, Papadimitriou 1994). Les théorèmes nommés sans année par G-C (Kruskal–Katona, Loomis–Whitney, Alon, Lang–Weil, Hall, Sperner, Cook–Levin) ont aussi reçu une ligne. Brouwer, König et la dualité linéaire, nommés en passant, n'en ont pas.
- **Coût.** Environ 60 appels d'outils, sans sous-agent ni téléchargement. Tokens non mesurés.

## Sources

Consultées sur le web (pages de résumé ou notices) : Kostolányi 2024 ; Grigoriev et Podolskii 2020 ; Marichal 2006 ; Aaronson et Wigderson 2008 ; Aydınlıoğlu et Bach 2018 ; Martin, Rardin et Campbell 1990 ; Kaibel et Loos 2010 ; Pachter et Sturmfels 2004 ; Hrubeš et Yehudayoff 2021 ; Jukna 2016 ; Golan 1999 ; Furusawa et Struth 2014 ; Green 2011 ; Coppersmith et Grossman 1975 ; Shende, Prasad, Markov et Hayes 2003 ; Birget 2004 ; Chung 1989 ; Litvinov et Maslov 1998 ; Göös, Kamath, Sotiraki et Zampetakis 2019.

Par le carnet : Green, Karvounarakis et Tannen 2007, Kostolányi 2024 (rapport GA) ; Birget 2007, transformation T3 (inventaire et E1) ; Impagliazzo, Kabanets et Kolokolova 2009 (registre maître).
