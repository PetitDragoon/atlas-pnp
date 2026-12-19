---
aliases:
  - "Famille 203 · La conjecture de Donovan et le mot manquant d’une parité"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-203/README.md"
---

# Famille 203 · La conjecture de Donovan et le mot manquant d’une parité

Statut — Appui local à la reconstruction d’un mot dans CYC-0013, sous promesse d’une omission unique.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Donovan, équivalence de Morita, vecteurs de Witt, tests de parité, mot manquant  
Concepts — comptage, affine, promesse, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Comment borner le nombre de types de blocs si la taille du groupe entier peut grandir sans limite ?** À premier et corps de coefficients fixés, il suffit de borner l’ordre du groupe de défaut. Le premier manuscrit contrôle les multiplicités puis la définition des données de multiplication sur des corps finis. Le second contrôle aussi les erreurs scalaires pour obtenir la finitude sur chaque anneau de coefficients fixé de l’énoncé.

**Quel paramètre doit rester borné dans la finitude de Donovan ?** Pour un premier et un corps algébriquement clos de cette caractéristique fixés, borner l’ordre du groupe de défaut suffit pour ne laisser qu’un nombre fini de classes de Morita des blocs. L’ordre du groupe fini ambiant peut croître.

**Quelle ambiguïté reste après l’échange de positions dans les masques de parité ?** Chaque échange détermine la parité de deux bits du mot omis. Des échanges reliant toutes les positions le retrouvent à complémentation près. Si le nombre de bits est impair, la parité connue de la tranche distingue les deux candidats.

## En mots simples

La taille du groupe peut augmenter même quand son sous-groupe de défaut reste petit. Il faut savoir si de nouveaux types de blocs peuvent alors apparaître indéfiniment. Le premier texte borne les multiplicités et contrôle les coefficients nécessaires pour décrire les produits. Sur l’anneau du second texte, les coefficients possibles sont en nombre infini même lorsque le corps de départ est fini. Le contrôle des erreurs dans les produits permet tout de même d’obtenir une liste finie de types.

## Ce qui a débloqué

- **Familles** — réduction, invariants
- **Sphère de départ** — algèbre
- **Transformation** — Remplacer la taille du groupe par le contrôle des multiplicités et des données de multiplication, puis maîtriser leurs relèvements dans le cas intégral.
- **Sphère d’accueil** — algèbre
- **Outil** — Contrôle des multiplicités de Cartan et de l’action de Frobenius sur les données de multiplication. — ancrage : « La preuve borne les multiplicités de Cartan, contrôle l’action de Frobenius sur les données de multiplication des extensions, puis étend les coefficients de $\overline{\mathbb F}_p$ à $K$. »
- **Hypothèse qui rend l’outil applicable** — Pour le résultat sur un corps, le premier et le corps algébriquement clos sont fixés et l’ordre du groupe de défaut est borné. — ancrage : « Pour un premier et un corps algébriquement clos de cette caractéristique fixés, borner l’ordre du groupe de défaut suffit pour ne laisser qu’un nombre fini de classes de Morita des blocs. »
- **Forme d’obstacle levé** — Dans le passage intégral, des coefficients en nombre infini devaient donner seulement un nombre fini de types. — ancrage : « Une difficulté supplémentaire vient de ce que même $W(\mathbb F_q)$ est infini. La preuve contrôle les erreurs scalaires dans les racines de l’unité d’ordre premier à $p$ et se sert de la rigidité des ordres pour obtenir la finitude intégrale. »
- **Passage aux coefficients entiers** — M2 reprend les bornes et les transports de M1. Il contrôle les facteurs scalaires dans les produits et utilise la rigidité des ordres pour obtenir la finitude sur chaque anneau de coefficients fixé de l’énoncé.
- **Ce que l’outil ne donne pas** — Les énoncés de finitude ne donnent pas de procédure chiffrée pour reconnaître un type.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

