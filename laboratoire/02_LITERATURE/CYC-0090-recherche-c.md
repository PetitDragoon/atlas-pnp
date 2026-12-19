# CYC-0090 · Seconde recherche, avec les mots de l'explorateur C

Statut — Dépôt `recherche-c` de la phase 5, 7 décembre 2026. Intervenant distinct de l'explorateur C, du bibliothécaire et de la direction (agent Claude Opus, contexte neuf). Lu : l'énoncé, le rapport de C, le dépôt `litterature` du bibliothécaire. Non lus : les rapports des explorateurs A et B. Les calculs de C n'ont pas été refaits : ce dépôt cherche l'antériorité, il ne vérifie pas la preuve.
Index par le sens : manifeste du 7 décembre à 18 h 40, postérieur à la dernière fiche modifiée (18 h 36). Il est donc à jour.
Marques : [lu] page ou texte ouvert (on précise quoi) ; [résumé seulement] notice, page de résumé ou extrait rendu par un outil de recherche ; [de mémoire] non ouvert ; [inférence] rapprochement fait ici, publié nulle part à ma connaissance.

## Questions et réponses

**L'idée centrale de C, minorer un rang en restreignant une écriture optimale à des copies dont on connaît toutes les écritures optimales, puis en recollant, était-elle connue ?** Oui pour le principe, en rang tensoriel. Chen et Friedland (Chen 2018) prouvent que W⊗W a rang 8 de cette façon : ils restreignent une écriture supposée à 7 termes à des tranches, ils contraignent les écritures minimales des tranches par l'unicité de Kruskal, puis ils concluent par contradiction. C'est la « méthode de substitution » du rang tensoriel (Alexeev 2011 ; version de bord, Landsberg 2016). Aucune source lue ne l'applique au rang de stabilisateur, et le carnet ne la contient pas.

**Les résultats de C sont-ils publiés ?** En partie. Les deux écritures à trois termes de deux clauses binaires sont les équations (6.32) et (6.33) de Laakkonen 2022b. Les deux écritures à cinq termes de trois clauses binaires correspondent, par leurs coefficients, à (6.34) et (6.35) [inférence : les diagrammes sont illisibles]. Trois résultats ne sont pas retrouvés : le fait qu'il n'y ait exactement que deux écritures, le théorème A (R(C_j ⊗ C_k) = 4 dès que max(j, k) ≥ 3) et l'hypothèse de doublement.

## Ce que le carnet savait déjà

### Par les mots

`python3 -B memoire.py mots` :
- « rigidité restriction » : les familles 071, 203 et 257 et la fiche « prouver une absence ». Elles sont hors sujet : la rigidité y est géométrique ou combinatoire.
- « décomposition optimale unique » : les familles 092, 085, 128, 171, 104 et 379. Seule la famille 379 parle de tenseurs, et pour un autre usage (un prix commun aux termes de faible rang).
- « restriction sous-espace affine rang » : la famille 165, hors sujet.
- « recollement » : les fiches 22, 26 et 64 (recoller des sous-arbres ou des blocs de clauses, au sens du comptage et non du rang), la fiche de cadrage `2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct`, et des familles de géométrie.
- « rang stabilisateur multiplicatif » : aucune fiche ne contient tous les mots. La plus proche est la fiche de cadrage. Les autres résultats sont des familles hors sujet.
- « doublement rang » : les familles 268, 043 et 380, hors sujet.
- « prolongement état stabilisateur » : la fiche de cadrage seule.
- « Kruskal unicité » : aucune fiche avec les deux mots. Kruskal n'apparaît que dans la fiche « écarts de degrés du reste cubique », sous la forme des ombres de Kruskal–Katona, sans rapport.
- « fidélité stabilisatrice » : aucune fiche avec les deux mots. La fiche de cadrage cite l'étendue 16/9 de CCZ.

`rg -il` dans `fiches/` :
- « rigidit » : des familles de géométrie, la fiche « prouver une absence ».
- « recoll » : des familles de topologie et de géométrie.
- « Kruskal » : la fiche des écarts de degrés seulement.
- « multiplicativ » : des fiches sans rapport avec le rang de stabilisateur.
- « doublement » : des familles hors sujet.
- Aucun résultat pour « unicité de la décomposition », « fidélité stabilis », « boîte H », « substitution method », « méthode de substitution » et « 2^{m−1} ».
- Un `rg` plus ciblé (« rang … multiplicati », « produit des rangs », « sous-multiplicati ») ne rend que la fiche de cadrage, lignes 72, 88 et 122.

