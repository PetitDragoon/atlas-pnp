---
aliases:
  - "Cadrage T2 (b) · la taille du principe du rang hors du corps à deux éléments : ce qui est connu, ce qui vient du codage, ce qui reste"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md"
---

# Cadrage T2 (b) · la taille du principe du rang hors du corps à deux éléments : ce qui est connu, ce qui vient du codage, ce qui reste

Statut — Fiche de cadrage écrite le 15 décembre 2026 par le lead de la route « Montrer qu'une réfutation est longue ». Elle fait suite à la clôture de la question (a) par CYC-0096. Aucun cycle n'est ouvert, et rien n'est audité ni inscrit au registre.
- Antériorité : un bibliothécaire (agent Claude Opus, contexte neuf) a relu Garlík 2026a dans sa copie locale (extraction Ghostscript) et des pages de résumé, sans ouvrir de PDF en ligne.
- Les inférences marquées `[Inférence]` viennent de ce seul agent ou de la direction. Aucun contradicteur ne les a vues.
- Le 15 décembre, après accord de l'auteur, la direction a téléchargé et lu, aux passages décisifs, Galesi 2023 (arXiv:2305.19320v1, § 1, § 3 et § 7) et Razborov 2015 (version de l'auteur du 28 mai 2014, § 2 et § 10). Voir la section « Les deux lectures de l'étape 0 ».  

Relevé — 2026-12-15  
Mots-clés — principe du rang faible, WRank, WRank_p, caractéristique impaire, corps de base, corps exprimé, codage algébrique, codage bamboo-tree, codage par couplage parfait, PCR, calcul polynomial, Nullstellensatz, substitutions aléatoires, restriction sans parité, principe des tiroirs fonctionnel, Count², Tseitin modulo 2, générateur de Nisan, codage par indicatrices, AC⁰[p]-Frege, théorie V⁰(p), Smolensky, degré exact, conjecture C-559  
Concepts — borne, transfert, verification, recherche  
Repasse — 2026-12-15, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Quand on passe du corps à deux éléments à un corps de caractéristique impaire, la difficulté de prouver qu'une matrice de grand rang ne passe pas par un goulot étroit reste-t-elle ?** En degré, oui, sur tout corps. En taille, elle reste connue pour un codage, mais à cause du codage lui-même, qui cache un principe de comptage. Pour le codage le plus proche des circuits, la question est ouverte dans les sources trouvées, et la preuve connue semble se transporter.

**Que faut-il éviter en posant la question ?** Trois pièges. La taille sans variables jumelles est trivialement exponentielle. Un corps de preuve différent du corps du calcul rend la question facile à cause du comptage modulo p. Et l'horizon AC⁰[p]-Frege est hors de portée, faute de toute borne connue dans ce système.

**Quelles questions restent bien posées ?** Deux. (b1) Le codage bamboo-tree réfuté dans PCR sur un corps de caractéristique impaire, avec m arbitraire : la preuve de Garlík et coauteurs se transporte-t-elle ? (b2) Le degré exact du Nullstellensatz de XY = I sur 𝔽_p quand p ≤ n, cas matriciel de la conjecture C-559 du cycle 96.

## En mots simples

Le principe du rang faible dit qu'une grande matrice de rang plus grand que n ne s'écrit pas comme le produit d'une matrice haute et étroite, de largeur n, par une matrice large et basse. Sur le corps à deux éléments, on sait depuis 2026 que les preuves de ce fait sont longues dans plusieurs systèmes. La question (b) demande ce qu'il en est sur un corps où 1 + 1 ≠ 0. C'est là que le principe sert à la borne de Smolensky.

La lecture montre que la question cache trois questions de natures différentes :
- certaines réponses sont déjà connues, ou s'obtiennent en une page ;
- d'autres sont « dures pour une mauvaise raison » : le codage en bits cache un comptage modulo 2, que les corps impairs ne savent pas faire ;
- deux seulement restent bien posées et ouvertes.

Pour l'océan de Floki, c'est un récif qu'on croyait unique et qui en est trois. Le premier est déjà cartographié. Le deuxième n'est qu'un banc de sable, le codage, qui bloque les bateaux pour une raison étrangère au récif. Le troisième est le vrai récif du rang, et deux chenaux y mènent.

