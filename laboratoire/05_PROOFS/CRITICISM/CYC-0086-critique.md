<!-- CYC-0086 · contradicteur · 2026-12-06 · modèle claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du formaliseur et de l'auditeur · lus : 01_PROBLEM/cycle-0086/spec.md, 05_PROOFS/DRAFTS/CYC-0086.md (en entier), registre (C-488, C-490), 05_PROOFS/DRAFTS/CYC-0085-v2.md (§ 0, théorème 4), lemme 6 de 05_PROOFS/DRAFTS/CYC-0084-v2.md, 07_EXPERIMENTS/RESULTS/CYC-0086-experience.md, 07_EXPERIMENTS/CYC-0086/experience.py (structure, classe Enumeration importée en lecture) · contrôles propres dans le bloc-notes de session (ro.py, canon.py, divers.py, cor20.py) · pages web : résumés ECCC TR19-155 et LIPIcs CCC 2017.7 · non lus : rapports A, B, C, confrontation, carte, seconde recherche, notes-direction.md, memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement -->

# CYC-0086 · Critique adverse de la démonstration

## Questions et réponses

**La démonstration contient-elle une faute qui renverse un énoncé ?** Non. Les preuves des lemmes 0 à 6, des théorèmes 2, 7, 8, 15 et 18, des propositions 3 et 9 à 16 et du corollaire 20 sont justes telles qu'elles sont énoncées. La formule de r et Λ₂ = 96/475 ont été recontrôlées par un programme indépendant, dans les deux bases. La borne de Λₖ(n) − Λ_RO(k+1) ne contient pas d'erreur de comptage.

**Qu'est-ce qui est trop affirmé ?** Deux choses. La réponse à l'issue (c) présente comme un « minorant démontré » une identité conditionnelle. Et le § 9 déclare la voie du recâblage « fermée », alors que cette fermeture repose sur une inférence. Le corollaire 20 est juste, mais sa constante 2^(n+1) est superflue. Sans elle, le test de H devient possible dès n ≈ 7 à 10, et non à partir de 19.

**La conjecture H heurte-t-elle les barrières ?** Non. Le test de H ne rejette pas toutes les fonctions de petite complexité : il n'est donc pas « utile » au sens de Razborov 1997. Les fonctions pseudo-aléatoires de petite taille ont une masse négligeable sous ν. Aucune hypothèse cryptographique standard que je connaisse ne réfute H, et rien de connu ne la confirme non plus.

## Objections

### Objection 1 · majeure · Proposition 12, « Réponse à (c) », et § 9

**Argument.** La phrase « le minorant par une constante de P(δ ≠ 0) est démontré pour la seule porte de sortie, sous l'hypothèse (π(Y), π(Z)) ≠ (0, 0) » décrit une identité conditionnelle à Γ fixé : la proposition 10, point 2. Ce n'est pas un minorant sous le tirage de référence, qui est ce que demande l'issue (c). Sous ce tirage, la probabilité de l'événement π(Y) = π(Z) = 0 n'est bornée ni au niveau m ni à aucun niveau. La proposition 11 est vide pour la sortie, puisque ∂ᵥF = 1. L'issue (c), version « constante », reste donc **ouverte** au niveau m, et rien n'est démontré à niveau fixé non plus.

**Ce qui manque et qui serait facile.** À k fixé, la méthode du théorème 8, point 2, fonctionne aussi pour P(δ ≠ 0). Sous ν⁼ₖ, la masse hors tranche est au plus q ≤ (2k)^(2k)(k+1)/(n − k). Sur la tranche, P(δ ≠ 0) ne dépend que de RO_{k+1}, puisque π(e) est porté par les parties de V. On obtient ainsi une constante c_k ≥ 0, indépendante de n, calculable sur un cas fini. Elle est strictement positive dès qu'une seule fonction de RO_{k+1} a une porte de rang non nul. À k = 2, la table donne P(π(Y) = π(Z) = 0 | sortie « ET ») = 0,2727 < 1. Ce serait un vrai résultat partiel (c) à niveau fixé. La décroissance de c_k en k reste ouverte.

