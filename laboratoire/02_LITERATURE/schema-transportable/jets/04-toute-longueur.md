# Schéma transportable · Difficulté à toute longueur (blocage du 29 novembre)

Fiche de blocage traitée : `fiches/2026-11-29-blocage-borne-a-toute-longueur.md`. Rédaction : 2 décembre 2026, Claude, rôle bibliothécaire. Ce n'est pas une fiche indexée.

## Questions et réponses

**Dans quel cadre restreint sait-on déjà rendre la hiérarchie non déterministe vraie à chaque longueur ?** Quand la machine à contredire devine moins de bits que la longueur de son entrée. Fortnow et Santhanam (CCC 2016) font alors tenir toute la chaîne de diagonalisation dans une seule longueur. Chen, Lyu et Williams (FOCS 2020) en tirent un « réfuteur » avec oracle NP, et des bornes de circuits pour E^NP vraies à toute longueur assez grande.

**Où cette preuve casse-t-elle dans le transfert de CYC-0062 et CYC-0067 ?** La machine M_A du transfert devine un circuit entier, soit environ B(n)·log B(n) bits. C'est beaucoup plus que la longueur n de l'entrée de la source. La chaîne déborde alors sur les longueurs suivantes, jusqu'à N·2^N. C'est le point de blocage nommé : **la devinette ne tient pas dans une seule longueur**.

**Que peut attaquer un cycle ?** Mettre le réfuteur de Chen–Lyu–Williams à la place de la hiérarchie retardée dans le maillon de C-427, et mesurer la perte. Leur théorème général perd un exposant K. Il faut savoir si un solveur exact de 3-SAT, plus fort que leur hypothèse de dérandomisation, permet d'éviter cette perte.

## A · Routes abandonnées

1. **Diagonalisation retardée de Seiferas–Fischer–Meyer et de Žák** `[de mémoire]`. C'est la route du carnet : CYC-0062 la redémontre, CYC-0067 la tronque et obtient une longueur difficile dans tout [N, N·2^N] (C-447). Elle donne seulement « une infinité de fois ». Il existe un oracle O avec NEXP^O ⊆ i.o.-NP^O : Buhrman, Fortnow et Santhanam (2009), cités par Fortnow–Santhanam 2016 et par Chen–Lyu–Williams 2020 `[lu, dans ces deux textes]`. **Impossibilité démontrée pour toute preuve relativisante** de la hiérarchie presque partout. Ce n'est pas une impossibilité absolue.
2. **Allender, Beigel, Hertrampf et Homer** (STACS 1990 ; TCS 115, 1993) `[résumé seulement]`. Ils obtiennent une hiérarchie presque partout pour le temps non déterministe, dans un sens plus faible. Selon eux, c'est essentiellement le mieux qu'on puisse obtenir par des techniques relativisantes. Fortnow et Santhanam précisent en note que leur notion diffère de la notion visée ici `[lu]`. **Route arrêtée par une limite démontrée pour les techniques relativisantes.**
3. **Énumération exhaustive des circuits** (CYC-0067). L'idée était de retirer le facteur logarithmique de l'écart polynomial. C'est impossible tel quel : il y a 2^Ω(N² log N) circuits sous le plafond quadratique. **Tentative arrêtée** par un comptage.
4. **Dénombrement direct V_A** (C-448). Il donne une borne à toute longueur, mais en racine cubique (u/log u)^(1/3), et le langage dépend du solveur. **Tentative arrêtée** : la borne n'est utile que pour un solveur très rapide.
5. **NE = coNE** (CYC-0067). Cette égalité donnerait H_S en complémentant sous horloge. **Hypothèse ouverte**, pas une route.
6. **Séparations « significatives » de Fortnow et Santhanam** (note 4 de Chen–Lyu–Williams `[lu]`) : la dureté revient à une longueur au plus polynomialement plus grande. **Résultat partiel**, comparable à la ligne [N, N^q] de CYC-0067.

## B · Cas modèles déjà résolus

