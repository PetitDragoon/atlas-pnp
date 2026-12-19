---
aliases:
  - "Le recâblage des portes ne suffit pas, mais un test de densité retourne la question du cycle 85 (cycle 86)"
origine: "laboratoire"
releve: "2026-12-06"
source: "fiches/2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere.md"
---

# Le recâblage des portes ne suffit pas, mais un test de densité retourne la question du cycle 85 (cycle 86)

Statut — Résultat partiel reproduit, niveau 3 (trois explorations concordantes, démonstration critiquée, audit conforme, expérience exacte n ≤ 5, cœur combinatoire compilé en Lean) ; la question au régime m/n³ → ∞ reste au niveau 2. Ne touche ni C-090, ni la valeur de Bₙ + Rₙ, ni P contre NP.  
Relevé — 2026-12-06  
Mots-clés — Mission Floki, cycle 86, recâblage des portes, types de portes « ET », circuits minimaux, multiplicité des descriptions, concentration, lecture unique, forme canonique, polarités, chaîne de Markov réversible, rejet, brassage du profil, atténuation, sphère de Hamming de rayon 3, test de densité, Hoeffding, déséquilibre local, conjecture H, η₂₃, stabilité de Eₘ, modèle planté et modèle aléatoire, C-490, C-491, C-492, C-493, transformation  
Concepts — borne, meta, transfert, verification

## Questions et réponses

**Le nombre de circuits minimaux d'une fonction est-il à peu près le même pour toutes les fonctions de même complexité ?** Non. À chaque niveau fixé k, il varie beaucoup : sur les fonctions de lecture unique, il vaut exactement 2^(k−1)·∏(2bᵢ − 3)!!, où les bᵢ sont les tailles des blocs associatifs. Pondérer les fonctions par ce nombre déplace la loi d'une distance qui ne tend pas vers zéro : 96/475 dès k = 2, et une limite Λ_RO(k + 1) > 0 en général ([C-491](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-491), [C-492](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)).

**Changer le type d'une porte « ET » dans un circuit minimal mélange-t-il les coefficients de degrés deux et trois ?** Oui, souvent : la probabilité de déplacer le profil tend vers c_k > 0 (c₂ = 160/399). La chaîne de recâblage avec rejet est même réversible. Mais un modèle jouet montre que cela ne suffit pas à rendre le profil uniforme. Il faudrait que la boule Eₘ soit stable, ce qui est la question du cycle 85 ([C-490](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-490)).

**Qu'apporte de nouveau l'explorateur C ?** Un test qui lit la proportion de 1 de F sur les points de poids 3. Si une fonction typique de petite complexité est déséquilibrée sur cette sphère, le profil reste loin de l'uniforme : Δₙ → 1, à l'opposé du pronostic du cycle 85. C'est la conjecture H ([C-493](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-493)), testable à n = 7 à 10.

## En mots simples

Au cycle 85, la flotte cherchait à savoir si les petits programmes ont des chiffres « bien mélangés ». Il manquait une information sur les navires eux-mêmes. L'idée du cycle 86 était de les retaper sans changer leur taille : on change le type d'une porte, et l'on regarde si les chiffres se mélangent.

Les trois bateaux reviennent avec la même réponse. Retaper mélange un peu, mais les ports ne sont pas égaux : certains navires ont des dizaines de plans de construction, d'autres un seul, et cet écart ne s'efface pas. Retaper ne dit donc rien sur l'ensemble du port.

Le troisième bateau, parti sans carte, rapporte autre chose : une sonde. On mesure la proportion de 1 sur une petite couronne autour de l'origine. Si les petits programmes penchent presque toujours d'un côté sur cette couronne, leurs chiffres ne seront jamais bien mélangés. La question du cycle 85 change de sens : peut-être Δₙ → 1, et non → 0.

## Ce qui manquait

