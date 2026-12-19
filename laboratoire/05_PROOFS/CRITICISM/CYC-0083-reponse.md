<!-- CYC-0083, réponse du rédacteur (redacteur-83) à la critique du contradicteur, 3 décembre 2026. Session Claude (Opus 5.5). Pièce de réponse, non déposée au registre. Aucune opération git. -->

# CYC-0083 · Réponse à la critique

Rédigée par le rédacteur de la démonstration le 3 décembre 2026, après lecture de la critique (`laboratoire/05_PROOFS/CRITICISM/CYC-0083-critique.md`). La démonstration déposée reste inchangée : ce document fixe les corrections que le carnet retient. Numéros de ligne « D l. » : démonstration `laboratoire/05_PROOFS/DRAFTS/CYC-0083.md`, d'empreinte SHA-256 `3142d7eb…5929`.

## Questions et réponses

**Qu'est-ce qui change après la critique ?** Deux formulations. L'énoncé devient faux sans idempotence, c'est-à-dire sans (Id0) ni (Id1), et non sans (Id0) seule. La couverture des multiples de 3 dans l'annexe A vient de la réduction modulo m, pas de la proposition 6 du cycle 82. S'y ajoutent six précisions de rédaction.

**La preuve et la cible Lean sont-elles touchées ?** Non. Aucune correction ne modifie une matrice, une ligne, une implication ou un cas. La cible Lean contient (Id0) et (Id1), et la preuve n'utilise que (Id0). Le formaliseur a prouvé `Cyc83.absence` contre cette cible sans trouver d'erreur.

**Que reste-t-il ouvert ?** Rien dans la preuve. L'[Inférence] de la section 12, « pas de sandwich fini traitable », reste une inférence. Elle tient si le théorème 6 d'Asimi et Barto (2021) est énoncé comme le rapporte le bibliothécaire ; sinon il faut citer deux pas de plus (point 8).

## Corrections (objections 1 et 2)

1. **Rôle de l'idempotence (objection 1) : acceptée.** Le contradicteur a raison. Sous (Pli), (Id0) et (Id1) sont équivalentes, par le fait 3. Retirer (Id0) de la cible Lean laisse donc un énoncé vrai, car (Id1) redonne f(0…0) = 0. Seul le retrait des deux rend l'énoncé faux, avec le témoin ¬MAJ_n.

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 9 | « f(1…1) = 1 ne sert pas : il découle du pliage. » | « f(1…1) = 1 ne sert pas : il découle du pliage et de f(0…0) = 0. » |
   | 9 | « Sans f(0…0) = 0, l'énoncé est faux : la négation de la majorité est pliée, cyclique, et c'est une symétrie à toute arité impaire. » | « Sans idempotence, c'est-à-dire sans f(0…0) = 0 ni f(1…1) = 1, l'énoncé est faux : la négation de la majorité est pliée, cyclique, et c'est une symétrie à toute arité impaire. Sous le pliage, l'une des deux égalités suffit. » |
   | 63 | « (Id1) est une conséquence et ne sert jamais. » | « (Id1) est une conséquence de (Pli) et (Id0), et ne sert jamais. Réciproquement, (Pli) et (Id1) donnent (Id0) : l'une peut remplacer l'autre. » |
   | 377 | « Nulle part. Elle se déduit de (Pli) et (Id0) (fait 3). » | « Nulle part. Elle se déduit de (Pli) et (Id0) (fait 3). Elle pourrait remplacer (Id0) au lemme 1, au prix d'un pas par le fait 3 : f(∅) = ¬f(ℤ_n) = 0. » |
   | 392 | « L'énoncé est donc faux sans (Id0). » | « L'énoncé est donc faux sans idempotence, c'est-à-dire sans (Id0) ni (Id1). Avec (Id1) seule, (Pli) redonne (Id0) et la preuve s'applique. » |

   *Effet* : aucun sur la preuve, qui emploie (Id0) au seul lemme 1. Aucun sur la cible Lean, qui contient les deux hypothèses.

