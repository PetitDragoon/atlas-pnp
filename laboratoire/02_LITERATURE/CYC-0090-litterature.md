# CYC-0090 · Littérature

Statut — Dépôt `litterature` de la phase 2, bibliothécaire (agent Claude Opus), 7 décembre 2026. Notes de direction et dossier d'expériences du cycle non lus. Aucun téléchargement, aucun code tiers exécuté, aucune donnée du projet dans les requêtes.
Marques : [lu] page ou texte ouvert (on précise quoi) ; [résumé seulement] notice ou extrait ; [de mémoire] non ouvert ; [inférence] déduction du bibliothécaire, vérifiée à la main quand c'est dit, publiée nulle part à sa connaissance.

## Questions et réponses

**La littérature donne-t-elle déjà R(3, 2), le nombre de termes stabilisateurs de deux clauses ternaires ?** Non. Aucune source lue ne donne une écriture en trois termes, ni une preuve qu'il en faut quatre. Rien non plus sur le rang de deux copies de l'état CCZ, l'état voisin le plus étudié. Les sections lisibles de Koch 2023 ne décomposent aucune porte à trois pattes, et le mémoire de Laakkonen ne traite que la clause binaire.

**Quel est l'antécédent le plus proche ?** Le théorème 4.1 de Lovitz et Steffan (Lovitz 2022). Un état à deux qubits qui s'écrit avec deux termes en exige quatre pour deux copies, sauf pour un nombre fini de valeurs du paramètre. La clause binaire est l'une de ces exceptions : c'est l'identité à trois termes de Laakkonen. La question du cycle demande si la clause ternaire est, elle aussi, une exception dans la famille analogue à trois qubits. Le théorème ne le dit pas, et sa méthode est un contrôle fini qui reste à faire.

**Que sait-on pour un grand nombre de clauses ternaires ?** Des minorations qui ne tranchent pas c < 2. Par contraction, R(3, m) ≥ R(2, m), et ce rang est au moins celui de m copies d'un état non stabilisateur à un qubit. Sinha 2026 en tire une minoration en m²/log m. Ryan 2026 annonce une minoration exponentielle, mais avec une constante non calculée et un appui Lean qu'OpenAI déclare non contrôlé. Aucune source ne donne R(3, m) < 2^m.

## Ce que le carnet savait déjà

**État de l'index.** Le manifeste de l'index par le sens (`~/.cache/second-cerveau/pnp/manifeste.json`) date du 7 décembre à 13 h 24. Deux fiches ont été modifiées après, à 17 h 14 et à 17 h 18 : la fiche de cadrage du cycle et celle des graphes de Mycielski. La consigne interdit au bibliothécaire de lancer `mettre_a_jour.sh` : je le signale ici. La fiche de cadrage a été lue directement, dans sa version de 17 h 14.

**Par les mots** (`python3 -B memoire.py mots`) :
- « rang de stabilisateur » : la fiche de cadrage, et la famille 270, hors sujet.
- « stabilisateur » : la fiche de cadrage ; les familles 311, 286, 044, 202, 270 et 318, où il s'agit de stabilisateurs de groupes, hors sujet.
- « phase quadratique » : la fiche de cadrage, la résolution de Szemerédi par les normes de Gowers, la fiche 65, les familles 227, 228, 023, 144, 188, 130, 326, 006 et 229.
- « CCZ » et « clause ternaire tenseur » : la fiche de cadrage seule. « Toffoli » : les familles 274 et 279, qui parlent de circuits quantiques, pas de rang.
- « CNF-XOR comptage » : les fiches 19, 17, 15, 22, 26, 60, 16 et 43, les familles 112 et 378, la veille pequalnp sur les circuits.
- « parités clauses comptage » : les fiches 19, 17, 22 et 23, les grilles de parités, les écarts de degrés, les symétries des contraintes, la fiche de cadrage, la famille 126, la fiche 43, la résolution « taille par la largeur ».
- « clause binaire trois termes » : la fiche des deux minima sur 2-CNF, la fiche de cadrage, les fiches 61 et 62.
- `rg` dans `fiches/` : « Laakkonen », « rang de stabilisateur » et « CCZ » ne sortent que dans la fiche de cadrage ; « boîte H » et « H-box » nulle part ; « Lovitz » seulement dans la fiche de cadrage (la famille 328 est un faux positif, Karlovitz).

