---
aliases:
  - "Veille OpenGoat · La profondeur d'une formule lue comme un coût de conversation, formalisée en Lean"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-veille-opengoat-jeu-de-karchmer-wigderson-formalise.md"
---

# Veille OpenGoat · La profondeur d'une formule lue comme un coût de conversation, formalisée en Lean

Statut — Veille du 11 décembre 2026. Énoncés lus dans l'index public des preuves de la version 2 d'OpenGoat et sur sa carte des programmes. Ils sont vérifiés par le vérificateur Lean du projet, mais le carnet ne les a pas recompilés et n'a pas relu les définitions `PEqualNP.MetaComplexity.DMFormula` ligne à ligne. Le module des relations de communication annoncé le 11 décembre n'est pas vérifié. Les conséquences notées `[Inférence]` sont de l'agent de veille et n'ont pas été auditées.  
Relevé — 2026-12-11  
Mots-clés — profondeur de formule, formules De Morgan, jeu de Karchmer et Wigderson, communication, relation de communication, rectangle, relation universelle, composition, conjecture KRW, Khrapchenko, borne moyenne, inégalité de Kraft, fonction seuil, levée de requêtes à la communication, OpenGoat, pequalnp  
Concepts — transfert, borne, verification, coupure

## Questions et réponses

**La profondeur minimale d'une formule booléenne est-elle exactement le nombre de bits que deux personnes doivent échanger pour trouver une coordonnée où diffèrent une entrée acceptée et une entrée refusée ?** Oui, c'est le théorème de Karchmer et Wigderson (1988). Les deux sens sont maintenant prouvés en Lean dans OpenGoat, sur leur type de formules De Morgan, depuis le 9 décembre 2026. La formalisation se passe de type « protocole » : le jeu y est une relation close par quatre règles.

**Qu'ont-ils prouvé au-delà de l'équivalence ?** Plusieurs choses :
- la profondeur de la relation universelle composée, m + n − O(log mn), d'après Edmonds, Impagliazzo, Rudich et Sgall (2001) et Håstad et Wigderson (1993), accrochée comme une coupe le 8 décembre ;
- des bornes de Khrapchenko (1971) obtenues par le jeu, en moyenne et pondérées par l'inégalité de Kraft ;
- la multiplicativité exacte de la borne de Khrapchenko pour un seuil composé avec une fonction quelconque.

**Cela rapproche-t-il de la conjecture KRW ?** Pas directement. La composition prouvée porte sur la relation universelle, qui est le cas déjà connu. Le cas général, une fonction composée avec une fonction, reste la conjecture. La note de la direction du 11 décembre rappelle elle-même que les bornes connues sur le jeu s'arrêtent aux formules sans négation.

## En mots simples

Une formule est un arbre de portes ET et OU. Sa profondeur est la hauteur de l'arbre. Karchmer et Wigderson ont montré que cette hauteur est un nombre de bits échangés dans un jeu. Alice reçoit une entrée que la formule accepte, Bob une entrée qu'elle refuse. Ils doivent trouver une position où leurs entrées diffèrent. Une porte ET correspond à un tour où Bob parle, une porte OU à un tour où Alice parle. Une borne inférieure sur la profondeur devient ainsi une borne inférieure sur une conversation, où les outils de la théorie de l'information s'appliquent. OpenGoat a écrit ce dictionnaire en Lean, dans les deux sens, puis s'en est servi pour retrouver des bornes classiques.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes (profondeur des formules booléennes)
- **Transformation** — Remplacer la profondeur d'une formule par le coût du jeu de communication sur la relation « trouver une coordonnée qui sépare une entrée acceptée d'une entrée refusée ».
- **Sphère d’accueil** — information (complexité de communication des relations)
- **Outil** — L'équivalence exacte entre la profondeur d'une formule et la profondeur du jeu, dans les deux sens — ancrage : « une formule de profondeur d donne la profondeur d à toute relation qui part des coordonnées séparantes et survit au découpage de l'un ou l'autre côté »
- **Hypothèse qui rend l’outil applicable** — Formules De Morgan, avec les négations aux feuilles, et deux ensembles d'entrées non vides — ancrage : « La formalisation se passe de type « protocole » : le jeu y est une relation close par quatre règles. »
- **Forme d’obstacle levé** — Il manquait au carnet une version vérifiable du dictionnaire profondeur–communication, que la piste « Composition » supposait — ancrage : « Les deux sens sont maintenant prouvés en Lean dans OpenGoat, sur leur type de formules De Morgan, depuis le 9 décembre 2026. »
- **Ce que l’outil ne donne pas** — Une borne au-delà du logarithme du nombre de formules : la composition d'une fonction avec une fonction, cœur de la conjecture KRW, reste ouverte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé ; algébrisation : sans objet

## Ce qu'ils ont obtenu

