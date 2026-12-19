# CYC-0096 · Expérience

Statut — Rapport de l'expérimentateur du cycle (contexte neuf, modèle claude-opus-5-5), rédigé le 11 décembre 2026. Lus : l'énoncé figé, la carte, la confrontation et les rapports A, B et C, pour leurs valeurs seulement. Aucun programme des explorateurs n'a été importé, recopié ni exécuté. Tous les programmes sont neufs, en Python 3 standard et en C, dans `laboratoire/07_EXPERIMENTS/CYC-0096/experience/`. Aucun paquet installé, aucune recherche web, aucune écriture hors de ce dossier et de ce rapport.

## Questions et réponses

**Le théorème de la confrontation résiste-t-il à une expérience indépendante ?** Oui, sans aucun écart.
- Les sept témoins (I₃, W, W complété, S, ⟨3⟩, W₄, W₅) ont D = 3d sur ℚ, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃, et D = 2d sur 𝔽₂.
- Chacune de ces 42 valeurs a deux pièces : un certificat développé en arithmétique exacte, et un témoin dual contrôlé sur **tous** les monômes de multiplicateurs, sans graduation ni symétrie, W₅ compris (320 millions de produits par corps).
- 396 tenseurs aléatoires de rang > 2 sur la clôture donnent tous la valeur prédite : 3d en caractéristique impaire, 2d sur 𝔽₂. Ils couvrent les formats 2×2×2, 2×2×3, 3×3 et 2⁴, sur 𝔽₂, 𝔽₃ et 𝔽₅.

**Le lemme de contraction tient-il au format 2⁴ et 2⁵ ?** Oui. Le contrôle exhaustif couvre 2⁴ sur 𝔽₂ et 𝔽₃, 2⁵ sur 𝔽₂, et en plus 2⁴ sur 𝔽₅, que les explorateurs n'avaient pas traité. Tout tenseur dont les aplatissements sont de rang ≤ 2 tombe dans exactement un des deux cas : rang ≤ 2 sur la clôture, ou contraction vers W par des formes à coefficients dans le corps. Les effectifs coïncident à l'unité près avec ceux de A et de B.

**Combien vaut D_{𝔽₂}(I₅) à quatre termes ?** **8**, et non 10 : un certificat de degré 8 de 1 809 termes a été vérifié, ainsi qu'un témoin dual au degré 7, contrôlé sur 30,5 millions de produits. Les valeurs de I₄ (r = 3) et de I₅ (r = 4) sont compatibles avec la conjecture « chute si et seulement si car F ≤ r ». I₅ vaut 8 sur 𝔽₂, 6 sur 𝔽₃, et au moins 10 sur 𝔽₅ et 𝔽₇, avec un témoin vérifié. La conjecture reste hors de la preuve.

## Protocole

**Système.** Les variables sont V^{(t)}_{a,i}, avec i ∈ [r], et les équations f_α = Σ_i Π_t V^{(t)}_{α_t,i} − T_α. Le degré suit la convention du cycle : max deg(g_α f_α). Le système est construit sur ℚ (`Fraction`) ou sur 𝔽_p (entiers modulo p).

**Recherche** (`ns.py`). Pour chaque cran K, on cherche un certificat dont les multiplicateurs ont, pour chaque terme, un degré d'étiquette total ≤ K, soit un degré D = d(K + 1). On cherche aussi, au cran K − 1, une forme linéaire L avec L(1) = 1, nulle sur tous les produits m·f_α.
- La recherche se restreint aux monômes de classe nulle pour une graduation : le dual rationnel du réseau engendré par les exposants des P^i_α (T_α ≠ 0) et des différences P^i_α − P⁰_α (T_α = 0).
  - Toute forme nulle sur ce réseau rend chaque f_α homogène. La composante de classe nulle d'un certificat est donc un certificat de degré au plus égal.
  - Inversement, un témoin dual de la classe nulle se prolonge par 0.
  - Cette graduation contient celle par étiquette : les multiplicateurs retenus sont équilibrés, et D est un multiple de d.
- La résolution se fait par élimination de Gauss creuse et exacte, écrite pour l'occasion. Le cran minimal K donne D = d(K + 1) : certificat au cran K, témoin au cran K − 1.
- **La graduation ne sert qu'à trouver les pièces. Aucune conclusion ne repose sur elle ni sur le solveur.**

