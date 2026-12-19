---
aliases:
  - "Famille 200 · Remplacer des équations par des puissances en conservant le nombre de monômes par degré"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-200/README.md"
---

# Famille 200 · Remplacer des équations par des puissances en conservant le nombre de monômes par degré

Statut — Lecture ciblée des deux manuscrits. Appui local au critère de quota de CYC-0035.
Relevé — 2026-11-28
Mots-clés — Eisenbud–Green–Harris, fonction de Hilbert, nombres de Betti, monômes sans carré, clauses ternaires
Concepts — comptage, borne, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Peut-on remplacer des équations par des monômes sans changer le nombre de termes indépendants à chaque degré ni sous-estimer leurs relations ?** En caractéristique zéro, une suite régulière de formes dans l’idéal permet ce remplacement par un même idéal monomial à tous les degrés. Le quotient conserve ses dimensions graduées. Le nombre de générateurs de la résolution en chaque étape et chaque degré ne peut qu’augmenter dans le modèle.

**Quelles données l’idéal monomial de remplacement conserve-t-il en caractéristique zéro ?** Si l’idéal homogène contient la suite régulière prescrite, un même idéal monomial contenant les puissances correspondantes conserve la dimension du quotient en chaque degré. Ses nombres de Betti gradués majorent ceux du quotient initial.

**Comment le nombre de triples absents borne-t-il les ports à la valeur interdite ?** Pour $e$ ports sélectionnés, chacun des $\binom e3$ triples doit être absent des clauses, sinon son monôme divise celui du réglage et le rend interdit. Avec $t$ triples absents, $\binom e3>t$ exclut le réglage, sous l’hypothèse de polarité cohérente par port.

## En mots simples

Quand une équation est une somme de termes, elle peut rendre d’autres équations dépendantes sans que cela se voie dans leur écriture. Si les équations sont des monômes, on peut compter ce qui reste en regardant les exposants. Il faut pourtant choisir les monômes une seule fois pour que tous les degrés conviennent à la fois. Sous une condition de régularité, les deux manuscrits donnent ce choix. Le modèle garde le compte à chaque degré et majore aussi le nombre de relations de chaque degré à chaque étape.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — algèbre
- **Transformation** — Passer à une base de monômes ordonnés sur une algèbre à division, puis à un idéal monomial contenant les puissances prescrites.
- **Sphère d’accueil** — algèbre
- **Outil** — Les monômes en des formes linéaires commutantes donnent la base qui permet de transporter la résolution. — ancrage : « Sur une extension de corps, elle produit des formes linéaires commutantes dont les monômes ordonnés forment une base de toute l’algèbre polynomiale à coefficients dans une algèbre à division. »
- **Hypothèse qui rend l’outil applicable** — Le corps est de caractéristique zéro et l’idéal homogène contient une suite régulière des degrés prescrits. — ancrage : « Soit un corps $F$ de caractéristique zéro et $S=F[x_1,\ldots,x_n]$, avec les variables de degré un. Supposons que l’idéal homogène $I$ contienne une suite régulière de $c$ formes, avec $1\le c\le n$ et $2\le a_1\le\cdots\le a_c$ pour leurs degrés. »
- **Forme d’obstacle levé** — Le même modèle devait convenir simultanément à tous les degrés et majorer les relations. — ancrage : « Si l’idéal homogène contient la suite régulière prescrite, un même idéal monomial contenant les puissances correspondantes conserve la dimension du quotient en chaque degré. Ses nombres de Betti gradués majorent ceux du quotient initial. »
- **Ce que l’outil ne donne pas** — La comparaison des invariants ne mesure pas le coût de leur calcul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

Lorsqu’on impose des équations polynomiales homogènes, combien de polynômes de chaque degré restent linéairement indépendants modulo ces équations ? Ces dimensions forment la **fonction de Hilbert**. Elles sont particulièrement simples à interpréter lorsque les équations sont des monômes. Il suffit alors de compter, à chaque degré, les monômes qu’aucun des générateurs de l’idéal ne divise. Les deux manuscrits expliquent quand on peut remplacer les équations par un tel modèle. [M2, p. 3–4, théorème 1.1 et corollaires 1.2–1.3]

