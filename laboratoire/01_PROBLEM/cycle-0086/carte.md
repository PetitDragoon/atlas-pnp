# CYC-0086 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du rapport du bibliothécaire (`02_LITERATURE/CYC-0086-litterature.md`).

Notations de l'énoncé :
- R(F) : les classes de circuits minimaux de F ; r(F) = |R(F)| ;
- ν⁼ⱼ : l'uniforme sur E⁼ⱼ ;
- ρⱼ : la loi pondérée par r ;
- Λ = TV(ν⁼ⱼ, ρⱼ) ;
- r̄ : la moyenne de r sous ν⁼ⱼ ;
- Γ_{v,θ} : le circuit recâblé ;
- δ_{v,θ} : le déplacement du profil ;
- D(Γ) : le sous-espace des déplacements.

## Ce que le carnet savait déjà et qui touche les obligations

**Origine de l'idée.** Le recâblage par types de portes est l'idée de l'explorateur C du cycle 85. La seconde recherche ne l'a pas retrouvée. La démonstration v2 du cycle 85 la range parmi les lemmes manquants, avec deux obstacles :
- H_rep, la concentration de r ;
- l'atténuation à travers les portes « ET ».

**Comptages de circuits déjà au carnet (CYC-0084)** :
- **lemme 6** : dans un circuit minimal, les portes calculent des fonctions deux à deux distinctes, et aucune ne calcule une source (Shannon 1949 ; Jukna 2012, lemme 1.12) ;
- **lemme 7** : log₂|Eₘ| ≤ Lₙ ;
- **lemme 8** : chaque F a au moins m! descriptions sans cycle.

**Descriptions contre fonctions (cycle 85)** :
- exploration B, § 3 ; v2, propositions 16 et 17 ;
- la loi des circuits tirés au hasard est à au moins 1/8 de ν ;
- les facteurs 1/ρⱼ valent 9,0, 29,6 et 152 à n = 5 (j = 4, 5, 6) ;
- l'identité de repondération est ν_π(y) = λ_π(y)·E_λ[w | π = y]/E_λ[w].

**Apports du bibliothécaire.** Ce sont des déductions, non auditées.
- **Le cadre planté et aléatoire** (Achlioptas 2008, théorème 6 et lemme 7 ; Bapst 2017). La traduction est exacte : le tirage de référence est le modèle aléatoire, le circuit minimal uniforme est le modèle planté, et TV = Λ.
- **Trois identités** :
  - Λ = E_ν⁼[(1 − r/r̄)₊] ;
  - Λ ≤ ½·√Var(r)/r̄ ;
  - ν⁼(A) ≤ ν⁼(r < t·r̄) + ρ(A)/t.
