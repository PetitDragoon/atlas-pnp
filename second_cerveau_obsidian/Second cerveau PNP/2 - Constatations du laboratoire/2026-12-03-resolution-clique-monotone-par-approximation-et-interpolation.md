---
aliases:
  - "Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md"
---

# Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ?

Statut — Résultat publié (Razborov, 1985 ; Alon et Boppana, 1987 ; transport par Krajíček et Pudlák, *Journal of Symbolic Logic*, 1997). Preuve lue dans trois manuels de la bibliothèque locale (Arora et Barak, brouillon de 2007 ; Jukna 2012 ; Krajíček 2019), par extraction de texte, le 3 décembre 2026 ; articles originaux non lus.  
Relevé — 2026-12-03  
Mots-clés — circuits monotones, clique, Razborov, méthode d’approximation, lemme des tournesols, indicateurs de cliques, Alon–Boppana, interpolation faisable, Craig, plans sécants, circuits monotones réels, Pudlák, Krajíček, paire clique-coloration, approximation, réduction, une petite famille d’ensembles imite chaque porte, une preuve courte fournit un petit circuit  
Concepts — transfert, borne, comptage, barriere, verification

## Questions et réponses

**Comment montrer qu’un circuit fait seulement de ET et de OU doit être exponentiellement grand pour reconnaître les graphes qui contiennent une grande clique ?** On remplace chaque porte par une approximation grossière : un OU d’un nombre borné d’indicateurs de petites cliques. Chaque remplacement ne se trompe que sur une petite fraction de deux familles de graphes test, les cliques plantées et les graphes multipartis complets. Or aucune approximation de cette forme ne se trompe peu sur les deux familles. Un petit circuit cumulerait trop peu d’erreurs, d’où la borne.

**Que démontrent Razborov, puis Pudlák avec l’interpolation faisable de Krajíček ?** Razborov (1985) montre qu’aucun circuit monotone de taille polynomiale ne calcule la clique ; avec Alon et Boppana (1987), la borne devient 2^{Ω(√k)} pour k ≤ n^{1/4} (Arora et Barak, théorème 13.9). Krajíček (1997) observe qu’une réfutation courte en résolution d’une conjonction A(p, q) ∧ B(p, r) fournit un petit circuit qui sépare les deux ensembles définis par A et B, monotone quand p n’apparaît que positivement dans A. Pudlák (1997) étend cela aux plans sécants avec des circuits monotones réels et prouve la borne de clique pour ces circuits : toute réfutation en plans sécants des clauses clique-coloration a une taille 2^{n^{Ω(1)}} (Krajíček 2019, théorèmes 18.1.3, 18.1.4 et corollaire 18.1.5).

**Quand la méthode échoue-t-elle ?** Dès qu’on autorise la négation. La fonction « couplage parfait » se calcule en temps polynomial mais exige m^{Ω(log m)} portes monotones (Jukna, § 9.11), et Tardos a exhibé un écart exponentiel. Razborov (1989) a montré que sa méthode, sous une forme générale, ne donne qu’une borne faible contre les circuits avec négation `[de mémoire]`. Côté preuves, aucun système capable de démontrer le principe des tiroirs faible ne peut avoir d’interpolation monotone par circuits booléens (Krajíček 2019, théorème 18.7.1).

## En mots simples

On veut prouver qu’un circuit qui n’a pas le droit de dire « non » doit être énorme pour détecter un grand groupe de sommets tous reliés entre eux. Suivre ce que calcule chaque porte est sans espoir. On remplace donc chaque porte par une version simplifiée, choisie dans une petite famille de formes faciles, et l’on compte les erreurs que chaque simplification introduit sur deux sortes de graphes test. Chaque simplification coûte peu, alors que la forme finale se trompe forcément beaucoup : le circuit doit avoir beaucoup de portes. Plus tard, on a remarqué qu’une preuve courte d’impossibilité, découpée en deux camps qui ne partagent que quelques variables, se lit comme un circuit de ce type. La borne sur les circuits devient alors une borne sur la longueur des preuves.

## Ce qui a débloqué

