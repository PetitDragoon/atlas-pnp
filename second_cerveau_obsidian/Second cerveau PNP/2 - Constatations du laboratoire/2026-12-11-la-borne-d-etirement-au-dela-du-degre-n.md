---
aliases:
  - "La borne d'étirement de VP ≠ VNP s'étend aux circuits justes sur le cube de degré formel n^(1+ε) (cycle 94)"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n.md"
---

# La borne d'étirement de VP ≠ VNP s'étend aux circuits justes sur le cube de degré formel n^(1+ε) (cycle 94)

Statut — Résultat local, niveau 3. Le cycle 94 a réuni trois explorations concordantes ; l'idée de C, partie sans carnet ni littérature, a été retenue. La démonstration v2 répond aux 12 objections du contradicteur, dont aucune n'était bloquante. La partie algébrique est vérifiée en Lean, l'expérience exacte a été rejouée, et l'audit est conforme avec des réserves non bloquantes. Le résultat est inscrit au registre : C-548 et C-549 (candidats), C-550 (ouvert). Il reste conditionnel à la preuve d'OpenAI et local à un modèle de degré borné. Il ne dit rien sur P contre NP.
Relevé — 2026-12-11  
Mots-clés — Mission Floki, cycle 94, route « Importer une séparation algébrique », C-496, VP ≠ VNP, OpenAI, théorème d'étirement, rejeu, algorithme par lots, longueur chargée, circuit fonctionnel, cube booléen, degré formel, sommes de support, case multilinéaire, poids scalaires, pliage tronqué, spécialisations, poids triangulaires, dérivées de Hasse, F₂, profondeur en ∧  
Concepts — borne, transfert, modele, verification

## Questions et réponses

**La preuve d'OpenAI vaut-elle pour un circuit juste sur 0 et 1 dont le degré dépasse n ?** Oui, jusqu'au degré n^(1+ε) pour tout ε < 2τ/3. On suppose qu'un raccourcissement strict existe en caractéristique p, et que la preuve des §§ 6–9 est juste. Il suffit de lire, pour chaque case, la somme des coefficients de son support sur tous les degrés, au lieu de la seule composante de degré n. Une requête du rejeu coûte alors D au lieu de n, et la petite réserve du budget absorbe ce surcoût.

**Qu'est-ce que cela change, si ε est minuscule ?** Le gain chiffré est négligeable : ε ≤ 6,7·10^(−8). Mais D = 2n, D = c·n et D = n·polylog n passent. Le seuil n du cycle 88 n'était donc pas une propriété de la preuve : il venait seulement de la lecture au motif. Une réparation directe, le pliage, ne dépasse pas n + c·n^σ/log n.

**Où cela s'arrête-t-il ?** À la longueur chargée des l. 1074–1078, seule contrainte serrée du texte. Au-delà de n^(1+τ), la preuve telle qu'écrite ne s'applique plus. Pour un degré non borné, il faudrait un traitement par lots dont le coût ne dépend pas du degré, ou une réduction de degré bon marché sur le cube. Aucun des deux n'est connu.

## En mots simples

Le cycle 88 avait montré que le navire d'OpenAI n'accoste sur l'île des bits qu'avec de petites embarcations, celles de degré au plus n. Ce cycle a mesuré ce qu'il peut vraiment porter.

Le navire paie chaque passage au tirant d'eau, c'est-à-dire au degré. Il garde aussi une petite réserve de carburant, d'un facteur n^τ. Pour accueillir une embarcation plus grosse, il suffit de changer la façon de la reconnaître : au lieu de mesurer la seule coque, on pèse toute la cargaison de chaque cale. Le passage coûte un peu plus cher, et la réserve le paie. Le navire peut ainsi porter des embarcations deux fois plus grosses, ou même n^ε fois plus grosses.

La réserve est minuscule, et c'est elle qui fixe la limite. Pour aller beaucoup plus loin, il faudrait un nouveau moteur. Aucun chantier connu n'en construit.

