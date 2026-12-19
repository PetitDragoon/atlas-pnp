---
aliases:
  - "Le degré du Nullstellensatz du principe du rang vaut 2(n + 1) au-delà de la caractéristique, et chute par la retenue de Lucas quand p ≤ n"
origine: "laboratoire"
releve: "2026-12-16"
source: "fiches/2026-12-16-le-degre-du-principe-du-rang-chute-hors-de-la-caracteristique-par-la-retenue-de-lucas.md"
---

# Le degré du Nullstellensatz du principe du rang vaut 2(n + 1) au-delà de la caractéristique, et chute par la retenue de Lucas quand p ≤ n

Statut — CYC-0098 clos au niveau 3 le 16 décembre 2026 (protocole 3, sans générateurs). Question Q-b2 de la [[2 - Constatations du laboratoire/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2|fiche de cadrage T2 (b)]], route « Montrer qu'une réfutation est longue ». Résultat local sur un système de preuve algébrique et une famille d'équations. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-audit.md) · [démonstration validée, v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) · affirmations C-570 à C-579.  
Relevé — 2026-12-16  
Mots-clés — Mission Floki, cycle 98, Nullstellensatz, degré de réfutation, principe du rang, XY = I, inversibilité, caractéristique positive, théorème de Lucas, retenue, binomiaux modulo p, Cayley–Hamilton, indice de nilpotence, blocs de Jordan, produit tensoriel modulaire, principe des tiroirs, calcul polynomial, Galesi 2023, Kunisky et Yu 2026, Glasby 2016, preuves produites par des modèles, Lean  
Concepts — borne, transfert, verification  
Repasse — 2026-12-16, direction de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Pour prouver qu'une matrice (n + 1) × n suivie d'une matrice n × (n + 1) ne peut pas donner l'identité, de quel degré a-t-on besoin ?** Sur les rationnels, et sur 𝔽_p dès que p > n, d'un degré exactement 2(n + 1). C'est la frontière haute, et la condition exacte est que n! soit inversible.

**Et quand p ≤ n ?** Le degré chute, sauf peut-être quand n + 1 s'écrit m·p^T. Il vaut au plus deux fois la « tête » de n + 1 en base p, c'est-à-dire son premier chiffre suivi de zéros. La preuve vient du théorème de Lucas : une retenue dans l'addition en base p fait apparaître un binomial nul modulo p.

**Le degré grandit-il quand même avec n à p fixé ?** Oui, mais lentement. Il est au moins de l'ordre de n/2 (Galesi 2023), au plus de l'ordre de 2·(tête de n + 1), et la loi conjecturée le place vers n. Sur 𝔽₃, il vaut 12 à n = 7 et 18 pour n de 12 à 16.

## En mots simples

On cherche à démontrer qu'un produit XY, avec X de taille (n + 1) × n et Y de taille n × (n + 1), ne peut pas valoir l'identité (n + 1) × (n + 1) : le rang ne le permet pas. On écrit les équations « XY = I », puis on les combine avec des multiplicateurs jusqu'à obtenir 1 = 0. Le degré de la combinaison mesure la difficulté de la preuve.

Sur les rationnels, le degré vaut 2(n + 1), et il ne peut pas descendre plus bas, car une preuve plus courte serait démentie par un « témoin » dont les valeurs ont n! au dénominateur. Dans 𝔽_p avec p ≤ n, n! vaut 0 et ce témoin disparaît. Il reste à savoir si une preuve plus courte apparaît vraiment. Le cycle répond oui, sauf peut-être quand n + 1 = m·p^T. La preuve courte se construit par les chiffres de n + 1 en base p : la retenue de l'addition fait s'annuler les bons coefficients binomiaux.

Pour l'océan de Floki, c'est une passe qui ne s'ouvre qu'à marée basse, quand les chiffres de n + 1 en base p « retiennent ». Quand n + 1 est un chiffre suivi de zéros, il n'y a pas de retenue : la passe n'est pas démontrée ouverte. Pourtant, on l'a vue ouverte trois fois, en (2, 3), (3, 5) et (2, 7).

## Ce qui a débloqué