**M2 établit la conservation des dimensions.** Soit un corps $F$ de caractéristique zéro et $S=F[x_1,\ldots,x_n]$, avec les variables de degré un. Supposons que l’idéal homogène $I$ contienne une suite régulière de $c$ formes, avec $1\le c\le n$ et $2\le a_1\le\cdots\le a_c$ pour leurs degrés. La régularité signifie que multiplier par chaque forme est injectif après quotient par les précédentes. Il existe **un même** idéal monomial $J$ contenant $P=(x_1^{a_1},\ldots,x_c^{a_c})$ tel que $S/I$ et $S/J$ aient la même dimension en tout degré $d\ge0$. Hors de $P$, on peut prendre en degré $d$ les $\dim_F I_d-\dim_F P_d$ plus grands monômes dans l’ordre lexicographique $x_1>\cdots>x_n$. C’est le modèle *lex-plus-powers*. La construction centrale traite d’abord $c=n$ sur les complexes. Sur une extension de corps, elle produit des formes linéaires commutantes dont les monômes ordonnés forment une base de toute l’algèbre polynomiale à coefficients dans une algèbre à division. La conclusion sur les dimensions s’étend ensuite à la portée indiquée. [M2, p. 3, théorème 1.1 et p. 4, corollaires 1.2–1.3] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf)

**M1 borne aussi les relations.** Les nombres de Betti gradués comptent les générateurs d’une résolution libre minimale selon leur étape $p$ et leur degré $j$. Ils décrivent notamment les équations minimales, puis les relations entre ces équations. Sous les mêmes hypothèses, le même $J$ vérifie $\beta^S_{p,j}(S/I)\le\beta^S_{p,j}(S/J)$ pour tout $p\ge0$ et tout entier $j$. Les degrés et le nombre des générateurs supplémentaires de $I$ sont libres. Dans le cas de longueur pleine sur les complexes, la base de M2 sert à transférer une résolution minimale en multipliant tous ses nombres de Betti par le même facteur. La comparaison avec un idéal monomial puis avec le modèle lexicographique donne le sens de l’inégalité. Le résultat porte sur des invariants algébriques et ne chiffre pas le coût de leur calcul en fonction de la description de $I$. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, § 1.2 et p. 8, lemme 4.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Artinian-Lex-Plus-Powers-Betti-Theorem-September-23-2026/paper.pdf)

## Un critère d’arrêt pour les triples du cycle 35