- **Familles** — approximation, réduction
- **Sphère de départ** — complexité et algorithmes (circuits monotones)
- **Transformation** — remplacer le calcul exact d’une porte par l’union et l’intersection approchées dans un treillis de familles d’ensembles à peu d’éléments minimaux (OU d’au plus m indicateurs de cliques de taille au plus ℓ), puis mesurer l’écart à la fonction sur deux lois de graphes ; ensuite, pour le transport, remplacer une réfutation par le circuit qui dit quel camp de clauses est réfuté une fois les variables communes fixées
- **Sphère d’accueil** — combinatoire et graphes (lemme des tournesols d’Erdős et Rado), probabilités (deux lois de graphes test) ; logique et preuve pour le transport (interpolation de Craig rendue quantitative)
- **Outil** — lemme des tournesols : une famille de plus de ℓ!(p − 1)^ℓ ensembles de taille au plus ℓ contient p ensembles d’intersections deux à deux égales ; on « cueille » ces p ensembles en les remplaçant par leur cœur (Jukna, p. 248–249 ; Arora et Barak, lemme 13.12) ; pour le transport, la construction de séparation de Pudlák qui suit une réfutation en plans sécants pas à pas (Krajíček 2019, lemme 18.1.1, théorème 18.1.3) — ancrage : « On remplace chaque porte par une approximation grossière : un OU d’un nombre borné d’indicateurs de petites cliques. »
- **Hypothèse qui rend l’outil applicable** — la monotonie : chaque porte est un ET ou un OU, donc l’approximation peut rester dans un treillis de familles closes vers le haut ; côté preuves, les variables communes p n’apparaissent qu’avec un seul signe dans l’un des deux camps (cadre monotone, Krajíček 2019, p. 354) — ancrage : « monotone quand p n’apparaît que positivement dans A »
- **Forme d’obstacle levé** — il fallait borner tous les petits circuits d’un coup, alors qu’on ne savait suivre qu’un circuit particulier ; on compte à la place les erreurs d’une imitation grossière, porte par porte — ancrage : « Chaque remplacement ne se trompe que sur une petite fraction de deux familles de graphes test »
- **Ce que l’outil ne donne pas** — aucune borne contre les circuits avec négation (couplage parfait, fonction de Tardos) ; aucune borne pour les systèmes de preuve assez forts pour prouver le principe des tiroirs faible, ni, sous hypothèse cryptographique, pour Frege étendu et les Frege à seuil (Krajíček 2019, théorèmes 18.7.1 à 18.7.3)
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé (Arora et Barak, brouillon, exemple 22.7, discutent sans trancher : la preuve est constructive, mais la notion de fonction monotone aléatoire manque) ; algébrisation : non analysé

## Comment la preuve marche

D’après Arora et Barak (brouillon du 8 janvier 2007, § 13.3, p. 242–244), Jukna (2012, § 9.1 et 9.10, p. 248–252 et 276–278) et Krajíček (2019, § 13.5, 17.1 et 18.1) :

1. Deux lois test (Arora et Barak, p. 242) : Y plante une clique sur k sommets tirés au hasard ; N colore les sommets avec k − 1 couleurs et relie deux sommets de couleurs différentes. La clique vaut 1 sur Y et 0 sur N.
2. Un OU d’indicateurs C_S avec |S| ≤ ℓ ≈ √k/10 vaut presque toujours 1 sur N ou presque toujours 0 sur Y (lemme 13.10, p. 243) : il ne peut pas imiter la clique.
3. Construction du circuit approché porte à porte (lemme 13.11, p. 243–244). Pour un OU, on réunit les deux familles puis on cueille des tournesols tant qu’il y a plus de m ensembles. Pour un ET, on prend les unions S_i ∪ T_j, on écarte celles de taille supérieure à ℓ, puis on cueille. Jukna note une asymétrie : les ET demandent plus de travail que les OU (p. 249).
4. Chaque cueillette n’introduit qu’une erreur de probabilité au plus 2^{−p} sur N, car les pétales sont disjoints hors du cœur et une coloration aléatoire les traite indépendamment (p. 244) ; les autres opérations n’introduisent pas d’erreur du mauvais côté. Un circuit de taille s cumule donc au plus s fois une petite erreur, ce qui contredit l’étape 2 si s < 2^{ε√k}.
5. Forme générale (Jukna, § 9.10, théorème 9.30) : tout treillis « légitime » de familles monotones donne une borne égale à la distance de la fonction au treillis. Le lemme des tournesols borne le nombre d’éléments minimaux d’une famille close (lemme 9.32).
6. Transport. Si une réfutation π de A(p, q) ∧ B(p, r) est donnée, on fixe p := u et l’on scinde chaque inégalité en deux, l’une sur q, l’autre sur r, de sorte que les deux impliquent l’originale. À la fin, l’une des deux moitiés est contradictoire et l’on sait quel camp est réfuté (Krajíček 2019, p. 384–386 ; Jukna, lemme 19.13, p. 535–536). Quand les coefficients de p sont de même signe dans A, ce calcul se fait par un circuit monotone réel de taille O(|π|) (théorème 18.1.3).
7. La borne de Razborov s’étend aux circuits monotones réels, d’où la borne exponentielle pour les plans sécants sur clique-coloration (Krajíček 2019, théorème 18.1.4 et corollaire 18.1.5 ; Jukna, théorème 19.14). Krajíček résume le principe : cette méthode « reduces proof complexity to circuit complexity » (p. 355).

