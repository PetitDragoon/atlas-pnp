---
aliases:
  - "Famille 326 · Lire un mot manquant dans les coefficients de premier ordre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-326/README.md"
---

# Famille 326 · Lire un mot manquant dans les coefficients de premier ordre

Statut — Appui local à la reconstruction du cycle 13 sous la promesse d’une omission unique.
Relevé — 2026-11-28
Mots-clés — cotype, projection de Rademacher, transformée de Walsh, marges, mot manquant
Concepts — promesse, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Les bornes sur les sommes de vecteurs à signes aléatoires dans un espace et dans son dual suffisent-elles à contrôler uniformément la partie de premier ordre sur tous les cubes de signes ?** Oui si l’espace réel non nul possède la propriété d’approximation ordinaire et si les deux cotypes sont finis. Les exposants peuvent être différents. Sans l’hypothèse d’approximation, le manuscrit rappelle un contre-exemple.

**Sous quelle hypothèse le cotype fini de l’espace et de son dual caractérise-t-il la K-convexité ?** Pour un espace de Banach réel non nul ayant la propriété d’approximation ordinaire, le manuscrit établit cette équivalence. Les deux exposants de cotype peuvent différer.

**Pourquoi faut-il vérifier le support après avoir déduit le mot manquant des marges ?** Une autre table peut avoir les mêmes marges et le même cardinal tout en contenant des intrus et d’autres absences. Un mot candidat ne suffit donc pas à certifier la réparation.

## En mots simples

On change au hasard les signes d’une somme de vecteurs et on mesure sa longueur. On suppose que ces mesures contrôlent les longueurs des vecteurs de départ, aussi bien dans l’espace que dans son dual. Il faut en déduire une borne valable lorsqu’on conserve seulement les termes qui dépendent d’un seul signe. On obtient d’abord une décroissance pour des opérateurs de rang fini. Si l’identité peut être approchée sur chaque compact par de tels opérateurs, la décroissance passe à l’espace entier.

## Ce qui a débloqué

- **Familles** — spectral, approximation
- **Sphère de départ** — analyse
- **Transformation** — Passer des moments de sommes signées aux coefficients sur le cube, puis transporter une décroissance de rang fini à l’identité.
- **Sphère d’accueil** — analyse
- **Outil** — Le coefficient forcé par les identités de moments produit deux facteurs indépendants, puis une décroissance uniforme en rang fini. — ancrage : « Deux changements de coordonnées en extraient des facteurs de Walsh indépendants. Cette étape conduit à une décroissance uniforme pour les transformées d’opérateurs de rang fini sous les hypothèses de moments du théorème 4.3. »
- **Hypothèse qui rend l’outil applicable** — L’identité s’approche uniformément sur chaque compact, à toute précision positive, par des opérateurs bornés de rang fini. — ancrage : « L’approximation ordinaire permet, pour chaque compact et chaque erreur strictement positive, d’approcher l’identité sur ce compact par un opérateur linéaire borné de rang fini. »
- **Forme d’obstacle levé** — Transmettre à l’identité une décroissance obtenue pour les opérateurs de rang fini. — ancrage : « La propriété d’approximation fait passer cette décroissance à l’identité, en approchant les composés avec une application compacte. »
- **Ce que l’outil ne donne pas** — Pour le transfert aux mots binaires, les marges déterminent une omission unique sous promesse. Hors de ce cadre, on doit encore vérifier que le support réparé est le bon.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Que disent des vecteurs les sommes que l’on obtient en donnant au hasard un signe à chacun d’eux ? Le **cotype fini** exprime que, pour un exposant fini $q\ge 2$, la norme $\ell_q$ de la liste des longueurs des vecteurs est majorée par une constante fois la moyenne quadratique de la longueur de leur somme signée. La même constante doit convenir à toutes les listes finies, de toute longueur. La **K-convexité** demande, sur tous les cubes de signes de dimension $s\ge1$, une borne commune pour la norme de la projection qui ne conserve que les coefficients de premier ordre. [M1, p. 1, définitions]

