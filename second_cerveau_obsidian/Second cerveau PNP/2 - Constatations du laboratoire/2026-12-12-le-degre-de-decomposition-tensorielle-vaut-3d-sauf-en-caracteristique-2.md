---
aliases:
  - "Le degré du Nullstellensatz d'une décomposition en deux termes vaut 3d, sauf en caractéristique 2 où il tombe à 2d, et il ne voit pas le rang limite"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2.md"
---

# Le degré du Nullstellensatz d'une décomposition en deux termes vaut 3d, sauf en caractéristique 2 où il tombe à 2d, et il ne voit pas le rang limite

Statut — CYC-0096 clos au niveau 3 le 12 décembre 2026 (protocole 3, sans générateurs). Question (a) de la [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|fiche de cadrage T2]], route « Montrer qu'une réfutation est longue ». Résultat local sur un système de preuve algébrique et une famille d'équations. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0096-audit.md) · [démonstration validée, v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) · affirmations C-551 à C-559.  
Relevé — 2026-12-12  
Mots-clés — Mission Floki, cycle 96, Nullstellensatz, degré de réfutation, décomposition tensorielle, rang tensoriel, rang limite, tenseur W, variété de Segre, variété tangentielle, aplatissements, faisceaux de matrices, caractéristique 2, caractéristique positive, témoin dual, graduation, quadrique, Xie 2026, Kunisky et Yu 2026, preuves produites par des modèles, Lean  
Concepts — borne, transfert, verification, modele  
Repasse — 2026-12-12, direction de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Pour prouver qu'un tableau de nombres à d entrées n'est pas la somme de deux produits simples, de quel degré a-t-on besoin ?** D'un degré exactement 3d, quel que soit le tableau, pourvu qu'on calcule dans un corps où 2 ≠ 0. Dans un corps où 1 + 1 = 0, le degré 2d suffit toujours, et il est nécessaire.

**Ce degré distingue-t-il les tableaux qu'on peut approcher par deux produits simples de ceux qu'on ne peut pas approcher ?** Non. Le tableau W, approchable par deux produits, et un tableau de même format qui ne l'est pas demandent exactement le même degré, sur tout corps. Le degré ne voit pas le rang limite.

**L'annonce récente selon laquelle ce degré vaut toujours 3d est-elle juste ?** Oui sur les nombres complexes, où elle est posée : le cycle la confirme par une preuve indépendante, qui se passe des théorèmes de caractéristique 0 qu'elle importait. Elle ne s'étend pas aux corps où 1 + 1 = 0, où la valeur est 2d.

## En mots simples

Un tenseur d'ordre d est un tableau de nombres à d entrées. Il est de rang au plus 2 s'il s'écrit comme somme de deux « produits simples » de vecteurs. Pour démontrer qu'un tenseur n'est pas de rang 2, on écrit les équations « T = premier produit + second produit », puis on combine ces équations, avec des polynômes multiplicateurs, jusqu'à obtenir 1 = 0. Le degré de la combinaison mesure la difficulté de la preuve.

Ce degré vaut toujours 3d, ou toujours 2d. Le « 3 » vient d'un seul facteur 2 : au niveau 2d, toute tentative de preuve aboutit à 2·x = −1 avec x = 0, ce qui n'est contradictoire que si 2 ≠ 0. Dans un corps où 2 = 0, une forme quadratique qui s'annule sur tous les produits simples fournit directement la preuve au degré 2d.

Pour l'océan de Floki, c'est une boussole qui ne réagit pas au courant qu'on voulait mesurer. Le rang limite, cette frontière floue entre « deux produits » et « approchable par deux produits », est invisible pour ce système de preuve. La boussole ne réagit qu'à la nature du corps, 2 ≠ 0 ou 2 = 0.

## Ce qui a débloqué

