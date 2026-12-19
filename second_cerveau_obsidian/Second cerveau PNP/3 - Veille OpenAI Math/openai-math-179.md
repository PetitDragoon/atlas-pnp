---
aliases:
  - "Famille 179 · Matrices de Hadamard circulantes, suites de Barker et mot manquant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-179/README.md"
---

# Famille 179 · Matrices de Hadamard circulantes, suites de Barker et mot manquant

Statut — Appui local à la reconstruction du mot manquant de CYC-0013, sous promesse d’omission unique  
Relevé — 2026-11-28  
Mots-clés — matrice circulante, suite de Barker, autocorrélation, caractère, marges, parité gardée  
Concepts — transfert, promesse, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**À quelles longueurs une ligne de signes peut-elle avoir autant d’accords que de désaccords avec chacun de ses décalages circulaires non nuls ?** Le manuscrit ne trouve que les longueurs un et quatre. Pour quatre positions, trois signes positifs suivis d’un signe négatif conviennent. Quand on arrête la comparaison au bord, la condition change et d’autres longueurs deviennent possibles.

**Quelles longueurs distinguent l’annulation périodique des corrélations et la condition de Barker ?** L’annulation à tout décalage circulaire non nul est possible aux longueurs 1 et 4. Pour une suite de Barker de longueur supérieure à un, les corrélations sans bouclage ont valeur absolue au plus un aux longueurs 2, 3, 4, 5, 7, 11 et 13 exactement.

**Comment un intrus peut-il tromper la reconstruction d’un mot par ses marges ?** Avec une seule omission, un écart de marge observée moins attendue de $+1$ indique un bit 0 et un écart de $-1$ un bit 1. Deux retraits et un ajout peuvent donner les mêmes écarts qu’une omission unique. Comparer le support réparé au modèle attendu tranche.

## En mots simples

On écrit des signes sur un cercle et on décale toute la ligne. Pour chaque déplacement, on voudrait autant de positions en accord qu’en désaccord. Les différents déplacements portent sur les mêmes signes, ce qui empêche de régler chaque comparaison séparément. La preuve traduit ces liens en sommes qui doivent satisfaire plusieurs conditions à la fois. Pour les longueurs encore en question, une même somme devrait alors avoir deux restes différents.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Exprimer les conditions d’orthogonalité de la même ligne par plusieurs sommes de caractères et comparer leurs résidus.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Comparer les évaluations de la ligne sur les composantes d’ordre puissance d’un premier. — ancrage : « L’argument arithmétique compare ces sommes dans les composantes d’ordre puissance d’un nombre premier. »
- **Hypothèse qui rend l’outil applicable** — Faire coïncider les deux exposants du premier pour appliquer la comparaison locale. — ancrage : « Le lemme 3.1 exige que l’exposant de ce premier dans l’ordre de la composante coïncide avec son exposant dans la norme scalaire. »
- **Forme d’obstacle levé** — Exclure les ordres hypothétiques en forçant des résidus incompatibles pour une même somme. — ancrage : « Dans M1, il reste ainsi un seul terme de résidu non nul dans une somme censée avoir résidu nul. »
- **Ce que l’outil ne donne pas** — Dans le transfert au mot manquant, des omissions compensées par un ajout peuvent imiter les marges d’une omission unique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Une opération élémentaire de la preuve permet de lire le mot manquant de CYC-0013 directement dans les marges déjà calculées, une fois le modèle attendu fixé. Deux supports de quatre bits illustrent pourquoi il faut encore certifier la réparation.

## Ce que démontre le manuscrit

M1 est l’unique manuscrit de la famille. On écrit une ligne de $n$ signes $+1$ ou $-1$ sur un cercle. En la décalant de $t$ positions, on compte les accords moins les désaccords avec la ligne de départ. Pour tout entier $n>0$, il existe une ligne pour laquelle ce solde est nul **à chaque décalage** $1\leq t<n$ exactement lorsque $n$ vaut 1 ou 4. Ses décalages forment les lignes d’une matrice réelle de Hadamard circulante. À l’ordre 4, la ligne $+++-$ a pour soldes périodiques $(0,0,0)$. [M1, p. 1, théorème 1.1 et p. 11, début de la preuve] · [Manuscrit figé du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf)

Pour une suite de Barker, la comparaison s’arrête au bord de la ligne. À chaque décalage non nul, la valeur absolue du solde sur les $n-t$ positions communes doit être au plus 1. Pour $n>1$, les longueurs possibles sont exactement 2, 3, 4, 5, 7, 11 et 13. Pour $n$ pair strictement supérieur à 2, les deux comparaisons sans bouclage, aux décalages $t$ et $n-t$, s’additionnent en une comparaison périodique. Au décalage 2, les deux termes sont pairs, donc nuls. Le solde périodique étant congru à $n$ modulo 4, on en déduit que $4$ divise $n$, puis que chaque solde périodique est nul. Le théorème 1.1 impose alors $n=4$. La classification impaire provient des travaux antérieurs cités. En longueur 1, la condition est vide. [M1, p. 1, corollaire 1.2 et p. 13–14, § 5]

## L’opération réutilisable dans la preuve

Pour exclure les autres ordres, M1 ramène l’ordre hypothétique à $4u^2$ avec $u>1$ impair. Dans le groupe cyclique $P$ d’ordre $u^2$, la preuve compare plusieurs sommes pondérées de coefficients par des caractères. Un caractère $\chi$ attribue à chaque élément un facteur complexe de module 1 et transforme un produit en produit des facteurs. L’argument arithmétique compare ces sommes dans les composantes d’ordre puissance d’un nombre premier. Le lemme 3.1 exige que l’exposant de ce premier dans l’ordre de la composante coïncide avec son exposant dans la norme scalaire. Les trois évaluations provenant de la même ligne de signes contraignent ensuite leurs produits alternés. [M1, p. 6, proposition 2.2, p. 8, lemme 3.1 et remarque 3.2, p. 9, proposition 3.4 et p. 11–13, équations (4.1) à (4.11)]