**Par le sens** (`mots_sens.py`, -k 10) :
1. « Combien de termes stabilisateurs faut-il pour écrire le produit de deux clauses à trois littéraux ? » : la fiche de cadrage (section « Suite »), les quatre règles et deux lampes, la fiche 23, les règles ternaires dans la nature, le dépôt 45ck, la fiche 61, les deux minima quaternaires en Lean, la glace pondérée à trois états, les familles 007 et 309.
2. « Quel est le rang de stabilisateur exact d'un état magique CCZ ou Toffoli et de ses copies ? » : la fiche de cadrage (section « La porte »), les familles 272, 177, 311, 210 et 055, la glace pondérée, le concept « Choisir le modèle de calcul », la glace à flèche forcée, la famille 245.
3. « Comment compter les solutions d'un système de parités avec des clauses en sommant des phases quadratiques sur des sous-espaces affines ? » : les fiches 17 et 22, la fiche de cadrage, la résolution d'ETH par déformation et interpolation, les fiches 16, 19, 39 et 15, les concepts « Compter les solutions » et « Décider si une solution existe ».
4. « Quelle borne inférieure prouve qu'une fonction booléenne ne s'écrit pas avec peu de termes affines à phase quadratique ? » : la résolution de la sensibilité, le concept « Borner les ressources nécessaires », la fiche de cadrage (« Non vérifié »), le blocage de la séparation algébrique sur les bits, les résolutions arbres algébriques, Szemerédi, Williams et Kneser, la veille sur la barrière de localité.

**Lues en entier** : la fiche de cadrage, les fiches 17, 19 et 22. **Lues sur leur en-tête et leurs questions-réponses** : les familles 272, 177 et 379, les résolutions ETH et sensibilité, les règles ternaires dans la nature, le blocage de la séparation algébrique. Les autres résultats sont hors sujet d'après leur titre et leur passage cité. Le registre des affirmations et la mémoire des échecs ne contiennent rien sur le rang de stabilisateur ni sur le tenseur de clause.

**Le carnet savait :**
- l'identité à trois termes pour deux clauses binaires, son antériorité (Laakkonen 2022b, équations (6.32) et (6.33)), et la borne à cinq termes pour trois clauses binaires (6.34 et 6.35), lues par le lead le 7 décembre ;
- que la clause ternaire s'écrit avec une variable auxiliaire signée et trois étoiles, et que la décomposition publiée de trois étoiles coûte cinq termes (calcul du lead, non relu) ;
- que la fonction (−1)^{δ₀} sur trois bits est de degré trois, et que le rang approché de CCZ (étendue 16/9, Bravyi 2019) ne donne pas de comptage exact ;
- que les bornes inférieures de rang exact connues (Peleg 2022, Lovitz 2022) sont trop faibles pour exclure un gain ;
- qu'un gain sur le #SAT de largeur non bornée est exclu sous SETH (Jain 2026), donc qu'un gain éventuel tient à la largeur bornée ;
- par la famille 379, la prépublication d'OpenAI sur le spectre asymptotique des tenseurs (BIB-05143), employée pour un autre usage : un prix commun aux termes de faible rang.

**Il ne savait pas :** le théorème 4.1 de Lovitz et Steffan, que la clause binaire est une exception de ce théorème, la minoration par contraction R(3, m) ≥ R(2, m), les annonces de 2026 (Ryan 2026, Sinha 2026 relu sous cet angle), le contenu des chapitres 1 à 5 de Laakkonen 2022b et de la section 3.2 de Koch 2023.

## Identification : les termes élémentaires sont les états stabilisateurs non normalisés

