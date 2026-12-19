---
aliases:
  - "Séparer VP et VNP, puis comprendre le passage au booléen"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/12-vp-vnp.md"
---

# Séparer VP et VNP, puis comprendre le passage au booléen
Statut — Prépublications des 23 et 24 novembre 2026 avec formalisations Lean publiées
Relevé — 2026-11-27
Mots-clés — VP, VNP, Valiant, circuits arithmétiques, polynôme formel, permanent, cycle hamiltonien
Concepts — modele, borne, comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Comment prouver qu’un polynôme demande beaucoup de portes même quand le circuit peut réutiliser ses calculs ?** Les deux preuves annoncées exploitent la géométrie des calculs d’un petit circuit. Dans un cas, les rangs aux coupures imposent une grande taille. Dans l’autre, un raccourcissement permet de rejouer le calcul supposé et conduit à une contradiction.

**Sur quels corps la borne arithmétique annoncée couvre-t-elle le permanent et le cycle hamiltonien ?** Le polynôme du cycle hamiltonien reçoit une borne superpolynomiale sur tout corps. Celle du permanent demande une caractéristique différente de deux.

**Pourquoi la caractéristique deux change-t-elle le cas du permanent ?** Les signes des permutations y coïncident. Le permanent devient le déterminant, ce qui empêche de lui transférer la borne annoncée pour les autres caractéristiques.

## En mots simples

Un circuit peut se servir plusieurs fois du même résultat intermédiaire. Pour borner sa taille, on regarde ce que ses fils doivent transporter quand on le coupe en deux. Si les fils ne se raccourcissent pas, ces coupures imposent une grande taille. Si les fils se raccourcissent, on peut tirer de cette économie un calcul incompatible avec le circuit supposé. L’argument lit les termes du polynôme jusque dans des différences invisibles quand les entrées ne valent que zéro ou un.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Compression et diagonalisation chez OpenAI, diagonalisation chez Anthropic, dans une géométrie de distances et non de représentations de groupes (signalement du 29 novembre ; le passage des rangs aux coupures à des distances est détaillé dans [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|la fiche sur les deux preuves]]). — ancrage : « Vérifié le même jour par la lecture des deux articles : compression et diagonalisation chez OpenAI, diagonalisation sans le mot « compression » chez Anthropic ; la géométrie employée est une géométrie de distances, non celle des représentations de groupes. »
- **Hypothèse qui rend l’outil applicable** — Le circuit calcule le polynôme formel, dont la preuve peut lire les composantes (fiche sur les deux preuves). — ancrage : « x² et x coïncident sur {0,1} et sont deux polynômes formels distincts. »
- **Forme d’obstacle levé** — Établir une grande taille pour toute réalisation arithmétique des polynômes visés, à toute taille assez grande (signalement). — ancrage : « La notice Lean couvre les bornes exactes superpolynomiales à partir d’une certaine taille. »
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Dans le modèle de Valiant, VP regroupe des familles de polynômes de degré et de nombre de variables polynomialement bornés, calculables par des circuits arithmétiques de taille polynomiale. Une famille VNP peut en outre être définie par sommation d’un tel calcul sur des témoins booléens de longueur polynomiale. Anthropic et OpenAI ont déposé le 23 novembre des arguments concluant à VP ≠ VNP sur tout corps. Le dépôt Anthropic attribue la découverte et la rédaction aux modèles et précise les vérifications que des lecteurs peuvent reproduire. [Manuscrit Anthropic et formalisation](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md) · [Première version OpenAI](https://github.com/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/README.md).

La série OpenAI du 24 novembre étend la séparation aux formules, programmes de branchement algébriques et circuits. Un texte compagnon donne une borne superpolynomiale pour le polynôme du cycle hamiltonien sur tout corps, et pour le permanent en caractéristique différente de deux. En caractéristique deux, le permanent coïncide avec le déterminant. La notice Lean couvre les bornes exactes superpolynomiales à partir d’une certaine taille. Le manuscrit traite également l’approximation des coefficients. [Hiérarchie](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/README.md) · [Polynômes complets et portée formelle](https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/README.md).

Le passage à P contre NP demande un argument supplémentaire. Un circuit de décision peut exploiter des identités propres aux bits. Par exemple, x² et x coïncident sur {0,1} et sont deux polynômes formels distincts. Une piste consiste à chercher quelles opérations booléennes préservent un invariant arithmétique proposé, puis à produire une entrée qui le fait échouer dès qu’on élargit le modèle. La fiche 11 détaille l’écart complémentaire entre la décision et le comptage.

Sur une matrice carrée à entrées 0 ou 1, le permanent entier compte les couplages parfaits d’un graphe biparti. La question « ce compte est-il positif ? » admet déjà un algorithme polynomial de couplage maximum. C’est un exemple explicite de la différence entre calculer le polynôme et décider l’existence du témoin. [Hopcroft et Karp, 1973](https://epubs.siam.org/doi/10.1137/0202019)

## Signalement du 29 novembre 2026

**Ce que dit la notice d’Anthropic, lue ce jour.** Sur tout corps, les circuits du polynôme du cycle hamiltonien, et ceux du permanent hors caractéristique deux, exigent plus de m^(c·(log m)^(1/3)) portes pour m assez grand ; la même borne vaut pour les circuits qui approchent ces polynômes. La notice précise qu’aucun mathématicien n’a vérifié la preuve, que l’énoncé Lean n’importe que Mathlib, et que la vérification complète rejoue les preuves avec un second noyau écrit indépendamment. [Notice](https://github.com/anthropics/formal-math/blob/main/vp-vnp/README.md)

**Ce que signale une vidéo de vulgarisation** (description et plan seulement, transcription non lue) : la preuve d’OpenAI a suivi celle d’Anthropic de quelques heures ; Scott Aaronson a porté sa confiance dans P ≠ NP de 95 % à 96 % ; le plan annonce une partie sur la diagonalisation, une sur la barrière des preuves naturelles et une sur le programme de Fortnow et Mulmuley. [Vidéo](https://www.youtube.com/watch?v=cnXPhhbft88)

**Ce que rapporte l’auteur du carnet** : la preuve passerait par une méthode de compression et par la diagonalisation, alors que la voie attendue était géométrique. `[Inférence]` Si c’est exact, la voie géométrique, celle de la chaîne Lean de pequalnp.com compilée le 29 novembre, n’est pas celle qui a abouti. Vérifié le même jour par la lecture des deux articles : compression et diagonalisation chez OpenAI, diagonalisation sans le mot « compression » chez Anthropic ; la géométrie employée est une géométrie de distances, non celle des représentations de groupes. Voir [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|les deux preuves par la méthode]].

**Pourquoi le carnet ne l’a pas exploité.** Cette fiche consignait l’annonce depuis le 27 novembre, mais ni la méthode ni ses conséquences pour les autres formes du problème. Elle n’était reliée ni à la veille 379, ni à la borne de la famille 108, ni à la compilation de pequalnp.com. Les synthèses du 29 novembre ont été écrites de mémoire et ont ignoré l’annonce.

## Corrections

- 2 décembre 2026 : le champ « Outil » de « Ce qui a débloqué », écrit par la repasse GPT du même jour, a été réaligné sur sa phrase d’ancrage, qui parle de compression, de diagonalisation et d’une géométrie de distances. La reformulation d’origine parlait de rangs aux coupures et de raccourcissement, faits absents de cette fiche. Correction faite après la mesure de l’évaluation, sur signalement de celle-ci.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/12-vp-vnp.md`](../../../fiches/12-vp-vnp.md)