## Ce que dit la lecture, question par question

### (b1) Les codages booléens réfutés sur 𝔽_p impair

| Codage | Statut | D'où vient la difficulté |
|---|---|---|
| Couplage parfait, toute A | **Déjà connu** : théorème 5.18 de Garlík 2026a, taille 2^{Ω(n)} en caractéristique ≠ 2, en sommes de carrés, et 2^{n^{Ω(1)}} en AC⁰-Frege | Du codage : réduction à Count² (Buss, Grigoriev, Impagliazzo et Pitassi 2001) |
| Algébrique Rank^m_n(A), produit sur F, variables 0/1 avec jumelles | **Réduit à une vérification** `[Inférence]`, sur tout corps, ℚ compris | Du rang, par le principe des tiroirs fonctionnel |
| Bamboo-tree, m = O(n), certaines A | **Réduit à un codage** `[Inférence]` : fixer X laisse un Tseitin modulo 2 sur expanseur | Du codage |
| Bamboo-tree, m arbitraire, toute A | **Ouvert** dans les sources trouvées ; le transport est plausible | Du rang, si le transport tient |
| Conséquences : générateurs itérables, formules de bornes de circuits à portes de parité que PCR ne prouve pas brièvement | **Déjà connu** en caractéristique ≠ 2, par les théorèmes 2.18 à 2.20 de Razborov 2015 `[lu]` | Du codage 𝔽₂-linéaire, par le générateur de Nisan sur expanseur |

**La vérification du codage algébrique** `[Inférence]`. Le pas de degré (lemme 5.3 de Garlík 2026a) s'écrit avec le signe « − A » et vaut sur tout corps ; le théorème 4.10, dû à Razborov 1998, est énoncé « for every field ». Le pas de taille employait une colonne de uns dont la parité devait s'annuler. On le remplace par une **restriction sans colonne de uns** : chaque colonne reçoit, avec probabilité 1/3 chacun, l'un des trois types « libre », « colonne de X à 1 et ligne de Y à 0 » ou « colonne de X à 0 et ligne de Y à 1 ». Les produits fixés sont toujours nuls, et chaque littéral meurt avec probabilité 1/3. La constante (2/3)^{|K|} est conservée sans aucune parité. Cela lève la réserve de la fiche du 11 décembre : « sur ℚ, σ ne tuerait plus les littéraux niés ».

**Le point dur du codage bamboo-tree.** Les deux premières substitutions ne remplacent que des littéraux, et elles devraient se transporter. Le τ final pose τ(u) = Σ_{ℓ≤k} τ(z) et τ(ū) = 1 − τ(u) ; il faut dériver chaque clause de sommation en degré borné modulo les axiomes de trous et de fonctionnalité. `[Inférence]` Le OU exclusif y devient une somme parce que les produits croisés s'annulent modulo la fonctionnalité, et non parce que 2 = 0. Si ce point tient, la borne 2^{Ω(n)} vaut sur tout corps, et elle vient du rang.

**Un critère opératoire pour « codage » contre « rang ».** Une difficulté vient du codage si une restriction des seules entrées laisse un principe de comptage connu, quel que soit le rang de A. Elle vient du rang si la preuve se factorise par le principe des tiroirs fonctionnel sans invoquer de comptage. La même borne tient alors sur 𝔽₂, où les chaînes de parité sont faciles.

### (b2) Le principe calculé sur 𝔽_p, à variables dans 𝔽_p

