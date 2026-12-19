# CYC-0091 · Confrontation des explorations A, B et C (8 décembre 2026)

Rapports ouverts ensemble à la phase 5 :
- [exploration A](CYC-0091-A.md) : énoncé et littérature ;
- [exploration B](CYC-0091-B.md) : énoncé et carte ;
- [exploration C](CYC-0091-C.md) : énoncé seul, scellé jusqu'ici, y compris pour la direction ;
- [seconde recherche avec les mots de C](../02_LITERATURE/CYC-0091-recherche-c.md) : verdict « non retrouvée » ;
- [dossier de littérature](../02_LITERATURE/CYC-0091-litterature.md).

Les trois explorateurs sont des agents Claude Opus de la même famille, dans des contextes neufs et séparés. Trois raisonnements de la même famille peuvent partager un biais : la relecture du résultat devra le prendre en compte (QUALITY_GATES, niveau 3).

## Verdict global

**La question 2 est démontrée, quatre fois, de façon indépendante.** Pour tout graphe G, d_NS^{𝔽_p}(G) = d_NS^ℚ(G), et de même pour le calcul polynomial, hors d'un ensemble fini E(G) de premiers. L'implication de l'énoncé est vraie ; c'est même une équivalence. Le bibliothécaire la juge folklore, sans source écrite trouvée. Elle ne donne aucune uniformité en p.

**La question 1 reste ouverte, mais elle a changé de forme.**
- **Témoin.** Sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}, G_{4,3} n'a aucune réfutation de degré 6 : trois solveurs écrits séparément le disent. B trouve en plus une réfutation de degré 7 ; A et C n'ont pas calculé ce degré. Le degré vaut donc 7 sur ces trois corps, si le calcul de B tient à l'audit. Avec G_{4,4} (C, et B sur le grand premier) et la monotonie, **d ≥ 7 pour tous k ≥ 4 et r ≥ 3 sur ces trois corps**. Tous les couples plus petits avec k ≥ 2 valent 5.
- **Plafond.** Sur tout corps, d ≤ min(4r + 7, 6k + 3) : 4r + 7 vient du cycle 87, 6k + 3 du théorème B de C, sans division. À p fixé, une fonction f de la question 1 est donc **au plus linéaire** en min(k, r).
- **Ce qui manque.** Un seul ingrédient, que les trois rapports nomment chacun dans sa langue : des designs de degré croissant en caractéristique impaire. Pour A et B, c'est une structure d'Euler modulo p^ν qui porte une 3-coloration définissable (lemme central L4). Pour C, ce sont des mesures cohérentes qui ignorent la torsion d'ordre 2 du plan projectif en dessous du degré c·g (lemme D_p). A en donne la forme exacte, uniforme en p (L_𝒫(d), § 2.7).
- **𝔽₃ reste à part.** Le degré 6 de G_{4,3} sur 𝔽₃ n'est décidé par personne : A et C ont atteint leur plafond, et la symétrie de B n'y est pas concluante.

## Verdicts par explorateur

| Explorateur | Démontré | Calculé | Conjecturé ou ouvert |
|---|---|---|---|
| A | Q2 (théorème 1.2, NS et PC) ; diagonale interprétée sans quantificateur, et réduction à la diagonale (§ 2.1, § 2.7) ; lemme d'induction définissable E1, puis E2 et E3 : à r fixé, aucune structure d'Euler ne porte de 3-coloration définissable ; proposition 3.1 : d ≤ r + 5 si 2r + 3 < 3p, d ≤ 2k + 4 si 2k + 1 < 3p ; obstacle de la règle des fibres avec un ordre intégré (§ 2.5) | 14 couples sur quatre corps ; G_{4,3} ≥ 7 modulo 5, 7, 999 983 et 1 000 003 ; fonction « côté » de degré r + 1 sur ℚ pour 3 ≤ r ≤ 7 | Lemme central, existence ; croissance linéaire ; E4 esquissée ; dépend du théorème 6.1 de Krajíček 2000, non lu |
| B | L0 et Q2 ; L1 (NS et PC, 1 182 homomorphismes vérifiés) ; L2 ; L5 sous L4 et L3′ ; **théorème B1** : d ≥ 5 sur tout corps de caractéristique ≠ 2 pour k ≥ 2, par deux designs exacts ; **théorème B2** : d ≤ 5 pour k ≤ 3 sur ℚ, 𝔽₅ et 𝔽₇, par interpolation (W² − 9 ∈ I₅) ; conditions nécessaires N1 à N4 sur une structure d'Euler | **G_{4,3} = 7** sur 𝔽₅, 𝔽₇ et 𝔽_{1000003} ; G_{4,4} ≥ 7 sur 𝔽_{1000003} ; sur 𝔽₃, G_{k,1} = 5 jusqu'à k = 15 et G_{k,2} = 5 jusqu'à k = 8 | L3 réduit à L3′, qui dépend de Krajíček 2000 ; L4 ; L6 ; mécanisme de 𝔽₃ non identifié |
| C | G_{k,r} est une quadrangulation non bipartie de ℝP² (vérifiée pour k, r ≤ 4) ; certificat de degré 3 sur 𝔽₂ par la classe fondamentale modulo 2 (Q1-c) ; **Q1-d** : en caractéristique impaire, aucune combinaison à coefficients constants des identités de face ne réfute, car H₂(ℝP²; F) = 0 ; **théorème A** : d ≤ max(5, g) si car F = 0 ou 3p > g ; **théorème B** : d ≤ 6k + 3 sur tout corps, ≤ 5r + 6 en caractéristique ≠ 2 ; Q2 ; monotonie par substitution, en une ligne | NS : 18 couples ; G_{4,3} et **G_{4,4} ≥ 7** sur 𝔽₅, 𝔽₇ et 𝔽_{1000003}. PC : 3, 4, 4 et ≥ 5 pour g = 5, 7, 9 et 11 en caractéristique impaire, 3 sur 𝔽₂ ; prix 2-adique de la fonction côté, qui saute à g = 9 | **Conjecture C** : d ≥ c_p · min(k, r) pour tout p impair ; lemme D_p ; conjecture C′ pour PC |

