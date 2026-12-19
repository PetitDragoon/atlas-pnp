---
aliases:
  - "Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md"
---

# Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ?

Statut — Résultat publié (Dinur, ECCC TR05-046, 2005 ; *Journal of the ACM* 54 (3), 2007). Preuve lue dans le brouillon d’Arora et Barak du 8 janvier 2007 (section 18.5, p. 18.19 à 18.29), comparaison avec la preuve algébrique lue dans Arora et Barak (section 18.6) et dans Wigderson 2019 (§ 10.3), par extraction de texte, le 3 décembre 2026 ; page ECCC de Dinur lue en ligne. L’article de Dinur n’a pas été lu en entier.  
Relevé — 2026-12-03  
Mots-clés — théorème PCP, Dinur, amplification de l’écart, gap amplification, preuves vérifiables de façon probabiliste, problème de contraintes à écart, réduction CL, graphe de contraintes, graphe expanseur, marche aléatoire, puissance du graphe, affectation par pluralité, réduction d’alphabet, PCP de proximité, testeur d’affectation, code de Walsh–Hadamard, composition, Arora, Lund, Motwani, Sudan, Szegedy, Arora et Safra, polynômes de bas degré, dureté de l’approximation, doubler l’écart sans grossir  
Concepts — verification, promesse, borne

## Questions et réponses

**Comment rendre visible, par la lecture de quelques bits, une erreur qu’une preuve fausse peut cacher dans une seule contrainte sur m ?** En amplifiant l’écart pas à pas. Une instance insatisfaisable d’un problème de contraintes viole toujours au moins une contrainte sur m. Une transformation qui double la fraction de contraintes violées sans multiplier la taille par plus qu’une constante, appliquée log m fois, porte cette fraction à une constante pour une taille restée polynomiale.

**Comment Dinur double-t-elle l’écart ?** En deux temps. D’abord une puissance du graphe de contraintes, rendu expanseur : chaque variable reçoit les valeurs qu’elle « prétend » pour toute une boule autour d’elle, et chaque contrainte compare deux boules reliées par un chemin. L’écart est alors multiplié par un facteur de l’ordre de √t (lemme 18.31). Ensuite une réduction d’alphabet par un PCP de proximité, qui ramène l’alphabet à {0,1} en ne perdant qu’un facteur constant de l’écart (lemme 18.30).

**Qu’est-ce que cette preuve ne supprime pas ?** L’algèbre, entièrement. La réduction d’alphabet repose encore sur un petit PCP construit avec le code de Walsh–Hadamard, c’est-à-dire des fonctions linéaires sur GF(2) (corollaire 18.26). Arora et Barak notent que c’est la seule partie de la preuve originale qui survit dans leur exposé (p. 18.29). L’amplification ne fonctionne aussi que tant que l’écart reste sous une constante fixe ε₀.

## En mots simples

On a une longue liste de règles et une affectation qui prétend les respecter toutes. Quand l’affectation est fausse, il se peut qu’une seule règle sur un très grand nombre soit violée, et un contrôleur qui ne lit que quelques règles au hasard ne la verra presque jamais. L’idée est de réécrire le problème pour que toute affectation fausse viole beaucoup plus de règles, sans que la liste grandisse trop. Pour cela, on demande à chaque variable de donner son avis sur tout son voisinage, et l’on vérifie que deux voisinages reliés par un chemin racontent la même histoire. Comme le réseau des règles est très bien connecté, une erreur se propage dans beaucoup de voisinages et se fait prendre souvent. Ces avis s’écrivent avec beaucoup de symboles ; une seconde étape les recode en bits, au prix d’une petite perte. En répétant le tout un nombre de fois égal au logarithme de la taille, l’erreur unique devient une erreur présente partout.

## Ce qui a débloqué

