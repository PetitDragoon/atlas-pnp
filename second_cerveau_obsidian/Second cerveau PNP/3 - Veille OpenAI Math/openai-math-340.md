---
aliases:
  - "Famille 340 · Une lagrangienne que la section nulle ne peut pas atteindre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-340/README.md"
---

# Famille 340 · Une lagrangienne que la section nulle ne peut pas atteindre

Statut — Prépublication de géométrie symplectique. Analogie de méthode avec CYC-0032, aucun appui démonstratif établi.  
Relevé — 2026-11-28  
Mots-clés — conjecture des lagrangiennes proches, isotopie hamiltonienne, famille génératrice, noyau, perte d’information  
Concepts — verification, barriere, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Une copie de la base plongée dans son espace de covecteurs peut-elle être inaccessible depuis la section nulle par les déformations autorisées ?** Oui. Le manuscrit construit, au-dessus d’un produit de deux sphères, une lagrangienne fermée et exacte qui est difféomorphe à la base. Aucune isotopie hamiltonienne à support compact ne l’obtient à partir de la section nulle.

**Une lagrangienne exacte fermée difféomorphe à la base est-elle toujours hamiltoniennement isotope à la section nulle ?** Le manuscrit construit un contre-exemple dans le fibré cotangent de la base S⁹ × Sᴺ⁻¹ pour un certain entier pair N assez grand, même en autorisant toute isotopie hamiltonienne à support compact.

**Les deux instances du cercle qui partagent leurs comptes simples et doubles fournissent-elles un noyau algébrique analogue à celui du manuscrit ?** Elles donnent une collision entre observations et des verdicts opposés. Pour en déduire un noyau algébrique, il faudrait encore une opération sur les instances compatible avec ces observations.

## En mots simples

Deux objets peuvent avoir la même forme quand on les regarde isolément et occuper des positions différentes dans l’espace qui les contient. Pour les distinguer, on associe à une famille de tubes une information que la déformation autorisée conserve. Une description plus grossière efface cette information. La construction la rend non nulle sur une tranche, alors qu’un retour à la position de départ l’obligerait à être nulle.

## Ce qui a débloqué

- **Familles** — invariants, construction
- **Sphère de départ** — géométrie et topologie (géométrie symplectique)
- **Transformation** — Comparer la classe stable d’une famille de tubes à celle de la fibration sphérique qu’elle détermine permet de détecter un obstacle à l’isotopie.
- **Sphère d’accueil** — géométrie et topologie (topologie stable des familles de tubes)
- **Outil** — Construction d’une classe de tubes non nulle dont la classe sphérique est nulle. — ancrage : « Le manuscrit construit $a\ne0$ avec $\gamma_*a=0$. »
- **Hypothèse qui rend l’outil applicable** — L’isotopie supposée conserve la classe de la tranche et impose un point critique unique dans chaque fibre. — ancrage : « Une isotopie vers la section nulle préserverait cette classe et produirait sur la tranche le point critique unique exigé dans chaque fibre. »
- **Forme d’obstacle levé** — Il fallait distinguer deux plongements alors que les variétés sous-jacentes sont difféomorphes. — ancrage : « Comme variété lisse, $L$ est difféomorphe à $Q$. Pourtant aucune isotopie hamiltonienne à support compact n’envoie la section nulle sur $L$. »
- **Ce que l’outil ne donne pas** — Dans le rapprochement avec les instances du cercle, la collision des comptes ne suffit pas à définir un noyau.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que le manuscrit construit

Dans le fibré cotangent d’une variété $Q$, chaque point de la base porte un espace de covecteurs. Prendre partout le covecteur nul donne une copie de $Q$, la *section nulle*. La conjecture demande si toute lagrangienne fermée, exacte et plongée dans ce fibré peut s’obtenir en déformant la section nulle par un flot hamiltonien. « Fermée » signifie compacte et sans bord. L’exactitude demande que la forme canonique restreinte à la lagrangienne soit la différentielle d’une fonction définie sur toute celle-ci.

**M1, seul manuscrit de la famille.** OpenAI construit, pour **un certain entier pair $N$ suffisamment grand**, une telle lagrangienne $L$ dans $T^*Q$, où $Q=S^9\times S^{N-1}$. Comme variété lisse, $L$ est difféomorphe à $Q$. Pourtant aucune isotopie hamiltonienne à support compact n’envoie la section nulle sur $L$. La dimension de $Q$ vaut $9+(N-1)=N+8$. Ici $N$ mesure une dimension géométrique. L’énoncé ne fixe ni instance discrète ni coût de décision. [M1, p. 1, théorème 1.1] [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-nearby-Lagrangian-conjecture-September-23-2026/paper.pdf)

**L’étape qui distingue deux descriptions du même objet.** La famille de tubes lisses paramétrée par $S^9$ porte une classe stable $a$. En ne gardant que sa fibration sphérique stable, on obtient une classe plus grossière, $\gamma_*a$. Le manuscrit construit $a\ne0$ avec $\gamma_*a=0$. Son argument de comptage est précis. Dans la suite exacte utilisée, le morphisme de bord part d’un groupe d’ordre 8. Son noyau contient un sous-groupe d’ordre 2, donc son image a au plus $8/2=4$ éléments. La partie 2-primaire du groupe d’arrivée en a $8\times2\times2=32$. Le morphisme manque ainsi des éléments et l’exactitude fournit une classe non nulle effacée par $\gamma_*$. [M1, p. 5–6, théorème 2.1 et proposition 2.2]

