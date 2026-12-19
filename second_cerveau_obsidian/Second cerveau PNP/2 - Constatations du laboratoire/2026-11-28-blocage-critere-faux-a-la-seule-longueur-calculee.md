---
aliases:
  - "Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md"
---

# Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?

Statut — Blocage ouvert. Lecture du registre au 28 novembre 2026 par le contre-auditeur, sans résultat nouveau. Complément du 4 décembre 2026 : le cycle 84 vide la minoration de C-133 ; la question qui reste porte sur la masse réellement rejetée.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, tables masquées, critère de CYC-0011, repère 49, double témoin, longueurs arbitrairement grandes, contre-exemple fini, passage du petit au grand  
Concepts — barriere, meta, uniforme, recherche
Repasse — 2026-11-29, Claude (direction) : question de blocage ajoutée en tête, troisième question déplacée en fin de fiche ; complément 2026-12-02, GPT (Fournit, Manque)  

## Questions et réponses

**Une propriété fausse à la seule taille qu’on sait calculer peut-elle être vraie pour une infinité de grandes tailles ?** Oui, si elle n’est exigée qu’à certaines grandes tailles. Mais rien n’indique encore si le défaut observé disparaît quand la taille grandit ou s’il se reproduit partout.

**Le critère de CYC-0011 est-il vrai au repère 49 ?** Non. À c = 1, β = 1/4, n = m = 49, [C-124](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-124) donne B₄₉ ≥ 1 − 170569/2⁴⁸ et R₄₉ ≥ 1 − 165816/2¹⁰³⁵, alors que le critère demande Bₙ + Rₙ ≤ 1/4.

**La masse garantie par C-133 peut-elle témoigner contre le critère ?** Non. Le cycle 84 démontre que θₙ tend vers zéro comme 2^(−Ω(n³)) ([C-488](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-488)), et la critique montre que la comparaison à 1/4 était mal posée : une minoration du rejet ne peut jamais réfuter C-090 ([C-489](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-489)).

## Questions complémentaires

**Le critère est-il réfuté pour autant ?** Non. [C-090](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090) demande seulement des longueurs arbitrairement grandes où il tient. Sa réfutation sur toute une queue de longueurs et sa preuve aux bonnes longueurs restent ouvertes.

## En mots simples

On veut qu’une propriété soit vraie pour des tailles aussi grandes qu’on le souhaite. À la seule taille où l’on sait calculer exactement, elle est fausse, et de très loin. Cela ne la condamne pas, car elle n’est exigée qu’à certaines grandes tailles. Mais on ne sait pas si le défaut observé disparaît quand la taille grandit, ou s’il se reproduit partout. Tant que cette question n’est pas tranchée, tout le travail fait à la petite taille renseigne sur les outils, pas sur la propriété.

## Ce qui manquait

Une longueur, puis une infinité, où la somme des deux maxima de distinction du quotient affine est au plus 1/4, pour chaque couple (c, β) fixé. C’est l’énoncé de [C-090](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090), conjecture en révision 2.

## Témoin

- [C-124](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-124), reproduite : les deux maxima sont presque égaux à 1 à n = m = 49.
- [C-132](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-132), reproduite : le ET des deux témoins distingue directement avec un avantage d’au moins 1 − (170569/2⁴⁸)(165816/2¹⁰³⁵). Sa justification précise que l’avantage est local et ne décide pas Gap-MCSP sur toute sa promesse.
- [C-126](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-126) et [C-088](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-088), réfutées : les variantes « à chaque longueur admissible » sont fausses. Témoins conservés dans la [mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).
- [C-133](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-133), reproduite : à toute longueur assez grande, les deux règles prolongées depuis 49 rejettent ensemble une masse au moins θₙ(1 − o(1)), strictement positive. Les pièces lues ne disent pas si cette masse dépasse 1/4.
- La [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|fiche 48]] fixe l’enjeu : un dépassement strict de 1/4 à toute longueur assez grande, pour un couple fixé, réfuterait le candidat et le critère.

Le repère 49 est le premier point du calendrier pour c = 1 et β = 1/4 : ⌊2^(49/4)/49⌋ − 50 = 99 − 50 = 49.

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Un argument qui transporte le double témoin de 49 à toutes les grandes longueurs. Il réfuterait C-090 et fermerait la chaîne d’un coup.
- À l’inverse, une loi de décroissance montrant que la masse rejetée tombe sous 1/4 à certaines longueurs.
- Une deuxième longueur calculable exactement, pour voir dans quel sens le défaut évolue.
- La grille des [[1 - Fiches de fond/03-preuves-naturelles|preuves naturelles]]. Le critère affirme que des tables faciles masquées ressemblent à des tables au hasard pour tout petit test : c’est un énoncé de pseudo-aléa. Cette grille dirait sous quelle hypothèse il est plausible aux grandes longueurs. Elle suggère aussi que le défaut à 49 tient peut-être au régime où le nombre de portes égale le nombre d’entrées. Pont proposé par la carte par le sens et lu le 28 novembre 2026 ; rien n’est démontré.

**Ce que donne ce pont, une fois instruit.** Lecture du contre-auditeur, à confirmer par un audit.