**Ce qui la lèverait.** Reformuler la réponse à (c) : « ouverte sous le tirage de référence au niveau m ; à k fixé, minorant c_k > 0 pour n ≥ 3k + 2 ». Ce minorant reste à énoncer et à démontrer par l'argument de la tranche. L'identité conditionnelle de la proposition 10 garde son statut de lemme.

### Objection 2 · majeure · Théorème 15, proposition 16 et § 9 (« fermé comme voie autonome »)

**Argument.** Le théorème 15 montre exactement ceci : quatre propriétés abstraites ne suffisent pas à décider Δₙ → 0. Ces propriétés sont Λ = 0, P(δ ≠ 0) = 1, la dimension pleine et la stationnarité d'une chaîne avec rejet. Le modèle est juste, mais presque tautologique : l'uniforme sur n'importe quel ensemble A est stationnaire pour une chaîne avec rejet. Il n'exclut donc pas un argument de recâblage qui emploierait une information plus fine. On peut penser à la structure locale du rejet (le rejet de (Γ, v, θ) ne dépend que de F ⊕ ∂ᵥF·(…)), à un couplage, ou à la loi conditionnelle de ξ sachant le profil. La proposition 16, point 1, est d'ailleurs l'outil exact d'un tel argument. Le pas de la proposition 16 vers « les deux questions sont équivalentes en difficulté » est marqué `[Inférence]`, à juste titre. La conclusion du § 9, « fermé comme voie autonome vers Δₙ → 0 », hérite de cette inférence. Elle est plus forte que ce qui est démontré.

**Remarque sur la fidélité du modèle jouet (mineure).** Dans le modèle, π(Ω) = A n'est pas surjective. Or, au niveau m, π(Eₘ) est l'espace entier, puisque Eₘ contient toutes les formes de degrés 2 et 3 dès que m ≥ d. La conclusion résiste, avec Ω = (A × [R]) ⊔ (Aᶜ × [1]). La chaîne reste réversible pour l'uniforme, et TV = R|A|/(R|A| + 2^q − |A|) − |A|/2^q exactement, qui tend vers 1 − |A|/2^q quand R → ∞. Il faudrait le dire.

**Ce qui la lèverait.** Écrire « réduit à une question de stabilité de E⁼ⱼ ; aucun gain démontré sur C-490 », et non « fermé ». Faire précéder la conséquence du théorème 15 de « aucun argument qui n'emploie que ces quatre propriétés ». C'est déjà la formulation de la ligne 287, qu'il faut reporter au § 9 et dans les questions et réponses.

### Objection 3 · majeure (amélioration qui change le plan d'expérience) · Corollaire 20, théorème 18, § 5 (« n ≥ 19 ») et § 8, point 3

**Argument 1 : l'union sur λ est superflue pour η₂₃.** Le théorème 4, point 2, de CYC-0085 donne η₂₃(G) ≤ ν(G) pour tout G ∈ Eₘ. Pour tout ensemble T de fonctions :

  η₂₃(Eₘ) = η₂₃(Eₘ ∖ T) + η₂₃(Eₘ ∩ T) ≤ ν(Eₘ ∖ T) + sup_F P_q(F ⊕ q ∈ T).

Soit T = {G : |dens_{S₃(0)}(G) − ½| ≥ ε}. Pour F fixé, (F ⊕ q)(1_S) contient q_S pour |S| = 3, donc les t valeurs de F ⊕ q sur S₃(0) sont i.i.d. uniformes. Il vient :

  **η₂₃(Eₘ) ≤ ν(|dens_{S₃(0)}(F) − ½| < ε) + P(|Bin(t, ½)/t − ½| ≥ ε) ≤ ν(…) + 2e^(−2ε²t).**

