---
aliases:
  - "Famille 246 · La conjecture de Cannon et un certificat pour cinq flèches incompatibles"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-246/README.md"
---

# Famille 246 · La conjecture de Cannon et un certificat pour cinq flèches incompatibles

Statut — Prépublication de géométrie. Appui local au certificat d’incompatibilité de CYC-0023.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Cannon, groupe hyperbolique, module combinatoire, vecteurs d’incidence, glace de période deux  
Concepts — coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Comment retrouver la géométrie d’un groupe hyperbolique quand on sait seulement que son bord à l’infini a la forme d’une sphère ?** Pour un groupe hyperbolique, le manuscrit ramène la question au coût de couvrir les grands chemins du bord à des échelles de plus en plus fines. Une borne indépendante de l’échelle permet d’obtenir l’action sur l’espace hyperbolique de dimension trois.

**Quelle géométrie impose un bord homéomorphe à la sphère S² pour un groupe hyperbolique ?** Les auteurs obtiennent une action isométrique propre et cocompacte sur l’espace hyperbolique tridimensionnel avec noyau fini.

**Pourquoi les cinq lectures du témoin de CYC-0023 sont-elles toutes nécessaires ?** La coupe ne permet que quatre flèches dans le sens demandé. Pour chacune des cinq lectures, une orientation ne contredit que celle-ci, de sorte que son retrait supprime cette obstruction.

## En mots simples

De loin, les directions dans lesquelles on peut s’éloigner dessinent une sphère. Cette forme seule ne donne pas les distances. On la recouvre donc de petites cellules auxquelles on attribue des poids, de façon que tout chemin assez grand rencontre un poids total suffisant. La preuve montre que le coût de cette opération reste borné même quand les cellules deviennent très petites. Cette borne permet de retrouver la géométrie recherchée.

## La famille et son résultat

Le bord à l’infini d’un groupe hyperbolique décrit les directions dans lesquelles on peut s’éloigner indéfiniment dans son graphe de Cayley. Si ce bord a la forme topologique d’une sphère ordinaire, que peut-on dire de la géométrie du groupe ? Dans l’unique manuscrit de la famille, OpenAI présente une preuve de la conjecture de Cannon. Pour **tout** groupe hyperbolique $G$ dont le bord est homéomorphe à $S^2$, il existe une action par isométries sur l’espace hyperbolique de dimension trois. Tout compact y rencontre seulement un nombre fini de ses translatés, comptés par éléments du groupe, et les translatés d’un compact convenable couvrent tout l’espace. Le noyau de l’action est fini. L’action peut renverser l’orientation. Si $G$ est sans torsion, il est le groupe fondamental d’une variété hyperbolique fermée de dimension trois [M1, p. 2, théorème 1.1 et p. 29, corollaire 8.1]. [M1, *A Modulus Proof of Cannon’s Conjecture*, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf)

Le manuscrit couvre le bord par un nombre fini de cellules à chaque échelle $n$. Il leur attribue des poids positifs ou nuls tels que tout chemin de diamètre au moins $d_0$ rencontre des cellules de poids total au moins un. Le seuil $d_0>0$ est fixé suffisamment petit avant de faire varier $n$. Le module $M(n)$ est le minimum de la somme des carrés des poids. Pour obtenir l’action, il suffit de borner $M(n)$ uniformément en $n$. Sous l’hypothèse qu’il est non borné, les auteurs distinguent une croissance exponentielle le long d’une sous-suite et le cas restant, sous-exponentiel. La comparaison de deux agrandissements exclut la première branche. Dans la seconde, un arbre de boules porte une distribution de probabilité dont certaines paires de branches exigeraient ensemble plus de mesure que les recouvrements ne permettent. L’indice $n$ décrit ici la finesse du recouvrement. Le théorème ne spécifie ni codage d’entrée ni coût de calcul d’une action [M1, p. 3, plan de preuve, p. 6, (2.5), théorème 2.5 et proposition 2.6, p. 29, § 7].

## Ce qui a débloqué

- **Familles** — réduction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire la réalisation du groupe en un contrôle du module des chemins du bord à toutes les échelles.
- **Sphère d’accueil** — analyse
- **Outil** — Exclure les deux régimes possibles de croissance du module sous l’hypothèse qu’il n’est pas borné. — ancrage : « Sous l’hypothèse qu’il est non borné, les auteurs distinguent une croissance exponentielle le long d’une sous-suite et le cas restant, sous-exponentiel. »
- **Hypothèse qui rend l’outil applicable** — Le groupe est hyperbolique et son bord est une sphère topologique de dimension deux. — ancrage : « Pour **tout** groupe hyperbolique $G$ dont le bord est homéomorphe à $S^2$, il existe une action par isométries sur l’espace hyperbolique de dimension trois. »
- **Forme d’obstacle levé** — Obtenir un seul plafond de coût alors que la finesse des recouvrements varie. — ancrage : « Pour obtenir l’action, il suffit de borner $M(n)$ uniformément en $n$. »
- **Ce que l’outil ne donne pas** — Le théorème d’existence ne mesure pas le coût de construction de l’action.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le passage du manuscrit qui se transporte

À l’intérieur d’un rectangle, chaque chemin de gauche à droite donne un vecteur $v$ dont les coordonnées égales à un indiquent les cellules qu’il touche. Soit $P$ le point de plus petite norme dans l’enveloppe convexe de ces vecteurs. Pour chaque $v$, la minimalité donne $\langle P,v\rangle\geq\|P\|^2$. Comme chaque chemin rencontre au moins une cellule, $P$ est non nul. Les poids $P/\|P\|^2$ atteignent alors le minimum d’énergie $1/\|P\|^2$ pour les traversées gauche-droite. Le passage aux traversées haut-bas utilise ensuite une propriété supplémentaire du rectangle, l’intersection des deux traversées. L’identité de norme minimale, que le manuscrit rattache aux travaux d’Albin et Poggi-Corradini, s’applique déjà à toute famille finie non vide de vecteurs d’incidence non nuls [M1, p. 8–9, lemmes 3.2 et 3.3, preuve].