| Cadre restreint | Résultat presque partout | Source |
|---|---|---|
| Classes closes par complément (temps et espace déterministes) | hiérarchie vraie à toute longueur | Fortnow–Santhanam 2016, § 4, qui la dit « connue » `[lu]` ; Geske–Huynh–Seiferas 1991 `[de mémoire]` |
| Espace non déterministe | même chose, par clôture par complément | Immerman 1988, Szelepcsényi 1988 `[de mémoire]` |
| Temps non déterministe à **devinette sous-linéaire** | NTIMEGUESS(t₂, 2g) ⊄ i.o.-NTIMEGUESS(t₁, g), avec g = o(n) et n·t₁ = o(t₂) | Fortnow–Santhanam, CCC 2016, théorème 4.1 `[lu]` |
| Même hiérarchie, de façon **constructive** | un algorithme R avec oracle SAT, de temps poly(T(n)), qui produit à chaque grande longueur une entrée où la machine faible se trompe | Chen–Lyu–Williams, FOCS 2020, théorème I.13 `[lu, énoncé informel]` |
| E^NP contre une classe C close par projections et négations | si Gap-UNSAT sur AND∘OR∘C de taille s^K se résout en 2^n/n^ω(1), alors E^NP n'a pas de C-circuits de taille s(n/2), **pour tout n assez grand** | Chen–Lyu–Williams 2020, théorème I.1 `[lu]` ; corollaire ACC⁰∘THR `[lu]` |
| Temps exponentiel symétrique | S₂E ⊄ i.o.-SIZE[2ⁿ/n], grâce à un algorithme d'évitement d'image valable à toute taille | Li 2023, arXiv 2310.17762, résumé `[lu]` ; Chen–Hirahara–Ren 2023 : infinité de tailles, un bit de conseil `[résumé seulement]` |
| Σ₂ en temps exponentiel | borne maximale à toute longueur, en choisissant directement la première table difficile | Kannan 1982 `[de mémoire]` ; le carnet en garde la version P/poly (fiche MA_EXP) |

Le meilleur cas modèle est la paire Fortnow–Santhanam et Chen–Lyu–Williams. C'est la même classe, E^NP, et le même schéma « un algorithme donne une borne » que dans C-427.

## C · Preuve transportable

**Complément (temps déterministe, espace non déterministe).** L'ingrédient est la clôture par complément : gratuite en temps déterministe, obtenue par comptage inductif en espace non déterministe. Son analogue général est NE = coNE, ouvert, hors de portée des preuves relativisantes (oracle de BFS). C'est un ingrédient propre au cadre restreint, comme la cohomologie de Deligne. `[Inférence]` Le comptage inductif casse parce qu'une machine de temps 2^n a un nombre doublement exponentiel de calculs, et qu'on ne sait pas certifier leur nombre. Cela rejoint l'hypothèse H_c de CYC-0066 : une source dure à peu de calculs acceptants, dont le compte se certifie.

**Kannan.** L'ingrédient est un second quantificateur, qui laisse chercher directement une table difficile à chaque longueur, sans machine à contredire et donc sans retard. Dans E^NP, l'analogue serait d'éviter l'image de l'application « circuit ↦ table » avec un seul oracle NP. `[de mémoire]` Korten (2021) relie cette tâche aux bornes maximales pour E^NP. C'est là que la preuve casse : Li ne la résout qu'en FS₂P, pas en FP^NP.

**Fortnow–Santhanam, la preuve à la Stepanov.** Le mécanisme est élémentaire. Sur une entrée 1^i 0 1^k 0 z, si z est plus court que g(n), la machine M accepte quand les deux prolongements de z d'un bit acceptent. Si z a la longueur g(n), elle simule M_i avec z comme devinette et répond le contraire. L'accord sur une seule longueur n propage le bit d'un bout à l'autre de l'arbre des devinettes, d'où la contradiction. Les auteurs écrivent que l'argument est mené « within a single input length » (FS 2016, p. 4) `[lu]`.

Voici, ingrédient par ingrédient, l'analogue dans le transfert de C-427 :

