---
aliases:
  - "Résolution · Un circuit de profondeur constante muni de compteurs modulo un premier peut-il calculer la parité ou un autre compteur modulaire ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md"
---

# Résolution · Un circuit de profondeur constante muni de compteurs modulo un premier peut-il calculer la parité ou un autre compteur modulaire ?

Statut — Résultat publié (Razborov, *Mathematical Notes* 41, 1987 ; Smolensky, STOC 1987). Preuve lue dans Arora et Barak (brouillon de 2007, § 13.2) et dans Jukna 2012 (§ 12.6), statut face aux preuves naturelles lu dans Arora et Barak (§ 22.2), par extraction de texte, le 3 décembre 2026 ; articles originaux non lus.  
Relevé — 2026-12-03  
Mots-clés — AC⁰[p], ACC⁰, portes modulo, parité, MOD_q, majorité, Razborov, Smolensky, approximation par polynômes de bas degré, corps fini, sous-sommes aléatoires, changement de variables ±1, comptage de dimension, monômes multilinéaires, modules composés, approximation, algébrisation, une porte qu’on ne sait pas simplifier devient un polynôme qu’on sait compter  
Concepts — transfert, borne, comptage, barriere

## Questions et réponses

**Comment montrer qu’un circuit de profondeur bornée, même muni de portes qui comptent modulo 3, ne calcule pas la parité ?** On traduit le circuit en un polynôme de petit degré sur le corps à trois éléments, qui coïncide avec lui sur presque toutes les entrées. Les portes modulo 3 se traduisent exactement ; seules les portes OU et ET coûtent une petite erreur, contrôlée par un tirage aléatoire de sous-sommes. Il reste à voir qu’aucun polynôme de degré de l’ordre de √n ne coïncide avec la parité sur plus d’une fraction fixe des entrées, ce qui se fait en comptant des monômes.

**Que démontrent Razborov et Smolensky avec l’approximation par polynômes de bas degré ?** Razborov (1987) montre que la majorité n’est pas dans AC⁰[2] ; Smolensky (1987) montre que, pour des premiers distincts p et q, MOD_q n’est pas dans AC⁰[p] (Arora et Barak, théorème 13.5 ; Krajíček 2019, théorème 1.4.3). Pour la parité contre AC⁰[3], tout circuit de profondeur d a une taille 2^{Ω(n^{1/2d})} (Jukna, théorème 12.27).

**Quelle hypothèse ne peut-on pas retirer ?** Que le module des portes soit une puissance du premier qui fixe le corps. Avec des portes modulo 6, l’approximation ne marche plus ; la borne contre ACC⁰ est venue d’une autre route, celle de Williams (algorithme SAT plus rapide). Côté preuves, les bornes pour les systèmes de Frege de profondeur bornée avec portes modulo p restent ouvertes (Krajíček 2019, problème 15.6.1).

## En mots simples

On veut montrer qu’un circuit très peu profond, qui sait pourtant compter modulo trois, ne sait pas dire si le nombre de uns est pair. La technique des restrictions aléatoires échoue ici, car fixer des entrées ne simplifie pas un compteur. On change donc d’univers : chaque porte devient un polynôme, et le circuit entier devient un polynôme de petit degré qui se trompe rarement. Dans ce nouvel univers, on sait compter : il y a trop peu de polynômes de petit degré pour imiter la parité sur la plupart des entrées. Le petit circuit est donc impossible.

## Ce qui a débloqué