**Énoncé publié.** Dehaene et De Moor décrivent les coefficients des états stabilisateurs par des formes linéaires et quadratiques binaires (Dehaene 2003, [résumé seulement]). Peleg, Shpilka et Volk écrivent les états stabilisateurs comme des fonctions quadratiques sur des sous-espaces affines de F₂ⁿ (Peleg 2022, [résumé seulement]). La forme exacte, un vecteur proportionnel à Σ_{x∈A} i^{ℓ(x)} (−1)^{q(x)} |x⟩ avec A affine, ℓ linéaire et q quadratique, est donnée par Van den Nest 2010 et rappelée par Lovitz et Steffan (section 2) [de mémoire pour Van den Nest ; lu par extrait pour Lovitz 2022].

**Contrôle à la main de la traduction** [inférence, vérifiée].
- La convention de l'énoncé lit ℓ(x) ∈ {0, 1} comme un entier. L'autre convention, i^{Σ ℓⱼxⱼ}, donne le même ensemble de fonctions. En effet i^{a⊕b} = i^a · i^b · (−1)^{ab}, et le terme correctif est quadratique.
- Les coefficients c_j absorbent la normalisation et la phase globale. Donc **R(f) est exactement le rang de stabilisateur χ du vecteur Σ_x f(x)|x⟩**.
- Un état stabilisateur réel à une phase près a ℓ constant sur A, car un ℓ non constant prend la valeur i sur la moitié de A. Les termes réels de l'énoncé, 1_A(−1)^q avec coefficient réel, sont donc les états stabilisateurs réels. R_ℝ est le rang de stabilisateur réel, celui que Bravyi, Smith et Smolin ont cherché numériquement (Bravyi 2016, annexe B, recherche restreinte aux états stabilisateurs réels).
- Pour f réelle, on a R_ℝ(f) ≤ 2 R(f). Partie réelle d'un terme c·1_A i^ℓ(−1)^q : Re(c)·1_{A∩{ℓ=0}}(−1)^q − Im(c)·1_{A∩{ℓ=1}}(−1)^q, soit deux termes réels.

**Dictionnaire des objets.**
- **C_k est une boîte H d'arité k et d'étiquette 0** du calcul ZH, à des négations près. Laakkonen 2022b, § 3.1 [lu, texte extrait] : une clause est un ET dont les entrées et la sortie sont niées, et elle se simplifie en une boîte H d'étiquette 0 avec k pattes. La boîte H d'étiquette a vaut 1 partout sauf a au point 1…1. Avec a = 0 et des négations sur les k pattes, on obtient 1 − δ₀ = C_k.
- **CCZ.** L'étiquette −1 donne 1 − 2δ_{111}, l'état CCZ. Après des négations, c'est (−1)^{δ₀}. D'où C₃ = ½(1 + (−1)^{δ₀}), comme le dit l'énoncé.
- **Toffoli et porte ET.** L'état de la porte ET, Σ |a, b, ab⟩, s'obtient de l'état CCZ par une porte de Hadamard sur la troisième patte. C'est une opération de Clifford : même rang. CCZ, Toffoli et porte ET ont tous rang 2. Ils ne sont pas équivalents à C₃ par une opération de Clifford, car les modules des coefficients diffèrent (de mémoire pour la classification ; non vérifié).
- **Famille commune** [inférence] : ψ_β = 1 + β δ₀ sur F₂³. On a C₃ = ψ_{−1}, et l'état CCZ (à des négations près) est ψ_{−2}.

## Le théorème antérieur le plus général retenu

### A. Pour la question finie : Lovitz et Steffan, théorème 4.1

**Source.** B. Lovitz et V. Steffan, *New techniques for bounding stabilizer rank*, Quantum 6, 692 (2022), arXiv 2110.07781, version 2 du 13 avril 2022 (Lovitz 2022). [lu : page de résumé ; section 4, énoncé et preuve, lus en extraits par un agent sur la copie ar5iv.]

**Énoncé.** Pour α complexe non nul, soit ψ_α = e₀₀ + α(e₀₁ + e₁₀), à normalisation près, sur deux qubits. Alors χ(ψ_α) = 2, et χ(ψ_α^{⊗2}) = 4 pour tout α sauf un nombre fini, en particulier pour tout α transcendant sur ℚ. Les auteurs le présentent comme le plus petit exemple possible de rang multiplicatif : pour un état à un qubit, on a toujours χ(φ ⊗ φ) ≤ 3.