**M1, unique manuscrit de la famille.** Pour tout espace de Banach réel non nul $X$ ayant la propriété d’approximation ordinaire, $X$ est K-convexe si et seulement si $X$ et son dual continu $X^*$ ont des cotypes finis. Les deux exposants peuvent différer. L’approximation ordinaire permet, pour chaque compact et chaque erreur strictement positive, d’approcher l’identité sur ce compact par un opérateur linéaire borné de rang fini. Le sens qui part de la K-convexité vaut même sans cette hypothèse. Pour la réciproque, le manuscrit rappelle un contre-exemple quand on l’omet. À exposants et constantes de cotype fixés, le corollaire 1.2 borne uniformément la constante de K-convexité et en déduit une comparaison de nombres de recouvrement de corps convexes symétriques et de leurs polaires. [M1, p. 2, théorème 1.1 et corollaire 1.2, puis p. 3, §1.1] [Manuscrit original, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-cotype-cotype-conjecture-under-the-approximation-property-September-23-2026/paper.pdf)

Dans la preuve, des identités de moments sur les lignes et les colonnes d’une matrice de signes, assorties de bornes de taille, forcent un coefficient de Fourier dont l’indice binaire a rang au moins deux. Deux changements de coordonnées en extraient des facteurs de Walsh indépendants. Cette étape conduit à une décroissance uniforme pour les transformées d’opérateurs de rang fini sous les hypothèses de moments du théorème 4.3. La propriété d’approximation fait passer cette décroissance à l’identité, en approchant les composés avec une application compacte. Les approximants de l’identité peuvent avoir des normes sans borne commune. Le corollaire 6.1 applique ensuite la caractérisation aux paires de Grothendieck dont le second espace est de dimension infinie et possède la propriété d’approximation. [M1, p. 8, lemme 3.1, p. 14, étape 5 et théorème 4.3, p. 18, preuve du théorème 1.1, p. 19, corollaire 6.1]

## Ce que le cycle 13 calcule

Le détecteur projette les clauses sur $k$ bits visibles et obtient leur support $R$. Il dispose des marges exactes $d_i(R)$, le nombre de mots acceptés dont le bit $i$ vaut un moins le nombre dont ce bit vaut zéro. Il essaie des modèles $T$ où une valeur de garde impose une parité et l’autre laisse les données libres. Pour chaque candidat, il cherche un désaccord dans les diagrammes, répare le mot éventuel et vérifie l’égalité complète avec $T$. Des prolongements privés multiples d’un même mot visible comptent une fois. [Démonstration du cycle 13](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Témoin historique et mesures]]

## Transfert et contre-épreuve

**Inférence.** Prenons le coefficient de premier ordre utilisé dans la projection de M1 sur le cube scalaire, avec le signe $2x_i-1$ pour le bit $x_i$. Pour l’indicatrice d’un support $S$, ce coefficient vaut $2^{-k}d_i(S)$, puisque l’espérance porte sur les $2^k$ mots équiprobables. Supposons que, pour le modèle candidat $T$, le support soit exactement $R=T\setminus\{z\}$. La différence des indicatrices est l’indicatrice d’un point. Dans chaque coordonnée on lit donc

$$
d_i(T)-d_i(R)=2z_i-1,\qquad
z_i=\frac{1+d_i(T)-d_i(R)}{2}.
$$

Ces $k$ soustractions retrouvent directement le mot à proposer à la réparation, une fois les marges obtenues. Si plusieurs modèles sont essayés, chacun garde son contrôle d’égalité après réparation. La formule utilise la définition de la projection [M1, p. 1]. Elle ne requiert aucune borne de cotype. Le coût de la projection préalable des clauses demeure celui du cycle 13 et aucun gain de temps global n’a été mesuré.

