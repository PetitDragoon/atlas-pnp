---
aliases:
  - "Que distingue un circuit sur les tables masquées de Gap-MCSP ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/38-quotient-et-tests-tables-masquees.md"
---

# Que distingue un circuit sur les tables masquées de Gap-MCSP ?

Statut — Réduction et résultats finis audités au niveau 3 dans leur portée. Cycle de niveau 2 sur la conjecture asymptotique C-066, ouverte.  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, tables masquées, quotient affine, syndrome, variation totale, parité, budget de portes, contre-exemple  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Quand une partie d’une table est rendue aléatoire, quelle information un circuit peut-il encore utiliser pour la distinguer d’une table uniforme ?** Les bits aux positions de référence sont uniformes et indépendants du reste une fois le masque retiré par interpolation. On peut fixer ces bits pour comparer les tests de la table aux tests du résidu. Dans le sens inverse, le calcul du résidu à partir de la table entraîne un surcoût borné.

**Quelle information subsiste après quotient d’une table par un masque affine uniforme ?** Les n+1 valeurs aux pivots 0,e₁,…,eₙ deviennent uniformes et indépendantes du résidu. Chaque classe du quotient reçoit une masse proportionnelle au nombre de fonctions intérieures distinctes qu’elle contient.

**Combien de portes supplémentaires peuvent servir à simuler un test du quotient sur la table ?** Pour N = 2ⁿ, un test de quotient à s portes a un avantage au plus égal à celui des tests de table à s+2N−n−2 portes. Dans l’autre sens, fixer les pivots par moyenne suffit au même budget.

## En mots simples

On brouille une table en lui ajoutant une fonction tirée au hasard. Certaines positions deviennent aussi imprévisibles que des tirages à pile ou face. Une fois leur contribution retirée des autres positions, ce qui reste est indépendant des valeurs tirées à ces positions de référence. On peut donc comparer ce que distingue un circuit qui voit la table à ce que distingue un circuit qui voit seulement ce reste. Le coût dépend du sens de la comparaison.

## Ce qui a débloqué

- **Familles** — transformation, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Séparer les valeurs aux pivots et le résidu modulo les masques affines, puis comparer les budgets des circuits sur les deux représentations.
- **Sphère d’accueil** — algèbre
- **Outil** — Fixer les valeurs aux pivots par moyenne pour transporter l’avantage de la table au quotient. — ancrage : « Une valeur favorable des pivots se fixe par moyenne. »
- **Hypothèse qui rend l’outil applicable** — Le masque affine rend les pivots uniformes et indépendants du résidu. — ancrage : « Sur N=2ⁿ positions, un masque affine rend uniformes les n+1 pivots en 0,e₁,…,eₙ, indépendamment du résidu aux autres positions. »
- **Forme d’obstacle levé** — On peut comparer les avantages accessibles même lorsque le calcul des données du quotient consomme des portes. — ancrage : « Alors Δ_T(s)≤Δ_Q(s) et Δ_Q(s)≤Δ_T(s+2N−n−2). »
- **Ce que l’outil ne donne pas** — Un échec à une longueur admissible laisse ouverte la question aux longueurs arbitrairement grandes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Quotient et budget.** Sur N=2ⁿ positions, un masque affine rend uniformes les n+1 pivots en 0,e₁,…,eₙ, indépendamment du résidu aux autres positions. La loi de ce résidu attribue à une classe de tables modulo les masques affines le poids de ses fonctions intérieures distinctes dans Eₘ, divisé par |Eₘ|. Tout test limité à des adresses affinement indépendantes a un avantage nul. Écrivons Δ_T(s) et Δ_Q(s) pour les écarts maximaux de probabilité d’acceptation, en valeur absolue, pour un DAG général B₂ d’au plus s portes de table ou de quotient. Alors Δ_T(s)≤Δ_Q(s) et Δ_Q(s)≤Δ_T(s+2N−n−2). Une valeur favorable des pivots se fixe par moyenne. Dans l’autre sens, deux XOR par adresse hors pivots et jusqu’à n XOR pour les pentes suffisent. À budget nul, la seconde inégalité sans surcoût est fausse. [Preuve détaillée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md) · [Contrôle des fils de sortie](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

**Deux lois jouets, une même règle optimale.** À n=3, accepter si le coefficient cubique est nul et si au plus un coefficient quadratique vaut 1 donne exactement les classes de masse supérieure à la masse uniforme. Un circuit de 16 portes atteint donc le maximum sur tous les tests, y compris sous le budget de 24 portes. Il accepte 64 tables sur 256. Avec m=1 il accepte les 608 tirages masqués, soit un avantage de 3/4. Avec m=2 il en accepte 1 024 sur 2 432, soit un avantage de 13/76. À n=3, aucun choix des paramètres autorisés ne satisfait a≥n+1. [Rejeu des deux circuits et des 256 sorties](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md) · [Confrontation des trois explorations](../../../laboratoire/01_PROBLEM/cycle-0009/confrontation.md)

**Une longueur admissible qui échoue.** Pour c=1, β=1/4, n=44, les seuils donnent a=46, b=2048, m=1. La parité d’un plan de quatre adresses vaut 1 pour huit des 9 550 tables de base et pour la moitié des tables uniformes. Trois XOR donnent un avantage de 4 767/9 550. Sur un cube de huit adresses, sept XOR donnent 1/2, car tout tirage masqué a degré au plus deux. Le premier test est un bit de syndrome directement accessible, alors qu’un test de table sans aucune porte a toujours un avantage nul. Les deux témoins réfutent l’exigence à chaque longueur admissible. Une réfutation de C-066 demanderait de couvrir toutes les longueurs admissibles après un rang, pour le même couple c,β. [Objection du contradicteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0009.md) · [Dénombrement reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

**Obligation asymptotique.** Pour chaque couple fixé, le support de la loi masquée est dans Eₐ et sa masse uniforme tend vers zéro. La variation totale tend donc vers un, y compris sur le quotient. Majorer l’avantage par 1/4 exige de contrôler tous les tests de taille nN simultanément, à des longueurs arbitrairement grandes. Si cette implication aboutissait, elle donnerait plus de N log₂ N portes pour Gap-MCSP aux longueurs retenues. La prémisse de magnification exige un même ε>0 au seuil N^(1+ε). [Lemme gelé](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md) · [Audit indépendant](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009-audit.md) · [Théorème 1.4 d’Oliveira, Pich et Santhanam](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

## Liaisons

- précise : [[1 - Fiches de fond/36-distinction-tables-masquees-gap-mcsp|Des tables faciles masquées peuvent-elles tromper un circuit à N log₂ N portes ?]] (précise, par le coût du quotient, les deux maxima sous budget et un contre-exemple à une longueur admissible, l’analyse de)
- précise : [[1 - Fiches de fond/25-promesse-magnification|À quel seuil une table devient-elle un cas NON de Gap-MCSP ?]] (isole l’écart entre le budget N log₂ N et le seuil requis par)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/38-quotient-et-tests-tables-masquees.md`](../../../fiches/38-quotient-et-tests-tables-masquees.md)