Le facteur 2^(n+1) disparaît. Il ne sert qu'au théorème 18, qui ne voit que le profil. À ε = 1/4, le terme d'erreur exact vaut 0,0019 à n = 7, 2,3·10⁻⁴ à n = 8 et 5·10⁻⁶ à n = 9 (calculé, `divers.py`). L'inégalité a été contrôlée à n = 4 pour j = 1 à 6 (`cor20.py`). Les η₂₃(Eⱼ) recalculés y redonnent ceux de CYC-0085 : 0,0669, 0,232, 0,5844, 0,9589 pour j = 3 à 6. À cette taille, l'inégalité est vraie mais sans contenu.

**Argument 2 : variante par la densité globale.** Avec T = {G : |dens(G) − ½| ≥ ε} sur tout le cube, E_q[(dens(F ⊕ q) − ½)²] ≤ ¼·(2^(−n) + (n + 1)²4^(−n)). En effet, deux points distincts ont le même vecteur de monômes de degrés 2 et 3 seulement s'ils sont tous deux de poids au plus 1. L'inégalité de Tchebychev donne :

  η₂₃(Eₘ) ≤ ν(|dens(F) − ½| < ε) + (2^(−n) + (n + 1)²4^(−n))/(4ε²).

Une fraction constante de fonctions **globalement** biaisées, même d'un biais ε ≫ 2^(−n/2), suffit donc à éloigner η₂₃(Eₘ) de 1.

**Argument 3 : le théorème 18 lui-même mord bien avant n = 19.** La phrase « le régime où le théorème 18 mord (n ≥ 19) » ne vaut qu'à ε = 0,1. À ε = 1/4, le terme 2^(n+1)e^(−t/8) vaut 0,028 à n = 9 et 6,3·10⁻⁴ à n = 10. Or c'est ce seuil qu'emploie le test préalable.

**Ce qui la lèverait.** Ajouter au corollaire 20 la forme sans union, avec la queue binomiale exacte, et la variante globale. Corriger « n ≥ 19 » en « n ≥ 19 à ε = 0,1, n ≥ 9 à ε = 1/4 ». Redéfinir le test du § 8, point 3. Pour juger la conséquence de H sur η₂₃, il suffit de n de 7 à 10, au lieu de n de 16 à 20. Pour Δₙ, il suffit de n ≥ 9 à ε = 1/4.

### Objection 4 · mineure · § 5, « Correction » du test de C

**Argument.** Pour F fixé, la moyenne sur e uniforme de dens_{S₃(e)}(F) est exactement la densité globale de F, car chaque point appartient à t sphères. Posons b = dens(F) − ½ et D_e = dens_{S₃(e)}(F) − ½. Comme |D_e| ≤ ½, il vient P_e(|D_e| ≥ ε) ≥ (|b| − ε)/(½ − ε). Donc ν(|b| ≥ 2ε₀) ≥ c₁ entraîne la forme faible de H avec (ε₀, 2ε₀c₁). Le test de C sur la densité globale ne mesurait pas la bonne statistique, mais il mesure une **condition suffisante** de la forme faible de H. La correction est juste sur les faits. Elle devrait ajouter ce lien, au lieu de laisser croire que la mesure de C est hors sujet.

### Objection 5 · mineure · Théorème 8 et lemme 1, point 5 (convention de comptage)

**Argument.** L'énoncé (spec, « Autre convention de comptage ») demande de dire si la réponse dépend de la convention. Le lemme 1, point 5, donne r_ord = 2^k·Σ e(Γ), mais le théorème 8 ne dit rien de l'effet de la convention. Contrôle indépendant (`ro.py`), pondération par les programmes ordonnés :
- Λ_RO^ord(3) = 96/475, parce que e ≡ 1 à k = 2 ;
- Λ_RO^ord(4) = 0,3082, égal à Λ_RO(4) ;
- Λ_RO^ord(5) = 0,3673, contre 0,3519 ;
- en base « ET » : 0,4297 contre 0,3898 à N = 5.