- **Familles** — algébrisation, construction
- **Sphère de départ** — logique et preuve (complexité des preuves : degré du Nullstellensatz du principe du rang)
- **Transformation** — Lire le degré d'une réfutation de XY = I comme une question d'arithmétique des binomiaux modulo p. On polarise e_K(XY), puis un lemme des « discriminants mixtes » réduit le certificat aux coefficients C(N − s, c), que le théorème de Lucas annule exactement quand l'addition en base p retient. Dans l'autre sens, une homogénéisation ramène le degré à l'indice de nilpotence e de s dans F[X, Y, s]/(XY − sI), et le minorant par blocs devient la plus grande part de Jordan d'un produit tensoriel de blocs nilpotents en caractéristique p.
- **Sphère d'accueil** — arithmétique (théorème de Lucas, retenues de Kummer) et algèbre linéaire modulaire (blocs de Jordan, Cayley–Hamilton)
- **Outil** — Certificat déterminantiel et témoin multilinéaire de dénominateur n! (frontière) ; théorème de la retenue de Lucas (majorant) ; réduction D = 2e et morphisme s ↦ s₁ + s₂ (minorant) — ancrage : « une retenue dans l'addition en base p fait apparaître un binomial nul modulo p »
- **Hypothèse qui rend l'outil applicable** — Variables libres sans axiome booléen ; deux facteurs ; degré compté multiplicateurs compris ; une matrice cible de rang ≥ n + 1 — ancrage : « dès que p > n »
- **Forme d'obstacle levé** — Le témoin connu (Kunisky et Yu, Xie) divise par n!. On ne savait pas si son absence en caractéristique p ≤ n reflète une vraie chute ou seulement la faiblesse de cette forme de témoin. Le théorème de la retenue prouve la chute, sauf aux n + 1 = m·p^T — ancrage : « Le degré chute, sauf peut-être quand n + 1 s'écrit m·p^T »
- **Ce que l'outil ne donne pas** — Aucune borne de taille ; rien aux trous n + 1 = m·p^T, à part trois calculs ; rien pour les codages booléens (avec x² = x, le degré change) ; la loi exacte à p fixé reste conjecturale
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (degré exact dans un système de preuve fixé, sur une famille d'équations fixée)

## Résultat

Le texte validé est la [v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) (SHA-256 9e7c9d61…e1e3), avec la [réponse du rédacteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md) et les deux errata de l'audit. On note D_p(n) le degré sur 𝔽_p, avec N = n + 1.

- **(i) La frontière haute (C-570, reproduite).** D = 2(n + 1) sur ℚ et sur 𝔽_p pour p > n. On a aussi D_p(n) ≥ 2p pour n ≥ p − 1, et D_p croît en n. Le dossier de littérature la donne comme une déduction complète de Kunisky 2026 (proposition 4.1) et de Xie 2026 (lemme A.1).
- **(ii) La chute par la retenue de Lucas (C-571).** Si N = m·p^T + c avec 1 ≤ m ≤ p − 1, T ≥ 1 et 1 ≤ c < p^T, alors D_p(n) ≤ 2·m·p^T < 2(n + 1). Par exemple, D_p(n) = 2p pour p − 1 ≤ n ≤ 2p − 2.
  - Quand p | n, Cayley–Hamilton sur YX donne une seconde preuve, D ≤ 2n, jamais meilleure (C-572).
  - Ainsi D = 2(n + 1) si et seulement si car F = 0 ou car F > n, sauf peut-être aux n + 1 = m·p^T. C'est la conjecture C-559 du cycle 96 pour d = 2, à ces trous près.
- **(iii) Les bornes à p fixé (C-573, C-574).**
  - D = 2e, où e est l'indice de nilpotence de s dans F[X, Y, s]/(XY − sI).
  - Le minorant par blocs vaut e(n₁ + n₂) ≥ la plus grande part de Jordan de J_{e(n₁)} ⊗ J_{e(n₂)} en caractéristique p, à nombre de lignes fixé.
  - L'encadrement : max(2p, 2⌈(n + 2)/4⌉, 2b_p(n)) ≤ D_p(n) ≤ 2·(tête de n + 1).
  - Valeurs nouvelles, assistées par ordinateur (36 formes calculées, N ≤ 41) : D₃(7) = 12, D₃(n) = 18 pour 12 ≤ n ≤ 16, D₃(n) ≥ 18 pour tout n ≥ 12.
- **Table exacte (C-575).**

| n | 𝔽₂ | 𝔽₃ | 𝔽₅ | 𝔽₇ | ℚ |
|---|---|---|---|---|---|
| 2 | 4 | 6 | 6 | 6 | 6 |
| 3 | 6 | 6 | 8 | 8 | 8 |
| 4 | 8 | 6 | 10 | 10 | 10 |
| 5 | 8 | 8 | 10 | 12 | 12 |
| 6 | 8 | 10 | 10 | 14 | 14 |

  Hors de la table, D₂(7) = 10 : le certificat a 5 588 143 termes, trouvé par réduction sous un groupe d'ordre 441 puis vérifié sans lui. C'était la prédiction décisive de la loi F, et elle est confirmée. On en déduit D₂(n) ≥ 10 pour tout n ≥ 7.
- **Conjectures.**
  - C1 (C-576) : la chute vaut aussi aux trous n + 1 = m·p^T. Elle est vérifiée en (2, 3), (3, 5) et (2, 7) ; le plus petit cas ouvert est (3, 8).
  - Loi F (C-577) : e_p(n) = 1 + max{Σ c_j p^j : 0 ≤ c_j ≤ p − 1, Σ c_j(2p^j − 1) ≤ n}.
  - C2 (C-579) : D_p(n) ≤ D_p(n − 1) + 2 pour n ≥ 2. Elle entraîne C1. Une première version (C-578), énoncée dès n = 1, est réfutée au bord : D(0) = 0 et D(1) = 4.
  - C3 : le degré ne dépend pas du nombre de lignes N > n.
  - L'égalité avec le degré du principe des tiroirs.

## Portée

- **Pour la route « Montrer qu'une réfutation est longue ».**
  - La question Q-b2 du cadrage T2 (b) reçoit une réponse presque complète. Le seuil exact est p > n, et la chute est démontrée sauf aux trous n + 1 = m·p^T.
  - La ligne du tableau ne bouge pas : un degré linéaire en n donne au mieux une taille exponentielle en n pour le calcul polynomial, déjà connue (Galesi 2023). Il ne dit rien des systèmes plus forts.
  - Le résultat explique pourquoi la frontière du cycle 96 « 3d sauf en caractéristique 2 » se généralise en « r! inversible » : c'est le dénominateur du témoin. Il dit aussi ce qui se passe quand r! ne l'est pas : une chute gouvernée par les chiffres en base p.
- **Transport (tests du contradicteur).**
  - Le résultat se transporte à toute matrice cible de rang ≥ n + 1, à N > n + 1 lignes, et à 𝔽_q non premier (la caractéristique seule compte).
  - Il ne se transporte pas aux variables booléennes : avec x² = x, le degré vaut 4 pour n = 2 sur 𝔽₂ à 𝔽₇.
  - Les minorants calculés aux trous ne se transportent pas.
- **Ce que le résultat apprend sur la méthode.** Comme au cycle 96, la difficulté du degré est arithmétique : c'est l'inversibilité d'un entier, n! ici, 2 au cycle 96. Une fois cet entier nul, la preuve courte se construit par les chiffres en base p. Deux usages opposés du théorème de Lucas se complètent. La retenue de A donne les majorants, et l'absence de retenue de C donne les minorants.
- **Portée générale.** Résultat local. Il ne déplace aucune obligation de P contre NP.
- **Nouveauté.**
  - La frontière haute n'est pas revendiquée.
  - Le théorème de la retenue, l'identité de Cayley–Hamilton appliquée à XY = sI, la réduction homogène appliquée à ce système, le morphisme s ↦ s₁ + s₂ et la loi F n'ont été trouvés ni dans le carnet ni dans la littérature consultée par les deux dossiers.
  - Voisins : Glasby 2016 pour la formule des blocs ; Sombra 1996 pour le principe homogène.
  - **Le mécanisme de la retenue est déjà connu, dans un autre système** (lecture de Beame 1998 le 16 décembre, après la clôture). Voir la section suivante. Ce qui reste candidat, c'est son application au principe du rang à variables libres, avec la borne exacte par la tête de n + 1.
  - Une même famille de modèles a produit toutes les pièces. La nouveauté reste à confirmer par une relecture extérieure avant toute annonce.

## Lecture de Beame et Riis 1998, le 16 décembre 2026

Copie de l'auteur, lue aux § 7 et 8 ([notice](../memoire/bibliographie-a-integrer/2026-12-16-route-preuves-lecture-beame-riis.csv)).
- **Le même mécanisme de majorant.** Le lemme 8.7 donne une réfutation du Nullstellensatz sur 𝔽_p de degré p^ℓ − 1 pour le principe des tiroirs bijectif à N + p^ℓ pigeons et N trous, dès que p^ℓ ≤ N.
  - La preuve compte deux fois les appariements portés par les parties de taille p^ℓ, une fois du côté des pigeons et une fois du côté des trous.
  - Il reste C(N + p^ℓ, p^ℓ) − C(N, p^ℓ), qui vaut 1 modulo p par une congruence de type Lucas : C(m, p^ℓ) ≡ ⌊m/p^ℓ⌋ (proposition 8.6).
  - La construction est attribuée à la thèse de Riis 1993.
  - C'est l'antécédent du théorème de la retenue (C-571) : sommer sur des parties, puis choisir leur taille par les chiffres en base p pour qu'un binomial survive modulo p.
- **Le même mécanisme de minorant.** Le théorème 8.1 minore le degré par 2^ℓ − 1. Il construit des designs relevés de d à 2d + 1 par un découpage en p + 1 blocs (lemme 8.4). C'est un parent de la borne par blocs de C (C-573), qui combine elle aussi deux solutions en une plus grande.
- **Les différences.**
  - Le système : Beame et Riis travaillent en variables booléennes (x² = x), sur des appariements. Le cycle travaille en variables libres, sur XY = I.
  - Le paramètre : chez eux, l'excès de pigeons est une puissance de p. Ici, c'est la tête de n + 1 qui gouverne le degré, et le trou se trouve exactement quand n + 1 est une tête pure.
  - Le passage d'un système à l'autre n'est pas immédiat, puisque le cycle montre que le degré change avec les axiomes booléens.
- **Conséquence pour la nouveauté.** On ne revendique pas le mécanisme. Pour C-571, l'idée de sommer sur des parties de taille réglée par Lucas est de Riis et de Beame. Restent candidats : son transport au principe du rang matriciel, le lemme des discriminants mixtes qui le rend possible, et la valeur exacte 2·tête(n + 1).


## Ce que le carnet savait déjà

- **Avant le cycle.**
  - La [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|fiche du cycle 96]] : la graduation, les valeurs n = 3 et 4, le lemme de transport et la conjecture C-559, dont ce cycle est le cas d = 2 (`memoire-utile` : transfert démontré, a évité une exploration déjà menée).
  - Le [[2 - Constatations du laboratoire/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2|cadrage T2 (b)]], avec ses lectures de l'étape 0 : la question Q-b2 et le minorant n/2 + 1 de Galesi 2023 (`memoire-utile` : transfert démontré, a changé une décision de recherche).
  - La [[2 - Constatations du laboratoire/2026-12-11-resolution-degre-sos-des-principes-du-rang|fiche de Kunisky et Yu]] : le certificat déterminantiel et la forme L_q.
  - La [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|fiche sur le principe du rang faible, PCR et Sherali–Adams]].