- **Degré : minorant connu** `[lu]`. Le degré PC est au moins n/2 + 1 sur tout corps, avec ou sans axiomes booléens. C'est le théorème 3.5 de Galesi, Grochow, Pitassi et She 2023 : la citation de Kunisky et Yu le numérotait 3.4, qui est en fait le théorème de Razborov 1998. Il porte sur XY = I_m, avec X de taille m × n, pour tout m > n ≥ 1, donc aussi pour m = 2n. La preuve est une substitution de degré 1 depuis le principe des tiroirs fonctionnel. Le degré du Nullstellensatz, au sens du cycle 96, le majore.
- **Degré : majorant connu.** Le certificat de Cauchy–Binet donne au plus 2(n + 1) à variables libres, sur tout corps où un mineur d'ordre n + 1 est inversible.
- **Taille sans variables jumelles : question mal posée.** Mettre à zéro une colonne de X et la ligne de Y correspondante tue tout monôme qui les mentionne. Avec le minorant de degré par colonnes, la taille 2^{Ω(n)} est **triviale** `[Inférence]`.
- **Taille en codage par indicatrices : réduit à une vérification.** On attend 2^{Ω(n/p)}, par une substitution de degré 1 vers le principe des tiroirs fonctionnel `[Inférence]`.
- **Corps de preuve différent du corps du calcul : réduit à un codage.** Le comptage modulo p y est difficile, par Buss, Grigoriev, Impagliazzo et Pitassi 2001. C'est le cas que vise la phrase de Garlík 2026a, « formally easier but conceptually less meaningful ». Cette phrase est une opinion, sans preuve.
- **AC⁰[p]-Frege : hors de portée.** Aucune borne n'y est connue pour aucune famille. Les fragments bornés sont PC sur la base {±1} (Sokolov 2020) et PC sur 𝔽_p avec variables d'extension (Impagliazzo, Mouli et Pitassi 2023 ; Dahiya, Mahajan et Mouli 2024). Aucun ne traite le rang.
- **Ce qui reste.** La valeur exacte du degré sur 𝔽_p dans le régime p ≤ n, où vit WRank_p puisque p est fixe et n croît. Elle se situe entre n/2 + 1 et 2(n + 1). Galesi 2023 ne la pose pas : ses questions ouvertes (§ 7) portent sur l'isomorphisme de tenseurs, pas sur le principe du rang.
  - C'est exactement le cas matriciel (d = 2) de la conjecture C-559 du cycle 96, dont les données sont des matrices identité.
  - Pour n = 3 (I₄) : 6 sur 𝔽₂ et 𝔽₃, 8 ailleurs. Pour n = 4 (I₅) : 8 sur 𝔽₂, 6 sur 𝔽₃, 10 sur 𝔽₅ et 𝔽₇.
  - `[Inférence de la direction]` Sur 𝔽₃, la valeur 6 se répète de n = 3 à n = 4. Si elle restait constante, elle contredirait le minorant n/2 + 1 dès n ≥ 10 (le degré du Nullstellensatz majore celui de PC). La croissance de D₃(n) est donc la première chose à mesurer.

## Les deux lectures de l'étape 0 (15 décembre 2026)

**Galesi, Grochow, Pitassi et She 2023.**
- *Le minorant.* Le théorème 3.5 donne au moins n/2 + 1 pour I(n, m), c'est-à-dire XY = I_m avec une dimension intermédiaire n < m. Il vaut sur tout corps, avec ou sans axiomes booléens. Le théorème 1.6 donne le même minorant pour l'inversion AB = I ⊢ BA = I.
- *Le majorant.* L'observation 3.3 donne 2n + 2 pour l'inversion. Le principe du rang s'en déduit en bas degré (§ 3.2).
- *Ce que l'article ne contient pas.* Rien sur la valeur exacte selon la caractéristique : **Q-b2 reste ouverte**.
- *Un fait voisin à garder.* La proposition 3.1 porte sur deux matrices de rangs r < r′ avec des axiomes d'inversibilité. Le degré y tombe à 3 en PC et à 4 en Nullstellensatz sur tout corps dont la caractéristique ne divise pas r′ − r. La caractéristique y décide donc aussi du degré, par une divisibilité, comme dans la conjecture C-559. Le lien n'est pas établi.

**Razborov 2015.**
- *Les énoncés.* Toutes les bornes de résolution de l'article passent à PCR sur tout corps de caractéristique ≠ 2 (§ 2, théorèmes 2.18 à 2.20) :
  - le générateur de Nisan sur un expanseur sans perte est difficile ;
  - il est itérable ;
  - les formules Circuit⊕_t(f), qui disent qu'une fonction n'a pas de petit circuit à portes de parité, n'ont que des réfutations de taille exp(t^{Ω(1)}).