- **Familles** — approximation, algébrisation
- **Sphère de départ** — complexité et algorithmes (circuits de profondeur constante avec portes modulaires)
- **Transformation** — remplacer chaque porte par un polynôme sur 𝔽_p de petit degré qui coïncide avec elle sur presque toutes les entrées, de sorte que le circuit devienne un polynôme de degré (2ℓ)^d au plus
- **Sphère d’accueil** — algèbre (polynômes multilinéaires sur un corps fini), probabilités (sous-sommes aléatoires et méthode probabiliste)
- **Outil** — approximation d’un OU de k entrées par le OU naïf de ℓ carrés de sous-sommes aléatoires, d’erreur au plus 2^{−ℓ} sur chaque entrée ; puis un argument de dimension : sur l’ensemble G où un polynôme de degré √n coïncide avec la parité, toute fonction s’écrit avec des monômes de degré au plus n/2 + √n, donc 3^{|G|} ≤ 3^{(49/50)·2ⁿ} (Arora et Barak, p. 240–241 ; Jukna, lemmes 12.25 et 12.26) — ancrage : « On traduit le circuit en un polynôme de petit degré sur le corps à trois éléments, qui coïncide avec lui sur presque toutes les entrées. »
- **Hypothèse qui rend l’outil applicable** — la porte modulaire se traduit exactement par un polynôme de degré borné sur le corps choisi (pour p = 3, la somme élevée au carré) ; la fonction cible, après le changement de variables x ↦ 1 − 2x, est un produit de toutes les variables, de degré n, que le corps ne sait pas réduire (Arora et Barak, p. 241) — ancrage : « Les portes modulo 3 se traduisent exactement »
- **Forme d’obstacle levé** — il fallait borner des circuits dont certaines portes ne se simplifient sous aucune restriction, alors qu’on savait seulement simplifier des ET et des OU ; on remplace la simplification par une approximation algébrique où l’on compte des dimensions — ancrage : « technique des restrictions aléatoires échoue ici, car fixer des entrées ne simplifie pas un compteur »
- **Ce que l’outil ne donne pas** — rien pour les modules composés (portes modulo 6) ni pour les portes à seuil ; une borne seulement en 2^{n^{Ω(1/d)}}, qui s’effondre quand la profondeur croît ; aucune borne transportée aux preuves de Frege avec portes modulaires
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : soumis (Arora et Barak, brouillon, exemple 22.6, p. 440 : la preuve n’est pas naturelle telle quelle, mais Razborov et Rudich la « naturalisent » par une propriété de rang calculable dans NC² ; affirmé par les auteurs du manuel, d’après Razborov et Rudich) ; algébrisation : non analysé

## Comment la preuve marche

D’après Arora et Barak (brouillon du 8 janvier 2007, § 13.2, p. 239–241), pour la parité contre AC⁰[3] :

1. Étape 1, par récurrence sur la profondeur h : chaque porte g reçoit un polynôme g̃ sur GF(3) de degré au plus (2ℓ)^h, à valeurs dans {0, 1} sur {0, 1}ⁿ (on élève au carré au besoin). Une négation devient 1 − f̃, sans erreur. Une porte MOD₃ devient (Σ f̃ᵢ)², sans erreur et en doublant le degré.
2. Une porte OU de grand degré entrant ne peut pas devenir un produit : le degré serait multiplié par le degré entrant. On tire ℓ sous-ensembles Sⱼ des entrées et l’on prend le OU naïf des (Σ_{i∈Sⱼ} f̃ᵢ)². Si une entrée vaut 1, une sous-somme aléatoire est non nulle avec probabilité au moins 1/2 ; l’erreur en un point est au plus 2^{−ℓ}, et la méthode probabiliste fixe un bon choix de sous-ensembles (p. 240).
3. Un circuit de taille S et de profondeur d donne un polynôme de degré (2ℓ)^d qui se trompe sur au plus S·2^{−ℓ} des entrées. Avec 2ℓ = n^{1/2d}, le degré vaut √n.
4. Étape 2 : avec yᵢ = 1 + xᵢ (mod 3), la parité devient le produit Π yᵢ sur {−1, 1}ⁿ (p. 241). Sur l’ensemble G où un polynôme g de degré √n coïncide avec ce produit, tout monôme de degré supérieur à n/2 se réécrit comme g fois le monôme complémentaire, de degré au plus n/2 + √n (lemme 13.6).
5. Le nombre de monômes de degré au plus n/2 + √n est au plus (49/50)·2ⁿ par les queues de la loi binomiale ; donc |G| ≤ (49/50)·2ⁿ, et S > 2^{n^{1/2d}/2}/50 (p. 240–241).
6. Généralisation (Smolensky, d’après Jukna, p. 362) : MOD_m n’est pas dans AC⁰[p] pour p premier, sauf si m est une puissance de p.