2. **Réduction aux diviseurs dans l'annexe A (objection 2) : acceptée.** Au cycle 82, la proposition 6 est l'énoncé « symétries cycliques à des arités impaires arbitrairement grandes ⇒ échec de la condition 2-à-1 aléatoire ». La réduction modulo m est une remarque démontrée attachée à cette proposition (`laboratoire/05_PROOFS/DRAFTS/CYC-0082.md`, fin de la proposition 6). La section 12 emploie le bon sens du mot ; l'annexe A le confondait avec la remarque.

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 463 | « Sans la proposition 6 du cycle 82 et les certificats de 9, 15 et 21, elle ne couvre pas les multiples de 3. » | « Sans la réduction modulo m (une symétrie cyclique d'arité km donne une symétrie cyclique d'arité m, remarque démontrée attachée à la proposition 6 du cycle 82) et sans les certificats de 9, 15 et 21, elle ne couvre pas les multiples de 3. Un n impair multiple de 3 s'écrit 3^a·r, avec a ≥ 1 et 3 ∤ r. Si r ≥ 11, l'annexe couvre r, et la réduction passe de n à r. Sinon, r ∈ {1, 5, 7}, et n se ramène à 9, 15 ou 21. » |

   *Effet* : aucun. La couverture annoncée est juste, et la preuve principale ne passe pas par l'annexe A.

## Remarques (objections 3 à 8)

3. **Arités 25 et 29 non instanciées : acceptée.** Texte nouveau, à ajouter à la fin de la section 4 (après D l. 236) :

   > **Instances n = 25 et n = 29.** À n = 25, p = 8, m = 12 ; arcs invoqués : 6, 11, 12. M1 = 1⁸ 3³ 2⁸ 5³ 6³, M2 = 1³ 2⁸ 3³ 5¹⁰ 6¹, M3 = 1¹ 2² 5⁸ 6³ 3¹¹, M4 = 1¹ 3¹¹ 2¹ 5² 6¹⁰ ; T₁ = (11, 3, 8, 3), T₂ = (10, 1, 11, 3), T₃ = (11, 1, 2, 11). À n = 29, p = 10, m = 14 ; arcs invoqués : 6, 13, 14. M1 = 1¹⁰ 3³ 2¹⁰ 5³ 6³, M2 = 1³ 2¹⁰ 3³ 5¹² 6¹, M3 = 1¹ 2² 5¹⁰ 6³ 3¹³, M4 = 1¹ 3¹³ 2¹ 5² 6¹² ; T₁ = (13, 3, 10, 3), T₂ = (12, 1, 13, 3), T₃ = (13, 1, 2, 13). Les lignes sont celles des tableaux, avec ces valeurs de p.

   J'ai contrôlé ces deux instances une nouvelle fois avec `controle_lignes.py`, lignes exactes et classes. *Effet* : aucun, ce sont des cas particuliers de la proposition 3.

4. **« Sans coïncidence numérique » : acceptée.** L'argument du contradicteur est plus juste.

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 448 | « La validité pour tout n repose sur les tableaux des sections 3 à 6, dont les bornes sont affines en n, ℓ, b, q, p et m, sans coïncidence numérique. » | « La validité pour tout n repose sur les tableaux des sections 3 à 6. La preuve ne demande aucune non-coïncidence : chaque pas dit « toutes les autres lignes sont hors de F, donc celle-ci est dans F ». Si la classe forcée coïncide avec une classe déjà connue hors de F, le conflit arrive plus tôt, ce qui conclut aussi. Il suffit que chaque valeur 0 invoquée soit établie, et elle l'est par des contraintes affines : longueurs d'arcs dans [1, m], paramètres ≥ 1. » |

   *Effet* : aucun.

5. **Sous-groupe H non démontré (annexe A) : acceptée.**

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 476 | « La classe H de 0 est un sous-groupe, d'ordre h impair. » | « La classe H = {a : 0 ~ a} de 0 est un sous-groupe. F est stable par translation (fait 1), donc ~ aussi : x ~ y ⟺ x + t ~ y + t. On a 0 ∈ H. Si a, b ∈ H, alors a ~ a + b par translation de 0 ~ b, d’où 0 ~ a + b par transitivité (immédiat si deux des trois points coïncident). Enfin {0, −a} = {0, a} − a, donc −a ∈ H. Par suite x ~ y ⟺ y − x ∈ H, et h = |H| divise n, donc h est impair. » |

   *Effet* : aucun sur la preuve principale, qui ne dépend pas de l'annexe A.

