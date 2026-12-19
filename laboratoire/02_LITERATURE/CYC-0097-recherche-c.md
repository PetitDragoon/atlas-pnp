<!-- 2026-12-15 · seconde recherche (recherche-c) du cycle CYC-0097, phase 5 · seconde-recherche-cyc97, Claude Opus 5.5, contexte neuf · pièces lues : AGENTS.md, .claude/workflow-agentique.md, spec.md du cycle, CYC-0097-C.md en entier, CYC-0097-litterature.md en entier, CYC-0096-recherche-c.md (forme) ; rapports A et B, notes-direction.md et carte.md non lus -->

# CYC-0097 · Seconde recherche avec les mots de C

Chercheur de la seconde recherche (`seconde-recherche-cyc97`, Claude Opus 5.5), 15 décembre 2026, phase 5. Ce rôle est distinct de l'explorateur C, du bibliothécaire et de la direction. J'ai lu en entier l'énoncé figé, le [rapport de C](../03_EXPLORATION/CYC-0097-C.md) et le [dossier du bibliothécaire](CYC-0097-litterature.md).

Aucune opération git, aucun téléchargement, aucun PDF ouvert. Les requêtes web ne contiennent que des termes mathématiques généraux. Pages lues : deux articles de Wikipédia (rendu HTML) ; le reste vient d'extraits de moteur et de notices.

Marques : `[lu]` (HTML lu), `[résumé seulement]` (notice ou extrait de moteur), `[de mémoire]`, `[Inférence]` (déduction de ma part).

## Questions et réponses

**L'invariant ν(S) de C, la plus grande famille dont aucun carré n'est sous la somme des produits croisés, était-il connu ?** Pas sous ce nom, mais son mécanisme et son rôle étaient au carnet. Le contre-audit O et la fiche du masque bornent déjà les témoins visibles par la largeur additive β(S), grâce au même pas : si u_a était sous la somme des autres, son carré serait sous les produits croisés. Le carnet savait aussi que cette borne n'est pas toujours atteinte (losange 𝔹[ε]/(ε²) : β = 2, une évaluation ne voit qu'un témoin). ν se place entre les deux : ρ ≤ ν ≤ β, et ν vaut exactement 1 sur le losange.

**L'exemple de C dans les parties finies de ℤ, avec les puissances de 3, est-il connu ?** Oui. Sur des singletons d'un groupe abélien, la condition de ν est « 2a ≠ b + c pour b ≠ c » : c'est la définition d'un ensemble sans progression arithmétique de trois termes (ensemble de Salem–Spencer). L'ensemble des entiers à chiffres ternaires 0 et 1 en est l'exemple classique, associé à Erdős et Turán 1936. Le carnet a ces références au registre maître, sans les avoir reliées au cycle.

