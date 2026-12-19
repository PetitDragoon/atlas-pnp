---
aliases:
  - "Résolution · Pourquoi un circuit peu profond s’effondre-t-il quand on fixe au hasard la plupart de ses entrées, et comment le prouver par un simple comptage ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md"
---

# Résolution · Pourquoi un circuit peu profond s’effondre-t-il quand on fixe au hasard la plupart de ses entrées, et comment le prouver par un simple comptage ?

Statut — Résultat publié (Håstad, STOC 1986 ; nouvelle preuve de Razborov, 1993, dans un volume d’arithmétique bornée ; exposé de Beame, manuscrit de 1994). Preuve par codage lue dans Arora et Barak (brouillon de 2007, § 13.1) et Jukna 2012 (§ 12.2), usages en complexité des preuves lus dans Krajíček 2019 (§ 14.2 et 15.7), par extraction de texte, le 3 décembre 2026 ; articles originaux non lus, notes de Thapen lues par leur résumé.  
Relevé — 2026-12-03  
Mots-clés — lemme de commutation, switching lemma, Håstad, restrictions aléatoires, DNF, CNF, arbre de décision, parité, AC⁰, profondeur constante, Razborov, Beame, codage injectif, argument de compression, principe des tiroirs, Frege de profondeur bornée, Ajtai, probabilités, combinatoire, compter les mauvais cas en les encodant  
Concepts — transfert, borne, restriction, comptage, compression, barriere

## Questions et réponses

**Comment montrer qu’un circuit de profondeur bornée ne peut pas calculer la parité, alors qu’on ne sait rien de la façon dont il est câblé ?** On fixe au hasard la plupart des entrées. Une formule en OU de petits ET devient alors, presque sûrement, une formule en ET de petits OU, si bien que deux couches fusionnent et que la profondeur baisse d’un cran. En répétant, le circuit devient constant alors que quelques entrées restent libres. La parité, elle, ne devient jamais constante tant qu’une entrée reste libre.

**Que dit le lemme de commutation de Håstad, et que change la preuve de Razborov ?** Si f est une k-DNF et ρ fixe au hasard t des n variables, la probabilité que f restreinte ne soit pas une s-CNF est au plus de l’ordre de ((n − t)k¹⁰/n)^{s/2} (Arora et Barak, lemme 13.2). Håstad le prouvait par des probabilités conditionnelles ; Razborov le prouve en encodant chaque mauvaise restriction, de façon injective, par une restriction qui fixe s variables de plus et quelques bits, puis en comparant les cardinaux (Arora et Barak, p. 237–239 ; Jukna, p. 344).

**Quand la méthode échoue-t-elle ?** Quand une porte ne se simplifie pas sous restriction : une porte modulo 2 reste une parité sur les variables libres, d’où la nécessité d’une autre méthode pour AC⁰[p]. La borne obtenue est aussi « naturelle » au sens de Razborov et Rudich (Arora et Barak, exemple 22.5) : elle ne peut pas, sous hypothèse cryptographique, s’étendre aux circuits généraux.

## En mots simples

On veut prouver qu’un circuit très peu profond ne sait pas dire si le nombre de uns est pair. On ne connaît pas le circuit, mais on peut fixer au hasard la valeur de la plupart des entrées. Un circuit peu profond se simplifie alors à grande vitesse, jusqu’à donner toujours la même réponse, tandis que la parité dépend encore des entrées laissées libres. Toute la difficulté est de montrer que la simplification réussit presque toujours. Plutôt que de calculer des probabilités, on peut compter les cas d’échec : chacun se laisse décrire par un cas plus simple et une courte étiquette, et il y a peu de telles descriptions.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — complexité et algorithmes (circuits de profondeur constante)
- **Transformation** — remplacer la question « ce circuit-ci calcule-t-il la parité ? » par la loi d’un circuit restreint au hasard ; puis, chez Razborov, remplacer le calcul de la probabilité d’échec par le comptage des restrictions qui échouent, via un codage injectif dans un ensemble plus petit
- **Sphère d’accueil** — probabilités (restrictions aléatoires), combinatoire et graphes (comptage par injection), information (codage d’un objet par une description courte)
- **Outil** — le lemme de commutation ; dans la preuve de Razborov, le « principe de codage » : si l’on sait retrouver chaque élément de A à partir de son code dans un ensemble B connu d’avance comme petit, alors |A| ≤ |B| (Jukna, p. 344) — ancrage : « encodant chaque mauvaise restriction, de façon injective, par une restriction qui fixe s variables de plus et quelques bits »
- **Hypothèse qui rend l’outil applicable** — les termes de la DNF ont au plus k littéraux et sont pris dans un ordre fixé ; la restriction laisse libres beaucoup moins de variables qu’elle n’en fixe, si bien qu’une restriction qui fixe s variables de plus est beaucoup plus rare (Arora et Barak, p. 237) — ancrage : « Une formule en OU de petits ET devient alors, presque sûrement, une formule en ET de petits OU »
- **Forme d’obstacle levé** — il fallait montrer qu’une simplification au hasard réussit presque toujours, alors qu’on ne savait suivre que des probabilités conditionnelles délicates ; on compte à la place les échecs en les encodant de façon injective — ancrage : « Plutôt que de calculer des probabilités, on peut compter les cas d’échec »
- **Ce que l’outil ne donne pas** — rien pour les portes modulaires, à seuil ou de profondeur non bornée ; une borne en 2^{n^{Ω(1/d)}} qui s’effondre quand la profondeur atteint log n ; et, la propriété étant naturelle, aucune extension aux circuits généraux sous l’hypothèse des générateurs pseudo-aléatoires
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : soumis (Arora et Barak, brouillon, exemple 22.5, p. 439 : la propriété « aucune restriction de n − n^ε variables ne rend f constante » est P-naturelle et même AC⁰-naturelle ; affirmé par les auteurs du manuel) ; algébrisation : non analysé