### Par le sens

`mots_sens.py`, -k 10, six questions :
1. « Restreindre une écriture optimale à un sous-espace affine donne une écriture optimale de la restriction ; si ces écritures sont rares et classées, on recolle copie par copie » : la fiche de fond 05 (circuits, « Ce qui a débloqué »), les familles 124, 092, 324, 353, 047 et 285, le concept « Restreindre les entrées ou les opérations », la fiche 27 et la fiche de cadrage. La fiche 05 a été lue sur sa section « Ce qui a débloqué ». Elle décrit les restrictions affines contre les disperseurs affines, pour éliminer des portes dans un circuit. C'est une parenté de geste (restreindre à un sous-espace affine pour minorer), mais sans écriture optimale ni recollement.
2. « La décomposition de rang minimal d'un tenseur est-elle unique, et cette unicité sert-elle à minorer le rang d'un produit ? » : la fiche de cadrage (section « Suite »), le blocage « accélérer 3-SAT » (section T3, rang de bord), les familles 193, 297, 379, 265, 063 et 086, la fiche 16 et la résolution VP ≠ VNP. Ont été lues la section T3 et les en-têtes des familles 379, 297 et 193 : aucune ne traite de l'unicité d'une décomposition.
3. « Le rang de stabilisateur d'un produit tensoriel est-il le produit des rangs, ou double-t-il quand on ajoute une clause ternaire ? » : la fiche de cadrage (section « La porte »), les fiches 39, 69, 32 et 56, les familles 208, 193, 254 et 265, la glace à sites ternaires. Seule la fiche de cadrage est pertinente.
4. « Combien d'écritures à trois termes stabilisateurs a le produit de deux clauses binaires ? » : la fiche de cadrage (section « Suite »), les fiches 55, 61 et 23, les familles 165, 107, 007 et 294, les deux minima quaternaires en Lean, les règles ternaires dans la nature. Seule la fiche de cadrage répond, par la citation de Laakkonen.
5. « Comment prolonger un état stabilisateur d'un sous-espace à un sous-espace de dimension un de plus ? » : les familles 198, 367, 315, 264, 286, 223, 297, 312 et 325, et la fiche de cadrage. Ce ne sont que des rapprochements de vocabulaire.
6. « Une boîte H ternaire d'étiquette zéro est-elle équivalente à l'état CCZ par une opération de Clifford ? » : la famille 297, la fiche de cadrage (« Témoin »), les familles 004, 034, 269, 303, 272, 291 et 274, le concept « Tester une preuve avec accès à une boîte noire ». Rien n'y répond.

**Lue en entier sur ses sections utiles** : la fiche de cadrage `fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md`, de la section « Ce qui reste ouvert » à la fin.

**Le carnet savait :** l'identité de paire et son antériorité (Laakkonen 2022b, (6.33)), la borne à cinq termes pour trois clauses binaires, l'étendue 16/9 de CCZ (Bravyi 2019), et le calcul du lead selon lequel le plan engendré par 1 et d sur trois bits n'a pas de troisième direction élémentaire. Le dépôt `litterature` du cycle, qui n'est pas une fiche, ajoute Lovitz 2022 (théorème 4.1) et la contraction R(3, m) ≥ R(2, m). Il reprend aussi le calcul du lead et le démontre à la main.

**Il ne savait pas :** la méthode de substitution, la preuve de Chen et Friedland, l'unicité de Kruskal, et la non-multiplicativité du rang tensoriel (Christandl 2018, Shitov 2019). Il ne connaissait aucune des idées propres de C : la classification complète, l'argument des rôles, le lemme de prolongement et l'hypothèse de doublement.

## Requêtes dans la littérature et rendus

Aucune donnée du projet ni nom de personne dans les requêtes, aucun téléchargement, aucun lien PDF ouvert.

