---
aliases:
  - "Le test de la conjecture H aux tailles accessibles est indécis : aucun proxy de la loi uniforme des fonctions n'est assez fidèle"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles.md"
---

# Le test de la conjecture H aux tailles accessibles est indécis : aucun proxy de la loi uniforme des fonctions n'est assez fidèle

Statut — Expérience figée, reproduite par deux intervenants indépendants. Elle ne décide pas H ([C-493](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-493), révision 2), dont le régime est vide pour n ≤ 10. Elle ne touche ni C-090, ni P contre NP.  
Suite — Piste suspendue le 2026-12-07 (cause : coût), sur décision de l'utilisateur après un avis extérieur. Reprise si l'on sait borner le biais des proxys pour p_0,1, ou raisonner directement sur les fonctions distinctes de complexité exacte.  
Relevé — 2026-12-07  
Mots-clés — Mission Floki, cycle 86, conjecture H, sphère de Hamming de rayon 3, test de densité, loi uniforme des fonctions distinctes, complexité de circuit exacte, énumération exacte, proxy, calibration, contamination, minimalité, synthèse exacte par satisfiabilité, Metropolis, multiplicité des circuits minimaux, règle de décision figée  
Concepts — borne, meta, verification

## Questions et réponses

**Les petites fonctions sont-elles déséquilibrées sur la couronne des points de poids 3, de n = 7 à 10 ?** On ne sait pas. Pour tirer une fonction « au hasard parmi celles de complexité k », il faut une approximation, et aucune des quatre essayées n'est assez fidèle. Toutes exagèrent le déséquilibre. Leurs nombres (67 à 85 % de fonctions déséquilibrées) ne comptent donc pas.

**Que montrent les comptes exacts ?** À n = 6, jusqu'à k = 7, le déséquilibre diminue quand le programme grandit. La part au-delà de trois écarts-types du bruit passe de 14 % à 4 %. Près de la saturation, c'est attendu, et cela ne décide rien.

**Pourquoi les approximations échouent-elles ?** Parce qu'un circuit « réduit » n'est presque jamais minimal : seuls 29 à 37 % le sont. Les fonctions plus simples qui s'y glissent sont plus déséquilibrées. La repondération par le nombre de circuits minimaux, elle, suffit quand on part de circuits vraiment minimaux : l'écart tombe alors à 0,02.

## En mots simples

Le corbeau devait dire si les petits navires penchent d'un côté sur la petite couronne. Pour tirer un navire au hasard, on construit des navires puis on les rabote. Mais un navire raboté n'est pas forcément le plus petit possible, et les navires trop simples penchent davantage. Le corbeau est revenu avec une carte fausse dans le même sens, de deux façons différentes.

Les deux équipages ont recompté à la main les petits ports (n = 6), et ils trouvent exactement les mêmes nombres, jusqu'à 1,9 milliard de fonctions. Là, les navires penchent de moins en moins quand ils grandissent.

Pour aller plus loin, il faut un outil qui certifie qu'un navire est le plus petit possible : un solveur de satisfiabilité.

## Ce qui manquait

- **Familles** — combinatoire, probabilités
- **Sphère de départ** — complexité et algorithmes (loi uniforme des fonctions de complexité de circuit exactement k)
- **Sphère d'accueil** — synthèse logique (synthèse exacte de circuits minimaux par satisfiabilité, Kojevnikov 2009, Haaswijk 2020) ; échantillonnage pondéré
- **Outil** — Une certification de minimalité pour n = 7 à 10, puis la repondération par r. L'oracle de l'expérimentateur 1 montre que cette repondération suffit. — ancrage : [compte rendu de la direction](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H.md), « Ce que la direction retient », point 3
- **Hypothèse qui rend l'outil applicable** — Que la synthèse exacte tienne à la taille voulue (k jusqu'à 2ⁿ/n à n = 7 ou 8) ; `[Inférence]` c'est douteux au-delà de quelques dizaines de portes.
- **Forme d'obstacle levé** — Aucune. La cause de l'échec est identifiée (contamination par des fonctions plus simples), et elle n'est pas dans la repondération.
- **Ce que l'outil ne donne pas** — Le régime de H (n³ ≪ m ≪ 2ⁿ/n), vide pour n ≤ 16 environ.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (pour une expérience).

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Verdict | Indécis selon les règles figées : aucun proxy retenu, κ(n) non défini, ŝ(n) non observable | deux expérimentateurs, concordants |
| Loi exacte, n = 6 | \|E⁼ₖ\| = 2 280 ; 33 910 ; 500 076 ; 7 543 890 ; 115 960 560 ; 1 876 904 128 (k = 2 à 7). p_0,1 = 0,772 → 0,657 et p_z = 0,140 → 0,042 (uniforme : 0,503 et 0,003) | k ≤ 6 : deux implantations identiques ; k = 7 : une seule |
| Loi exacte, n = 5 | \|E⁼₈\| = 383 877 392, p_0,1 = 0,764 (uniforme 0,754) | une implantation |
| Calibration | P0 0,142 ; P1 0,162 ; P2 0,1006 ; Q 0,104 (seuil 0,10), tous biaisés vers le déséquilibre, d'autant plus que k croît | mesuré |
| Diagnostic | Part des réduits vraiment minimaux : 29 % à (6, 5), 37 % à (6, 7) ; oracle minimal et repondéré par r : écart 0,02 | mesuré |
| Point de rupture 1 de C | ρ − ν sur p_0,25 sans croissance suivie ; remontée à n = 5 sur les derniers niveaux | à surveiller |

## Ce que le carnet savait déjà

- Requêtes par le sens avant le test : tirer une fonction uniforme parmi les fonctions de complexité bornée ; équilibre des grands circuits aléatoires ; repondérer par l'inverse du nombre de descriptions. Rendu :
  - la [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|fiche 54]] et la [[1 - Fiches de fond/52-collisions-du-profil-cubique|fiche 52]] ;
  - la veille [[4 - Dépôts extérieurs/veille-liu-pass-2020|Liu–Pass 2020]], où un comptage relie la loi des sorties à l'uniforme ;
  - des familles OpenAI hors sujet.
  
  Aucune méthode d'échantillonnage de la loi uniforme des fonctions de complexité exacte.
- Le test préalable exact du cycle 86 (n = 4 et 5, § 4 de l'[expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-experience.md)) est retrouvé à toutes les décimales par les deux expérimentateurs.
- La [[2 - Constatations du laboratoire/2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere|fiche du cycle 86]] posait H et ce test.

## Pièces

[Protocole figé](../../../laboratoire/07_EXPERIMENTS/CYC-0086/test-H/protocole.md) · [Confrontation de la direction](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H.md) · [Expérimentateur 1](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H-experimentateur-1.md) · [Expérimentateur 2](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-test-H-experimentateur-2.md)

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere|Le recâblage des portes ne suffit pas, mais un test de densité retourne la question du cycle 85 (cycle 86)]] (éprouve aux tailles n ≤ 10, sans la décider, la conjecture de déséquilibre local posée dans)
- prolonge : [[2 - Constatations du laboratoire/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes|Le profil des degrés deux et trois sous l'uniforme de la boule : ce qui le borne, et pourquoi on ne sait pas le décider (cycle 85)]] (prolonge jusqu'à n = 6, k = 7 les valeurs exactes de la loi du profil sous la boule calculées dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles.md`](../../../fiches/2026-12-07-test-de-la-conjecture-h-aux-tailles-accessibles.md)
