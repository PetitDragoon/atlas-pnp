---
aliases:
  - "Blocage · Peut-on grouper les requêtes booléennes du rejeu de VP ≠ VNP pour presque rien ?"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md"
---

# Blocage · Peut-on grouper les requêtes booléennes du rejeu de VP ≠ VNP pour presque rien ?

Statut — Antériorité ciblée, pas un cycle. Recherche par un bibliothécaire (Claude Opus 5.5) dans toutes les branches, pages HTML, puis lecture complète de Hrubeš 2016 (PDF téléchargé avec l'accord de l'auteur du carnet). Verdict : l'ingrédient manquant du cycle 88 n'a de prise dans aucune source lue. Le cadre qui le ramène à une inclusion de classes est une `[Inférence]`, non démontrée.
Relevé — 2026-12-08  
Mots-clés — Mission Floki, route « Importer une séparation algébrique », suite du cycle 88, traitement par lots, batch evaluation, Uhlig, Williams, Merlin–Arthur, méthode polynomiale, évaluation multipoint, somme directe, multilinéarisation, Hrubeš, représentant multilinéaire, degré d'un représentant, comptage modulo p, partie set-multilinéaire, extraction de coefficients  
Concepts — borne, transfert, meta

## Questions et réponses

**Peut-on évaluer un même circuit en beaucoup de points pour presque rien par point, comme le fait le rejeu d'OpenAI ?** Seulement si le circuit a un petit degré, peu de monômes ou une structure particulière. Le résultat le plus général, Williams 2016b, facture lui aussi « le degré par requête ». Pour un circuit booléen quelconque, dont le degré peut être énorme, aucune source ne fait mieux qu'une évaluation complète par point.

**Le théorème de Hrubeš sur la multilinéarisation bloque-t-il cette voie ?** Non, à aucune échelle. Sa dureté porte sur le seul représentant multilinéaire, alors que ses fonctions dures ont de petits représentants de degré O(N), qui se rejouent au coût du degré. Sa réduction perd un carré (N ≈ m²) : à l'échelle du rejeu, elle ne dépasse jamais la tolérance poly(M).

**Que reste-t-il à trouver ?** Pour tout circuit de taille M sur 2n bits, un représentant quelconque de degré Õ(n) et de taille poly(M). En termes de classes, l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M) `[Inférence]`. Aucune source lue ne la traite, ni dans un sens ni dans l'autre.

## En mots simples

Le navire d'OpenAI paie chaque question au tirant d'eau, c'est-à-dire au degré n. Pour accoster sur l'île des bits, il faudrait payer chaque question booléenne aussi peu. Le bibliothécaire a fait le tour des ports qui groupent les passages. Tous font payer le tirant d'eau, ou le nombre de marchandises, ou exigent un navire de forme spéciale. Un seul port groupe vraiment gratuitement (Uhlig), mais seulement pour les navires les plus gros qui existent.

Le récif qu'on croyait sur la route, Hrubeš, n'en est pas un : il ne bloque que les navires parfaitement multilinéaires, et il est trop loin pour gêner à cette échelle.

## Ce qui manquait

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes (le rejeu d'OpenAI (l. 165–167, 854–866) : une requête coûte la longueur d'**un** chemin de comptage, Õ(n))
- **Sphère d'accueil** — évaluation groupée et complexité amortie (Uhlig 1974 et 1992, Williams 2014b et 2016b, Kedlaya–Umans, Potechin, Robere–Zuiddam), multilinéarisation (Hrubeš 2016)
- **Outil cherché** — I1 : r évaluations booléennes d'un circuit quelconque de taille M pour Õ(r·n) dans un modèle de comptage modulo p avec conseil
- **Ce que donnent les sources** — Uhlig : r copies au prix d'une, mais seulement pour les fonctions de taille de pire cas 2^N/N, à partir de la table de vérité. Williams 2016b : vérification en Õ(K·max(d, n) + s), donc le degré par point, dans un protocole Merlin–Arthur qui ne se transporte pas en comptage exact. Méthode polynomiale et Kedlaya–Umans : le nombre de monômes. Potechin et Robere–Zuiddam : O(n) par point, mais pour 2^(2ⁿ) copies.
- **Cadre** `[Inférence]` — Un chemin de comptage de longueur T lit au plus T bits. Le nombre de chemins acceptants modulo p est donc un représentant de degré ≤ T. I1 revient à demander, pour tout circuit de taille M, un représentant de degré Õ(n) et de taille poly(M).
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (ici : aucune borne n'est visée. Le cadre ne fait que reformuler l'ingrédient.)