`[Inférence]` Le comptage de l’étape 5 est le même geste que dans la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]] : comparer une taille d’ensemble à un nombre de monômes de degré borné.

## Travaux antérieurs employés

Liste établie d’après Arora et Barak (§ 13.2 et 22.2), Jukna (§ 12.6) et Krajíček 2019 (p. 29–30 et 329) ; articles originaux non lus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Furst, Saxe et Sipser ; Ajtai | 1981–1984 ; 1983 | Parité hors de AC⁰ : le cas sans portes modulaires que l’on étend (Krajíček 2019, théorème 1.4.3 (i)). | [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage\|lemme de commutation]] |
| Razborov, *Lower bounds on the size of bounded depth networks over a complete basis with logical addition* | 1987 | Invente l’approximation polynomiale et l’applique à la majorité contre AC⁰[2] (Krajíček 2019, p. 30 et 329). | cette fiche |
| Smolensky, *Algebraic methods in the theory of lower bounds for Boolean circuit complexity* | 1987 | Clarifie la méthode et traite MOD_q contre AC⁰[p] (Arora et Barak, p. 239). | cette fiche |
| Principe de la sous-somme aléatoire | — | Une sous-somme aléatoire d’un vecteur non nul est non nulle avec probabilité au moins 1/2 (Arora et Barak, renvoi à l’annexe A). | non versé : lemme élémentaire |
| Razborov et Rudich, *Natural proofs* | 1997 | Montrent que l’argument se « naturalise » (Arora et Barak, exemple 22.6). | [[1 - Fiches de fond/03-preuves-naturelles\|fiche 03]] |
| Williams, *Nonuniform ACC circuit lower bounds* | 2011, 2014 | Contourne l’arrêt aux modules composés par un algorithme SAT. | [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne\|résolution Williams]] |

## Ce qui avait échoué avant

- Les restrictions aléatoires de Furst, Saxe, Sipser, Ajtai et Håstad ne s’appliquent pas à une porte modulaire : fixer une partie de ses entrées laisse un compteur sur les autres `[Inférence]`. Tentative arrêtée sur ce modèle, pas impossibilité.
- Jukna présente le chapitre 12 comme l’œuvre de deux méthodes, la réduction de profondeur par commutation et une version de l’approximation de Razborov (p. 341) : c’est la seconde qui traite les portes modulaires.
- Arora et Barak notent que de bonnes bornes ne sont connues que pour une seule sorte de porte modulaire (p. 239) : les modules composés restent hors de portée de la méthode, échec de méthode et non impossibilité démontrée.

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte : l’approximation d’un OU par des sous-sommes aléatoires sert aussi en complexité des preuves, pour simuler des disjonctions par des polynômes de bas degré (Krajíček 2019, p. 329, qui la qualifie de « simpler part » de la méthode). Krajíček rappelle que l’approximation est « one of two, both due to Razborov » (p. 329), l’autre étant celle des circuits monotones (voir la [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|fiche sur la clique monotone]]).
- Se transporte `[Inférence]` : le comptage de monômes de degré borné, commun avec le *cap set* et Kakeya ; il dépend d’un corps fini de caractéristique fixée.
- Ne se transporte pas : le module premier. Le catalogue transportable range « un module premier » parmi les ingrédients qui ne passent pas ; la méthode ne traite pas MOD₆ (Jukna, p. 362 : « even the case p = 6 remains unclear »).
- Ne se transporte pas, à ce jour : la borne aux preuves. Les systèmes AC⁰[p]-Frege n’ont pas de borne inférieure connue (Krajíček 2019, problème 15.6.1 et p. 334) ; l’espoir de Krajíček de ramener l’indépendance des principes de comptage modulaire à des bornes AC⁰[p] pour MOD_q par l’interpolation a échoué (p. 381).
- Réserve de lecture : Jukna date le résultat de Smolensky de « 1997 » au théorème 12.27 et « GF(2) » au lemme 12.25, deux coquilles probables pour 1987 et GF(3), au vu de sa bibliographie et de son propre texte.

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon du 8 janvier 2007, § 13.2, définitions 13.3–13.4, théorème 13.5, lemme 13.6, p. 239–241 ; § 22.2, exemple 22.6, p. 440 `[lu]` (extraction de texte).
- S. Jukna, *Boolean Function Complexity*, Springer, 2012, p. 341 ; § 12.6, lemmes 12.25–12.26, théorème 12.27, p. 360–362 `[lu]`.
- J. Krajíček, *Proof Complexity*, 2019, théorème 1.4.3, p. 29–30 ; § 15.6, p. 329 et 334 ; § 17.9, p. 381 `[lu]`.
- Razborov 1987 ; Smolensky 1987 ; Razborov et Rudich 1997 `[résumé seulement]`, par les manuels ; références vérifiées dans Crossref le 3 décembre 2026.
- Catalogue : [preuves transportables, cas 6](../../../laboratoire/02_LITERATURE/schema-transportable/jets/00-catalogue-preuves-transportables.md).

