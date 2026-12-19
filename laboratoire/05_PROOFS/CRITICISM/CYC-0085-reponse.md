<!-- CYC-0085, réponse du rédacteur à la critique du contradicteur, 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), même contexte que la démonstration v1, distinct du contradicteur et de l'audit. Pièces lues : critique (en entier), démonstration v1, fiche 50 (en entier), exploration A (§ D1, définition des permutations simples), entrée C-090 du registre, énoncé de CYC-0011 (définition de Bₙ et Rₙ). Non lus : notes-direction.md, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement, aucun dépôt. -->

# CYC-0085 · Réponse du rédacteur à la critique

## Questions et réponses

**Le rédacteur accepte-t-il les objections ?** Oui, les dix. Neuf sont acceptées telles quelles. La dixième l'est en partie : je corrige ses trois premiers points, mais le doublon signalé dans le journal de l'expérience n'existe pas dans le fichier. Aucune preuve n'était fausse ; tout ce qui change concerne la portée ou la forme.

**Que change la version 2 sur le fond ?**
- La proposition 7′ remplace la conséquence vide de la proposition 7. Elle établit que le cardinal et les symétries ensemble ne décident ni (a) ni (c).
- La remarque 7″ ajoute l'inclusion de type C-129 sur une petite proportion.
- Le corollaire 5 devient une condition stricte, sans ε : Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4. Le seuil 1/8 est optimal pour cet argument.
- Le diagnostic « précision 1/poly(n) » est maintenant marqué [Inférence], et la portée exacte des propositions est écrite à sa place.

**R2 change-t-il ?** Non. Le reste au critère est inchangé.

## Objections majeures

### Objection 1 (proposition 7 vide à la taille de Eₘ) · acceptée

L'argument est juste. La borne 1 − r·|𝒢|/Q devient vide dès que la famille compte plus de Q·|𝒢| = 2^(O(n³)) fonctions. Or log₂|Eₘ| ≥ (m+3)/2 ≫ n³ au régime. La « Conséquence » de la version 1 n'était vraie qu'au sens trivial.

J'ai revérifié la preuve de la proposition 7′, puis je l'ai complétée sur trois points :
- **Invariance de R par 𝒢.** Une translation ou une permutation des entrées agit linéairement et ne fait pas croître le degré. La négation agit par F ↦ F ⊕ 1, avec 1 ∈ R. Dans les deux cas, g(F + R) = g(F) + R.
- **Granularité du cardinal.** Une orbite de classes compte au plus g₁ = |𝒢|·2^(n+1+p+t) éléments. On atteint donc M ≤ |T₁| < M + g₁, et de même M ≤ |T₂| < M + |𝒢|.
- **Hypothèses sur M.** Il faut M + g₁ ≤ 2^N pour T₁ et M ≤ |J| − |𝒢| pour T₂, et je les vérifie au régime :
  - g₁/|Eₘ| → 0, car log₂ g₁ = O(n³) alors que log₂|Eₘ| ≥ (m+3)/2 ;
  - |Eₘ| ≤ 2^(Lₙ), avec Lₙ = o(N) (C-488, lemme 7), alors que |J| ≥ 2^(N/2).

Le cardinal n'est ajusté qu'à un facteur 1 + o(1) près. C'est sans effet, car |Eₘ| n'est connu qu'à 2^(O(m)) près (C-488, lemmes 7 et 8).

J'ajoute la **remarque 7″**, qui prolonge la proposition 7′ à l'inclusion de C-129. On pose S = T₁ ∪ T₂, avec T₂ ⊆ J ∖ T₁. Cette famille est 𝒢-invariante et contient une partie A = T₁ de proportion θ telle que A ⊕ H ⊆ S. Son profil est à distance au moins (1 − θ)(1 − εₙ) de l'uniforme. Avec θ = θ_d → 0 (cas β < 2/3), l'information de C-129, jointe au cardinal et aux symétries, ne décide donc pas (a).