## Résultat

| Question | Réponse | Statut |
|---|---|---|
| I1, grouper les requêtes | aucune prise dans les branches lues | antériorité, `[lu]` ou `[lu par extraits]` selon la source |
| Hrubeš face à I1 | aucune obstruction, à aucune échelle | `[lu]` (version ECCC) |
| Hrubeš face à I2, à l'échelle du rejeu | non : perte en carré, borne ≲ M ≤ poly(M) ; sa version sans carré redonne la circularité du cycle 88 | calcul sur des énoncés lus |
| Par où passe Hrubeš | composante de plus haut degré (corollaire 2) ; transformation x ↦ x/(1+x), puis tranche de poids r de Σ_v f(v)x^v (théorème 1) ; jamais la partie set-multilinéaire | `[lu]` |
| Bürgisser 2024, proposition 3.1 | elle établit la clôture de VNP ; la non-clôture de VP vient de l'exemple qui suit, par extraction selon des variables auxiliaires | `[lu]` ; fiche du 6 décembre corrigée |
| Q4 (C-497) | non tranchée ; piste : chercher un analogue en blocs binaires de l'extraction liée de l'esquisse du corollaire 2 de Hrubeš | `[Inférence]` |
| C-496 (Frobenius) | gagne en intérêt : sa classe contiendrait des fonctions dont le représentant multilinéaire est VNP-difficile | `[Inférence]` |

## Ce que le carnet savait déjà

Requêtes du bibliothécaire, par les mots et par le sens, sur le traitement par lots, la multilinéarisation et l'extraction set-multilinéaire. Elles ont rendu :
- [[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|la fiche du cycle 88]] ;
- [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|le blocage du 6 décembre]] ;
- [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|le blocage de la partie multilinéaire]] ;
- la méthode polynomiale et la résolution de Williams, du 1er décembre.

Aucune fiche ne traitait le traitement par lots face au rejeu. Le détail est dans le dossier.

## Conditions de réexamen

- Une source qui donne, pour tout circuit de taille M, un représentant de degré Õ(n) et de taille poly(M), ou qui réfute l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M).
- Un protocole d'évaluation groupée exact (sans hasard) au coût du degré, pour des circuits de degré non borné.

## Pièces

[Dossier d'antériorité, avec la suite sur Hrubeš](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-08/ingredient.md) · PDF de Hrubeš dans `bibliotheque/04-circuits-arithmetiques/` (hors git) · notices dans `memoire/bibliographie-a-integrer/2026-12-08-route-algebrique-ingredient.csv`

Références : Hrubeš 2016, Uhlig 1992, Williams 2016b (CCC, arXiv:1601.04743), Bürgisser 2024, Valiant 2006.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit|La branche de rejeu de VP ≠ VNP ne lit le circuit qu'une fois, en structure, et ne s'applique pas aux circuits justes seulement sur le cube (cycle 88)]] (précise l'ingrédient manquant : aucun traitement par lots connu n'évalue un circuit booléen quelconque sous le coût du degré par requête)
- prolonge : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (prolonge le cadrage : Hrubeš ne fait obstacle à aucune échelle du rejeu, et le blocage devient l'inclusion SIZE(M) ⊆ ⊕_pTIME(Õ(n))/poly(M))
- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (précise que la dureté de la multilinéarisation chez Hrubeš tient à la multilinéarité, non au degré)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ?]] (s'appuie sur la vérification groupée de Williams 2016, qui facture le degré par requête)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md`](../../../fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md)