La conclusion qualitative est indépendante de la convention, puisque Σ_Γ e(Γ) n'est pas constante sur RO_N. Les valeurs, elles, en dépendent dès N = 5. La borne du point 2 se transporte : q ne dépend que de ν⁼ₖ, donc pas de la convention ; pour q′, chaque classe compte au plus 2^k·k! programmes hors tranche et au moins 2^k dans la tranche (e ≥ 1), d'où la même borne multipliée par k! pour q′. À écrire.

### Objection 6 · mineure · Théorème 8, point 2 (portée numérique de la borne)

**Argument.** La borne est juste : j'ai refait chaque étape, du rapport binom(n, σ)/binom(n, k+1) à la raison ½ pour n ≥ 3k + 2 et à (20k²)^k/(2·5^k)·2(k+1) = (2k)^(2k)(k+1). Mais elle est astronomique. Elle n'est sous 0,1 qu'à partir de n ≈ 15 000 pour k = 2, où elle est d'ailleurs inutile, puisque Λ₂ est exact, et de n ≈ 3,7·10⁶ pour k = 3. Elle ne couvre aucune valeur calculée : n = 4, 5 < 3k + 2. C'est une convergence qualitative avec vitesse O(1/n), pas une estimation utilisable. Il faut le dire à côté de l'énoncé. Avec la vraie masse de la tranche, binom(n, k+1)·10^k(2k − 1)!!, on gagne au moins un facteur 5^k(2k − 1)!!/2 sur q′.

### Objection 7 · mineure · § 8, point 2 (somme de s)

**Argument.** « Σs = 5^(N−1)(2N − 3)!! » contredit la preuve du théorème 8 : Σ_{RO_{k+1}} s = 2·5^k(2k − 1)!!, soit 2·5^(N−1)(2N − 3)!!. À N = 3, Σ s = 150 (96 + 3·18), et non 75. La formule du § 8 est juste si la somme ne porte que sur les fonctions normales. Il faut le préciser ou corriger.

### Objection 8 · mineure · Lemme 1 (rédaction)

1. Le point 1, cas h = ¬g avec h en sortie, affirme que « h n'est lue par personne ». C'est le point 3, démontré plus loin, mais indépendamment. Il faut inverser l'ordre ou renvoyer explicitement au point 3.
2. Point 4 : « type à transposition près » doit s'entendre comme le type orienté selon l'ordre des deux fils, transposé avec eux. Point plus utile : l'ensemble des **fonctions de portes** ne détermine pas la classe. Si un motif de (Y, Z) manque, par exemple Y ≤ Z, une porte XOR et la porte « ET » ¬Y∧Z calculent la même fonction. Deux classes distinctes, de squelettes distincts (proposition 14), portent alors le même ensemble de fonctions. C'est exactement la « bascule de type » invoquée par le mécanisme M1 du § 8. Il faut le noter au lemme 1 et à la proposition 14.

### Objection 9 · mineure · Contrôle du théorème 2

**Argument.** La force brute « dix types pour k = 3 » présuppose le lemme 1, point 2 (portes non dégénérées, fils non constants). À k = 3, ce contrôle n'est donc pas indépendant du lemme 1. Il l'est à k ≤ 2, avec seize types et des constantes. Il faut le dire. Mes contrôles sur la tranche (`canon.py`) recomptent r pour toutes les formules de lecture unique et le comparent à 2^(k−1)·∏(2bᵢ − 3)!!, avec une décomposition canonique écrite sans reprendre le code du rédacteur. Résultat : 0 désaccord sur 114, 2 154 et 56 946 fonctions (base B₂, N = 3, 4, 5), et sur 64, 832 et 15 104 fonctions (base « ET »). Ils ne couvrent que la tranche.

