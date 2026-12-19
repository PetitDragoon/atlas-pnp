# CYC-0086 · Confrontation des explorations A, B et C (6 décembre 2026)

Rapports ouverts ensemble à la phase 5 :
- A (`CYC-0086-A.md`, énoncé et littérature) ;
- B (`CYC-0086-B.md`, énoncé et carte) ;
- C (`CYC-0086-C.md`, énoncé seul, scellé jusqu'à cette phase, empreinte d3b1f3aa…, recalculée et conforme).

Littérature : `02_LITERATURE/CYC-0086-litterature.md`. Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0086-recherche-c.md`. Son verdict : le test de densité sur la sphère S₃ et la conjecture Δₙ → 1 ne sont pas retrouvés.

## Verdict global

**Issue (a) réfutée aux niveaux k ≤ n − 1 ; issue (b) démontrée en partie ; (c) tranchée aux petites tailles seulement ; (d−) démontrée.** Les trois explorateurs s'accordent sur l'essentiel :
- le nombre de circuits minimaux n'est pas concentré ;
- le recâblage avec rejet est une chaîne réversible pour ρⱼ, enfermée dans un squelette ;
- recâblage et concentration ne suffisent pas à décider Δₙ → 0.

Au régime de l'énoncé (m/n³ → ∞), **rien n'est décidé** : Λₙ → 1 y reste une inférence partagée par A, B et C.

C apporte le seul élément qui change la direction de la recherche : un **test de densité** qui minore Δₙ. Il conjecture l'issue opposée au pronostic du cycle 85, Δₙ → 1, donc η₂₃(Eₘ) → 0.

## Verdicts par explorateur

| | A | B | C |
|---|---|---|---|
| Concentration | Théorème 4 : Λ₂ = 96/475 pour tout n ≥ 3 ; Λₖ(n) → Λ_RO(k+1) > 0 avec borne explicite ; Λ_RO(N) jusqu'à N = 32 | Λ exact à n = 4 (tout k) et n = 5 (k ≤ 7) : 0,202 → 0,549 ; CV ≥ 0,53 partout, donc O6 contredit | Corollaire RO (même limite, borne C_k/n) ; tables Λ_RO jusqu'à k = 39 ; conjecture L : Var log r = Θ(m) |
| Lemme des polarités | Théorème 1 | B2 (normalisation r′) | Lemme P |
| Tranche de lecture unique | Théorème 3, avec un lemme d'exclusivité ET/OU (L3) | B3, avec l'unicité canonique admise (Kuznetsov 1958, Golumbic 2011) | Proposition RO, avec l'unicité canonique contrôlée à N ≤ 5 |
| Brassage | Proposition 5 : δ exact, la constante corrigée ; P(δ ≠ 0) mesurée | B5 à B7 : identité O8 assertée sur tous les triplets ; **lemme d'atténuation** P(δ ≠ 0) ≤ \|B₃\|·E dens(∂ᵥF) | Lemmes O, I ; **proposition K** : dim D < p + t pour k ≤ n − 2 ; un proxy suggère une décroissance en k^(−1/2) |
| Chaîne de recâblage | Propositions 6 et 7 : réversible avec rejet, réductible par squelette | B8 : réversible, taux de rejet jusqu'à 0,75 | — |
| Transfert (d) | Théorème 8 (chaîne complète, hypothèse invraisemblable), théorème 10 (modèle jouet) ; ramené à une décorrélation de Fourier | (d−) par un modèle jouet ; la pièce manquante est que le rejet ne dépende pas du profil, ce qui revient à η₂₃ (C-490) | Proposition T (coquille de poids L/4) ; **théorème D** et **lemme Q** ; conjecture H : Δₙ → 1 |
| Ingrédient manquant nommé | Quasi-puissances sur la tranche ; décorrélation de Fourier au niveau m | Loi des motifs locaux des circuits minimaux sous ν⁼ₘ (M1 contre M2) | Théorème central limite sur la tranche ; déséquilibre local sous ν (H) |

**Contrôle de la direction.** J'ai rapproché les valeurs numériques des trois rapports :
- Λ₃ = 0,330 (n = 4), Λ₃ = 0,325 et Λ₄ = 0,362 (n = 5) : identiques chez A, B et C ;
- Λ_RO de N = 3 à 32 : identique chez A et C à quatre décimales ;
- les |E⁼ₖ| de B redonnent exactement ceux des cycles 84 et 85.

J'ai relu à la main le lemme P, le théorème D (Hoeffding et union sur les 2^(n+1) valeurs de λ) et la réversibilité avec rejet. Je n'y ai trouvé aucune erreur. Cette relecture n'est pas la critique.

## Fautes du dossier du bibliothécaire, relevées par A et B

1. Dans F ⊕ F_{v,θ}, la constante vaut γ ⊕ aβ′ ⊕ bα ⊕ αβ′, et non γ (A).
2. « θ = (0, 0, 1) donne δ = 0 » est faux aux portes internes (A, avec le contre-exemple ((x₁x₂)x₃)x₄ ; C, lemme I).
3. La formule de r oublie le facteur 2^(k−1), et les blocs « ET » doivent être compatibles en polarité (A).
4. « Le recâblage ne définit pas de chaîne de loi stationnaire ρⱼ » est faux avec rejet (A, B). L'obligation O9 de la carte est rectifiée de même.

## Prémisses communes

1. **Les circuits minimaux sont rigides.** Les portes calculent des fonctions distinctes et non complémentaires, et les automorphismes sont triviaux (lemme 6 de CYC-0084, étendu). D'où l'action libre des polarités et le facteur universel 2^(k−1).
2. **La tranche de lecture unique est le seul régime où r est explicite.** log r y est une somme de contributions de blocs, de variance linéaire. Les trois rapports la prolongent au régime m comme une **inférence**.
3. **Les petites longueurs ne testent pas le régime.** B le démontre (lemme B7 : la boule B₃ couvre 15/16 du cube à n = 4), et C aussi (théorème D vide pour n ≤ 18).
4. **Un modèle jouet ferme la voie autonome.** Concentration de r, brassage et dimension pleine ne suffisent pas. Il faut l'invariance de la mesure, c'est-à-dire la stabilité de Eₘ (C-490).

## Mécanismes distincts

- **A démontre** la structure de la tranche avec un lemme nouveau (L3, l'exclusivité ET/OU). Il est le seul à donner une borne explicite de convergence de Λₖ(n), et il ramène le transfert à une identité de Fourier exacte.
- **B calcule** exactement, au plus loin (n = 5, k = 7, avec la valeur nouvelle |E⁼₇| = 63 401 728), avec trois implantations concordantes. Il est le seul à démontrer l'**atténuation** (B7) et à nommer l'alternative M1/M2 pour le régime m.
- **C retourne la question** : le profil est la restriction de F à la boule de rayon 3 (lemme B). Un déséquilibre local typique minore Δₙ (théorème D), et le recâblage de la sortie le conserve (lemme Q). Cette idée n'a été retrouvée ni dans le carnet, ni chez le bibliothécaire, ni dans la littérature examinée.

## Obligations de la carte

| nº | Sort |
|---|---|
| O1 | Confirmée (A, B, C) ; automorphismes triviaux démontrés |
| O2 | Confirmée et contrôlée en fractions (B) ; erratum de constante (A) |
| O3 | Confirmée : action libre de (ℤ/2)^(k−1), sans effet sur Λ |
| O4 | Démontrée (A, théorème 3) ; contrôlée jusqu'à n = 5 et par séries génératrices jusqu'à N = 40 |
| O5 | Non décidée au régime m ; mécanisme M1 en faveur de Λ → 1, inférence commune |
| O6 | Contredite à toutes les tailles calculées (CV ≥ 0,53) |
| O7 | Formule exacte ; P(δ ≠ 0) ≈ 0,4 à 0,9 aux petites tailles ; tombe à k = 2 (π(Y) = π(Z) = 0 dans 27 % des cas) |
| O8 | Identité démontrée, constante corrigée ; atténuation démontrée (B7) |
| O9 | Rectifiée : réversible pour ρⱼ avec rejet ; (d−) démontrée trois fois |
| O10 | Faite : n = 4 tout k, n = 5 k ≤ 7, base ET comprise ; deux implantations ou plus |
| O11 | À rédiger (ci-dessous) |

## Ce que devient le pronostic de la direction

Le pronostic des notes est confirmé sur les petites tailles :
- l'issue (b) par l'associativité ;
- le brassage vrai à la sortie, rare en profondeur (atténuation B7, proxy de C) ;
- le transfert qui échoue.

Ce qui ne figurait pas dans les notes : l'idée de C (test de densité, conjecture H), qui change la question du cycle 85 de sens.

## Idée de C

La seconde recherche (`CYC-0086-recherche-c.md`) conclut : le test de densité et la conjecture Δₙ → 1 ne sont **pas retrouvés** ; les polarités, la tranche de lecture unique et le modèle jouet sont retrouvés par la bibliographie ou par A et B.

**L'idée est retenue.**
- Le théorème D, les lemmes B et Q et la proposition K entrent dans le résultat consolidé.
- La conjecture H devient la question de reprise de la piste.

`[Inférence de la direction]` Rapport aux barrières, à faire examiner par le contradicteur.
- Si H est vraie, la densité sur S₃ distingue ν de l'uniforme en lisant O(n³) valeurs.
- Ce n'est pas une propriété **utile** au sens de Razborov–Rudich. Des fonctions pseudo-aléatoires de petite taille, s'il en existe, sont localement équilibrées et appartiennent à Eₘ. Le test ne rejette donc pas tous les petits circuits ; il dit seulement que leur uniforme n'est pas pseudo-aléatoire.
- Aucune contradiction connue, mais le point est à éprouver.

## Décision pour la suite du cycle

La phase 6 rédige un **résultat partiel consolidé au niveau 3**. Il comprend :
1. le lemme des polarités ;
2. la tranche de lecture unique : formule exacte de r, lemme L3, et Λₖ(n) → Λ_RO(k+1) > 0 avec Λ₂ = 96/475. C'est l'issue (b) partielle, et (a) réfutée aux niveaux k ≤ n − 1 ;
3. le brassage : formule exacte de δ, lemme d'atténuation B7, proposition K ;
4. la chaîne avec rejet, réversible pour ρⱼ et réductible par squelette, et le modèle jouet (d−) ;
5. le théorème D et le lemme Q de C ;
6. les tables exactes de B, en pièce `experience`, avec un test exact préalable de H : l'écart de déséquilibre local entre ρ et ν⁼ en fonction de k, à n = 4 et 5 ;
7. les ingrédients manquants : quasi-puissances sur la tranche ; loi des motifs locaux sous ν⁼ₘ (M1 contre M2) ; conjecture H.

**Motif.** Ces énoncés ferment le recâblage comme voie autonome vers Δₙ → 0 et rouvrent la question du cycle 85 dans l'autre sens, avec un outil démontré.

**Critère d'arrêt de la piste.** Il est atteint pour sa première branche : (d−) est démontrée trois fois. Le critère demandait aussi Λₙ → 1 démontré, ce qui n'est acquis qu'à k fixé (limite > 0, et non 1). Je ferme donc le recâblage **comme voie autonome**. Il reste un outil de mesure, sans être une voie vers Δₙ → 0.