`[Inférence]` Le squelette de Razborov (une erreur par porte, sommée) survit chez Pudlák : seul le modèle de circuit change, du booléen au réel monotone, ce qui illustre le critère 3 du catalogue transportable.

## Travaux antérieurs employés

Liste établie d’après les trois manuels lus (Arora et Barak, § 13.3 ; Jukna, chapitres 9 et 19 ; Krajíček 2019, § 13.5, 17.9 et 18.1). Les articles originaux n’ont pas été lus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Erdős et Rado, lemme des tournesols | 1960 | Borne le nombre d’ensembles avant qu’une cueillette soit possible (Arora et Barak, lemme 13.12, réf. [ER60]). | à verser |
| Razborov, *Lower bounds for the monotone complexity of some Boolean functions* | 1985 | Méthode d’approximation et borne superpolynomiale pour la clique (Krajíček 2019, [430]). | cette fiche |
| Razborov, borne pour le permanent logique (couplage parfait) | 1985 | Montre m^{Ω(log m)} pour une fonction de P : la monotonie est indispensable (Jukna, § 9.11). | à verser |
| Alon et Boppana, *The monotone circuit complexity of Boolean functions* | 1987 | Porte la borne à 2^{Ω(√k)} (Arora et Barak, théorème 13.9 ; Krajíček 2019, théorème 13.5.3). | à verser |
| Tardos, écart exponentiel entre complexité monotone et générale | 1988 | Montre que la borne monotone ne passe pas aux circuits généraux (Arora et Barak, p. 242). | non versé : cité pour la limite seulement |
| Krajíček, *Lower bounds to the size of constant-depth propositional proofs* | 1994 | Première formulation de l’interpolation faisable (préprint de 1991, Krajíček 2019, p. 381). | à verser |
| Razborov, *Unprovability of lower bounds on the circuit size in certain fragments of bounded arithmetic* | 1995 | Ses « théories scindées » contiennent une interpolation qui a inspiré Krajíček (p. 381). | à verser |
| Bonet, Pitassi et Raz, plans sécants à petits coefficients | 1997 | Premier usage de la méthode pour les plans sécants (Wigderson 2019, p. 87 ; Krajíček 2019, p. 381–382). | à verser |
| Krajíček, *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic* | 1997 | Cadre général et interpolation monotone pour la résolution (Krajíček 2019, § 17.1 et 13.5). | à verser |
| Pudlák, *Lower bounds for resolution and cutting plane proofs and monotone computations* | 1997 | Circuits monotones réels, interpolation pour les plans sécants et borne de clique pour ces circuits. | cette fiche |
| Haken et Cook, circuits monotones réels | 1999 | Seconde borne pour les circuits monotones réels, par comptage de goulots (Jukna, p. 265 ; Krajíček 2019, théorème 18.1.4 (ii)). | à verser |

## Ce qui avait échoué avant