- **Bibliothécaire du cycle** ([livrable](../../../laboratoire/02_LITERATURE/CYC-0098-litterature.md)). Il déduit la frontière p > n de Kunisky et Yu. Il n'a trouvé aucun antécédent pour p ≤ n. Il signale le même seuil en théorie des invariants des matrices (Zubkov 1996, Domokos 2003, Rydh 2007, payants ou en PDF). Ses requêtes par les mots et par le sens figurent dans le livrable.
- **Seconde recherche avec les mots de C** ([dépôt](../../../laboratoire/02_LITERATURE/CYC-0098-recherche-c.md)). Verdict : « non retrouvée après la seconde recherche ». La formule des blocs est exactement la plus grande part de Jordan de Glasby 2016, lemme 9 (c), mais le morphisme qui la transporte au degré n'y est pas.

## Le cycle en image, et les réflexes des agents

On savait que la passe était grande ouverte sur les rationnels, de largeur 2(n + 1). La question était de savoir si elle se resserre quand on navigue en caractéristique p ≤ n. Trois bateaux sont partis séparément. Ils ont rapporté que la passe se resserre, et que la carte des hauts-fonds s'écrit avec les chiffres de n + 1 en base p.

- **Le bibliothécaire** a tiré la frontière p > n de Kunisky et Yu avant tout le monde. Il a aussi trouvé le même seuil chez les spécialistes des invariants de matrices.
- **L'explorateur A**, parti de la littérature, a trouvé la retenue de Lucas, qui est le majorant général. Sa piste figurait dans le dossier de littérature : ce n'est pas une découverte indépendante.
- **L'explorateur B**, parti de la carte, a tranché la case la plus dure, D₃(6) = 10, par un certificat de cinq millions de termes réduit par symétrie. Il a trouvé Cayley–Hamilton sur YX.
- **L'explorateur C**, parti de l'énoncé seul, a vu que le degré est un indice de nilpotence. Il a construit le minorant par blocs et proposé la loi F. C'est l'idée absente du carnet.
- **L'expérimentateur** a tout revérifié avec son propre vérificateur et confirmé la prédiction D₂(7) = 10. Il a aussi relevé une hypothèse cachée du minorant par blocs : le même nombre de lignes.
- **Le contradicteur** n'a trouvé aucune faille bloquante. Il a délimité ce qui se transporte et ce qui ne se transporte pas, et il a montré que les valeurs nouvelles reposent sur 36 formes calculées, pas sur une conjecture.
- **L'auditeur** a validé la v2 au niveau 3, avec deux errata de rédaction.