- **Familles** — algébrisation, construction
- **Sphère de départ** — logique et preuve (complexité des preuves : degré du Nullstellensatz)
- **Transformation** — Lire le degré d'une réfutation des équations de décomposition comme une question de géométrie des tenseurs. Classer les tenseurs de rang > 2 par leurs aplatissements : un aplatissement de rang ≥ 3 ramène à une matrice 3 × 3 de rang 3, sinon le tenseur se contracte exactement sur W. Le degré se transporte par restriction et regroupement des modes.
- **Sphère d'accueil** — algèbre (rang tensoriel, faisceaux de matrices 2 × 2, formes quadratiques en caractéristique 2)
- **Outil** — Une graduation par blocs de rang un (D est un multiple de d), deux certificats entiers de base (I₃ en degré 6 et W en degré 9), un lemme de contraction élémentaire et un témoin dual « moitié-moitié » (a₁ = a₂ = T/2) — ancrage : « Le « 3 » vient d'un seul facteur 2 »
- **Hypothèse qui rend l'outil applicable** — Variables libres sans axiome booléen ; deux termes exactement ; degré compté multiplicateurs compris ; corps quelconque, le rang étant pris sur sa clôture algébrique — ancrage : « pourvu qu'on calcule dans un corps où 2 ≠ 0 »
- **Forme d'obstacle levé** — La preuve annoncée s'appuyait sur une classification de la variété des tenseurs de rang limite 2, connue seulement en caractéristique 0. Un lemme de contraction élémentaire la remplace en toute caractéristique — ancrage : « qui se passe des théorèmes de caractéristique 0 qu'elle importait »
- **Ce que l'outil ne donne pas** — Aucune borne de taille ; rien pour les codages booléens (avec x² = x le degré change) ; rien pour le calcul polynomial ; pour r ≥ 3 termes, seulement des données et une conjecture
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (degré exact dans un système de preuve fixé, sur une famille d'équations fixée)

## Résultat

**Théorème (C-551, niveau 3).** Soit F un corps, d ≥ 2, et T un tenseur d'ordre d sur F, de format quelconque, de rang > 2 sur la clôture algébrique F̄. Pour les équations f_J = Σ_{i=1}^{2} Π_t V^{(t)}_{J_t,i} − T_J, à variables libres, et le degré max deg(g_J f_J) :
- D_F(T) = 3d si car F ≠ 2 ;
- D_F(T) = 2d si car F = 2.

Le degré des seuls multiplicateurs vaut D − d.

**Les pièces de la preuve.**
1. **Graduation** (tout corps). Chaque f_J est homogène de degré 0 pour une graduation par étiquette et par mode. Un certificat se réduit donc aux monômes « équilibrés », produits de blocs de rang un. D'où D ∈ dℤ, et D ≥ 2d, puisque des multiplicateurs constants ne suffisent jamais.
2. **Minorant 3d** (car F ≠ 2, C-552). La forme linéaire « moitié-moitié », qui attribue T/2 à chacun des deux termes, est un témoin dual. C'est la forme A.1 de Xie pour deux termes. Preuve équivalente : au niveau 1, les conditions forcent C′ = −Cᵀ et (C + Cᵀ)T = 0, puis −TᵀCT = 1, alors que 2·TᵀCT = 0.
3. **Transport** (C-554). Si T′ = (⊗A_j)(T^♭) pour un regroupement des modes en m paquets, alors D(T)/d ≤ D(T′)/m.
4. **Cas A, un aplatissement de rang ≥ 3.** Le regroupement en deux paquets ramène à I₃. Son certificat entier de degré 6, tiré de det(I₃ + F) = 0, donne 3d. Sur 𝔽₂, un certificat de degré 4 donne 2d.
5. **Cas B, tous les aplatissements de rang ≤ 2.**
   - Le lemme de contraction (C-553) dit que T se contracte exactement sur W = e₁e₁e₂ + e₁e₂e₁ + e₂e₁e₁. Sa preuve passe par la concision, le regroupement des modes 3 à d et la classification des faisceaux 2 × 2 ; elle vaut en toute caractéristique, sans classification de la variété sécante.
   - Le certificat entier de W en degré 9, transporté, donne 3d. Sur 𝔽₂, le certificat de degré 6 (13 termes) donne 2d.
6. **Caractéristique 2** (C-555). Une quadrique q nulle sur les tenseurs de rang un, de forme polaire B avec B(T, ·) = 0 et q(T) ≠ 0, donne un certificat de degré 2d. Pour I₃, q = σ₂, la somme des mineurs principaux 2 × 2. Pour W, q est la somme de trois mineurs. Le certificat entier de W en degré 9 se réduit modulo 2 en celui de degré 6.

**Corollaires.**
- **Rang limite (C-556).** Au format 2 × 2 × 3, W complété (rang limite 2) et S = e₁e₁e₁ + e₂e₂e₂ + (e₁+e₂)(e₁+e₂)e₃ (rang limite 3) ont le même degré, 9, ou 6 en caractéristique 2.
- **Valeurs exactes (C-557).** I₃ vaut 6, W, W complété, S et ⟨3⟩ valent 9, W₄ vaut 12 et W₅ vaut 15, sur ℚ, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃ ; sur 𝔽₂, ces valeurs tombent à 4, 6, 8 et 10.

**Réfuté (C-558, cause : contre-exemple).** L'extension de « D = 3d » à 𝔽₂, que posait la question figée du cycle. Le théorème 5.1 de Xie 2026 ne porte que sur ℂ : il n'est pas réfuté. Témoin : W sur 𝔽₂, de degré 6. Voir la [mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).

**Conjecture (C-559), à r ≥ 3 termes.** Pour T avec un aplatissement de rang ≥ r + 1, D^{(r)} < d(r + 1) si et seulement si 0 < car F ≤ r. Données conformes :

| Tenseur | r | Corps où D chute | Valeur après chute | Valeur ailleurs |
|---|---|---|---|---|
| I₄ | 3 | 𝔽₂, 𝔽₃ | 6 | 8 (ℚ, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃) |
| tenseur 2 × 2 × 4 | 3 | 𝔽₂, 𝔽₃ | 9 | 12 |
| I₅ | 4 | 𝔽₂, 𝔽₃ | 8 sur 𝔽₂, 6 sur 𝔽₃ | 10 (𝔽₅, 𝔽₇) |

La frontière coïncide avec l'inversibilité de r! dans la forme A.1. Ces données n'ont pas été rejouées par l'audit.

**Vérifications.** Les pièces ont été vérifiées six fois, de façon indépendante :
- par trois explorateurs ;
- par un expérimentateur, sur 42 valeurs (certificats développés exactement, témoins duaux vérifiés sur tous les monômes) et 396 tenseurs aléatoires ;
- par un contradicteur, sur des formats et des corps hors du générateur (𝔽₄, 𝔽₉) ;
- par l'auditeur ;
- par la direction, qui a revérifié le certificat de W sur 𝔽₂ ;
- par Lean 4 : les certificats de I₃, W, W complété, S, ⟨3⟩ et W₄ y sont prouvés comme identités de polynômes formels, ainsi que l'obstruction de niveau 1 sur tout anneau où 2 ≠ 0 (reçu de `controler-lean` sur `Cyc96.W_Z_degre9`).

Le lemme de contraction est contrôlé de façon exhaustive aux formats 2⁴ (𝔽₂, 𝔽₃, 𝔽₄, 𝔽₅) et 2⁵ (𝔽₂), sans exception, mais il reste hors de Lean.

## Portée

- **Pour la route « Montrer qu'une réfutation est longue ».**
  - La question (a) du cadrage T2 est fermée. Pour deux termes et des variables libres, le degré du Nullstellensatz ne voit pas le rang limite. La piste « le degré voit le rang limite » s'arrête pour r = 2.
  - Elle ne survit qu'à r ≥ 3 termes, en caractéristique ≤ r (conjecture C-559), et pour le faisceau nilpotent de Xie (3m + 3 ≤ δ ≤ 3m + 6).
  - Comme l'annonçait le critère d'arrêt de la piste, la route bascule vers les questions (b1) et (b2) du cadrage : la **taille** des preuves du principe du rang en caractéristique impaire.
  - La ligne du tableau ne bouge pas : un degré constant en d ne donne aucune borne de longueur.
- **Ce que le résultat apprend sur la méthode.** La seule difficulté du degré est arithmétique : un facteur 2. Elle n'est pas géométrique. Un système de preuve à variables libres et à degré borné ne voit ni le rang limite ni la tangence ; il ne voit que la caractéristique.
- **Portée générale.** Résultat local. Il ne déplace aucune obligation de P contre NP.
- **Nouveauté.**
  - Non revendiquée sur ℂ et sur ℚ : c'est le théorème de Xie 2026, reproduit.
  - En caractéristique p, le lemme de contraction et la valeur 2d en caractéristique 2 n'ont été trouvés ni dans le carnet ni dans la littérature consultée. Mais une même famille de modèles a produit toutes les pièces, et la nouveauté reste à contrôler sur les textes avant toute annonce.
- **Provenance de la source.** Xie 2026 est une prépublication non relue par des pairs, dont les preuves sont attribuées à un système d'IA d'une autre famille (« GPT-6.0 Astra »). Le cycle en est, de fait, une première relecture indépendante.

## Ce que le carnet savait déjà

- **Avant le cycle.**
  - La [[2 - Constatations du laboratoire/2026-12-11-resolution-degre-sos-des-principes-du-rang|fiche de Kunisky et Yu]] : le cas d = 2, degré 6, et la forme L_q. Elle a servi à étalonner les trois solveurs (`memoire-utile` : transfert démontré).
  - Le [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|cadrage T2]] et ses corrections après l'étape 0 : la convention de degré à vérifier chez Xie, et l'ordre 3 comme premier cas informatif (`memoire-utile` : a changé une décision de recherche).
  - Le résumé de Xie 2026, seulement.