- *L'outil.* La preuve (§ 10) passe par Ben-Sasson et Impagliazzo 2010 : en caractéristique ≠ 2, une réfutation PCR d'un système 𝔽₂-linéaire donne une réfutation par résolution de largeur au plus double. La difficulté vient donc bien du codage 𝔽₂-linéaire.
- *La taille.* Elle se compte en monômes.
- *Pour Q-b1.* Les conséquences que Garlík et coauteurs obtiennent sur 𝔽₂ étaient déjà connues en caractéristique impaire. Q-b1 ne peut apporter qu'un principe nouveau, difficile pour une raison de rang plutôt que de parité.

## Deux questions candidates (à figer)

> **Q-b1.** Soit F un corps de caractéristique impaire, m > n ≥ 16 avec 8 | n, et A ∈ {0,1}^{m×m}. Toute réfutation PCR_F de la CNF BTRank^m_n(A) (définition 5.19 de Garlík 2026a) a-t-elle une taille au moins 2^{cn}, pour une constante absolue c > 0 ?

Réponses qui comptent :
- **Oui** : une preuve qui se factorise par Razborov 1998 sans Count² ni Tseitin, avec la table de chaque usage de 𝔽₂ dans les théorèmes 5.7 et 5.20 et de son remplacement ;
- **Non** : une étape qui échoue, avec un témoin calculé sur 𝔽₃, par exemple une clause de sommation que τ ne dérive pas en degré borné.

Lemme d'étape 0, à écrire en marge : la borne du codage algébrique sur tout corps, par la restriction sans parité.

> **Q-b2.** Pour p premier impair fixé et n ≥ p, quel est le degré minimal D_p(n) d'un certificat du Nullstellensatz des équations XY = I_{n+1}, à variables libres sur 𝔽_p, multiplicateurs compris ? Puis, si le temps le permet, pour m = 2n, le cas de WRank_p.

Réponses qui comptent :
- une formule démontrée à p fixé ;
- ou une table de D_p(n) pour p ∈ {3, 5} et n jusqu'à 5 ou 6, avec certificats et témoins duaux vérifiés. Elle doit trancher C-559 dans le cas matriciel et donner une loi de croissance : pente 2, pente < 2, ou palier.

Le solveur exact modulo p du cycle 96 se réutilise.

## Comparaison des deux questions (critères du protocole)

| Critère | Q-b1 (taille, codage bamboo-tree) | Q-b2 (degré exact sur 𝔽_p) |
|---|---|---|
| Pertinence | Dit si la difficulté du rang survit hors de 𝔽₂ pour le codage qui sert aux formules de bornes de circuits | Mesure l'effet de la caractéristique sur le principe qui sert à la borne de Smolensky ; prolonge directement un résultat validé |
| Nouveauté | Ouvert dans les sources trouvées. Les conséquences de type générateur sont déjà connues par Razborov 2015 (lu) : l'apport serait le principe lui-même | Ouvert entre n/2 + 1 et 2(n + 1) ; Galesi 2023 (lu) ne traite que le minorant |
| Faisabilité | Transport d'une preuve longue (101 pages), dont l'extraction est abîmée aux définitions 5.21 et 5.25 | Calcul exact de taille croissante ; n = 5 sur 𝔽₃ est probablement à la limite du solveur |
| Vérifiabilité | Preuve écrite ; seuls de petits témoins se calculent | Certificats vérifiables mécaniquement ; énoncés Lean possibles à n fixé |
| Risque principal | Une difficulté qui viendrait du codage (régime m = O(n)) | La table ne montre aucune loi nette |

Les deux questions ne sont pas classées par leur proximité avec P contre NP.

**Recommandation du lead.**
1. L'étape 0 de lecture est faite le 15 décembre (Galesi 2023 et Razborov 2015). Elle ne ferme aucune des deux questions.
2. Puis Q-b2, comme cycle court. Elle prolonge un résultat validé avec un outil déjà écrit, et elle teste une conjecture inscrite.
3. Q-b1 ensuite, comme cycle long. La restriction sans parité du codage algébrique lui sert d'étape 0.

## Ce que le carnet savait déjà

