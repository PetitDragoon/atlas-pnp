---
aliases:
  - "Famille 196 · Des diviseurs de zéro dans l’algèbre d’un groupe sans torsion"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-196/README.md"
---

# Famille 196 · Des diviseurs de zéro dans l’algèbre d’un groupe sans torsion

Statut — Appui local à CYC-0013 pour retrouver un mot manquant sous promesse d’une omission unique.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Kaplansky, algèbre de groupe, degrés impairs, mot manquant, parité gardée  
Concepts — comptage, promesse, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Comment deux sommes non nulles peuvent-elles avoir un produit nul quand aucun élément du groupe autre que le neutre n’est d’ordre fini ?** Sur le corps à deux éléments, un terme qui apparaît un nombre pair de fois disparaît. Les couples qui donnent un même terme se répartissent en composantes de cardinal pair. La preuve choisit des graphes dont les racines restent protégées, de sorte que les deux facteurs sont non nuls.

**Comment le produit de deux éléments non nuls de l’algèbre de groupe peut-il s’annuler ?** Dans le graphe des couples, une même lettre appliquée aux deux chemins conserve le terme du produit. Les degrés sont impairs, donc chaque composante a un nombre pair de sommets. Les contributions de chaque composante s’annulent dans $\mathbb F_2$.

**Pourquoi la parité des effectifs à un localise-t-elle le mot retiré dans le cycle 13 ?** Dans le modèle intact, retourner deux autres bits de données apparie les mots qui ont un 1 à la position examinée. Cet effectif est donc pair. Une omission unique le rend impair exactement aux positions qui valent 1 dans le mot disparu.

## En mots simples

En multipliant deux sommes, plusieurs couples peuvent produire le même terme. Avec deux valeurs possibles pour les coefficients, deux occurrences identiques s’effacent. Il faut faire disparaître tout le produit en gardant un terme dans chacun des deux facteurs. Des chemins relient les couples sans changer le terme qu’ils produisent. Chaque composante contient un nombre pair de couples, tandis que la construction protège les termes voulus dans les facteurs.

## Ce qui a débloqué

- **Familles** — combinatoire, probabilités
- **Sphère de départ** — algèbre
- **Transformation** — Répartir les termes du produit selon les composantes d’un graphe et choisir les appariements de façon à protéger les deux facteurs.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Un pas portant la même lettre dans les deux graphes conserve le terme du produit. — ancrage : « Avancer dans les deux graphes par la même lettre $t$ préserve ce terme, car $(g_xt)(h_yt)^{-1}=g_xh_y^{-1}$. »
- **Hypothèse qui rend l’outil applicable** — Tous les sommets du graphe des couples ont un nombre impair de pas communs. — ancrage : « Le nombre de pas communs est toujours impair. »
- **Forme d’obstacle levé** — Il fallait annuler le produit malgré la survie des deux facteurs. — ancrage : « M1, l’unique manuscrit de la famille, établit l’existence d’un groupe sans torsion de présentation finie $G$ et de deux éléments non nuls $\alpha,\beta$ de $\mathbb F_2[G]$ tels que $\alpha\beta=0$. »
- **Ce que l’outil ne donne pas** — La preuve d’existence laisse le choix des appariements ouvert.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Pourquoi deux facteurs non nuls peuvent donner zéro

Dans une algèbre de groupe, on multiplie des sommes finies d’éléments du groupe, puis on rassemble les termes qui donnent le même élément. Avec des coefficients dans le corps à deux éléments $\mathbb F_2$, deux occurrences identiques s’annulent. La conjecture de Kaplansky affirmait que, pour tout corps et tout groupe sans torsion, le produit de deux sommes non nulles restait non nul. Un groupe est sans torsion si seul l’élément neutre peut revenir au neutre en prenant une puissance entière strictement positive. M1, l’unique manuscrit de la famille, établit l’existence d’un groupe sans torsion de présentation finie $G$ et de deux éléments non nuls $\alpha,\beta$ de $\mathbb F_2[G]$ tels que $\alpha\beta=0$. Le groupe admet aussi un espace classifiant fini de dimension deux [M1, p. 1, théorème 1.1]. [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf)