**Vérification du certificat** (`verif.py`). Les tenseurs y sont redéfinis entrée par entrée, sans passer par `ns.py`. Les variables sont renumérotées autrement, et les pièces circulent en JSON avec des noms (t, a, i).
- Le programme développe Σ g_α f_α monôme par monôme, en `Fraction` ou modulo p.
- Il exige que la somme vaille exactement 1 et que max deg(g_α f_α) ≤ D.

**Vérification du témoin dual** (`verif_dual.c`). Le programme énumère **tous** les monômes m de degré ≤ D − 1 − d en **toutes** les variables, et toutes les équations.
- Il contrôle L(m·f_α) = 0 exactement : sur ℤ, après multiplication de L par un dénominateur commun, ou modulo p.
- Il contrôle aussi L(1) ≠ 0.
- **Aucune réduction** par graduation ni par symétrie, pour aucun tenseur : la taille l'a toujours permis.
- Sur ℚ, chaque témoin est rationnel, de dénominateur 2 pour r = 2, et de dénominateur 6 pour I₄ avec r = 3.

**Contrôles des vérificateurs** (`controles.py`, journal `journaux/controles.txt`).
- Les deux vérificateurs **rejettent** :
  - le certificat de W sur ℚ dont un coefficient est augmenté de 1 ;
  - le témoin de W dont une valeur est augmentée de 1 (4 échecs) ;
  - le témoin de W contrôlé un cran trop haut, au degré 9 (27 échecs, comme le contrôle négatif de A).
- Le témoin « moitié-moitié » de la confrontation a été construit **par sa formule** : L(1) = 1, L(P⁰_α) = L(P¹_α) = T_α/2, L(P⁰_β P¹_α) = T_α T_β/2. Il est valide sur les 35 cases (sept témoins × {ℚ, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃}), contrôlées sur tous les monômes de degré ≤ 2d − 1.

**Rang sur la clôture** (`rang.py`, `controle_rang.py`). Trois arguments explicites, chacun valable sur la clôture algébrique.
1. **Mineur 3 × 3 non nul d'un aplatissement.** Le rang d'un aplatissement ne change pas par extension des scalaires. Il vaut 1 sur un tenseur de rang 1 et il est sous-additif.
2. **Ensemble R_q des tenseurs sur 𝔽_q de rang ≤ 2 sur la clôture**, par l'argument de Galois.
   - Si les deux termes d'une décomposition diffèrent dans au moins trois modes, la décomposition est unique (Kruskal 1977). Le Frobenius la conserve donc : les deux termes sont définis sur 𝔽_q, ou conjugués sur 𝔽_{q²}.
   - Sinon, T est une matrice de rang 2 tensorisée par des vecteurs, et son rang se lit sur 𝔽_q.
   - D'où R_q = {x + y : x, y de rang ≤ 1 sur 𝔽_q} ∪ {z + Frob z : z de rang 1 sur 𝔽_{q²}}.
3. **Restriction.** Une contraction de rang 3 minore le rang de T.

**Contrôle croisé** (`journaux/controle_rang.txt`). Sur les q⁸ tenseurs 2×2×2, pour q = 2, 3 et 5 :
- « hors de R_q » coïncide exactement avec « concis et discriminant de det(sM₁ + tM₂) nul », avec 0 désaccord ;
- 54, 1 536 et 69 120 tenseurs de rang 3 ;
- au format 2⁴, |R₂| = 2 518 et |R₃| = 120 897, comme chez les explorateurs.

**Rang des témoins.**
- I₃, S et ⟨3⟩ ont un aplatissement contenant un mineur 3 × 3 égal à ±1. C'est un entier, donc non nul en toute caractéristique : rang ≥ 3 partout.
- W est concis sur tout corps. Ses tranches donnent det(sM₁ + tM₂) = −s², de discriminant nul sur ℤ : rang 3 sur toute clôture.
- W complété se restreint à W.
- W₄ et W₅ se contractent sur W par e₁* : rang > 2 partout.
- Aucun témoin ne tombe à un rang ≤ 2 en petite caractéristique.

## Valeurs par témoin et par corps

Colonnes : certificat de degré D (nombre de termes non nuls, degré maximal de g·f, dénominateur commun sur ℚ), puis témoin dual au degré D − 1 (taille du support, dénominateur sur ℚ, nombre de produits m·f_α contrôlés). Toutes les pièces sont dans `sorties/` (`*.cert.json`, `*.dual.json`), le journal dans `journaux/temoins.jsonl`.