## Application au cycle 23

**Fait du laboratoire.** Dans la glace de période deux, chaque site a deux entrées et deux sorties. Une région de huit sites a huit liaisons de bord, dont exactement quatre doivent sortir. En prescrire cinq dans le même sens donne $2\binom85=112$ observations incompatibles que les filtres locaux et les six tranches du cycle laissent passer. Le bilan de cette quatrième coupe les détecte. [Démonstration de CYC-0023](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0023.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Fiche du cycle et inventaire]]

**Inférence de transfert.** Fixons une telle prescription. À chaque orientation complète du réseau, associons un vecteur de cinq bits dont les uns marquent les observations contredites. Ce sont les coordonnées qui remplacent les cellules du manuscrit. Toute orientation contredit au moins une observation, puisque la coupe n’en permet que quatre dans le sens prescrit. Réciproquement, chacun des cinq vecteurs à un seul désaccord est réalisé. Sur les liaisons 0, 4, 8, 12 et 16 prescrites sortantes, le nombre d’orientations qui contredisent seulement la lecture indiquée vaut, dans cet ordre, **49, 36, 36, 36 et 16**. Ces cinq témoins d’existence montrent que chaque lecture compte dans la contradiction.

On peut maintenant calculer le certificat du manuscrit. Chaque vecteur $x$ de l’enveloppe convexe vérifie $\sum_i x_i\geq1$, donc $\|x\|^2\geq1/5$ par Cauchy-Schwarz. La moyenne des cinq vecteurs à un seul désaccord atteint cette borne. Ainsi $P=(1/5,1/5,1/5,1/5,1/5)$ et les poids optimaux sont $(1,1,1,1,1)$, d’énergie **5**. Leur somme sur les désaccords vaut toujours au moins un. L’admissibilité se vérifie par le bilan de la coupe et l’optimalité par les cinq orientations témoins, une pour chaque désaccord isolé. L’argument suppose la coupe ou les configurations déjà disponibles. Il ne découvre pas la quatrième coupe et n’abaisse pas le coût du filtre du cycle.

**Verdict.** Le calcul de norme minimale du lemme 3.3 fournit un certificat pondéré optimal et explique pourquoi chacune des cinq lectures est indispensable sur les 112 témoins de CYC-0023. La réalisation géométrique des groupes et la question P contre NP restent hors de la portée de cette application.

**Contrôles et portée.** Lecture ciblée du texte paginé de M1, notamment des énoncés, de la preuve du lemme 3.3 et de la conclusion. Les pages PDF 2, 6, 9 et 29 ont aussi été rendues et lues à 200 dpi. La contre-lecture a porté sur le noyau fini, le rôle de la torsion, la dépendance en échelle et la distinction entre norme carrée et énergie réciproque. Avec l’énumérateur du laboratoire, les 2 970 orientations complètes de période deux ont été confrontées aux 112 prescriptions. Chacune exclut le vecteur nul, réalise les cinq désaccords isolés et passe du verdict accepté au verdict rejeté quand on ajoute la quatrième coupe. La recherche du titre et du chemin dans l’index Lean fourni n’a livré aucune entrée pour M1. Aucune compilation locale ni relecture indépendante de cette fiche. [Programme d’énumération et de contrôle des filtres](../../../experiences/seuil_glace_periode_deux.py)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Modulus-Proof-of-Cannons-Conjecture-September-23-2026/paper.pdf#page=30)

[Liste complète des 16 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-246-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. Ahlfors, L. Bers, *[Riemann’s mapping theorem for variable metrics](<https://doi.org/10.2307/1970141>)* | 1960 | M1 [2] · La composition presque partout et le théorème mesurable permettent de redresser la structure conforme invariante (p. 7). | à verser |
| N. Albin, P. Poggi-Corradini, *[Minimal subfamilies and the probabilistic interpretation for modulus on graphs](<https://doi.org/10.1007/s41478-016-0002-9>)* | 2016 | M1 [3] · Le théorème 5.1 donne l’identité de norme minimale pour les vecteurs d’incidence des traversées, redémontrée au lemme 3.3. | à verser |
| M. Bonk, B. Kleiner, *[Quasisymmetric parametrizations of two-dimensional metric spheres](<https://doi.org/10.1007/s00222-002-0233-z>)* | 2002 | M1 [6] · Le théorème 10.4 est l’entrée d’uniformisation dont dérive le critère utilisé au théorème 2.5. | à verser |
| M. Bourdon, B. Kleiner, *[Combinatorial modulus, the combinatorial Loewner property, and Coxeter groups](<https://doi.org/10.4171/GGD/177>)* | 2013 | M1 [8] · Le corollaire 3.5 transforme la borne uniforme du module en paramétrisation de la sphère du bord (p. 6). | à verser |
| J. W. Cannon, W. J. Floyd, W. R. Parry, *[Squaring rectangles: the finite Riemann mapping theorem](<https://personal.math.vt.edu/floyd/research/papers/mageps.pdf>)* | 1994 | M1 [11] · Les vecteurs de traversée et les coupes transverses donnent la dualité des poids dans le rectangle (p. 9). | à verser |
| P. Tukia, *[On two-dimensional quasiconformal groups](<https://doi.org/10.5186/aasfm.1980.0530>)* | 1980 | M1 [24] · Le centre circonscrit des orbites de structures conformes fournit la structure mesurable invariante (p. 7). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-246/README.md`](../../../fiches/openai-math-246/README.md)