La dernière étape se transporte séparément. La somme de $\chi(z)$ sur tout $P$ est nulle pour un caractère non trivial. En effet, translater le groupe par un élément $a$ tel que $\chi(a)\ne1$ permute les termes et multiplie la somme par $\chi(a)$. Pour le caractère constant, la somme vaut $u^2$. Dans M1, il reste ainsi un seul terme de résidu non nul dans une somme censée avoir résidu nul. [M1, p. 13, après (4.11)]

## Application à CYC-0013

**Fait du laboratoire.** Le support observé $R$ contient les mots sur le bord qui possèdent au moins un prolongement satisfaisant les clauses. Le modèle attendu $T$ laisse libres les données sur une branche de garde et leur impose une parité sur l’autre. Le programme calcule pour chaque coordonnée $i$ la marge $d_i(R)$, nombre de 1 moins nombre de 0. Pour au moins quatre bits visibles, ces marges permettent de désigner la garde sous la promesse du cycle. Pour chaque phase candidate, le programme cherche ensuite un mot de désaccord dans les diagrammes, le rétablit et compare les supports. [Preuve et définition des marges](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [Mesures sur les variantes](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

**Inférence de transfert.** Sur les mots binaires avec addition bit à bit modulo 2, choisir le caractère $\chi_i(x)=(-1)^{x_i}$. Il prend les valeurs $+1$ et $-1$ sur les deux tranches, et sa somme sur un support $A$ est $-d_i(A)$. C’est la même évaluation d’une somme par un caractère que dans M1. Les translations qui inversent le bit $i$ et préservent la branche y annulent sa marge. Pour une donnée de la branche de parité, on inverse aussi une autre donnée, ce qui préserve la parité. Si $R=T\setminus\{w\}$, soustraire les deux sommes ne laisse que le terme de $w$. Ainsi $d_i(R)-d_i(T)=(-1)^{w_i}$. Un écart de $+1$ livre le bit 0 et un écart de $-1$ le bit 1. On obtient un candidat en un passage sur les marges de la phase choisie.

**Essai et contre-épreuve.** Sur les trois données suivies de la garde, active à 0 et exigeant une parité paire, le modèle intact compte 12 mots et a pour marges $(0,0,0,4)$. Après retrait de $1010$, les marges deviennent $(-1,1,-1,5)$, ce qui restitue $1010$. Le même calcul a retrouvé chacune des 372 omissions possibles dans ces modèles à 4, 5, 6, 7 et 8 bits, avec la même position de garde et la même phase. En revanche, retirer $0000$ et $1101$ du modèle à quatre bits et ajouter l’intrus $1000$ donne 11 mots et les marges $(1,-1,1,3)$. On lit $0101$, exactement comme si ce seul mot manquait, alors qu’il figure encore dans le support. L’égalité des diagrammes après réparation écarte cet intrus. Le transfert porte sur la désignation du candidat une fois les marges disponibles. La construction de la projection depuis les clauses peut rester exponentielle. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Témoin du cycle et limite de projection]]

**Contrôles.** Lecture du texte paginé des 15 pages. Relecture sur les rendus PDF à 200 ppp des pages 1, 2, 8, 9 et 11 à 14. Un calcul entier a vérifié la borne de Barker sur les sept exemples de la page 14 et les trois soldes périodiques de l’exemple d’ordre 4. Les 372 retraits et le cas avec intrus ont été énumérés sur les supports attendus. L’index officiel associe le théorème des ordres à la déclaration Lean `OAI.CirculantHadamard.exists_iff_order_one_or_four`. Cette lecture n’a ni contrôlé un journal de compilation tiers ni recompilé la preuve. Les vérifications et la contre-lecture proviennent du même lecteur. Un audit indépendant de la preuve arithmétique reste distinct de ces essais finis. [Index de formalisation figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 14 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-circulant-Hadamard-conjecture-September-23-2026/paper.pdf#page=14)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Richard J. Turyn, *Character sums and difference sets* | 1965 | M1 [17], p. 2, 4 et 11. La descente sur la partie de l’ordre divisible par deux et les relations entre sommes de caractères servent à restreindre l’ordre possible. | à verser |
| Leopold Kronecker, *Zwei Sätze über Gleichungen mit ganzzahligen Coefficienten* | 1857 | M1 [3], p. 9. Le critère sur les conjugués de module un force le quotient étudié à être une racine de l’unité. | à verser |
| Ka Hin Leung et Bernhard Schmidt, *New restrictions on possible orders of circulant Hadamard matrices* | 2012 | M1 [5], p. 13. Le manuscrit rapproche sa comparaison modulo deux de celle de la preuve du théorème 3.5. | à verser |
| R. Turyn et J. Storer, *On binary sequences* | 1961 | M1 [16], p. 14. Le passage classique des corrélations sans bouclage à l’orthogonalité circulaire traite les longueurs paires supérieures à deux. | à verser |
| Kai-Uwe Schmidt et Jürgen Willms, *Barker sequences of odd length* | 2016 | M1 [14], p. 14. Le théorème 1 fournit les longueurs impaires admissibles et la section 1 les exemples atteignant les longueurs annoncées. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-179/README.md`](../../../fiches/openai-math-179/README.md)
