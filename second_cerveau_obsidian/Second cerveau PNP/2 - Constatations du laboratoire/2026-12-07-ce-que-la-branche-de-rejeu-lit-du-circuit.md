---
aliases:
  - "La branche de rejeu de VP ≠ VNP ne lit le circuit qu'une fois, en structure, et ne s'applique pas aux circuits justes seulement sur le cube (cycle 88)"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md"
---

# La branche de rejeu de VP ≠ VNP ne lit le circuit qu'une fois, en structure, et ne s'applique pas aux circuits justes seulement sur le cube (cycle 88)

Statut — Résultat local reproduit, niveau 3 : trois explorations concordantes, démonstration v2 critiquée sans objection bloquante, lemmes algébriques et témoins compilés en Lean, expérience exacte rejouée, audit conforme (C-495). La voie « passage au booléen par la branche de rejeu » est réfutée (C-498). Deux suites restent ouvertes : l'ouverture Frobenius en caractéristique fixe (C-496, conjecture) et la question Q4 (C-497). Portée locale : une lecture d'un texte. Rien sur P contre NP.
Relevé — 2026-12-07  
Mots-clés — Mission Floki, cycle 88, route « Importer une séparation algébrique », VP ≠ VNP, OpenAI, branche d'étirement, rejeu, circuit fonctionnel, cube booléen, idéal x² − x, cases du motif, partie set-multilinéaire, défaut de repliement, Möbius, homogénéisation, substitution de Kronecker, Frobenius, comptage modulo p, ⊕P, algébrisation, Hrubeš  
Concepts — borne, transfert, meta, verification

## Questions et réponses

**La preuve d'OpenAI de VP ≠ VNP marche-t-elle encore si le circuit n'est juste que sur les entrées 0 et 1 ?** Pas telle qu'écrite. Elle ne regarde le circuit qu'à un seul endroit, et elle y lit certains de ses coefficients, ceux « du motif ». Un circuit juste sur 0 et 1 peut les avoir faux : il suffit de remplacer une entrée x par x·x, ce qui ne change rien sur 0 et 1. La preuve ne s'applique donc pas. Cela ne la rend pas fausse, et cela ne dit pas que le théorème est faux pour ces circuits.

**Jusqu'où la lecture reste-t-elle juste ?** Exactement tant que le « défaut de repliement » est nul, en particulier quand le polynôme du circuit est de degré au plus n. Dès le degré n + 1, une seule porte suffit à fausser la lecture. Ce que la justesse sur 0 et 1 fixe vraiment, c'est la somme des coefficients de chaque support, lisible sur les valeurs par une formule de Möbius (lemme B).

**Reste-t-il une ouverture ?** Une petite. En caractéristique fixe, F₂ par exemple, l'identité de Frobenius lève l'un des deux obstacles d'une lecture par les valeurs. Il ne resterait que le coût du degré, et la branche pourrait couvrir des circuits de degré un peu supérieur à n (inférence d'échelle, niveau 1). Une question reste aussi posée à la preuve elle-même (Q4).

## En mots simples

Le navire d'OpenAI a traversé la mer algébrique : il prouve qu'un certain polynôme exige d'énormes circuits. La Mission Floki voulait savoir s'il pouvait aussi accoster sur l'île des bits, où un circuit n'a besoin d'être juste que sur 0 et 1.

Les trois bateaux d'exploration, partis séparément, rapportent la même carte. Le navire ne regarde le circuit qu'une fois, au départ, et il ne regarde que la forme de la coque, c'est-à-dire certains coefficients, jamais la ligne de flottaison, c'est-à-dire les valeurs sur 0 et 1. Sur l'île des bits, on peut changer la coque sans changer la flottaison. Le navire ne reconnaît donc plus le circuit, et la suite du voyage, intacte, parle d'un autre bateau.

