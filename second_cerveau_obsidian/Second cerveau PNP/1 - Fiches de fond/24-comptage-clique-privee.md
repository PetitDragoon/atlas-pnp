---
aliases:
  - "Comment compter les mêmes solutions sans écrire la table ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/24-comptage-clique-privee.md"
---

# Comment compter les mêmes solutions sans écrire la table ?

Statut — Identité de comptage sur une famille promise, niveau 3 de CYC-0003 et quatre dénombrements exhaustifs  
Relevé — 2026-11-27  
Mots-clés — 3-CNF monotone, variable privée, symétrie, coefficient binomial, coût binaire, contournement  
Concepts — comptage, modele, uniforme, transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment compter les solutions sans parcourir tous les choix sur les variables communes à plusieurs clauses ?** Sur la famille étudiée, le nombre de variables communes mises à zéro détermine combien de variables privées restent libres. On compte les choix de chaque groupe puis on additionne leurs contributions. Le calcul a un coût binaire polynomial sur ces entrées.

**Comment compter la clique privée sans énumérer les clés de sa frontière ?** On regroupe par nombre k de sommets ayant x nul. Les paires de ces k sommets forcent leur variable privée à un, et toutes les autres variables privées sont libres. La somme possède n+1 termes binomiaux.

**Quel coût binaire rend ce comptage polynomial sur les entrées promises ?** Les coefficients binomiaux se calculent par additions et les puissances de deux par décalages. L’accumulateur occupe au plus n + n(n−1)/2 + 1 bits.

## En mots simples

Chaque paire de sommets possède une variable qui ne sert qu’à elle. Cette variable est imposée quand les deux sommets de la paire valent zéro et reste libre dans les autres cas. Pour savoir combien de variables restent libres, il suffit donc de connaître le nombre de sommets à zéro. On peut réunir en un seul compte tous les choix qui donnent ce même nombre.

## Ce qui a débloqué

- **Familles** — combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la table des affectations par une somme classée suivant le nombre de sommets mis à zéro.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Regrouper les choix de sommets par nombre de zéros. — ancrage : « On regroupe par nombre k de sommets ayant x nul. »
- **Hypothèse qui rend l’outil applicable** — Quand les sommets à zéro sont fixés, seules leurs paires imposent la valeur de leur variable privée. — ancrage : « Les paires de ces k sommets forcent leur variable privée à un, et toutes les autres variables privées sont libres. »
- **Forme d’obstacle levé** — Il fallait additionner les contributions de toutes les affectations avec un petit nombre de termes. — ancrage : « La somme possède n+1 termes binomiaux. »
- **Ce que l’outil ne donne pas** — La formule compte une famille promise où l’affectation toute à un donne déjà une solution. La borne uniforme discutée dans la fiche porte sur chaque décideur correct.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Soient m = n(n−1)/2 et Fₙ la formule à une variable privée par paire de sommets. Quand exactement k variables x sont nulles, les paires de ces k sommets forcent leur y à un. Les m−k(k−1)/2 autres variables privées ont chacune deux choix indépendants. Le nombre entier de solutions est donc

$$
\#F_n=\sum_{k=0}^{n}\binom nk\,2^{\binom n2-\binom k2}.
$$

Un algorithme uniforme calcule la ligne des coefficients binomiaux par additions, décale les entiers en binaire et additionne les n+1 termes. L’accumulateur a au plus n+m+1 bits. Sur ces entrées promises, le coût binaire est polynomial en leur longueur. L’affectation toute à un certifie immédiatement la satisfaisabilité. Sur le triangle, une clause et son complément donnent les deux vecteurs (1,2,2,2) et (5,6,6,8) classés par affectation des deux bits communs. Leur produit scalaire redonne les 45 solutions. [Programme](../../../laboratoire/07_EXPERIMENTS/clique_privee.py) · [Données](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-clique.json)

**Ce que devrait apporter une séparation.** Une borne uniforme pour SAT doit produire, pour chaque décideur correct M et chaque degré k, des entrées arbitrairement longues où M prend plus de |x|ᵏ étapes. Une borne non uniforme suffisante demande un même langage total A de NP tel que, pour tout k, à des longueurs m arbitrairement grandes, tout DAG booléen général d’au plus mᵏ portes se trompe sur au moins un mot de longueur m pour A. Le mot peut dépendre du circuit. Ici, la variable privée explique simultanément le support plein des tables et la simplicité du compteur par symétrie. [Énoncé officiel de Cook](https://www.claymath.org/library/monographs/MPPc.pdf) · [[1 - Fiches de fond/23-largeur-clique-privee|Témoin de grande largeur]] · [Comparaison avec la magnification](../../../laboratoire/01_PROBLEM/cycle-0003/litterature.md)

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 5).** Dans « Résultat », « une clause et son complément » désigne les deux côtés de la coupure, et non la négation de la clause. D'un côté, la clause isolée 12 donne le vecteur (1,2,2,2). De l'autre, les deux autres clauses du triangle, 13 et 23, donnent (5,6,6,8) ([démonstration du cycle 3, § 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0003.md)). Le calcul et le produit scalaire sont inchangés.

## Liaisons

- précise : [[1 - Fiches de fond/23-largeur-clique-privee|Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?]] (compte par symétrie la famille dont les tables explicites sont minorées dans)
- éclaire : [[4 - Dépôts extérieurs/DominicBreuker-p_versus_np|DominicBreuker/p_versus_np — Que démontre la piste des circuits ?]] (illustre sur une famille explicite la nécessité de préciser le modèle de la borne comme dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/24-comptage-clique-privee.md`](../../../fiches/24-comptage-clique-privee.md)
