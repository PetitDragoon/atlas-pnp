# CYC-0087 · Confrontation des explorations A, B et C (7 décembre 2026)

Rapports ouverts ensemble à la phase 5 :
- A (`CYC-0087-A.md`, énoncé et littérature), empreinte 1a4c3a78… ;
- B (`CYC-0087-B.md`, énoncé et carte), empreinte b2e5b94b… ;
- C (`CYC-0087-C.md`, énoncé seul, parti en parallèle du bibliothécaire, scellé jusqu'à cette phase), empreinte 9aa844c2….

Les trois empreintes SHA-256 ont été recalculées sur les fichiers et concordent avec les dépôts du registre.

Littérature : `02_LITERATURE/CYC-0087-litterature.md`. Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0087-recherche-c.md` (verdict repris dans la rubrique « Idée de C »). Cible Lean figée avant cette confrontation : `06_LEAN/CYC-0087/cible.lean.txt`, empreinte bb8d8f68…, expliquée dans `06_LEAN/CYC-0087/cible-explication.md`.

## Verdict global

**Sur 𝔽₂, la question 1 est tranchée, et par la négative : d_NS^{𝔽₂}(G_{k,r}) = d_PC^{𝔽₂}(G_{k,r}) = 3 pour tous k, r ≥ 1.** Trois preuves indépendantes, et une quatrième retrouvée dans la littérature par le bibliothécaire (De Loera, Hillar, Malkin et Omar 2010, théorème 2.1, transposé au codage booléen). L'énoncé autorise à ne traiter qu'un corps : la croissance demandée n'a pas lieu sur 𝔽₂. Le critère d'arrêt des notes de la direction est atteint : la transformation T3 se ferme pour ce codage sur 𝔽₂. L'« échelle » vue par pequalnp n'est pas une propriété de la famille en caractéristique 2.

**Sur ℚ, la question reste ouverte, mais elle est bornée des deux côtés.**
- Majorant démontré (B, D7) : d_NS^ℚ(G_{k,r}) ≤ min(2k + 4, 2r + 6). Sur la diagonale G_{k,k−1}, la croissance est donc au plus linéaire. À r fixé, le degré est borné en k ; à k fixé, il est borné en r.
- Majorant constant pour r ≤ 2 (B, théorème R) : d_NS^ℚ ≤ 5 et d_PC^ℚ ≤ 4 pour tout k. L'unique étape non manuelle est un calcul exact et fini, indépendant de k.
- Minorant : 3 seulement, démontré. Un indice de croissance, non démontré : G_{4,3} n'a pas de réfutation de degré 5 modulo deux grands premiers (B, même rang 675 044).
- Le cœur ouvert a un nom commun chez A et B : le **lemme L(d)**, l'existence d'un design de degré d sur G_{k,k−1} pour k ≥ k₀(d).

## Verdicts par explorateur

| | A | B | C |
|---|---|---|---|
| Minorant 3, tout corps, tout graphe | D2 : design explicite à coefficients entiers | D1 | §1 : matrice M, système d'incidence d'un 6-cycle biparti ; aussi pour PC |
| Majorant 3 sur 𝔽₂ | Théorème A : certificat de faces et compte de parité (D3) | D2 à D4 : lemmes locaux entiers, O1.1 démontrée, faces | §2 à §5 : identités E1 et E2 sur ℤ, lemme de déformation, chaîne de marches, **sans faces** |
| d_PC sur 𝔽₂ | même borne | = 3 | = 3, et PC de degré 2 exclu par un argument général |
| Appartenance W(C₀) ∈ I₃ sur ℤ | D4 : 2·W(C₀) comme somme de W(F) ; rationnel, dénominateur 2 | D7 : sur ℤ, télescopage des zigzags esquissé, contrôlé par calcul | §4 : identité entière 2T(C₀) − n, vérifiée par développement pour k, r ≤ 12 |
| Réduction au cycle impair (O2.2) | Lemme du cycle, D(ℓ) ≤ 2ℓ + 2 ; théorème B : d^ℚ ≤ 2g + 3 | d ≤ 1 + D_cyc(2k + 1) ; borne brute L + 3 | §6 : d ≤ 1 + d'(n), même système réduit |
| Transfert de colonne en colonne | — | D5 : K_m + K_{m+1} ∈ I₃, Lemme V, graphe des états biparti ; D6 : d ≤ 1 + D_col(r) | §7 : graphe de transfert T_r biparti, indicatrice de degré r + 2, d ≤ 3r + 5 (**esquisse**) |
| Minorant sur ℚ | D6 : obstruction 2-adique ; D7 : charges, modèle de Potts, lemme L(d) | lemme L(d), nommé | aucun ; conjecture d^ℚ = 5 (faible) |
| Plus grand cas calculé | G_{4,2} = 5 (mod p) ; G_{4,3} non conclu | **G_{4,3} ≥ 6** (mod 1 000 003 et 999 983) | G_{5,1} = 5, G_{3,3} = 5 (mod p) |

## Prémisses communes

1. **Le codage figé** (B, S, U, A ; degré deg(g_p·p)). Les trois explorateurs l'emploient tel quel ; aucun ne se sert des axiomes booléens B dans le certificat de 𝔽₂.
2. **Le critère dual** : pas de réfutation de degré d si et seulement s'il existe un design (une fonctionnelle) de degré d. A (D1), B (D0) et C (§8) calculent tous par le dual, réduit par les symétries d'ordre inversible.
3. **L'invariant d'enroulement.** Sur une coloration propre, chaque pas d'arête monte ou descend d'une couleur. W(C₀) = 2T(C₀) − n compte la différence. Les trois rapports établissent que W(C₀) appartient à l'idéal en degré 3, à coefficients entiers ou rationnels. Sur 𝔽₂, W(C₀) ≡ n ≡ 1 donne la réfutation. En caractéristique ≠ 2, on ne déduit que T(C₀) = n/2, qu'il reste à contredire par un fait de parité dont le coût croît avec la longueur.
4. **Le Fait admis n'est pas utilisé pour 𝔽₂.** Les trois certificats redémontrent la non-3-colorabilité ; C et B la redémontrent aussi sans topologie.

## Mécanismes distincts

- **𝔽₂, trois chemins vers le même certificat.**
  - A suit la quadrangulation du plan projectif : chaque face F donne S(F) ∈ I en degré 3, et un compte de parité global ferme la preuve (voie de De Loera et coauteurs).
  - B combine les faces (O1.1, démontrée) et des lemmes locaux entiers valables en toute caractéristique.
  - C n'utilise **aucune face** : deux identités locales (une arête, un 2-chemin) et une déformation de marches fermées transportent 2C₀ jusqu'à la marche alternée autour de z. La preuve tient en trois polynômes vérifiables à la main.
- **ℚ, trois majorants complémentaires.**
  - Par le cycle de base (A, théorème B ; B, borne L + 3 ; C, §6) : linéaire en k, uniforme en r.
  - Par le transfert de colonne (B, D5 et D6 ; C, §7 en esquisse) : dépend de r seul, uniforme en k. Le graphe des états de colonne de B et le graphe de transfert T_r de C sont **le même objet**, trouvé deux fois sans contact.
  - Par la caractéristique 3 : une réfutation de degré 5 existe sur 𝔽₃ alors que les deux invariants précédents y sont nuls (B, D8 ; A, limite du théorème B ; C, §6). Ce troisième mécanisme n'est identifié par personne.

## Ce que la confrontation explique

- **Le degré 5 de G_{3,2} sur ℚ**, que A n'expliquait pas (la voie de l'enroulement donne 6), s'explique par le théorème R de B : r = 2, donc d ≤ 1 + D_col(2) = 5.
- **La conjecture « d^ℚ = 5 » de C** est expliquée pour r ≤ 2 par le théorème R, et pour G_{2,3} par la voie du cycle (1 + D_cyc(5) = 5). Elle est contredite à r = 3 sur la diagonale par G_{4,3} ≥ 6 (B, modulo p). Réserve : une absence de réfutation modulo p n'implique l'absence sur ℚ que hors d'un ensemble fini de premiers ; deux premiers concordent.
- **G_{3,3} = 5** (C et B, modulo p) reste inexpliqué : les deux majorants démontrés donnent 6 (cycle) et 8 (colonne). C'est le même trou que le troisième mécanisme.
- **Le rapport extérieur** (pequalnp, G_{3,2} indécidé au degré 4, réfuté au degré 5) coïncide avec les valeurs sur 𝔽₃ et sur ℚ, pas avec 𝔽₂. Son « échelle » relève de la caractéristique impaire ou nulle.
- **Les valeurs concordent partout.** D(ℓ) = D_cyc(ℓ) = d'(ℓ) = 4, 4, 5, 7 pour ℓ = 3, 5, 7, 9 chez A, B et C (B donne seulement > 6 pour ℓ = 9). Les valeurs de 𝔽₂, 𝔽₃ et ℚ exact de G_{1,1}, G_{2,1} et G_{3,2} coïncident entre les trois solveurs, écrits séparément. Aucune divergence de valeur n'est relevée.

## Obligations de la carte

| Nº | Statut après confrontation | Pièces |
|---|---|---|
| O1.1 | démontrée | B D3, A D3 ; contrôle k, r ≤ 6 |
| O1.2 | démontrée (calcul fini, certificat imprimé) | A `local_cert.py`, bibliothécaire `local.py` |
| O1.3 | démontrée | E1 de C, D2 de B |
| O1.4 | **démontrée, trois fois** ; égalité par le minorant 3 | A théorème A, B D4, C §5 ; cible Lean figée |
| O2.1 | démontrée sur ℤ (C) et sur ℚ (A) | C §4, A D4, B D7 |
| O2.2 | démontrée sous la forme d ≤ 1 + D_cyc(2k + 1) ; D_cyc(ℓ) ≤ ℓ + 2 (B), ≤ 2ℓ + 2 (A) | B D7, A D5, C §6 |
| O2.3 | **ouverte** ; obstruction 2-adique démontrée (tout design de ℚ a un dénominateur pair) | A D6 et D7, B points de rupture |
| O2.4 | calculée : 5 sur 𝔽₃ et sur grands premiers pour G_{2,1}, G_{3,2} ; G_{1,1} = 4 | tableaux de A, B, C |
| O3 | majorants démontrés : d_PC^ℚ ≤ max(3, D_col(r)), donc ≤ 4 pour r ≤ 2 ; d_PC^ℚ(G_{3,2}) = 4 (minorant modulo p) | B D6, D9 |

## Doublons et dépendances

- Le minorant 3 est démontré trois fois ; le rédacteur prend la version de C (§1), qui couvre aussi le calcul polynomial par un argument général.
- Le majorant de 𝔽₂ est démontré trois fois ; le rédacteur prend la chaîne de C (§2 à §5), parce qu'elle est entière, locale, sans faces, et qu'elle est exactement la cible Lean. Les voies de A et B servent de contrôle croisé.
- Le transfert de colonne est démontré par B (D5, D6) et esquissé par C (§7) : le rédacteur prend B. La borne de C (3r + 5) n'est pas reprise sans preuve.
- Le majorant linéaire sur ℚ : B (L + 3) est plus fin que A (2ℓ + 2) ; le rédacteur prend B et cite A.
- Le théorème R dépend de D_col(1) = D_col(2) = 4, calcul exact non encore extrait en certificat lisible (point de rupture 3 de B) : le rédacteur doit extraire ce certificat local ou consigner la dépendance au calcul.

## Ce que devient le pronostic de la direction

La direction pressentait une minoration par « voisinages biparts » à la Romero et Tunçel. Elle est **réfutée sur 𝔽₂** par O1.4 : les petits voisinages se colorient, et pourtant un certificat de degré 3 existe. Toute minoration devra employer un ingrédient propre à la caractéristique 0 (D6 de A). Le pronostic d'une croissance n'est donc plus tenable qu'en caractéristique impaire ou nulle, et seulement dans le régime r ≳ k.

## Idée de C

Seconde recherche : `02_LITERATURE/CYC-0087-recherche-c.md`, par un intervenant distinct (5 questions par le sens, 8 requêtes par les mots, 11 recherches web, 8 pages lues, aucun PDF). **Verdict : non retrouvée après la seconde recherche**, pour l'idée 4.

- **L'idée jugée.** C borne le degré du Nullstellensatz par l'indicatrice de bipartition du graphe de transfert T_r, ce qui donne d_NS ≤ 3r + 5 pour tout corps (§7, esquisse).
- **Le graphe a un antécédent.** T_r est le sous-graphe induit du graphe exponentiel K₃^{H_r}, où H_r est un chemin avec une boucle au bout. C'est la lecture de Tardif (2001) et de Simons (2016, remarque 4) : « T_r est biparti » reformule le théorème de Stiebitz pour la cible K₃. Le script `07_EXPERIMENTS/CYC-0087/recherche-c/exponentiel.py` vérifie l'identification sommet par sommet pour r ≤ 6.
- **Le passage à une borne de degré n'a pas d'antécédent** dans le carnet ni dans la littérature examinée. Simons (2016) donne un certificat linéaire sur ℤ, sans mesure de degré.
- **Dans le cycle, B retrouve le mécanisme** (D5, D6), avec de meilleures bornes : 5, 5, 8, 9, 9 pour r = 1 à 5, contre 3r + 5 = 8, 11, 14, 17, 20. Mais la voie de B passe par l'invariant K, nul en caractéristique 3. La seule plus-value propre de C serait une borne O(r) **sur 𝔽₃**. C'est précisément là que le troisième mécanisme reste inexpliqué (G_{3,3} = 5).
- **Les autres idées de C sont retrouvées.** Le design universel de degré 2 est chez A et B. La chaîne de marches est une somme de relations de faces (De Loera et coauteurs 2010 ; Gujgiczer 2023 pour la parité couche par couche). La réduction au cycle impair est chez le bibliothécaire, A et B. L'argument de l'ombre est la preuve de Mycielski (1955). La conjecture « 5 » est fragilisée par G_{4,3} ≥ 6 modulo p.
- **Usage dans le résultat : en partie.**
  - La chaîne de C est retenue comme preuve du majorant sur 𝔽₂. Elle est entière et locale, et elle coïncide avec la cible Lean.
  - Le minorant général de C est retenu, parce qu'il couvre aussi le calcul polynomial.
  - L'idée 4 n'entre pas dans la démonstration sans preuve. Elle devient le test de la seconde recherche : calculer d_loc(r) sur ℚ et sur 𝔽₃ pour r ≤ 4. Elle est consignée comme piste pour expliquer le troisième mécanisme.

## Décision pour la suite du cycle

- **Démonstration (phase 6).** Le rédacteur écrit :
  1. le théorème 1 : d_NS^{𝔽₂}(G_{k,r}) = d_PC^{𝔽₂}(G_{k,r}) = 3 pour tous k, r ≥ 1 (minorant par le design de C ; majorant par l'identité entière de C) ;
  2. le théorème 2 : sur ℚ, d_NS ≤ min(2k + 4, 2r + 6), et d_NS ≤ 5, d_PC ≤ 4 pour r ≤ 2 (B), avec l'extraction du certificat local de D_col ou la dépendance au calcul consignée ;
  3. l'obstruction 2-adique et l'énoncé exact du lemme L(d), étape ouverte ;
  4. le tableau des petits cas avec leurs certificats de rang.
- **Expérience.** Rejouer `C/certificat_cocycle.py`, `C/ns_degre.py`, `B/dcol.py`, `B/ns_orbites.py` et `A/local_cert.py` sur les cas du tableau, dans le plafond de calcul.
- **Niveau visé.** 4 pour le majorant de 𝔽₂ (cible figée) ; 3 pour le reste.