- Le transfert n’utilise de la loi qu’une chose : son support est dans la partie OUI ([[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|fiche 36]]). Toute autre loi portée par des tables faciles conviendrait. Ce degré de liberté n’est pas exploité.
- Avec la loi d’une famille pseudo-aléatoire, le lemme devient une hypothèse cryptographique ordinaire. Le résultat est alors conditionnel, et l’hypothèse entraîne déjà P ≠ NP : on ne gagne rien sans condition.
- Sans condition, le lemme est un énoncé de pseudo-aléa contre tous les circuits de taille nN. Les contrôles statistiques de la série ne visent que des familles de tests particulières ; les réussir ne trompe pas tous les circuits.
- Le défaut à 49 repose sur le budget intérieur m = n, d’après la [[1 - Fiches de fond/42-deux-avantages-au-meme-n|fiche 42]]. Estimation du contre-auditeur, non vérifiée : avec θ = |E_(m−d)|/|E_m| et d de l’ordre de n³/2 ([C-129](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-129)), la masse rejetée garantie par C-133 tend très vite vers zéro, donc elle ne menace pas le critère aux grandes longueurs.
- Familles : compacité et limite, probabilités · sphère de départ : complexité et algorithmes · sphère visée : information (pseudo-aléa) ou probabilités.

## Suite : le passage au cube (cycle 84, 4 décembre 2026)

[[2 - Constatations du laboratoire/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero|Fiche du cycle]], niveau 3.
- **Estimation du contre-auditeur confirmée.** θₙ ≤ (Lₙ/2ⁿ)^binom(n,2) ; pour (1, 1/4), θ₁₀₃ ≤ 2^(−412 571). Le mécanisme (isopérimétrie des arêtes du cube) est celui de Chow 2011 ; une seconde preuve passe par Plünnecke–Ruzsa.
- **La condition de réexamen était mal posée.** Pour les deux règles prolongées, les seuils pertinents sont 7/8 pour la masse commune et 7/4 pour r_Q + r_K, et non 1/4. Une minoration de rejet ne peut pas réfuter C-090 : il faudrait majorer r_Q + r_K sur une queue de longueurs. La voie « C-133 comme témoin » est close (C-489).
- **Ce qui reste.** La masse réellement rejetée par les deux règles. La vraie constante de domination κ n'a aucun majorant ; à n = 4, j = 6, κ ≈ 0,815 quand θ = 0. L'isopérimétrie ne s'y applique pas, car κ ne compare pas deux classes de coût.

## Suite : la loi du profil sous la boule (cycle 85, 4 décembre 2026)

[[2 - Constatations du laboratoire/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes|Fiche du cycle]], résultat partiel au niveau 3 ([C-490](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-490)).
- **Le critère de témoignage se précise.** Les deux règles ne témoignent de Bₙ + Rₙ > 1/4 que si les distances à l'uniforme des profils de degrés deux et trois dépassent ensemble 1/4 (donc Δₙ > 1/8). Ces distances sont majorées par la part des fonctions qui sortent de Eₘ quand on leur ajoute une forme aléatoire : Δₙ ≤ 1 − η₂₃(Eₘ), et Bₙ ≤ 1 − η(Eₘ).
- **Voie écartée, sans preuve.** Une part fixe de variables inessentielles aurait fait témoigner les règles ; les valeurs exactes (0,033 à n = 5, j = 6) et trois heuristiques indépendantes disent que cette part tend vers zéro (`[Inférence]`).
- **Pourquoi on bute.** Cardinal, isopérimétrie et symétries de Eₘ, même joints à une inclusion de type C-129, ne décident pas (propositions 7′ et 7″). Il manque un énoncé propre aux circuits : la stabilité de Eₘ par addition d'une forme de degrés deux et trois (M1), ou ρₙ = o(1/n) (M2).

## Conditions de réexamen

- ~~La comparaison de θₙ(1 − o(1)) au seuil 1/4 est décidée pour un couple fixé.~~ Décidée le 4 décembre 2026 (cycle 84), et mal posée : voir la suite ci-dessus.
- Un majorant de la masse réellement rejetée r_Q + r_K sous ν sur une queue de longueurs, ou un minorant de κ indépendant de n. Depuis le cycle 85 : il faut au moins Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4 sur la queue ; un énoncé sur η₂₃(Eₘ) (M1) ou sur ρₙ (M2) déciderait dans un sens ou dans l'autre.
- Une longueur admissible où le critère tient est exhibée.

## Pièces

- Registre : [C-088](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-088), [C-090](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-090), [C-124](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-124), [C-126](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-126), [C-132](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-132), [C-133](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-133).
- Bilan : [CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md).
- Fiches : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|tables faciles masquées]], [[2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification|plafond sous le seuil de magnification]].

## Autres questions

**Que valent alors les mesures faites à 49 sur les maillons inférieurs ?** Elles calibrent les méthodes. Lecture du contre-auditeur : elles ne sont pas une étape de la chaîne à cette longueur, puisque le critère du haut y échoue.

## Liaisons

- précise : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?]] (isole le dépassement du critère à la longueur 49, laissé ouvert aux grandes longueurs par)
- précise : [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Combien de fonctions faciles ont le même profil quadratique et cubique ?]] (précise l’enjeu d’un dépassement de 1/4 à toute grande longueur posé dans)
- compare : [[2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification|Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?]] (relie le sort du lemme distributionnel au plafond décrit dans)
- compare : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (relie le critère de pseudo-aléa des tables masquées à la grille de densité et de reconnaissance de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md`](../../../fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md)