- **Familles** — combinatoire, spectral
- **Sphère de départ** — complexité et algorithmes (preuves vérifiables de façon probabiliste, problèmes de contraintes à écart)
- **Transformation** — remplacer l’encodage algébrique global de la preuve (polynômes de bas degré, tests de faible degré, composition de vérificateurs) par une suite de réductions combinatoires entre instances de problèmes de contraintes, dont chacune double la fraction de contraintes violées : puissance d’un graphe expanseur, puis réduction d’alphabet
- **Sphère d’accueil** — combinatoire et graphes (graphes expanseurs, marches aléatoires, puissance de graphe), information (en appui, codes : Walsh–Hadamard, PCP de proximité)
- **Outil** — le lemme de puissance : pour une instance « gentille » (arité 2, graphe de contraintes d-régulier avec moitié de boucles, expanseur) et tout t, une instance ψᵗ d’alphabet W′ < W^{d^{5t}}, satisfaisable si ψ l’est, et telle que val(ψ) ≤ 1 − ε entraîne val(ψᵗ) ≤ 1 − (√t / (10⁵dW⁴))·ε pour ε < 1/(d√t) (Arora et Barak, lemme 18.31, p. 18.21) — ancrage : « on demande à chaque variable de donner son avis sur tout son voisinage, et l’on vérifie que deux voisinages reliés par un chemin racontent la même histoire »
- **Hypothèse qui rend l’outil applicable** — le graphe de contraintes est expanseur, régulier et à moitié fait de boucles (propriétés 1 à 3, p. 18.21), ce qu’une réduction CL simple garantit. Les boucles rendent statistiquement proches des marches de longueurs voisines (p. 18.24) ; l’expansion empêche les chemins de rester dans l’ensemble des contraintes violées (p. 18.25 à 18.26) — ancrage : « Comme le réseau des règles est très bien connecté, une erreur se propage dans beaucoup de voisinages et se fait prendre souvent. »
- **Forme d’obstacle levé** — un écart initial infime, de l’ordre de 1/m, devait devenir constant sans que la taille explose. Chaque étape doit donc améliorer l’écart d’un facteur constant pour un coût de taille seulement linéaire, ce que ni la répétition ni la composition algébrique ne donnaient sous cette forme — ancrage : « L’idée est de réécrire le problème pour que toute affectation fausse viole beaucoup plus de règles, sans que la liste grandisse trop. »
- **Ce que l’outil ne donne pas** — une preuve sans algèbre : la réduction d’alphabet utilise le code de Walsh–Hadamard (lemme 18.30 et corollaire 18.35) ; une amplification au-delà d’une constante : le lemme ne vaut que pour ε < ε₀ ; des constantes optimales de dureté d’approximation `[de mémoire]` ; une borne inférieure ni une séparation de classes : c’est une caractérisation de NP
- **Rapport aux barrières** — relativisation : échappe (Fortnow 1994, section 5.1, rapporté par la [[2 - Constatations du laboratoire/2026-12-01-methode-verification-locale|méthode de vérification locale]] : le théorème PCP ne relativise pas, en un sens fort ; non relu ici. Arora et Barak, notes du chapitre 3, p. 3.9 (73), nuancent : le statut d’un résultat fondé sur la localité du calcul dépend de la formalisation de l’accès à l’oracle) ; preuves naturelles : sans objet (caractérisation de NP, pas une borne inférieure) ; algébrisation : non analysé (Aaronson et Wigderson montrent que MIP = NEXP algébrise, théorème 3.8, rapporté par la [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|résolution d’IP = PSPACE]] ; le transport à la version réduite NP = PCP(log n, 1) et à la preuve de Dinur n’a pas été vérifié)

## Comment la preuve marche

1. Forme à écart (théorème 18.13, p. 18.8) : le théorème PCP, NP = PCP(log n, 1) (théorème 18.2, p. 18.3), équivaut à la NP-dureté de ρ-GAP qCSP pour des constantes q et ρ < 1.
2. Point de départ (p. 18.19) : une instance insatisfaisable de qCSP à m contraintes a val ≤ 1 − 1/m, donc (1 − 1/m)-GAP 3CSP est NP-dur.
3. Lemme principal (lemme 18.28, p. 18.19) : une réduction CL f (complète, taille au plus C·m, alphabet et arité constants) envoie val ≤ 1 − ε sur val ≤ 1 − 2ε, pour ε < ε₀. Appliquée log m fois, elle donne une instance de taille au plus C^{log m}·m, polynomiale, et d’écart au moins 2ε₀ (p. 18.20).
4. Décomposition (p. 18.20) : f = h ∘ g₆, avec g_ℓ l’amplification (lemme 18.29 : arité 2, alphabet plus grand, écart multiplié par ℓ) et h la réduction d’alphabet (lemme 18.30 : retour au binaire, écart divisé par 3).
5. Puissance (p. 18.21 à 18.22) : la nouvelle variable yᵢ prend pour valeur les valeurs prétendues de toutes les variables de la boule de rayon t + √t autour de i ; une contrainte par chemin de longueur 2t + 1 vérifie la cohérence des deux boules extrêmes avec les contraintes d’origine.
6. Correction (p. 18.23 à 18.26) : on décode toute affectation y en une affectation par pluralité, la valeur la plus souvent prétendue pour uᵢ au bout d’une marche aléatoire de t pas. Elle viole au moins εm contraintes d’origine. Chaque contrainte violée apparaît au milieu de nombreux chemins dont les extrémités prétendent la valeur de pluralité (affirmation 18.32). L’expansion borne les recouvrements entre ces événements.
7. Réduction d’alphabet (§ 18.5.2, p. 18.27 à 18.29) : chaque contrainte binaire sur un alphabet de taille W devient un petit circuit, que l’on remplace par la forme qCSP d’un PCP de proximité au code de Walsh–Hadamard (corollaire 18.35). Sa taille est exponentielle, mais en la taille du circuit, qui est constante.