- **Familles** — combinatoire, probabilités
- **Sphère de départ** — complexité et algorithmes (loi uniforme des fonctions distinctes de complexité bornée et loi du profil des coefficients de degrés 2 et 3)
- **Sphère d'accueil** — combinatoire des descriptions (mesure sur les circuits minimaux, action du recâblage, forme canonique des fonctions de lecture unique, Kuznetsov 1958, Golumbic 2011) ; chaînes de Markov réversibles ; concentration sur la sphère de Hamming de rayon 3 (Hoeffding 1963)
- **Outil** — Théorème D : pour toute partie finie E, η₂₃(E) ≤ ν_E(|dens_{S₃(0)} − ½| < ε) + 2e^(−2ε²t), t = binom(n, 3). Une forme aléatoire de degrés 2 et 3 équilibre presque sûrement F sur S₃ ; un E localement déséquilibré n'est donc pas stable. — ancrage : corollaire 20′ de la démonstration v2 ; `Concentration.lean`
- **Hypothèse qui rend l'outil applicable** — Le profil est la restriction de F à la boule B₃ modulo les fonctions affines (lemme B) ; aucune hypothèse sur les circuits.
- **Forme d'obstacle levé** — Aucune pour Δₙ → 0. Le recâblage comme voie autonome est **réduit à une question de stabilité** de E⁼ⱼ (η₂₃), sans gain démontré sur C-490. La confrontation l'écrivait « fermé » ; le bilan retient « réduit ».
- **Ce que l'outil ne donne pas** — La loi de dens_{S₃(0)} sous ν au régime m/n³ → ∞ ; il mord seulement à partir de n ≈ 9 pour ε = 1/4, et à partir de n = 17 (n = 16 avec la queue exacte) pour ε = 0,1. Les tables exactes (n ≤ 5) ne le jugent pas.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé (`[Inférence]` le test n'est pas utile au sens de Razborov 1997, car des fonctions pseudo-aléatoires de petite taille seraient localement équilibrées et appartiendraient à Eₘ ; le contradicteur n'a trouvé aucune contradiction) ; algébrisation : sans objet.
- **Cadre de la littérature** — Le passage de ν (uniforme sur les fonctions) à ρ (pondérée par le nombre de descriptions) ressemble au passage du modèle aléatoire au modèle planté (Achlioptas 2008, Bapst 2017) : les deux coïncident seulement si le nombre de solutions est concentré.

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Lemme des polarités | r = 2^(k−1)·s, par une action libre de (ℤ/2)^(k−1) ; sans effet sur Λ | démontré (A, B, C indépendamment) |
| Tranche de lecture unique | r(F) = 2^(k−1)·∏(2bᵢ − 3)!!, polarités compatibles ; lemme L3 d'exclusivité ET/OU (nouveau) | démontré ; unicité canonique selon Kuznetsov 1958 |
| Concentration (issue a) | Λ₂ = 96/475 pour tout n ≥ 3 ; Λₖ(n) → Λ_RO(k + 1) > 0, écart ≤ 2(k + 1)(2k)^(2k)/(n − k) ; Λ_RO de 0,2021 à 0,8783 (N = 32) | **réfutée** à niveau fixé (C-492) ; régime m non décidé |
| Brassage | δ exact (constante corrigée) ; atténuation P(δ ≠ 0) ≤ \|B₃\|·E dens(∂ᵥF) ; proposition 12 bis : P(δ ≠ 0) → c_k > 0 (c₂ = 160/399, c₃ = 75008/113085) ; proposition K : dim D < p + t pour k ≤ n − 2 | démontré |
| Chaîne de recâblage | Réversible pour ρⱼ avec rejet, réductible par squelette | démontré |
| Transfert (d−) | Un modèle jouet : recâblage plus concentration ne décident pas Δₙ → 0 ; la pièce manquante est η₂₃ | démontré trois fois |
| Théorème D (C) | η₂₃(E) ≤ ν_E(\|dens_{S₃} − ½\| < ε) + 2e^(−2ε²t) ; lemme Q : le recâblage de la sortie conserve les quadrants de densité | démontré ; idée non retrouvée par la seconde recherche |
| Conjecture H | Une fonction typique de Eₘ est déséquilibrée sur S₃(0), d'où Δₙ → 1 et η₂₃(Eₘ) → 0 | conjecture (C-493) ; test à n = 7 à 10 |
| Valeurs exactes | n = 4 (tout k), n = 5 (k ≤ 7) ; \|E⁼₇\| = 63 401 728 à n = 5 ; CV ≥ 0,53 partout | calculé, trois implantations, aucun désaccord |