- **Bibliothécaire du cycle** ([livrable](../../../laboratoire/02_LITERATURE/CYC-0096-litterature.md)). Il a relu la preuve de Xie étape par étape et recalculé exactement le certificat de W. Il a localisé le trou en caractéristique p (la classification de σ₂, connue en caractéristique 0 seulement) et la division par 2 du lemme A.1. Ses requêtes par les mots et par le sens figurent dans le livrable.
- **Seconde recherche avec les mots de C** ([dépôt](../../../laboratoire/02_LITERATURE/CYC-0096-recherche-c.md)). La quadrique de caractéristique 2 et la réfutation de « 3d » sur 𝔽₂ n'ont pas été retrouvées. La source la plus proche est Havlicek, Odehnal et Saniga 2012 : une quadrique régulière contenant la variété de Segre, sans certificat.

## Le cycle en image, et les réflexes des agents

On voulait savoir si la boussole du degré réagit au courant du rang limite. Trois bateaux partis séparément ont rapporté la même carte : la boussole ne réagit qu'au sel de l'eau, c'est-à-dire à la caractéristique.

- **Le bibliothécaire** a refait la preuve de Xie avant tout le monde et a mis le doigt sur ses deux points fragiles : la caractéristique p et la division par 2.
- **L'explorateur A**, parti de la littérature, a bouché le trou de caractéristique p par un lemme élémentaire, puis a trouvé le critère exact du degré 2d.
- **L'explorateur B**, parti de la carte, a construit le tableau complet des valeurs, avec l'énumération exhaustive au format 2⁴.
- **L'explorateur C**, parti de l'énoncé seul, a vu que le « 3 » n'est qu'un facteur 2, et il a construit la quadrique de caractéristique 2. C'est l'idée absente du carnet.
- **Le contradicteur** n'a trouvé aucune faille mathématique. Il a trouvé une faute d'attribution : le cycle réfute une extension que l'énoncé figé prêtait à Xie, pas le théorème de Xie lui-même.
- **L'auditeur** a validé la version 2 et noté que la formalisation Lean n'y était pas mentionnée (errata).