Requêtes tapées le 15 décembre 2026 par la direction, puis reprises par le bibliothécaire.
- **Par le sens** (`mots_sens.py -k 8` et `-k 10`) :
  - « taille d'une réfutation du principe du rang en caractéristique impaire » : la fiche du principe du rang faible, les méta-mathématiques des bornes algébriques, le cadrage T2, le degré SoS, le pont vers Tseitin, la fiche du cycle 96.
  - « borne de taille du calcul polynomial sur F_p pour un codage booléen sur F_2 » : le blocage « lire une séparation algébrique sur les bits », la fiche du rang faible (section sur la caractéristique 2), le cadrage T2 et ses corrections, la fiche 12.
  - « auto-réduction par substitutions aléatoires et borne de taille PCR » : les méta-mathématiques des bornes algébriques, la fiche du rang faible, le concept « réduire la taille d'une représentation », l'amplification de l'écart du PCP.
  - « théorie V0(p) et borne de Smolensky prouvée avec le principe du rang » : la fiche du rang faible, le cadrage T2, les méta-mathématiques, le degré SoS, AC⁰[p]-Frege, Nisan–Wigderson contre AC⁰-Frege, la fiche du cycle 96.
  - Celles du bibliothécaire, sur la difficulté du codage modulo 2 (rang 1 : le pont vers Tseitin) et sur les bornes PC pour les identités matricielles : rien de neuf.
- **Par les mots** : « rang faible », « WRank », « Tseitin caractéristique » et `rg -il "weak rank|rang faible|WRank|BTRank" fiches/` ne rendent que cinq fiches, toutes du 11 décembre. Il n'existe aucune fiche dédiée à Razborov 2015, Galesi 2023, Buss et coauteurs 2001 ou Sokolov 2020.
- **Lues en entier** : la [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|fiche du principe du rang faible]], le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage T2]], la [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|fiche du cycle 96]], la [fiche AC⁰[p]-Frege](2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md) et le [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|pont vers Tseitin]].
- **Bilan.**
  - Le carnet avait les énoncés de Garlík 2026a, les quatre usages de 𝔽₂ et la scission (b1)/(b2).
  - Il avait aussi deux inférences non vérifiées : le pas de degré indépendant du corps, et une parité à corriger sur 𝔽_p.
  - Il avait enfin la conjecture C-559.
  - Il ignorait que Razborov 2015 couvre déjà les conséquences en caractéristique ≠ 2, que la parité peut être supprimée plutôt que corrigée, et que (b2) est le cas matriciel de C-559.

## Rapport aux barrières

- **Relativisation** : sans objet. Ce sont des bornes dans des systèmes de preuve fixés.
- **Preuves naturelles** : le lien passe par les générateurs. Une borne de taille pour un générateur est l'inverse d'une preuve naturelle dans le système, mais aucune conséquence nouvelle n'est attendue en caractéristique impaire (Razborov 2015).
- **Algébrisation** : sans objet.

## Conditions de réexamen

- ~~Galesi 2023 donne déjà le degré exact sur 𝔽_p~~ : écarté le 15 décembre, son texte ne donne que le minorant.
- Une prépublication de 2026 traite le principe du rang hors de 𝔽₂ : Q-b1 devient une lecture.
- Le solveur ne dépasse pas n = 4 sur 𝔽₃ : Q-b2 se reformule en preuve à p = 3, sans table.

## Familles et sphères

- Familles : réduction, algébrisation · sphère de départ : logique et preuve · sphère visée : algèbre (rang sur un corps fini, idéaux déterminantiels), probabilités (substitutions aléatoires)

## Non vérifié

- Toutes les marques `[Inférence]` : la restriction sans parité, le τ final du codage bamboo-tree sur 𝔽_p, la taille triviale sans jumelles et la borne 2^{Ω(n/p)} en indicatrices.
- Le cas x^p = x n'est pas couvert à la lettre par Galesi 2023, qui traite les variables libres ou booléennes. `[Inférence]` La substitution 0/1 vérifie x^p = x, donc le minorant devrait s'étendre.
- La version de Razborov 2015 lue est la version de l'auteur (28 mai 2014), pas le texte des Annals.
- Les définitions 5.21 et 5.25 de Garlík 2026a, abîmées dans l'extraction.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md` | précise la question (b) du cadrage : trois cas connus ou réduits à un codage, deux questions ouvertes bien posées |
| `2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams.md` | prolonge la section sur la caractéristique 2 : une restriction sans colonne de uns supprime la parité dans le codage algébrique (inférence non vérifiée) |
| `2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2.md` | s'appuie sur la conjecture C-559 et sur le solveur modulo p pour poser le degré exact de XY = I sur 𝔽_p |
| `2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises.md` | rapproche la difficulté du codage bamboo-tree pour m = O(n) de celle de Tseitin modulo 2 en caractéristique impaire |

