# CYC-0087 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du dossier du bibliothécaire (`02_LITERATURE/CYC-0087-litterature.md`).

Notations du dossier de littérature :
- s(u, v) = Σ_{a∈ℤ/3} x_{u,a} x_{v,a+1} ;
- S(F) = Σ s sur les arcs d'un cycle orienté F ;
- W(F) = 2S(F) − |F| ;
- I est l'idéal engendré par P(G) ;
- ℱ est la famille des (r + 1)(2k + 1) 4-cycles de G_{k,r} (quadrangulation du plan projectif).

## Ce que le carnet savait déjà et qui touche les obligations

- Le carnet n'avait aucune fiche sur le degré du Nullstellensatz pour la coloration. Il avait la fiche de cadrage T3, la fiche Kneser (bornes topologiques du nombre chromatique) et le blocage du certificat (degré qui croît sur les cercles du cycle 32, codage par inclusion-exclusion).
- **Apports du bibliothécaire, rejoués par la direction le 7 décembre.** Programmes dans `07_EXPERIMENTS/CYC-0087/bibliothecaire/`.
  - L'identité 1 = Σ_{F∈ℱ} S(F) + Σ_{e opposée}(s(e) + s(ē) + 1) est exacte dans 𝔽₂[x] pour six couples (k, r).
  - Sur 𝔽₂, le degré du Nullstellensatz vaut 3 pour G_{1,1} et G_{2,1} : le degré 2 échoue.
  - **La cible est donc fausse sur 𝔽₂**, sous réserve de la preuve générale (obligation O1).
- **Sur ℚ**, aucune source ne donne la cible.
  - Romero et Tunçel (2022) exigent une maille g > 12, alors que la maille vaut ici 4.
  - Leur lemme, transposé aux « voisinages biparts », est réfuté sur 𝔽₂ par O1. Toute minoration doit donc employer un ingrédient propre à la caractéristique différente de 2.

## Obligations

| Nº | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| O1.1 | ℱ couvre chaque arête de G_{k,r} exactement deux fois, et le nombre d'arêtes parcourues en sens opposés est impair, pour tous k, r ≥ 1 | définitions | faible | Énumération des faces et décompte, pour k, r ≤ 6 |
| O1.2 | Pour tout 4-cycle F (12 variables), S(F) ∈ I_F, avec une réfutation locale de degré au plus 3 sur 𝔽₂ | O1.1 | faible : cas fini | Calcul du rang ; le certificat local doit être écrit explicitement |
| O1.3 | s(u, v) + s(v, u) + 1 ∈ I, de degré 2, sur 𝔽₂ | aucune | faible | Développement à la main |
| O1.4 | **d_NS^{𝔽₂}(G_{k,r}) ≤ 3 pour tous k, r ≥ 1**, donc d_PC^{𝔽₂} ≤ 3, et égalité si le degré 2 échoue | O1.1 à O1.3 | faible à moyenne : preuve générale de la parité | Calcul exact pour G_{2,1}, G_{3,2}, G_{4,3} ; contrôle négatif sur des graphes 3-coloriables |
| O2.1 | Sur ℚ, W(F) ∈ I pour chaque 4-cycle et W(e) + W(ē) ∈ I pour chaque arête, en degré constant ; par télescopage, W(C₀) ∈ I en degré constant, puisque 2 est inversible | O1.1 | moyenne : signe et orientation du télescopage | Calcul exact de l'appartenance pour G_{2,1} et G_{3,2} sur un grand premier |
| O2.2 | **Majorant sur ℚ** : d_NS^ℚ(G_{k,r}) ≤ c + D_cyc(k), où D_cyc(k) est le degré du Nullstellensatz de P(C_{2k+1}) ∪ {W(C₀)} (« un cycle impair à enroulement nul ») ; et D_cyc(k) = O(k) | O2.1 | moyenne | Calcul de D_cyc(k) pour k ≤ 5 |
| O2.3 | **Minorant sur ℚ** : il existe une fonctionnelle λ sur les monômes multilinéaires de degré ≤ d(k), avec λ(1) = 1 et λ(m·p) = 0 pour deg(m·p) ≤ d(k), et d(k) → ∞ ; par exemple par des lois locales cohérentes de colorations propres sur les ensembles d'au plus d(k) sommets | maille impaire (dossier de littérature, § 2) | **élevée : c'est le cœur ouvert** | Échec de cohérence des marges sur G_{2,1} ou G_{3,2}, ou calcul exact d_NS^ℚ ≤ 3 sur ces graphes |
| O2.4 | Écart de caractéristique : d_NS^{𝔽_p}(G_{k,r}) pour p impair (p = 3 et un grand premier), sur G_{2,1} et G_{3,2} | aucune | moyenne : calcul | Si le degré vaut 3 partout, O2.3 est suspect |
| O3 | Calcul polynomial : d_PC^ℚ(G_{k,k−1}), en majorant par O2.2 et en minorant si O2.3 se transporte | O2.2, O2.3 | élevée | Calcul exact en calcul polynomial sur G_{2,1} |

## Points d'attention

- **Codages.** Les degrés cités par la littérature (Bayer, degré des multiplicateurs) ne se comparent pas directement au codage booléen figé avec la mesure deg(g_p·p). Toute comparaison nomme le codage.
- **Ce qui serait neuf.**
  - Sur 𝔽₂, l'application du théorème 2.1 de De Loera, Hillar, Malkin et Omar à toute la famille. L'antériorité est partielle : le graphe de Grötzsch y est traité.
  - Sur ℚ, une minoration qui croît, ou un majorant en O(k) obtenu par la réduction à l'enroulement.
  - Des familles explicites de degré linéaire existent déjà (Lauria et Nordström 2017). Ce qui serait neuf ici, c'est le mécanisme : la parité de l'enroulement face à la caractéristique.
- **Plafond de calcul.** G_{2,1} et G_{3,2}, en au plus une heure par cas.