## Ce que le carnet savait déjà

- `memoire.py mots "Smolensky polynômes"` : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]] et [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|résolution Williams]], qui citent Razborov–Smolensky « de mémoire » sans fiche. `rg Smolensky fiches/` : les deux mêmes.
- `mots_sens.py`, deux questions (« la parité en profondeur constante avec des portes modulo un premier ? », « approximer un circuit par un polynôme de bas degré sur un corps fini ») : famille 274 (parité et circuits quantiques), [[1 - Fiches de fond/10-parites|fiche 10]], veille sur la localité, fiche 49, méthode polynomiale, [[1 - Fiches de fond/12-vp-vnp|fiche 12]], [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|blocage de la partie multilinéaire]].
- Lues en entier : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], [[1 - Fiches de fond/10-parites|fiche 10]], [[1 - Fiches de fond/03-preuves-naturelles|fiche 03]] ; en partie : la résolution Williams (sections « Ce qui avait échoué avant » et barrières).
- Bilan : la ligne « Razborov et Smolensky » du tableau de la méthode polynomiale (« de mémoire, pas encore de fiche ») trouve ici sa fiche ; l’affirmation de mémoire « l’approximation s’arrête aux modules composés » est confirmée par Jukna (p. 362) et Arora et Barak (p. 239).

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?]] (complète, par une lecture des sources, la ligne Razborov–Smolensky restée de mémoire dans)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-williams-un-algorithme-donne-une-borne|Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu’une fonction exige de grands circuits ?]] (relie l'arrêt de l'approximation polynomiale aux modules composés à son contournement par un algorithme SAT dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang|Résolution · Un ensemble sans progression arithmétique de trois termes est-il exponentiellement plus petit que l’espace 𝔽₃ⁿ ?]] (rapproche le comptage de monômes de petit degré sur un corps fini de celui de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|Résolution · Pourquoi un circuit peu profond s’effondre-t-il quand on fixe au hasard la plupart de ses entrées, et comment le prouver par un simple comptage ?]] (étend aux portes modulo un premier, là où les restrictions échouent, la parité hors de AC⁰ obtenue par)
- éclaire : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (illustre par une preuve naturalisée après coup la barrière de)
- précise : [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-vue-comme-un-permanent-creux|Résolution · Peut-on calculer le permanent d’une matrice creuse, et donc compter les solutions d’une 3-CNF, en temps sous-exponentiel ?]] (borne le degré du théorème 5.1 par le comptage de monômes de Smolensky, valable sur ℚ : si la correction E est diagonale dans la base de Hadamard, toute famille de degré d en t a rang(E) ≥ 2^ℓ·P[Bin(ℓ, ½) > (ℓ + d)/2], donc d ≥ c√(ℓ log ℓ) pour rang(E) ≤ 2^ℓ/ℓ^100, optimalité laissée ouverte dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md`](../../../fiches/2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md)
