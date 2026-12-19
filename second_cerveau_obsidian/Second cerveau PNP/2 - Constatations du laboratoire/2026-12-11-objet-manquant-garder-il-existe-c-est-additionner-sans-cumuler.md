---
aliases:
  - "L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md"
---

# L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie

Statut — Passe ciblée sans cycle, demandée par l'auteur du carnet le 11 décembre 2026. Elle fait suite à l'[[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|inventaire des transformations globales]]. Six agents Opus en contexte neuf, aux rôles séparés :
- G-A est le bibliothécaire, avec le carnet et le web ;
- G-B explore avec le carnet, sans web ;
- G-C explore seul, sans carnet ni web ;
- L contredit les trois lois de l'inventaire ;
- M contredit les preuves de G-B et de G-C ;
- N cherche l'antériorité de leurs énoncés sur le web.

Synthèse de la direction. Rien n'est inscrit au registre. Aucun PDF n'a été ouvert par les agents : les verdicts d'antériorité reposent sur des résumés, et « non trouvé » ne veut pas dire « nouveau ». Les preuves dites « démontrées » ont été relues par M seul, sans formalisation.  
Relevé — 2026-12-11  
Mots-clés — objet manquant, quantificateur existentiel, semi-anneau, idempotence, addition idempotente, comptage, ⊕P, #P, NP[S], provenance, chaîne, treillis distributif, Lubell, Schwartz–Zippel, amplification, Reed–Muller idempotent, tropical tronqué, simplification, polytope de Newton, complexité d'extension, flot sur un circuit, Martin–Rardin–Campbell, circuits réversibles, relativisation, algébrisation, vérification locale, Beals–Thakur  
Concepts — barriere, meta, transfert, modele

## Questions et réponses

**Peut-on lire un calcul en gardant « il existe » sans le changer en somme ?** Oui, mais seulement avec une addition où 1 + 1 = 1, celle du « ou ». G-B et G-C l'ont démontré indépendamment, et M a vérifié les deux preuves. Toute autre addition sur les témoins lit un nombre de témoins, exact (#P) ou réduit modulo un entier (⊕P et ses cousins).

**Et dans ce monde du « ou », que perd-on ?** L'amplification. Dans une chaîne ou un treillis distributif, deux lectures qui diffèrent sur un seul témoin coïncident presque partout : il n'y a pas d'analogue du lemme de Schwartz–Zippel, qui porte IP = PSPACE et le PCP. M l'a démontré pour tout semi-anneau que séparent K morphismes vers des chaînes (proposition M). Le seul moyen d'y échapper est un semi-anneau dont les éléments sont gros, comme les polytopes ; et alors la taille de ces éléments est la taille de circuit déguisée.

**Les trois lois de l'inventaire tiennent-elles ?** Seulement sous des formes plus étroites. Le contradicteur L les a corrigées toutes les trois, et l'objet manquant tel que je l'avais posé était mal posé : le PCP et MIP = NEXP gardent déjà « il existe » sans relativiser, mais ils algébrisent. La bonne question est donc l'algébrisation, pas la relativisation.

## En mots simples

L'inventaire du 9 décembre disait : pour transporter P contre NP dans une autre branche, on bute toujours sur trois murs, et le troisième est que l'algèbre change « il existe un témoin » en « la somme des témoins vaut ». Je voulais savoir si une lecture pouvait garder « il existe » tout en échappant aux barrières.

La réponse tient en une image. Pour garder « il existe », il faut une balance qui ne pèse pas : poser un témoin ou cent témoins donne le même résultat, « au moins un ». Mais une balance qui ne pèse pas ne voit pas non plus un tricheur : si l'on enlève un seul témoin parmi beaucoup, presque aucune pesée ne le remarque. Or toutes les preuves fortes qui échappent aux barrières (IP = PSPACE, le PCP) reposent sur une balance qui amplifie la moindre différence. Garder « il existe » et amplifier sont incompatibles, sauf à peser avec des objets énormes, et la taille de ces objets redonne exactement la difficulté de départ.

