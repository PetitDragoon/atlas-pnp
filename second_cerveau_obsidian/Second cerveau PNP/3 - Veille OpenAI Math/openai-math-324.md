---
aliases:
  - "Famille 324 · Ce que les distances révèlent de la structure linéaire"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-324/README.md"
---

# Famille 324 · Ce que les distances révèlent de la structure linéaire

Statut — Appui local à la vérification du changement de coordonnées de CYC-0009.  
Relevé — 2026-11-28  
Mots-clés — espaces de Banach, équivalence bi-lipschitzienne, changement de coordonnées triangulaire, masque affine, syndrome  
Concepts — transfert, verification, affine
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Comment exclure toute bijection linéaire continue d’inverse continu entre deux espaces alors que leurs distances se correspondent à des facteurs constants près ?** Il suffit d’exhiber un sous-espace fermé que toute bijection linéaire bicontinue devrait transporter et dont l’autre espace ne contient aucune copie linéaire. Les deux manuscrits réalisent ce contraste avec des espaces de suites différents.

**Une équivalence bi-lipschitzienne entre espaces de Banach séparables réels entraîne-t-elle un isomorphisme linéaire ?** Les manuscrits présentent des espaces dont les distances sont équivalentes à des facteurs constants près mais qui n’admettent aucun isomorphisme linéaire continu d’inverse continu.

**Pourquoi appliquer deux fois la correction affine restitue-t-il la table booléenne ?** La correction laisse intacts les pivots qui la déterminent. Au deuxième passage, le même masque est ajouté par XOR et s’annule.

## En mots simples

On peut faire correspondre les points de deux espaces en bornant la déformation de toutes les distances dans les deux sens. La difficulté est d’exclure chacune des correspondances qui préserveraient aussi les sommes et les multiples. Les auteurs placent dans un espace un sous-espace de suites qu’une telle correspondance devrait transporter dans l’autre. Ils construisent la correspondance qui contrôle les distances et démontrent séparément que la copie linéaire requise est absente.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — analyse
- **Transformation** — Construire la correspondance métrique par un changement de coordonnées réversible et distinguer les structures linéaires par leurs sous-espaces.
- **Sphère d’accueil** — analyse
- **Outil** — Dans les deux constructions, on inverse la correction en relisant d’abord les coordonnées qui la déterminent. — ancrage : « M1 procède déjà dans cet ordre en lisant $qB=hQ_1$ avant de soustraire sa correction. »
- **Hypothèse qui rend l’outil applicable** — Dans la construction d’absorption, la projection de la correction doit restituer exactement la différence entre la nouvelle coordonnée et l’ancienne. — ancrage : « Si $QK(t,u)=g(t,u)-u$ pour tout $(t,u)$, on peut inverser $d=b+K(t,Qb)$. »
- **Forme d’obstacle levé** — Éliminer toute bijection linéaire bicontinue, y compris celles qui diffèrent de la correspondance métrique construite. — ancrage : « Le point délicat est d’exclure *toute* bijection linéaire continue d’inverse continu entre les espaces. »
- **Ce que l’outil ne donne pas** — Dans M1, l’exclusion du sous-espace de suites à valeurs hilbertiennes ne règle pas le cas des suites scalaires dans le même espace. M2 traite ce dernier obstacle dans un autre espace.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux espaces peuvent-ils avoir les mêmes distances à des facteurs constants près et des structures linéaires différentes ?

**Faits des manuscrits.** Oui, même parmi les espaces de Banach réels séparables, c’est-à-dire les espaces normés complets admettant une partie dénombrable dense. Le point délicat est d’exclure *toute* bijection linéaire continue d’inverse continu entre les espaces. Exhiber une bijection particulière qui déforme l’addition ne suffirait pas.

**M1.** Il existe deux tels espaces $X,Y$ et une bijection $\Psi:X\to Y$ vérifiant, pour tout couple $s,t\in X$,