**Méthode.** Il n'y a qu'un nombre fini d'états stabilisateurs à une phase près. Il suffit donc de montrer que, pour trois états stabilisateurs fixés, seuls un nombre fini de α placent ψ_α^{⊗2} dans leur espace engendré. On écrit les coefficients sur ℚ(i). Une sous-matrice 3 × 3 singulière impose une relation ℚ(i)-linéaire entre 1, α et α², vraie pour un nombre fini de α au plus. Sinon, une analyse des supports conclut : aucune union de trois sous-espaces affines n'a la structure requise. L'ensemble exceptionnel n'est pas identifié, et aucune recherche par ordinateur n'est mentionnée.

**Hypothèses.** Deux qubits, une famille à un paramètre, un α générique. Le théorème ne dit rien d'une valeur particulière de α, ni d'un état à trois qubits.

### B. Pour la croissance : contraction et minorations asymptotiques

- **Contraction par un terme élémentaire** [classique, de mémoire ; vérifié sur les cas employés]. Le produit de deux termes élémentaires est élémentaire : intersection de sous-espaces affines, et i^{ℓ₁}i^{ℓ₂} = i^{ℓ₁⊕ℓ₂}(−1)^{ℓ₁ℓ₂}. La somme partielle d'un terme élémentaire sur une partie des variables est nulle ou proportionnelle à un terme élémentaire. C'est la fermeture des états stabilisateurs par projection sur un état stabilisateur ; la somme totale est le lemme 2 de l'annexe A de Bravyi 2016 [lu par extrait]. Donc f ↦ Σ_y e(y) f(x, y) ne fait pas croître le rang.
- **Sinha et Lovitz** (Sinha 2026, arXiv 2610.06819, version 1 du 5 octobre 2026) [résumé seulement]. Le rang approché de ψ^{⊗n} est Ω(n²/log n) pour tout état ψ non stabilisateur à un qubit. Représenter exactement le ET à n bits par des phases quadratiques demande Ω(n²/log n) termes.
- **Ryan 2026** (dépôt GitHub, contrôles du 25 novembre 2026, non relu par des pairs) [lu : énoncé et dépendances sur la page du dépôt, preuve non lue]. Pour tout vecteur ψ non stabilisateur sur un nombre fini de qubits, il existe c > 0 avec χ(ψ^{⊗n}) ≥ 2^{cn}. La constante c n'est pas calculée. La preuve dépend du théorème `matrix_spectral_plane` de la prépublication d'OpenAI sur le spectre asymptotique des tenseurs (BIB-05143), dont la formalisation Lean est déclarée « unchecked » par le catalogue d'OpenAI. Selon la consigne du carnet sur le Lean d'OpenAI, je n'ai lu que l'énoncé.

## Traduction dans le modèle du cycle

**Pinceaux de deux termes** [inférence, vérifiée à la main]. Si ψ = a·s₁ + b·s₂ avec s₁ et s₂ élémentaires, alors ψ⊗ψ appartient au carré symétrique de vect(s₁, s₂), qui est de dimension 3. Ce carré est engendré par u ⊗ u pour trois vecteurs u deux à deux non proportionnels du plan. Si le plan contient trois directions élémentaires, on a donc χ(ψ⊗ψ) ≤ 3. C'est l'argument « χ(φ⊗φ) ≤ 3 » de Lovitz et Steffan pour un qubit.