## Comment la preuve marche

D’après Arora et Barak (brouillon du 8 janvier 2007, § 13.1, p. 235–239) et Jukna (2012, § 12.1–12.2, p. 341 et 344) :

1. Mise en forme du circuit (p. 236) : arbre, négations en entrée, ET et OU alternés, ET de degré entrant 1 en bas.
2. À chaque étape, on fixe au hasard tous les bits libres sauf √nᵢ. Par le lemme, chaque OU de petits ET devient un ET de petits OU avec forte probabilité ; il fusionne avec la couche du dessus et la profondeur baisse de un. La borne de l’union sur les portes conclut (p. 236–237).
3. Après d − 2 étapes, il reste une k-CNF ou une k-DNF, qu’une dernière restriction rend constante avec probabilité au moins 2^{−k}, alors que la parité ne l’est jamais sur une restriction qui laisse une variable libre (p. 237).
4. Preuve de Razborov du lemme (p. 237–239). Soit ρ une mauvaise restriction : f restreinte n’est pas une s-CNF. Cas simple : on prend les s premières variables libres x₁, …, x_s, chacune dans un terme de valeur indéterminée, et l’on fixe chacune à la valeur qui rend son terme vrai. On obtient τ, qui fixe t + s variables.
5. Décodage : dans τ, le premier terme vrai est le terme de x₁ ; une chaîne wᵢ de {0, 1, ?}^k dit comment défaire chaque réglage. Donc ρ se retrouve à partir de τ et de w₁, …, w_s : l’application ρ ↦ (τ, w) est injective, à valeurs dans un ensemble de taille au plus |R_{t+s}|·3^{2ks}.
6. Comme t > n/2, |R_{t+s}| est plus petit que |R_t| d’un facteur de l’ordre de ((n − t)/n)^s, d’où la borne. Arora et Barak résument : « The original proof was more complicated; this one is due to Razborov » (p. 237).
7. Jukna présente le même argument sur une t-CNF, avec des codes de taille au plus (2t)^s (p. 344).

## Travaux antérieurs employés

Liste établie d’après Arora et Barak (§ 13.1), Jukna (§ 12.1–12.2 et bibliographie), Krajíček 2019 (§ 14.6 et 15.7), l’article encyclopédique sur le lemme et le résumé des notes de Thapen ; articles originaux non lus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Subbotovskaïa | 1961 | Inaugure les restrictions aléatoires sur les formules (Wigderson 2019, p. 66). | à verser |
| Furst, Saxe et Sipser ; Ajtai | 1981–1984 ; 1983 | Redécouvrent les restrictions pour la profondeur constante et obtiennent une borne superpolynomiale pour la parité (Arora et Barak, théorème 13.1 ; Wigderson 2019, p. 66, note 7). | à verser |
| Håstad, *Almost optimal lower bounds for small depth circuits* | 1986 ; 1989 | Énonce et prouve le lemme par probabilités conditionnelles ; borne exponentielle (Krajíček 2019, lemmes 14.2.2–14.2.3, réf. [222]). | cette fiche |
| Razborov, *An equivalence between second order bounded domain bounded arithmetic and first order bounded arithmetic* | 1993 | Contient la preuve par codage (attribution de l’article encyclopédique ; Arora et Barak la donnent sans référence). | cette fiche |
| Beame, *A switching lemma primer* | 1994 | Expose des preuves simplifiées et leurs usages en circuits et en preuves (Wigderson 2019, p. 66, note 7). | à verser |
| Thapen, *Notes on switching lemmas* | 2009, 2022 | Bâtit sur la version de Beame de la preuve de Razborov, y compris pour une loi adaptée au principe des tiroirs (résumé arXiv). | à verser |

## Ce qui avait échoué avant