### Objection 10 · mineure · Coquilles

- Proposition 10, point 2 : « {0, 4/7, 6/7] ».
- Remarque après le lemme 1 : r(¬xᵢ) = n + 10 est confirmé (13, 14, 15 à n = 3, 4, 5, `divers.py`).
- La plage de m pour (1, 1/4) est confirmée : m = 1 à n = 44 et m = 36 à n = 48, puis m = 49 > n − 2 à n = 49.

## Énoncés vérifiés sans objection

- **Lemme 0** : les quatre points sont justes. Le point 4 est une convexité, plus C-488.
- **Lemme 1 et théorème 2** : rigidité, action libre, r = 2^(k−1)s pour F ≠ ¬xᵢ et k ≥ 1. Les cas limites :
  - à k = 1, le groupe est trivial ;
  - ¬xᵢ est correctement exclu ;
  - XOR : σ_U inverse la constante ;
  - sortance multiple : chaque lecteur compense, et deux lectures de g par une même porte sont exclues par le point 2.
- **Proposition 3, lemmes 4 à 6, théorème 7** : la décomposition canonique n'est pas admise. Elle est définie (composantes, atomes) et ses coupures sont décrites par les lemmes 5 et 6. J'ai refait la preuve du lemme 6, cas dégénérés P, Q, R ou W vides compris. La condition de polarité des blocs « ET » est nécessaire, et l'exemple x₁ ∧ ¬(x₂ ∧ x₃) est juste.
- **Théorème 8, points 1 et 4** : 96/475, 16/19, 16/25, (ln 3)²·48/361 ; en base « ET », 1/4 et (ln 3)²·3/16. Tout est recalculé.
- **Proposition 9** : l'argument « Classes distinctes » emploie bien un circuit hybride minimal.
- **Proposition 10** : c_θ = γ ⊕ aβ′ ⊕ bα ⊕ αβ′, recalculé.
- **Propositions 11 à 14** : le nombre de portes « ET » est conservé, car le recâblage ne change que (a, b, c). Le rejet est symétrique, car le coup inverse vise Γ ∈ 𝓜ⱼ. La bijection (v, θ) ↦ (ι(v), θ̃) est inversible par rigidité.
- **Proposition 16, points 1 et 2.**
- **Lemmes 17 et 19, théorème 18** : la constante 2^(n+1) est juste pour Δₙ, et l'union porte bien sur les (aᵢ)ᵢ seuls. Les valeurs d'erreur ont été recalculées : 4,0·10⁻³ et 2,6·10⁻⁴.
- **Corollaires 20 et 21** : justes. La conjecture H est bien séparée de ce qui est démontré, et le corollaire 21 est bien marqué « sous H ».

## La conjecture H et les barrières

**Ce que dit H.** Sous l'uniforme ν des fonctions de complexité au plus m, une fonction typique a une densité biaisée sur une sphère de Hamming de rayon 3. Un test qui lit t = binom(n, 3) valeurs et compare leur moyenne à ½ distinguerait alors ν de l'uniforme sur toutes les fonctions.