Ce n'est pas un nouveau mur infranchissable : c'est un mur précis, démontré dans un cadre précis, avec ses portes nommées.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py`, 11 décembre 2026) :
- « garder le quantificateur existentiel sans somme semi-anneau idempotent » : des fiches d'OpenAI sans rapport direct, et la [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|résolution de Riemann]], qui motivait la recherche de l'objet.
- « pas d'amplification Schwartz-Zippel tropical max-plus » : la [[2 - Constatations du laboratoire/2026-12-03-resolution-pcp-par-amplification-de-l-ecart|résolution du PCP par amplification de l'écart]], l'[[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|inventaire]], la [[2 - Constatations du laboratoire/2026-12-01-methode-magnification|magnification]]. Aucune fiche ne traitait de l'amplification dans un semi-anneau idempotent.
- « polytope de Newton complexité d'extension circuit » : la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]] et le [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|blocage sur la lecture algébrique des bits]]. Rien sur la lecture d'un circuit par polytopes.

Les agents ont aussi lu la [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|résolution d'IP = PSPACE par l'arithmétisation]], les fiches de fond [[1 - Fiches de fond/02-relativisation|02]], [[1 - Fiches de fond/03-preuves-naturelles|03]] et [[1 - Fiches de fond/04-algebrisation|04]], et la [carte des transformations et des barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md).

## Ce que la passe a établi

| Énoncé | Origine | Vérification (M) | Antériorité (N, G-A) |
|---|---|---|---|
| La somme sur le cube, dans un semi-anneau commutatif, ne lit que l'image du nombre de témoins dans ℕ ou un quotient (seuil, période) | G-B, théorème A ; G-C, proposition 1 | juste après correction (l'image est ℤ ou ℤ/n, pas seulement ℤ/p) | voisin publié : provenance (Green, Karvounarakis et Tannen 2007), classes NP[S] (Kostolányi 2024) |
| Garder ∃ exactement équivaut à 1 ⊕ 1 = 1 | G-B, A3 ; G-C, 1(b) | juste | critère non trouvé tel quel |
| Une lecture fidèle à la négation tombe dans une algèbre de Boole, donc relativise | G-C, 1(c) ; G-B, C1 | juste | publié pour l'essentiel (Golan 1999 ; Stone, Birkhoff) |
| Dans une chaîne ou un treillis distributif, pas d'amplification | G-B, B, T, C ; G-C, 2.1 et 2.2 | juste | voisin : Schwartz–Zippel tropical de Grigoriev et Podolskii 2020, qui compte des racines et non des désaccords |
| Conjecture « pas de Reed–Muller idempotent » | G-C, 2.4 | **fausse** : contre-exemple dans le tropical tronqué, distance 1/(n/2 + 1) contre 2^{−n} | non trouvée |
| Proposition M : si K morphismes vers des chaînes séparent le semi-anneau, une paire est à distance au plus K/C(n, n/2), pour toute loi | M | démontrée par M, éprouvée par script | non cherchée |
| Toute convention qui prolonge les oracles par une somme calculable en espace polynomial subit la moitié facile de l'algébrisation | G-B, E | juste après correction, et réduite à Baker–Gill–Solovay | voisin publié : Aaronson et Wigderson 2008 ; Aydınlıoğlu et Bach 2018 |
| Lecture d'un circuit par polytopes de Newton (OU donne l'enveloppe convexe de la réunion, ET la somme de Minkowski) | G-B, K-N | juste ; c'est un quotient de 𝔹[X] ; NP ⊆ P/poly ssi SAT a un représentant de complexité d'extension polynomiale, et la direction « circuits » est démontrée par M par un flot | publiée : Pachter et Sturmfels 2004 ; Hrubeš et Yehudayoff 2021 ; Martin, Rardin et Campbell 1990 |
| « Ombres et tranches » : le calcul réversible comme mot dans un groupe de permutations, ∃ comme projection | G-C, 6 | dictionnaire juste ; la réunion y est une somme idempotente, la lecture est transparente et relativise, sauf par la longueur de mot | voisins : Coppersmith et Grossman 1975 ; Shende et coauteurs 2003 ; transformation T3 de l'inventaire |
| « Loi de l'excès ou de la transparence » | G-B | mal posée ; démontrable pour les semi-anneaux à sommes courtes | — |

## Ce qui change dans les trois lois

Le contradicteur L a jugé chacune des lois de l'inventaire. Ses verdicts, que M n'a pas contredits :
1. **Traduction gratuite : tient sous une forme plus étroite.** La traduction d'un problème NP-complet transporte bien la direction P = NP. Pour P ≠ NP, elle ne transporte qu'un modèle de calcul propre à la branche d'arrivée, et ce modèle se trompe de frontière : il rend difficiles des problèmes de P (Rothvoss, Tardos) ou facile un problème NP-complet (Meyer auf der Heide, Kane et coauteurs). Cook–Reckhow fait exception. Ma phrase « trop faciles pour avoir été écrites » était fausse : quatre de ces traductions sont publiées.
2. **Copie fidèle : forme littérale fausse.** Elle est vraie pour un dictionnaire défini sur toute classe close par les règles de Cobham (Arora, Impagliazzo et Vazirani). Mais la lecture par polynômes de bas degré respecte la composition et ne relativise pas. Ce n'est pas le dictionnaire qui doit être infidèle aux oracles, c'est la preuve.
3. **Monnaie algébrique : tient sous une forme plus étroite.** L démontre qu'une lecture linéaire de ∃ sur 2ⁿ témoins est un compte (lemme L1, à faire relire). Mais la non-relativisation d'IP = PSPACE et du PCP vient du prolongement hors du cube, qui garde ∃, et non de la somme. La passe précise ce que la loi devient : **sans soustraction, pas d'amplification**, démontré pour les semi-anneaux séparés par peu de chaînes.

L'objet manquant se reformule ainsi, d'après L : une propriété des algorithmes déterministes qui soit fausse dans le monde d'un oracle QBF muni d'un prolongement de bas degré.

## La forme exacte du mur, et ses portes

`[Inférence de la direction]` Les résultats se rangent en une alternative à trois branches, pour une lecture du calcul dans un semi-anneau :
1. **L'addition n'est pas idempotente.** La lecture compte les témoins. Elle peut amplifier (Schwartz–Zippel), mais elle mène à #P ou à ⊕P, pas à NP.
2. **L'addition est idempotente, et peu de chaînes séparent le semi-anneau.** La lecture garde ∃, mais elle n'amplifie pas (proposition M), et elle relativise ou subit la moitié facile de l'algébrisation (théorème E).
3. **L'addition est idempotente, et les éléments sont gros** (polytopes, idéaux, 𝔹[X]). La lecture garde ∃ et sépare tout, mais la taille des éléments est la taille de circuit à un polynôme près (K-N corrigé) : c'est la deuxième loi sous un autre nom.

Trois portes restent ouvertes, nommées par M :
- **Le semi-anneau à seuil ℕ_{t,1}.** Il garde ∃ par décodage sans être idempotent ; c'est là que vit la construction du « cube épaissi » de G-C, qui algébrise dans ce qu'on en a démontré.
- **La longueur de mot dans « ombres et tranches ».** C'est la seule chose qui y échappe aux impossibilités, et elle bute sur les preuves naturelles.
- **Un semi-anneau idempotent non séparé par peu de chaînes, à éléments courts pour une mesure qui ne soit pas la taille de circuit.** M n'en connaît aucun. Son existence serait le « Reed–Muller idempotent » que cherchait G-C.
  - *Reformulation du 15 décembre 2026, d'après le cycle CYC-0097.* La séparation par des chaînes n'est pas nécessaire : dans tout semi-anneau idempotent fini, une évaluation du prolongement masqué distingue au plus log₂|S| témoins (C-560). Telle qu'écrite, la porte est franchie pour une seule famille par les fonctions booléennes en forme canonique, où une évaluation voit tout mais où la valeur est une compilation de la formule. La forme juste : un semi-anneau idempotent à opérations et à égalité efficaces, qui distingue G_F de H avec une probabilité notable pour toute formule satisfaisable, donne une recherche aléatoire polynomiale pour SAT, et P = NP en fournit un (C-567). Chercher cette porte, c'est chercher un algorithme pour SAT. Voir la [[2 - Constatations du laboratoire/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte|fiche du cycle 97]].

- Familles : algébrisation, combinatoire · sphère de départ : complexité et algorithmes (lecture d'un calcul qui garde le quantificateur existentiel, amplification) · sphère visée : algèbre (semi-anneaux idempotents, chaînes, treillis distributifs)

## Les lectures des PDF du 11 décembre

- La note 22 de la première version de Brown, Freedman, Lin et Susskind écarte le flot de Ricci : la proposition D4 de l'inventaire était déjà évoquée et écartée ([lecture des PDF](../../../laboratoire/02_LITERATURE/inventaire-transformations-globales-2026-12-09/lecture-pdf-2026-12-11.md)).
- Beals et Thakur 1998 demandaient quelles classes de temps ont de bonnes propriétés algébriques. Le lemme du contradicteur F de l'inventaire y répond pour P (le produit de Cauchy garde P si et seulement si Mod_q P = P). G-A n'a trouvé aucune réponse publiée, sans index de citations. Il signale qu'il faut préciser si l'on vise Mod_p ou Mod_q quand q = p^k.

## Ce qui reste à faire

Propositions de la direction, toutes en attente de l'accord de l'auteur :
1. **Écrire proprement la proposition M et le contre-exemple tropical tronqué**, les faire relire par un intervenant distinct, et chercher leur antériorité dans le test d'identité tropical. C'est le résultat le plus net de la passe.
2. **Explorer la troisième porte** : chercher un semi-anneau idempotent non séparé par peu de chaînes, à éléments courts. Une passe d'exploration à trois contextes (A, B, C) conviendrait.
3. **Relire le lemme L1 de L** (une lecture linéaire de ∃ est un compte), qui n'a pas eu de second lecteur.
4. **Le lemme de Beals et Thakur** : contrôle d'antériorité dans les travaux qui les citent, avec un index de citations.

Si l'une de ces pistes ouvre une voie de déblocage, elle se déclarera avec `pilotage.py piste --methode-de`, en citant cette fiche.

## Ce que la passe ne dit pas

- Elle ne dit rien de P contre NP lui-même : ses théorèmes portent sur des lectures du calcul, pas sur la séparation.
- Le cadre des impossibilités est celui des semi-anneaux, avec une lecture homomorphe porte par porte. Une lecture qui n'a pas cette forme n'est pas couverte.
- Les preuves n'ont eu qu'un relecteur (M) et aucune formalisation. Plusieurs énoncés sont courts et probablement folkloriques.
- Les verdicts d'antériorité reposent sur des résumés, sans PDF ni index de citations.

## Provenance et coûts

| Agent | Rôle | Tokens |
|---|---|---|
| G-A | bibliothécaire, carnet et web | 223 262 |
| G-B | exploration avec le carnet | 272 850 |
| G-C | exploration sans carnet ni web | 194 173 |
| L | contradicteur des trois lois | 203 736 |
| M | contradicteur de G-B et G-C | 245 197 |
| N | antériorité et références | 232 129 |
| **Total mesuré** | | **1 371 347** |

L'estimation initiale était de 1,2 à 1,6 million de tokens pour les quatre premiers agents ; ces quatre-là ont coûté 893 021 tokens. Le temps de la direction n'est pas compté.

## Pièces

Dossier `laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/` :
- [notes de la direction](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/notes-direction.md) ;
- [G-A, bibliothèque](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/GA-bibliotheque.md) ;
- [G-B, exploration](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/GB-exploration.md) ;
- [G-C, sans carnet](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/GC-sans-carnet.md) ;
- [L, contre les trois lois](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/L-contre-les-trois-lois.md) ;
- [M, contradicteur](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/M-contradicteur.md) ;
- [N, antériorité](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/N-anteriorite.md).

Scripts d'épreuve (hors du carnet, effaçables) : `/tmp/session` et `/tmp/session`.

## Sources

- Green, Karvounarakis, Tannen 2007, provenance semirings.
- Kostolányi 2024, classes NP[S] (arXiv 2312.10810).
- Grigoriev, Podolskii 2020, Schwartz–Zippel tropical.
- Golan 1999, semi-anneaux.
- Aaronson, Wigderson 2008, algébrisation.
- Aydınlıoğlu, Bach 2018, relativisation affine.
- Pachter, Sturmfels 2004, propagation de polytopes.
- Hrubeš, Yehudayoff 2021.
- Martin, Rardin, Campbell 1990, polyèdres de la programmation dynamique.
- Coppersmith, Grossman 1975, portes réversibles.
- Arora, Impagliazzo, Vazirani 1992, vérification locale.
- Baker, Gill, Solovay 1975, relativisation.
- Beals, Thakur 1998, classification calculatoire des nombres.
- Brown, Freedman, Lin, Susskind 2023, universalité en géométrie de complexité.

## Liaisons

- réfute : [[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|Inventaire des transformations globales · Ce qui n'a jamais été évoqué, et pourquoi c'est vide]] (contredit la forme littérale de la deuxième loi et précise les deux autres, ainsi que l'objet manquant, énoncés dans)
- éclaire : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (éclaire pourquoi l'amplification par l'arithmétisation exige une addition qui cumule les témoins, dans)
- compare : [[2 - Constatations du laboratoire/2026-12-03-resolution-pcp-par-amplification-de-l-ecart|Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ?]] (compare l'absence d'amplification dans les semi-anneaux idempotents séparés par peu de chaînes à l'amplification de l'écart de)
- s'appuie sur : [[1 - Fiches de fond/04-algebrisation|L’algébrisation étend le test de l’oracle]] (s'appuie sur la barrière que subit toute convention d'oracle prolongée par une somme calculable en espace polynomial, décrite dans)
- précise : [[1 - Fiches de fond/02-relativisation|Deux oracles donnent deux réponses à P contre NP]] (précise qu'une lecture fidèle à la négation tombe dans une algèbre de Boole et relativise, au sens de)
- compare : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (rapproche la lecture d'un circuit par polytopes de Newton, dont la taille redonne la taille de circuit, du blocage de)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-riemann-par-releves-theta-iteres|Résolution · Comment imiter sur les entiers l’annulation d’ordre élevé qui prouve l’hypothèse de Riemann sur les corps finis ?]] (compare la recherche d'un analogue de la multiplicité, qui garderait le quantificateur existentiel, au geste de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md`](../../../fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md)