## Sources

- Garlík 2026a : M. Garlík, S. Gryaznov, H. Ren et I. Tzameret, « The Weak Rank Principle: Lower Bounds and Applications », STOC 2026, arXiv:2608.08760 `[lu, copie locale]`.
- Galesi 2023 : N. Galesi, J. A. Grochow, T. Pitassi et A. She, « On the algebraic proof complexity of Tensor Isomorphism », CCC 2023, arXiv:2305.19320 `[lu : § 1, § 3 et § 7]`. Copie locale dans `bibliotheque/03-complexite-des-preuves/galesi-grochow-pitassi-she-2023/` (SHA-256 5a2495ad…13f1).
- Razborov 2015 : A. A. Razborov, « Pseudorandom generators hard for k-DNF resolution and polynomial calculus resolution », Annals of Mathematics 181(2), 2015, doi:10.4007/annals.2015.181.2.1 `[lu : § 2 et § 10, version de l'auteur]`. Copie locale dans `bibliotheque/03-complexite-des-preuves/razborov-2015/` (SHA-256 c506ab94…898a).
- Razborov 1998 : A. A. Razborov, « Lower bounds for the polynomial calculus », Computational Complexity 7, 1998 `[non lu, via Garlík 2026a]`.
- Impagliazzo 1999 : R. Impagliazzo, P. Pudlák et J. Sgall, « Lower bounds for the polynomial calculus and the Gröbner basis algorithm », Computational Complexity 8, 1999 `[résumé seulement]`.
- Buss 2001 : S. Buss, D. Grigoriev, R. Impagliazzo et T. Pitassi, « Linear gaps between degrees for the polynomial calculus modulo distinct primes », JCSS 62, 2001 `[résumé seulement]`.
- Sokolov 2020 : D. Sokolov, « (Semi)algebraic proofs over {±1} variables », STOC 2020 `[résumé seulement]`.
- Impagliazzo 2023 : R. Impagliazzo, S. Mouli et T. Pitassi, « Lower bounds for Polynomial Calculus with extension variables over finite fields », CCC 2023, doi:10.4230/LIPIcs.CCC.2023.7 `[résumé seulement]`.
- Dahiya 2024 : Y. Dahiya, M. Mahajan et S. Mouli, « New lower bounds for Polynomial Calculus over non-Boolean bases », SAT 2024, doi:10.4230/LIPIcs.SAT.2024.10 `[résumé seulement]`.
- Kunisky 2026 : D. Kunisky et X. Yu, arXiv:2611.05250 `[lu, fiche du carnet]`.

## Pièces

- Brouillon du bibliothécaire, hors projet (non conservé dans le carnet). Son contenu utile est repris ici.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (précise la question (b) du cadrage : trois cas connus ou réduits à un codage, deux questions ouvertes bien posées)
- prolonge : [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|Résolution · Faut-il de longues preuves pour voir qu'une matrice de grand rang ne passe pas par un goulot plus étroit ?]] (prolonge la section sur la caractéristique 2 : une restriction sans colonne de uns supprime la parité dans le codage algébrique (inférence non vérifiée))
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|Le degré du Nullstellensatz d'une décomposition en deux termes vaut 3d, sauf en caractéristique 2 où il tombe à 2d, et il ne voit pas le rang limite]] (s'appuie sur la conjecture C-559 et sur le solveur modulo p pour poser le degré exact de XY = I sur 𝔽_p)
- compare : [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9]] (rapproche la difficulté du codage bamboo-tree pour m = O(n) de celle de Tseitin modulo 2 en caractéristique impaire)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md`](../../../fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md)