**Contrôles** (nouvelle section 8 bis de l'expérience, toutes les fonctions à n = 3 et 4) :
- R et J sont stables par 𝒢 et par la négation ;
- sur chaque classe modulo RM(3, n), chaque profil est atteint exactement 2^(n+1) fois ;
- aucun élément de J n'a son profil hors de ∪Zᵢ ;
- TV(π₊Unif(J), U_π) vaut 3/4 à n = 3 et 969/1024 à n = 4, au-dessus de 1 − εₙ.

**Dans la v2.** La proposition 7 est conservée avec sa portée corrigée ; on y ajoute la proposition 7′ et la remarque 7″. La phrase de la proposition 6 sur S₁ renvoie à T₁ pour l'uniforme exacte.

### Objection 2 (diagnostic des Q&R et du § 8) · acceptée

Les deux arguments sont justes. D'abord, C-488 (Eⱼ₋ₙ ⊕ {mintermes} ⊆ Eⱼ) et C-129 (Eₘ₋d ⊕ H ⊆ Eₘ) emploient des inclusions propres aux circuits, et ni S₂ ni T₂ ne les vérifient. Ensuite, « précision relative 1/poly(n) » est l'ordre de conditions suffisantes, pas une condition démontrée nécessaire.

**Dans la v2.**
- La deuxième question des Q&R devient « Quels arguments ce cycle exclut-il, et lesquels laisse-t-il ouverts ? ». La réponse donne la portée exacte :
  - (i) le cardinal, avec des inégalités valables pour toute partie de ce cardinal ;
  - (ii) le cardinal et l'invariance par 𝒢 (proposition 7′) ;
  - (iii) une injection depuis un seul niveau, ou une inclusion de type C-129 sur une proportion θ → 0 (proposition 8 et remarque 7″).
- La réponse nomme aussi ce qui reste non traité : les inclusions de circuits employées à plusieurs niveaux à la fois, avec l'isopérimétrie. La phrase « précision 1/poly(n) » est marquée [Inférence].
- Le § 8 est réécrit de la même façon. La question qui réoriente la suite devient : « quelle information propre aux circuits, au-delà de ces inclusions isolées, contrôle η₂₃(Eₘ) ou ν(∃ i inessentielle) ? ».

## Objections mineures

### Objection 3 (fiche 50) · acceptée

J'ai relu la fiche 50 en entier. Elle contient bien deux antécédents :
- **l'identité de fréquences en λ**, pour les classes modulo l'espace L des corrections de la projection mixte ;
- **une impossibilité de méthode construite dans la boule** : la sous-famille du contradicteur de CYC-0015, qui respecte deux symétries, garde des fibres 2^Θ(m log m) et dont la somme des distances tend vers 2.

**Dans la v2.**
- La section « Ce que le carnet savait déjà » cite ces deux résultats.
- La phrase « le carnet ne contenait pas les trois impossibilités » est corrigée.
- Le théorème 4 gagne un point 7, 1 − η₂₃(Eₘ) ≤ 1 − λ_H, démontré : chaque classe complète contribue exactement Q/|Eₘ| à η₂₃(Eₘ).
- Le texte dit que le théorème 4 et les propositions 6, 7′ et 8 prolongent la fiche 50.

La relation « prolonge » sera inscrite dans `memoire/relations.json` quand la fiche du cycle sera créée. Il n'existe pas encore de fiche du cycle 85 à relier, et je ne crée pas de fiche à ce stade.

**Contrôle.** λ_H = 0 à n = 4 pour j ≤ 6 ; à n = 3, j = 3, λ_H = 12/29. L'inégalité du point 7 est vérifiée partout.

### Objection 4 (corollaire 5) · acceptée

J'ai revérifié chaque étape.

**Les avantages sont bornés par les distances de marginales.**
- Sous η, u est exactement uniforme (C-093), et Q ne lit que u. Donc W_Q = |ν(Q accepte) − q_n| ≤ Δₙ⁽²⁾.
- Sous η, les coefficients cubiques gardent la loi π₃₊ν ; sous l'uniforme U du quotient, ils sont uniformes. Rₙ compare η à U (énoncé de CYC-0011), donc W_K ≤ Δₙ⁽³⁾.
- Il en découle la condition stricte Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4, donc Δₙ > 1/8, sans ε.

**Forme par degré.** Le théorème 4, point 6, s'applique avec H₃ comme avec H₂, et donne (1 − η(Eₘ)) + (1 − η₃(Eₘ)) > 1/4.

**Lien avec C-090.** Il s'écrit r_Q + r_K < 7/4 − (q_n + k_n), du côté où les deux règles rejettent plus que l'uniforme.

**Optimalité du seuil.** Je la démontre sous une forme un peu plus nette que l'exemple de la critique. La loi σ_δ = (7/8 − δ)U_π + (1/8 + δ)U_π(· | Q et K acceptent) vérifie :
- TV(σ_δ, U_π) ≤ 1/8 + δ ;
- W_Q + W_K = (1/8 + δ)(2 − q_n − k_n), qui dépasse 1/4 pour tout δ > 0 et n assez grand.

L'événement conditionnant contient le profil nul (proposition 12), donc la loi conditionnelle existe.

**Aux longueurs calculées.** Δ⁽²⁾ + Δ⁽³⁾ vaut 0,1514 à n = 4, j = 5, et 0,0138 à j = 6.

### Objection 5 (théorème 4, lien avec C-129 et portée) · acceptée

**Dans la v2.**
- Le point 4 dit maintenant qu'il redonne la conséquence de C-129 en variation totale, Δₙ ≤ 1 − θ_d. La domination κₙ ≥ θ_d est retrouvée par la proposition 9.
- Un paragraphe « Portée du théorème » précise que les points 1, 2, 3, 5, 6 et 7 valent pour l'uniforme sur toute partie finie S, et pour tout sous-espace H. Seul le passage à Bₙ emploie Φ et les pivots, et seul le point 4 emploie les circuits.
- Le § 9 (C-129) est corrigé de la même façon.

### Objection 6 (proposition 14, hypothèse trop forte) · acceptée

J'ai revérifié la preuve sous l'hypothèse affaiblie : on exclut seulement l'invariance par e_a ⊕ e_b quand x_a et x_b sont toutes deux essentielles pour G.

Supposons F invariante par e₁ ⊕ e_j et par e₁ ⊕ e_{j′}. Alors G est invariante par e_j ⊕ e_{j′}, puisque τ_j fixe e_j et e_{j′}. Deux cas :
- si x_{j′} est essentielle, ce cas est exclu par l'hypothèse ;
- si x_{j′} est inessentielle, G est invariante par e_{j′}, donc par e_j, et x_j serait inessentielle, ce qui contredit son choix.

**Dans la v2.** La proposition 14 porte sur E″, et σ′ devient σ″. M2 est mis à jour.

**Contrôle.** L'injection affaiblie est ajoutée à la section 3 de l'expérience, avec injectivité, appartenance et dépendance en x₁ à n = 3, 4 et 5. Les sommes du contradicteur concordent (3, 558 et 630 à n = 4). À n = 5, la somme passe de 0 à 104 pour j = 2, et de 48 768 à 48 872 pour j = 5.

### Objection 7 (Bₙ et le quotient) · acceptée

**Dans la v2.** Le point 6 du théorème 4 énonce d'abord Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eₘ). Il ajoute Δₙ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η), parce que u ne dépend que de la classe modulo les fonctions affines, donc de Φ(F).

**Contrôle** (nouvelle section 2 bis). La distance sur le quotient est calculée exactement pour n = 2 à 5 et tout j. Les quatre valeurs du contradicteur concordent : 0,6583, 0,4591 et 0,2102 à n = 4 pour j = 3 à 5, et 0,1316 à n = 3, j = 2. La chaîne Δ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eⱼ) est vérifiée partout.