## Provenance et coûts

- **Rôles.** Protocole 3, sans générateurs. Dix intervenants distincts, tous des agents Claude Opus : bibliothécaire, explorateurs A, B et C (C scellé jusqu'à la confrontation), seconde recherche, rédacteur (démonstration, puis réponse et v2), expérimentateur, contradicteur, formaliseur et auditeur. La direction a écrit la confrontation.
- **Écart de procédure.** Le bibliothécaire a ouvert les notes de la direction. Son dossier, lu par A, reprend trois pistes de ces notes, dont « Lucas, valuation de n!, ou n + 1 modulo p ». La preuve de la retenue n'est pas en cause, mais son originalité ne compte pas comme indépendante.
- **Relectures.** Toutes d'origine interne. Une relecture humaine ou par une autre famille de modèles est conseillée avant toute communication extérieure, d'abord sur le théorème de la retenue.
- **Coûts mesurés (tokens d'agents).**
  - Bibliothécaire : 281 k ; seconde recherche : 217 k.
  - Explorateurs : A 135 k, B 122 k, C 132 k.
  - Rédacteur : 124 k, puis 190 k pour la reprise (réponse et v2).
  - Expérimentateur : 121 k ; contradicteur : 244 k ; formaliseur : 347 k ; auditeur : 313 k, plus la reprise des relectures.
  - Total : environ 2,2 millions de tokens, pour 10 agents et 12 appels (deux reprises comprises), plafond déclaré de 12.
- **Calcul.** De l'ordre de 6 heures sur un cœur au total :
  - A : environ 1 h 20 ;
  - B : 2 h 10 ;
  - expérimentateur : environ 1 h 20 de durée d'agent, dont le certificat de D₂(7) ;
  - formaliseur : environ 1 h 10 de durée d'agent ;
  - le reste en minutes.

  La session de direction n'est pas mesurée.
- **Pièces non figées.** La v2 et la réponse du rédacteur sont rattachées au cycle par leurs empreintes, citées dans les affirmations et l'audit.

## Pièces

- Énoncé : [spec](../../../laboratoire/01_PROBLEM/cycle-0098/spec.md) ; carte : [carte](../../../laboratoire/01_PROBLEM/cycle-0098/carte.md) ; notes de direction : [notes](../../../laboratoire/01_PROBLEM/cycle-0098/notes-direction.md)
- Explorations : [A](../../../laboratoire/03_EXPLORATION/CYC-0098-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0098-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0098-C.md) ; [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0098-confrontation.md)
- Démonstration : [v1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0098.md), [v2 validée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md) ; [critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-critique.md), [réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-reponse.md), [audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0098-audit.md)
- Expérience : [rapport](../../../laboratoire/07_EXPERIMENTS/CYC-0098/experience.md) ; Lean : [formalisation](../../../laboratoire/06_LEAN/CYC-0098/formalisation.md)

## Sources

- Kunisky 2026 : Dmitriy Kunisky et Xifan Yu, « The sum-of-squares complexity of linear-algebraic principles », arXiv:2611.05250v1 (certificat déterminantiel et proposition 4.1).
- Xie 2026 : Ying Xie, arXiv:2611.02186v1, lemme A.1.
- Galesi 2023 : Nicola Galesi, Joshua A. Grochow, Toniann Pitassi et Adrian She, théorème 3.5 (minorant du calcul polynomial), lu sur la copie locale de l'étape 0.
- Razborov 1998 : minorant des tiroirs qu'utilise Galesi 2023 ; non lu.
- Lucas 1878 et Kummer 1852 : congruences des binomiaux et retenues ; résultats classiques.
- Sombra 1996 : degré du Nullstellensatz et homogénéisation, § 4 (d'après la seconde recherche).
- Glasby 2016 : plus grande part de Jordan de J_r ⊗ J_s en caractéristique p, lemme 9 (c) (d'après la seconde recherche).
- Beame 1998 : Paul Beame et Søren Riis, « More on the relative strength of counting principles », DIMACS 39, 1998 ; copie de l'auteur lue aux § 7 et 8 le 16 décembre (lemme 8.7, proposition 8.6, théorème 8.1, lemme 8.4).
- Riis 1993 : Søren Riis, thèse d'Oxford, source de la construction du lemme 8.7 de Beame 1998 ; non lue.
- Zubkov 1996, Domokos 2003, Rydh 2007 : même seuil en théorie des invariants des matrices ; non lus (d'après le dossier de littérature).

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|Le degré du Nullstellensatz d'une décomposition en deux termes vaut 3d, sauf en caractéristique 2 où il tombe à 2d, et il ne voit pas le rang limite]] (prolonge la frontière « r! inversible » du cycle 96 au cas d = 2, r = n, et démontre la conjecture C-559 pour d = 2 hors des n + 1 = m·p^T)
- résout : [[2 - Constatations du laboratoire/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2|Cadrage T2 (b) · la taille du principe du rang hors du corps à deux éléments : ce qui est connu, ce qui vient du codage, ce qui reste]] (résout presque la question Q-b2 du cadrage : seuil exact p > n, chute démontrée sauf aux n + 1 = m·p^T)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-11-resolution-degre-sos-des-principes-du-rang|Résolution · Quel degré faut-il pour prouver qu'une matrice de grand rang ne passe pas par un goulot étroit ?]] (s'appuie sur le certificat déterminantiel et la forme L_q de Kunisky et Yu pour la frontière haute)
- précise : [[2 - Constatations du laboratoire/2026-12-11-resolution-principe-du-rang-faible-generateurs-pcr-et-sherali-adams|Résolution · Faut-il de longues preuves pour voir qu'une matrice de grand rang ne passe pas par un goulot plus étroit ?]] (précise le degré du Nullstellensatz du principe du rang en caractéristique p, que les conséquences PCR laissent ouvert)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-16-le-degre-du-principe-du-rang-chute-hors-de-la-caracteristique-par-la-retenue-de-lucas.md`](../../../fiches/2026-12-16-le-degre-du-principe-du-rang-chute-hors-de-la-caracteristique-par-la-retenue-de-lucas.md)