**M1.** Un bloc est un facteur indécomposable de l’algèbre d’un groupe fini. Son groupe de défaut est un sous-groupe qui renseigne sur les représentations du bloc en caractéristique première. Deux blocs sont équivalents au sens de Morita si leurs catégories de modules sont équivalentes de façon linéaire sur les coefficients. Fixons un premier $p$, un corps algébriquement clos $K$ de caractéristique $p$ et un entier $M\geq1$. Quand le groupe fini $G$ et le bloc de $KG$ varient, la seule condition $|D|\leq M$ sur le groupe de défaut $D$ laisse un nombre fini de classes de Morita sur $K$. L’ordre de $G$ peut croître librement. L’énoncé couvre $p=2$, les défauts non abéliens et les blocs non principaux. La preuve borne les multiplicités de Cartan, contrôle l’action de Frobenius sur les données de multiplication des extensions, puis étend les coefficients de $\overline{\mathbb F}_p$ à $K$. [M1, p. 1, théorème 1.1, p. 2–4, figure 1, et p. 89, lemme 9.9] · [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/main.pdf)

**M2.** Avec $\mathcal O=W(\overline{\mathbb F}_p)$, l’anneau des vecteurs de Witt, et les mêmes quantificateurs sur $p,M,G$, les blocs de $\mathcal OG$ dont le bloc résiduel a un défaut d’ordre au plus $M$ forment un nombre fini de classes de Morita $\mathcal O$-linéaires. La conclusion s’étend à **chaque anneau fixé** de valuation discrète complet de caractéristique zéro, à corps résiduel algébriquement clos de caractéristique $p$, y compris dans le cas ramifié. M2 utilise le contrôle de Cartan et les constructions de M1. Une difficulté supplémentaire vient de ce que même $W(\mathbb F_q)$ est infini. La preuve contrôle les erreurs scalaires dans les racines de l’unité d’ordre premier à $p$ et se sert de la rigidité des ordres pour obtenir la finitude intégrale. Ces deux théorèmes portent sur des classes mathématiques. Ils ne fixent ni codage d’une entrée ni temps de reconnaissance d’une classe. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, §1.2, p. 20–21, §7.1] · [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/main.pdf)

## L’argument de séparation qui se transporte

**Dans M1**, le lemme 5.2 rappelle un argument classique pour distinguer des étiquettes de caractères unipotents. Dans une famille non dégénérée, on échange deux positions dans un masque contenant la moitié des positions, arrondie à l’entier inférieur. Les différences de tels masques engendrent tous les vecteurs binaires de poids pair. La formule (5.1) permet ainsi de distinguer deux étiquettes par leurs signes relatifs, à complémentation totale près. En types B et C, le nombre impair de positions et la parité fixée écartent le complément. En type D, il représente le même symbole par échange des lignes. [M1, p. 36, formule (5.1) et lemme 5.2]

**Dans CYC-0013**, les clauses et les bits visibles sont donnés. Une fois la garde et sa valeur active repérées, le détecteur compare le support projeté au modèle attendu, qui impose une parité sur la branche active et laisse l’autre branche libre. Si un mot manque, le programme descend dans les deux diagrammes jusqu’à un désaccord, réinsère ce mot et vérifie l’égalité exacte. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche et limites expérimentales]]

**Transfert.** Supposons la tranche active et sa parité connues. Si son support attendu $T$ a perdu le seul mot $x$, la différence des sommes du signe $(-1)^{\sum_{i\in U}z_i}$ sur le support attendu puis sur le support observé vaut exactement ce signe en $z=x$. Remplacer $i$ par $j$ dans le masque $U$ multiplie ce résultat par $(-1)^{x_i+x_j}$. Les échanges le long d’un arbre reliant toutes les positions donnent donc les bits de $x$ à complémentation près. Quand leur nombre est impair, la parité attendue distingue les deux candidats.

À cinq bits de données, j’ai retiré le mot pair 10100 parmi les seize mots pairs. Pour les masques 12, 23, 24, 25 et 13 (12 désigne les positions 1 et 2), les différences de sommes valent $-1,-1,+1,+1,+1$. Rapportées au premier signe, les quatre dernières donnent $+1,-1,-1,-1$. Sur les 32 mots, seuls 01011 et 10100 répondent ainsi. Le second est le seul de poids pair. Le même calcul distingue les seize omissions possibles sur cette tranche.