$$
\frac4{21}\|s-t\|_X\ \le\ \|\Psi(s)-\Psi(t)\|_Y\ \le\ \frac{76}{25}\|s-t\|_X.
$$

Le témoin qui distingue les structures linéaires est $c_0(\ell_2)$. Ses éléments sont des suites de vecteurs de Hilbert dont les normes tendent vers zéro, munies de la norme du supremum. $X$ en contient une copie linéaire isométrique. $Y$ n’en contient aucune copie linéaire isomorphe fermée. Une bijection linéaire bicontinue transporterait la copie de $X$ dans $Y$. Cette exclusion laisse ouverte, à elle seule, la présence du $c_0$ scalaire dans $Y$. [M1, p. 1, théorème 1.1]. [Manuscrit du 24 septembre](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf)

**M2.** Une construction distincte donne un espace réel séparable $Z$ sans sous-espace fermé linéairement isomorphe au $c_0$ des suites de réels tendant vers zéro, ainsi qu’une bijection bi-lipschitzienne de $Z\oplus_\infty c_0$ sur $Z$. Le produit prend le maximum des deux normes. Restreindre la bijection aux points $(0,t)$ plonge donc métriquement $c_0$ dans ce même $Z$. En composant avec le théorème d’Aharoni, tout espace métrique séparable se plonge bi-lipschitziennement dans $Z$. Un isomorphisme linéaire des deux espaces entiers y transporterait la copie linéaire interdite. Les deux manuscrits construisent des espaces de dimension infinie, sans taille d’entrée algorithmique. [M2, p. 2, théorème 1.1 et p. 24, proposition 7.6 et corollaire 8.1]. [Manuscrit du 26 septembre](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bi-Lipschitz-Absorption-of-c0-Without-a-Linear-Copy-of-c0-September-26-2026/paper.pdf)

## Comment défaire une correction

**Dans la preuve.** Pour des Banach réels $E,U,Z$, M2 suppose donnés un opérateur linéaire borné $Q:Z\to U$, une bijection bi-lipschitzienne $g:E\oplus_\infty U\to U$ et une correction lipschitzienne $K:E\oplus_\infty U\to Z$. Si $QK(t,u)=g(t,u)-u$ pour tout $(t,u)$, on peut inverser $d=b+K(t,Qb)$. En effet $Qd=g(t,Qb)$, donc $g^{-1}(Qd)$ restitue $t$ et $u=Qb$, puis $d-K(t,u)$ restitue $b$. Seule l’inversion de $g$ intervient. M1 procède déjà dans cet ordre en lisant $qB=hQ_1$ avant de soustraire sa correction. [M2, p. 3–4, lemme 2.1 et équations (2.1)–(2.3)] [M1, p. 8, proposition 3.1, équations (3.3)–(3.6)].