`[Inférence]` Le cœur combinatoire est l’argument d’amplification par marches sur un expanseur, celui qui sert aussi à réduire l’aléa nécessaire à l’amplification des algorithmes probabilistes. Arora et Barak rapprochent la stratégie générale de la construction zig-zag et de l’algorithme de Reingold (p. 18.29).

## Travaux antérieurs employés

Liste établie d’après Arora et Barak (sections 18.4 à 18.6) et Wigderson (§ 10.3) ; la bibliographie de Dinur n’a pas été lue. Les attributions marquées `[de mémoire]` restent à vérifier.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Arora, C. Lund, R. Motwani, M. Sudan et M. Szegedy, *Proof verification and the hardness of approximation problems* | 1998 | Le théorème démontré à nouveau, et la preuve algébrique de référence (Arora et Barak, théorème 18.2 ; Wigderson, théorème 10.6) | à verser |
| S. Arora et S. Safra, *Probabilistic checking of proofs: a new characterization of NP* | 1998 | Moitié de la preuve originale, composition de vérificateurs (théorème 18.2) | à verser |
| U. Feige, S. Goldwasser, L. Lovász, S. Safra et M. Szegedy, *Interactive proofs and the hardness of approximating cliques* | 1996 | Lien entre vérification probabiliste et approximation, qui donne la forme à écart (Wigderson, p. 110) | à verser |
| I. Dinur et O. Reingold, *Assignment testers: towards a combinatorial proof of the PCP theorem* | 2004 | Testeurs d’affectation, forme de composition employée par la réduction d’alphabet `[de mémoire]` | à verser |
| E. Ben-Sasson, O. Goldreich, P. Harsha, M. Sudan et S. Vadhan, *Robust PCPs of proximity, shorter PCPs and applications to coding* | 2004 | PCP de proximité, même rôle `[de mémoire]` | à verser |
| O. Reingold, S. Vadhan et A. Wigderson, *Entropy waves, the zig-zag graph product, and new constant-degree expanders* | 2002 | Stratégie voisine citée par Arora et Barak (p. 18.29) | à verser |
| O. Reingold, *Undirected connectivity in log-space* | 2008 | Même rapprochement (p. 18.29) | à verser |
| N. Alon, U. Feige, A. Wigderson et D. Zuckerman, *Derandomized graph products* | 1995 | Amplification par marches sur un expanseur pour l’approximation `[de mémoire]` | à verser |

## Ce qui avait échoué avant