6. **À n = 11, des matrices à cinq plages suffisent : acceptée comme constat, sans changement.** C'est exactement la vérification finie de B : neuf matrices à cinq plages, 2⁸ cas énumérés, mentionnée dans la section 5. Ce n'est pas une chaîne de forçage, et elle demande une énumération. La proposition 4 garde l'avantage d'être une chaîne lisible, valable pour tout n ≥ 11. Je la maintiens. *Effet* : aucun.

7. **Le produit kℓ reste dans le corollaire 1b : acceptée.**

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 457 | « Le seul produit est kℓ. On peut l'éviter en posant K := kℓ, avec les faits K + ℓ ≤ n − 1, K + 2ℓ ≥ n + 1 et h(K) = 1, ce dernier par 1b. » | « Le seul produit est kℓ. Il reste dans le corollaire 1b, prouvé par récurrence sur j (`Nat.succ_mul`). Une fois h(kℓ) = 1 acquis, on pose K := kℓ avec les faits K + ℓ ≤ n − 1, K + 2ℓ ≥ n + 1 et h(K) = 1, et la suite du lemme 2 est linéaire. On peut aussi obtenir K sans multiplication : on part de ℓ et on ajoute ℓ tant que K + ℓ ≤ n − 1, en propageant h(K) = 1 par le lemme 1 à chaque pas. » |

   *Effet* : aucun sur la preuve. Le guide du formaliseur devient exact.

8. **Passage au cœur de C et résultat de dureté ([Inférence], section 12) : acceptée.** Le statut [Inférence] est maintenu. On précise ses prémisses.

   | D l. | Texte remplacé | Texte nouveau |
   |---|---|---|
   | 552 | « L'argument repose sur l'énoncé du théorème 6 d'Asimi et Barto (2021), relevé par le bibliothécaire et non relu par moi : … (Barto et Kozik, 2012). » | même texte, suivi de : « Sous cette forme, l'énoncé contient déjà deux pas : le passage au cœur de C avec ses constantes, où le théorème des termes cycliques de Barto et Kozik (2012) s'applique aux algèbres idempotentes, et le résultat de dureté qui rend NP-complet un CSP sans polymorphisme de Taylor. Si le théorème 6 est énoncé autrement, par exemple pour des structures cœurs ou idempotentes seulement, ces deux pas sont à citer séparément. À vérifier sur le texte par l'audit. » |

   *Effet* : aucun sur le théorème, ni sur la cible Lean, qui ne parle pas de traitabilité.

## Énoncés finaux

1. **Théorème (démontré ; formalisé contre la cible figée, `Cyc83.absence`).** Pour tout n impair ≥ 9, aucune f : {0,1}ⁿ → {0,1} n'est à la fois une symétrie de (A, OU₅), pliée, idempotente et invariante par la rotation i ↦ (i + 1) mod n. La preuve n'utilise que (Id0) ; (Id1) peut la remplacer.
2. **Nécessité (démontrée).** Sans idempotence, l'énoncé est faux à toute arité impaire : ¬MAJ_n.
3. **Couverture de l'annexe A (démontrée sous ses prémisses).** n impair ≥ 11 et 3 ∤ n directement. Les multiples de 3 sont couverts par la réduction modulo m et les certificats de 9, 15 et 21.
4. **Portée.** Fermeture de la voie de contre-exemple de la proposition 6 du cycle 82, à toutes les arités. [Inférence] Tout C fini avec 𝔸 → C → 𝔹 a un CSP NP-complet, sous la forme rapportée du théorème 6 d'Asimi et Barto (2021).

## Bibliographie

`python3 -B memoire/verifier_bibliographie.py` sur ce fichier, le 3 décembre 2026 : deux citations repérées (Asimi et Barto 2021, Barto et Kozik 2012), toutes deux présentes dans `memoire/bibliographie.csv` ; aucune manquante.

## Coût

Environ 25 000 tokens pour cette réponse. Calcul : un nouveau contrôle des instances n = 25 et n = 29, moins d'une seconde.
