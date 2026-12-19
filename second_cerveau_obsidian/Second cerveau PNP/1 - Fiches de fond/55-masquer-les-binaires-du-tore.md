---
aliases:
  - "Retrouver les 25 auxiliaires du tore après avoir masqué les clauses binaires"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/55-masquer-les-binaires-du-tore.md"
---

# Retrouver les 25 auxiliaires du tore après avoir masqué les clauses binaires

Statut — Démonstration locale et expériences reproductibles de CYC-0021  
Relevé — 2026-11-28  
Mots-clés — autarcie, tore, DIMACS, noyau d’incidence, parité gardée, clause impliquée, 2-SAT, 1592 clauses, 924 clauses  
Concepts — affine, coupure, verification, modele, compression, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment retrouver des variables cachées quand leur présence dans les clauses à deux termes ne les distingue plus ?** On cherche un groupe qui rencontre chaque clause en un nombre pair de variables. Dans les deux fichiers étudiés, un seul groupe non vide convient et il contient exactement les vingt-cinq auxiliaires. Il reste à vérifier qu’on peut leur donner des valeurs qui satisfont chaque occurrence touchée.

**Comment retrouver les auxiliaires d’un tore quand leur présence dans les clauses binaires est masquée ?** On impose sur F₂ qu’un domaine rencontre chaque clause normalisée un nombre pair de fois. Sur les deux DIMACS testés, le seul vecteur non nul du noyau donne exactement les 25 auxiliaires.

**Quelle clause impliquée suffit à détruire ce témoin du noyau sans détruire l’autarcie ?** La clause (−1, 7, 11) rencontre le domaine une seule fois. Le noyau perd son dernier vecteur non nul alors que le témoin tout-vrai sur les 25 noms certifie encore 251 retraits.

## En mots simples

On cherche un groupe de variables que l’on pourrait fixer ensemble pour retirer des clauses. Dans un fichier, aucune variable ne figure dans les clauses à deux termes, et dans l’autre elles y figurent toutes. On compte alors combien de variables de chaque clause appartiennent au groupe cherché. Exiger que ce nombre soit pair distingue un seul groupe non vide dans les deux fichiers. Une clause déjà imposée par les autres peut faire disparaître cet indice alors que les mêmes valeurs permettent toujours le retrait.

## Ce qui a débloqué

- **Familles** — algébrisation, logique
- **Sphère de départ** — logique et preuve
- **Transformation** — Associer un bit à chaque variable et une équation de parité à chaque clause normalisée.
- **Sphère d’accueil** — algèbre
- **Outil** — Chercher dans le noyau de la matrice d’incidence le support non vide qui représente les auxiliaires. — ancrage : « Sur les deux DIMACS entiers, l’élimination de Gauss ne laisse qu’un seul vecteur non nul, dont le support donne les 25 auxiliaires. »
- **Hypothèse qui rend l’outil applicable** — Le groupe recherché doit rencontrer chaque clause normalisée en un nombre pair de variables pour apparaître dans le noyau. — ancrage : « On demande à chaque clause normalisée de rencontrer ce domaine un nombre pair de fois. »
- **Forme d’obstacle levé** — Il fallait distinguer les auxiliaires dans deux fichiers où la simple présence dans les binaires ne les distingue plus. — ancrage : « Sur les deux DIMACS testés, le seul vecteur non nul du noyau donne exactement les 25 auxiliaires. »
- **Ce que l’outil ne donne pas** — Omettre un seul support pour former les candidats échoue sur le témoin comportant deux supports ajoutés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le tore de 899 clauses laissait ses 25 auxiliaires en dehors de toutes les binaires. En remplaçant chaque binaire par quatre ternaires, on obtient une formule de 1 592 clauses où les 71 noms ont cette propriété. Tout modèle sur les anciens noms se prolonge en fixant les quatre noms frais à zéro. Réciproquement, tout modèle des ternaires satisfait les anciennes binaires. Un second masque, de 924 clauses, fait apparaître les 67 noms dans au moins une binaire. Il conserve la projection hors des 25 auxiliaires et leurs deux autarcies constantes. [Expérience et fichiers](../../../laboratoire/07_EXPERIMENTS/CYC-0021/experience.md)

Un bit par nom indique son appartenance à un domaine recherché. On demande à chaque clause normalisée de rencontrer ce domaine un nombre pair de fois. Sur les deux DIMACS entiers, l’élimination de Gauss ne laisse qu’un seul vecteur non nul, dont le support donne les 25 auxiliaires. Un calcul 2-SAT sur les littéraux qui portent ces noms fournit une affectation. On la vérifie sur chacune des 250 occurrences touchées dans le premier masque et des 275 dans le second. Chaque bloc conserve ses 12 mots sur les quatre ports et chaque fichier entier en conserve quatre. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0021.md) · [Mesures avant et après permutations signées](../../../laboratoire/07_EXPERIMENTS/CYC-0021/campagne.json)

L’ajout de la clause déjà impliquée (−1, 7, 11) touche une seule fois le domaine, ce qui élimine le dernier vecteur non nul. Pourtant le témoin tout-vrai sur ces 25 noms certifie toujours 251 retraits. Une variante omet un support de clause pour découvrir un candidat, puis vérifie chaque occurrence d’origine, y compris celles du support omis. Avec deux ajouts sur des supports distincts, même cette variante échoue, alors que le domaine fourni certifie 252 retraits. [Calcul reproductible](../../../laboratoire/07_EXPERIMENTS/CYC-0021/omission.json)

## Liaisons

- remplace : [[2 - Constatations du laboratoire/2026-11-28-autarcies-par-occurrences-binaires|Retrouver les auxiliaires du tore et de l’anneau dans le DIMACS entier]] (remplace la signature de largeur éprouvée dans)
- résout : [[1 - Fiches de fond/53-autarcies-privees-et-parite|Retrouver les variables qui masquent une parité]] (masque puis retrouve le domaine du tore construit dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/55-masquer-les-binaires-du-tore.md`](../../../fiches/55-masquer-les-binaires-du-tore.md)