La preuve explique l’annulation sans dresser la liste des produits égaux. Dans chacun de deux graphes étiquetés, on choisit une racine et on garde sa composante entière. Aux sommets $x$ et $y$ sont associés les éléments $g_x$ et $h_y$ lus sur des chemins depuis les racines. Le couple $(x,y)$ contribue le terme $g_xh_y^{-1}$. Avancer dans les deux graphes par la même lettre $t$ préserve ce terme, car $(g_xt)(h_yt)^{-1}=g_xh_y^{-1}$. Le nombre de pas communs est toujours impair. Dans le plan projectif d’ordre 128 utilisé pour choisir les étiquettes, les deux droites fournissent 1 ou 129 lettres communes, auxquelles s’ajoutent 0 ou 2 lettres supplémentaires. Dans chaque composante du graphe des couples, la somme des degrés vaut deux fois le nombre d’arêtes. Comme chaque degré est impair, la composante contient un nombre pair de sommets. Tous contribuent le même terme, dont le coefficient total s’annule donc modulo deux [M1, p. 2, équations (1.1) et (1.2), p. 4, équation (2.1), p. 24, §6].

Il reste à justifier que les facteurs eux-mêmes survivent et que le groupe est sans torsion. Le nombre $n$ de sommets de chaque graphe croît par multiples de $2\cdot16\,513^2$. Parmi les appariements conditionnés à avoir des cycles de longueur au moins $L=\lfloor c\log n\rfloor$, avec $c>0$ fixé suffisamment petit, la preuve exclut avec probabilité tendant vers un certains assemblages de chemins sur une sphère. La proportion tolérée de positions non appariées est fixée **avant** les bornes sur le nombre de chemins, leur longueur en unités de $L$ et le nombre de paires d’intervalles [M1, p. 7, proposition 3.1, p. 18, proposition 4.5]. Il en résulte que seule la racine contribue au neutre dans chaque facteur et que le revêtement universel de l’espace construit est contractile. Le manuscrit conclut à l’absence de torsion et démontre l’existence des appariements voulus sans en spécifier un. Le paramètre $n$ mesure la construction probabiliste [M1, p. 20, proposition 5.1, p. 23, corollaire 5.3, p. 24, §6].

## Retrouver le mot manquant de CYC-0013

**Fait du laboratoire.** Sur un bord fourni de $k\geq4$ bits, un bit de garde laisse les $k-1$ données libres dans une branche et leur impose une parité dans l’autre. Un mot visible compte une seule fois, quelle que soit la quantité de prolongements privés. L’exploration B avait proposé d’identifier une omission unique en additionnant les mots bit à bit modulo deux (XOR). Le détecteur du cycle vérifie la réparation par comparaison exacte des supports projetés. La famille 006 a déjà déduit le même décodage des comptes par coordonnée. [Exploration B](../../../laboratoire/01_PROBLEM/cycle-0013/exploration-b.md) · [Démonstration du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[3 - Veille OpenAI Math/openai-math-006|Autre dérivation dans la famille 006]]

**Inférence de transfert.** Dans M1, un déplacement conserve la valeur comptée et permet de prouver que sa multiplicité est paire. Pour une position $i$ du mot, prenons comme sommets les mots admis du modèle intact dont le bit $i$ vaut 1. Choisissons deux bits de données distincts de $i$, ce qui est toujours possible avec au moins trois données. Les retourner tous deux conserve la garde, la parité et le bit $i$. Chaque sommet a ainsi un partenaire distinct et chaque paire se rejoint dans les deux sens. C’est le cas de degré un de l’argument de M1. Le nombre de mots à 1 est donc pair à chaque position. Retirer un mot $z$ rend ce nombre impair exactement aux positions où $z_i=1$. Le lecteur des comptes peut retrouver $z$ avant de connaître la garde.

