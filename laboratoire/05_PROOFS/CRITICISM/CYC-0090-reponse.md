# CYC-0090 · Réponse du rédacteur à la critique de la démonstration

Rédacteur de la démonstration (agent Claude Opus), 8 décembre 2026. Pièces : la [critique](CYC-0090-critique.md) du contradicteur, la [version déposée](../DRAFTS/CYC-0090.md) (inchangée) et la [version corrigée](../DRAFTS/CYC-0090-v2.md). Mes nouveaux contrôles sont dans `laboratoire/07_EXPERIMENTS/CYC-0090/redaction/` (noté `red/`) : `temoins_stricts.py`, `cas_partages.py` et `cas_e1.py`, avec leurs sorties. Je n'ai pas lu les programmes du contradicteur ; je me suis appuyé sur son texte et j'ai refait moi-même les calculs que j'avance.

## Questions et réponses

**La critique change-t-elle un résultat ?** Non. Les quatre points de la section 7 restent tels quels. O1 ajoute une phrase à une preuve, O2 restreint une phrase de la portée, et les autres objections portent sur la forme.

**Qu'est-ce qui change de portée ?** Seulement la section 11. Le rang quatre est démontré pour deux clauses **sans variable commune**. Il s'étend à deux clauses ternaires qui partagent une seule variable de même signe (proposition E1 du contradicteur). Il tombe à trois quand la paire partage deux variables, réunit une ternaire et une binaire qui se touchent, ou a une variable commune de signes opposés.

## O1 · Non-proportionnalité des restrictions — acceptée

L'objection est juste. La proposition 3.2 classe les écritures à trois termes deux à deux non proportionnels. Les étapes 2 et 3 du théorème 3.3 supposent que j ↦ T_j|copie est une bijection sur les trois éléments de 𝒦₁ ou de 𝒦₂. La version déposée ne le justifiait pas.

**Réparation**, insérée dans la v2 à l'étape 1 du théorème 3.3, juste après « Par la proposition 3.1, aucune n'est nulle (sinon F aurait au plus deux termes) » et avant « Par la proposition 3.2, … » :

> Elles sont de plus deux à deux non proportionnelles : si deux d'entre elles étaient multiples d'un même terme, on les fusionnerait en un seul terme (leurs coefficients s'ajoutent), et F aurait une écriture à au plus deux termes, ce que la proposition 3.1 exclut. Les trois restrictions sont donc linéairement indépendantes (sinon F serait dans le plan engendré par deux d'entre elles, donc écrit avec deux termes), c'est une écriture de F à trois termes deux à deux non proportionnels, ses coefficients sont uniques, et j ↦ T_j ∘ (id × φ_W) est une bijection de {1, 2, 3} sur les trois éléments de l'écriture.

Dans la proposition 5.1, « Comme dans l'étape 1 du théorème 3.3, les trois restrictions forment 𝒦₁ ou 𝒦₂ » devient : « Comme dans l'étape 1 du théorème 3.3, les trois restrictions sont non nulles et deux à deux non proportionnelles (proposition 3.1), et elles forment 𝒦₁ ou 𝒦₂, chaque indice j correspondant à un seul élément. » La réparation n'utilise que la proposition 3.1, déjà démontrée à la main. Aucun énoncé ne change.

## O2 · Portée de la section 11 — acceptée

Les trois points sont justes.

(1) **La phrase sur une clause de largeur ≥ 3 dans la paire** devient, dans la v2 : « Le corollaire 3.4 dit plus : **dans une paire sans variable commune**, il suffit d'une clause de largeur ≥ 3 pour perdre le gain. » La phrase de conclusion de la section dit de même : « au niveau des paires sans variable commune ».

(2) **L'hypothèse du compte est maintenant nommée.** Le compte R(k, m)^{t/m} suppose les t clauses réparties en groupes de m clauses deux à deux sans variable commune **à l'intérieur de chaque groupe**. Les groupes, eux, peuvent partager des variables : le produit de deux termes est nul ou élémentaire (lemme 1.3). Cette hypothèse vient de l'énoncé, et une formule 3-SAT quelconque ne la vérifie pas toujours.