1. **Preuves naturelles (Razborov 1997).** La propriété « équilibrée sur S₃(e) » est constructive. Elle est même calculable en AC⁰ de taille polynomiale en N = 2ⁿ, comme seuil approché sur O(log³ N) bits. Elle est large, puisqu'elle est vraie pour presque toute fonction aléatoire. Elle n'est pas **utile** : elle n'exclut pas toutes les fonctions de complexité ≤ m, et ce sans aucune hypothèse. Pour m ≥ d, Eₘ contient les 2^(p+t) formes de degrés 2 et 3, et, sur S₃(e), une forme aléatoire prend des valeurs i.i.d. uniformes, puisque sa dérivée troisième en direction S est le coefficient q_S. H est un énoncé en moyenne sur une loi, pas une propriété naturelle, et la barrière ne s'applique pas.
2. **Fonctions pseudo-aléatoires (Goldreich 1986).** Une famille pseudo-aléatoire de taille poly(n) est dans Eₘ, et ses membres sont équilibrés sur S₃. Mais elle compte au plus 2^(poly(n)) fonctions, contre |Eₘ| ≥ 2^(Ω(m)) avec m exponentiel en n. Sa masse sous ν est négligeable, et H tolère une proportion 1 − c(ε) d'exceptions. **Aucune contradiction.** Pour réfuter H, il faudrait un énoncé du type « ν est pseudo-aléatoire contre les tests à O(n³) requêtes », ou contre AC⁰ de taille poly(N). Je ne connais ni hypothèse standard ni théorème qui le donne. ν n'est d'ailleurs pas connue pour être échantillonnable efficacement. La conjecture d'universalité de Santhanam 2020b (résumé lu) porte sur l'existence d'une construction universelle de lois pseudo-aléatoires à description courte, et non sur l'uniforme des fonctions de petite complexité. Le résumé de Hirahara 2017 annonce une borne de formules pour MCSP dans le pire cas et des bornes en moyenne pour MKTP contre AC⁰[p], sans préciser la loi. Je n'en tire rien contre H. **Je ne trouve donc aucune contradiction avec une hypothèse cryptographique standard.** H n'est pas réfutée par cette voie, mais elle n'est pas confortée non plus.
3. **Formules aléatoires (Savický 1990, Brodsky 2005, notices lues, textes non lus).** Ces travaux décrivent la loi de la fonction calculée par une formule aléatoire, pondérée par le nombre de formules (comme ρ, et non comme ν), à n fixé quand la taille tend vers l'infini. Ils obtiennent la loi limite uniforme sur toutes les fonctions pour certains processus, et d'autres limites pour d'autres. C'est le régime de saturation, pas β < 1. Ils sont compatibles avec la dérive vers l'équilibre observée à n = 5 quand k approche la saturation, et ne disent rien de H au régime m/n³ → ∞.
4. **Ce qui affaiblit l'heuristique de H.** L'appui « sortie ET, fils indépendants, densité 1/4 ou 3/4 » vaut pour ρ et pour des circuits aléatoires. Sous ν, une sortie XOR multiplie les biais, (1 − 2d) = (1 − 2d₁)(1 − 2d₂), et la part des sorties XOR sous ν est inconnue. L'objection 4 réduit la forme faible de H à une question plus simple, mais tout aussi ouverte : une fraction constante de Eₘ a-t-elle une densité globale éloignée de ½ ?

**Conclusion.** H est compatible avec les barrières connues. Elle reste une conjecture sur une loi, sans appui démontré. Son éventuelle démonstration ne donnerait aucune borne inférieure de circuits, et n'engage donc ni la relativisation ni l'algébrisation.

## Tableau des transports

« Oui » signifie que la preuve se transporte telle quelle.