**Les autres idées (test de groupe, valeur exacte de la restitution, Fano contre triples) sont-elles connues ?** Le chemin passif et la lecture « test de groupe » sont au carnet (fiche de l'erreur optimale, contre-audit O). La valeur exacte de la restitution par I_q et J_q, l'utilité de l'adaptativité après une collision et le contre-exemple de Fano ne sont retrouvés ni au carnet ni dans les sources consultées.

## Requêtes et résultats

### Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` date du 15 décembre à 22 h 34. Les dernières fiches modifiées datent de 22 h 33 : l'index est à jour. Je ne l'ai pas reconstruit.

**Par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 10`) :

| Requête | Ce qu'elle a rendu |
|---|---|
| « famille d'éléments dont aucun carré n'est sous la somme des produits croisés, invariant d'un semi-anneau idempotent » | 1. [Fiche du masque](../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) (« L'énoncé, en trois étages »). 2. [Passe du 11 décembre](../../fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md). 3 à 10. Familles de veille 172, 252, 201, 207, 182, 044, 251, 020, hors sujet. |
| « lemme des paires : deux témoins visibles ont des valeurs incomparables, antichaîne, absorption par le masque » | 1. Fiche du masque (« Antériorité »). Puis familles 267, 234, 169, 299, 111, 203, la fiche des règles ternaires, la fiche des copies du degré, le dépôt pequalnp a169. Seule la fiche du masque traite du sujet. |
| « ensemble sans progression arithmétique de trois termes, 2a = b + c, Salem Spencer, ensemble de Sidon, cap set » | 1. [Cap set par le rang](../../fiches/2026-11-29-resolution-cap-set-par-le-rang.md). 2. [Szemerédi quantitatif](../../fiches/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers.md). Puis familles 153, 159, 160, 191, le concept « Borner les ressources », Szemerédi par la récurrence multiple, deux clauses ternaires, méthode polynomiale. Aucune ne parle de semi-anneau. |
| « structure de rang un : le produit sur les coordonnées contraint les valeurs, borne non atteinte » | Méthode du rang de coupure, principe du rang faible, traces de décision, schémas à produit de clauses, familles 126 et 380, etc. Rien sur le prolongement masqué. |
| « une évaluation est un test de groupe sur un ensemble de candidats, réponses confondues par collision de valeurs » | Familles 024, 253, 116, quatre règles, traces de décision, indiscernables sans noms, fiches de fond 01, 21, 22. Rien de pertinent. |
| « chemin passif : sur la fonction nulle les réponses sont connues d'avance, l'adaptativité n'apporte rien » | Stepanov–Bombieri, inventaire des transformations, portes non cliques, puis au rang 4 la [fiche de l'erreur optimale](../../fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md) (« L'énoncé »), cadrage T1, grilles de parités. |
| « erreur exacte de restitution d'un témoin caché, jeu de cache-cache, recherche contre détection » | Concept « Contrôler un témoin », copies du degré, veille opengoat, cercle caché, familles 105, 292, 191, veille CIKP 2008. Rien sur un jeu de recherche. |
| « l'adaptativité redevient utile après une collision : identifier un élément quand deux candidats donnent la même réponse » | Chaînes d'implication, famille 243, recette du laboratoire, traces de décision, témoin choisi par oracle. Rien. |
| « nombre de couverture fractionnaire des réunions de deux membres, plan de Fano contre triples » | Schémas à produit de clauses, familles 118, 066, 007, 067, 162, 063, 025, traces de décision. Rien sur la couverture des réunions. |

**Par les mots** (`rg -il` dans `fiches/`, `laboratoire/02_LITERATURE/` et le registre maître, rapports du cycle exclus) :
- « irrédondan » : la fiche du masque et le [contre-audit O](passe-objet-manquant-2026-12-11/O-contre-audit.md), seuls.
- « antichaîne », « Dilworth » : les rapports G-B (C4), G-C (2.2) et M de la passe du 11 décembre (lemme d'antichaîne pour les treillis distributifs finis, w ≤ log₂|L|).
- « chemin passif|chemin fixe » : la fiche de l'erreur optimale et le contre-audit O.
- « test de groupe|group testing|tests groupés », « Dorfman », « cache-cache|hide-and-seek|search game », « Alpern|Gal » : rien hors du cycle.
- « Sidon » : seulement Jukna 2016 (circuits tropicaux et ensembles de Sidon), cité au rapport N de la passe du 11 décembre ; « sum-free » : un dossier de CYC-0083, hors sujet.
- « Salem », « Behrend », « Erdős–Turán » : le registre maître a Salem 1942, Behrend 1946, Erdős 1936, Turán 1936 et Roth 1953 ; la fiche cap set cite Behrend comme contre-modèle.
- « Fano » : des familles de veille et deux fiches, sans rapport avec un jeu de couverture.
- `memoire.py mots "progression arithmétique"` : cap set, familles 160 et 182, Skolem.

**Lues en entier** : la fiche du masque, la fiche de l'erreur optimale. **Lus en partie** : le contre-audit O (points 3, 4, 5, contre-exemples), la fiche cap set (questions, preuve, échecs antérieurs), les passages « antichaîne » des rapports G-B, G-C et M.

**Ce que le carnet avait, pièce par pièce.**
- *Absorption et irrédondance.* Contre-audit O, point 3, et fiche du masque, étage 3 point 4 : si a ∈ A(z) et u_a ≤ ⊕_{b≠a} u_b, alors u_a² ≤ ⊕_b u_a u_b ≤ H, contradiction. Les témoins visibles forment une famille irrédondante, donc |A(z)| ≤ β(S), avec β ≤ ⌊log₂|S|⌋ si S est fini, β = 1 dans une chaîne, K pour K morphismes séparants, atteinte dans 𝔹^K. C'est le mécanisme du lemme des paires de C, vu sous l'angle de l'irrédondance plutôt que de l'incomparabilité.
- *Borne non atteinte.* Fiche de l'erreur optimale, « Les généralisations qui tombent » : losange 𝔹[ε]/(ε²), β = 2 mais C₁ = 1. Le carnet savait donc que la borne par un invariant additif n'est pas toujours atteinte.
- *Antichaîne.* Le lemme d'antichaîne des sup-irréductibles (G-B C4, G-C 2.2) borne la largeur par log₂|L| dans un treillis distributif fini.
- *Chemin passif, test de couverture, symétrie des rails, (N − C)/(N + 1), plats affines.* Tout est dans la fiche de l'erreur optimale et le contre-audit O, section 5 : borne (N − C_q)/(N + 1), atteinte sous injectivité, « sinon C_q ne suffit pas », exemple des plats affines de 𝔽₃ (0 contre 1/3).
- *Ce qu'il n'avait pas.* L'invariant ν défini par les carrés et les produits croisés ; le cas ρ(𝒫(ℤ₄)) = 2 < ν = 3 ; le lien avec les ensembles sans progression ; les entiers I_q, J_q et la formule (N − I_q)/N ; l'adaptativité utile après une collision ; le contre-exemple de Fano ; tout renvoi aux tests groupés ou aux jeux de recherche.

### Recherche web

| Requête | Rendu |
|---|---|
| idempotent semiring irredundant family width semilattice breadth squares | Largeur (breadth) comme borne des familles irrédondantes (Choi et coauteurs, déjà au carnet ; un article sur les degrés de constructibilité ; un article de 2026 sur les semi-anneaux qui note β = 1 pour un ordre total). Aucune notion qui fasse intervenir les carrés ou les produits croisés. |
| sets of integers base 3 digits 0 and 1 no three-term arithmetic progression Erdős Turán Szekeres | Ensemble ternaire à chiffres 0 et 1, sans progression, de taille n^{log₃2} ; conjecture de Szekeres énoncée par Erdős et Turán ; réfutée par Salem et Spencer ; suites de Stanley. `[résumé seulement]` |
| Wikipédia, « Salem–Spencer set » | Définition, construction ternaire (sans attribution), Erdős et Turán 1936 pour la conjecture, Salem et Spencer 1942, Behrend 1946, Roth 1953. Aucune généralisation aux semi-groupes ni à 2a = b + c dans un groupe. `[lu]` |
| group testing with inhibitors non-binary outcomes threshold group testing confusable outcomes | Tests à seuil avec inhibiteurs (zone de réponses arbitraires), tests à seuil avec écart, tests semi-quantitatifs. Aucun modèle où la réponse révèle un ensemble sans en nommer l'élément de façon déterministe. `[résumé seulement]` |
| Wikipédia, « Group testing » | Dorfman 1943 ; borne d'information ⌈log₂ Σ_{i≤d} C(n, i)⌉, soit ⌈log₂(n + 1)⌉ pour d = 1, atteinte par la scission binaire généralisée (Hwang 1972) ; inhibiteurs (De Bonis 2007) ; seuil (Chen et Fu 2009) ; réponses à plus de deux valeurs. `[lu]` |
| hide-and-seek game von Neumann 1953 search games Alpern Gal | Alpern et Gal 2003 ; formalisation de Gal en 1979 ; origine chez Isaacs. Rien sur von Neumann 1953. `[résumé seulement]` |
| query complexity search versus decision bounded error finding marked element | Notes de cours : la borne classique n'a besoin que des cas « aucun » et « un seul marqué ». Rien sur une valeur exacte de l'erreur, ni sur une séparation décision–restitution en requêtes classiques. `[résumé seulement]` |
| fractional covering number of the hypergraph of unions of two edges, Fano plane | Définitions de τ*, dualité, le plan de Fano comme hypergraphe. Rien sur la couverture des réunions de q membres. `[résumé seulement]` |

Huit requêtes, deux pages lues.

### Idée par idée

**Idée 1 · L'invariant ν(S), l'encadrement ρ ≤ ν ≤ largeur, et ν non atteint (𝒫(ℤ₄)).**
- *Déjà dans le carnet* : le mécanisme (absorption par le masque, condition sur les carrés, contre-audit O point 3), la borne par un invariant additif β(S), sa valeur 1 dans une chaîne et K dans 𝔹^K, et le fait qu'elle n'est pas toujours atteinte (losange).
- `[Inférence]` *Comparaison exacte.* Une famille admissible pour ν est irrédondante : si yᵢ ≤ ⊕_{j≠i} y_j, alors yᵢ² ≤ ⊕_{j≠i} yᵢ y_j, qui est sous la somme des produits croisés. Donc ν ≤ β ≤ ⌊log₂|S|⌋ pour S fini. La borne de C, ν ≤ largeur de l'ordre ≤ |S| − 1, est plus faible que celle du carnet : dans 𝔹^K, la largeur de l'ordre vaut C(K, ⌊K/2⌋), alors que β = K. Inversement, ν est plus fin que β : ν(losange) = 1 = ρ, alors que β = 2. ν explique donc exactement le contre-exemple du losange, que β laissait ouvert.
- *Retrouvée par la bibliographie, pour un cas particulier* : dans 𝒫(G), G groupe abélien, avec la réunion et la somme de Minkowski, une famille de singletons {aᵢ} est admissible si et seulement si 2aᵢ ≠ a_j + a_k pour j ≠ k : c'est un ensemble sans progression arithmétique de trois termes (Salem 1942 ; Behrend 1946 ; Roth 1953). `[Inférence]` L'exemple de C dans 𝒫(ℤ) est l'ensemble ternaire à chiffres 0 et 1, classique (Erdős 1936, Turán 1936, conjecture de Szekeres ; suites de Stanley). La fiche cap set du carnet porte le même motif sous une autre forme : l'absence de progression rend diagonale la matrice B_{ab} = P(a + b) (Croot, Lev et Pach ; Ellenberg 2017). La condition de ν est l'analogue idempotent : la diagonale du tableau des produits n'est pas couverte par le reste du tableau. Ce rapprochement n'est écrit nulle part.
- *Non retrouvé* : ν pour un semi-anneau idempotent quelconque ; le résultat ρ(𝒫(ℤ₄)) = 2 < ν = 3, qui tient à la structure de rang un des u_a ; ρ ≥ min(2, ν). Aucune source sur la largeur (Ditor 1984, Notaro 2025, Choi 2020) ne fait intervenir le produit.

**Idée 2 · Évaluation lue comme un test de groupe, appauvri par des collisions, et chemin passif.**
- *Déjà dans le carnet* : le chemin passif (fiche de l'erreur optimale, « Idée de la preuve » ; contre-audit O, section 4) et la non-détermination par collision (plats affines de 𝔽₃, 𝒫(ℤ₇)). Le chemin passif est aussi l'argument de Fortnow 1988, déjà relevé.
- *Retrouvée par la bibliographie, comme cadre* : tests groupés adaptatifs (Dorfman 1943), borne d'information ⌈log₂(N + 1)⌉ pour au plus un défectueux, atteinte par scission (Hwang 1972) ; c'est la minoration n + 1 de la proposition 2.2 de C. Les réponses non binaires et les inhibiteurs (De Bonis 2007) ou les seuils avec zone arbitraire (Chen 2009) sont les voisins les plus proches des collisions. `[Inférence]` Aucun de ces modèles n'a de réponse qui dise « un élément de cet ensemble est positif » sans le nommer de façon déterministe, ni de réponse connue d'avance sur la population saine qui rende l'adaptativité inutile.

**Idée 3 · Valeur exacte de la restitution par I_q et J_q, formules (N − I_q)/(N + 1) et (N − I_q)/N, adaptativité utile après une collision.**
- *Déjà dans le carnet* : la borne (N − C_q)/(N + 1), son atteinte sous injectivité, l'écart décision–restitution dans les plats affines (n = 1, q = 1 : 0 contre 1/3).
- *Non retrouvée* : la formule exacte sous la symétrie des rails avec deux entiers I_q et J_q, le cas J_q = I_q donnant (N − I_q)/N, les valeurs Π₃ pour n = 2 (3/5 et 1/5), et le constat que l'adaptativité redevient utile après une collision (1/5 contre 2/5). Les jeux de recherche (Alpern 2003, Gal 1979) et le jeu de cache-cache matriciel (von Neumann 1953 `[de mémoire]`) traitent d'une valeur de jeu entre un chercheur et un caché, sans réponse qui confonde des cachettes. `[Inférence]` Le pas « succès ≤ nombre de feuilles / (N + 1) sous loi uniforme » est l'argument de comptage classique de la borne d'information des tests groupés ; la nouveauté de C est la feuille passive qui mêle « aucun » et les non couverts, et le paramètre J_q.

**Idée 4 · Plan de Fano contre triples.**
- *Déjà dans le carnet* : un autre contre-exemple au même énoncé (un seul point autorisé, n = 1).
- *Non retrouvée* : deux familles de même τ* dont les réunions de deux membres ont des τ* différents. Aucune source consultée ne traite τ* de l'hypergraphe des réunions de q arêtes. `[Inférence]` J'ai refait les certificats à la main : pour Fano, deux droites distinctes réunissent 5 points, une droite et {0} pèsent 3/9 + 2/9, d'où 5/9 de part et d'autre ; pour les triples, 6/10 de part et d'autre. Les erreurs 4/13 et 2/7 en découlent par (1 − κ)/(2 − κ).

Verdict — déjà dans le carnet

Précision. Le verdict porte sur l'idée 1. Son mécanisme (absorption, carrés sous les produits croisés), la borne par un invariant additif et le fait que cette borne n'est pas toujours atteinte étaient au carnet, avec β(S) à la place de ν(S) (contre-audit O, point 3 ; fiche du masque ; fiche de l'erreur optimale, losange). ν est un raffinement nouveau de β, entre ρ et β, qui rend compte du losange ; son cas des singletons est la condition de Salem–Spencer, et l'exemple ternaire de C est classique (Erdős et Turán). Le résultat ρ(𝒫(ℤ₄)) < ν n'a pas été retrouvé. Pour les autres idées : idée 2 au carnet (chemin passif) et rattachée aux tests groupés par la bibliographie ; idées 3 et 4 non retrouvées après la seconde recherche.

Test — Calculer ρ, ν et β sur tous les semi-anneaux commutatifs à addition idempotente d'au plus cinq éléments, puis sur 𝒫(ℤ_m) pour m = 4 à 7 : l'idée de C vaut si ν < β arrive souvent et si ρ = ν partout sauf dans des cas comme 𝒫(ℤ₄), et elle perd son intérêt si ν = β sauf dans le losange. En parallèle, confirmer ρ(𝒫(ℤ₄)) = 2 par énumération exhaustive pour n = 3, sans limite sur la taille des rails (16⁶ points), et comparer, pour les familles de singletons de 𝒫(ℤ_m), ν au plus grand ensemble sans progression de ℤ_m.

## Limites

- Aucun PDF ouvert. Hormis les deux pages Wikipédia, tout vient d'extraits de moteur et de notices. La notice de von Neumann 1953 est de mémoire.
- Huit requêtes web, en anglais, sans MathSciNet ni zbMATH. Les mots « square-irredundant », « midpoint-free » dans un semi-groupe et « dissociated » n'ont pas été cherchés séparément.
- « Non retrouvé » ne veut pas dire « nouveau ». La formule exacte de la restitution pourrait exister dans la littérature sur les tests groupés à réponses confondues, que je n'ai pas parcourue en entier.
- Je n'ai pas vérifié les preuves de C, sauf les certificats de Fano et l'inégalité ν ≤ β, faits à la main.
- Le contrôle bibliographique demande deux registres d'attente : le mien et celui du bibliothécaire (Ditor 1984, Scheinerman 1997).
- Modèle de la même famille que les auteurs des fiches.

## Sources

- Salem 1942 : R. Salem et D. C. Spencer, « On sets of integers which contain no three terms in arithmetical progression », PNAS 28(12), p. 561–563 `[résumé seulement, registre maître]`.
- Behrend 1946 : F. A. Behrend, même titre, PNAS 32(12), p. 331–332 `[registre maître, non relu]`.
- Erdős 1936, Turán 1936 : P. Erdős et P. Turán, « On some sequences of integers », J. London Math. Soc. 11(4), p. 261–264 `[résumé seulement]`.
- Roth 1953 `[par la page Wikipédia, registre maître]`.
- Ellenberg 2017 ; Croot 2016, Lev 2016, Pach 2016 `[par la fiche cap set du carnet]`.
- Choi 2020, Ghandehari 2020, Pham 2020 `[par le carnet ; notice revue]` ; Ditor 1984 et Notaro 2025 `[par le dossier du bibliothécaire]`.
- Dorfman 1943 ; Hwang 1972 ; De Bonis 2007 ; Chen 2009, Fu 2009 `[par la page Wikipédia « Group testing », lue]`.
- Alpern 2003, Gal 2003, *The Theory of Search Games and Rendezvous* `[résumé seulement : notice LSE]` ; Gal 1979 `[résumé seulement]` ; von Neumann 1953 `[de mémoire]`.
- Fortnow 1988, Sipser 1988 ; Yao 1977 ; Scheinerman 1997, Ullman 1997 `[par le carnet et le bibliothécaire]`.
- Jukna 2016 `[cité par le rapport N de la passe du 11 décembre]`.
- Pages : https://en.wikipedia.org/wiki/Salem%E2%80%93Spencer_set ; https://en.wikipedia.org/wiki/Group_testing ; https://researchonline.lse.ac.uk/id/eprint/12787.
- PDF à ouvrir, si l'on veut lire : Gasarch, Glenn et Kruskal, notes sur les ensembles sans progression, https://www.cs.umd.edu/~kruskal/papers/threefree.pdf (gratuit, page de l'auteur) ; Salem et Spencer 1942, https://pmc.ncbi.nlm.nih.gov/articles/PMC1078539/ (gratuit, PMC).
- CSV d'attente : `memoire/bibliographie-a-integrer/2026-12-15-cyc97-recherche-c.csv`.