**Ce que devient le compte quand les clauses se recouvrent.** La fonction d'un groupe n'est plus C_k^{⊗m}. Le nombre de sommes devient le produit, sur les groupes, des rangs R(f_g) des fonctions f_g des groupes. C'est R(f_g) qu'il faut comparer au nombre de termes non nuls de l'inclusion-exclusion du groupe. Quand deux clauses ont des ensembles de zéros disjoints (variable commune de signes opposés), δ₁δ₂ = 0 : l'inclusion-exclusion de la paire n'a déjà que trois termes non nuls, et le rang 3 n'y est pas un gain.

(3) **Les cas à variables partagées relevés par le contradicteur.** J'ai vérifié moi-même chaque identité sur toutes les valeurs et testé chaque terme (`red/cas_partages.py`, sortie `red/sortie_cas_partages.txt`) :

| Paire | Identité à trois termes | Points vérifiés | Inclusion-exclusion | Minoration R ≥ 3 (contraction à trois bits, certifiée sans symétrie) | Rang |
|---|---|---|---|---|---|
| S1op : (a ∨ b ∨ c)(¬c ∨ d ∨ e) | 1 − 1[a = b = c = 0] − 1[c = 1, d = e = 0] | 32 | 3 | d évaluée en 0, e contractée par (1, i) : (0, 1 + i, 1 + i, 1 + i, i, i, i, i) | 3 |
| S2 : (a ∨ b ∨ c)(c ∨ d) | 1 − 1[c = d = 0] − 1[a = b = c = 0, d = 1] | 16 | 4 | somme sur d : (0, 1, 1, 1, 2, 2, 2, 2) | 3 |
| S2op : (a ∨ b ∨ c)(¬c ∨ d) | 1 − 1[a = b = c = 0] − 1[c = 1, d = 0] | 16 | 3 | d contractée par (1, i) : (0, 1 + i, 1 + i, 1 + i, i, i, i, i) | 3 |
| S3 : (a ∨ b ∨ c)(b ∨ c ∨ d) | 1 − 1[b = c = 0] + 1[a = 1, b = c = 0, d = 1] | 16 | 4 | somme sur d : (0, 1, 2, 2, 2, 2, 2, 2) | 3 |

Dans chaque cas, les trois termes sont des indicatrices de sous-espaces affines, testées élémentaires réelles. La minoration passe par le corollaire 1.5, auquel la v2 ajoute explicitement la multiplication par un terme élémentaire (lemme 1.3), nécessaire pour les poids (1, i). La contraction obtenue n'a aucune écriture à un ou deux termes : 1 080 termes, lemme 1.8 (c), borne du lemme 1.7 vérifiée. Les valeurs sont données sur (a, b, c), dans l'ordre u = a + 2b + 4c.

Pour **S1** (une variable commune, même signe), le rang reste 4 : c'est la proposition E1 du contradicteur. J'ai relu sa preuve à la main pas à pas sans trouver de faute. Elle restreint à {c = 0}, applique 3.1, O1 et 3.2, puis raisonne sur les modules ½ et sur un monôme ab qui ne peut s'annuler en 15 points sur 16. J'ai aussi refait sa contraction moi-même (`red/cas_e1.py`, sortie `red/sortie_cas_e1.txt`) : la somme sur b, puis la multiplication par i^e et la somme sur e, donne (i, 2i, 2 + 2i, 2 + 2i, 1 + i, 2 + 2i, 2 + 2i, 2 + 2i) sur (a, c, d). Elle n'a aucune écriture à un, deux ou trois termes, et l'inclusion-exclusion à quatre termes est vérifiée sur les 32 points. La v2 reprend tout cela dans une nouvelle section 11.1. La puce « Rien sur les clauses qui partagent des variables » devient : « seulement les cinq paires de la section 11.1 ».

**Conséquence.** S2 et S3 sont un vrai gain d'un terme sur l'inclusion-exclusion de la paire : une formule dont les clauses se répartissent en de telles paires se compte avec 3^{t/2} sommes. Les formules 3-SAT générales n'ont pas cette forme. Le résultat démontré (point 2 de la section 7) ne change pas : il portait déjà sur des clauses sans variable commune.

## O3 · Section 9, « Sans blocs disjoints, aucune de ces trois réductions ne s'écrit » — acceptée

