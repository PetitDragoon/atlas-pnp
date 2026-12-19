---
aliases:
  - "Les corbeaux : les manques des blocages face au catalogue des outils"
origine: "laboratoire"
releve: "2026-12-04"
source: "fiches/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md"
---

# Les corbeaux : les manques des blocages face au catalogue des outils

Statut — Test gelé avant les données, appliqué le 4 décembre 2026. À la lettre de la table gelée, le catalogue rapporte des corbeaux sur 3 blocages ; en substance, il en rapporte sur 2, l'un des trois étant déjà décrit dans sa fiche. Les corbeaux sont des pistes à vérifier, pas des résultats. Complément du même jour : l'argument du corbeau de la longueur 49 est déjà publié (Chow 2011) ; un contrôle d'antériorité externe est ajouté aux prochains tests.  
Relevé — 2026-12-04  
Mots-clés — Mission Floki, corbeaux, catalogue des outils, blocages, juge à l'aveugle, leurres, recherche par le sens, inégalité isopérimétrique du cube, comptage de circuits, arbre DPLL, programme de branchement, chaînes de mineurs, problème à promesse  
Concepts — transfert, verification, recherche, borne

## Questions et réponses

**Le catalogue de 27 914 outils tirés des livres fournit-il ce qui manque aux blocages ?** Pour deux ou trois blocages sur neuf, oui. Un juge d'une autre famille, qui ne savait pas d'où venaient les outils, en a classé 5 forts sur les 8 choisis par un trieur. Il n'en a classé aucun parmi les 18 leurres, et un seul parmi les 36 premiers du classement automatique.

**Quel corbeau est le plus net ?** Celui de la longueur 49. Deux outils élémentaires, le comptage des circuits et le coût de la modification d'une valeur, joints à l'inégalité isopérimétrique du cube, démontreraient que la masse θₙ tend vers zéro. La fiche du blocage ne portait sur ce point qu'une estimation non vérifiée.

**Que reste-t-il à faire ?** Vérifier chaque corbeau dans un cycle, si l'auteur l'accepte comme piste. Les six autres blocages n'ont rien reçu, ce qui situe les prochaines sources à cataloguer.

## Questions complémentaires

**Le corbeau de la longueur 49 était-il neuf ?** Pour le carnet, oui ; pour les mathématiques, non. Chow 2011 (proposition 2), repris par Jukna 2012 (remarque 1.20), publie le même mécanisme, sans constantes. Le contrôle « déjà connu » ne cherchait que dans le carnet. Les prochains tests ajoutent donc un contrôle d'antériorité dans la littérature ([amendement](../../../memoire/evaluation/2026-12-03-corbeaux/amendement-2026-12-04-anteriorite.md)).

## En mots simples

Floki lâchait des corbeaux pour savoir si une terre était proche. Ici, chaque corbeau est un outil du catalogue qui pourrait apporter à un blocage la pièce qui lui manque. Un rédacteur a décrit ce qui manque, sans voir le catalogue. Une machine a proposé 80 outils par blocage. Un lecteur en a gardé quelques-uns. Un juge GPT les a notés à l'aveugle, mêlés à des outils tirés au hasard. Enfin, un relecteur a vérifié chaque outil fort sur la page du livre.

Trois corbeaux reviennent avec une branche. Les outils sont simples : compter des circuits, modifier une valeur, un arbre de recherche. Le plus utile règle un sous-problème du critère de la longueur 49. Un des trois n'apporte rien de neuf : sa fiche le décrivait déjà en mots.

## Ce qui manquait