- **k = 2.** Le plan vect(1, δ₀) sur F₂² contient trois directions élémentaires : 1, δ₀ et 1 − 2δ₀ = (−1)^{δ₀}, une phase quadratique. D'où R(2, 2) ≤ 3. C'est exactement l'identité ½ − d⊗d + ½ v⊗v de l'énoncé, et l'équation (6.33) de Laakkonen 2022b.
- **k = 3.** Le plan vect(1, δ₀) sur F₂³ ne contient que **deux** directions élémentaires, 1 et δ₀. Preuve : si g = a + bδ₀ avec a, b ≠ 0, alors pour a + b = 0 le support a 7 points, ce qui n'est pas une puissance de 2. Sinon le support est F₂³ tout entier, et g/a vaut 1 sur sept points et ω ≠ 1 en 0. Une forme ℓ non nulle est impaire sur exactement quatre points, ce qui contredit la constance sur sept points ; donc ℓ = 0. Ensuite q serait constant hors de 0, donc q = cste + δ₀, qui est de degré 3. Contradiction. Cela confirme le calcul du lead (« aucun troisième terme dans l'espace symétrique engendré par 1 et d »).
- **Lien avec Lovitz 2022.** Le plan vect(e₀₀, e₀₁ + e₁₀) de leur théorème ne contient lui aussi que deux directions élémentaires : e₀₀ + μ(e₀₁ + e₁₀) a un support de trois points. Ce théorème est donc le pendant, à deux qubits, de la situation de C₃. Or ψ₁ = e₀₀ + e₀₁ + e₁₀ est la clause binaire C₂ après négation des deux variables. Comme R(2, 2) ≤ 3, **α = 1 appartient à l'ensemble exceptionnel** du théorème 4.1 [inférence, vérifiée]. Le mécanisme : C₂ appartient aussi à un autre plan, vect(1, δ₀), qui a trois directions élémentaires.
- **Conséquence pour C₃** [inférence]. Une écriture de C₃⊗C₃ en trois termes, si elle existe, n'est pas de la forme « trois carrés dans le plan vect(1, δ₀) ». Elle demanderait soit un autre plan contenant C₃ avec trois directions élémentaires, soit des termes hors de tout carré symétrique, qui se compensent. La littérature lue ne dit pas si C₃ appartient à un autre plan de deux termes élémentaires.