C'était trop fort pour la restriction, comme E1 le montre. La v2 écrit : « Sans blocs disjoints, la restriction aux copies X × W et la factorisation des contractions ne s'écrivent plus telles quelles. Pour deux clauses ternaires qui partagent une seule variable de même signe, la restriction à l'hyperplan où cette variable vaut 0 donne encore C₂ ⊗ C₂, et l'argument se prolonge autrement (section 11.1, proposition E1). »

## O4 · Question 4 de l'énoncé pour m = 3 — acceptée

Le renvoi à la section 9 était faux, et la question de l'énoncé n'avait pas de réponse explicite. Réponse donnée dans la v2 (nouvelle section 6.1, et tableau de la section 7, point 4) :
- **La preuve de R(3, 2) = 4 par les rôles donne seulement R(3, 3) ≥ 4**, par restriction de C₃^{⊗3} à C₃ ⊗ C₃. Elle ne va pas plus loin. Elle identifie les termes copie par copie grâce à la liste complète des écritures **à trois termes** de C₂ ⊗ C₂. Pour exclure une écriture à quatre termes de C₃^{⊗3}, il faudrait la liste complète des écritures **à quatre termes** d'une copie convenable, puis un argument de recollement. Personne ne l'a calculée.
- **R(3, 3) ≥ 5 vient d'un autre calcul** : la contraction vers (1, 2) ⊗ (1, 2) ⊗ (3, 4), puis une recherche exhaustive à trois bits (A et le rédacteur).
- **Ni l'une ni l'autre ne donne R(3, 3) = 8.** Les valeurs 5, 6, 7 et 8 restent possibles. Aucune constante c < 2 n'est démontrée, et aucun m ≥ 2 n'est connu avec R(3, m) < 2^m.

## O5 · Témoins plantés trop lâches — acceptée en partie

J'accepte le constat. Le critère de `controles_3bits.py` acceptait une écriture plus courte, et les vecteurs plantés étaient tirés modulo P. Le même défaut touchait le témoin à quatre termes de `r33_rang4.py controle`, qui comptait une écriture trouvée avec g₂ parmi les termes plantés, et non l'écriture plantée elle-même. Je n'ai pas modifié ces deux fichiers, qui documentent la version déposée. Un nouveau programme refait les trois sortes de témoins au critère strict (`red/temoins_stricts.py`, sortie `red/sortie_temoins_stricts.txt`), avec des écritures plantées à coefficients entiers de Gauss, donc des vecteurs exacts sous la borne du lemme 1.7 (vérifiée par assertion) :
- trois bits, trois termes, recherche complète : le triplet planté lui-même est rendu, 6 sur 6, sans écriture plus courte ;
- quatre bits, trois termes, g₁ = premier terme planté : les deux autres ont même κ₁ non nul et des κ₂ différents, 6 sur 6 (c'est le test de la classification) ;
- trois bits, quatre termes, {g₁, g₂} = deux termes plantés : même propriété, 6 sur 6 (c'est le test de `r33_rang4.py`).

« En partie » parce qu'aucune preuve ne dépendait de ces témoins, comme le contradicteur le dit lui-même. La complétude des certificats repose sur les lemmes 1.7 et 1.8, démontrés.

## O6 · Attribution de l'écriture à cinq termes — acceptée

Je n'ai lu aucune des deux sources et je ne peux pas citer l'endroit exact. La v2 écrit, dans (M3) : « L'identité à cinq termes est trouvée par les trois explorateurs. Une écriture publiée à cinq termes existe d'après la fiche de cadrage du carnet, qui l'attribue à Laakkonen 2022b et à Koch 2023 ; je n'ai lu aucune des deux sources, je ne peux pas citer l'endroit exact et je n'ai pas comparé les termes. » Koch 2023 est ajouté aux références, avec la même réserve.

## Hors objections

La critique apporte aussi des résultats que la v2 ne reprend pas, parce qu'aucune objection ne les demande : le retrait de H3 (famille (a − δ)^{⊗2}), le retrait de H4 vers le haut (rang 3 avec des phases cubiques) et les indicatrices seules. La v2 se borne à mentionner, dans les sections 3.2 et 4, la contre-épreuve indépendante du contradicteur pour la classification et pour les certificats à trois bits.
