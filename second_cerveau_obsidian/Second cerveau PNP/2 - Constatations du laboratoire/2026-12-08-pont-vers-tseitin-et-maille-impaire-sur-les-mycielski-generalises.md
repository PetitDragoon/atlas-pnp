---
aliases:
  - "En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises.md"
---

# En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9

Statut — CYC-0091 clos au niveau 3 le 8 décembre 2026 (protocole 2). Transformation T1 de la [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|fiche de cadrage]], route « Montrer qu'une réfutation est longue ». Résultat local sur une famille de graphes et deux systèmes de preuve algébriques. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-audit.md) · [C-519 à C-527](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-519)  
Relevé — 2026-12-08  
Mots-clés — Mission Floki, cycle 91, Nullstellensatz, calcul polynomial, degré de réfutation, 3-coloration, graphes de Mycielski généralisés, maille impaire, plan projectif réel, quadrangulation, graphe des faces, Tseitin, coupe équilibrée, relation d-laurentienne, Buss–Grigoriev–Impagliazzo–Pitassi, caractéristique impaire, 𝔽₃, système uniforme, caractéristique d'Euler, Krajíček, design, relèvement, certificat entier, Lean, décomposition  
Concepts — borne, transfert, verification, barriere

## Questions et réponses

**Le degré d'une réfutation de la 3-coloration de ces graphes croît-il sans borne sur 𝔽_p ?** On ne le sait toujours pas. La question se réduit maintenant à une seule propriété, L_𝒫(d), qui dit qu'on peut relever des « pas » d'une arête à l'autre en vraies couleurs, de façon cohérente à toute distance. Sur les cas calculés, le degré vaut 5 tant que la maille impaire g reste au plus 7. Il monte à 7 quand g vaut 9, pour G_{4,3} comme pour G_{5,3}.

**Que donne le pont vers Tseitin ?** En caractéristique différente de 2, le degré de la coloration est au plus deux fois celui de Tseitin sur le graphe des cases, et ce pont vaut pour toute surface fermée découpée en carrés. Tseitin y demande un degré au moins de l'ordre de min(k, r)/2, 𝔽₃ compris, et il vaut exactement 4 plus une largeur du graphe des cases. Mais le pont va dans le mauvais sens pour un minorant, et Tseitin suit la largeur du graphe et non la maille impaire.

**Le critère d'Euler de Krajíček tranche-t-il la question ?** Non. Il ne vaut que pour des familles symétriques par toutes les permutations, et celle-ci ne l'est pas. La piste T1 se ferme donc sur cette famille, et la suite passe par la maille impaire.

## En mots simples

On veut montrer qu'un raisonnement algébrique a besoin d'équations de plus en plus longues pour prouver qu'un graphe ne se colorie pas en trois couleurs. Ces graphes se dessinent sur une surface fermée découpée en carrés. Sur une telle surface, on peut remplacer chaque couleur par une flèche « monte » ou « descend » sur chaque arête, et le problème devient un puzzle de parité sur les cases. Ce puzzle de parité est difficile, et l'on sait le démontrer. Malheureusement, la traduction ne garantit que dans un sens que les deux problèmes se ressemblent : la difficulté du puzzle ne se reporte pas sur la coloration. Les calculs disent que la longueur utile suit la plus petite boucle impaire du graphe, et le cas qui trancherait, G_{4,4}, reste juste hors de portée.

