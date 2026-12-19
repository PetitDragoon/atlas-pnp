---
aliases:
  - "Résolution · Pourquoi une réfutation courte en résolution ne peut-elle pas contenir que des clauses longues, et comment en tirer des bornes de taille ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md"
---

# Résolution · Pourquoi une réfutation courte en résolution ne peut-elle pas contenir que des clauses longues, et comment en tirer des bornes de taille ?

Statut — Résultat publié (Ben-Sasson et Wigderson, STOC 1999 ; *Journal of the ACM* 48, 2001). Théorèmes et preuves lus dans Krajíček 2019 (§ 5.4 et 13.3) et Jukna 2012 (§ 18.6–18.8), contexte lu dans Wigderson 2019 (§ 6.3), par extraction de texte, le 3 décembre 2026 ; article lu par son résumé ECCC seulement.  
Relevé — 2026-12-03  
Mots-clés — résolution, largeur, taille, compromis taille–largeur, Ben-Sasson, Wigderson, restriction, clauses larges, principe des tiroirs, Tseitin, expanseur, expansion des clauses, Haken, Urquhart, recherche de preuve par programmation dynamique, résolution arborescente, décomposition, géométrisation, une quantité facile à minorer commande une quantité difficile  
Concepts — transfert, borne, restriction, comptage, recherche

## Questions et réponses

**Comment montrer qu’une contradiction exige une preuve par résolution exponentiellement longue, sans reconstruire à chaque fois un argument de comptage propre à la formule ?** On montre d’abord que toute réfutation courte peut être rendue étroite : si une réfutation a peu de clauses, il en existe une autre dont toutes les clauses ont peu de littéraux. Il suffit alors de montrer que toute réfutation contient une clause longue, ce qui se fait par un argument d’expansion sur la formule. Une largeur minimale linéaire en le nombre de variables donne une taille exponentielle.

**Que démontrent Ben-Sasson et Wigderson sur la largeur des réfutations ?** Pour une k-CNF insatisfaisable F à n variables, log S_R(F) ≥ (w_R(F) − k)²/(16n) en résolution générale et log S_T(F) ≥ w_R(F) − k en résolution arborescente (Jukna, théorème 18.11 ; Krajíček 2019, théorèmes 5.4.3 et 5.4.5). Ils montrent aussi que la largeur d’une réfutation des formules de Tseitin est au moins l’expansion du graphe, et qu’une formule (r, c)-expansive exige une largeur au moins cr/2 (Jukna, théorèmes 18.17 et 18.19).

**Quand la méthode ne donne-t-elle rien ?** Quand les clauses initiales sont larges ou quand les variables sont trop nombreuses devant la largeur. Pour le principe des tiroirs à n² variables et à clauses de largeur n, le théorème est muet tel quel (Krajíček 2019, p. 277). Et le compromis est presque optimal : Bonet et Galesi exhibent des formules à réfutations de taille polynomiale mais de largeur Ω(√n) (Jukna, remarque 18.14).

## En mots simples

Pour prouver qu’une liste de contraintes est contradictoire, la résolution combine deux contraintes en une nouvelle, jusqu’à obtenir la contrainte vide. On veut montrer que certaines listes exigent un nombre énorme d’étapes. Compter les étapes directement est difficile. On mesure plutôt la longueur de la plus longue contrainte écrite en chemin. Le théorème dit qu’une preuve courte peut toujours être réécrite avec des contraintes assez courtes ; donc, si toute preuve doit passer par une contrainte très longue, aucune preuve n’est courte. Montrer qu’une contrainte longue est inévitable est souvent facile : il suffit que la liste soit bien « étalée », comme un graphe où chaque groupe de sommets a beaucoup de voisins.

## Ce qui a débloqué