On sait maintenant exactement où la coque et la flottaison se séparent : au degré n + 1. On sait aussi pourquoi les deux réparations naturelles échouent. Convertir le circuit revient à prouver ce qu'on cherche. Lire les valeurs coûterait trop cher par requête, et c'est justement l'économie que la preuve tire du degré n.

## Ce qui manquait

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes (complexité algébrique : borne de VP ≠ VNP par étirement (OpenAI, §§ 3–9, révision 3344da59))
- **Sphère d'accueil** — complexité booléenne : circuits fonctionnels, c'est-à-dire égalité modulo l'idéal I = (x² − x). Sur F₂, ce sont les circuits booléens à un facteur constant près.
- **Outil** — Lemme B : si P ≡ f modulo I avec f multilinéaire, alors pour tout support S, Σ_{supp m = S} [m]P = [m_S]f. La case lue par la preuve en diffère du défaut δ, porté par les degrés ≥ |S| + 1. Lemme A : tout polynôme homogène de degré n est la composante de degré n d'un élément de I ; un élément de I^(n+1) n'a aucun terme de degré ≤ n.
- **Hypothèse qui rend l'outil applicable** — Aucune sur le corps : A et B valent sur tout anneau commutatif (Lean).
- **Forme d'obstacle levé** — Aucun pour le passage au booléen. L'obstacle est **localisé** : c'est l'étape d'identification (l. 294–296, 329–330), et il est réduit à un ingrédient nommé.
- **Ce que l'outil ne donne pas** — Une conversion « fonctionnel → défaut nul » de coût ≤ 2^(n^σ) pour f_n. Sous H1 (lemme 3.2) et H2 (lecture au motif), elle équivaut à la borne fonctionnelle elle-même : elle est circulaire.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé (heuristique marquée comme telle : la seule étape qui lit de la structure, donc la seule candidate non algébrisante, est celle qui casse. Même réussie, la voie viserait ⊕P ⊄ P/poly, donc PSPACE ⊄ P/poly, EXP ⊄ P/poly et P ≠ PSPACE, jamais P ≠ NP. Cette échelle n'est pas atteinte.)
- **Cadre de la littérature** — Hrubeš 2016 : multilinéariser coûte cher si VP ≠ VNP. Il exclut la conversion vers le représentant multilinéaire, pas vers un circuit de défaut nul. Forbes, Kumar et Saptharishi 2016 : bornes fonctionnelles en profondeur 3 et 4 seulement.

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Table des lectures | Le circuit n'entre qu'à l'identification, en structure (S) : les cases du motif de hom_n([C]), puisque F ne lit que ces cases (l. 743). Aucune lecture de valeurs sur le cube (V). Les lectures hors du cube (E, l. 517–530 et 686–723) portent sur le format universel. | niveau 3 (C-495) |
| Première cassure | Identification. Témoins sur tout corps : une porte Z_(1,0) → Z_(1,0)², qui fausse 2^(n−1) cases ; C₀, carrés sur le groupe 1, dont la composante de degré n est nulle ; (Z² − Z)·Z⋯Z, qui fausse une case. Contre-témoin hors motif sans effet. | niveau 3 ; témoins compilés en Lean pour n = 2, 3 sur ℤ et F₂ |
| Seuil exact | Lecture juste ⇔ δ = 0, en particulier en degré formel ≤ n ; cassure dès n + 1 (0 violation sur 5 400 tirages de degré ≤ n) | niveau 3 |
| Proposition C′ | H1 ∧ H2 ⇒ aucun circuit exact de taille ≤ 2^(n^σ), à constantes dans un petit corps, n'a les cases du motif justes. Avec poids scalaires, le lemme 3.2 équivaut à π(Y(a)) ≠ π(c) (lemme R). | niveau 3 comme implication seulement |
| Réparation par les valeurs | En caractéristique fixe, Frobenius lève l'obstacle de Kronecker ; reste le coût Õ(D) par analyse ; la classe couverte serait D ≲ n^(1+2τ/3), sous H1′ | identité démontrée ; voie de niveau 2 ; classe de niveau 1 (C-496) |
| Q4 | f_n est-elle la partie set-multilinéaire d'un circuit de taille 2^(n^σ) ? Si oui, le § 6 tel qu'écrit, ou la lecture l. 743, serait en défaut. SML(VP) se situe entre VP_sml et VNP_sml. | ouverte (C-497) ; aucun indice d'erreur dans la preuve d'OpenAI |
| Voie écartée | Passage au booléen par la branche de rejeu | réfuté, cause lemme-manquant (C-498) |