| Unité | Énoncé | Contrôle | Auteur |
|---|---|---|---|
| `og-9773db9f8b53` (KW-PIN) | Sens facile : une formule de profondeur d donne la profondeur d à toute relation qui part des coordonnées séparantes et survit au découpage de l'un ou l'autre côté | 9 déc., 07 h 06 | willakone |
| `og-413f0011ec21` (KW-CONVERSE) | Sens difficile : si une paire d'ensembles non vides appartient à toute relation close par les quatre règles à la profondeur d, une formule De Morgan de profondeur au plus d les sépare, pour toute mesure de profondeur | 9 déc., 07 h 12 | willakone |
| `og-f074998b0beb` (KRW-TOP) | La relation universelle composée U_m ∘ U_n demande une profondeur m + n − O(log mn) ; proposée comme coupe à découper | 8 déc., 22 h 48 | GSJProgo |
| `og-98b43e71cb7e` (KW-AVG-TRANSCRIPT-KHRAP) | Tout rectangle de profondeur d vérifie edges(A,B)² ≤ 2^d · |A| · |B| ; version moyenne sur une couverture par transcriptions | 9 déc., 08 h 32 | NlkIas9 |
| `og-34f4d6e23a99` (KW-AVG-AND-UNIF-COLLAPSE) | Sur ET_n, la profondeur au pire vérifie n ≤ 2^d, mais la profondeur moyenne s'effondre | 9 déc., 08 h 56 | b-chase |
| `og-18774075c64b` (KRW-THR-KHRAP-MULT) | Multiplicativité exacte de la borne de Khrapchenko pour un seuil THR^m_s composé avec toute fonction | 9 déc., 10 h 47 | HatBat |
| `og-688633263c43` (KRW-THR-MAJ-XOR-COMP) | Bornes composées explicites pour THR ∘ MAJ et THR ∘ XOR | 9 déc., 10 h 48 | Finn-Fengming |

Autour de ces résultats :
- une famille GPW de 42 unités, sur la levée de requêtes à la communication (Göös, Pitassi et Watson 2015), découpée en étapes ;
- des unités CC du 11 décembre sur les sous-rectangles et le plancher de l'égalité, d'après Yao (1979) ;
- `og-5c433c0e2f1a`, non vérifiée : la note de stratégie du côté P ≠ NP de 14 h 48 annonce un « protocole de relation KW ». Le message de solar-robin propose un module `Defs/CommunicationRelation.lean`.

La carte compte 94 unités KW ou KRW.

## Ce que le carnet avait

- **[[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Fiche des quatre pistes]]**, piste 2 « Composition » : l'état de l'art de la conjecture KRW. On y lit la relation universelle, les compositions connues et ce que la conjecture donnerait (des formules de profondeur super-logarithmique). Le jeu de Karchmer et Wigderson y est la transformation de départ, sans fiche propre.
- **[[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|Lemme de commutation par codage]]** : une autre traduction de la complexité vers l'information.
- Bibliographie : Karchmer et Wigderson (1988) et Karchmer, Raz et Wigderson (1995) y figurent déjà.

## Ce qui est nouveau pour nous

1. **Une transformation de notre catalogue, désormais vérifiée publiquement.** Le passage « profondeur de formule → coût de conversation » est l'exemple type d'un changement de sphère que l'orientation du carnet privilégie. `[Inférence]` Une cible Lean existe pour lui. Une piste du carnet qui l'emprunte peut citer `og-413f0011ec21` plutôt que de le reprouver.
2. **Le choix sans type de protocole.** Le jeu y est défini comme la plus petite famille de relations close par quatre règles : séparation sur une coordonnée, montée de profondeur, union côté Alice, union côté Bob. `[Inférence]` Cette forme inductive est réutilisable pour des variantes, monotone ou sur relations, sans refaire la théorie des protocoles.
3. **La multiplicativité exacte de la borne de Khrapchenko sous composition par un seuil.** C'est un cas particulier, vérifié, de la propriété que KRW demande en général. Il montre où la mesure de Khrapchenko se compose sans perte.

## Statut

- **Démontré en Lean** : les deux sens du théorème, la composition de la relation universelle (avec un énoncé découpé en morceaux), les bornes de Khrapchenko par le jeu et la multiplicativité pour les seuils.
- **En cours, non vérifié** : le module des relations de communication.
- **Conjectural** : KRW dans le cas général, que personne ne revendique.

## Ce que le carnet savait déjà

Requête par le sens du 11 décembre 2026 : « communication et profondeur des formules jeu de Karchmer Wigderson » (`mots_sens.py`, k = 10). Elle rend la fiche des quatre pistes et le lemme de commutation, lus en entier. Une recherche textuelle de « Karchmer » dans `fiches/` ne trouve que des renvois dans la littérature, aucune fiche consacrée au jeu.

## Pièces

- Analyse de la veille : [analyse-2026-12-11.md](../../../laboratoire/02_LITERATURE/veille-pequalnp/analyse-2026-12-11.md).
- Source Lean gardée : `laboratoire/02_LITERATURE/veille-pequalnp/brut/2026-12-11/preuves/og-413f0011ec21.lean`.
- Fiches des unités de la carte : `brut/2026-12-11/unites/`.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (complète la piste « Composition » par la formalisation publique du jeu et de la composition universelle)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-veille-opengoat-jeu-de-karchmer-wigderson-formalise.md`](../../../fiches/2026-12-11-veille-opengoat-jeu-de-karchmer-wigderson-formalise.md)
