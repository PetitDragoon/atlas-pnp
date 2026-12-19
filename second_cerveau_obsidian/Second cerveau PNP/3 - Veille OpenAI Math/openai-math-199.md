---
aliases:
  - "Famille 199 · Les contre-exemples d’Auslander–Reiten et de Tachikawa"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-199/README.md"
---

# Famille 199 · Les contre-exemples d’Auslander–Reiten et de Tachikawa

Statut — Lecture des deux prépublications. Appui local à la reconstruction du mot manquant dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — algèbres d’Artin, modules projectifs, auto-extensions, torsions, marges, omission unique, construction, algébrisation, infinité de tests  
Concepts — transfert, comptage, promesse, verification
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Un module de dimension finie qui n’a aucune extension non triviale avec lui-même ni avec l’algèbre, en aucun degré positif, est-il forcément projectif ?** Non. Les deux manuscrits construisent, sur un corps de fractions rationnelles en trois indéterminées de caractéristique deux, une algèbre de dimension finie et un module non projectif qui passent tous ces tests ; dans le second, l’algèbre est même symétrique. Dans la preuve, deux torsions dont les poids sont des puissances de deux indéterminées indépendantes séparent deux classes en chaque degré multiple positif de trois.

**L’annulation de toutes les auto-extensions positives force-t-elle la projectivité sur une algèbre symétrique ?** M2 construit une algèbre symétrique de dimension finie et un module non projectif de dimension finie avec $\operatorname{Ext}^i(M,M)=0$ pour tout $i>0$. L’auto-injectivité de l’algèbre donne aussi l’annulation des extensions positives vers le module régulier.

**Comment le cardinal et la marge séparent-ils les deux déficits d’une coordonnée ?** Le déficit total $b$ est leur somme et l’écart de marge $e_i$ est leur différence. Sur les rationnels, $(b+e_i)/2$ donne le déficit de la tranche à un. Si un seul mot manque, cette valeur est son bit $i$.

## En mots simples

On dispose d’une infinité de tests, un par degré, censés reconnaître une propriété d’un objet algébrique. La question est de savoir si réussir tous les tests suffit à garantir la propriété. Pour répondre non, il faut exhiber un seul objet qui les réussit tous sans avoir la propriété, alors que vérifier les tests un par un ne finit jamais. Les constructions placent des paramètres indépendants dans les coefficients ; dans une étape clé, la séparation voulue se ramène alors, pour tous les degrés d’une même famille, au fait que deux puissances distinctes de ces paramètres ne coïncident pas. Un objet tiré du même témoin réfute ensuite plusieurs questions voisines.

## Ce qui a débloqué

- **Familles** — construction, algébrisation
- **Sphère de départ** — algèbre (algèbres d’Artin, modules de type fini)
- **Transformation** — remplacer la question universelle par la construction explicite d’un témoin sur $k=\mathbb F_2(q,H_1,H_2)$, dont les trois indéterminées sont algébriquement indépendantes.
- **Sphère d’accueil** — algèbre (algèbre homologique, résolutions totalement acycliques)
- **Outil** — l’algèbre $\Lambda$ et le module Gorenstein-projectif $Z$ de M1 ; pour M2, une résolution totalement acyclique dont la cohomologie complète à valeurs dans le module s’annule en tout degré $a\le-2$ [M2, p. 12, proposition 3.2] ; deux torsions de poids $H_1^{-m}$ et $H_2^{-m}$, de déterminant $H_1^{-m}+H_2^{-m}$ non nul [M1, p. 26, équation (8.7)]. — ancrage : « En degré $3m$, pour $m\ge1$, deux torsions donnent les images $H_1^{-m}g+j$ et $H_2^{-m}g+j$ de deux classes $g,j$. Leur différence détermine $g$, puis l’une des observations détermine $j$. En caractéristique deux, le déterminant s’écrit $H_1^{-m}+H_2^{-m}$. »
- **Hypothèse qui rend l’outil applicable** — l’indépendance algébrique des indéterminées, qui interdit $H_1^m=H_2^m$ ; pour M2, la symétrie de l’algèbre, qui entraîne l’auto-injectivité et donc l’annulation de $\operatorname{Ext}^i_A(M,A)$. — ancrage : « Il est non nul, car son annulation imposerait $H_1^m=H_2^m$ entre deux monômes distincts. »
- **Forme d’obstacle levé** — il fallait un objet qui passe une infinité de tests sans avoir la propriété visée, alors que les tests ne se vérifient qu’un par un ; des paramètres indépendants ramènent toute une famille de degrés à une seule identité. — ancrage : « Pour répondre non, il faut exhiber un seul objet qui les réussit tous sans avoir la propriété, alors que vérifier les tests un par un ne finit jamais. Les constructions placent des paramètres indépendants dans les coefficients ; dans une étape clé, la séparation voulue se ramène alors, pour tous les degrés d’une même famille, au fait que deux puissances distinctes de ces paramètres ne coïncident pas. »
- **Ce que l’outil ne donne pas** — le cas des algèbres commutatives, ouvert dans ces manuscrits ; en degré zéro, la comparaison se réduit à la somme et conserve un noyau de dimension un.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les deux manuscrits établissent

