---
aliases:
  - "Cas nº 16 · Une influence totale bornée des symétries suffirait à la dureté, mais pas sous 97/32"
origine: "laboratoire"
releve: "2026-12-02"
source: "fiches/2026-12-02-influence-bornee-suffit-pour-le-cas-16.md"
---

# Cas nº 16 · Une influence totale bornée des symétries suffirait à la dureté, mais pas sous 97/32

Statut — Résultat du cycle 82, clos au niveau 3 le 2 décembre 2026 après critique par GPT (autre famille de modèles) et audit indépendant. Registre : C-482 (implication), C-483 (famille F_{k,1}), C-484 (constante 97/32 réfutée), C-485 (conjecture C2), C-486 (énoncés locaux).  
Relevé — 2026-12-02  
Mots-clés — problème à promesse, polymorphisme, symétrie, influence totale, KKL, Kahn–Kalai–Linial, junte de Friedgut, Banakh–Michno, Rich 2-to-1, préservation de l'influence, pliage, contre-exemple, borne uniforme  
Concepts — borne, transfert, decision, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 15)

## Questions et réponses

**Comment garantir qu’au moins une entrée change souvent la sortie, même quand les entrées deviennent très nombreuses ?** Les règles du problème rendent les deux valeurs de sortie également fréquentes lorsque les entrées sont tirées uniformément. Une borne sur la somme des influences, commune à toutes les tailles, garantit alors que chaque symétrie possède une entrée dont l’influence atteint au moins un même seuil positif. L’existence d’une telle borne reste ouverte.

**La constante 97/32 proposée tient-elle ?** Non. Une symétrie à 9 entrées atteint 393/128, un peu plus. Il faut donc une constante au moins égale à 393/128, si elle existe.

**Le cas est-il classé ?** Non. Personne ne sait encore si une telle constante existe.

## En mots simples

Une symétrie du cas nº 16 est une fonction qui transforme plusieurs bits en un seul tout en respectant les règles du problème. L'influence d'une entrée mesure combien de fois changer cette seule entrée change la sortie. L'influence totale additionne ces mesures. Un théorème classique, KKL, dit qu'une fonction équilibrée d'influence totale faible a forcément une entrée très influente. Les règles du cas nº 16 rendent ses symétries équilibrées. Si l'influence totale restait petite à toutes les tailles, on aurait toujours une entrée influente, et les résultats de Banakh et Michno donneraient la difficulté du problème, sous une conjecture admise par le domaine. Les mesures sur les petites tailles suggéraient une limite de 97/32. Le contradicteur GPT a trouvé une famille de symétries un peu plus influente à 9 entrées : la limite, si elle existe, est plus haute.

## Ce qui a débloqué

- **Familles** — spectral, réduction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Passer de la difficulté du problème à une question sur les fonctions qui respectent ses contraintes. On mesure, sous la loi uniforme, la fréquence à laquelle changer une seule entrée change la sortie.
- **Sphère d’accueil** — analyse (influences des entrées d’une fonction booléenne)
- **Outil** — L’inégalité de Kahn, Kalai et Linial donne une entrée influente. Le résultat de Banakh et Michno permet d’en tirer la NP-dureté sous la conjecture Rich 2-to-1 — ancrage : « Si l'influence totale restait petite à toutes les tailles, on aurait toujours une entrée influente, et les résultats de Banakh et Michno donneraient la difficulté du problème, sous une conjecture admise par le domaine. »
- **Hypothèse qui rend l’outil applicable** — Le pliage assure l’équilibre des symétries. Pour obtenir un seuil d’influence commun à toutes les tailles, on suppose en plus une borne uniforme sur l’influence totale — ancrage : « Un théorème classique, KKL, dit qu'une fonction équilibrée d'influence totale faible a forcément une entrée très influente. Les règles du cas nº 16 rendent ses symétries équilibrées. »
- **Forme d’obstacle levé** — Il fallait passer d’une borne sur la somme des influences à une garantie sur l’influence d’une seule entrée — ancrage : « Un théorème classique, KKL, dit qu'une fonction équilibrée d'influence totale faible a forcément une entrée très influente. »
- **Ce que l’outil ne donne pas** — L’existence d’une borne uniforme reste ouverte. Le contre-exemple à neuf entrées impose que toute borne valable soit au moins égale à 393/128.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce qui est établi

