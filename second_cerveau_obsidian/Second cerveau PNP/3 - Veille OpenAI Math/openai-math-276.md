---
aliases:
  - "Famille 276 · Combien de bits peut transmettre un qubit qui se relaxe ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-276/README.md"
---

# Famille 276 · Combien de bits peut transmettre un qubit qui se relaxe ?

Statut — Appui local à CYC-0009 pour l’annulation de parités par un masque affine  
Relevé — 2026-11-28  
Mots-clés — canal quantique, capacité classique, entropie, moyenne sur les signes, masque affine  
Concepts — borne, affine, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment déterminer le meilleur débit d’un canal bruité si plusieurs signaux envoyés ensemble peuvent être intriqués ?** On sépare un qubit du reste et on minore l’entropie de sortie en gardant sa population. En répétant l’estimation, on obtient une borne atteinte par des produits de deux signaux purs de phases opposées.

**Combien d’états purs suffisent à réaliser l’optimum à un usage du canal d’amortissement généralisé ?** Pour un qubit et tous les paramètres d’amortissement et d’occupation thermique, un ensemble binaire d’états purs suffit. Les produits de cet ensemble atteignent aussi la capacité aux longueurs supérieures.

**Pourquoi le masque affine de CYC-0009 décorrèle-t-il les signes en deux adresses distinctes ?** Le produit des deux signes contient le caractère d’une pente uniforme évaluée en la somme non nulle des deux adresses. Sa moyenne est donc nulle.

## En mots simples

Un signal élémentaire perd une partie de son excitation en interagissant avec son milieu. En envoyant plusieurs signaux ensemble, on pourrait espérer utiliser leurs liens pour transmettre davantage. On isole une position à la fois et on garde la probabilité d’excitation de cette position dans la borne sur le désordre de la sortie. Deux signaux de phases opposées, choisis indépendamment à chaque envoi, atteignent la borne à toutes les longueurs.

## Ce qui a débloqué

- **Familles** — décomposition, optimisation
- **Sphère de départ** — information
- **Transformation** — Ramener l’optimisation sur un bloc intriqué à des bornes d’entropie qui gardent la population de chaque position.
- **Sphère d’accueil** — analyse
- **Outil** — Séparation répétée d’un qubit et du reste, avec conservation du paramètre d’occupation local. — ancrage : « En séparant ensuite un qubit du reste, puis en répétant l’inégalité, les auteurs obtiennent une borne qui garde la population de chaque site. »
- **Hypothèse qui rend l’outil applicable** — Chaque usage subit indépendamment le même bruit, sans ressource partagée préalable ni retour. — ancrage : « Le canal agit indépendamment à chaque usage, sans intrication prépartagée ni retour d’information. »
- **Forme d’obstacle levé** — Borner ce que pourraient gagner des signaux corrélés entre les positions du bloc. — ancrage : « La difficulté est de majorer aussi ce que pourraient gagner des signaux intriqués. »
- **Ce que l’outil ne donne pas** — Pour un canal partenaire arbitraire, sa contribution additive au débit reste définie par une optimisation sur les blocs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Lorsqu’un qubit interagit avec un milieu thermique, sa probabilité d’être excité se rapproche d’une valeur d’équilibre et sa cohérence diminue. Combien de bits classiques peut-on transmettre par usage de ce canal avec une erreur moyenne qui tend vers zéro ? L’émetteur peut préparer un signal commun à tout un bloc et le destinataire peut mesurer toutes les sorties ensemble. Le canal agit indépendamment à chaque usage, sans intrication prépartagée ni retour d’information. M1, seul manuscrit de la famille, établit qu’une paire de signaux suffit à atteindre l’optimum de Holevo à toute longueur de bloc. [M1, p. 3, théorème 1.1] · [Manuscrit du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Classical-capacity-and-entropy-inequalities-for-generalized-amplitude-damping-September-24-2026/paper.pdf)

