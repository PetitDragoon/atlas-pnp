# CYC-0084 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du rapport du bibliothécaire (`02_LITERATURE/CYC-0084-litterature.md`). Notations de l'énoncé : N = 2ⁿ, Eⱼ l'ensemble des tables à n variables calculables par au plus j portes de B₂ (constantes gratuites), a = ⌊2^(βn)/(cn)⌋, m = a − n − 1, d = 2·binom(n,2) + 3·binom(n,3), θₙ = |Eₘ₋d|/|Eₘ|.

## Ce que le carnet savait déjà et qui touche les obligations

- **Fiche du blocage « critère faux à la seule longueur calculée »** : estimation non vérifiée du contre-auditeur, « θ tend très vite vers zéro » ; condition de réexamen : comparer θₙ(1 − o(1)) à 1/4.
- **Fiche des corbeaux (4 décembre)** : esquisse N·|Eₘ₋d| ≤ |Eₘ|·log₂|Eₘ|, à partir du coût d'une modification de valeur (Jukna 2012, p. 43 du PDF), du comptage des circuits (Arora 2009, p. 123) et de l'inégalité isopérimétrique des arêtes du cube (Harper 1964, Bernstein 1967, Hart 1976). Rien n'est rédigé ni audité.
- **CYC-0011** : C-129 (majorant 1 − θ), C-133 (masse de rejet commune au moins θₙ(1 − o(1))), C-090 (Bₙ + Rₙ ≤ 1/4) ; le comptage des descriptions log₂|E_b| ≤ (2b+1)·log₂(n+b+2) + 4b de `CYC-0011-reponse.md` ; le bilan dit que la valeur asymptotique utile du rapport reste inconnue.
- **Bibliothécaire** (déductions `[Inférence]`, non auditées) : l'antécédent qualitatif est Chow 2011 (proposition 2, reprise par Jukna 2012, remarque 1.20) ; la forme vérifiée de l'isopérimétrie est O'Donnell 2014, théorème 2.39 ; il propose θₙ ≤ (Lₙ/N)^binom(n,2) avec Lₙ = (2m+1)·log₂(a+1) + 4m, et un premier n = 103 pour (c, β) = (1, 1/4).

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Concordance du modèle.** θₙ de l'énoncé est-il bien la quantité qui borne la masse de C-133 ? Vérifier dans les pièces de CYC-0011 que Eⱼ porte sur les tables (et non sur des classes à équivalence près), que les constantes sont gratuites, et sous quelle loi la « masse » de C-133 et de C-090 est mesurée. | — | non vérifiée | une définition de CYC-0011 où la masse n'est pas commandée par le rapport des cardinaux |
| O2 | **Isopérimétrie en nombre d'arêtes.** Pour S ⊆ {0,1}^N avec \|S\| ≤ 2^(N−1), \|∂S\| ≥ \|S\|·(N − log₂\|S\|). Source et base du logarithme vérifiées sur un texte (théorème 2.39 d'O'Donnell ou la forme de Harper, Bernstein, Hart). | — | lue sur ar5iv seulement ; base 2 déduite de l'optimalité | un petit S (N ≤ 4) qui la viole, par énumération |
| O3 | **Coût d'une modification dans B₂.** F ∈ Eⱼ ⇒ F ⊕ 1_{x₀} ∈ Eⱼ₊ₖ avec k explicite (le bibliothécaire annonce k = n). Couvrir le cas où la sortie de F est une entrée ou une constante, et le cas n = 1. | — | esquissé | une table de E_j dont une voisine n'est pas dans E_(j+k), aux longueurs calculables |
| O4 | **Un pas.** N·\|Eⱼ₋ₖ\| ≤ \|Eⱼ\|·log₂\|Eⱼ\| dès que \|Eⱼ\| ≤ 2^(N−1). | O2, O3 | esquissé | un j où l'inégalité est fausse aux longueurs n = 2, 3, 4 |
| O5 | **Itération et arithmétique de d.** d est-il un multiple de k (d = n·binom(n,2) annoncé) ; les indices intermédiaires restent-ils ≥ k ; l'itération donne-t-elle θₙ ≤ (log₂\|Eₘ\|/N)^(d/k) ? | O4 | esquissé | une erreur d'identité sur d, ou un indice négatif |
| O6 | **Comptage et condition de taille.** Un majorant explicite Lₙ ≥ log₂\|Eₘ\| dans le modèle exact (sortie choisie, complétion à m portes, 16 fonctions de B₂), et la condition Lₙ ≤ N − 1 qui garantit \|Eₘ\| ≤ 2^(N−1). | — | forme de CYC-0011 reprise | un dénombrement exact à petite longueur qui dépasse le majorant |
| O7 | **Énoncé avec constantes (R2).** Pour (c, β) donnés, le premier n où m ≥ d et Lₙ ≤ N − 1, et le majorant numérique de θₙ ; table recalculée par un programme indépendant de celui du bibliothécaire. Asymptotique log₂ θₙ ≤ −binom(n,2)·[(1−β)n − log₂(2β/c) − o(1)] à justifier. | O5, O6 | valeurs du bibliothécaire non recalculées | un désaccord entre deux calculs |
| O8 | **Cas limites.** β proche de 1 ; β = 1 avec 1 ≤ c < 2 (le comptage grossier ne conclut pas ; raffinement par m! proposé, non vérifié) ; β > 1 (Lupanov : θₙ = 1 à terme) ; plus petit n avec m ≥ d. | O7 | ouvert pour β = 1, c < 2 | — |
| O9 | **Expérience R3.** \|Eⱼ\| exact pour n = 2, 3, 4 (bibliothèque standard), contrôle de O3 et de O4 à chaque j, et courbe de \|Eⱼ₋ₖ\|/\|Eⱼ\|. | — | à écrire | désaccord entre deux implantations |
| O10 | **Portée (R4).** Ce que le résultat fait de C-129, C-133 et C-090 ; dire explicitement qu'il ne dit rien de Bₙ + Rₙ ; antériorité (Chow 2011) et part neuve (constantes, exposant). | O1, O7 | à rédiger | — |

## Points durs

- **O1 avant tout.** Si la masse de C-133 n'est pas commandée par le rapport des cardinaux de Eₘ₋d et Eₘ, tout le reste est juste mais hors sujet.
- **Condition \|S\| ≤ 2^(N−1).** Elle conditionne chaque pas ; pour β ≥ 1 elle tombe.
- **Le cas β = 1, 1 ≤ c < 2** n'est pas couvert par le comptage grossier.

## Cas à traiter en priorité

(c, β) = (1, 1/4) comme cas témoin ; n = 2, 3, 4 pour l'expérience ; β = 1 avec c = 1 comme cas limite ouvert.