| Ingrédient de FS 2016 | Analogue dans CYC-0062 et CYC-0067 | Tient-il ? |
|---|---|---|
| Machine à contredire M_i, de temps t₁ | M_A : devine un circuit, vérifie le tableau par le solveur | oui |
| Devinette z de g(n) = o(n) bits | circuit de B(n) portes, soit b = O(N + f·log f) choix binaires (réponse de CYC-0067, point 3) | **non** : b dépasse largement n dès que B(n) > n |
| Arbre des préfixes de z, logé dans la longueur n | chaîne de la diagonalisation retardée | non : elle déborde sur les longueurs [N, N·2^N] |
| Inversion finale en temps 2^g · t₁ ≤ t₂ | inversion tronquée de coût 2^(b(N)+O(N)) | oui, mais c'est elle qui fixe l'écart (C-447) |

**Point de blocage nommé : la devinette doit tenir dans l'entrée.** Une première idée serait de bourrer l'entrée de la source jusqu'à N ≥ 10·B·log B. `[Inférence]` Cela ne suffit pas : l'entrée de la source fait partie de l'entrée du langage W, et la borne B devient au mieux linéaire en la nouvelle longueur, donc triviale. Chen–Lyu–Williams contournent ce piège avec leur réfuteur. La machine E^NP construit elle-même, avec l'oracle NP, une entrée x où la machine faible se trompe. L'entrée x sort donc de l'entrée du circuit. Ce mécanisme se lit dans les théorèmes I.1 et I.13 ; les détails de la preuve n'ont pas été lus.

**Ce qui reste perdu.** Le théorème I.1 conclut à une taille s(n/2), avec une hypothèse sur des circuits de taille s^K. Instancions-le pour les circuits généraux et un solveur exact de temps T. `[Inférence]` On obtient s de l'ordre de U_T(n)^(1/K), contre ⌊U_T(n)/K⌋ dans C-427. C'est une perte polynomiale du même genre que la racine cubique de C-448, mais pour un langage qui semble fixé avant l'algorithme. Pour le solveur du manuscrit, U_T(n) ≈ n·√(log n) : la borne devient sous-linéaire, donc vide. L'origine exacte de K n'a pas été lue : PCP de proximité, réduction de Gap-UNSAT, ou le réfuteur lui-même.

## D · Propositions

Ordre : par disponibilité des outils, du moins coûteux au plus coûteux. Aucune n'est classée par sa proximité avec P contre NP.

**D1 · Réfuteur à la place de la hiérarchie retardée.** Sous H(T), le maillon local de C-427, combiné au réfuteur du théorème I.13, donne-t-il C_W(dn) > B(n)^(1/K′) pour tout n assez grand, et pour quel K′ ? Un solveur exact de 3-SAT sur circuits généraux, qui ne demande ni Gap-UNSAT ni PCP, ramène-t-il K′ à 1 ?
- Familles : contradiction, construction. Sphère de départ : complexité et algorithmes (hiérarchie entre longueurs). Sphère d'accueil : logique et preuve (diagonalisation logée dans une seule longueur), puis complexité et algorithmes (réfuteur P^NP).
- Outil : théorèmes I.1 et I.13 de Chen–Lyu–Williams 2020, et théorème 4.1 de Fortnow–Santhanam 2016.
- Barrières. Relativisation : non analysé pour le réfuteur (aucune des sources lues ne le dit) ; la cible générale, la hiérarchie presque partout, ne s'obtient pas par une preuve relativisante (BFS 2009, cité par FS 2016 et CLW 2020). Preuves naturelles : non analysé. Algébrisation : non analysé. La méthode algorithmique de Williams, dont CLW héritent, échappe à la relativisation et à l'algébrisation selon Williams (JACM 2014, § 1, lu par la carte du 1er décembre) ; rien n'est lu sur la transmission de ce statut au réfuteur.
- Coût : faible ; outils publiés, maillon local de C-427 déjà écrit.