- **Familles** — décomposition, géométrisation
- **Sphère de départ** — logique et preuve (résolution propositionnelle)
- **Transformation** — remplacer la mesure de taille d’une réfutation (nombre de clauses) par sa largeur (nombre de littéraux de la plus longue clause), puis la minoration de la largeur par une propriété d’expansion du graphe qui relie clauses et variables
- **Sphère d’accueil** — combinatoire et graphes (expansion des graphes, lemme de Hall), logique et preuve (restrictions de réfutations)
- **Outil** — le compromis taille–largeur : en fixant à 1 le littéral le plus fréquent dans les clauses larges, on tue une fraction W/2n de ces clauses ; une double récurrence sur le nombre de clauses larges et sur le nombre de variables donne w_R(F) ≤ W + b + k, puis w_R(F) ≤ 4√(n log S_R(F)) + k (Jukna, lemmes 18.12–18.13, p. 514–515 ; Krajíček 2019, p. 101–102) — ancrage : « si une réfutation a peu de clauses, il en existe une autre dont toutes les clauses ont peu de littéraux »
- **Hypothèse qui rend l’outil applicable** — clauses initiales de largeur k petite (souvent constante) et nombre de variables n de l’ordre de la largeur visée ; la largeur minimale doit dépasser k + √(n · polylog) pour que la borne soit superpolynomiale — ancrage : « Une largeur minimale linéaire en le nombre de variables donne une taille exponentielle »
- **Forme d’obstacle levé** — il fallait minorer le nombre d’étapes de toute preuve, alors qu’on savait seulement construire, formule par formule, des arguments de goulot ; on minore à la place une quantité locale, la longueur d’une clause, qu’une restriction bien choisie fait décroître — ancrage : « On mesure plutôt la longueur de la plus longue contrainte écrite en chemin »
- **Ce que l’outil ne donne pas** — aucune borne pour des systèmes plus forts que la résolution (plans sécants, Frege) ; rien quand les clauses initiales sont larges ou les variables trop nombreuses ; le compromis ne peut pas être amélioré au-delà d’un facteur racine carrée (Bonet et Galesi)
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Comment la preuve marche

D’après Jukna (2012, § 18.6–18.8, p. 513–519) et Krajíček (2019, § 5.4, p. 98–102, et § 13.3, p. 276–281) :

1. Restreindre une réfutation par x = a donne une réfutation de la formule restreinte, où certains pas de résolution deviennent des affaiblissements (Krajíček 2019, p. 99 ; Jukna, p. 514).
2. Recollement (Jukna, lemme 18.12 ; Krajíček 2019, lemme 5.4.2) : si F restreinte à x = 1 se réfute en largeur w − 1 et F restreinte à x = 0 en largeur w, alors F se réfute en largeur max(w, k). On ajoute ¬x à chaque clause de la première réfutation, puis on résout ¬x contre les clauses de F qui contiennent x.
3. Cas arborescent (Krajíček 2019, théorème 5.4.3) : une réfutation arborescente de 2^h clauses a un sous-arbre de taille au plus 2^{h−1} ; la récurrence donne w ≤ w(F) + h, donc taille au moins 2^{w − w(F)}.
4. Cas général (Jukna, lemme 18.13) : appelons larges les clauses de plus de W littéraux. Un littéral apparaît dans au moins une fraction W/2n d’entre elles ; le fixer à 1 laisse moins de a^{b−1} clauses larges, avec a = (1 − W/2n)^{−1}. La récurrence sur b et sur n, avec le recollement, donne w_R(F) ≤ W + b + k ; le choix W = 2√(n log S_R(F)) conclut.
5. Minoration de la largeur pour Tseitin (Jukna, théorème 18.17) : la mesure µ(C) = taille minimale d’un ensemble de sommets dont les axiomes impliquent C est sous-additive, vaut 1 sur les axiomes et n sur la clause vide. Une clause intermédiaire, de mesure entre n/3 et 2n/3, doit contenir toutes les arêtes qui sortent de l’ensemble minimal correspondant : sa largeur est au moins l’expansion du graphe.
6. Pour le principe des tiroirs, on restreint les pigeons à un graphe biparti E de degré borné et expansif ; la formule E-PHP a des clauses de largeur d et O(dn) variables, et la largeur linéaire donne une taille 2^{Ω(n)} (Krajíček 2019, p. 277–280).
7. Selon Wigderson, la méthode de largeur unifie et simplifie les bornes connues, et révèle le rôle de l’expansion des graphes (Wigderson 2019, p. 86).