- **Implication (C-482).** Borne uniforme K de l'influence totale ⇒ coordonnée d'influence au moins 9K⁻²9⁻ᴷ (KKL, O'Donnell p. 267 ; ou théorème 9.28) ⇒ préservation par mineurs à fibres doubles (Banakh et Michno, corollaire 3.8) ⇒ sélection (preuve de leur proposition 4.5) ⇒ NP-dureté sous Rich 2-to-1 (leur théorème 3.4). La méthode se transporte à tout gabarit dont les polymorphismes sont équilibrés ; le pliage fournit cet équilibre.
- **Famille F_{k,1} (C-483).** Trois bits de poids u et un bloc de k bits de poids v ; la sortie vaut [v > 1], 0, 1 ou [k − v ≤ 1] selon que u vaut 0, 1, 2 ou 3. Influence totale 3 + (k² − 4k − 3)/2^{k+1}, maximale (393/128) pour k = 6 et 7. Vérifiée par trois programmes indépendants et redémontrée par l'audit.
- **Réfutation (C-484).** La constante 97/32, extrapolée des arités 5 à 7, est fausse.
- **Énoncés locaux (C-486).** La loi q* = (1, 1, 3, 0, 2, 2)/9 sur A donne cinq lignes de biais 4/9 ; la majorité n'est pas une symétrie aux arités impaires ≥ 9 ; les majorités signées symétries sont 18, d'arité au plus 13 ; l'outil d'invariance de Mossel ne s'applique pas.

## Ce qui reste ouvert

- **C2 (C-485)** : existe-t-il une borne finie ? La candidate naturelle d'influence divergente (rayon central de F_{k,t}) viole une contrainte dès 8 entrées. [Inférence] Une famille non bornée, si elle existe, doit sortir des fonctions des poids de deux blocs, où le maximum mesuré vaut 393/128 aux arités 9 et 10.
- Même sans C2, la sélection resterait possible si l'on prouvait séparément (H1), une influence totale o(arité) et un nombre borné de coordonnées influentes.
- La variante sous la loi de Shapley a une lacune pour les symétries non croissantes.

## Ce que le carnet savait déjà

L'audit a interrogé le carnet par les mots (« influence totale bornée symétries », « KKL », « Friedgut », « Banakh ») et par le sens (« Une influence totale bornée force-t-elle une coordonnée influente ? », « Une famille de polymorphismes peut-elle avoir une influence totale non bornée ? »). Ces requêtes ont rendu le blocage du point d'appui, l'état de l'art des problèmes à promesse booléens et les familles OpenAI 127 et 357 (identité spectrale de l'influence ; I(sgn p) ≤ 8d√n pour un seuil polynomial de degré d). Le carnet ne contenait ni KKL, ni Friedgut, ni la famille F_{k,1}.

Contre-recherche du 2 décembre 2026, car `memoire.py sens` compare des mots et non le sens : les deux questions ont été rejouées avec `mots_sens.py` (mots et plongements bge-m3, 10 résultats). En plus de 127 et 357, elles rendent trois familles OpenAI liées au sujet, lues par leurs questions et réponses. La famille 192 établit qu'aucune borne en C√deg f ne limite la somme des coefficients de Fourier de degré un, une mesure voisine de l'influence totale. La famille 186 borne la largeur du seuil des propriétés croissantes et symétriques d'hypergraphes. [Inférence] C'est la famille d'outils de KKL, appliquée aux fonctions symétriques, à relire si l'on cherche une suite de symétries d'influence non bornée. La famille 132 traite de la sensibilité par blocs. Aucune ne change les énoncés du cycle. Les familles 049 et 359, lues aussi, sont sans rapport. Les familles 149, 168, 238 et 380 n'ont été vues que par leur titre.

## Corrections

- **2 décembre 2026, direction, sur réserve de GPT pendant la repasse complète (lot 15).** Dans « Ce qui reste ouvert », l'inférence « une famille non bornée, si elle existe, doit sortir des fonctions des poids de deux blocs » va trop loin. Le maximum de 393/128 n'est mesuré qu'aux arités 9 et 10. Il n'exclut pas qu'une famille à deux blocs dépasse cette valeur à une arité plus grande, ni qu'elle croisse sans borne. Lire : aux arités 9 et 10, aucune fonction à deux blocs ne dépasse 393/128 (mesure exhaustive, un programme) ; leur comportement aux arités supérieures est inconnu. La conjecture C2 et la borne inférieure K ≥ 393/128 sont inchangées.

## Suite

- **3 décembre 2026, recherche de sources sur C2** ([dossier du bibliothécaire](../../../laboratoire/02_LITERATURE/C2-influence-sources.md), non audité). Aucune source ne borne l'influence totale de toutes les fonctions qui préservent une relation. Le théorème le plus proche de (H1) est celui de Bhangale, Khot, Liu et Minzer (arXiv 2411.15136, résumé lu) : une loi de support plein sur A n'a aucun plongement abélien. La première implication manquante est une minoration uniforme de la mesure du zéro des symétries sous une loi de support plein, puis un lemme de comptage à corrélation parfaite. Le dossier propose aussi un test de contre-exemple calculable : une symétrie invariante par un groupe transitif de coordonnées aurait une influence au moins logarithmique en l'arité.
- **Constat vérifié par la direction le 3 décembre 2026 (calcul exact).** La seule loi sur A dont chaque ligne vaut 1 avec probabilité ½ est portée par {01101, 10010}, où la contrainte ne dit rien. La contrainte du cas nº 16 agit donc sous des lois μ_p avec p ≠ ½. [Inférence du bibliothécaire, à auditer] Une variante de C2 sous μ_{4/9} suffirait aussi au théorème 9 et serait peut-être plus naturelle que la loi uniforme. Relevé du même jour ([lemme 3.6 sous loi biaisée](../../../laboratoire/02_LITERATURE/C2-lemme-3-6-sous-loi-biaisee.md), non audité) : la variante suffit à deux conditions. Il faut une variance minorée sous μ_{4/9} (μ_{4/9}(f) ≤ 1 − η pour toute symétrie, non établie) et le même p pour toutes les symétries et leurs mineurs. La loi μ_p est raisonnable pour tout p (Banakh et Michno, proposition 3.7), et la preuve du lemme 3.6 n'emploie pas p = 1/2.
- **3 décembre 2026, test cyclique** ([[2 - Constatations du laboratoire/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23|fiche]]). Aucune symétrie pliée, idempotente et cyclique aux arités impaires de 9 à 23, avec des certificats vérifiés. Aux arités 3, 5 et 7, seule la majorité convient. Le contre-exemple cyclique à la méthode n'apparaît donc pas sur cette plage ; C2 reste ouverte.

## Sources

- D. Banakh, K. Michno (2026), « Boolean PCSPs through the lens of Fourier Analysis », [arXiv 2604.22742](https://arxiv.org/abs/2604.22742) (v2).
- R. O'Donnell (2014), *Analysis of Boolean Functions*, [arXiv 2105.10386](https://arxiv.org/abs/2105.10386), §9.6 et théorème 9.28.
- J. Kahn, G. Kalai, N. Linial (1988), « The influence of variables on Boolean functions », FOCS 1988.
- E. Friedgut (1998), « Boolean functions with low average sensitivity depend on few coordinates », *Combinatorica* 18.
- J. Brakensiek, V. Guruswami, M. Wrochna, S. Živný (2020), « The Power of the Combined Basic Linear Programming and Affine Relaxation for Promise Constraint Satisfaction Problems », [arXiv 1907.04383](https://arxiv.org/abs/1907.04383), théorème 4.
- P. Austrin, J. Håstad, B. Martinsson (2025), « On the Usefulness of Promises », [arXiv 2511.21450](https://arxiv.org/abs/2511.21450).

[Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0082.md) · [Énoncés finaux](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-critique.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0082-audit.md)

## Autres questions

**Que faut-il pour que le cas nº 16 soit NP-difficile par cette méthode ?** Une seule chose : que l'influence totale de ses symétries reste sous une constante, la même à toutes les tailles. Le reste de la chaîne est démontré et vérifié sur les sources.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-point-d-appui-qui-grandit|Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?]] (précise le blocage du point d’appui : pour la méthode par l’influence uniforme, il se ramène à la seule conjecture C2 (borne finie de l’influence totale, au moins 393/128), décrit dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art|Où sont les petits problèmes à promesse booléens encore ouverts ?]] (applique au cas nº 16 la préservation de l’influence de Banakh et Michno recensée dans)
- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-357|Famille 357 · Des coordonnées autour de chaque point régulier]] (utilise l’identité spectrale de l’influence totale (somme des |S| f̂(S)²), rappelée dans)
- compare : [[3 - Veille OpenAI Math/openai-math-127|Famille 127 · Combien de bits peuvent faire basculer un seuil polynomial ?]] (compare la conjecture C2 à la borne d’influence des seuils polynomiaux de degré d (au plus 8d√n) établie dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-02-influence-bornee-suffit-pour-le-cas-16.md`](../../../fiches/2026-12-02-influence-bornee-suffit-pour-le-cas-16.md)