## Provenance et coûts

- **Rôles.** Protocole 3, sans générateurs. Treize intervenants distincts, tous des agents Claude Opus : lecteur de Xie (direction), bibliothécaire, explorateurs A, B et C (C scellé jusqu'à la confrontation), seconde recherche, rédacteur (démonstration, puis réponse et v2), expérimentateur, contradicteur, formaliseur, auditeur.
- **Relectures.** Toutes d'origine interne. Une relecture humaine ou par une autre famille de modèles est conseillée avant toute communication extérieure, d'abord sur le lemme de contraction.
- **Coûts mesurés (tokens d'agents).**
  - Lecteur de Xie : 105 k ; bibliothécaire : 245 k.
  - Explorateurs : A 217 k, B 236 k, C 175 k ; seconde recherche : 193 k.
  - Rédacteur : 350 k, compte cumulé ; expérimentateur : 263 k ; contradicteur : 227 k.
  - Formaliseur : 275 k, interrompu une fois par une limite d'usage ; auditeur : 316 k.
  - Total : environ 2,6 millions de tokens, pour 12 appels, plafond déclaré de 12. Le formaliseur ne figurait pas au plan des notes de direction ; il a été ajouté parce que le protocole demande un contrôle Lean ou une lacune documentée.
- **Calcul.** De l'ordre de 2 h 30 sur un cœur au total, dont 1 h 14 perdue dans deux calculs arrêtés de l'expérimentateur. La session de direction n'est pas mesurée.
- **Pièces non figées.** La v2, la réponse du rédacteur et `Temoins.lean` sont rattachées au cycle par leurs empreintes, citées dans les affirmations et l'audit.

## Pièces

- Énoncé : [spec](../../../laboratoire/01_PROBLEM/cycle-0096/spec.md) ; carte : [carte](../../../laboratoire/01_PROBLEM/cycle-0096/carte.md) ; notes de direction : [notes](../../../laboratoire/01_PROBLEM/cycle-0096/notes-direction.md)
- Explorations : [A](../../../laboratoire/03_EXPLORATION/CYC-0096-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0096-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0096-C.md) ; [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0096-confrontation.md) (elle garde l'ancienne attribution à Xie, corrigée ici)
- Démonstration : [v1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0096.md), [v2 validée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md) ; [critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0096-critique.md), [réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0096-reponse.md), [audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0096-audit.md)
- Expérience : [rapport](../../../laboratoire/07_EXPERIMENTS/CYC-0096/experience.md) ; Lean : [formalisation](../../../laboratoire/06_LEAN/CYC-0096/formalisation.md)

## Sources

- Xie 2026 : Ying Xie, « Recursive Reasoning Exploration… An Exact Certificate-Degree Theorem for Two-Term Tensor Decompositions », arXiv:2611.02186v1, 1er novembre 2026 (lu en version HTML, sections 5 et annexe A).
- Kunisky 2026 : Dmitriy Kunisky et Xifan Yu, « The sum-of-squares complexity of linear-algebraic principles », arXiv:2611.05250v1.
- Havlicek 2012 : Hans Havlicek, Boris Odehnal et Metod Saniga, arXiv:1006.4492 (d'après la seconde recherche).
- Landsberg 2004 : Joseph M. Landsberg et Laurent Manivel, cité par Xie ; non utilisé par la preuve du cycle.
- Ballico 2013 : Edoardo Ballico et Alessandra Bernardi, cité par Xie ; non utilisé par la preuve du cycle.

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans|Cadrage T2 · une famille difficile pour tous les crans : générateurs, principe du rang et formules diagonales]] (résout la question (a) du cadrage : le degré ne voit pas le rang limite)
- prolonge : [[2 - Constatations du laboratoire/2026-12-11-resolution-degre-sos-des-principes-du-rang|Résolution · Quel degré faut-il pour prouver qu'une matrice de grand rang ne passe pas par un goulot étroit ?]] (prolonge le cas d = 2 (degré 6) à tout ordre et à tout corps)
- compare : [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9]] (rapproche le rôle de la caractéristique 2 de celui du mécanisme de degré 3 sur 𝔽₂)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|Résolution · Faut-il de longues preuves pour voir qu'une matrice de grand rang ne passe pas par un goulot plus étroit ?]] (s'appuie sur la lecture du principe du rang comme famille algébrique)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2.md`](../../../fiches/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2.md)