- Avant 1985, aucune borne superpolynomiale n’était connue pour une fonction explicite, même en monotone `[de mémoire]` ; tentative arrêtée, non impossibilité.
- L’espoir que la complexité monotone d’une fonction monotone soit polynomialement liée à sa complexité générale a été réfuté par Razborov lui-même (couplage parfait), puis par Tardos (Arora et Barak, p. 242) : impossibilité démontrée pour ce raccourci.
- Côté preuves, Krajíček voulait étendre l’interpolation aux systèmes de Frege de profondeur bornée pour obtenir l’indépendance des principes de comptage modulaire via des bornes contre AC⁰[p] ; cela n’a pas marché et l’indépendance fut prouvée autrement (Krajíček 2019, p. 381) : tentative arrêtée.
- Pour les plans sécants généraux (non arborescents), aucune autre méthode n’était connue ; Jukna note que les techniques de son § 19.3 ne valent que pour les preuves arborescentes (p. 534).

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte `[Inférence]` : le décompte « une petite erreur par porte » se transporte à tout modèle où chaque porte est non décroissante, y compris réelle, parce que la construction n’utilise que la monotonie (Jukna, théorème 9.21). Il passe aussi de la logique au calcul par l’interpolation, dès que la preuve se scinde en deux camps reliés par peu de variables.
- Ne se transporte pas, démontré : la monotonie. Avec une seule porte non monotone unaire, n − 1 portes réelles monotones calculent toute fonction (Jukna, proposition 9.23, p. 268) ; Jukna conclut : « monotonicity is crucial here » (p. 268).
- Ne se transporte pas, démontré : l’interpolation monotone aux systèmes qui prouvent le principe des tiroirs faible (théorème 18.7.1) ; l’interpolation non monotone à Frege étendu si RSA est sûr (théorème 18.7.2, Krajíček et Pudlák).
- Contre-modèle `[de mémoire]` : Razborov (1989) borne ce que la méthode d’approximation peut donner contre les circuits généraux. Le catalogue du carnet parle d’une borne quadratique ; ce chiffre n’a été vérifié dans aucune source lue. Jukna (p. 569–571) présente seulement la « méthode de fusion » issue du même article (lemme 20.6).
- `[Inférence]` Lien avec la [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|fiche des quatre pistes]] : le relèvement de Garg, Göös, Kamath et Sokolov transforme la largeur en résolution en taille de circuit monotone, y compris réel. C’est le sens inverse de l’interpolation de Pudlák, et il bute sur le même obstacle : les fonctions tranches ont des formules monotones réelles de taille linéaire.

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon du 8 janvier 2007, § 13.3, théorème 13.9, lemmes 13.10 à 13.12, p. 242–244 (pagination globale) ; § 22.2, exemple 22.7, p. 440 `[lu]` (extraction de texte du fichier de la bibliothèque, qui est ce brouillon).
- S. Jukna, *Boolean Function Complexity*, Springer, 2012, § 9.1 (p. 248, 249, 252 ; p. 246–247 et 250–251 absentes de l’extraction), § 9.6 (p. 265, 267–268), § 9.10 (p. 276–278), § 9.11 (p. 279), § 19.4 (p. 534–537), § 20.3 (p. 569–571) `[lu]`.
- J. Krajíček, *Proof Complexity*, Cambridge University Press, paru en 2019, théorème 1.4.3 (p. 29–30), § 13.5 (p. 286–288), § 17.1 (p. 353–356), § 17.9 (p. 380–382), § 18.1 (p. 384–387), § 18.7 (p. 403–404) `[lu]`.
- A. Wigderson, *Mathematics and Computation*, 2019, § 6.4, p. 87 `[lu]`.
- Razborov 1985 ; Alon et Boppana 1987 ; Krajíček 1997 ; Pudlák 1997 ; Bonet, Pitassi et Raz 1997 ; Razborov 1989 `[résumé seulement]`, par les manuels ci-dessus ; références vérifiées dans Crossref le 3 décembre 2026 (DOI dans la bibliographie).
- Catalogue : [preuves transportables, cas 5](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md).

## Ce que le carnet savait déjà

- `memoire.py mots "Razborov circuits monotones clique"` : aucune fiche ne contient tous les mots ; plus proches : [[1 - Fiches de fond/03-preuves-naturelles|preuves naturelles]], [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]], famille 189 (clique inévitable). `memoire.py mots "interpolation faisable"` : rien sur l’interpolation de Krajíček ; [[1 - Fiches de fond/14-limites-compression|limites de compression]] parle d’une autre interpolation (évaluation point par point). `rg "Pudl[aá]k|Krajíček"` : seulement la bibliothèque transversale et une fiche de veille.
- `mots_sens.py`, deux questions (« circuit monotone qui détecte une clique… exponentiellement grand ? », « borne sur les preuves ramenée à des circuits monotones qui séparent deux ensembles ? ») : familles de veille 170, 112, 189, 379, [[2 - Constatations du laboratoire/2026-12-01-methode-magnification|magnification]], [[1 - Fiches de fond/07-magnification|fiche 07]], [[1 - Fiches de fond/06-williams|fiche 06]] ; aucune ne traite Razborov ni l’interpolation.
- Lues en entier : [[1 - Fiches de fond/03-preuves-naturelles|fiche 03]], [[1 - Fiches de fond/09-complexite-preuves|fiche 09]], [[1 - Fiches de fond/14-limites-compression|fiche 14]], [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]] ; en partie : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]] (piste 3, fonctions tranches et relèvement), [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|prouver une absence]] (table où « borne monotone de Razborov » est citée comme exemple d’approximation).
- Bilan : le carnet citait la borne monotone de Razborov comme exemple, sans fiche ; il ne connaissait ni le lemme des tournesols, ni l’interpolation faisable, ni la borne de Pudlák.

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (relie, par l'interpolation de Pudlák qui change une réfutation en circuit monotone réel, l'obstacle des fonctions tranches rencontré par la piste du relèvement de la largeur dans)
- précise : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (précise, par les tournesols et les deux lois de graphes test, l'exemple de la borne monotone de Razborov cité de mémoire dans)
- éclaire : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (illustre par une borne constructive hors de portée de la définition, faute de fonction monotone aléatoire, la barrière de)
- éclaire : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (illustre par les plans sécants une borne pour un système de preuve précis tirée d'une borne de circuits, telle que la décrit)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md`](../../../fiches/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation.md)