**D2 · Évitement d'image à chaque longueur avec le solveur.** Le solveur T fournit-il, à chaque longueur, un algorithme déterministe avec oracle NP qui évite l'image de l'application d'évaluation des circuits de taille B(n) ? Le transfert de Korten en tirerait une borne presque partout.
- Familles : transformation, combinatoire. Sphère de départ : complexité et algorithmes. Sphère d'accueil : combinatoire et graphes, ou information (trouver une chaîne hors de l'image d'une application qui allonge).
- Outil : évitement d'image (Korten 2021 `[de mémoire]` ; Chen–Hirahara–Ren 2023 ; algorithme de Li 2023 valable à toute taille).
- Barrières : non analysé pour les trois (les résumés lus n'en disent rien).
- Coût : moyen ; il manque le passage de FS₂P à FP^NP.

**D3 · Comptage inductif pour les sources à compte certifiable.** Pour une source qui satisfait H_c de CYC-0066, le comptage inductif d'Immerman et Szelepcsényi donne-t-il un complément non déterministe sous horloge ? On obtiendrait alors H_S pour cette source, donc la borne entière à toute longueur.
- Familles : combinatoire, contradiction. Sphère de départ : complexité et algorithmes (complément du temps non déterministe). Sphère d'accueil : combinatoire et graphes (comptage des sommets accessibles).
- Outil : comptage inductif `[de mémoire]`.
- Barrières : non analysé.
- Coût : élevé ; H_c est inconnue, mais la question relie les deux blocages de l'axe.

## Sources

- L. Fortnow, R. Santhanam, « New Non-Uniform Lower Bounds for Uniform Classes », CCC 2016, LIPIcs 50:19, introduction et § 4, théorème 4.1 avec sa preuve `[lu]` (texte extrait du PDF).
- L. Chen, X. Lyu, R. Williams, « Almost-Everywhere Circuit Lower Bounds from Non-Trivial Derandomization », FOCS 2020 (ECCC TR20-150) : résumé, § I, théorèmes I.1, I.12, I.13 et note 4 `[lu]` ; preuves `[non lues]`.
- E. Allender, R. Beigel, U. Hertrampf, S. Homer, TCS 115 (1993) `[résumé seulement]`.
- Z. Li, arXiv 2310.17762 `[lu, résumé]` ; Chen–Hirahara–Ren, arXiv 2309.12912 `[résumé seulement]`.
- Buhrman–Fortnow–Santhanam 2009 : `[lu]` seulement tel que cité par FS 2016 et CLW 2020.
- Seiferas–Fischer–Meyer, Žák, Geske–Huynh–Seiferas, Immerman, Szelepcsényi, Kannan, Korten : `[de mémoire]`.

## Ce que le carnet savait déjà

- `memoire.py mots "presque partout hiérarchie"` : la fiche de blocage, la fiche du solveur et la résolution IP = PSPACE. Dans cette dernière, « presque partout » parle de polynômes, sans rapport.
- `memoire.py mots "infiniment souvent diagonalisation"` : la fiche de blocage seule.
- `memoire.py sens "Comment obtenir une borne inférieure presque partout plutôt qu'infiniment souvent ?"` : concept jugé trop général ; fiches sans rapport.
- `mots_sens.py "Comment rendre une diagonalisation efficace à chaque longueur…"` : le blocage en tête, puis VP ≠ VNP par la méthode, la famille 165, le cap set et la famille 028, sans rapport.
- `mots_sens.py "hiérarchie de temps non déterministe, robustesse…"` : le blocage, le témoin choisi par oracle, la résolution Williams, la fiche 08, la fiche du solveur.
- `memoire.py mots "hiérarchie de temps"` et `"Williams ACC"` : fiche 06, résolution Williams, familles 137, 141, 378, 379.
- Lus en entier : résolution de Riemann, fiche de blocage, bilans CYC-0062 et CYC-0067, fiche du solveur, témoin choisi par oracle, résolution Williams, familles de méthodes, tableau de la carte. En partie : réponse et audit de CYC-0067, C-447 à C-449.
- Ce que le carnet savait : l'écart N·2^N et ses prix, la suffisance de NE = coNE, et l'oracle de BFS, cité de mémoire par l'audit. Les attributions à Žák, Fortnow–Santhanam et Chen–Lyu–Williams étaient « à contrôler ». Le carnet ignorait la hiérarchie à devinette sous-linéaire, le réfuteur et l'évitement d'image : aucune fiche ne les contient.