`[Inférence]` Le recollement de l’étape 2 est un argument local-global au sens du vocabulaire : on maîtrise chaque moitié d’une coupure en x, puis on recolle à largeur contrôlée.

## Travaux antérieurs employés

Liste établie d’après Krajíček 2019 (§ 5.9 et 13.7), Jukna (§ 18.6–18.8), Wigderson 2019 (§ 6.3) et le résumé ECCC ; l’article lui-même n’a pas été lu.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tseitin, formules de parité sur un graphe | 1968 | Fournit les formules dont la largeur se minore par l’expansion (Krajíček 2019, p. 280). | à verser |
| Krishnamurthy et Moll, tautologies difficiles | 1981 | Premiers à considérer la largeur des réfutations (Krajíček 2019, p. 112). | à verser |
| Haken, *The intractability of resolution* | 1985 | Borne exponentielle pour les tiroirs par comptage de goulots, que la largeur reprouve (Wigderson 2019, p. 86). | à verser |
| Urquhart, *Hard examples for resolution* | 1987 | Borne pour Tseitin sur expanseurs, reprouvée par la largeur (Krajíček 2019, p. 293). | à verser |
| Chvátal et Szemerédi, formules aléatoires | 1988 | Bornes pour les formules aléatoires, unifiées par la méthode (Wigderson 2019, p. 86). | à verser |
| Clegg, Edmonds et Impagliazzo, base de Gröbner et recherche de preuves | 1996 | Relation entre degré en calcul polynomial et taille, modèle du compromis (Krajíček 2019, p. 112). | à verser |
| Beame et Pitassi, *Simplified and improved resolution lower bounds* | 1996 | Antécédent direct que Ben-Sasson et Wigderson prolongent (Krajíček 2019, p. 112). | à verser |
| Lemme des mariages de Hall | 1935 | Une formule où chaque ensemble de clauses a assez de variables est satisfaisable (Jukna, affirmation 18.20). | non versé : outil élémentaire |
| Bonet et Galesi, recherche de preuves en résolution et calcul polynomial | 1999 | Montrent que le compromis est presque optimal (Jukna, remarque 18.14). | à verser |

## Ce qui avait échoué avant

- Les bornes de Haken (tiroirs), d’Urquhart (Tseitin) et de Chvátal–Szemerédi (formules aléatoires) existaient, mais chacune avec son propre argument de goulot : rien d’échoué, mais pas de méthode commune (catalogue, cas 10 ; Wigderson 2019, p. 86).
- Krajíček note que le principe des tiroirs, avec n² variables et des clauses de largeur n, échappe à toute minoration utile par la largeur seule (p. 277) : obstacle levé seulement en restreignant les pigeons à un graphe de degré borné, idée attribuée à Ben-Sasson et Wigderson (p. 277 et 292).
- Le principe des tiroirs faible (beaucoup plus de pigeons que de trous) a résisté plus longtemps ; Raz puis Razborov l’ont traité par d’autres moyens (Krajíček 2019, p. 292–293).

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte, d’après le résumé ECCC : un algorithme de recherche de preuves par programmation dynamique sur les clauses de petite largeur, dont le temps est au plus quasi polynomial en la taille de la plus petite réfutation arborescente `[résumé seulement]`.
- Se transporte, démontré : à de nombreuses familles (Tseitin, E-PHP, tiroirs binaires) par la seule minoration de la largeur (Krajíček 2019, théorèmes 13.3.4, 13.3.5, 13.3.7), et aux formules aléatoires (§ 13.4, non lu en détail). L’ingrédient transporté est une mesure qu’une restriction fait décroître, comme le note le catalogue.
- Se transporte, d’après le carnet : la largeur d’un problème de recherche se relève en taille de circuit monotone, même réel, par Garg, Göös, Kamath et Sokolov ([[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]]). `[Inférence]` C’est le pont inverse de l’interpolation de Pudlák ([[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]]) : de la largeur des preuves vers les circuits monotones.
- Ne se transporte pas, démontré : le compromis lui-même au-delà d’un facteur racine carrée (Bonet et Galesi). Ne se transporte pas en l’état : aux systèmes dont les lignes ne sont pas des clauses (plans sécants, Frege), où la largeur n’a pas d’analogue qui décroisse sous restriction `[Inférence]`.
- `[Inférence]` Le carnet a lui-même mesuré des largeurs minimales de déduction sur de petits cas (fiches du 28 novembre, par exemple [[2 - Constatations du laboratoire/2026-11-28-deux-minima-sur-base-2cnf-minimale|deux minima sur base 2-CNF minimale]]) ; le compromis de Ben-Sasson et Wigderson est le théorème qui donnerait sens asymptotique à ces largeurs, à condition que les clauses initiales restent étroites.

