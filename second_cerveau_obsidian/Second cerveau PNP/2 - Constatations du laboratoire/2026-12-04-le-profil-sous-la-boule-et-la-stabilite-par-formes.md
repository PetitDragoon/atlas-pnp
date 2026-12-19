---
aliases:
  - "Le profil des degrés deux et trois sous l'uniforme de la boule : ce qui le borne, et pourquoi on ne sait pas le décider (cycle 85)"
origine: "laboratoire"
releve: "2026-12-04"
source: "fiches/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes.md"
---

# Le profil des degrés deux et trois sous l'uniforme de la boule : ce qui le borne, et pourquoi on ne sait pas le décider (cycle 85)

Statut — Résultat partiel reproduit, niveau 3 (démontré, critiqué, audité, expérience exacte n ≤ 5, cœur combinatoire compilé en Lean) ; la question du cycle (le profil devient-il uniforme ?) reste ouverte, niveau 2. Ne touche ni la valeur de Bₙ + Rₙ, ni C-090, ni P contre NP.  
Relevé — 2026-12-04  
Mots-clés — Mission Floki, cycle 85, équirépartition, profil quadratique et cubique, forme normale algébrique, analyse de Fourier sur le cube, petit biais, vue locale, translation des entrées, stabilité par addition d'une forme, variables inessentielles, circuits aléatoires, multiplicité des descriptions, Brodsky, Hoory, Gowers, k-indépendance, critère de CYC-0011, règles Q et K, C-090  
Concepts — borne, meta, transfert, verification

## Questions et réponses

**Le profil des coefficients de degrés deux et trois d'une fonction tirée au hasard parmi celles d'au plus m portes devient-il uniforme ?** On ne sait pas. Le cycle montre seulement que sa distance à l'uniforme est majorée par la part des fonctions qui sortent de la boule Eₘ quand on leur ajoute une forme aléatoire de degrés deux et trois ([C-490](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-490)). Si la boule est presque stable par cette addition, le profil est presque uniforme.

**Les deux règles prolongées depuis la longueur 49 peuvent-elles faire tomber C-090 ?** Seulement si les distances à l'uniforme des degrés deux et trois dépassent ensemble 1/4, donc si le profil reste à plus de 1/8 de l'uniforme. Ce seuil est le meilleur que permette l'argument. La voie par les variables inessentielles est très probablement fermée : leur masse chute de 54 % à 3 % à n = 5 (`[Inférence]` pour la suite).

**Pourquoi quatre cycles ont-ils buté sur la même loi ?** Parce que le cardinal de la boule, l'isopérimétrie du cube et les symétries gratuites (translation des entrées, permutation, négation de la sortie) ne suffisent pas, même ensemble et avec une inclusion du type C-129 : on construit deux ensembles qui ont tout cela en commun, l'un de profil uniforme, l'autre dégénéré. Il faut une information propre aux circuits.

## En mots simples

On tire au hasard un petit programme parmi tous ceux qui tiennent en m portes, et l'on regarde une poignée de ses chiffres : les coefficients de degrés deux et trois. Sont-ils aussi désordonnés que ceux d'une fonction tirée au sort parmi toutes ? La question revient à savoir si l'ensemble des petits programmes est « stable » : si l'on secoue un programme en lui ajoutant une petite forme au hasard, reste-t-il presque toujours petit ?

Les trois bateaux sont revenus avec la même carte et le même trou. Les outils qui ne regardent que la taille du port, sa forme ou ses symétries ne peuvent pas répondre : on fabrique deux ports identiques à leurs yeux, l'un plein de désordre, l'autre parfaitement rangé. Il faut regarder les navires eux-mêmes. En chemin, on a appris que les circuits tirés au hasard ne ressemblent pas du tout aux fonctions distinctes : leur dernière porte est constante une fois sur huit.