**Contractions qui relient les rangs** [inférence, vérifiée sur les valeurs].
- C₃(x₁, x₂, 0) = C₂(x₁, x₂) : c'est la contraction par δ_{x₃=0}, un terme élémentaire. Appliquée bloc par bloc, elle donne **R(2, m) ≤ R(3, m)**, et plus généralement R(k − 1, m) ≤ R(k, m).
- Σ_{x₂} C₂(x₁, x₂) vaut 1 en x₁ = 0 et 2 en x₁ = 1. C'est l'état φ = |0⟩ + 2|1⟩, non stabilisateur car ses deux coefficients non nuls n'ont pas le même module. Donc R(2, m) ≥ χ(φ^{⊗m}).
- Laakkonen 2022b emploie ce même vecteur sans le nommer ainsi [inférence d'après les nombres de branches du théorème 7.1, diagrammes illisibles]. Son tenseur « H_state » (une clause dont une variable n'apparaît qu'une fois) a pour cube une décomposition à quatre termes, et pour puissance quatrième une à cinq termes. C'est la borne du carré symétrique pour un état à un qubit.

## Déduction de la cible, ou première implication non justifiée

**Question 1, R(3, 2).**
- Ce que la littérature donne : 2 ≤ R(3, 2) ≤ 4 (énoncé), et R(3, 2) ≥ R(2, 2) par contraction.
- R(2, 2) ≥ 3 n'est établi dans aucune source lue. Laakkonen 2022b trouve trois termes par recherche et ne prouve pas l'optimalité. La seule minoration publiée qui s'applique à m = 2 est donc la triviale, R(3, 2) ≥ 2.
- **Première implication non justifiée :** « l'analogue à trois qubits du théorème 4.1 de Lovitz et Steffan vaut pour la famille ψ_β = 1 + βδ₀, et β = −1 n'est pas exceptionnel ». Aucune des deux moitiés n'est publiée. La seconde ne peut pas venir d'un argument générique : à deux qubits, la clause est justement une exception.
- La méthode de Lovitz et Steffan ramène la question à un contrôle fini sur les triplets d'états stabilisateurs à six qubits. La formule classique du nombre d'états stabilisateurs, donnée de mémoire, en compte 2⁶·(3·5·9·17·33·65) = 315 057 600 à une phase près, avant réduction par les symétries.
- **Pour les explorateurs**, deux pistes de minoration lues dans la littérature. D'abord l'analyse des supports de Lovitz et Steffan : le support de C₃⊗C₃ est (F₂³∖0)², 49 points, et une union de trois sous-espaces affines ne compense qu'aux intersections. Ensuite le lemme 3 de Qassim 2021, qui exclut le rang 2 pour un état précis. Côté majoration, un autre plan de deux termes contenant C₃ suffirait (critère ci-dessus).
- La stabilité galoisienne (Russo 2026) ne sert pas ici : C₃ a des coefficients rationnels.

**Question 2, R(2, 3).** Majorant : R(2, 3) ≤ 5, Laakkonen 2022b, équations (6.34) et (6.35), trouvées par recuit simulé [lu par le lead]. Minorant : R(2, 3) ≥ R(2, 2), en contractant un bloc par un terme élémentaire de produit scalaire non nul avec C₂, par exemple la constante 1. Aucune source lue ne dit si R(2, 3) vaut 4 ou 5. Le théorème 7.1 de Laakkonen suppose qu'aucune annulation ne se produit et n'affirme pas l'optimalité.

**Question 3, version réelle.** On a R ≤ R_ℝ ≤ 2R pour une fonction réelle (inférence vérifiée plus haut). L'identité de paire est réelle (coefficients ½, ½, ±1 ; termes 1, d⊗d et v⊗v), donc R_ℝ(2, 2) ≤ 3. Pour les décompositions (6.34) et (6.35), les coefficients ¼ sont réels, mais la nature des termes n'est pas lisible dans le texte extrait : non vérifié. Rien sur R_ℝ(3, 2) au-delà de 2 ≤ R_ℝ(3, 2) ≤ 4.

**Question 4, croissance.**
- Minorations : R(3, m) ≥ R(2, m) ≥ χ(φ^{⊗m}) = Ω(m²/log m), par Sinha 2026 [inférence sur un résumé]. Ryan 2026 annonce R(3, m) ≥ 2^{cm}, avec c > 0 non calculé, sous la réserve Lean dite plus haut.
- Majorations : seulement 2^m. Le théorème 2 de Bravyi 2019 donne pour m ≤ 5 la dimension du carré symétrique de ℂ⁸, soit 36 pour m = 2, ce qui ne sert à rien ici.
- Aucune source ne donne m ≥ 2 avec R(3, m) < 2^m, ni de constante c < 2. Pour comparaison, la largeur deux a la base 5^{1/3} ≈ 1,71 par clause (Laakkonen 2022b ; exposant 0,774 de Koch 2023).
- Si l'on prouvait R(3, 2) = 4, la littérature ne dit pas ce que la preuve donne pour m = 3. La méthode de Lovitz et Steffan est écrite pour deux copies seulement.

**Koch 2023 décompose-t-il une porte à trois pattes ?** Pas dans les parties lisibles. Le lemme 2 (section 3.2) décompose en deux termes des arêtes étoiles qui partagent une même araignée. Appliqué à la clause ternaire écrite avec une araignée de phase π et trois étoiles (lemme 5.8 de Laakkonen 2022b), il redonne l'écriture triviale à deux termes. Les décompositions (D4) et (D5), à quatre termes avec β = 2/3, portent sur des étoiles reliées à des araignées de phase ±π/2. Les auteurs précisent que la version de phase π « se simplifie en un état de Clifford ». (D2) et (D3) sont attribuées au travail antérieur sur le comptage en calcul ZH. Les sections 3.3 à 6, les annexes et la bibliographie restent non lues : le rendu HTML est tronqué par l'outil vers 400 000 caractères, en ar5iv comme sur arXiv, et la version publiée est payante (Physica Scripta, vol. 99, nº 10, article 105122, sous le titre « Contraction of ZX diagrams with triangles via stabiliser decompositions »).

## Autres sources examinées et leurs limites

- **Laakkonen 2022b**, chapitres 1 à 5 [lu, texte extrait par Ghostscript dans un dossier temporaire ; diagrammes illisibles]. § 3.1 : clauses = boîtes H d'étiquette 0. Lemme 5.8 : clause d'arité k = araignée de phase π et boîtes H binaires d'étiquette 0 (« généralise l'axiome BW du calcul ΔZX »). § 5.3 : #kSAT en O(poly·2^{0,3068(n+m)}), et #4SAT en O(poly·1,8803^m). § 6.2.2 : idée des annulations dans un produit, attribuée à Kocia 2022. § 6.3 : décompositions pour la clause binaire et pour H_state et H±_link seulement. **Aucune décomposition de clause ternaire.**
- **Codsi 2022** [lu : table des matières ; recherche plein texte]. Portes T, états chat et étoiles au sens de « porte T entourée de portes T ». Toffoli n'apparaît que comme construction à sept portes T et comme porte ajoutée (lignes 1672 et 2118 du texte extrait). Rien sur la clause. Confirme la lecture du lead.
- **Bravyi 2019** [lu par extraits, première moitié]. Étendue ξ(CCZ) = 16/9, multiplicative jusqu'à trois qubits. Borne par le nombre de transversalité de l'hypergraphe des CCZ seulement « anticipée ». « Nous n'avons aucune technique pour prouver des minorations superpolynomiales inconditionnelles. » Aucune valeur exacte pour CCZ ni pour CCZ⊗CCZ.
- **Bravyi 2016** [lu par extraits]. Majorants 2, 3, 4, 6 et 7 pour χ(H^{⊗n}), n = 2 à 6, par recherche heuristique, optimalité seulement conjecturée. Minoration Ω(√n). Rien sur CCZ.
- **Qassim 2021** [lu par extraits]. États à un qubit et états chat ; lemme 3, χ(cat₅) > 2. Rien sur CCZ.
- **Peleg 2022** [résumé seulement]. Minoration Ω(n) pour les états magiques à un qubit ; représentation des états stabilisateurs en fonctions quadratiques sur des sous-espaces affines.
- **Kissinger 2022** [résumé seulement]. Décompositions partielles pour les portes T. **Kissinger 2022b** [de mémoire]. Algorithme « décomposer puis simplifier » repris par Laakkonen.
- **Kocia 2022** [résumé seulement]. États T seulement.
- **Labib 2026** [résumé seulement]. Orbites qutrits ; ni CCZ ni Toffoli.
- **Russo 2026** [lu : page de la demande de fusion]. Minoration par stabilité galoisienne pour un état qutrit, avec vérification numérique ; la méthode est rattachée à Lovitz 2022.
- **Vollmeier 2025** [lu en partie, chapitres 1 à 3]. Mémoire annonçant de nouvelles décompositions d'états faits d'arêtes étoiles, pour les portes à plusieurs contrôles. Le chapitre « This Work » n'a pas été atteint (page tronquée) : c'est la source non lue la plus susceptible de contenir une boîte H ternaire.
- **Ebrahimi** (mémoire « CCZ Magic », université du Texas à Austin, année non confirmée) [README du dépôt lu]. Annonce χ = 2 pour D|+⟩^{⊗n}, avec D circuit diagonal de portes Z, CZ et CCZ et n ≤ 5, sans méthode ni preuve. Deux CCZ disjoints demandent six qubits : CCZ⊗CCZ est hors de cette annonce.
- **Kalra 2026, Dutt 2026, Codsi 2026, Bevins 2026** [résumés seulement]. Rang approché, tomographie, largeurs, états à un qubit : rien sur la cible.
- **Wei 2026, Reardon-Smith 2026** [résumés seulement]. Rangs gaussiens, pas rang de stabilisateur. Reardon-Smith rappelle que les meilleures minorations publiées du rang de stabilisateur sont quadratiques.