## Prémisses communes

1. **Un même invariant : l'enroulement des cycles impairs courts.** Le W(C₀) de B, le K de A et le S(γ) de C sont le même objet : la somme des pas ±1 d'une coloration le long d'un cycle impair. C₀ est le cycle du niveau 0, de longueur 2k + 1. Le cycle Γ, qui passe par z, a la longueur 2r + 3. Toutes les majorations connues l'inversent ou en lisent une information modulo 4. `[Inférence]` La maille impaire g = min(2k + 1, 2r + 3), que C introduit, est le paramètre naturel des trois rapports. A le constate dans son tableau (§ 4.2) ; B le retrouve dans N4 ; C en fait sa thèse.
2. **Le régime de la question 1 est g ≥ 3p.** Les trois rapports établissent la même frontière par trois chemins. Les voies par W et par K meurent modulo p dès que 2k + 1 ≥ 3p et 2r + 3 ≥ 3p (B, N4 ; A, remarque 3.2). Pour 3p > g, d ≤ max(5, g) (C, théorème A) et d ≤ r + 5 (A, proposition 3.1). À p fixé, la question 1 ne porte que sur min(k, r) ≫ p, et 𝔽₃ y entre dès le départ.
3. **L'obstruction est d'ordre 2 et devient invisible quand 2 est inversible.** Trois formes :
   - en topologie (C) : H₁(ℝP²) a une torsion d'ordre 2, et 2·S(C₀) est une somme de faces ;
   - en algèbre (B, N3) : annuler K demande une différence de caractéristiques égale à ±1/2 modulo p^ν, ce qui n'est possible que pour p impair ;
   - en théorie des modèles (A, § 2.4 ; bibliothécaire, § En bref) : si 2 n'est pas inversible, aucune coloration définissable n'existe, car χ(C) = 2χ(E).

   `[Inférence]` C'est la même identité 2·S(C₀) = Σ ε_Q S(∂Q), lue modulo 2, puis modulo p impair. Elle explique le degré 3 sur 𝔽₂. Elle explique aussi pourquoi rien ne borne a priori le degré en caractéristique impaire. La direction avait prévu ce point dans ses notes (point 3) ; C le démontre pour les certificats linéaires (Q1-d).
4. **Faits admis.** Les trois explorateurs utilisent la monotonie (C-501, niveau 2), et B et C la redémontrent. Tous trois utilisent le minorant 5, que B redémontre (B1). Tous trois utilisent aussi le fait admis de non-coloriabilité, que C redérive par Youngs 1996, cité de mémoire.

## Mécanismes distincts