| Témoin | Corps | D | Certificat | Témoin dual (énumération complète) | Statut |
|---|---|---|---|---|---|
| I₃ (d = 2) | ℚ | 6 | 17 termes, deg 6, dén. 1 | support 16, dén. 2, 4 095 produits | vérifié |
| I₃ | 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 6 | 17 termes, deg 6 | support 16, 4 095 produits | vérifié |
| I₃ | 𝔽₂ | **4** | 13 termes, deg 4 | support 4, 117 produits | vérifié |
| W (d = 3) | ℚ | 9 | 29 termes, deg 9, dén. 1 | support 16, dén. 2, 49 504 produits | vérifié |
| W | 𝔽₃ / 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 9 | 28 / 29 termes, deg 9 | support 16, 49 504 produits | vérifié |
| W | 𝔽₂ | **6** | 13 termes, deg 6 | support 4, 728 produits | vérifié |
| W complété | ℚ | 9 | 29 termes, deg 9, dén. 1 | support 16, dén. 2, 139 536 produits | vérifié |
| W complété | 𝔽₃ / 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 9 | 28 / 29 termes, deg 9 | support 16, 139 536 produits | vérifié |
| W complété | 𝔽₂ | **6** | 13 termes, deg 6 | support 4, 1 440 produits | vérifié |
| S | ℚ | 9 | 21 termes, deg 9, dén. 1 | support 49, dén. 2, 139 536 produits | vérifié |
| S | 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 9 | 21 termes, deg 9 | support 49, 139 536 produits | vérifié |
| S | 𝔽₂ | **6** | 38 termes, deg 6 | support 7, 1 440 produits | vérifié |
| ⟨3⟩ | ℚ | 9 | 17 termes, deg 9, dén. 1 | support 16, dén. 2, 908 523 produits | vérifié |
| ⟨3⟩ | 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 9 | 17 termes, deg 9 | support 16, 908 523 produits | vérifié |
| ⟨3⟩ | 𝔽₂ | **6** | 13 termes, deg 6 | support 4, 5 130 produits | vérifié |
| W₄ (d = 4) | ℚ | 12 | 29 termes, deg 12, dén. 1 | support 25, dén. 2, 3 922 512 produits | vérifié |
| W₄ | 𝔽₃ / 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 12 | 28 / 29 termes, deg 12 | support 25, 3 922 512 produits | vérifié |
| W₄ | 𝔽₂ | **8** | 13 termes, deg 8 | support 5, 15 504 produits | vérifié |
| W₅ (d = 5) | ℚ | 15 | 29 termes, deg 15, dén. 1 | support 36, dén. 2, 320 480 160 produits | vérifié |
| W₅ | 𝔽₃ / 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ | 15 | 28 / 29 termes, deg 15 | support 36, 320 480 160 produits | vérifié |
| W₅ | 𝔽₂ | **10** | 13 termes, deg 10 | support 6, 340 032 produits | vérifié |

**Remarques.**
- Le premier p > 10⁶ retenu est 1 000 003, comme chez les explorateurs.
- Tous les certificats sur ℚ sont **entiers** (dénominateur 1). Ils valent donc sur tout corps, mais ne sont pas optimaux sur 𝔽₂.
- Sur 𝔽₂, le témoin au degré 2d − 1 est celui du lemme de graduation : L(1) = 1, L(P⁰_α) = T_α, et 0 ailleurs. Il a été retrouvé par le solveur, puis contrôlé sur tous les monômes.
- Au même format 2 × 2 × 3, W complété (rang limite 2) et S (rang limite 3) ont le même degré sur chaque corps : 9, ou 6 sur 𝔽₂. **Le degré ne voit pas le rang limite** sur ces témoins.
- Les nombres de produits contrôlés coïncident avec les « couples » de A pour les six premiers témoins (4 095 ; 49 504 ; 139 536 ; 908 523 ; 3 922 512), signe que les deux énumérations portent sur le même ensemble.

## Tests aléatoires

Programme `aleatoire.py`, deux graines écrites ici : **20261211** (lot principal) et **7** (lot élargi). Journaux : `journaux/aleatoire_20261211.jsonl` et `journaux/aleatoire_7.jsonl` ; pièces dans `sorties/aleatoire/`.