- Les arguments à la main sur les formules de profondeur deux (tables de Karnaugh) ne passaient pas à la profondeur trois (Arora et Barak, p. 236) : tentative arrêtée.
- Furst, Saxe, Sipser et Ajtai obtenaient une borne superpolynomiale, non exponentielle : le lemme de Håstad a fourni la quasi-optimalité (titre de son article).
- La preuve originale par probabilités conditionnelles fonctionnait, mais Arora et Barak la jugent « plus compliquée » ; la preuve par codage la remplace dans les exposés (p. 237).

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte, démontré : les lemmes de Håstad servent tels quels à Krajíček (1994) pour séparer les profondeurs des systèmes de preuve LK_{d+1/2} (Krajíček 2019, lemmes 14.2.2, 14.2.3 et théorème 14.3.1, p. 299–300).
- Se transporte, démontré : des variantes du lemme pour des restrictions adaptées au principe des tiroirs donnent les bornes exponentielles pour Frege de profondeur bornée, par Krajíček, Pudlák et Woods et par Pitassi, Beame et Impagliazzo, annoncées ensemble en 1992 (Krajíček 2019, p. 334), après la borne superpolynomiale d’Ajtai (1988). Les notes de Thapen bâtissent leur preuve pour cette loi sur la version de Beame de la preuve de Razborov `[résumé seulement]`.
- Se transporte `[Inférence]` : le codage injectif est l’ingrédient que le catalogue transportable range parmi « ce qui passe » ; il ne demande ni indépendance entre événements, ni formule close pour une probabilité, ce qui le rend plus facile à adapter à une loi de restrictions non produit, comme celle des tiroirs.
- Motivation de Razborov : le catalogue dit qu’il voulait une preuve formalisable en arithmétique bornée. Le volume où la preuve paraît est consacré à l’arithmétique bornée, ce qui est compatible `[Inférence]`, mais la motivation n’a été lue dans aucune source `[de mémoire]`.
- Ne se transporte pas : les portes qui ne se simplifient pas sous restriction (portes modulaires, à seuil) ; et la profondeur non bornée. Krajíček note que même un exposant δ = ω(1/d) pour Frege de profondeur d n’est pas connu, alors qu’il donnerait une borne superpolynomiale pour Frege (p. 335).

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon du 8 janvier 2007, § 13.1, théorème 13.1, lemme 13.2, p. 235–239 ; § 22.2, exemple 22.5, p. 439 `[lu]` (extraction de texte).
- S. Jukna, *Boolean Function Complexity*, Springer, 2012, p. 341 et 344 (p. 342–343 absentes de l’extraction) `[lu]`.
- J. Krajíček, *Proof Complexity*, 2019, § 14.2, p. 298–300 ; § 14.6, p. 304 ; § 15.7, p. 334–335 ; § 9.5, p. 196 `[lu]`.
- A. Wigderson, *Mathematics and Computation*, 2019, § 5.2, p. 66 et note 7 `[lu]`.
- Article « Switching lemma », Wikipédia en anglais, consulté le 3 décembre 2026 `[résumé seulement]` (attribution de la preuve de 1993 à Razborov et de 1994 à Beame).
- N. Thapen, « Notes on switching lemmas », [arXiv 2202.05651](https://arxiv.org/abs/2202.05651) `[résumé seulement]`.
- Håstad 1986 ; Razborov 1993 ; Beame 1994 `[résumé seulement]`, par les sources ci-dessus.
- Catalogue : [preuves transportables, cas 7](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md).

## Ce que le carnet savait déjà

- `memoire.py mots "lemme de commutation Håstad"` et `mots "switching lemma"` : aucune fiche pertinente (les correspondances portent sur la commutation d’opérateurs) ; la fiche de veille [[2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites|pequalnp, circuits, coupures et parités]] mentionne seulement les restrictions. `memoire.py mots "parité profondeur constante"` : famille 274, famille 112 (circuits OU–ET–OU), [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]].
- `mots_sens.py`, question « un circuit de profondeur constante se simplifie sous une restriction aléatoire ? » : [[1 - Fiches de fond/06-williams|fiche 06]], [[1 - Fiches de fond/05-circuits|fiche 05]], [[2 - Constatations du laboratoire/2026-12-01-resolution-maexp-hors-de-ppoly|MA_EXP]], [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|Williams]], familles 274 et 112.
- Lues en entier : [[1 - Fiches de fond/05-circuits|fiche 05]] (élimination de portes par restrictions, autre usage des restrictions), [[1 - Fiches de fond/03-preuves-naturelles|fiche 03]] ; en partie : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|prouver une absence]] (table « Restriction et adversaire », exemple de la parité, renvoi à la famille 112).
- Bilan : le carnet nommait la parité hors de la profondeur bornée comme exemple, sans fiche, et ne connaissait ni le lemme de Håstad ni la preuve par codage.

## Liaisons

- éclaire : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (illustre par la propriété naturelle qu'en tirent Arora et Barak la barrière de)
- compare : [[1 - Fiches de fond/05-circuits|Combien de portes faut-il à une fonction explicite ?]] (rapproche la simplification aléatoire en profondeur bornée de l'élimination de portes contre un disperseur affine dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md`](../../../fiches/2026-12-03-resolution-lemme-de-commutation-par-codage.md)