Pour toute intensité d’amortissement $\gamma\in[0,1]$, toute population d’équilibre $\nu\in[0,1]$ et tout entier $n\ge1$, les entrées autorisées du bloc comprennent tous les états sur un espace de dimension $2^n$. Écrivons $A=A_{\gamma,\nu}$. L’information de Holevo optimale $\chi$ du bloc vaut $nC(A)$, où le débit $C$ en bits par usage est

$$
C(A)=\chi(A)=\frac{1}{\ln 2}\max_{0\le p\le1}
\left[h((1-\gamma)p+\gamma\nu)-g\!\left(\gamma\nu(1-\nu)+\gamma(1-\gamma)(p-\nu)^2\right)\right].
$$

Ici $p$ est la probabilité d’excitation du signal pur, $h(t)=-t\ln t-(1-t)\ln(1-t)$ avec $0\ln 0=0$, et $g(u)=h((1+\sqrt{1-4u})/2)$ est l’entropie d’un qubit de déterminant $u$. Pour tout $p$ maximisant cette expression, les produits indépendants des deux états équiprobables $\sqrt{1-p}\,|0\rangle\pm\sqrt p\,|1\rangle$ atteignent $\chi(A^{\otimes n})$. Les phases opposées annulent le terme hors diagonale dans l’état moyen. La formule rend un bit à $\gamma=0$ et zéro à $\gamma=1$, où tous les signaux donnent la même sortie. [M1, p. 2, équations (1.1)–(1.3), p. 3, théorème 1.1, p. 14, preuve, et p. 17, cas limites]

La difficulté est de majorer aussi ce que pourraient gagner des signaux intriqués. M1 écrit un état thermique en blocs comme un mélange de deux états dont les factorisations présentent chacune un bloc nul. Les deux ont le même terme scalaire $g(u)$ dans leur minorant d’entropie. La concavité préserve ce terme après mélange. En séparant ensuite un qubit du reste, puis en répétant l’inégalité, les auteurs obtiennent une borne qui garde la population de chaque site. Ils prouvent aussi que $\chi$, l’entropie minimale de sortie et $C$ sont chacune additives pour $A\otimes N$ avec tout canal $N$ complètement positif et préservant la trace, entre espaces complexes de dimensions finies non nulles. La capacité du partenaire garde sa propre régularisation. [M1, p. 10, théorème 3.1, p. 12, lemme 4.2, p. 13, proposition 4.3, et p. 3–4, corollaire 1.2]

## Le passage au masque affine

**Fait du manuscrit.** Dans la preuve d’une inégalité d’entropie, M1 conjugue deux matrices par la même matrice diagonale de signes $D_\varepsilon$. Le coefficient $(i,j)$ d’une matrice $B$ devient $\varepsilon_i\varepsilon_j B_{ij}$. Pour des signes indépendants et uniformes, cette moyenne vaut $B_{ii}$ sur la diagonale et zéro ailleurs. La convexité conjointe permet alors de remplacer les deux matrices par leurs diagonales dans un minorant de la fonction de log-déterminants. [M1, p. 8, §2.4, entre (2.10) et (2.11)]

**Fait du laboratoire.** CYC-0009 ajoute à une table booléenne un masque affine uniforme $H(x)=a\cdot x+b$ sur $\mathbb F_2^d$, indépendant de la table. Les agents déterminent quelles parités d’adresses deviennent équitables et lesquelles gardent leur biais. À 44 entrées et pour le budget intérieur d’une porte, ils obtiennent un test à sept XOR d’avantage $1/2$. [Rapport de CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md) · [Calcul de l’agent A](../../../laboratoire/03_EXPLORATION/TEAM_A/CYC-0009.md)

**Inférence de transfert.** On peut reprendre l’opération de M1 en étiquetant les coordonnées par les adresses $x$ et en y plaçant le signe $\varepsilon_x=(-1)^{H(x)}$. À deux adresses distinctes, la moyenne de $\varepsilon_x\varepsilon_y$ vaut encore zéro, puisque la pente uniforme $a$ rencontre le vecteur non nul $x+y$. Pour un ensemble d’adresses $S$, le multiplicateur moyen de sa parité, écrite en signes, devient