**Tirage.**
- **Tirage uniforme** sur chaque format (2×2×2, 2×2×3, 3×3, 2⁴) et chaque corps (𝔽₂, 𝔽₃, 𝔽₅). Le rang > 2 sur la clôture doit être certifié par un argument explicite (§ Protocole) : mineur 3 × 3 non nul ; ou, pour 2×2×2, appartenance hors de R_q ; ou, pour 2×2×3 sans aplatissement de rang 3, une restriction 2 × 3 du mode 3 hors de R_q. Les tirages non certifiés sont rejetés et comptés.
- **Cas B au format 2⁴** : tous les aplatissements de rang ≤ 2, et rang > 2.
  - Sur 𝔽₂ et 𝔽₃, tirage uniforme conditionné, par rejet ; le rang est certifié par une contraction hors de R_q.
  - Sur 𝔽₅, le rejet serait trop rare (environ 2·10⁻⁵). On a pris des points aléatoires des orbites de W₄ et de W₃ ⊗ e₁ sous GL₂(𝔽₅)⁴, certifiés de même.
- **Pour chaque tenseur** : D par le solveur, certificat développé, témoin dual contrôlé sur tous les monômes.

**Résultats.**

| Lot | Tenseurs | Dont cas B (2⁴) | Conformes à « 3d si q impair, 2d si q = 2 » | Écarts | Durée |
|---|---|---|---|---|---|
| graine 20261211, 5 par case | 66 | 6 | 66 | **0** | 5,9 s |
| graine 7, 25 par case | 330 | 30 | 330 | **0** | 18,4 s |

**Arguments de rang employés** (graine 7) :
- mineur 3 × 3 pour tous les 3×3 et les 2⁴ uniformes ;
- 69 des 75 tenseurs 2×2×3 par un mineur 3 × 3, et 6 par une restriction du mode 3 (5 sur 𝔽₂, 1 sur 𝔽₅) ;
- hors de R_q pour les 75 tenseurs 2×2×2 ;
- contraction hors de R_q pour les 30 cas B.

**Rejets** (graine 7) :
- 66, 104 et 92 tirages 2×2×2 de rang ≤ 2 sur 𝔽₂, 𝔽₃ et 𝔽₅ ;
- 44, 10 et 7 matrices 3×3 de rang ≤ 2 ;
- 11 tenseurs 2×2×3 et 2 tenseurs 2⁴, non certifiés.

**Contrôle négatif.** z + Frob z, avec z = (1, s)^{⊗3} sur 𝔽₉, est un tenseur 2×2×2 sur 𝔽₃ de rang 2 sur la clôture (il est dans R₃). Le solveur ne trouve aucun certificat aux crans K = 0 à 3, donc jusqu'à D = 12, comme le veut le Nullstellensatz.

**Verdict du test adverse : aucun écart sur 396 tenseurs.** Le théorème n'est pas réfuté sur ces formats et ces corps.

## Lemme de contraction

Programme `contraction.c`, journaux `journaux/contraction_q_d.txt`.

**Énumération.** Chaque tenseur de (𝔽_q²)^{⊗d} dont l'aplatissement ({1,2} | reste) est de rang ≤ 2 est engendré exactement une fois. On prend trois lignes quelconques de rang ≤ 2, puis la quatrième dans leur span si celui-ci est de dimension 2, quelconque sinon. Les nombres engendrés sont exactement les effectifs théoriques des matrices de rang ≤ 2 (7 576 ; 814 401 ; 2 270 776 ; 311 922 625).

**Filtre.** On ne garde que les tenseurs dont **tous** les aplatissements sont de rang ≤ 2.

**Décision.** Pour chaque tenseur gardé :
- **(i) rang ≤ 2 sur la clôture** : appartenance à R_q ;
- **(ii) contraction vers W** :
  - on garde trois modes et on met sur chacun des autres une forme non nulle à coefficients dans 𝔽_q, à scalaire près ;
  - le 2×2×2 obtenu doit être **dans l'orbite de W sous GL₂(𝔽_q)³**, calculée explicitement en appliquant tous les triplets de matrices inversibles.

**Contrôles préalables.** L'orbite de W est exactement le complémentaire de R_q dans 2×2×2 (54, 1 536 et 69 120 éléments, 0 désaccord). Elle coïncide aussi avec « concis et discriminant nul ». Une contraction de rang 3 sur 𝔽_q est donc une contraction exacte vers W par des applications à coefficients dans 𝔽_q.

| q | d | aplatissement (12 \| reste) ≤ 2 | tous ≤ 2 | rang ≤ 2 sur la clôture | contraction vers W sur 𝔽_q | les deux | aucune | durée |
|---|---|---|---|---|---|---|---|---|
| 2 | 4 | 7 576 | 3 328 | 2 518 | 810 | 0 | **0** | < 0,1 s |
| 3 | 4 | 814 401 | 157 761 | 120 897 | 36 864 | 0 | **0** | 0,3 s |
| 2 | 5 | 2 270 776 | 34 456 | 26 680 | 7 776 | 0 | **0** | 2,2 s |
| 5 | 4 | 311 922 625 | 19 314 625 | 15 996 865 | 3 317 760 | 0 | **0** | 112 s |