### Objection 8 (Q&R 3, proposition 17) · acceptée

**Q&R 3.** La réponse est restreinte aux lois de la proposition 16. Elle dit explicitement que rien n'est établi pour un tirage par rejet, une chaîne de Markov ou une loi repondérée.

**Proposition 17.** μ_T est défini : c'est la première coordonnée d'une composée de T permutations simples uniformes indépendantes, xᵢ ← xᵢ ⊕ h(x_{j₁}, x_{j₂}). Je reprends cette définition de l'exploration A (§ D1), qui l'a lue dans la source ; je n'ai pas relu Brodsky 2008 moi-même.

Le support dans E₂T est démontré. On simule sur n fils ; chaque pas coûte au plus deux portes, h puis le XOR ; la sortie est le fil de la coordonnée 1.

### Objection 9 (« exactement uniforme ») · acceptée

« Presque uniforme » pour S₁ (distance ≤ Q/(4M)) ; « exactement uniforme » est réservé à la famille T₁ de la proposition 7′.

### Objection 10 (détails) · acceptée en partie

- **(S_Q).** Acceptée. L'exposant devient s_{D₁F}^{[n]∖1}. Les probabilités sous l'uniforme sont écrites Pr[Bin(n−1, ½) ≤ 2], « de l'ordre de » (n²/2)·2^(−(n−1)), et Pr[Bin(n−2, ½) ≤ 1], de l'ordre de n·2^(−(n−2)).
- **Proposition 8, point 2.** Acceptée. Il est signalé comme une reformulation ; c'est le point 3 qui porte l'information.
- **Proposition 10, 3s < n.** Acceptée. La condition signifie ⌊3s/n⌋ = 0 : le plafond de la proposition 8 vaut alors 1 et ne mord pas.
- **Journal de l'expérience.** **Refusée**, car le doublon n'est pas reproduit. Le fichier `sorties/experience_sortie.txt` déposé imprimait chaque ligne n = 3 à 8 de la section 6 une seule fois, et la version relancée aussi (lignes 169 à 174, une occurrence chacune). La confusion vient probablement de l'arrondi « 1.000000 » aux lignes n = 7 et 8, qui les faisait paraître identiques. J'imprime désormais l'écart à 1 (1 − 1,791·10⁻¹¹ à n = 7, 1 − 1,067·10⁻¹⁸ à n = 8). Aucune valeur n'était fausse.