$$
\mathbb E_{a,b}\prod_{x\in S}\varepsilon_x
=\mathbb E_{a,b}(-1)^{\,a\cdot(\bigoplus_{x\in S}x)+b|S|}
=\begin{cases}
1 & \text{si } |S|\text{ est pair et }\bigoplus_{x\in S}x=0,\\
0 & \text{sinon.}
\end{cases}
$$

Un coefficient nul signifie que la parité masquée est équitable même après fixation de la table. Un coefficient égal à un signifie que le masque n’en change jamais la valeur. Ce calcul retrouve la règle de l’agent A et explique exactement pourquoi le masque s’annule sur le cube de huit adresses utilisé par le test. L’autre ingrédient du témoin à 44 entrées, la parité paire de toute table réalisable avec une seule porte sur ce cube, vient du cycle.

**Contre-épreuve.** Sur les huit adresses de $\mathbb F_2^3$, l’énumération des 16 masques et des 256 supports donne 240 coefficients nuls et 16 égaux à un. Toutes les paires distinctes donnent zéro. Le plan $\{000,001,010,011\}$ donne un pour chacun des 16 masques, alors que quatre signes indépendants auraient un produit de moyenne nulle. Le passage des signes indépendants de M1 aux signes affines exige donc de recalculer les produits d’ordre supérieur. La loi des fonctions sous le budget de portes reste nécessaire pour estimer le biais sur les supports conservés.

**Verdict.** La moyenne sur les signes de M1 donne une seconde lecture algébrique de l’étape de masquage de CYC-0009. L’avantage des circuits généraux à des longueurs arbitrairement grandes reste ouvert.

## Contrôles et portée

Lecture du texte paginé de M1, pages PDF 1 à 20, et contrôle visuel à 200 dpi des pages 3, 8 et 10. La contre-lecture a porté sur le sens de la borne de convexité, la liberté des signaux intriqués, les unités et la différence entre l’optimum du bloc et le débit asymptotique. Le calcul des 256 coefficients a été refait par énumération entière. L’index officiel nomme la déclaration Lean `OAI.GAD.main` dans `OAI/InformationTheory/AmplitudeDamping/Main.lean`. La lecture de cette entrée ne vérifie ni la portée exacte de la déclaration ni une compilation par un tiers. Aucune compilation locale ni aucun audit indépendant de cette fiche n’ont été réalisés. [Index officiel à la révision du manuscrit](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du [manuscrit, p. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Classical-capacity-and-entropy-inequalities-for-generalized-amplitude-damping-September-24-2026/paper.pdf#page=19) et les passages de preuve indiqués pour chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| F. Hiai, *Concavity of certain matrix trace and norm functions. II* | 2016 | Convexité conjointe de la fonction de log-déterminants utilisée pour la moyenne sur les signes. M1, p. 6 (réf. 9). | à verser |
| A. S. Holevo, *The capacity of the quantum channel with general signal states* | 1998 | Codage de signaux mixtes en traitant chaque bloc comme une lettre. M1, p. 3 (réf. 10). | à verser |
| B. Schumacher et M. D. Westmoreland, *Sending classical information via noisy quantum channels* | 1997 | Théorème de codage qui relie l’optimum d’information sur les blocs au débit. M1, p. 3 (réf. 16). | à verser |
| Z. Tang, C. Zhu, G. Bai et X. Wang, *Classical capacity and entanglement cost of the amplitude damping channel* | 2026 | Argument de contraction par blocs et estimation d’entropie adaptés au bruit thermique. M1, p. 5–6, 11 (réf. 18). | à verser |
| W. K. Wootters, *Entanglement of formation of an arbitrary state of two qubits* | 1998 | Monotonie et convexité de l’entropie exprimée en fonction de la concurrence. M1, p. 9 (réf. 19). | à verser |
| V. Giovannetti et R. Fazio, *Information-capacity description of spin-chain correlations* | 2005 | Identifie la formule scalaire et la paire de signaux au bord correspondant à l’amortissement ordinaire. M1, p. 17 (réf. 6). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-276/README.md`](../../../fiches/openai-math-276/README.md)