Un module projectif est un facteur direct d’un module libre. Un test classique de projectivité cherche des extensions non triviales. Au premier degré, par exemple, le groupe $\operatorname{Ext}^1_R(U,V)$ est nul lorsque toute suite exacte $0\to V\to E\to U\to0$ se scinde. La question d’Auslander et Reiten demande si, pour un module de type fini sur une algèbre d’Artin, il suffit de prendre pour cibles le module lui-même et l’algèbre, et de tester **tous** les degrés positifs. Les deux manuscrits construisent des modules qui passent ces tests tout en restant non projectifs. [M1, p. 2, introduction et théorème 1.1] [M2, p. 1, théorème 1.1]

**M1.** Sur le corps $k=\mathbb F_2(q,H_1,H_2)$ de fractions rationnelles en trois indéterminées algébriquement indépendantes, il existe une algèbre non commutative $\Lambda$ et un module gauche $Z$, tous deux de dimension finie sur $k$, tels que $Z$ est Gorenstein-projectif et non projectif, alors que $\operatorname{Ext}^i_\Lambda(Z,Z)=\operatorname{Ext}^i_\Lambda(Z,\Lambda)=0$ pour chaque entier $i\ge1$. Le quotient de $\Lambda$ par son radical est $k^8$ et la quatrième puissance du radical est non nulle. Les propriétés persistent après toute extension de $k$. Le degré $i$ parcourt les tests sur **un même témoin**. Il ne mesure pas la taille d’une entrée algorithmique. Le cas des algèbres commutatives reste ouvert dans ces manuscrits. [M1, p. 2, théorème 1.1 et commentaire] [M1, p. 27, proposition 9.2]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf)

**M2.** Sur le même corps, il existe une algèbre associative unitaire **symétrique** $A$ et un module gauche unitaire $M$ de dimension finie, non projectif, avec $\operatorname{Ext}^i_A(M,M)=0$ pour tout $i>0$. L’algèbre est elle aussi de dimension finie. La symétrie entraîne l’auto-injectivité, donc l’annulation de $\operatorname{Ext}^i_A(M,A)$ pour $i>0$. Le témoin réfute ainsi la seconde conjecture de Tachikawa et donne un autre contre-exemple à celle d’Auslander–Reiten. Le passage à l’algèbre symétrique utilise une résolution totalement acyclique dont les groupes de cohomologie complète à valeurs dans le module s’annulent aussi en tout degré $a\le-2$. Les degrés $-1$ et $0$ sont exclus de cette hypothèse. [M2, p. 1, théorème 1.1] [M2, p. 12, proposition 3.2]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf)