## Sources

- J. Krajíček, *Proof Complexity*, Cambridge University Press, paru en 2019, § 5.4, lemmes 5.4.1–5.4.2, théorèmes 5.4.3 et 5.4.5, p. 98–102 ; § 5.9, p. 112 ; § 13.3, théorèmes 13.3.4–13.3.7, p. 276–281 ; § 13.7, p. 291–293 `[lu]` (extraction de texte).
- S. Jukna, *Boolean Function Complexity*, Springer, 2012, § 18.6–18.8, théorèmes 18.11, 18.17, 18.19, lemmes 18.12–18.13, remarque 18.14, p. 513–519 `[lu]`.
- A. Wigderson, *Mathematics and Computation*, 2019, § 6.3, p. 86–87 `[lu]`.
- E. Ben-Sasson et A. Wigderson, « Short Proofs are Narrow — Resolution made Simple », [ECCC TR99-022](https://eccc.weizmann.ac.il/report/1999/022/), *Journal of the ACM* 48 (2001) 149–169 `[résumé seulement]` (résumé ECCC lu le 3 décembre 2026 ; références vérifiées dans Crossref).
- Catalogue : [preuves transportables, cas 10](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md).

## Ce que le carnet savait déjà

- `memoire.py mots "largeur résolution Ben-Sasson"` : aucune fiche ne contient tous les mots ; plus proches : fiches du laboratoire du 28 novembre sur des minima de largeur quatre ([[2 - Constatations du laboratoire/2026-11-28-quigley-minimum-largeur-quatre|Quigley]], [[2 - Constatations du laboratoire/2026-11-28-deux-minima-sur-base-2cnf-minimale|deux minima]], Lean), fiches 28, 32 et 35 sur les supports SAT, [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|ETH par déformation]]. `rg Ben-Sasson fiches/` : citations sans rapport (SNARK, bibliothèque transversale, MA_EXP, IP = PSPACE).
- `mots_sens.py`, question « déduire une borne de taille d’une réfutation en résolution à partir de la largeur de ses clauses ? » : les mêmes fiches de largeur quatre, [[1 - Fiches de fond/10-parites|fiche 10]], ETH, [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]] (piste 3 : relèvement de la largeur en taille monotone).
- Lues en entier : [[1 - Fiches de fond/09-complexite-preuves|fiche 09]], [[1 - Fiches de fond/10-parites|fiche 10]] ; en partie : quatre pistes (piste 3), ETH (questions et échecs).
- Bilan : le carnet connaissait le relèvement de la largeur vers les circuits monotones, mais n’avait aucune fiche sur le compromis taille–largeur lui-même ni sur l’expansion comme source de largeur.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ?]] (relie, en sens inverse de l'interpolation, la largeur en résolution aux circuits monotones dont part)
- compare : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (relie le compromis taille–largeur à la piste du relèvement de la largeur en taille monotone de)
- précise : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (précise ce qu'une borne dans un système précis apporte, par la largeur, au cadre de)
- éclaire : [[2 - Constatations du laboratoire/2026-11-28-deux-minima-sur-base-2cnf-minimale|Combien de clauses de largeur quatre faut-il pour exposer une contradiction binaire ?]] (motive par le compromis taille–largeur une lecture asymptotique des largeurs minimales mesurées dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md`](../../../fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md)