**Fait du laboratoire.** Sur le cercle de seize lampes, trois lampes consécutives ne peuvent avoir la même valeur, y compris à la jonction. Huit positions impaires servent de ports. Les 56 clauses positives portant sur tous leurs triples imposent qu’au plus deux ports soient à zéro. Le rapport dénombre 205 mots circulaires. Si on retire la clause sur les positions 1, 3 et 5, le total passe à 209. [Démonstration du cycle 35, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

**Fait du manuscrit.** Dans la preuve de son corollaire de Cayley–Bacharach, M2 utilise une propriété élémentaire des idéaux monomiaux contenant tous les carrés des variables. Si un monôme de degré $e$ survit dans le quotient, il est sans carré et ses $2^e$ diviseurs survivent aussi. Un diviseur appartenant à l’idéal y entraînerait son multiple. [M2, p. 40, preuve du corollaire 9.2]

**Transfert.** Associons à chaque port $i$ une variable $z_i$, que nous sélectionnons si le port atteint la valeur interdite de son littéral. Ce codage demande une valeur interdite cohérente par port. Le produit des $z_i$ des ports ainsi sélectionnés représente leur ensemble. Prenons l’idéal engendré par les carrés et par un monôme de degré trois pour chaque support de clause distinct. Un réglage satisfait le bloc exactement lorsque son monôme survit. Si le réglage sélectionne $e\ge3$ ports, chacun de ses $\binom e3$ diviseurs de degré trois doit correspondre à un triple absent. Avec $t$ triples absents, on peut donc écarter tout $e$ tel que $\binom e3>t$.

Pour le bloc complet, $t=0$ redonne l’arrêt au troisième port. Avec le seul triple $\{1,3,5\}$ manquant, $t=1$ exclut quatre ports ou davantage. Au degré trois, seul cet ensemble précis peut survivre. Une clause déjà présente et répétée ailleurs laisse l’idéal identique. Cette déduction concerne les ports étiquetés. Le nombre de prolongements de chaque réglage dépend encore des positions sur le cercle.

**Contrôle numérique.** J’ai énuméré les $2^{16}=65\,536$ mots et éliminé ceux qui comportent un triple consécutif constant. Parmi les 2 206 restants, respectivement 1, 24 et 180 ont zéro, un ou deux ports à zéro. Exactement quatre ont pour ensemble de ports nuls $\{1,3,5\}$. On retrouve $1+24+180=205$, puis $205+4=209$.

**Verdict.** La fermeture par diviseurs employée dans M2 justifie le quota de CYC-0035 et identifie l’unique réglage de ports à recompter lorsqu’un seul triple manque. Les nombres de Betti de M1 n’interviennent pas dans ce décompte. Aucun gain de temps général pour SAT ne découle de ce contrôle.

**Portée de la lecture.** Les passages cités ont été lus dans les textes paginés. Les pages PDF 2 et 8 de M1 et 3, 4 et 40 de M2 ont aussi été confrontées à leur rendu à 200 dpi. La contre-lecture a porté sur la longueur de la suite, la caractéristique, les deux indices de Betti et la différence entre supports de clauses et mots du cercle. L’index Lean fourni ne répertorie aucun des deux titres. Le calcul fini a été reproduit localement. Les démonstrations générales n’ont fait l’objet ici ni d’une compilation Lean ni d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient ces travaux. [M1, p. 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Artinian-Lex-Plus-Powers-Betti-Theorem-September-23-2026/paper.pdf#page=21) · [M2, p. 41–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Commuting-Division-Coefficient-Forms-and-the-Artinian-Eisenbud-Green-Harris-Conjecture-September-23-2026/paper.pdf#page=41). [Liste complète des 28 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/ideaux-lexicographiques-et-puissances-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. Caviglia et M. Kummini, *Poset embeddings of Hilbert functions and Betti numbers* | 2014 | M1, réf. 5, p. 20 · Le passage du cas artinien à une suite plus courte transporte la majoration de tous les nombres de Betti. | à verser |
| G. Caviglia et D. Maclagan, *Some cases of the Eisenbud–Green–Harris conjecture* | 2008 | M1, réf. 6, p. 20 · La réduction artinienne étend la comparaison des dimensions aux suites régulières de longueur quelconque. M2, réf. 9, p. 39 · La proposition 10 étend la comparaison artinienne aux suites régulières plus courtes. | à verser |
| G. F. Clements et B. Lindström, *A generalization of a combinatorial theorem of Macaulay* | 1969 | M1, réf. 8, p. 13 · La comparaison des ombres de monômes bornés sert de point de départ aux comparaisons des tranches extrêmes. M2, réf. 13, p. 4 · Les segments lexicographiques degré par degré forment un seul idéal contenant les puissances prescrites. | à verser |
| J. Mermin et S. Murai, *The Lex-Plus-Powers Conjecture holds for pure powers* | 2011 | M1, réf. 13, p. 10 · La déformation des idéaux contenant des puissances pures conserve les dimensions et majore les nombres de Betti. | à verser |
| OpenAI, *Commuting Division-Coefficient Forms and the Artinian Eisenbud–Green–Harris Conjecture* | 2026 | M1, réf. 16, p. 4 · Le théorème compagnon fournit les formes commutantes et la base ordonnée servant au transfert de la résolution. | [[3 - Veille OpenAI Math/openai-math-200\|Famille 200]] |
| M. F. Atiyah et F. Hirzebruch, *Riemann–Roch theorems for differentiable manifolds* | 1959 | M2, réf. 4, p. 30 · L’intégralité de l’image directe topologique fournit la divisibilité nécessaire. Le cas projectif est redémontré. | à verser |
| P. Deligne, *Le déterminant de la cohomologie* | 1987 | M2, réf. 16, p. 26 · L’accouplement de déterminants décrit les facteurs de la droite qui se transporte par changement de base. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-200/README.md`](../../../fiches/openai-math-200/README.md)