**Au laboratoire.** Le cycle 9 lit une table de $N=2^n$ bits, aux adresses $x\in\{0,1\}^n$. Il conserve ses $n+1$ valeurs $p$ aux pivots $0,e_1,\ldots,e_n$. L’unique fonction affine $L_p$ ayant ces valeurs sert à former, hors des pivots, le syndrome $s_x=t(x)\oplus L_p(x)$. L’ajout des différents masques affines parcourt les valeurs possibles de $p$ en laissant $s$ fixe. [Démonstration du quotient affine](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md) · [Bilan du cycle 9](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Inférence de transfert.** Pour vérifier la réversibilité de cette opération, reprenons le calcul algébrique du lemme 2.1 sur des bits. Faisons lire à $Q$ les pivots et posons $K(p)=0$ aux pivots, $K(p)=L_p$ ailleurs. La table $d=t\oplus K(Qt)$ contient alors exactement $p$ aux pivots et $s$ ailleurs. Comme $QK(p)=0$, on lit $Qd=Qt$. La correction se défait en calculant $d\oplus K(Qd)=t$. C’est le cas où les données lues restent fixes et où aucune coordonnée supplémentaire n’est absorbée. Le syndrome seul perd les pivots. La taille en portes d’un test du quotient relève du circuit d’interpolation du laboratoire.

**Contrôles.** À $n=3$, une énumération en Python a reconstruit les 256 tables de huit bits en appliquant deux fois la correction. Les 16 syndromes ont chacun 16 antécédents. Les $256\times16=4\,096$ couples table–masque ont conservé leur syndrome. Pour M1, le calcul rationnel de la p. 22 redonne $1+51/25=76/25$ pour la majoration directe et $1+2(51/25)/(24/25)=21/4$ pour la majoration inverse, d’où la minoration $4/21$.

**Portée et verdict.** La lecture ciblée a confronté les énoncés, les hypothèses d’inversion et les conclusions dans les textes paginés aux images des p. 1 et 8 de M1 et des p. 2 et 3 de M2. L’index Lean de la révision citée répertorie les déclarations OAI.LipschitzCounterexample.main et OAI.C0Absorption.main_result. Les journaux de compilation n’ont pas été examinés et aucune compilation locale ni aucun audit indépendant n’a été effectué. **La formule d’inversion fournit un contrôle algébrique du décodage déjà établi au cycle 9. Les estimations de distorsion ne donnent ni le coût d’un circuit ni l’avantage d’un test de tables masquées.**

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui emploient ces travaux dans [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Lipschitz-Equivalent-Separable-Banach-Spaces-Need-Not-Be-Linearly-Isomorphic-September-24-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bi-Lipschitz-Absorption-of-c0-Without-a-Linear-Copy-of-c0-September-26-2026/paper.pdf). Les repères entre crochets reprennent les entrées des bibliographies de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Israel Aharoni et Joram Lindenstrauss, *Uniform equivalence between Banach spaces* | 1978 | M1 [1] et M2 [2] · Les deux preuves citent le changement triangulaire de coordonnées par quotient et section. Chacune vérifie sa propre identité d’inversion. | à verser |
| Ramón J. Aliaga, Camille Noûs, Colin Petitjean, Antonín Procházka, *Compact reduction in Lipschitz-free spaces* | 2021 | M1 [5] · Dans M1, le théorème 2.3 ramène une suite faiblement précompacte à un compact. Le corollaire 2.5 assure la complétude séquentielle faible sur l’espace de Hilbert. | à verser |
| Richard F. Arens et James Eells, Jr., *On embedding uniform and topological spaces* | 1956 | M1 [6] et M2 [4] · M1 utilise les évaluations ponctuelles et M2 construit sa norme sur des combinaisons de points de masse totale nulle. | à verser |
| Gilles Godefroy et Nigel J. Kalton, *Lipschitz-free Banach spaces* | 2003 | M1 [7] et M2 [5] · M1 emploie la linéarisation des applications lipschitziennes. M2 reprend les évaluations de l’espace libre pour définir ses propres tests. | à verser |
| Nigel J. Kalton, *Spaces of Lipschitz and Hölder functions and their applications* | 2004 | M1 [10] et M2 [9] · M1 utilise le prolongement et la linéarisation des applications. M2 reprend la localisation de tests que l’on peut additionner sous une borne commune. | à verser |
| Tomasz Kochanek et Eva Pernecká, *Lipschitz-free spaces over compact subsets of superreflexive spaces are weakly sequentially complete* | 2018 | M1 [12] · Le théorème principal fournit le cas compact de la complétude séquentielle faible utilisé dans le théorème 2.2 de M1. | à verser |
| Israel Aharoni, *Every separable metric space is Lipschitz equivalent to a subset of c₀⁺* | 1974 | M2 [1] · Le corollaire 8.1 de M2 compose le plongement dans l’espace des suites tendant vers zéro avec le plongement qu’il vient de construire. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-324/README.md`](../../../fiches/openai-math-324/README.md)