## Ce qui a débloqué

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes (complexité algébrique : branche d'étirement de VP ≠ VNP (OpenAI, §§ 3–9, révision 3344da59))
- **Transformation** — Le circuit n'est lu que par les cases du motif (cycle 88). On remplace la case de degré n par la somme des coefficients de support S_x sur tous les degrés de n à D. Par le lemme B, un circuit juste sur le cube donne alors exactement c_x. On conclut avec des poids scalaires, puisque les constantes sont dans F_p (l. 339–341) ; les §§ 4–5 et le lemme de bord deviennent inutiles.
- **Sphère d'accueil** — circuits sur F_p justes sur le cube et de degré formel ≤ D. Sur F₂, ce modèle contient les circuits {∧ à deux entrées, ⊕} de profondeur en ∧ ≤ (1 + ε)·log₂ n.
- **Outil** :
  - Le rejeu modifié. L'algorithme par lots (l. 854–866) devine le degré k ≤ D et une analyse à k feuilles, puis valide que le support des feuilles est S_x. Il coûte Õ(D) par case au lieu de Õ(n). Les autres postes du budget sont vérifiés un par un.
  - Le pliage tronqué par spécialisations, pour l'état initial :
    - Φ_i(P) = Z_(i,0)(P|(1,0) − P|(0,0)) + Z_(i,1)(P|(0,1) − P|(0,0)) ;
    - on somme sur les ensembles J d'au plus k blocs, avec des poids triangulaires résolubles sur tout anneau.
- **Hypothèse qui rend l'outil applicable**
  - Raccourcissement strict en caractéristique p.
  - H1p : la preuve des §§ 6–9 est juste pour le format du texte.
  - L : la liste des lignes où entre le coût d'une requête est fermée.
  - (E) : mises à l'échelle quasi linéaires en t, pour la reconstruction, le grand livre et l'étiquetage (réserve A1 de l'audit).
  - Constantes du circuit dans F_p.
- **Forme d'obstacle levé** — le seuil « degré ≤ n » de la lecture au motif (C-495, C-498), levé jusqu'à n^(1+ε).
- **Ce que l'outil ne donne pas**
  - Un degré n^(1+c) avec une constante c appréciable.
  - Les circuits de bord, les constantes hors de F_p, la caractéristique 0 avec des constantes non entières.
  - Une borne booléenne générale.
  - Un appui indépendant de la preuve d'OpenAI : avec des poids scalaires, le lemme de rejeu modifié équivaut au théorème final, et le résultat mesure la marge de la preuve.
- **Rapport aux barrières**
  - Le résultat reste dans un modèle défini par un degré. Il ne franchit pas l'algébrisation et ne le prétend pas `[Inférence]`.
  - La barrière de Hakoniemi 2024 vise la méthode fonctionnelle en complexité des preuves. Elle ne touche pas ce résultat (contradicteur, `[Inférence]`, page /abs/ seulement).

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Théorème 0 (C-549) | État initial : degré ≤ n + c·n^σ/log₂(3n), tout c < 1, en toute caractéristique, par pliage tronqué de coût s·(3n)^k·poly(n). Forme renforcée : degré total libre si chaque monôme du motif a au plus k blocs en excès. | démontré sous C′ ; partie algébrique en Lean sur tout anneau commutatif |
| Théorème final (C-548) | Pour ε < 2τ/3 (ρ pris après ε) et σ′ < σ, aucun circuit à constantes dans F_p, de degré formel ≤ n^(1+ε) et de taille ≤ 2^(n^σ′), n'est juste sur le cube. Le logarithme est en base 2 (l. 213). | démontré sous H1p, L et (E) ; audit conforme avec réserves |
| Limite (C-550) | Seule la longueur chargée (l. 1074–1078) limite : 2^(−T)·Õ(rD) = o(r·n^(1−ξ)). Au-delà de n^(1+τ), la preuve ne s'applique plus. | ouvert au-delà |
| Contraintes éprouvées | 62 passages recensés par B, 14 contraintes éprouvées, aucune autre ne mord sous D = 2n (relecture des l. 725–1295 par le contradicteur et l'auditeur) | lecture ligne à ligne |
| Portée sur F₂ | Le résultat porte sur f_n aux 4ⁿ points du cube, pas sur x ↦ c_x mod 2. Il couvre en partie AC⁰[⊕] pour D ≥ 2n. Rien sur P/poly. | v2, objection 8 |

Coût mesuré :
- Agents Opus : environ 2,06 millions de tokens, dont C 0,18, bibliothécaire 0,28, A 0,24, B 0,27, rédacteur avec la v2 0,35, contradicteur 0,20, formaliseur 0,27 et auditeur 0,27. Le budget prévu était de 1,2 à 1,6 million.
- Durées : 8,8 s pour la compilation Lean, 0,54 s pour l'expérience et 0,47 s pour le recalcul de l'auditeur.

## Questions de bilan (fiche transversale de la route Blocs)

**Si la mesure est petite, qu'obtient-on ?** Le contenu effectif tient en trois points :
- D = n·n^(o(1)) passe, donc D = 2n, D = c·n et D = n·polylog n ;
- la frontière du cycle 88 vient de la lecture au motif, et non du budget ;
- on dépasse la fenêtre additive du pliage.

Le gain chiffré n'a pas d'usage en soi.

**Contre quel théorème démontré cela bute-t-il ?** Contre aucun : la critique et l'audit n'ont trouvé aucune contradiction. Les butées sont ailleurs :
- la méthode elle-même : 2^T ≤ n^(10^(−7)) à la l. 836, et un coût par requête égal au degré ;
- l'absence de réduction de degré bon marché sur le cube. Sans borne de degré, l'énoncé sur F₂ deviendrait une borne booléenne pour une fonction de type ⊕P, et la multilinéarisation est difficile (Hrubeš 2016).

## Ce que le carnet savait déjà

Requêtes de la direction, du bibliothécaire et des explorateurs (`mots_sens.py -k 10`, `memoire.py mots`) :
- « étendre une borne algébrique aux circuits fonctionnels de petit degré formel » ;
- « Frobenius, chemins de comptage, coût par requête égal au degré » ;
- « sommes de support degré formel rejeu » ;
- « le coût d'une requête du rejeu égale le degré du circuit » ;
- pour la seconde recherche, avec les mots de C : « case multilinéaire », « pliage tronqué ».

Elles ont rendu :
- [[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|la fiche du cycle 88]] ;
- la démonstration v2 du cycle 88 (« Ce qui reste de la réparation par les valeurs » : D ≲ n^(1+2τ/3) en inférence d'échelle ; pliage complet à 3ⁿ·s) ;
- [[2 - Constatations du laboratoire/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n|le cadrage C-496]] ;
- [[2 - Constatations du laboratoire/2026-12-08-blocage-grouper-les-requetes-du-rejeu|le blocage « grouper les requêtes »]] ;
- [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|le blocage de la partie multilinéaire]] ;
- la table du cycle 81 sur les lignes où intervient n.

Ce que le carnet ignorait :
- le lemme de rejeu réénoncé et sa comptabilité poste par poste ;
- le pliage tronqué à poids triangulaires ;
- la preuve de l'état initial ;
- la vérification que rien d'autre ne mord sous D = 2n.

## Ce qui reste et ce qui réorientera la suite

- Série « passage au booléen par la branche de rejeu » : close sur un résultat local.
- Route en veille. Elle se rouvre si l'un de ces deux ingrédients apparaît :
  - un traitement par lots dont le coût par requête ne dépend pas du degré formel ;
  - une réduction de degré bon marché sur le cube, de n^(1+ε′) à n^(1+ε).
- Q4 (C-497) reste ouverte. Les circuits de bord et les constantes hors de F_p demanderaient l'évaluateur de Frobenius adapté au nouveau format.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0094/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0094/carte.md) · [Sources](../../../laboratoire/02_LITERATURE/CYC-0094-sources.md) · [Seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0094-recherche-c.md) · Explorations [A](../../../laboratoire/03_EXPLORATION/CYC-0094-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0094-B.md) (C dans la base du laboratoire) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0094-confrontation.md) · [Démonstration v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0094-v2.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0094-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0094-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0094-audit.md) · [Formalisation](../../../laboratoire/06_LEAN/CYC-0094/formalisation.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/CYC-0094/experience.md)

Références : OpenAI 2026 (révision 3344da59), Hrubeš 2016, Hakoniemi 2024, Williams 2016b, Strassen 1973, Bürgisser 2024.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|La branche de rejeu de VP ≠ VNP ne lit le circuit qu'une fois, en structure, et ne s'applique pas aux circuits justes seulement sur le cube (cycle 88)]] (prolonge le seuil du cycle 88 : la lecture par sommes de support porte la borne jusqu'au degré formel n^(1+ε))
- résout : [[2 - Constatations du laboratoire/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n|Cadrage C-496 · La borne de VP ≠ VNP tient-elle pour les circuits justes sur le cube dont le degré formel dépasse un peu n ?]] (résout la question du cadrage C-496 pour D = 2n et D = n^(1+ε), ε < 2τ/3)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-08-blocage-grouper-les-requetes-du-rejeu|Blocage · Peut-on grouper les requêtes booléennes du rejeu de VP ≠ VNP pour presque rien ?]] (s'appuie sur le constat que le rejeu paie le degré par requête, qui fixe la limite)
- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (précise la bande intermédiaire : corrections de degré formel ≤ n^(1+ε) couvertes, au-delà ouvert)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n.md`](../../../fiches/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n.md)
