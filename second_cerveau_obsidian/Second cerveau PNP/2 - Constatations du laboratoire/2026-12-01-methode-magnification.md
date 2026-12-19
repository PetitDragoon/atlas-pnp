---
aliases:
  - "Méthode · Comment une borne inférieure à peine supérieure au linéaire pourrait-elle entraîner une séparation forte de classes ?"
origine: "laboratoire"
releve: "2026-12-01"
source: "fiches/2026-12-01-methode-magnification.md"
---

# Méthode · Comment une borne inférieure à peine supérieure au linéaire pourrait-elle entraîner une séparation forte de classes ?

Statut — Fiche de méthode du 1er décembre 2026, d’après la [[1 - Fiches de fond/07-magnification|fiche 07]], la [[4 - Dépôts extérieurs/veille-barriere-localite|veille sur la barrière de localité]] et la notice 5 de la carte des barrières (résumés d’Oliveira et Santhanam 2018 et de Chen et al. 2020 lus par le bibliothécaire). Aucun article relu pour cette fiche.  
Relevé — 2026-12-01  
Mots-clés — magnification de la difficulté, MCSP, Gap-MCSP, MKtP, Vertex Cover, langues creuses, borne presque linéaire, NP ⊄ P/poly, barrière de localité, portes-oracles de faible arité, réduction, une borne faible devient forte  
Concepts — transfert, borne, barriere, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses

**Comment une borne inférieure à peine supérieure au linéaire, pour un problème bien choisi, pourrait-elle entraîner une séparation forte entre classes ?** Pour certains problèmes, une borne faible contre des circuits presque linéaires se propage : si le problème avait des circuits un peu plus petits que prévu, une construction de compression en tirerait des circuits trop petits pour un problème plus dur. La borne faible implique alors NP ⊄ P/poly. C’est le problème choisi, et non la technique, qui porte l’amplification.

**Que montrent Oliveira, Pich, Santhanam et leurs successeurs ?** Pour Gap-MCSP sur des tables de N = 2ⁿ bits, exclure des circuits de taille N^(1+ε) aux seuils 2^(βn)/(cn) et 2^(βn) suffirait à obtenir NP ⊄ P/poly (théorème 1.4 de la version de 2021). Des résultats analogues valent pour MKtP, pour Vertex Cover à petit paramètre contre AC⁰ et pour toute langue de NP assez creuse. Chen et coauteurs écrivent que certaines instanciations échappent aux preuves naturelles.

**Pourquoi les techniques connues n’en profitent-elles pas ?** À cause de la barrière de localité, qui est démontrée : les problèmes magnifiables ont déjà de petits circuits munis de portes-oracles de faible arité, et les techniques de bornes inférieures connues restent valides en présence de telles portes. Elles contrediraient donc une borne supérieure connue.

## En mots simples

On dispose d’un amplificateur : pour certains problèmes, il suffirait de prouver une difficulté minuscule pour obtenir une difficulté énorme. La difficulté minuscule paraît à portée des méthodes existantes, qui savent déjà prouver des bornes de cette taille pour d’autres problèmes. Pourtant, ces méthodes échouent sur les problèmes amplifiables. Ces problèmes deviennent faciles dès qu’on autorise de petites boîtes qui lisent peu d’entrées, et les méthodes connues ne voient pas la différence entre un circuit avec ou sans ces boîtes. L’amplificateur demande donc un argument qui sache faire cette différence.

## Ce qui a débloqué

- **Familles** — réduction
- **Sphère d’accueil** — complexité et algorithmes (bornes presque linéaires pour un problème précis)

| Problème | Sphère de départ | Sphère d’accueil | Fiche |
|---|---|---|---|
| NP ⊄ P/poly à partir d’une borne N^(1+ε) pour Gap-MCSP (Oliveira, Pich, Santhanam) | complexité et algorithmes | complexité et algorithmes | [[1 - Fiches de fond/07-magnification\|fiche 07]] |
| Vertex Cover à paramètre (log n)^c contre AC⁰ de taille m^(1+ε) (Oliveira et Santhanam 2018) | complexité et algorithmes | complexité et algorithmes | notice 5 de la carte |
| Toute langue de NP assez creuse (Chen, Jin, Williams 2019) | complexité et algorithmes | complexité et algorithmes | notice 5 de la carte |

- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : échappe (Oliveira et Santhanam 2018, résumé ; Chen et al., ITCS 2020, résumé : « certaines instanciations » ; affirmé par les auteurs) ; algébrisation : non analysé

## Fonctionnement

1. Choisir un problème dont une borne faible implique une borne forte (MCSP et ses variantes, problèmes paramétrés, langues creuses).
2. Prouver le théorème d’amplification : une borne N^(1+ε) contre une classe de circuits donne NP ⊄ P/poly ou NP sans formules polynomiales.
3. Il reste à prouver la borne faible elle-même, inconditionnellement. C’est là que la méthode s’arrête aujourd’hui.

## Hypothèses

- Le problème doit avoir une structure de compression qui permet l’amplification.
- La borne faible doit viser exactement les seuils et la classe de circuits du théorème d’amplification ; une borne presque linéaire pour un autre problème ne suffit pas, car les réductions ne conservent pas les bornes faibles.

## Échecs connus et barrières

- **Barrière de localité, démontrée** (Chen et coauteurs) : les problèmes magnifiables admettent de petits circuits à portes-oracles de faible arité, et les techniques connues survivent à ces portes. Une borne faible prouvée par ces techniques contredirait une borne supérieure connue. C’est une impossibilité démontrée pour cette famille de techniques, pas pour la magnification elle-même.
- La veille du carnet distingue l’accès aux valeurs brutes de l’accès à des parités : une porte de faible arité peut lire peu de fils portant chacun la parité de milliers de bits.

## Variantes et combinaisons

- Se combine avec la métacomplexité (MCSP) et avec les tentatives de bornes par algorithmes (voir la [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|résolution de Williams]]).

## Sources

- I. Oliveira, J. Pich, R. Santhanam, *Theory of Computing* 2021, théorème 1.4 `[lu]` par la [[1 - Fiches de fond/07-magnification|fiche 07]].
- I. Oliveira et R. Santhanam, FOCS 2018 (ECCC TR18-139) ; L. Chen et coauteurs, ITCS 2020 ; L. Chen, C. Jin, R. Williams, FOCS 2019 `[résumé seulement]`, par la carte.
- Veille du carnet : [[4 - Dépôts extérieurs/veille-barriere-localite|barrière de localité]] ; carte de la revue : [transformations et barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md), argument 5.

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (s’appuie sur l’implication exacte et l’obstacle de)
- s'appuie sur : [[4 - Dépôts extérieurs/veille-barriere-localite|Une preuve de borne résiste-t-elle à quelques portes-oracles locales ?]] (s’appuie sur la barrière de localité lue dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-01-methode-magnification.md`](../../../fiches/2026-12-01-methode-magnification.md)