Notes de l'auditeur, sans effet sur les preuves : « vide pour n ≤ 18 » est inexact (la borne mord dès n = 17) ; à k = 2, le point 3 de la proposition 12 bis n'a pas de nœud XOR ; l'invariance par translation ne vaut que pour j ≥ 2.

## Ce que le carnet savait déjà

- Requêtes de la direction avant ouverture : par les mots « nombre de circuits minimaux », « représentations minimales », « chaîne de Markov », « couplage », « Savický » ; par le sens, trois questions (le nombre de circuits minimaux varie-t-il entre fonctions de même complexité ? une opération locale de même taille mélange-t-elle les coefficients ? quelle mesure sur les circuits a pour marge l'uniforme des fonctions ?). Rendu : la [[2 - Constatations du laboratoire/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes|fiche du cycle 85]], la [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|fiche 54]] qui butait sur le même ingrédient, la veille Hirahara 2018 et Liu–Pass 2020, des familles OpenAI hors sujet. Rien sur une opération sur les types de portes.
- La [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0086-recherche-c.md), avec les mots de C (densité sur la sphère de rayon 3, test de densité, profil loin de l'uniforme), a rendu les fiches du biais cubique ([[1 - Fiches de fond/52-collisions-du-profil-cubique|52]], [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|48]]) et le détecteur unilatéral du cycle 68 : aucun minorant de Δₙ par un test de densité, et l'issue Δₙ → 1 n'avait jamais été posée.
- Le [dossier du bibliothécaire](../../../laboratoire/02_LITERATURE/CYC-0086-litterature.md) a apporté la forme canonique des fonctions de lecture unique et le cadre planté contre aléatoire ; quatre de ses affirmations ont été corrigées par A et B (voir la [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0086-confrontation.md)).

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0086/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0086/carte.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0086-confrontation.md) · [Démonstration v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0086-v2.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0086-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0086-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0086-audit.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0086-experience.md) · [Formalisation](../../../laboratoire/06_LEAN/CYC-0086/formalisation.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes|Le profil des degrés deux et trois sous l'uniforme de la boule : ce qui le borne, et pourquoi on ne sait pas le décider (cycle 85)]] (prolonge la question du profil sous la boule par une mesure sur les circuits minimaux et ramène le recâblage à la stabilité η₂₃ posée dans)
- précise : [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Quelle loi suit le poids cubique dans toute la boule de circuits ?]] (précise l'ingrédient propre aux circuits qui manquait à la loi du poids cubique, en montrant que la multiplicité des descriptions n'est pas concentrée, contrairement à ce qu'espérait)
- compare : [[1 - Fiches de fond/52-collisions-du-profil-cubique|Deux fonctions faciles ont-elles trop souvent le même profil cubique ?]] (compare au biais d'un coefficient par appariement un test de densité de F sur la sphère de rayon 3, qui minore la distance du profil étudiée dans)
- s'appuie sur : [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Combien de fonctions faciles ont le même profil quadratique et cubique ?]] (s'appuie sur les masses des profils quadratiques et cubiques pour lire le profil comme restriction de F à la boule de rayon 3, comme dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere.md`](../../../fiches/2026-12-06-recablage-des-portes-et-test-de-densite-sur-la-sphere.md)