**Calcul et contre-épreuve.** Sur quatre bits, plaçons la garde en premier et imposons une parité paire lorsqu’elle vaut zéro. Parmi les douze mots admis, les effectifs à 1 sont $(8,6,6,6)$. Le retrait de $0101$ donne $(8,5,6,5)$, dont les parités restituent $0101$. Le retrait de $0000$ laisse ces quatre comptes intacts, mais le cardinal passe de douze à onze. Partons maintenant du modèle entier, retirons $0000,0101,0110$ et ajoutons les deux intrus $0001,0111$. Il reste onze mots, leur XOR vaut encore $0101$, et ce candidat est réellement absent. Le rétablir laisse pourtant deux omissions et deux intrus. L’égalité finale protège donc contre une erreur concrète. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Conditions du diagnostic du cycle]]

**Verdict.** L’annulation par composantes de cardinal pair fournit une preuve par appariement du décodage déjà identifié dans CYC-0013. Sa portée s’arrête à la localisation sous promesse, une fois les mots visibles comptés. Construire leur projection à partir des clauses reste l’étape potentiellement exponentielle.

## Contrôles effectués

Lecture du texte paginé de M1 (26 pages, bibliographie comprise), avec contrôle visuel à 200 ppp des pages PDF 1, 2, 4, 7, 18, 20, 23 et 24. La contre-lecture a porté sur l’ordre des facteurs, le comptage par composante et les quantificateurs de la construction. J’ai énuméré tous les choix de garde, de valeur active et de parité pour 4, 5 et 6 bits, chaque modèle intact puis chacune de ses omissions. Les 208, 500 et 1 176 cas ont donné le cardinal modulo deux et le XOR attendus. Ces contrôles portent sur des supports explicites. L’index Lean de la révision recense la déclaration `OAI.TorsionFreeZeroDivisors.main` dans `OAI/Algebra/GroupRing/Main.lean`. Le statut général de relecture y est `unchecked`. Aucun journal de compilation par un tiers n’a été examiné, aucune preuve Lean n’a été recompilée localement et la fiche relève d’une lecture unique. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 25–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Torsion-Free-Group-Algebra-with-Zero-Divisors-September-23-2026/paper.pdf#page=25) et les passages qui emploient ces travaux.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Vadim Yu. Bereznyuk, *Asphericity of groups defined by graphs* | 2019 | M1, réf. 1, p. 20 · La distinction entre relèvements identiques et distincts guide la chirurgie des diagrammes sphériques, démontrée ici pour les cônes. | à verser |
| Kenneth S. Brown, *Cohomology of Groups* | 1982 | M1, réf. 2, p. 23–24 · L’indépendance de la cohomologie vis-à-vis de la résolution exclut la présence d’un sous-groupe cyclique d’ordre premier. | à verser |
| Dominik Gruber, *Groups with graphical C(6) and C(7) small cancellation presentations* | 2015 | M1, réf. 8, p. 20 · L’élimination des recouvrements ayant le même relèvement est reprise dans la réduction des diagrammes, avec une preuve adaptée. | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | M1, réf. 9, p. 23 · Un revêtement universel simplement connexe et acyclique est contractile. | à verser |
| Richard J. Lipton et Robert Endre Tarjan, *A separator theorem for planar graphs* | 1979 | M1, réf. 14, p. 17 · La suppression de peu de sommets partage le graphe planaire en petites composantes pour contrôler les arrangements. | à verser |
| Yann Ollivier, *A January 2005 invitation to random groups* | 2005 | M1, réf. 17, p. 9 · Le comptage des contraintes par multiplicité organise la sélection par étapes. La probabilité conditionnelle des appariements est établie sur place. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-196/README.md`](../../../fiches/openai-math-196/README.md)