| | A | B | C |
|---|---|---|---|
| Langue | théorie des modèles : structures d'Euler, induction définissable | algèbre linéaire exacte : designs, interpolation, carte lemme par lemme | topologie : quadrangulation de ℝP², homologie des faces, enroulement |
| Ce qui est nouveau | E1 à E3 : à r fixé, l'induction définissable interdit toute structure d'Euler utile, ce qui est l'ombre de 4r + 7 ; obstacle de la règle des fibres avec un ordre (§ 2.5) | B1 sans recours au rang ; B2 par interpolation ; N1 à N4 ; valeur exacte 7 | Q1-d (aucun certificat linéaire en caractéristique impaire) ; borne linéaire 6k + 3 sur tout corps ; degré PC qui croît avec g ; loi de la maille impaire |
| Solveur | `ns_groupes` (orbites, groupe diédral × C₂) | `ns_orbites.c` (orbites, design revérifié) | `nsc.c` (codage réduit, idéal monomial, élimination par termes de tête) |
| Où il bute | Krajíček 2000 non lu ; transfert avec ordre intégré | L3′ et L4 ; mécanisme de 𝔽₃ | construction de designs exactement cohérents sur une surface non orientable (lemme D_p) |

## Ce que la confrontation explique

- **Pourquoi 𝔽₂ est à part.** Seule la caractéristique 2 lit l'obstruction de façon linéaire, par la classe fondamentale [ℝP²] ∈ H₂(X; 𝔽₂), en degré 3. Le cycle 87 avait la valeur 3 ; C en donne la raison. La seconde recherche rattache le compte des arêtes cohérentes au critère publié d'imparité des quadrangulations (Archdeacon et coauteurs 2001, Mohar et Seymour 2002, Mohar, Simonyi et Tardos 2010).
- **Pourquoi G_{4,3} est le premier saut.** G_{4,3} est le premier couple où les deux cycles impairs courts ont tous deux une longueur au moins 9. Les valeurs ±9 deviennent possibles à la fois pour W et pour K (B, lemme I, « quatrième voie ») ; le prix de 1/S et de la fonction côté passe de 2 à 5 (C, Q1-f) ; la maille impaire vaut 9 (A, § 4.2). Les trois lectures désignent le même couple pour la même raison.
- **Pourquoi la voie d'Euler n'est pas fermée.** A et B montrent qu'une structure d'Euler utile n'est ni pseudo-finie, ni o-minimale. Elle vérifie l'induction pour ses formules et n'a pas d'alternance définissable le long du cycle. Aucun des deux n'a trouvé d'obstruction pour p impair. `[Inférence]` Une solution dans une telle structure fournit un design par évaluation (notes de la direction, point 4) : L4 suffit pour D_p. Les deux formulations du manque se rejoignent donc.
- **Ce que la confrontation n'explique pas.** Sur 𝔽₃, l'enroulement S est identiquement nul (C) et toutes les voies par invariant sont vides (B). Pourtant le degré vaut 5 jusqu'à k = 15 pour r = 1, et 4 pour k = 1. Le certificat de 𝔽₃ n'est identifié par personne.

## Obligations de la carte

| Nº | État après confrontation | Pièces |
|---|---|---|
| L0 | démontré (A, B, C, bibliothécaire) | A § 1, B § L0, C § Q2 |
| L1 | démontré, NS et PC (B ; C par substitution) ; C-501 peut monter après relecture | B § L1, C § Q1-g |
| L2 | démontré (A § 2.1, B § L2) | `uniformisation.py` |
| L3 | ouvert, réduit à L3′ (B) ; obstacle démontré pour un transfert « par types » avec ordre (A § 2.5) ; **dépend du théorème 6.1 de Krajíček 2000**, demandé à l'auteur du carnet le 7 décembre, pas encore arrivé | A § 2.6, B § L3 |
| L4 | ouvert ; conditions nécessaires : E1 à E4 (A), N1 à N4 (B) ; pas d'obstruction trouvée pour p impair | |
| L5 | démontré sous L4 et L3′ ; classes de résidus traitées (B § L5, bibliothécaire § 5.4) | |
| L6 | ouvert ; hypothèse logarithmique **non soutenue** : D₂ = 5, D₃ ∈ {7, 8} (7 selon B), aucune réfutation en O(log r), toutes les voies connues ont un coût linéaire | A § 3.4, B § L6 |
| L7 | calculé pour G_{4,3} et G_{4,4} (B) ; une quatrième voie à annuler (φ(W), φ(K)) ; construction générale ouverte, c'est D_p | B § L7, C § Q1-h |
| L8 | calculé, concordant entre les trois solveurs sur tous les couples communs | tableau ci-dessous |

**Concordance des petits cas.** Sur tous les couples calculés par au moins deux explorateurs, les valeurs coïncident :
- k = 1 : 4 sur 𝔽₃, 5 ailleurs, sauf (1,1), qui vaut 4 partout ;
- 5 pour tout couple de maille impaire 5 ou 7 avec k ≥ 2 ;
- G_{4,3} : aucune réfutation de degré 6 sur 𝔽₅, 𝔽₇ et 𝔽_{1000003} ; aucune de degré 5 sur 𝔽₃.