## Ce qui manquait

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes (loi d'un profil de coefficients sous l'uniforme des fonctions de complexité de circuit bornée)
- **Sphère d'accueil** — analyse sur un groupe abélien fini (distance en variation totale d'une loi et de sa translatée par un sous-groupe) ; analyse de Fourier sur le cube (petit biais des parités sur la boule de Hamming de rayon 3)
- **Outil** — Pour E fini dans un groupe abélien et H un sous-groupe, la loi « uniforme sur E plus un élément uniforme de H » est à distance exactement 1 − η(E) de l'uniforme sur E, et se projette sur l'uniforme ; le test optimal est l'appartenance à E. — ancrage : théorème 4 de la démonstration v2, `Translation.lean` (`tv_formule`, `theoreme4`)
- **Hypothèse qui rend l'outil applicable** — Une forme de degrés deux et trois s'ajoute pour au plus d portes, et le profil est une image linéaire de la fonction ; aucune hypothèse sur les circuits n'est nécessaire pour la majoration.
- **Forme d'obstacle levé** — La domination par θₙ (C-129) était vide depuis le cycle 84. La majoration par 1 − η₂₃(Eₘ) la contient et la remplace : elle ne compare plus deux boules, elle mesure la stabilité d'une seule.
- **Ce que l'outil ne donne pas** — La valeur de η₂₃(Eₘ) au régime m/n³ → ∞ ; donc ni Δₙ → 0 (issue a), ni un écart persistant (issue c), ni le témoignage des règles (issue b).
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé (`[Inférence]` un écart persistant du profil ferait des deux règles un test local qui distingue les fonctions de petits circuits du hasard ; à relire avec Razborov 1997 et Santhanam 2020b avant toute piste qui s'en servirait) ; algébrisation : sans objet.

## Résultat

| Énoncé | Contenu | Statut |
|---|---|---|
| Théorème 4 | Δₙ ≤ TV(ν, η₂₃) = 1 − η₂₃(Eₘ), test optimal « F ∈ Eₘ » ; contient C-129 ; forme à un monôme \|ν(a_S = 1) − ½\| ≤ ½·ν(F ⊕ x_S ∉ Eₘ) ; en degré deux, Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eₘ) | démontré ; cœur compilé en Lean pour tout groupe abélien fini |
| Corollaire 5 | Q et K ne témoignent de Bₙ + Rₙ > 1/4 que si Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4 (donc Δₙ > 1/8, η₂₃(Eₘ) < 7/8) ; seuil optimal pour cet argument | démontré ; erratum de lecture au point 3 (sens « acceptent plus ») |
| Propositions 7′ et 7″ | Cardinal, isopérimétrie et symétries de Eₘ, même joints à une inclusion de type C-129 de proportion → 0, ne décident pas Δₙ → 0 | démontré (contradicteur, puis rédacteur) |
| Vue locale | ν_π est la loi des dérivées secondes et troisièmes en un point uniforme ; identités de Fourier par translation d'une direction | démontré ; déjà en germe dans les fiches 54 et 48 |
| Variables inessentielles | ν(xᵢ inessentielle) = \|Eₘ(n−1)\|/\|Eₘ(n)\| ; r_Q + r_K ≤ 2 − 2ν(∃) ; injection à une porte et dédoublement de variable | démontré ; ν(∃) → 0 `[Inférence]` |
| Circuits aléatoires | Leur loi est à au moins 1/8 − o(1) de ν ; μ_T de Brodsky 2008 a un support de fonctions équilibrées | démontré |
| Valeurs exactes | n = 4 (tout j) et n = 5 (j ≤ 6) : Δ, κ, ρ ; à n = 5, j = 6 : Δ = 0,773, ν(∃ inessentielle) = 0,033 | calculé, deux implantations, aucun désaccord |
| Lemmes manquants | M1 : η₂₃(Eₘ) → 1, ou équirépartition des classes creuses ; M2 : ρₙ = o(1/n) ; (S_Q), (S_K) ; H_rep ; recâblage par types de portes (idée de C, non retrouvée) | ouvert |

## Ce que le carnet savait déjà

- Requêtes de la direction, avant ouverture : par les mots « petit biais », « équirépartition », « Fourier cube », « pseudo-aléatoire circuit » ; par le sens, trois questions sur la loi des coefficients sous les petits circuits, la distance à l'uniforme par Fourier, et les tests locaux. Rendu principal : la [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|fiche 54]], qui butait sur le même ingrédient, et les fiches [[1 - Fiches de fond/52-collisions-du-profil-cubique|52]], [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|48]] et [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|50]].
- Le bibliothécaire (quatre questions, voir le [dossier](../../../laboratoire/02_LITERATURE/CYC-0085-litterature.md)) a retrouvé les cycles 15, 17, 22 et 27 (C-145, C-169, C-208, C-238), tous arrêtés sur la pondération que l'uniforme de Eₘ donne aux familles construites. Le carnet n'avait ni la littérature des circuits réversibles aléatoires (Gowers 1996, Brodsky 2008), ni celle des formules aléatoires (Savický 1990, Kozik 2008).
- La [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0085-recherche-c.md) a retrouvé dans le carnet la vue locale et les identités de translation de C ; le recâblage par types de portes n'y figure pas.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0085/spec.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0085-confrontation.md) · [Démonstration v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0085-v2.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0085-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0085-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0085-audit.md) · [Erratum](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0085-erratum.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0085-experience.md) · [Formalisation](../../../laboratoire/06_LEAN/CYC-0085/formalisation.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero|La masse garantie par C-133 tend vers zéro : le passage au cube (cycle 84)]] (prolonge le cycle 84 : après la garantie par θₙ rendue vide, borne la distance du profil par la stabilité de Eₘ)
- précise : [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?]] (précise la condition de réexamen : Q et K ne témoignent que si Δ⁽²⁾ + Δ⁽³⁾ > 1/4)
- résout : [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Quelle loi suit le poids cubique dans toute la boule de circuits ?]] (explique pourquoi la loi du poids cubique dans toute la boule est restée ouverte : cardinal et symétries ne décident pas)
- prolonge : [[1 - Fiches de fond/48-masses-des-profils-quadratiques-cubiques|Combien de fonctions faciles ont le même profil quadratique et cubique ?]] (généralise l'involution de complémentation d'une entrée en identités de Fourier sur tous les caractères)
- prolonge : [[1 - Fiches de fond/50-effectifs-et-frequences-des-profils|Combien de fonctions réalisent chaque profil quand le budget croît ?]] (prolonge l'identité des classes complètes de corrections par la majoration 1 − η₂₃ ≤ 1 − λ_H)
- compare : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (rapproche la question d'un écart persistant du profil de la barrière des preuves naturelles)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes.md`](../../../fiches/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes.md)