**Lecture.**
- Sur ces quatre ensembles finis, tout tenseur à aplatissements ≤ 2 tombe dans exactement un des deux cas. Les formes de la contraction sont toujours à coefficients dans le corps de départ.
- La ligne 𝔽₅ est nouvelle. Son effectif 3 317 760 est celui que prédit la formule de B pour les tangents : (q+1)⁴·q·((q−1)⁴ + 4(q−1)³) = 1 296 · 5 · 512.
- Comme chez B, ce contrôle porte sur les tenseurs **à coefficients dans** 𝔽_q. Il ne remplace pas la preuve du lemme sur 𝔽̄_q, qui est celle de A.

## Facultatif : r termes, I₄ et I₅

**I₄, r = 3.**
- Corps : ℚ, 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃.
- Pièces : certificat développé, témoin contrôlé sur tous les monômes.

**I₅, r = 4.**
- Valeurs exactes sur 𝔽₂ et 𝔽₃.
- Sur 𝔽₅ et 𝔽₇, le témoin dual au cran K = 3 (`minorant.py`) donne D ≥ 10. Il est contrôlé sur les 62 891 499 monômes de degré ≤ 7 en 40 variables, soit 1,57 milliard de produits par corps.

| Tenseur | r | 𝔽₂ | 𝔽₃ | 𝔽₅ | 𝔽₇ | 𝔽₁₀₀₀₀₀₃ | ℚ |
|---|---|---|---|---|---|---|---|
| I₄ (d = 2) | 3 | **6** (115 termes) | **6** (119 termes) | 8 | 8 | 8 | 8 (certificat entier, 187 termes ; témoin de dén. 6) |
| I₅ (d = 2) | 4 | **8** (1 809 termes ; témoin au degré 7 : 30 543 975 produits) | **6** (521 termes) | ≥ 10 (témoin vérifié) | ≥ 10 (témoin vérifié) | — | — |

- **D_{𝔽₂}(I₅) = 8.** Cela tranche la question laissée ouverte par A (8 ou 10).
- **Sur 𝔽₅ et 𝔽₇, seul le minorant est établi ici.** Le majorant 10 n'a pas été recalculé : le système du cran K = 4 (871 610 colonnes) a été arrêté sans résultat après 39 et 35 minutes. Il découle du certificat déterminantiel de degré 2r + 2 pour d = 2 (Kunisky et Yu 2026, acquis du carnet), cité et non revérifié ici ; A donne aussi 10 pour p = 5 et 7.
- **Lecture de la conjecture « chute si et seulement si car F ≤ r ».**
  - r = 2 : chute sur 𝔽₂ seulement.
  - r = 3 : chute sur 𝔽₂ et 𝔽₃, pas sur 𝔽₅ ni 𝔽₇.
  - r = 4 : chute sur 𝔽₂ (8) et 𝔽₃ (6), pas sur 𝔽₅ ni 𝔽₇ (≥ 10, alors que la valeur sans chute est d(r + 1) = 10).
  - Toutes ces données sont compatibles avec la conjecture, qui reste une conjecture.
  - La chute n'est pas monotone en p : pour r = 4, elle va plus bas sur 𝔽₃ que sur 𝔽₂.

## Écarts avec les explorateurs

**Aucun écart de valeur.**
- **Témoins, r = 2.** Les 36 cases communes aux trois rapports coïncident : six témoins × {ℚ ou p impair, 𝔽₂}, et pour chaque corps listé. Valeurs : 6, 9, 9, 9, 9, 12 hors caractéristique 2 ; 4, 6, 6, 6, 6, 8 sur 𝔽₂.
- **W₅.** C est le seul à l'avoir traité ; il donne 15 et 10. Mêmes valeurs ici. C n'avait calculé le majorant 15 que modulo 1 000 003 ; il est ici calculé et vérifié sur les six corps, avec un certificat entier sur ℚ.
- **Lemme de contraction.** Les effectifs de A, pour (2, 4), (3, 4) et (2, 5), et ceux de B, pour 𝔽₂ et 𝔽₃ au format 2⁴, sont retrouvés exactement.
- **I₄, r = 3.** Accord avec A, B et C : 6 sur 𝔽₂ et 𝔽₃, 8 sur ℚ et pour p ≥ 5.
  - Une différence de pièce, sans conséquence : B donne pour ℚ un certificat de dénominateur 1 218, et le certificat trouvé ici est entier.
