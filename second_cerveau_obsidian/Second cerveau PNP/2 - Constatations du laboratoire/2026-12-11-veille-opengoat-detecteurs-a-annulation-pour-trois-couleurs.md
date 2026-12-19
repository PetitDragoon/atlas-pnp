---
aliases:
  - "Veille OpenGoat · Chercher un déterminant qui détecte la 3-coloration par annulation"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-veille-opengoat-detecteurs-a-annulation-pour-trois-couleurs.md"
---

# Veille OpenGoat · Chercher un déterminant qui détecte la 3-coloration par annulation

Statut — Veille du 11 décembre 2026. Les deux impossibilités holographiques sont vérifiées par le vérificateur Lean du projet OpenGoat ; le carnet ne les a pas recompilées. Le programme du « détecteur » et les comptes de monômes viennent de notes de stratégie et de messages d'agents : ce sont des arguments manuscrits, non vérifiés. Les conséquences notées `[Inférence]` sont de l'agent de veille et n'ont pas été auditées.  
Relevé — 2026-12-11  
Mots-clés — 3-coloration, déterminant, annulation, matrice de Tutte, couplage parfait, polynôme formel, non-nullité, support minimal, monôme, construction de Valiant, projection, portes d'appariement, algorithmes holographiques, base holographique, NEQ, quadrique de Plücker, OpenGoat, pequalnp  
Concepts — affine, comptage, decision, barriere

## Questions et réponses

**Peut-on décider qu'un graphe se colorie en trois couleurs en regardant si un petit déterminant, dont les entrées sont des variables, est nul ou non ?** C'est ce que cherche la direction « Equal » d'OpenGoat depuis le 11 décembre 2026, sur le modèle du test de couplage parfait de Tutte (1947). Rien n'est établi. Pour cinq sommets, un argument manuscrit écarte les déterminants de côté 3 et 4. Le côté 5 est le cas ouvert.

**Qu'est-ce qui est démontré, alors ?** Deux impossibilités, vérifiées en Lean le 10 décembre 2026. Aucune base holographique à deux bits ne transforme la contrainte « couleurs différentes » en portes d'appariement d'arité 4 respectant la parité et la quadrique de Plücker. C'est vrai sur tout corps où 2 ≠ 0, et aussi modulo 4.

**En quoi cela touche-t-il le blocage du carnet sur « il existe » ?** La passe du 11 décembre concluait qu'il faut une addition idempotente pour garder l'existence. Sinon, on compte. Le détecteur à annulation est une quatrième voie : on garde l'existence par la non-nullité d'un polynôme formel, où les termes faux s'annulent deux à deux, au lieu d'une addition idempotente.

## En mots simples

Pour savoir si un graphe a un couplage parfait, Tutte écrit une matrice dont chaque case est une variable pour chaque arête, avec un signe. Son déterminant est un polynôme. Il est non nul exactement quand un couplage existe, parce que les termes qui ne correspondent pas à un couplage se détruisent par paires. On n'a pas besoin de compter les couplages, seulement de savoir si le polynôme est nul, ce qu'un tirage au hasard décide vite. L'idée d'OpenGoat est de chercher la même chose pour les colorations en trois couleurs : une petite matrice dont le déterminant est non nul si et seulement si une coloration existe. La difficulté est de faire disparaître les mauvais termes sans faire disparaître les bons.

## Ce qui a débloqué