- **La simplification de la preuve algébrique.** Arora et Barak notent que la preuve originale a résisté à la simplification plus de dix ans (p. 18.29) ; Wigderson parle d’une preuve « rather complex and technical (mostly algebraic) » (p. 110). Elle remplace les fonctions linéaires par des polynômes multivariés de bas degré, et ses preuves de correction sont plus difficiles.
- **L’amplification naïve.** `[Inférence]` Répéter le vérificateur k fois réduit l’erreur, mais multiplie le nombre de bits lus. La répétition parallèle garde deux requêtes mais fait croître la taille comme une puissance k. Ni l’une ni l’autre ne permet log m itérations à taille linéaire par étape, ce que le décompte C^{log m}·m de la page 18.20 exige.
- **Une lacune dans une preuve voisine, comblée.** D’après les commentaires affichés sur la page ECCC de Dinur, Goldreich et Meir ont signalé en 2007 un point à corriger dans une construction de testeurs d’affectation employée par la preuve, et en ont donné une réparation `[résumé seulement]`.

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte** : le schéma « améliorer un paramètre d’un facteur constant pour un coût linéaire, puis itérer log m fois » ; la puissance de graphe sur un expanseur, qui vaut pour tout problème de contraintes binaires ; la vision du vérificateur comme un problème de contraintes, qui relie le théorème à la dureté de l’approximation (Wigderson, p. 110). La famille 105 du carnet part d’ailleurs du théorème de Dinur pour obtenir un jeu à complétude parfaite.
- **Ne se transporte pas** : l’amplification exige un écart initial sous ε₀ et une complétude parfaite préservée par chaque étape ; la réduction d’alphabet garde un noyau algébrique (Walsh–Hadamard) ; rien dans la preuve ne borne la complexité d’un problème précis, puisqu’elle construit des réductions.
- `[Inférence]` Pour le carnet, ce cas répond à une question de méthode : une preuve dont tout le ressort semblait algébrique admet une seconde preuve où l’algèbre n’intervient plus que sur des objets de taille constante, à l’intérieur d’une construction combinatoire. Cela ne dit rien sur les barrières, qui portent sur ce qu’un théorème permet de séparer, pas sur sa preuve.

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon web du 8 janvier 2007, chapitre 18 : théorèmes 18.2, 18.13 et 18.21, définition 18.27, lemmes 18.28 à 18.31, affirmation 18.32, corollaires 18.26 et 18.35, sections 18.5 et 18.6, p. 18.3 à 18.29 (p. 353 à 379 de la numérotation continue) ; notes du chapitre 3 sur la relativisation, p. 3.9 (73) `[lu]` (PDF de la bibliothèque du carnet, extraction de texte).
- A. Wigderson, *Mathematics and Computation*, version en ligne du 6 août 2019, § 10.3, théorème 10.6, p. 110 `[lu]` (PDF de la bibliothèque du carnet, extraction de texte).
- I. Dinur, « The PCP theorem by gap amplification », [ECCC TR05-046](https://eccc.weizmann.ac.il/report/2005/046/), déposé le 17 avril 2005, page et résumé `[résumé seulement]` ; *Journal of the ACM* 54 (3), 2007 `[de mémoire]`, numéro d’article et DOI à vérifier.
- L. Fortnow, « The Role of Relativization in Complexity Theory », *Bulletin de l’EATCS*, 1994, section 5.1 `[résumé seulement]`, par la fiche de méthode de vérification locale.
- Arora, Lund, Motwani, Sudan et Szegedy 1998 ; Arora et Safra 1998 ; Feige et al. 1996 `[résumé seulement]`, par Arora et Barak et par Wigderson.
- Dinur et Reingold 2004 ; Ben-Sasson et al. 2004 ; Reingold, Vadhan et Wigderson 2002 ; Reingold 2008 ; Alon, Feige, Wigderson et Zuckerman 1995 ; Goldreich et Meir 2007 ; Aaronson et Wigderson 2009 `[de mémoire]` ou par les fiches citées.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Dinur"` : les familles 106, 105, 102, 277 et 138 de la veille OpenAI. La [[3 - Veille OpenAI Math/openai-math-105|famille 105]] emploie le théorème de Dinur comme point de départ d’un jeu à complétude parfaite (M1, p. 5) ; les autres citent d’autres travaux de Dinur (répétition parallèle, jeux 2 contre 1). `"PCP"` : la famille 136, la [[2 - Constatations du laboratoire/2026-12-01-methode-verification-locale|méthode de vérification locale]], les familles 105 et 106. `"amplification"` : la méthode de magnification, des familles sans rapport et une veille sur Liu et Pass. `"expanseur"` : la fiche 14 sur les limites de la compression.
- `mots_sens.py` sur « théorème PCP par amplification de l’écart sur des graphes expanseurs » : les familles 105, 146, 136, 106, 178, 089, 285, 131, le blocage du plafond sous le seuil de magnification et la méthode de magnification.
- Lues : la méthode de vérification locale en entier ; les lignes des familles 105, 106 et 277 qui citent Dinur.
- Bilan : le carnet citait le théorème de Dinur comme outil, sans en décrire la preuve. Il savait par Fortnow que le théorème PCP ne relativise pas. Aucune fiche de résolution n’existait sur le théorème PCP.

## Autres questions

**Pourquoi les boucles sur chaque sommet sont-elles utiles ?** Elles rendent une marche de t pas et une marche de t + 1 pas presque indiscernables : le nombre de vrais pas suit une loi binomiale, et deux binomiales de paramètres voisins sont statistiquement proches. On peut alors placer la contrainte violée n’importe où au milieu du chemin sans fausser la pluralité.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (compare la preuve combinatoire par expanseurs d'une vérification probabiliste à la preuve par arithmétisation de)
- éclaire : [[2 - Constatations du laboratoire/2026-12-01-methode-verification-locale|Méthode · Quelle propriété du calcul expliquerait que certains théorèmes échouent dans des mondes à oracle ?]] (illustre par un théorème de vérification locale donné pour non relativisant la méthode de)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md`](../../../fiches/2026-12-03-resolution-pcp-par-amplification-de-l-ecart.md)