Pour toute extension de corps $K/k$, l’algèbre opposée des endomorphismes de $A_K\oplus M_K$ fournit également cinq réfutations, celles des conjectures classique, généralisée et forte de Nakayama, d’Auslander–Gorenstein et de Wakamatsu sur les modules basculants. Par exemple, tous les termes de la résolution injective minimale du module régulier gauche de cette algèbre sont projectifs, bien que sa dimension injective soit infinie. Le quantificateur sur $K$ suppose que ce corps contient $k$ et ses paramètres transcendants. [M2, p. 4, corollaire 1.2 et p. 5, commentaire]

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les appels aux références dans les constructions de M1 et M2 et dans les corollaires de M2. [M1, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/paper.pdf#page=29) · [M2, p. 37–39](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/paper.pdf#page=37).

La [liste complète des 19 travaux](../../../laboratoire/02_LITERATURE/openai-math-199-travaux-anterieurs.md) précise le rôle de chacun. Les emprunts décisifs figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Rainer Schulz, *Finite generation of the extension algebra Ext(M, M)* | 1995 | M1 [20], p. 3 et 11 et M2 [24], p. 14. L’exemple 7 donne l’algèbre extérieure quantique qui apparaît dans un coin de l’algèbre de départ et la syzygie dont le paramètre se décale. | à verser |
| Markus Linckelmann, *Tate duality and transfer in Hochschild cohomology* | 2013 | M1 [14], p. 16–17 et M2 [18], p. 7 et 19. La dualité stable des algèbres symétriques identifie l’action en degrés négatifs à la transposée d’une multiplication en degrés positifs. | à verser |
| Michel Broué, *Higman’s criterion revisited* | 2009 | M1 [4], p. 21. L’identité de coévaluation pour une base et sa duale de trace permet de construire le relèvement tordu. | à verser |
| Hossein Eshraghi, Rasool Hafezi, Shokrollah Salarian et Z. W. Li, *Gorenstein projective modules over triangular matrix rings* | 2014 | M1 [11], p. 8 et M2 [15], p. 30. Les foncteurs qui placent les modules en colonnes sur un anneau triangulaire interviennent dans la construction du complexe totalement acyclique. | à verser |
| OpenAI, *An explicit counterexample to the Auslander–Reiten conjecture* | 2026 | M2 [21], p. 13–14, 21 et 34. M2 reprend de M1 la table de multiplication de l’algèbre initiale, l’organisation de la filtration et l’argument d’extension du corps. Le transfert final à l’algèbre symétrique est établi dans M2. | [famille 199, M1](#ce-que-les-deux-manuscrits-établissent) |
| Christine Bessenrodt, Thorsten Holm et Alexander Zimmermann, *Generalized Reynolds ideals for non-symmetric algebras* | 2007 | M2 [2], p. 12. La proposition 3.1 donne la symétrie de l’extension triviale par le dual, reprise au lemme 3.1 pour le passage à l’algèbre symétrique. | à verser |
| Bruno J. Mueller, *The classification of algebras by dominant dimension* | 1968 | M2 [20], p. 33. Pour le générateur-cogénérateur construit, le critère du lemme 3 convertit les annulations successives d’extensions en dimension dominante infinie. | à verser |

## Deux observations pour retrouver deux composantes

**Dans la preuve.** En degré $3m$, pour $m\ge1$, deux torsions donnent les images $H_1^{-m}g+j$ et $H_2^{-m}g+j$ de deux classes $g,j$. Leur différence détermine $g$, puis l’une des observations détermine $j$. En caractéristique deux, le déterminant s’écrit $H_1^{-m}+H_2^{-m}$. Il est non nul, car son annulation imposerait $H_1^m=H_2^m$ entre deux monômes distincts. L’argument couvre même les $m$ pairs. En degré zéro la comparaison se réduit à la somme et conserve un noyau de dimension un. M2 utilise aussi les poids $H_i^{m+2}$ en degré $-3m-1$ pour $m\ge1$. [M1, p. 26, équation (8.7)] [M2, p. 30, preuve du lemme 7.1]

**Dans le laboratoire.** CYC-0013 fournit le cardinal du support projeté et la marge de chaque bit, c’est-à-dire le nombre de mots présentant un 1 moins le nombre présentant un 0. Pour un bord d’au moins quatre bits, le cycle identifie la garde d’une parité puis compare les diagrammes du support observé et du modèle candidat. S’il manque un mot, il suit un chemin de désaccord, réinsère ce mot et vérifie l’égalité exacte des supports. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche du cycle]]

**Inférence de transfert.** L’opération commune consiste à inverser deux mesures linéaires dont les coefficients séparent deux composantes. Pour le modèle candidat $T$, le support observé $R$ et un bit $i$, appelons $u_1,u_0$ les déficits d’effectif respectifs dans les tranches $i=1$ et $i=0$. Le déficit total $b=|T|-|R|$ vaut $u_1+u_0$. La différence $e_i$ entre la marge attendue et la marge observée vaut $u_1-u_0$. Sur les rationnels, les coefficients $1$ et $-1$ sont distincts. Ainsi $u_1=(b+e_i)/2$. Sous la promesse $R=T\setminus\{w\}$, on a $b=1$ et $u_1=w_i$. Toutes les coordonnées du candidat se lisent donc directement dans les comptes déjà disponibles. Appliquer cette dernière formule en caractéristique deux ferait perdre la distinction des deux lignes.

**Essai et contre-épreuve.** Sur quatre bits, la garde en dernière position impose la parité paire lorsqu’elle vaut zéro. Retirer $1010$ fait passer le cardinal de 12 à 11 et les marges de $(0,0,0,4)$ à $(-1,1,-1,5)$. Le calcul rend $(1,0,1,0)$. Une énumération locale sur des bords de 4 à 7 bits, toutes positions et polarités de garde, phases et omissions admissibles, retrouve le mot dans respectivement 192, 480, 1 152 et 2 688 cas. En revanche, remplacer aussi $0000,0110$ par $0010,0100$ conserve le cardinal et chaque marge. Le même candidat ressort alors que deux intrus subsistent. L’égalité des supports après réparation reste donc indispensable pour une entrée quelconque.

**Verdict.** La séparation par deux mesures donne une autre justification de la lecture du mot absent dans CYC-0013, une fois les comptes projetés obtenus et sous promesse d’omission unique. La construction des diagrammes peut rester exponentielle. Aucun gain de temps n’a été mesuré et cette lecture laisse ouvert le coût de décision de SAT.

**Portée des contrôles.** Lecture ciblée des textes paginés, confrontation avec la preuve locale et vérification visuelle à 200 dpi de M1 p. 2 et 26 et de M2 p. 1, 4, 12 et 30. Les calculs sur les supports ci-dessus ont été effectués par énumération. L’index officiel associe les résultats principaux aux déclarations Lean OAI.ArExplicit.Statement.main et OAI.Tachikawa.main_theorem. Seule leur inscription à l’index a été contrôlée ici. Une compilation par un tiers, un rejeu local et un audit indépendant des preuves restent hors des contrôles effectués. [Index Lean de la révision consultée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-199/README.md`](../../../fiches/openai-math-199/README.md)
