# CYC-0098 · Confrontation des explorations A, B et C

Rédigée par la direction le 16 décembre 2026, après le dépôt des trois rapports :
- A, qui disposait de la littérature : e6003f39…cfdd8 ;
- B, qui disposait de la carte : 35995522…44af ;
- C, parti de l'énoncé seul : 51adef96…6e75.

Le rapport de C est resté scellé jusqu'ici. La direction l'a déposé sans le lire, puis en a ouvert le sceau à cette étape.

**Écart de procédure.** Le bibliothécaire a ouvert les notes de la direction. Il le signale dans son dossier et n'en tire aucune affirmation. A et B ne les ont pas lues, d'après leurs statuts, et C n'a lu que l'énoncé.

## 1. Ce qui converge

**Les valeurs.** Les trois tables coïncident sur toutes les cases qu'elles ont en commun. Les pièces viennent de trois solveurs écrits indépendamment.

| n | 𝔽₂ | 𝔽₃ | 𝔽₅ | 𝔽₇ | ℚ |
|---|---|---|---|---|---|
| 2 | 4 | 6 | 6 | 6 | 6 |
| 3 | 6 | 6 | 8 | 8 | 8 |
| 4 | 8 | 6 | 10 | 10 | 10 |
| 5 | 8 | 8 | 10 | 12 | 12 |
| 6 | 8 | **10** | 10 | 14 | 14 |

- **D₃(6) = 10 est établi par B seul.** Son certificat de 5 053 482 termes vient d'une réduction par un groupe d'ordre 112, premier à 3. Il est ensuite développé et vérifié sans le groupe. Le témoin au degré 8 est contrôlé par le support.
- **A et C laissent cette case à [10, 12]**, avec des témoins au degré 8 indépendants de celui de B. Les trois minorants concordent.

**La frontière haute (p > n), démontrée trois fois.** D_p(n) = 2(n + 1) dès que n! est inversible, et sur ℚ.
- **Majorant.** C'est le certificat déterminantiel entier (A, B, C).
- **Minorant de A.** La forme L_n de Kunisky et Yu, dont A refait la vérification sur tout corps où n! est inversible.
- **Minorant de B.** Une forme multilinéaire de valeurs (n − s)!/n!.
- **Minorant de C.** Un témoin « application [n] → [n + 1] » de valeur n!, relevé depuis un principe des tiroirs.

Les trois témoins sont de même nature. A et B montrent aussi qu'ils sont licites **si et seulement si** n! est inversible. Le minorant D_p(n) ≥ 2p pour n ≥ p − 1 suit par monotonie (A, B, C).

**La monotonie.** D(n) croît avec n, et ne croît pas avec le nombre N de lignes (A, B, C). Pour p > n, la valeur ne dépend pas de N (A, B).

## 2. Les mécanismes distincts