A et B obtiennent le même rang au degré 6 (9 283 143) avec deux programmes, ce qui contrôle leur décomposition commune en orbites. C trouve la même conclusion avec une autre formulation (codage réduit, rang 901 353).

## Doublons et dépendances

- **Q2** est démontrée quatre fois : il faut une seule rédaction, celle de A (théorème 1.2, qui traite aussi PC).
- **La monotonie** est redémontrée par B et par C ; la preuve en une ligne de C (substitution x_{v,a} ↦ x_{φ(v),a}) suffit.
- **La borne 5 pour k ≤ 3** est obtenue deux fois : B2 par interpolation, sur ℚ, 𝔽₅ et 𝔽₇ ; théorème A de C par inversion de S, sur ℚ et sur 𝔽_p avec 3p > g, ce qui couvre aussi r ≤ 2. C'est le même mécanisme, l'inversion de W² − 9. Il faut garder l'énoncé de C, plus large, et la vérification de B.
- **La valeur 7 de G_{4,3}** ne repose que sur B (réfutation de degré 7, rang 12 407 391). Elle doit passer à l'audit avant d'être citée comme exacte.
- **Sur ℚ**, « d(G_{4,3}) ≥ 7 » dépend de ce qu'un des premiers testés soit hors de E(G_{4,3}). Personne ne l'a démontré.
- **B1** (≥ 5 sur tout corps de caractéristique ≠ 2) remplace le minorant 5 de niveau 2 du cycle 87, s'il tient à la relecture. Il dépend de deux designs exacts vérifiés par deux programmes (`design_Q.py`, `verif_design.py`).

## Ce que devient le pronostic de la direction

La direction attendait le critère d'Euler de Krajíček 2000 (notes, point 1) et redoutait trois issues.
- **(a) La famille n'entre pas dans le cadre.** Ni établie, ni exclue. Le cadre publié, tel que Riis 2026 le rappelle, exige un langage pur et la symétrie totale ; G_{k,r} a un ordre intégré et une symétrie diédrale. A montre qu'un transfert « par types » ne se redémontre pas tel quel avec un ordre. La réponse dépend de la lecture du théorème 6.1.
- **(b) Une croissance seulement logarithmique.** Non soutenue. Les données (D₂ = 5, D₃ = 7) et les trois mécanismes plaident pour une croissance linéaire en g. Le bibliothécaire faisait l'hypothèse inverse, par analogie avec le principe d'induction.
- **(c) Une obstruction de comptage pour p impair.** Aucune n'est trouvée ; Q1-d montre au contraire que l'obstruction de comptage connue n'existe qu'en caractéristique 2.

`[Inférence]` La méthode pressentie n'a pas produit le minorant. En revanche, le cycle a remplacé une question à deux paramètres par une question à un seul paramètre, la maille impaire, avec un témoin et un manque nommé.

## Idée de C

**L'idée.** G_{k,r} est une quadrangulation non bipartie de ℝP². En caractéristique impaire, la classe fondamentale disparaît (H₂(ℝP²; F) = 0), et tout certificat doit inverser l'enroulement d'un cycle impair court. Le degré suit alors la maille impaire g = min(2k + 1, 2r + 3).

**Seconde recherche : non retrouvée.**
- Le volet 𝔽₂ était déjà dans le carnet (cycle 87). Le compte des arêtes cohérentes est le critère publié d'imparité d'une quadrangulation.
- L'enroulement et l'identité « deux fois le cycle est une somme de faces » sont publiés (Mohar et Seymour 2002 ; Gujgiczer et coauteurs 2023 ; Naserasr, Pujol et Wang 2026).
- Le lien entre degré et maille impaire, Q1-d et la borne max(5, g) sur un corps fini n'ont aucun antécédent. La seule borne de degré par une maille, Romero et Tunçel 2022, porte sur la maille ordinaire et ne s'applique pas.

**Ce que l'idée apporte au résultat.**
- Elle explique le cas 𝔽₂, que le cycle 87 constatait sans en donner la raison.
- Elle donne le paramètre qui ordonne toutes les valeurs calculées par A, B et C.
- Elle fournit la seule borne supérieure linéaire en k valable sur 𝔽₃ (6k + 3).
- Elle propose une prédiction testable et peu coûteuse : à g fixé, le degré ne bouge pas.

**Usage : retenue.** L'idée de C devient l'axe de la rédaction et du test de la phase 7.

## Décision de recherche