L'idée de C, partie sans carnet ni littérature, est retenue. La lecture au motif, absente du dossier du bibliothécaire, a été trouvée indépendamment par A, B et C sur la même ligne. La chute vers la borne linéaire (l. 161–162) par Möbius sur F₂ est propre à C.

## Ce que le carnet savait déjà

Requêtes de la direction, du bibliothécaire, des explorateurs et de l'auditeur (`memoire.py mots` ; `mots_sens.py -k 8 à 10`) :

- « VP VNP rejeu étirement », « circuit fonctionnel cube booléen », « multilinéarisation idéal », « projection motif composante set-multilinéaire », « diagonalisation borne linéaire requête degré » ;
- par le sens : la survie de la preuve d'étirement au cas fonctionnel, les bornes fonctionnelles et syntaxiques, ce que le rejeu lit du circuit, la multilinéarisation modulo I, la question « une preuve qui ne lit que la partie set-multilinéaire prouve-t-elle trop ? ».

Ce qu'elles ont rendu : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|le blocage de la partie multilinéaire]] (« une version des preuves qui ne lise que les valeurs » ; la « bande intermédiaire »), [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|le blocage du 6 décembre]] (constats 1 et 2, filtre d'algébrisation), [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|deux preuves par la méthode]], [[1 - Fiches de fond/12-vp-vnp|la fiche 12]]. Aucune fiche ne découpait la branche étape par étape, ni ne notait la lecture au motif.

## Ce qui reste et ce qui réorientera la suite

- L'ingrédient manquant, précisé : une conversion « fonctionnel → défaut nul » propre à f_n de coût ≤ 2^(n^σ), ou un traitement par lots de r évaluations booléennes en Õ(rn). À défaut, une mesure définie sur les fonctions du cube, invariante modulo x² − x et contrôlée porte par porte.
- Suites possibles : la branche sans raccourcissement (§ 2.1), C-496 (caractéristique fixe), C-497 (Q4).
- Conditions de réexamen : celles de C-498 dans la [mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0088/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0088/carte.md) · [Sources](../../../laboratoire/02_LITERATURE/CYC-0088-sources.md) · [Seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0088-recherche-c.md) · Explorations [A](../../../laboratoire/03_EXPLORATION/CYC-0088-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0088-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0088-C.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0088-confrontation.md) · [Démonstration v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0088-v2.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0088-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0088-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0088-audit.md) · [Formalisation](../../../laboratoire/06_LEAN/CYC-0088/formalisation.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/CYC-0088/experience.md)

Références : OpenAI 2026 (révision 3344da59), Hrubeš 2016, Bürgisser 2024, Forbes 2016 (Forbes, Kumar et Saptharishi), Aaronson 2009, Valiant 1979.

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (établit la réponse à T1 : la branche de rejeu ne lit le circuit qu'en structure, aux cases du motif, et casse dès le degré n + 1, pour la question posée dans)
- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (précise la bande intermédiaire : la lecture est juste exactement quand le défaut de repliement est nul (degré formel ≤ n), dans)
- précise : [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?]] (précise ce que lit la preuve d'OpenAI : les seules cases du motif de la composante de degré n (l. 743), décrite dans)
- prolonge : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (prolonge par la table des lectures de la branche d'étirement le passage au booléen de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md`](../../../fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md)