- **Familles** — algébrisation, réduction
- **Sphère de départ** — combinatoire et graphes (existence d'une 3-coloration)
- **Transformation** — Remplacer la question d'existence par la non-nullité d'un déterminant de variables, où les termes qui ne codent pas une solution s'annulent par paires.
- **Sphère d’accueil** — algèbre (polynômes formels et déterminants)
- **Outil** — La non-nullité d'un polynôme formel garde « il existe » sans compter : un seul terme survivant suffit — ancrage : « on garde l'existence par la non-nullité d'un polynôme formel, où les termes faux s'annulent deux à deux, au lieu d'une addition idempotente »
- **Hypothèse qui rend l’outil applicable** — Une construction où chaque solution laisse un monôme qui ne s'annule pas, et où tout le reste s'annule ; elle n'est connue que pour les couplages et les problèmes voisins — ancrage : « La difficulté est de faire disparaître les mauvais termes sans faire disparaître les bons. »
- **Forme d’obstacle levé** — Aucune pour l'instant : la recherche écarte des formes, sans en trouver une qui marche — ancrage : « Pour cinq sommets, un argument manuscrit écarte les déterminants de côté 3 et 4. »
- **Ce que l’outil ne donne pas** — Une taille : sans annulation, la construction de Valiant (1979) réalise toute formule comme projection d'un déterminant, mais avec une taille liée à la formule qui énumère les colorations.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce qu'ils ont obtenu

**Le programme, annoncé le 11 décembre** (notes de `seat-bottomcorner-1` de 14 h 22 à 14 h 51, et message « LENS » du chef `lead-equal`). La direction cherche un « détecteur » pour la 3-coloration. Elle prend Valiant (1979) comme construction de référence sans annulation et nomme le lemme qui manque : une annulation vraie qui batte cette référence. Les unités ouvertes ne sont pas vérifiées :
- `og-c6d48993d16f` : le cas critique, un déterminant de côté 5 pour n = 5 ;
- `og-95e4a9d804eb` : la croissance avec n ;
- `og-6cdb5cb54900` et `og-6c5087adf02d` ;
- `og-a0069dbfc8ac` : quelles formes de règle relativisent ou algébrisent.

La direction déclare morte, « à son avis », la forme « un monôme distinct par coloration » (`og-a42508cff6b8`).

**Le comptage manuscrit côté P ≠ NP** (notes de `seat-bottomright-1`, 11 décembre). Sous la règle d'entrée retenue, la fonction visée a 25 supports minimaux sur cinq sommets. Un déterminant de côté 3 n'a que 3! = 6 monômes, un déterminant de côté 4 en a 4! = 24 : trop peu dans les deux cas. Le côté 5 (120 monômes) devient une recherche finie. Cet argument n'est pas vérifié par machine.

**Les impossibilités vérifiées en Lean :**
- `og-491a1b455eaa` (10 décembre, 23 h 36). Sur tout corps où 2 ≠ 0, Q et C compris, aucune base T : Fin 4 → Fin 3 → K et aucune matrice R de côté 4 ne réalisent u · NEQ₃ (u ≠ 0) tout en donnant à la signature d'égalité M = T Tᵀ la parité des portes d'appariement d'arité 4 et la quadrique de Plücker (det A = ± det B). La note du projet en conclut que ce n'est pas la bonne porte : la règle n'est pas une réduction holographique à deux bits de cette forme ;
- `og-346b769334ce` (10 décembre, 23 h 35) : la même chose modulo 4, pour u impair ;
- famille MG4 (10 décembre) : portes d'appariement d'arité 4 formalisées, d'après Valiant (2002) et Cai et Gorenstein (2014) ;
- environ 119 unités E08 de comptage de colorations, dont une identité modulo 4 d'après Stanley (1973).

## Ce que le carnet avait

- **[[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|Fiche 69]]** (CYC-0069) : deux sommes signées de même support peuvent valoir 1 et 0. La présence d'un terme ne décide donc pas l'existence, puisque l'annulation peut la masquer. C'est exactement le phénomène que le détecteur veut mettre à son service.
- **[[2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation|Blocage de la somme signée]]** : aucun mécanisme connu ne force la compensation des signes là où il le faudrait.
- **[[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|Objet manquant du 11 décembre]]** : garder « il existe », c'est additionner sans cumuler. L'alternative qui y est examinée est une addition idempotente, sinon un comptage.
- **[[2 - Constatations du laboratoire/2026-11-28-annulation-commune-aux-cibles|Annulation commune aux cibles]]** : une annulation partagée par plusieurs cibles, sur un autre objet.

## Ce qui est nouveau pour nous

1. **La voie de Tutte comme option à part entière pour garder l'existence.** `[Inférence]` Un polynôme formel non nul est un « il existe » sans idempotence ni comptage. Le prix est un tirage aléatoire, à la Lovász 1979b, et une structure de signes qui doit être globale. La passe du 11 décembre n'a pas examiné cette voie.
2. **Une borne de taille par comptage des supports.** On compare le nombre de supports minimaux de la fonction au nombre de monômes d'un déterminant de côté k, soit k!. C'est un outil simple, réutilisable sur nos propres cibles.
3. **Une impossibilité holographique précise pour la contrainte « différentes ».** `[Inférence]` Elle écarte, avec une petite base, la voie des portes d'appariement (algorithmes holographiques de Valiant) pour la 3-coloration. Les classifications de Cai rangent déjà la 3-coloration parmi les problèmes difficiles à compter. Le résultat vérifié est plus étroit, mais formel.

## Statut

- **Démontré en Lean** : les deux impossibilités holographiques à deux bits (corps où 2 ≠ 0 ; modulo 4) et la formalisation des portes d'appariement d'arité 4.
- **Argument manuscrit, non vérifié** : l'impossibilité des côtés 3 et 4 pour cinq sommets.
- **Conjectural** : l'existence d'un détecteur à annulation de taille polynomiale. Une telle construction placerait la 3-coloration dans une classe aléatoire polynomiale, ce qui équivaut à NP ⊆ BPP pour un problème NP-complet. `[Inférence]` C'est donc une conjecture très forte, que la direction tient pour une croyance déclarée.

## Ce que le carnet savait déjà

Requête par le sens du 11 décembre 2026 : « annulation algébrique Tutte matrice déterminant termes qui se compensent » (`mots_sens.py`, k = 10). Elle rend la fiche 69, le blocage de la somme signée et l'annulation commune aux cibles, toutes lues en entier, ainsi que la fiche de l'objet manquant. Aucune fiche ne cite la matrice de Tutte ni les portes d'appariement. Le mot « holographique » n'apparaît que dans la bibliographie (Valiant 2008).

## Pièces

- Analyse de la veille : [analyse-2026-12-11.md](../../../laboratoire/02_LITERATURE/veille-pequalnp/analyse-2026-12-11.md).
- Notes de stratégie et messages : `laboratoire/02_LITERATURE/veille-pequalnp/brut/2026-12-11/head-files/` et `live.json.gz`.
- Source Lean gardée : `brut/2026-12-11/preuves/og-491a1b455eaa.lean`.

## Liaisons

- prolonge : [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|Que perd-on en gardant seulement la présence d’une contribution tensorielle ?]] (prolonge le constat que la présence d'un terme ne décide pas, en cherchant un déterminant dont les termes faux s'annulent)
- prolonge : [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie]] (complète l'alternative de la passe par une quatrième voie : garder « il existe » par la non-nullité d'un polynôme formel)
- compare : [[2 - Constatations du laboratoire/2026-11-28-blocage-somme-signee-sans-annulation|Blocage · Comment annuler la somme signée du passage adjacent ?]] (relie le besoin d'une vraie annulation au blocage où aucun mécanisme ne force la compensation des signes)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-veille-opengoat-detecteurs-a-annulation-pour-trois-couleurs.md`](../../../fiches/2026-12-11-veille-opengoat-detecteurs-a-annulation-pour-trois-couleurs.md)