**Piste 1 · La maille impaire gouverne le degré (idée de C, conjecture C).**
1. *Si elle réussit*, c'est-à-dire si le lemme D_p ou une borne d ≥ c_p·g est démontré, la question 1 est tranchée par l'affirmative avec f linéaire. Le blocage « une borne qui tombe quand le système monte d'un cran » reçoit alors une explication topologique : la torsion d'ordre 2 se lit en degré borné sur 𝔽₂ et non sur 𝔽_p. La décision qui change : la recherche de familles dures pour le Nullstellensatz en caractéristique impaire passe par des quadrangulations impaires de surfaces non orientables à grande maille impaire, et non plus par des familles « uniformes » au sens d'Ajtai.
2. *Ce qui ferait changer de direction* :
   - un degré qui croît avec r à g fixé, par exemple d(G_{3,5}) > 5 ou d(G_{4,5}) > d(G_{4,3}) ;
   - ou une réfutation de degré borné indépendamment de g sur un 𝔽_p impair, en premier lieu un degré 6 pour G_{4,3} sur 𝔽₃.

**Piste 2 · Le critère d'Euler (méthode pressentie, lemme L4).**
1. *Si elle réussit*, l'uniformité devient l'axe du carnet, comme le prévoyaient les notes de la direction : on ouvre l'étape 2 de T1.
2. *Ce qui ferait changer de direction* : la lecture du théorème 6.1 de Krajíček 2000. S'il n'admet que le langage pur d'un univers, on est dans l'issue (a), et la piste 2 se ferme au profit de la piste 1, à moins qu'une version ordonnée du critère soit démontrée. Première question qui permettra de juger : le théorème 6.1 traite-t-il les sortes d'indices munies d'un ordre ?

**Piste 3 · Le mécanisme de 𝔽₃.**
1. *Si on l'identifie*, on saura si 𝔽₃ appartient à l'ensemble 𝒫 de la question 1 ; c'est le premier candidat de C.
2. Première question qui permettra de la juger : quelle est la réfutation de degré 5 de G_{2,1} sur 𝔽₃ (test proposé par B) ?

## Décision pour la suite du cycle

Le cycle continue à la phase 6, au niveau 3 visé : démonstration relue séparément, sans Lean. Aucune proposition Lean n'est figée, donc le niveau 4 n'est pas visé.

1. **Rédacteur** (un intervenant neuf). Un brouillon `laboratoire/05_PROOFS/DRAFTS/CYC-0091.md` qui contient :
   - Q2 (rédaction de A) et la monotonie (preuve de C) ;
   - B1, le théorème A de C, qui intègre B2 et la proposition 3.1 de A, et le théorème B de C ;
   - Q1-c et Q1-d ;
   - E1 à E3 et N1 à N4, comme conditions nécessaires sur une structure d'Euler ;
   - la réduction exacte de la question 1 au lemme L_𝒫(d), avec ses deux formes, L4 et D_p ;
   - la conjecture C, avec les valeurs calculées comme témoins, et non comme preuve.
2. **Expérience** (phase 7, sous plafond). Le test de la seconde recherche :
   - G_{3,5} et G_{3,6} au degré 5 puis 4 sur 𝔽₅ et 𝔽_{1000003} ;
   - G_{4,5} et G_{5,3} au degré 6 ;
   - la dimension de l'espace des λ de Q1-d sur 𝔽₂, 𝔽₃ et 𝔽₅ pour k, r ≤ 4 ;
   - le rejeu de la réfutation de degré 7 de G_{4,3} trouvée par B, avec un autre programme si possible.
3. **Contradicteur.** Il reçoit l'énoncé et le brouillon. Points à éprouver :
   - la preuve de Q1-d : passe-t-on bien des relations de degré 2 aux 2-cycles ?
   - la cohérence des faces de ℝP² au-delà de k, r ≤ 4 ;
   - B1 sans rang ;
   - la portée de E1 : quel ordre, quelles formules ?
4. **Auditeur.** Il rapproche les objections des expériences, rejoue les certificats et mesure le coût.
5. **Krajíček 2000.** Si le PDF arrive avant la rédaction, le rédacteur lit le théorème 6.1 et tranche l'issue (a). Sinon, l'issue (a) reste ouverte, et la piste 2 est suspendue à cette lecture.

**Coût.** Cinq appels sur neuf sont faits, pour environ 1,35 million de tokens mesurés chez les agents (bibliothécaire 234 k, A ≈ 346 k, B ≈ 277 k, C ≈ 310 k, seconde recherche 181 k). Il reste trois appels prévus : rédacteur, contradicteur, et auditeur, qui conduit aussi l'expérience. Le formaliseur est retiré, faute d'énoncé Lean figé ; le quatrième appel du plafond reste en réserve.