- **Un transfert** : Δₙ ≤ o(1) + max_{m−d<j≤m}[Λⱼ + TV(π₊ρⱼ, U_π)].
- **Le théorème de codage de Kolmogorov** (Shen 2015) borne le nombre de descriptions minimales. L'argument ne passe pas aux circuits, où le coût est un nombre de portes et non une longueur en bits.
- **Une inférence** : sur la tranche k ≤ n − 1 avec k + 1 variables essentielles, les circuits minimaux sont des formules de lecture unique, et r(F) = ∏(2bᵢ − 3)!! sur les blocs associatifs.
- **Le minorant par réassociation** : r(F) ≥ ∏(2bᵢ − 3)!!.
- **Le mélange local à fonction conservée** (Chamon 2025, Canetti 2024) : la fragmentation y est conjecturée.

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Faits de base sur R(F).** Pour C(F) ≥ 1 et F ≠ ¬xᵢ, établir trois faits. (i) Les portes d'un circuit minimal sont non dégénérées, lisent deux fils distincts non constants, et calculent des fonctions deux à deux distinctes. (ii) Le groupe des automorphismes d'un circuit minimal qui fixent les entrées est trivial. (iii) Le nombre de programmes ordonnés vaut r_ord(F) = 2^s·Σ_{Γ∈R(F)} e(Γ), où e(Γ) est le nombre d'extensions linéaires. Dire si Λ dépend de la convention de comptage. | — | (i) partiellement acquis (lemme 6 de CYC-0084 et remarque de l'énoncé) ; (ii) et (iii) déduits par le bibliothécaire | une porte calculant une source dans un circuit minimal ; un automorphisme non trivial |
| O2 | **Identités de Λ.** Vérifier les identités du bibliothécaire et le transfert vers Δₙ sur la fenêtre (m − d, m], notamment la convexité et le rôle de C-488. | O1 | déduction du bibliothécaire | une erreur de normalisation (ν⁼ contre ν) |
| O3 | **Symétries qui conservent F, à facteur commun.** Recenser les actions de groupe sur R(F) qui conservent F et la taille. Déterminer si elles agissent librement, et ce qu'elles font de Λ. Une action libre d'un groupe de même ordre sur tous les R(F) ne change pas Λ. Seules comptent les multiplicités qui varient d'une fonction à l'autre. | O1 | ouvert | une action non libre sur une part non négligeable de E⁼ⱼ |
| O4 | **Tranche de lecture unique.** Démontrer l'inférence du bibliothécaire. Pour k ≤ n − 1 et F à k + 1 variables essentielles, tout circuit minimal est une formule de lecture unique. Donner r(F) exactement, en fonction de la décomposition en blocs XOR et « ET ». Calculer la loi de r, Λ et la part de cette tranche dans ν⁼ₖ. | O1, O3 | inférence | une F de cette tranche avec un circuit minimal à sortance ≥ 2 |
| O5 | **Régime général, issue (b).** Si la tranche O4 donne Λ loin de 0, chercher un mécanisme de dispersion de log r qui subsiste pour k/n³ → ∞ : blocs réassociables, sortance, ou autre. La difficulté porte sur la loi de ces motifs sous ν⁼ₘ et non sous la loi des descriptions. Le lemme de transfert peut servir dans le sens ρ → ν⁼ pour les événements rares. | O2, O3, O4 | ouvert, difficile | une concentration démontrée de log r à o(1) près |
| O6 | **Issue (a), second moment.** Si l'on vise Λ → 0, il faut E_ν⁼[r²] ≤ (1 + o(1))·r̄², c'est-à-dire compter les paires de circuits minimaux d'une même fonction. Aucun antécédent. | O2 | ouvert | O4 ou O5 |
| O7 | **Brassage à la sortie.** Avec δ = α·π(Z) ⊕ β′·π(Y), donner P(δ ≠ 0) sous le tirage de référence, et la loi de dim D(Γ) restreint à la sortie (≤ 2). θ = (0, 0, 1) donne δ = 0, d'où P(δ ≠ 0) ≤ 6/7. | O1 | remarques du bibliothécaire | π(Y) = π(Z) = 0 sur une part non négligeable |
| O8 | **Brassage par les portes internes.** Vérifier que F ⊕ F_{v,θ} = ∂_vF·(α·Z_v ⊕ β′·Y_v ⊕ γ), où ∂_vF est la dérivée booléenne de la sortie par rapport à la valeur de v. Estimer P(δ ≠ 0) selon la profondeur, et dire si dim D(Γ) = p + t est atteint sous le tirage de référence. | O1, O7 | ouvert ; atténuation signalée par C au cycle 85 | ∂_vF creuse pour la plupart des portes |
| O9 | **Transfert, issue (d).** Le recâblage préserve l'uniforme sur tous les circuits de taille k, pas ρⱼ ni ν⁼ⱼ, puisqu'il peut faire descendre la complexité. Donner l'une des deux pièces. (d+) Une chaîne complète qui majore Δₙ par des quantités de recâblage. (d−) Un modèle jouet ou une famille qui montre que recâblage et concentration de r ne suffisent pas, dans l'esprit des propositions 7′ et 7″ du cycle 85. | O2, O5–O8 | ouvert | — |
| O10 | **Expérience exacte (R3).** À n = 4 pour tout k, et n = 5 pour k ≤ 5 (6 si faisable), calculer : la loi de r(F) et de r_ord(F) sous ν⁼ₖ (minimum, maximum, moyenne, coefficient de variation, Λ, Var log r) ; la part des (Γ, v, θ) avec δ ≠ 0, à la sortie et à l'intérieur ; la loi de dim D(Γ) ; le contrôle exact de O4 sur sa tranche. Deux implantations indépendantes, ou un contrôle croisé contre une source publiée (Knuth 2011, § 7.1.2, pour les coûts à n = 4 et 5). | O1 | à écrire | désaccord entre implantations ; coût de calcul prohibitif |
| O11 | **Portée (R4).** Ce que le résultat fait de C-490, de la question du cycle 85 (Δₙ, η₂₃) et du recâblage comme voie. | O5, O9 | à rédiger | — |

## Points durs

- **Le coût du calcul exact (O10).** Une énumération naïve des circuits de taille 7 à n = 4 compte de l'ordre de 10¹⁴ objets. Il faut un générateur canonique avec élagage par minimalité : chaque porte calcule une fonction nouvelle, de complexité exacte égale à son rang. Ou bien un calcul par fonction, qui compte les dernières portes possibles, récursivement. À défaut, il faut dire jusqu'où le calcul est exact et ce qui est échantillonné. Un échantillon de circuits n'est pas un échantillon de ν⁼.
- **Les petites longueurs ne testent pas le régime k/n³ → ∞** (leçon du cycle 85). Une dispersion de r à n = 4 et 5 ne prouve rien au régime visé. Il faut un mécanisme démontré (O5).
- **Ne pas confondre trois lois** : ν⁼ⱼ (fonctions), ρⱼ (circuits minimaux) et μ (tous les circuits de taille k). Seule μ est invariante par recâblage.