- **Familles** — transformation, probabilités
- **Sphère de départ** — information (un catalogue d'outils tiré de 41 sources)
- **Sphère d'accueil** — complexité (les neuf blocages du carnet)
- **Outil** — Rapprocher par les mots et par le sens le manque écrit de chaque blocage et les lignes du catalogue, faire trier, puis faire juger à l'aveugle avec des leurres. — ancrage : « Un juge d'une autre famille, qui ne savait pas d'où venaient les outils, en a classé 5 forts sur les 8 choisis par un trieur »
- **Hypothèse qui rend l'outil applicable** — Des manques écrits avec leurs objets mathématiques, et un lecteur entre la machine et le juge. — ancrage : « Le tri par un lecteur fait passer la part de paires fortes de 3 % à 62 % » (résultats)
- **Forme d'obstacle levé** — Le carnet ne confrontait ses blocages qu'à ses propres fiches. Le test les confronte à des outils tirés des livres. — ancrage : « Pour deux ou trois blocages sur neuf, oui »
- **Ce que l'outil ne donne pas** — Une preuve : chaque corbeau reste à vérifier dans un cycle. Il ne donne rien non plus pour les blocages 2, 3, 4, 6, 7 et 9.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (le test porte sur la méthode ; les barrières se jugeront sur chaque piste)

## Résultat

| Blocage | Corbeau | Ce qui resterait à démontrer |
|---|---|---|
| Critère faux à la seule longueur calculée (longueur 49) | Modifier une valeur coûte au plus cn portes (Jukna 2012, p. 43) et il y a au plus s^(3s) circuits de taille s (Arora 2009, p. 123). Avec l'inégalité isopérimétrique des arêtes du cube (Harper 1964, Bernstein 1967, Hart 1976), cela donne N·\|E_(m−d)\| ≤ \|E_m\|·log₂\|E_m\|, donc θₙ = O(2^(−(1−β)n)). | **Déjà publié** : Chow 2011, proposition 2 ; Jukna 2012, remarque 1.20 (trouvé au cycle 84). Reste à vérifier l'argument avec constantes dans notre modèle. Il vide la masse garantie par [C-133](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-133), mais ne dit rien de B_n + R_n. |
| Certificat qui paie les recouvrements | Arbre DPLL et programme de branchement tiré d'une réfutation (Krajíček 2019, p. 112 et 115) : une partition explicite des affectations en paquets disjoints. | Obtenir et vérifier une telle partition à partir des seuls comptes locaux de violations, à un coût indépendant du nombre de règles violées ensemble. L'arbre peut être exponentiel. **Contrôle d'antériorité** : la partition DPLL comme certificat vérifié par comptage est publiée (Filmus 2024, système « Hitting ») ; le programme de branchement est « voisin ». Le reste n'est publié ni comme possible ni comme impossible pour le cercle ([pièce](../../../laboratoire/02_LITERATURE/2026-12-04-anteriorite-corbeau-recouvrements.md)). |
| Point d'appui qui grandit | Critère des chaînes de mineurs (Krokhin 2022, p. 22 ; Brandts, Wrochna et Živný 2021). | Exhiber une sélection bornée pour (A, OU₅). **Déjà décrit dans la fiche du blocage et employé au cycle 78** : ce corbeau ne rapporte rien de neuf. |

Chiffres complets, avis du relecteur et décision : [résultats](../../../memoire/evaluation/2026-12-03-corbeaux/resultats.md).

## Ce que le carnet savait déjà

- **Le test précédent.** La condition de réexamen du test « Fournit / Manque » ([[2 - Constatations du laboratoire/2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts|fiche]]) demandait de confronter un manque de blocage à un catalogue tiré des livres, et non à d'autres fiches : c'est ce test.
- **Ce que disaient les fiches de blocage.** La [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|fiche de la longueur 49]] portait l'estimation non vérifiée du contre-auditeur : θ tendrait très vite vers zéro. La [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|fiche des recouvrements]] nommait le découpage en paquets disjoints comme ce qui manque. La [[2 - Constatations du laboratoire/2026-11-29-blocage-point-d-appui-qui-grandit|fiche du point d'appui]] décrivait déjà le critère des chaînes.
- **Le cadre de la confrontation.** La [grammaire des transformations](../../../laboratoire/02_LITERATURE/grammaire-des-transformations.md), version 2, a fourni la confrontation aux blocages ; la [grille](../../../laboratoire/02_LITERATURE/schema-transportable/GRILLE.md) a fourni la liste des manques.

## Pièces

[Protocole gelé](../../../memoire/evaluation/2026-12-03-corbeaux/protocole.md) · [Journal](../../../memoire/evaluation/2026-12-03-corbeaux/journal.md) · [Résultats](../../../memoire/evaluation/2026-12-03-corbeaux/resultats.md) · [Script](../../../memoire/catalogue/corbeaux.py) · [Catalogue](../../../memoire/catalogue-outils.md) · [Amendement d'antériorité](../../../memoire/evaluation/2026-12-03-corbeaux/amendement-2026-12-04-anteriorite.md)

## Journal

- 4 décembre 2026 : antériorité du corbeau de la longueur 49 (Chow 2011, Jukna 2012), contrôle d'antériorité externe ajouté pour les prochains tests.
- 4 décembre 2026 : contrôle d'antériorité du corbeau des recouvrements : DPLL publié (Filmus 2024), programme de branchement voisin.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-03-lignes-neutres-fournit-manque-ne-trouvent-pas-de-ponts|Les lignes neutres « Fournit » et « Manque » ne trouvent pas de ponts]] (prolonge le test des lignes « Fournit » et « Manque » en confrontant les manques des blocages au catalogue tiré des livres, comme le demandait sa condition de réexamen)
- précise : [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?]] (précise la masse θₙ par une piste non vérifiée : le comptage des circuits, le coût d'une modification ponctuelle et l'inégalité isopérimétrique du cube donneraient θₙ → 0)
- éclaire : [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|Blocage · Un certificat qui ne regarde que quelques règles à la fois peut-il prouver qu’il n’y a aucune solution ?]] (éclaire le découpage en paquets disjoints par les arbres DPLL et les programmes de branchement, sans dire comment l'obtenir des seuls comptes locaux)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-point-d-appui-qui-grandit|Blocage · Peut-on borner la taille du point d’appui des symétries du cas nº 16 ?]] (compare le critère des chaînes de mineurs retrouvé dans le catalogue au critère que la fiche décrivait déjà, employé au cycle 78)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md`](../../../fiches/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md)