Recherches web (12) :
1. « stabilizer rank tensor product strictly multiplicative lower bound uniqueness of optimal decomposition » : Lovitz 2022 (premiers exemples de rang multiplicatif), Heimendahl 2021 (l'étendue n'est pas multiplicative), Kalra 2025. Rien sur l'unicité des écritures stabilisatrices optimales.
2. « "stabilizer rank" CCZ two copies exact rank 4 » : rien sur χ(CCZ⊗CCZ). Labib 2026 est cité pour χ(H^{⊗4}) = 4, obtenu par une recherche exhaustive de triplets.
3. « tensor rank substitution method restriction lower bound Alexeev Forbes Tsimerman » : la méthode de substitution (restreindre à un hyperplan d'un facteur, itérer) et sa version de bord (Landsberg et Michałek ; Bläser et Lysikov).
4. « tensor rank of tensor product of two three-qubit W states is eight » : Chen 2018.
5. « "Tensor rank is not multiplicative under the tensor product" » : Christandl 2018.
6. « stabilizer rank lower bound "restriction" affine subspace … exhaustive search small qubits » : Peleg 2022 et Mehraban 2024. Aucune classification exhaustive publiée.
7. « "stabilizer rank" multiplicative "tensor product" conjecture counterexample … » : Heimendahl 2021 et Qassim 2021 (χ(T^{⊗6}) ≤ 6 par les états chat, qui réfute la valeur 7 conjecturée). Aucune conjecture de multiplicativité pour des états à deux ou trois qubits.
8. « Kruskal theorem uniqueness tensor rank decomposition … » : Lovitz 2023 (généralisation de Kruskal, minorations de rang). Kruskal 1977 est cité par ces pages.
9. « Shitov counterexample to Strassen's direct sum conjecture » : Shitov 2019.
10. « stabilizer decomposition star edges ZH H-box label 0 "2^{n-1}+1" » : Koch 2023 et Vollmeier 2025. Aucune formule générale à 2^{n−1} + 1 termes.
11. « exact stabilizer rank computation … exhaustive enumeration » : seul Labib 2026 décrit une recherche exhaustive (χ(H^{⊗4}) = 4). Aucune classification de toutes les écritures optimales.
12. « CCZ state stabilizer fidelity 9/16 stabilizer extent 16/9 » : Bravyi 2019 donne F(CCZ) = 9/16 et ξ(CCZ) = 16/9.

Une treizième recherche, sur la forme d'un état stabilisateur scindé selon un qubit, n'a rendu aucune source énonçant le lemme ; elle n'est pas comptée parmi les douze ci-dessus.

Pages ouvertes (14 lectures, 12 pages distinctes) :
- arXiv 1708.08578, page de résumé puis copie ar5iv (Chen 2018) ;
- ar5iv 2106.03214 (Peleg 2022, technique de la section 3) ;
- ar5iv 2110.07781 (Lovitz 2022, les 100 000 premiers caractères) ;
- pages de résumé arXiv 1102.0072 (Alexeev 2011), 1712.08660 (Shitov 2019), 1601.08229 (Landsberg 2016), 2305.10277 (Mehraban 2024) et 1705.09379 (Christandl 2018) ;
- deux autres pages de résumé arXiv, ouvertes par erreur (travaux voisins sur le rang tensoriel, sans rapport avec la question) et non citées ;
- la version HTML de Vollmeier 2025, en trois tranches : le chapitre 4 « This Work » n'apparaît toujours pas dans le texte rendu.

Source locale : le mémoire Laakkonen 2022b, déjà présent dans `bibliotheque/11-information-quantique-et-tenseurs/`. Son texte a été extrait par Ghostscript dans le dossier temporaire de session, hors du projet. J'ai lu les pages 70 à 72 (équations 6.31 à 6.38) et le passage de la section 6.2.2 sur les décompositions « not necessarily unique ».

## Idée par idée

### 1. Rigidité par restriction, argument des rôles, recollement

**Retrouvé.**
- **Chen 2018** [lu : page de résumé ; méthode lue sur la copie ar5iv par un outil de lecture, sans relecture ligne à ligne]. Pour minorer rang(W⊗W) ≥ 8, les auteurs supposent une écriture à 7 termes. Ils lui appliquent une forme linéaire sur un facteur, ce qui donne une écriture d'au plus 6 termes de X⊗W, avec X de rang 2. Ils décrivent la structure de toute écriture à 6 termes de X⊗W (proposition 9), à l'aide de l'unicité de Kruskal (lemme 7). Ils concluent par contradiction (théorème 10). Le lemme 6 est un énoncé de rigidité : si un facteur est de rang un, chaque terme d'une écriture minimale de x⊗Y porte x.
  - Ce qui est commun avec C : restreindre une écriture supposée courte, constater que la restriction est encore minimale, puis exploiter la structure imposée aux écritures minimales de la restriction.
  - Ce qui diffère : Chen et Friedland raisonnent sur des produits de vecteurs, avec des tranches linéaires et l'unicité de Kruskal. C raisonne sur des états stabilisateurs, avec des copies affines et une classification exhaustive. De plus, C recolle les contraintes sur toutes les copies qui couvrent l'espace, alors que Chen et Friedland n'emploient qu'une restriction à la fois.
- **Méthode de substitution** (Alexeev 2011 [résumé seulement ; la méthode lui est attribuée par un exposé de Landsberg vu en extrait, la page de résumé ne la nomme pas] ; Landsberg 2016 [résumé seulement] pour la version de bord). C'est le principe général : un rang est au moins le rang d'une restriction à un hyperplan, plus un.
- **Kruskal 1977** [de mémoire] et Lovitz 2023 [résumé seulement] : unicité des décompositions de rang minimal sous des conditions de k-rang. C'est l'ingrédient « les écritures optimales de la copie sont rares et connues ».
- Pour le rang de stabilisateur, **Peleg 2022** [lu : technique de la section 3, par extraits] restreint l'écriture à un sous-espace affine où les supports et les formes linéaires sont constants (assertion 3.3). Cela s'appuie sur le fait, présent aussi chez C (lemme 1), qu'un terme élémentaire restreint reste élémentaire. Leur conclusion vient d'une collision de valeurs, pas d'une classification des écritures optimales. **Mehraban 2024** [résumé seulement] emploie une restriction affine analogue pour le rang approché.
- **Lovitz 2022** [lu : introduction et sections 3 à 5 en extraits par un outil] minore χ(ψ_α^{⊗2}) par une analyse des supports et par l'indépendance sur ℚ(i), sans restriction ni recollement. L'article n'énonce aucun lemme de restriction.
- Dans le carnet, la seule parenté est la fiche de fond 05 (restrictions affines contre les disperseurs affines). C'est le même geste dans un autre modèle.

**Non retrouvé.** Aucune source lue n'applique au rang de stabilisateur l'argument « classer toutes les écritures optimales d'une copie, puis recoller les rôles sur les copies ».

### 2. Classification de C₂ ⊗ C₂ et unicité pour C₃

- **Existence des deux classes : publiée.** Laakkonen 2022b, § 6.3.1, équations (6.32) et (6.33), p. 71 [lu : texte extrait ; coefficients et signes lisibles, diagrammes illisibles]. Il y a deux écritures à trois termes de coefficients ½, ½ et ±1, trouvées par recuit simulé. La seconde avait déjà été trouvée à la main par van de Wetering. [Inférence] (6.33), de signe −, est l'écriture 𝒦₁ de C, comme le dit la fiche de cadrage. (6.32), de signe +, correspond par ses coefficients à 𝒦₂ = { δ⊗δ, ½ v⊗1, ½ 1⊗v } ; les diagrammes ne sont pas lus.
- **Complétude (« exactement deux », aucune écriture à deux termes) : non retrouvée.** Laakkonen écrit que les décompositions ne sont « not necessarily unique » (§ 6.2.2). Il ne prouve ni l'optimalité ni la liste complète.
- **Recherche exhaustive certifiée comme méthode : publiée pour un autre état.** Labib 2026 annonce χ(H^{⊗4}) = 4 par une recherche exhaustive de triplets, distribuée avec la bibliothèque `stabrank` [résumé seulement, extrait d'une page de recherche].
- **Unicité de l'écriture à deux termes de C₃ : en partie dans le carnet.** La fiche de cadrage note le calcul du lead : aucun troisième terme dans le plan engendré par 1 et d. Le dépôt `litterature` le démontre à la main : le plan vect(1, δ₀) sur 𝔽₂³ n'a que deux directions élémentaires. L'énoncé plus fort de C (toute écriture à deux termes de C₃ est 1 − δ) n'est ni dans le carnet ni dans une source lue.

### 3. Théorème A : R(C_j ⊗ C_k) = 4 dès que j, k ≥ 2 et max(j, k) ≥ 3

Il n'est pas retrouvé. L'antécédent le plus proche reste le théorème 4.1 de Lovitz 2022 : χ(ψ_α^{⊗2}) = 4 pour α hors d'un ensemble fini, sur deux qubits seulement, et la clause binaire est une exception (dépôt `litterature`). Aucune source lue ne donne de valeur exacte pour CCZ⊗CCZ, pour C₃⊗C₃ ou pour une boîte H ternaire d'étiquette 0 tensorisée avec une autre. Bravyi 2019 dit n'avoir aucune technique de minoration inconditionnelle forte [lu par le bibliothécaire]. Vollmeier 2025, la source la plus susceptible de contenir une décomposition de boîte H ternaire, reste illisible au-delà du chapitre 4 (page tronquée par l'outil, trois tentatives).

### 4. Lemme de prolongement

Il n'est retrouvé dans aucune source lue. Le fait voisin est classique [de mémoire] : si un état stabilisateur s'écrit |0⟩a + |1⟩b avec a et b non nuls, alors b = κ·P a, où P est un opérateur de Pauli et κ ∈ {±1, ±i}. La forme κ · h(y + a) · (−1)^{λ(y+a)} de C en est la traduction dans les coordonnées de l'énoncé [inférence]. Une recherche ciblée n'a rendu aucune source qui l'énonce.

### 5. Identité C₂^{⊗m} = (−1)^m d^{⊗m} + 2^{1−m} Σ_{|S| ≡ m+1 (mod 2)} v^S

- **m = 2 : publiée.** Ce sont (6.32) et (6.33) de Laakkonen 2022b.
- **m = 3 : très probablement publiée.** (6.34) et (6.35), p. 71-72, ont chacune quatre termes de coefficient ¼ et un cinquième terme de signe + ou −. C donne deux variantes de cette forme (¼ (…) − d⊗d⊗d, et d⊗d⊗d + ¼ (…)) [lu : coefficients et signes ; diagrammes illisibles ; identification par inférence].
- **m quelconque et borne R_ℝ(2, m) ≤ 2^{m−1} + 1 : non retrouvées.** Aucune source lue ne l'énonce, et la recherche web 10 ne rend rien. [Inférence] La formule se lit comme la demi-somme de ∏(1 + v) = 2^m C₂^{⊗m} et de ∏(1 − v) = 2^m d^{⊗m}, ce qui en fait probablement un folklore. Elle ne bat 5^{m/3} que pour m ≤ 3.

### 6. Hypothèse de doublement : R(ψ ⊗ C_k) = 2 R(ψ) pour tout ψ et tout k ≥ 3

Elle n'est retrouvée ni comme énoncé ni comme contre-exemple. Voici ce qui l'encadre.
- **Rang de stabilisateur.**
  - Lovitz 2022 donne les premiers exemples publiés d'égalité χ(ψ⊗ψ) = χ(ψ)², et n'énonce aucune conjecture générale de multiplicativité [lu en extraits].
  - L'étendue est multiplicative pour des facteurs d'un, deux ou trois qubits (Bravyi 2019), mais pas en général (Heimendahl 2021) [résumé seulement]. L'étendue n'est pas le rang : ce fait ne transporte rien à R.
  - Ryan 2026 annonce χ(ψ^{⊗n}) ≥ 2^{cn} avec un c non calculé (dépôt `litterature`). Cela ne dit pas si c = 1 pour C₃.
- **Rang tensoriel, analogues mis en garde.**
  - Le rang n'est pas multiplicatif : rang(W⊗W) = 8 < 9 (Christandl 2018 et Chen 2018).
  - Il n'est pas additif sur les sommes directes (Shitov 2019, contre-exemple à la conjecture de Strassen).
  - Chen 2018 prouve pourtant la multiplicativité dans des familles particulières (rang(G(k, 2) ⊗ W) = 3k) et pose en question ouverte des cas comme rang(G(2, 2) ⊗ W ⊗ W) = 16.
  - Les énoncés « le rang double » valent donc dans des familles rigides et tombent en général, ce qui invite à tester l'hypothèse de C sur des ψ intriqués de rang plus grand.

### 7. C₃ n'est pas Clifford-équivalent à |CCZ⟩ (fidélités 7/8 et 9/16)

- **9/16 : publié.** Bravyi 2019 donne F(CCZ) = |⟨+++|CCZ⟩|² = 9/16 et ξ(CCZ) = 16/9 [résumé seulement : extrait rendu par la recherche 12].
- **7/8 pour C₃ et la conclusion de non-équivalence : non retrouvés.** Le dépôt `litterature` arrivait à la même non-équivalence par l'argument des modules, de mémoire et sans preuve. L'argument de C par la fidélité est un invariant différent et explicite.

Verdict — retrouvée par la bibliographie

Portée du verdict, une phrase par idée principale : le principe de rigidité par restriction (restreindre une écriture supposée courte, puis exploiter la structure forcée des écritures minimales de la restriction) est publié en rang tensoriel par Chen 2018 avec l'unicité de Kruskal, sur le fond de la méthode de substitution (Alexeev 2011, Landsberg 2016), mais aucune source lue ne l'applique au rang de stabilisateur ; les deux écritures à trois termes de C₂ ⊗ C₂ et les écritures à cinq termes de C₂^{⊗3} sont dans Laakkonen 2022b, tandis que la complétude de la classification, le théorème A, le lemme de prolongement sous la forme de C, l'identité pour m quelconque, l'hypothèse de doublement et la fidélité 7/8 de C₃ sont non retrouvés après la seconde recherche.

Test — Il y a trois contrôles indépendants, par ordre de coût.
- **Proposition 5 (le pivot).** Faire refaire la classification de C₂ ⊗ C₂ par un programme écrit par un autre intervenant, en arithmétique exacte jusqu'au bout et sans les symétries de C. Une troisième écriture à trois termes, ou une écriture à deux termes, réfuterait C. Retrouver exactement 𝒦₁ et 𝒦₂ la confirmerait.
- **Théorème A.** Le contrôler par une méthode qui ne doit rien à la classification : par exemple, recenser les triplets de supports sur 𝔽₂⁵ pour C₂ ⊗ C₃, à la manière de l'analyse des supports de Lovitz 2022. Ou encore formaliser en Lean l'argument des rôles, en admettant la classification.
- **Hypothèse de doublement.** La confronter au premier ψ intriqué, ψ = C₂ ⊗ C₂ : R(C₂ ⊗ C₂ ⊗ C₃) = 6 la confirmerait ; une écriture vérifiée à 5 termes la réfuterait. Les analogues en rang tensoriel (Christandl 2018, Shitov 2019) rendent un contre-exemple plausible.

## Bibliographie

Les travaux nouveaux sont dans `memoire/bibliographie-a-integrer/2026-12-07-cyc90-recherche-c.csv` : Chen 2018, Christandl 2018, Shitov 2019, Alexeev 2011, Landsberg 2016, Kruskal 1977, Lovitz 2023 et Heimendahl 2021. Les travaux déjà présents dans la bibliographie maîtresse ou dans le registre du bibliothécaire (`2026-12-07-cyc90-litterature.csv`) ne sont pas répétés : Laakkonen 2022b, Lovitz 2022, Peleg 2022, Mehraban 2024, Bravyi 2019, Labib 2026, Qassim 2021, Koch 2023, Vollmeier 2025, Kalra 2025 et Ryan 2026. Pour Mehraban 2024, Labib 2026, Bravyi 2019 et Lovitz 2022, le statut de lecture a avancé ; cette précision figure dans la colonne Remarques des lignes nouvelles, pas dans des lignes de mise à jour.

## Provenance et coûts

- Un agent Claude Opus, contexte neuf. Carnet : 9 requêtes par les mots, 15 recherches `rg`, 6 requêtes par le sens.
- Web : 13 recherches, 14 lectures de pages (12 pages distinctes), aucune refusée.
- Une source locale lue en texte par Ghostscript, avec une sortie dans le dossier temporaire de session.
- Aucun PDF ouvert sur le web, aucun téléchargement, aucun code tiers exécuté, aucun calcul de C refait.
- Fichiers créés : ce dépôt et `memoire/bibliographie-a-integrer/2026-12-07-cyc90-recherche-c.csv`.