| Énoncé | Hypothèses réellement employées | Programmes ordonnés | Base des 8 types « ET » | Base où la négation coûte (∧, ∨, ¬ comptés) | Sans constantes gratuites | Autres degrés du profil |
|---|---|---|---|---|---|---|
| Lemme 0 | Aucune (probabilités) | Oui | Oui | Oui | Oui | Oui |
| Lemme 1 | Stabilité de la base par négation d'une entrée ; sources constantes (points 1 et 3) ; F ≠ ¬xᵢ | Oui (point 5) | Oui | **Non** : h = ¬g devient possible | Oui en B₂ (types dégénérés à la place des constantes) ; en base « ET », à refaire | Sans objet |
| Théorème 2 | Stabilité par négation d'une entrée et de la sortie | Oui : action libre sur les programmes, r_ord = 2^(k−1)·s_ord | Oui | **Non** : le facteur 2^(k−1) disparaît | Oui | Sans objet |
| Prop. 3, théorème 7 | Arité 2, types non dégénérés, fonctions distinctes | Formule fausse : poids e(Γ) | Oui (0 désaccord jusqu'à N = 5) | Non | Oui (la tranche ne lit pas de constantes) | Sans objet |
| Théorème 8 | Théorème 7, comptage des programmes | Qualitatif oui ; valeurs différentes dès N = 5 (objection 5) | Oui | Non démontré | Oui | Sans objet |
| Prop. 9 | Rigidité, blocs XOR ou « ET » compatibles | Oui (minorant de classes) | Oui (blocs « ET ») | Non | Oui | Sans objet |
| Prop. 10, 12 | Linéarité de π, forme (y ⊕ a)(z ⊕ b) ⊕ c | Oui | Oui | Oui si la base contient ces types | Oui | Oui, avec les degrés du profil |
| Prop. 11 | Loi invariante par translation (translation gratuite) | Oui | Oui | **Non** : translater coûte jusqu'à n portes | Oui | Oui, boule de rayon D |
| Prop. 13, 14 | Rigidité (lemme 1), symétrie des coups | Oui, chaîne sur les programmes, image ρ^ord | Oui | Non (rigidité) | Oui | Oui |
| Théorème 15 | Aucune (modèle abstrait) | Oui | Oui | Oui | Oui | Oui |
| Lemme 17, théorème 18 | Inversion de Möbius ; invariance par translation pour la seconde forme | Oui | Oui | Première forme oui, seconde non | Oui | Oui : S_D, binom(n, D) valeurs, union sur les coefficients de degré < D hors profil |
| Corollaire 20 | C-490 (tout sous-ensemble, tout sous-espace) et théorème 18 | Oui | Oui | Première forme oui | Oui | Oui ; forme sans union (objection 3) partout |

Ce qui est prouvé, testé sur un cas ou ouvert :
- **Prouvé :** tout ce qui est marqué « démontré », sous les réserves de portée des objections 1 et 2.
- **Testé sur un cas :** la forme sans union du corollaire 20 (n = 4), la formule de r (N ≤ 5, deux bases) et la dépendance de Λ_RO envers la convention (N ≤ 5).
- **Ouvert :**
  - Λₙ, Var ln r et dim D au niveau m ;
  - l'issue (c) sous le tirage de référence ;
  - le transfert (d+) ;
  - H et sa forme faible ;
  - Λ_RO(N) → 1.

## Verdict

**Aucune objection bloquante.** Les preuves sont justes et les constantes exactes, à la coquille près (objection 10) et sous réserve de l'incohérence du § 8 (objection 7). Le cycle peut viser le niveau 3 comme **résultat partiel**, avec trois corrections de portée :
1. l'issue (c) est ouverte sous le tirage de référence (objection 1) ;
2. le recâblage est « réduit », et non « fermé » (objection 2) ;
3. le corollaire 20 se renforce, sans le facteur 2^(n+1), et le test de H se déplace vers n de 7 à 10 (objection 3).

La conjecture H est correctement séparée de ce qui est démontré. Elle ne contredit ni Razborov 1997 ni l'existence de fonctions pseudo-aléatoires de petite taille.

## Références

- Razborov 1997 : preuves naturelles (texte non lu, notion de propriété utile).
- Goldreich 1986 : fonctions pseudo-aléatoires (non relu).
- Santhanam 2020b : conjecture d'universalité (résumé ECCC lu le 6 décembre 2026).
- Hirahara 2017 : complexité en moyenne de MCSP (résumé LIPIcs lu le 6 décembre 2026).
- Savický 1990, Brodsky 2005 : lois des fonctions calculées par des formules aléatoires (notices du carnet, textes non lus).
- Hoeffding 1963 : inégalité de concentration.
- Pièces du carnet : C-488, C-490 (théorème 4 de CYC-0085-v2), lemme 6 de CYC-0084-v2.