## Expérience

`experience.py` est mis à jour, sans changer aucune valeur de la version 1 :
- distance sur le quotient affine ;
- η₃ et Δ⁽³⁾ ;
- λ_H ;
- injection à hypothèse affaiblie ;
- contrôles de la proposition 7′ ;
- 9 valeurs du contradicteur ajoutées à la comparaison.

L'expérience a été relancée : 98 s, 0 échec de contrôle, 154 valeurs comparées, 0 désaccord. Le compte rendu `RESULTS/CYC-0085-experience.md` est mis à jour.

## Bibliographie

`verifier_bibliographie.py` sur la v2 et sur cette réponse : 0 manquante. La seule citation sans ligne était « Hirahara 2018 », déjà présente dans la v1 : c'est le nom d'une fiche de veille rendu par une requête. J'ai ajouté la ligne BIB-07325, reprise de la fiche `fiches/veille-hirahara-2018/README.md` (ECCC TR18-138). Brodsky 2008 a déjà sa ligne, BIB-07324, ajoutée par le contradicteur.

## Ce qui reste ouvert

C'est la liste de la critique, inchangée : le signe asymptotique de Δₙ, η₂₃(Eₘ), ν(∃ i inessentielle), r_Q et r_K ; M1, M2, (S_Q), (S_K) et H_rep. S'y ajoute, après l'objection 2, la portée des impossibilités contre les arguments qui combinent cardinal, symétries et inclusions de circuits emboîtées sur plusieurs niveaux.