La seconde étape donne à cette perte d’information une conséquence géométrique. Pour une famille lisse sur $S^9$ de fonctions sur $\mathbb R^{2p}$, avec $p\ge20$, la proposition 3.1 suppose des données homogènes à l’infini dans la composante de signature $(p,p)$, une classe sphérique stable nulle et, dans **chaque** fibre, exactement un point critique non dégénéré variant de façon lisse. Alors la classe stable de tubes est nulle. La proposition 5.2 réalise la classe $a$ sur une tranche de la famille qui engendre $L$. Une isotopie vers la section nulle préserverait cette classe et produirait sur la tranche le point critique unique exigé dans chaque fibre. La proposition 3.1 imposerait donc $a=0$. [M1, p. 7, proposition 3.1, p. 18, proposition 5.2, p. 26, preuve du théorème 1.1]

## Ce que les agents ont établi sur le cercle

Dans CYC-0032, les agents comparent deux formules sur le même cercle ordonné de six lampes. Pour chaque formule, ils mesurent combien de réglages enfreignent chacune des huit règles ajoutées et combien en enfreignent chaque paire. J’ai repris les clauses des deux témoins et énuméré les 64 mots de six bits. Vingt respectent la contrainte du cercle. Les huit comptes individuels et les 28 comptes de paires coïncident terme à terme entre les témoins. Leurs sommes respectives valent 29 et 10. Seul le trio de règles 6, 7 et 8 peut échouer simultanément. L’intersection des trois événements contient un mot dans le premier témoin et aucun dans le second. Par inclusion-exclusion, il reste respectivement $20-29+10-1=0$ et $20-29+10=1$ réglage. Le survivant du second cercle est `001001`. [Bilan de CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Clauses des deux témoins](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Verdict de transfert.** Le point commun est une collision après oubli d’information. Le manuscrit l’obtient par le noyau d’un homomorphisme et une suite exacte. Le cycle l’obtient par deux instances explicites dans la même fibre de l’application « formule → comptes individuels et par paires ». Pour transférer le calcul du noyau, il faudrait munir les instances d’une opération compatible avec ces comptes et montrer qu’une classe qu’ils effacent change la réponse SAT. Aucune telle correspondance n’est donnée. En particulier, c’est le graphe des recouvrements de clauses qui désigne le trio à interroger. Le résultat géométrique illustre la limite d’une description grossière, sans fournir au cycle son témoin, son test ni une borne de coût.

**Portée des contrôles.** Lecture ciblée du texte paginé aux pages 1–3, 5–7, 18 et 26, avec vérification sur l’image du théorème 1.1 et sur les rendus à 200 dpi des propositions 2.2 et 3.1. La contre-lecture a porté sur le quantificateur en $N$, le sens de l’implication de la proposition 3.1 et le sens de la borne sur l’image. L’énumération concerne les deux témoins cités. Les calculs topologiques antérieurs invoqués par le manuscrit et le transport analytique complet restent hors de cette vérification. L’index de formalisation fourni ne répertorie aucune entrée au titre du manuscrit. Aucun résultat Lean n’a été compilé ici. J’ai assuré seul la rédaction et la contre-lecture. Un audit indépendant reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. Le tableau reprend les appuis décisifs parmi les 17 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/contre-exemple-lagrangienne-proche-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-nearby-Lagrangian-conjecture-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Friedhelm Waldhausen, *Algebraic K-theory of spaces, a manifold approach* | 1982 | Identifie les tubes lisses stables et l’application qui garde leur fibration sphérique. (M1, p. 5, réf. 29) | à verser |
| Mohammed Abouzaid, Daniel Álvarez-Gavela, Sylvain Courte et Thomas Kragh, *Normal invariant of nearby Lagrangians via twisted derivative* | 2025 | Décrit les applications entre espaces de fonctions, de tubes et de fibrations stables. (M1, p. 4–5, réf. 2) | à verser |
| John Rognes, *Two-primary algebraic K-theory of pointed spaces* | 2002 | Calcule la partie de torsion d’ordre une puissance de deux du groupe d’arrivée. (M1, p. 6, réf. 26) | à verser |
| Sylvain Courte et Noah Porcelli, *On the parametrised Whitehead torsion of families of nearby Lagrangian submanifolds* | 2025 | Fournit les estimations de stabilité et la trivialisation relative des familles de cobordismes. (M1, p. 16, réf. 11) | à verser |
| Jean-Claude Sikorav, *Problèmes d’intersections et de points fixes en géométrie hamiltonienne* | 1987 | Décompose l’isotopie en petits pas et stabilise les familles par des variables quadratiques. (M1, p. 20, réf. 28) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-340/README.md`](../../../fiches/openai-math-340/README.md)