- **I₅, r = 4.** Accord avec A sur 𝔽₃ (6) et sur le minorant pour p = 5 et 7. D_{𝔽₂}(I₅) = 8 ferme l'intervalle {8, 10} de A.

**Pièces non revérifiées ici.** Les programmes des explorateurs n'ont pas été rejoués. La comparaison porte sur les valeurs publiées dans leurs rapports et sur les effectifs de leurs journaux, cités dans ces rapports.

## Commandes de rejeu

Depuis `laboratoire/07_EXPERIMENTS/CYC-0096/experience/` :
- `sh rejouer.sh` : tout, sauf les deux calculs longs. Il compile les deux programmes C, puis rejoue les témoins, les contrôles, les deux graines aléatoires, le lemme (2,4), (3,4) et (2,5), I₄ et I₅. Durée mesurée : 167 s.
- `sh rejouer.sh --long` : ajoute le lemme sur 𝔽₅ au format 2⁴ (112 s, environ 1 Go de mémoire). Le certificat de degré 10 de I₅ sur 𝔽₅ (`python3 -B temoins.py I5 5 4 4`) n'est pas inclus : il n'a pas abouti en 39 min.

Commandes unitaires :
- `cc -O2 -o bin/verif_dual verif_dual.c && cc -O2 -o bin/contraction contraction.c` ;
- `python3 -B temoins.py W5 Q` : degré, certificat, témoin, avec les deux vérifications. Les noms possibles sont I3, W, Wc, S, U3, W4 et W5 ; les corps Q, 2, 3, 5, 7 et 1000003 ;
- `python3 -B temoins.py I5 2 4 4` : quatre termes, crans jusqu'à 4 ;
- `python3 -B minorant.py I5 5 4 3` : témoin seul, D ≥ 10 ;
- `python3 -B aleatoire.py 20261211 5 2` et `python3 -B aleatoire.py 7 25 10` ;
- `./bin/contraction 3 4` ;
- `python3 -B controles.py` et `python3 -B controle_rang.py` ;
- `python3 -B tableau.py` : tableau des valeurs depuis le journal.

## Coût mesuré

Machine : 12 cœurs, 17 Go, Python 3.14.8, cc -O2. Temps réels mesurés (`time`), un cœur par calcul.

| Calcul | Durée |
|---|---|
| Rejeu complet `sh rejouer.sh` | 167 s |
| dont les 42 cases des témoins (W₅ : 2,3 s par corps, presque tout en énumération C) | ≈ 20 s |
| dont le témoin moitié-moitié sur 35 cases et les contrôles négatifs | 15 s |
| dont les deux lots aléatoires (396 tenseurs) | 24 s |
| dont le contrôle croisé des rangs | 12 s |
| dont le lemme (2,4), (3,4), (2,5) | 2,5 s |
| dont I₄ (six corps) et I₅ (𝔽₂, 𝔽₃) | ≈ 15 s |
| dont les minorants de I₅ sur 𝔽₅ et 𝔽₇ (2 × 1,57 milliard de produits) | ≈ 80 s |
| Lemme sur 𝔽₅ au format 2⁴ | 112 s |
| Certificats de degré 10 de I₅ sur 𝔽₅ et 𝔽₇ (871 610 colonnes), arrêtés sans résultat | 39 min + 35 min (perdus) |
| Essais et mises au point pendant la rédaction des programmes | ≈ 4 min |
| **Total machine** | **≈ 1 h 25 min sur un cœur**, dont ≈ 1 h 14 min perdues dans les deux calculs arrêtés ; ≈ 11 min utiles |

La résolution elle-même est brève : au plus 0,13 s pour les témoins à deux termes, et 10,6 s pour I₅ sur 𝔽₂ (68 015 colonnes). Le coût des témoins va surtout à l'énumération complète des duals. Aucun accès réseau.

**Portée.** Ce sont des valeurs exactes sur des cas finis et un test adverse. Elles éprouvent le théorème de la confrontation (D = 3d hors de la caractéristique 2, D = 2d en caractéristique 2) et le lemme de contraction, sans les démontrer. Ce sous-problème algébrique n'a pas de lien établi avec P contre NP au-delà de l'énoncé du cycle.