## Non vérifié

- L'énoncé exact de la forme normale (Van den Nest 2010, Dehaene 2003) n'a pas été relu dans le texte ; il est confirmé seulement par les résumés de Dehaene 2003 et Peleg 2022, et par l'extrait de la section 2 de Lovitz 2022.
- Le lemme de contraction (somme partielle d'un terme élémentaire) est classique, de mémoire, et non relu dans une source.
- La formule du nombre d'états stabilisateurs à six qubits est donnée de mémoire.
- Le théorème 4.1 de Lovitz 2022 a été lu par un agent sur ar5iv, en extraits, et non relu ligne à ligne.
- Laakkonen 2022b : identité du tenseur H_state, déduite des nombres de branches ; nature réelle des termes de (6.34) et (6.35).
- Koch 2023 : sections 3.3 à 6, annexes, bibliographie ; contenu exact de (D4) et (D5).
- Vollmeier 2025, chapitre 4 « This Work » et conclusion.
- Ryan 2026 : la preuve et l'appui Lean d'OpenAI (non contrôlé selon OpenAI) ; aucune relecture par des pairs.
- Sinha 2026 : lu au résumé seulement ; la conséquence Ω(m²/log m) pour R(3, m) est une inférence.
- Mémoire « CCZ Magic » : auteur, année, méthode de l'annonce n ≤ 5.
- La non-équivalence de Clifford entre C₃ et CCZ n'est pas prouvée ici. L'argument des modules vaut pour les opérations de Clifford unitaires, qui préservent la norme et envoient états stabilisateurs sur états stabilisateurs ; c'est un argument de mémoire.
- Kissinger 2022b : identifiant arXiv et revue donnés de mémoire.

## Sources

Statut par travail ; détail dans `memoire/bibliographie-a-integrer/2026-12-07-cyc90-litterature.csv`. Les lignes « MISE À JOUR » de ce fichier mettent à jour des travaux déjà présents dans la bibliographie maîtresse.

- Lovitz 2022 [lu en extraits : résumé, section 4] · Laakkonen 2022b [lu : chapitres 1 à 5 en texte extrait, en plus des chapitres 6 et 7 lus par le lead] · Koch 2023 [lu en partie : section 3.2 en extraits ; 3.3 à 6 non lues] · Codsi 2022 [lu : table des matières, recherche plein texte]
- Bravyi 2016 [lu en extraits] · Bravyi 2019 [lu en extraits] · Qassim 2021 [lu en extraits] · Peleg 2022 [résumé seulement] · Sinha 2026 [résumé seulement] · Ryan 2026 [lu : énoncé du dépôt]
- Dehaene 2003 [résumé seulement] · Van den Nest 2010 [de mémoire] · Kissinger 2022 [résumé seulement] · Kissinger 2022b [de mémoire] · Kocia 2022 [résumé seulement]
- Labib 2026, Kalra 2026, Dutt 2026, Wei 2026, Reardon-Smith 2026, Bevins 2026, Codsi 2026 [résumés seulement] · Vollmeier 2025 [lu en partie] · Russo 2026 [lu] · mémoire « CCZ Magic » d'Ebrahimi [README lu]
- Déjà au carnet et non rouverts : Ehrenfeucht 1990 (somme d'une phase quadratique), Jain 2026, la prépublication d'OpenAI sur le spectre asymptotique des tenseurs (BIB-05143).

## Provenance et coûts

- Bibliothécaire : un agent Claude Opus, contexte neuf. Recherche dans le carnet : 9 requêtes par les mots, 6 recherches `rg`, 4 requêtes par le sens.
- Web : 7 recherches. 35 lectures de pages, soit 27 pages distinctes, dont une refusée (dépôt de l'université du Texas, HTTP 403). Les pages longues (HTML de Koch 2023 et de Vollmeier 2025) ont été lues par tranches.
- Aucun PDF ouvert sur le web, aucun téléchargement, aucun code tiers exécuté.
- Deux mémoires de la bibliothèque locale ont été lus en texte par Ghostscript, avec une sortie dans le dossier temporaire de session, hors du projet.
- Fichiers créés : ce dépôt et `memoire/bibliographie-a-integrer/2026-12-07-cyc90-litterature.csv`.
