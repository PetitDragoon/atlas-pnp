---
aliases:
  - "Une sous-table permet-elle de franchir le plafond de C-091 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-gap-mcsp-restriction-entre-longueurs.md"
---

# Une sous-table permet-elle de franchir le plafond de C-091 ?

Statut — Transfert mathématique conditionnel. La borne d’indiscernabilité ordinaire reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, restriction à une face, quotient affine, lecteur, producteur, C-090, C-091, magnification, portes-oracles locales, masque quadratique  
Concepts — borne, modele, transfert, meta, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment obtenir une borne sur le coût d’un calcul portant sur une table courte si l’on sait seulement limiter ce que des circuits peuvent distinguer sur une table plus longue ?** On choisit dans la grande table une face où le circuit court peut lire directement tous ses bits. Sur cette face, le modèle uniforme reste uniforme, et le modèle masqué respecte le petit seuil de taille. Une borne d’indiscernabilité pour les circuits ordinaires sur la grande table imposerait alors une borne de taille au circuit court.

**Pourquoi fixer deux coordonnées extérieures à un dans la restriction du quotient affine ?** La face évite ainsi tous les pivots. Le séparateur lit directement les fils du quotient, et le coût du producteur restreint avec sa partie quadratique entre dans la promesse courte pour les grandes longueurs.

**Quelle prémisse manque pour déduire une séparation de classes ?** Il faut borner l’avantage des lecteurs ordinaires sur le quotient long à des longueurs arbitrairement grandes, pour chaque petit exposant fixé à l’avance. La fiche donne un test qui distingue les lois avec une porte-oracle, hors du modèle ordinaire visé.

## En mots simples

Un calcul sait distinguer deux sortes de tables courtes et l’on voudrait s’en servir pour lire une table plus grande. On choisit des positions que le calcul peut lire directement, sans ajouter de porte. Si les bits de la grande table sont indépendants et équitables, les bits choisis le sont aussi. Dans l’autre cas étudié, la petite table obtenue respecte toujours le budget annoncé. Un calcul court qui séparerait ces cas donnerait donc un test sur la grande table, mais il reste à prouver que les circuits ordinaires ne peuvent pas réussir ce test avec l’avantage requis.

## Ce qui a débloqué

- **Familles** — réduction, transformation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Changer la longueur de la table en lisant une face hors des pivots du quotient affine, à coût de lecture inchangé.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Choisir une face hors pivots pour brancher le séparateur directement sur les bits du quotient. — ancrage : « Fixer deux coordonnées extérieures à 1 écarte tous les pivots. Le séparateur court lit alors directement K=2ᵏ fils du quotient. »
- **Hypothèse qui rend l’outil applicable** — À grande longueur, le seuil de taille court doit couvrir le coût du producteur restreint et du masque quadratique. — ancrage : « Sous la loi masquée η, le producteur restreint et la quadratique coûtent ensemble au plus m+2 binom(k,2)+k+1 portes. Pour n assez grand, le seuil de la promesse courte à β couvre ce coût. »
- **Forme d’obstacle levé** — Montrer qu’un séparateur trop petit sur la face donnerait un lecteur à fort avantage sur la table longue. — ancrage : « Tout séparateur court d’au plus n2ⁿ portes impose donc Rₙ≥1−|E_{b_k}|/2ᴷ. »
- **Ce que l’outil ne donne pas** — La preuve transfère une borne d’indiscernabilité des lecteurs ordinaires. Cette borne demeure ouverte, et un test avec une porte-oracle distingue les lois.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

À longueur fixée, un séparateur de taille s donne un lecteur du quotient d’au plus s portes, avec un avantage au moins égal à 1−|E_b|/2ᴺ. La limite nN intervient quand on applique la borne numérique de C-090 aux tests du quotient. [Preuve de C-091, dernière ligne](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md)

Sur une table de n variables au paramètre β/2, lisons une face à k=⌈n/2⌉ variables. Fixer deux coordonnées extérieures à 1 écarte tous les pivots. Le séparateur court lit alors directement K=2ᵏ fils du quotient. Sous la loi uniforme, ces K bits sont équitables indépendants. Sous la loi masquée η, le producteur restreint et la quadratique coûtent ensemble au plus m+2 binom(k,2)+k+1 portes. Pour n assez grand, le seuil de la promesse courte à β couvre ce coût. Tout séparateur court d’au plus n2ⁿ portes impose donc Rₙ≥1−|E_{b_k}|/2ᴷ. Aux bonnes longueurs de C-090, le coût d’un séparateur doit dépasser (k−1/2)K². Au c universel et à chaque petit β fixé, des bonnes longueurs arbitrairement grandes suffisent. Cela donne conditionnellement un même ε=1 dans le théorème 1.4. [Preuve de CYC-0061](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0061.md) · [Oliveira, Pich et Santhanam, théorème 1.4](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf#page=6)

La restriction et le comptage subsistent avec des oracles extérieurs. À l’application de C-090, le lecteur obtenu sort de la classe des DAG B₂ ordinaires. La ligne MCSP exact de la proposition 63 fournit déjà un séparateur de la promesse avec des portes-oracles locales, au seuil haut constructible. Une porte d’appartenance à un support projeté suffit par ailleurs à distinguer les lois. La première obligation ouverte porte sur Rₙ pour les lecteurs ordinaires, avec γ fixé avant le choix des longueurs et des γ arbitrairement petits. [Chen et al., définition 62 et proposition 63](https://drops.dagstuhl.de/storage/00lipics/lipics-vol151-itcs2020/LIPIcs.ITCS.2020.70/LIPIcs.ITCS.2020.70.pdf#page=48)

Pour tout entier t≥2 fixé, le même câblage avec k=⌈n/t⌉ et γ=β/t laisse au moins 2^(1−t)nK^t portes au lecteur. Sous C-090 complète, à β cible fixé égal à 1/4, le langage total des tables de taille ≤⌊K^(1/4)⌋ serait ainsi un langage de NP hors de P/poly. Le langage est indépendant de t, chaque degré polynomial peut avoir sa propre suite de longueurs. [Corollaire du transfert](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0061.md)

Le cycle a reçu un avis indépendant favorable au niveau 3 sur la preuve conditionnelle. [C-410 · transfert](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-410) · [C-411 · condition sur Rₙ](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-411) · [C-412 · contre-exemple à oracles](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-412) · [C-413 · langage fixe de NP](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-413)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification|Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?]] (précise le plafond à longueur fixée et résout le transfert entre longueurs laissé ouvert dans)
- prolonge : [[1 - Fiches de fond/40-masque-quadratique-du-quotient-affine|Quels circuits distinguent le quotient affine après un masque quadratique ?]] (prolonge le transfert du masque quadratique sur le quotient étudié dans)
- s'appuie sur : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (applique aux seuils restreints le théorème de magnification exposé dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-gap-mcsp-restriction-entre-longueurs.md`](../../../fiches/2026-11-28-gap-mcsp-restriction-entre-longueurs.md)