**Avec les mesures que le cycle possède déjà**, on peut même proposer le mot sans tester de nouveaux masques. Sur le bord entier, soit $d_i(S)$ le nombre de mots de $S$ ayant un 1 à la position $i$, moins ceux ayant un 0. Pour le modèle $T$ et le support observé $R=T\setminus\{x\}$, on a $d_i(T)-d_i(R)=2x_i-1$ pour chaque position, garde comprise. Cette identité élémentaire vaut aussi pour une omission sur la branche libre et pour un nombre pair de données. Elle donne un candidat dès que le cycle a calculé ses marges. Des omissions multiples ou des intrus sortent de la promesse. Le contrôle final par réparation reste nécessaire pour les entrées arbitraires. La projection des clauses peut toujours produire des diagrammes intermédiaires de taille exponentielle.

## Verdict et contrôles

**Le mécanisme de M1 appuie la reconstruction du mot disparu de CYC-0013.** Il donne une autre lecture d’une étape déjà résolue. Aucun gain de temps n’a été mesuré et aucun appui supplémentaire à cette étape n’a été établi pour M2.

Lecture ciblée des textes paginés et contre-lecture des hypothèses de coefficient, de la borne sur le défaut et de l’ambiguïté par complément. Les pages 1 et 36 du PDF de M1 et la page 2 du PDF de M2 ont été relues sur rendus à 200 dpi. Outre le test des seize signatures, une énumération a contrôlé la formule des marges pour chacune des 12, 24, 48 et 96 omissions des modèles de parité paire à garde active en zéro, sur respectivement 3, 4, 5 et 6 données. Ces vérifications portent sur les supports binaires. Aucun calcul Lean n’a été reproduit. L’index officiel fourni ne répertorie aucun des deux titres. Cette lecture par un seul intervenant laisse ouverte la vérification indépendante des démonstrations complètes des deux manuscrits.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient ces travaux. [M1, p. 90–94](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026/main.pdf#page=90) · [M2, p. 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026/main.pdf#page=21). [Liste complète des 66 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/finitude-de-donovan-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jianbei An et Charles W. Eaton, *Morita equivalence classes of blocks with extraspecial defect groups p₊¹⁺²* | 2025 | M1, réf. 2, p. 70 · La réduction préliminaire aux paires réduites conserve le groupe de défaut sans restriction sur son type. M2, réf. 2, p. 5 · La réduction intégrale conserve le défaut et l’équivalence de Morita. | à verser |
| François Digne et Jean Michel, *On Lusztig’s parametrization of characters of finite groups of Lie type* | 1990 | M1, réf. 20, p. 36 · Les produits scalaires avec les caractères de tore distinguent les étiquettes classiques, à l’identification des symboles près. | à verser |
| Charles W. Eaton, Florian Eisele et Michael Livesey, *Donovan’s conjecture, blocks with abelian defect groups and discrete valuation rings* | 2020 | M1, réf. 28, p. 74 · Le théorème 3.10 ramène la finitude intégrale à des bornes sur les données du bloc. M2, réf. 6, p. 5 · Le théorème 3.10 donne le critère de finitude pour les exposants de défaut possibles. | à verser |
| Florian Eisele, *On the geometry of lattices and finiteness of Picard groups* | 2022 | M1, réf. 31, p. 74 · Le groupe de Picard entier du bloc et celui de son ordre basique sont finis. M2, réf. 8, p. 7 · La géométrie des orbites de réseaux rigides guide la finitude des orbites d’ordres intégraux. | à verser |
| Arnaud Eteve, *Tilting representations of finite groups of Lie type* | 2024 | M1, réf. 33, p. 11–12 · Les faisceaux basculants sur les drapeaux produisent les caractères projectifs dont M1 borne uniformément les normes. | à verser |
| Serge Lang, *Algebraic groups over finite fields* | 1956 | M1, réf. 49, p. 76 · La surjectivité sur le groupe connexe donne un représentant de l’orbite défini sur un corps fini. | à verser |
| Andrei Marcus, *On equivalences between blocks of group algebras: reduction to the simple components* | 1996 | M2, réf. 15, p. 14 · L’extension diagonale d’un bimodule de comparaison transporte l’équivalence entre ordres croisés. | à verser |
| OpenAI, *Donovan’s Conjecture over Algebraically Closed Fields* | 2026 | M2, réf. 16, p. 3, 5–7, 16 · Le compagnon sur le corps fournit la borne de Cartan et les bimodules entiers avec leurs transports, repris sur les vecteurs de Witt. | [[3 - Veille OpenAI Math/openai-math-203\|Famille 203]] |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-203/README.md`](../../../fiches/openai-math-203/README.md)