**Contrôle fini.** Sur trois données et une garde en dernière position, imposons la parité paire quand la garde vaut zéro. Le support complet a 12 mots et ses marges sont $(0,0,0,4)$. En retirant $0000$, il reste 11 mots de marges $(1,1,1,5)$. Les quatre différences valent $-1$, d’où $0000$. Une énumération a retrouvé chaque omission pour les 16 choix de garde, de valeur activante et de phase à quatre bits, soit $16\times12=192$ cas. Pour éprouver la réciproque, retirons encore $0110,1010$ et ajoutons $0010,1110$. L’énumération donne les mêmes marges et le même cardinal 11. Rétablir $0000$ laisse alors deux intrus et deux absences. L’égalité des supports après réparation est donc indispensable hors promesse.

**Verdict.** Les coefficients de premier ordre rendent explicite le décodage d’une omission unique à partir des comptes déjà disponibles au cycle 13. La caractérisation des espaces de Banach n’établit aucune borne sur la taille des diagrammes du détecteur.

**Portée des vérifications.** Lecture du texte paginé de M1, contrôle sur les images des pages PDF 1, 2 et 14 de la projection, des quantificateurs, du rang binaire et du sens de la décroissance, confrontation au raisonnement du cycle 13 et calcul fini ci-dessus. L’index officiel signale la déclaration Lean `OAI.Cotype.mainTarget_proved` dans `OAI/Analysis/Cotype/Main.lean`. La présente lecture n’a vérifié ni journal de compilation externe ni compilation locale. La contre-lecture a été faite par le même lecteur et le cycle conserve son statut. [Fichier Lean indiqué par l’index](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Analysis/Cotype/Main.lean)

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-cotype-cotype-conjecture-under-the-approximation-property-September-23-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Artstein, V. Milman, S. J. Szarek, N. Tomczak-Jaegermann, *On convexified packing and entropy duality* | 2004 | [1] · Le théorème 5 donne la dualité des nombres de recouvrement dès que la constante de convexité est bornée. | à verser |
| T. Figiel et N. Tomczak-Jaegermann, *Projections onto Hilbertian subspaces of Banach spaces* | 1979 | [5] · Le corollaire 6.1 emploie les sous-espaces euclidiens uniformément complémentés. | à verser |
| R. Gupta, G. Misra, S. K. Ray, *On a variant of the Grothendieck inequality and estimates on tensor product norms* | 2025 | [6] · Le théorème 1.3 donne les cotypes finis de la paire. Le corollaire 4.8 fournit la déduction par les sous-espaces euclidiens complémentés. | à verser |
| B. Maurey et G. Pisier, *Séries de variables aléatoires vectorielles indépendantes et propriétés géométriques des espaces de Banach* | 1976 | [7] · La caractérisation (1.1) relie le type non trivial à l’absence de copies uniformes des espaces de sommes absolues. | à verser |
| E. Milman, *A remark on two duality relations* | 2007 | [8] · Le corollaire 1.2 applique la forme du théorème de dualité exprimée par les nombres de recouvrement. | à verser |
| G. Pisier, *Semi-groupes holomorphes et K-convexité* | 1981 | [10] · La définition 1.1 et le théorème 1.5 relient la projection sur le cube à la caractérisation par le type. | à verser |
| G. Pisier, *Holomorphic semi-groups and the geometry of Banach spaces* | 1982 | [12] · L’équivalence classique entre convexité de la projection et type non trivial intervient dans (1.1). | à verser |
| G. Pisier, *Counterexamples to a conjecture of Grothendieck* | 1983 | [13] · Le théorème 3.2 et la remarque 3.6 fournissent le contre-exemple à la réciproque sans propriété d’approximation. | à verser |
| G. Pisier, *Finite rank projections on Banach spaces and a conjecture of Grothendieck* | 1984 | [14] · Le théorème 4 donne la formulation des projections euclidiennes utilisée dans la preuve du corollaire 6.1. | à verser |
| G. Pisier, *Martingales in Banach Spaces (in connection with Type and Cotype)* | 2011 | [15] · Les théorèmes 4.40(i) et 8.1 donnent la caractérisation par le type et la comparaison de moments reprise dans la preuve. | à verser |

Pour M1 [6], la bibliographie écrit « On variants of ». Le titre du tableau suit la notice de la version citée, « On a variant of ».

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-326/README.md`](../../../fiches/openai-math-326/README.md)