| Mécanisme | Qui | Ce qu'il donne | Statut |
|---|---|---|---|
| **Retenue de Lucas sur la tête de n + 1** : polariser e_K(XY) sur c termes, avec n + 1 = m·p^T + c et K = m·p^T ; les binomiaux C(N − s, c) s'annulent modulo p, sauf pour s = 0 | A | D_p(n) ≤ 2·m·p^T dès que 1 ≤ c < p^T ; valeur exacte D_p(n) = 2p pour p − 1 ≤ n ≤ 2p − 2 ; D₅(5) = 10 | Démontré, certificats vérifiés jusqu'à 1,4 million de termes |
| **Cayley–Hamilton sur YX** : (−1)^{n+1}[n·YX − (n + 1)I] est dans l'idéal au degré 2n | B et C | D_p(n) ≤ 2n quand p divise n | Démontré (deux preuves écrites indépendamment) |
| **Indice de nilpotence** : D = 2e, avec e l'indice de nilpotence de s dans F[X, Y, s]/(XY − sI) | C | Une reformulation homogène, avec traduction exacte des certificats et des témoins | Démontré |
| **Transfert aux pigeons non booléens** | C | e_p(n) ≥ e_PHP(n, p), avec égalité conjecturée et vérifiée sur la table | Minorant démontré ; égalité conjecturée |
| **Borne par blocs, sans retenue de Lucas** : le morphisme vers R_{n₁} ⊗ R_{n₂}, avec s ↦ s₁ + s₂ | C | Un minorant qui dépasse 2p : e₃(6) ≥ 5 (d'où D₃(6) ≥ 10, la valeur exacte), D₃(7) ≥ 12, … | Démontré |
| **Loi F en base p** : e_p(n) = 1 + max{Σ c_j p^j : 0 ≤ c_j ≤ p − 1, Σ c_j(2p^j − 1) ≤ n} | C | D_p(n) ≈ n | Conjecture |
| **Réduction par un sous-groupe d'ordre premier à p** | B | La table au-delà de 30 millions de colonnes | Démontré (moyenne) |
| **Témoins à monômes répétés** : aucun témoin multilinéaire ne dépasse 2p | A et B | Explique pourquoi un minorant croissant demande d'autres témoins | Démontré pour la forme diagonale ; vérifié par calcul au-delà |

**La complémentarité centrale.** Le théorème de Lucas sert deux fois, en sens opposés.
- La **retenue** de A donne des certificats, donc des **majorants**.
- L'**absence de retenue** de C donne des témoins par produit tensoriel, donc des **minorants**.

Les deux bornes sont démontrées et encadrent la loi F.

## 3. Ce que la direction a vérifié

Avec un programme écrit pour l'occasion (scratchpad, `loiF.py`) :
- la loi F de C reproduit les 20 cases de la table ci-dessus sur 𝔽_p ; la colonne ℚ n'en relève pas ;
- pour p ∈ {2, 3, 5, 7} et n ≤ 59, elle ne dépasse jamais les majorants démontrés : la tête de A et Cayley–Hamilton ;
- pour n ≤ 199, elle ne descend jamais sous le minorant n/2 + 1 de Galesi et coauteurs ;
- pour n ≤ 199, elle croît et ne saute jamais de plus de 2 d'un n au suivant, ce qui est compatible avec la conjecture C2 de A.

Une remarque de recouvrement : si p | n, alors n + 1 ≡ 1 modulo p, donc n + 1 n'est pas de la forme m·p^T. Le théorème de A couvre ce cas. Cayley–Hamilton y donne un second certificat, de degré 2n, mais jamais meilleur : la tête de n + 1 est alors au plus n, donc la borne de A est au plus 2n. Ce second certificat est une preuve indépendante, plus courte à écrire.

Ce sont des contrôles de cohérence, pas des preuves.

## 4. Ce qui reste ouvert après la confrontation

1. **La chute quand n + 1 = m·p^T, avec 1 ≤ m ≤ p − 1 et T ≥ 1.**
   - En réunissant A et B, c'est le **seul** cas de « p ≤ n » sans preuve : les autres valeurs de n + 1 relèvent de la retenue de A.
   - Cayley–Hamilton exige p | n ; or p | n + 1 dans ce cas, donc p ∤ n, et cette preuve ne s'applique pas non plus.
   - La chute est vérifiée sur (p, n) = (2, 3) et (3, 5).
   - Les trois pistes sont :
     - la conjecture C2 de A, D(n) ≤ D(n − 1) + 2 ;
     - le relèvement D(n + 1) ≤ D(n) + 2 de B ;
     - la construction des « pièces primitives » de C.
2. **La loi exacte à p fixé.** Les bornes démontrées sont maintenant :
   - le minorant par blocs de C, joint à n/2 + 1 et à 2p ;
   - le majorant par la tête de A et par Cayley–Hamilton.

   La loi F est la conjecture qui les réconcilie.
3. **L'égalité avec le principe des tiroirs non booléen** (C), qui rattacherait la question à une famille classique.
4. **La question 4 (XY = I_{2n}).**
   - Le minorant est démontré pour p > n.
   - L'égalité avec I_{n+1} est observée sur six cas (A, B, C), et conjecturée en général (C3 chez A).

## 5. Décision pour la phase de démonstration

Le rédacteur reçoit les trois rapports, la littérature et cette confrontation. Il écrit un théorème en trois parties :
- **(i)** la frontière haute, si et seulement si n! est inversible ;
- **(ii)** la chute pour tout p ≤ n, sauf quand n + 1 = m·p^T. Elle s'obtient par la retenue de A et par Cayley–Hamilton, dont le rédacteur précise le recouvrement ;
- **(iii)** les bornes démontrées à p fixé, avec le minorant par blocs de C.

Il donne la table exacte n ≤ 6 avec ses pièces. Il présente le cas n + 1 = m·p^T et la loi F comme des conjectures, sauf s'il en trouve une preuve. C'est la cible prioritaire.

## Idée de C

Dépôt 5f6e332a…caa8b. Verdict global : « non retrouvée après la seconde recherche ».
- **La réduction homogène** est un principe général connu (Sombra 1996, § 4 : un certificat de degré ≤ D existe si et seulement si x₀^D est dans l'idéal homogénéisé). Son application à XY = sI n'est écrite nulle part.
- **Le transfert aux pigeons** est voisin de Galesi 2023 (théorème 3.5). Ni la forme homogène, ni la conjecture d'égalité, ni le témoin de valeur n! ne sont retrouvés.
- **La formule par blocs** de C coïncide exactement avec la plus grande part de Jordan de J_r ⊗ J_s en caractéristique p (Glasby 2016, lemme 9 (c)) ; le contrôle numérique ne trouve aucun désaccord pour p ≤ 7 et r, s < 40.
  - Le morphisme s ↦ s₁ + s₂ qui y mène n'est pas retrouvé.
  - Cette coïncidence donne une lecture neuve : e_p(n) se comporte comme l'indice de nilpotence d'une somme d'endomorphismes nilpotents, et la combinatoire des produits tensoriels de blocs de Jordan modulaires s'applique.
- **La loi F** n'est pas retrouvée.
- **Cayley–Hamilton sur YX** et **la borne de A** sont voisins de résultats connus sans y être. Le plus proche, pour A, est un degré gouverné par une puissance de p dans les principes de tiroirs surjectifs (Beame et Riis 1998). Il n'a été vu qu'en extrait, et c'est la source PDF à demander en premier.