## Ce qui a débloqué

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes (complexité des preuves)
- **Transformation** — Lire G_{k,r} comme une quadrangulation du plan projectif réel, remplacer les couleurs par les pas σ_e (« l'arête monte ») et la coloration par le système de Tseitin modulo 2 sur le graphe des cases.
- **Sphère d'accueil** — topologie des surfaces, théorie des graphes, logique (structures uniformes)
- **Outil** — Les relations d-laurentiennes de Buss, Grigoriev, Impagliazzo et Pitassi 2001, adaptées d'un graphe expanseur à une coupe équilibrée. — ancrage : « Tseitin y demande un degré au moins de l'ordre de min(k, r)/2, 𝔽₃ compris »
- **Hypothèse qui rend l'outil applicable** — Chaque arête borde exactement deux cases, le graphe des cases est connexe et la charge totale est impaire ; la caractéristique est différente de 2. — ancrage : « En caractéristique différente de 2, le degré de la coloration est au plus deux fois celui de Tseitin sur le graphe des cases »
- **Forme d'obstacle levé** — Tseitin n'avait de minorant de degré qu'avec un graphe expanseur ; une coupe équilibrée suffit, et l'on obtient une caractérisation exacte, 4 + W. — ancrage : « il vaut exactement 4 plus une largeur du graphe des cases »
- **Ce que l'outil ne donne pas** — Un minorant pour la coloration : il faudrait une réduction de Tseitin vers la coloration, qui n'existe pas ici. La dépendance en la maille impaire. Le cas 𝔽₃ pour la coloration.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (borne sur un système de preuve fixé, sur une famille fixée)

## Résultat

**Cadre.** G_{k,r} = M_r(C_{2k+1}) est le graphe de Mycielski généralisé, de maille impaire g = min(2k + 1, 2r + 3). P(G) est le système de la 3-coloration au codage booléen, d^F son degré de réfutation sur le corps F, en Nullstellensatz (NS) ou en calcul polynomial (PC). [Énoncé figé](../../../laboratoire/01_PROBLEM/cycle-0091/spec.md)

**Ce qui est établi, niveau 3.**

| Résultat | Affirmation |
|---|---|
| Pont : d(P(G)) ≤ 2·d(Ts₂(G*)) en NS et en PC, caractéristique ≠ 2, toute quadrangulation d'une surface fermée, sans constante | C-519 |
| Coupe équilibrée de G*_{k,r} ≥ min(k, r) ; d_PC(Ts₂(G*)) ≥ max(4, ⌊min(k, r)/2⌋ + 1), 𝔽₃ compris ; d_NS(Ts₂(G*)) = 4 + W, valeurs 10 à 20 | C-520 |
| G_{k,r} est une quadrangulation de ℝP² ; d_NS ≥ 5 pour k ≥ 2 (G_{1,1} vaut 4) ; majorants δ(2k + 1) et 6k + 3 ; d = 5 pour k ∈ {2, 3} ; d sur 𝔽_p égal à d sur ℚ sauf pour un nombre fini de p | C-521 |
| G_{4,3} = G_{5,3} = 7 sur 𝔽₅, 𝔽₇, 𝔽_{1000003} ; G_{4,3} ≤ 7 sur ℚ (certificat entier, constante 108) ; G_{4,4} ∈ {7, 8} | C-522 |
| P(G_{k,r}) n'est pas uniforme au sens de Krajíček 2000 (k ≥ 2) | C-523 |
| Le mécanisme de degré 3 sur 𝔽₂ n'a pas d'analogue à coefficients constants en caractéristique impaire | C-524 |
| Question 1 ⟺ L_𝒫(d) pour tout d ; R_p(c) suffirait | C-525 |
| Monotonie par homomorphisme, portée au niveau 3 | C-501, version 2 |

[Démonstration déposée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0091.md) · [Version corrigée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md) · [Réponse du rédacteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md)

**Réfuté.** « La famille entre dans le cadre du théorème 6.1 de Krajíček 2000 » (C-526, cause : lemme manquant, la version ordonnée ou diédrale du critère). [Mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

**Conjecture.** Pour p ≥ 5, le degré ne dépend que de g et croît linéairement avec lui (C-527, idée de l'explorateur C). Ses deux premiers tests à g = 9 tiennent. Le calcul décisif est G_{4,4} au degré 7 : le degré 8 réfuterait la forme forte, sans toucher la forme faible d ≥ c_p·min(k, r).

**Formalisation.** [Pont.lean](../../../laboratoire/06_LEAN/CYC-0091/Pont.lean), 67 déclarations : identité de face, cœur local de la substitution σ_e, structure de G_{k,r} sur dix couples, lemme de coupe en général sous six hypothèses vérifiées sur dix couples, cœur combinatoire de l'argument de Buss et coauteurs en général, Q1-d en toute caractéristique ≠ 2. Aucune cible figée : le niveau 4 est exclu. [Formalisation](../../../laboratoire/06_LEAN/CYC-0091/formalisation.md)

**Expérience.** Un second programme retrouve G_{4,3} = 7 et en extrait une réfutation, vérifiée terme à terme et relevée sur ℤ. Le degré de Tseitin sur le dual suit la coupe équilibrée et non g. [Expérience](../../../laboratoire/07_EXPERIMENTS/CYC-0091/experience.md)

## Portée

- **Pour la route « Montrer qu'une réfutation est longue ».** La ligne du tableau ne bouge pas. Sur cette famille, les majorants sont linéaires en min(k, r) et les minorants restent constants : 5, puis 7 sur deux témoins.
- **Ce que le résultat ne dit pas.** Il ne donne aucun minorant croissant pour la coloration, ni la valeur sur ℚ de G_{4,3}, ni le cas 𝔽₃ (degré 6 de G_{4,3} indécidé), ni la valeur exacte de G_{4,4}.
- **Portée générale.** Résultat local. Il ne déplace aucune obligation de P contre NP.
- **Nouveauté.** Non revendiquée. L'adaptation de Buss et coauteurs à une coupe équilibrée et la caractérisation 4 + W ne figurent pas dans la littérature lue, mais une même famille de modèles a produit toutes les pièces.

## Ce que le carnet savait déjà

- **Avant le cycle** : la [[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|fiche du cycle 87]] (degré 3 sur 𝔽₂, majorant linéaire sur ℚ, monotonie au niveau 2) et la [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|fiche de cadrage T1]] (critère d'Euler, issue (a) à trancher).
- **Bibliothécaire du cycle** ([livrable](../../../laboratoire/02_LITERATURE/CYC-0091-litterature.md)) et **bibliothécaire de l'ingrédient** ([livrable](../../../laboratoire/02_LITERATURE/CYC-0091-ingredient-designs.md)) : le pont vers Tseitin₂(G*), la cible des designs dans ℤ[1/2] et le relèvement par Fourier pour p ≥ 5. Leurs requêtes par les mots et par le sens figurent dans leurs livrables.
- **Seconde recherche avec les mots de C** ([dépôt](../../../laboratoire/02_LITERATURE/CYC-0091-recherche-c.md)) : la maille impaire comme paramètre unique n'a pas été retrouvée.

## Le cycle en image, et les réflexes des agents

Trois bateaux cherchaient un vent qui grossit avec la taille de la mer. Le cadre d'Euler promettait une carte des vents pour toutes les mers à la fois. Il ne vaut que pour des mers parfaitement symétriques, et la nôtre ne l'est pas. Restent deux témoins : à boucle impaire 9, la houle monte bien d'un cran.

- **L'explorateur C**, parti de l'énoncé seul, a vu que la maille impaire range toutes les valeurs calculées. C'est l'axe du cycle.
- **Le rédacteur** a construit le pont vers Tseitin, puis il a lui-même noté que ce pont va dans le mauvais sens pour un minorant.
- **L'expérimentateur** a refait G_{4,3} avec un programme écrit à neuf. Il en a tiré une réfutation à coefficients entiers, qui ramène le majorant sur ℚ de 8 à 7.
- **Le contradicteur** a trouvé le seul vrai trou, dans la non-uniformité : une symétrie peut aussi échanger les couleurs. Il a aussi trouvé la phrase fausse sur G_{1,1}.
- **L'auditeur** a rapproché les pièces et corrigé des statuts périmés : trois programmes portent la valeur 20 de Tseitin, et G_{4,4} vaut 7 ou 8, pas 9.

## Provenance et coûts

- **Rôles.** Protocole 2, onze intervenants distincts, tous des agents Claude Opus : bibliothécaire, explorateurs A, B et C (C scellé jusqu'à la confrontation), seconde recherche, bibliothécaire de l'ingrédient (ajouté à la demande de l'auteur du carnet), rédacteur, expérimentateur, contradicteur, formaliseur, auditeur. Relectures d'origine interne : une relecture humaine ou par une autre famille de modèles est conseillée avant toute communication extérieure.
- **Coûts mesurés (tokens d'agents).** Bibliothécaire 234 k ; A ≈ 346 k ; B ≈ 277 k ; C ≈ 310 k ; seconde recherche 181 k ; bibliothécaire de l'ingrédient 306 k ; rédacteur 274 k (démonstration et réponse, compte cumulé de l'agent) ; expérimentateur 85 k ; contradicteur 314 k ; formaliseur 280 k ; auditeur 329 k. Total ≈ 2,94 millions, pour 11 appels et un plafond déclaré de 9. Calcul de l'expérimentateur : ≈ 15 300 s de temps mur, 6 plafonds atteints. La session de direction n'est pas mesurée.
- **Pièces non figées.** La version corrigée et la réponse du rédacteur sont rattachées au cycle par leurs empreintes, citées dans la décision.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0091/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0091/carte.md) · [Notes de la direction](../../../laboratoire/01_PROBLEM/cycle-0091/notes-direction.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0091-confrontation.md) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0091.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-critique.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0091-audit.md) · [Programmes](../../../laboratoire/07_EXPERIMENTS/CYC-0091) · [[2 - Constatations du laboratoire/2026-12-08-blocage-relever-les-pas-vers-les-couleurs|Blocage qui reste]]

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|Le degré d'une réfutation algébrique de la 3-coloration des graphes de Mycielski généralisés reste 3 sur 𝔽₂ ; sur ℚ, il croît au plus linéairement, et la croissance n'est pas démontrée]] (prolonge le cycle 87 en caractéristique impaire : pont vers Tseitin du graphe des cases, témoins G_{4,3} = G_{5,3} = 7 à maille impaire 9 et majorant sur ℚ ramené à 7 pour G_{4,3})
- résout : [[2 - Constatations du laboratoire/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles|Cadrage T1 · une seule structure pour toutes les tailles : structures pseudofinies et degré de réfutation]] (résout l'issue (a) du cadrage : la famille n'est pas uniforme au sens de Krajíček 2000, et T1 se ferme sur elle)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise sur une famille que les majorants croissent en min(k, r) tandis que les minorants restent constants, dans le blocage décrit par)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises.md`](../../../fiches/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises.md)
