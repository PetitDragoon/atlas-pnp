---
aliases:
  - "Famille 182 · Écarts polynomiaux et reconstruction d’un mot manquant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-182/README.md"
---

# Famille 182 · Écarts polynomiaux et reconstruction d’un mot manquant

Statut — Appui local à la reconstruction sous promesse de CYC-0013, contrôlé sur le bloc à quatre ports.  
Relevé — 2026-11-28  
Mots-clés — différences de carrés, polynôme intersectif, arguments premiers, orthogonalité des caractères, marges, mot manquant  
Concepts — borne, asymptotique, comptage, promesse, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Combien d’entiers peut-on garder dans un intervalle si aucune différence entre deux d’entre eux ne doit être un carré non nul ?** La proportion qu’on peut garder décroît au moins comme une puissance inverse de la longueur de l’intervalle. La famille obtient aussi une borne en puissance pour des écarts donnés par un polynôme de degré au moins deux à coefficient dominant positif. La condition sur ses racines dépend de l’autorisation de tous les arguments entiers positifs ou des seuls arguments premiers.

**Qu’ajoute la restriction aux arguments premiers dans le théorème sur les différences polynomiales ?** Le polynôme doit avoir, pour chaque module $q$, une racine modulo $q$ première à $q$. Pour les arguments entiers positifs, l’intersectivité demande simplement une racine modulo chaque $q$.

**Comment la projection sur un bit identifie-t-elle une omission unique ?** Pour un support attendu $T$ et un support observé $R=T\setminus\{z\}$, la différence des marges vérifie $d_i(T)-d_i(R)=2z_i-1$. Les signes rendent le mot en un passage dès que les marges sont disponibles. Vérifier la promesse exige encore une comparaison des supports.

## En mots simples

On veut remplir une partie d’un intervalle en évitant certaines distances entre les nombres retenus. Pour les distances carrées, on peut regarder une suite régulièrement espacée dont le pas est lui aussi un carré. Après changement d’échelle, une distance carrée interdite reste interdite. La preuve compare ainsi l’ensemble initial à des ensembles sur des intervalles plus courts. Cette comparaison répétée borne la fraction de l’intervalle qu’on peut remplir.

## Ce qui a débloqué

- **Familles** — invariants, spectral
- **Sphère de départ** — théorie des nombres
- **Transformation** — Dans M3, transformer l’évitement en annulation d’une somme pondérée et suivre une quantité positive sur des progressions plus courtes.
- **Sphère d’accueil** — analyse (analyse harmonique)
- **Outil** — Pondérer les véritables écarts carrés pour obtenir une somme nulle, puis comparer les échelles. — ancrage : « Et un poids porté par les véritables écarts carrés donne une somme nulle sur les paires ordonnées qui les évitent. L’itération combine cette annulation avec la comparaison aux intervalles plus courts. »
- **Hypothèse qui rend l’outil applicable** — Avec un pas carré, une différence carrée à petite échelle resterait un carré dans l’ensemble d’origine. — ancrage : « Sur une progression de pas $D^2$, un écart carré après changement d’échelle donnerait encore un carré dans l’ensemble initial. »
- **Forme d’obstacle levé** — Contrôler la densité de l’ensemble en faisant décroître une quantité qui en majore une puissance. — ancrage : « Sa preuve construit une quantité positive qui majore une puissance de la densité $|A|/N$. Deux faits permettent de la faire décroître. »
- **Ce que l’outil ne donne pas** — La soustraction des marges dans le transfert booléen ne certifie pas que le support observé diffère du modèle par un seul mot.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Un calcul de la preuve sur les carrés permet de relire les marges de CYC-0013 et d’y décoder le mot manquant si l’omission est unique. Le certificat du cycle exige encore la comparaison exacte des supports. Les trois bornes arithmétiques portent sur la taille d’un ensemble d’entiers et ne donnent aucun temps de résolution de SAT.

## Les trois résultats arithmétiques

On choisit des entiers dans $[N]=\{1,\ldots,N\}$. Combien peut-on en garder si deux d’entre eux ne doivent jamais être à une distance prescrite ? Le paramètre $N$ mesure la longueur de l’intervalle. Une borne $CN^{1-c}$, avec $c>0$ fixé, signifie que la fraction des entiers qu’on peut garder est au plus $CN^{-c}$. Les différences $A-A$ sont prises dans les entiers ordinaires.

**M3 — Les carrés, point de départ.** Il existe des constantes absolues $c>0$ et $C<\infty$ telles que, pour tout entier $N\ge1$ et tout $A\subseteq[N]$, si aucune différence n’est un carré $m^2$ avec $m\ge1$, alors $|A|\le CN^{1-c}$. Le manuscrit qualifie l’exposant obtenu d’extrêmement petit. Sa preuve construit une quantité positive qui majore une puissance de la densité $|A|/N$. Deux faits permettent de la faire décroître. Sur une progression de pas $D^2$, un écart carré après changement d’échelle donnerait encore un carré dans l’ensemble initial. Et un poids porté par les véritables écarts carrés donne une somme nulle sur les paires ordonnées qui les évitent. L’itération combine cette annulation avec la comparaison aux intervalles plus courts. [M3, p. 2, théorème 1.1 ; p. 4–5, § 1.2 ; p. 47, conclusion.] [Manuscrit sur les carrés](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf)

**M1 — Tous les arguments entiers positifs.** Un polynôme entier $h$ est intersectif si, pour chaque entier $q\ge1$, il existe un entier $t$ tel que $q$ divise $h(t)$. Pour tout degré $k\ge2$, il existe $0<c_k<1$ tel que, pour chaque $h$ intersectif de degré $k$ à coefficient dominant positif, il existe $C_h\ge1$ et $N_h\ge1$ vérifiant la règle suivante. Pour tout $N\ge N_h$ et tout $A\subseteq[N]$ dont les différences évitent toutes les valeurs **non nulles** de $h(1),h(2),\ldots$, on a $|A|\le C_hN^{1-c_k}$. Tous les polynômes de ce degré partagent le même exposant. Le seuil et le facteur multiplicatif peuvent dépendre de chaque coefficient. Pour reprendre l’itération de M3, le texte choisit des racines locales compatibles et forme des polynômes auxiliaires qui transportent les écarts interdits lors du passage à une progression. Une normalisation préalable des coefficients aux racines rend possible le choix de l’exposant avant celui du polynôme. [M1, p. 2, théorème 1.1 ; p. 3–4, § 1.2 ; p. 45–46, conclusion.] [Manuscrit sur les polynômes intersectifs](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/power-saving-intersective-polynomial-differences.pdf)

**M2 — Seuls les arguments premiers comptent.** On fixe $h\in\mathbb Z[x]$ de degré au moins deux, à coefficient dominant positif. Pour tout $q\ge1$, il faut pouvoir choisir une racine modulo $q$ **première à $q$**. Il existe alors $c_h>0$ et $C_h\ge1$ tels que, pour tout $N\ge1$ et tout $A\subseteq[N]$ évitant dans $A-A$ les valeurs non nulles $h(p)$ pour $p$ premier positif, on a $|A|\le C_hN^{1-c_h}$. Cette fois l’exposant peut dépendre de $h$. Par exemple, $h(x)=(x-1)^2$ a la racine inversible $1$ pour tout module. Interdire les seuls écarts $(p-1)^2$ suffit déjà pour obtenir une borne en puissance. M2 adapte le poids de M1 aux valeurs prises en des nombres premiers. Son estimation dans les progressions utilise un résultat d’un manuscrit compagnon, l’absence de zéro de toute fonction $L$ de Dirichlet dans $\operatorname{Re}s>7/8$, le pôle principal en $1$ étant permis. Cette dépendance externe est explicite. [M2, p. 1, théorème 1.1 ; p. 2–3, § 1.1 ; p. 23, théorème 5.1 et proposition 5.2.] [Manuscrit sur les arguments premiers](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/prime-argument-polynomial-differences.pdf)

## Ce que le calcul sur une fibre apporte au cycle 13

**Dans M3.** Une fibre réunit les entiers ayant les mêmes résidus sur des coordonnées choisies. En additionnant tous les caractères de ces coordonnées, les contributions extérieures à la fibre s’annulent. Le lemme 7.1 récupère ainsi un coefficient exact de l’indicatrice de $A$ restreinte à une classe de congruence. Sa condition $q(\xi)q_B\le Q$ garantit que la troncature au seuil $Q$ conserve tous les caractères nécessaires, où $q(\xi)$ est le dénominateur réduit de la fréquence restante et $q_B$ le produit des premiers fixés. [M3, p. 36, lemme 7.1, équation (7.6).]

**Dans le laboratoire.** Une fois les fils privés éliminés par projection existentielle, $R$ est l’ensemble des mots visibles qui possèdent une extension. Pour chaque bit $i$, le cycle calcule la marge $d_i(R)$, nombre de mots ayant $x_i=1$ moins nombre de mots ayant $x_i=0$. Ces marges servent à reconnaître la garde. Le détecteur construit ensuite le support de parité gardée candidat $T$, cherche un chemin de désaccord, répare le mot proposé et vérifie l’égalité des diagrammes. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche du témoin et des mesures]]

**Transfert.** Sur un bit, les deux caractères sont $1$ et $(-1)^{x_i}$. L’identité $1_{x_i=b}=(1+(-1)^{x_i+b})/2$ isole la fibre $x_i=b$ comme dans la preuve de M3. La marge est donc l’opposé de la somme du caractère non constant sur le support. Si $R=T\setminus\{z\}$, la soustraction des marges isole la contribution du seul mot retiré, ce qui donne

$$d_i(T)-d_i(R)=2z_i-1.$$

Chaque signe donne directement un bit de $z$, en $k$ soustractions et lectures de signe pour $k$ ports, une fois $T$ choisi et les marges disponibles. Cet usage du calcul sur les caractères s’établit sur le cube booléen indépendamment de l’interdiction arithmétique des carrés. Le cycle disposait déjà d’une reconstruction en $O(k)$ opérations de diagramme. La formule donne un autre moyen de proposer le témoin, sans gain asymptotique établi sur le détecteur.

**Calcul et contre-épreuve.** J’ai énuméré les affectations satisfaisant les 19 premières clauses du bloc historique, puis celles du bloc augmenté des deux clauses d’omission avec un fil privé frais. Dans l’ordre des ports $1,2,3,4$, les 12 mots de $T$ ont les marges $(0,0,0,4)$ et les 11 mots de $R$ ont les marges $(1,1,1,5)$. Les quatre différences valent $-1$, soit le mot $0000$. Le même décodage retrouve chacune des douze omissions essayées séparément. En partant de $R$, retirer aussi $0110,1010$ et introduire $0010,1110$ conserve le cardinal et les quatre marges. Le décodeur propose encore $0000$, alors que les deux mots introduits sont des intrus. La comparaison du support réparé avec $T$ reste donc nécessaire sur une entrée quelconque. La projection préalable des clauses peut coûter un espace exponentiel. [Bloc DIMACS d’origine](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Construction des deux clauses]]

## Portée des vérifications

Lecture ciblée des textes paginés et des conclusions des trois manuscrits à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Vérification visuelle à 200 ppp des pages PDF 2 et 3 de M1, 1 et 23 de M2, 2, 4 et 36 de M3. La contre-lecture a porté sur les arguments autorisés, l’ordre de choix des constantes, le facteur de troncature du lemme et la nécessité de certifier l’omission. Les calculs booléens ont été reproduits sur le petit bloc. L’index Lean fourni ne répertorie aucun des trois manuscrits. Cette lecture individuelle ne comporte ni reproduction Lean, ni vérification intégrale des preuves analytiques ou du compagnon de M2, ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages où chacun emploie les travaux. [M1, p. 47](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-intersective-polynomial-differences-with-an-exponent-depending-only-on-the-degree-October-5-2026/power-saving-intersective-polynomial-differences.pdf#page=47) · [M2, p. 41 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Power-Saving-for-Polynomial-Differences-at-Prime-Arguments-October-5-2026/prime-argument-polynomial-differences.pdf#page=41) · [M3, p. 47 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-square-difference-free-sets-September-24-2026/paper.pdf#page=47)

La [liste complète des 18 travaux](../../../laboratoire/02_LITERATURE/ecarts-polynomiaux-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jürg Fröhlich, Robert B. Israel, Elliott H. Lieb et Barry Simon, *Phase transitions and reflection positivity. I. General theory and long range lattice models* | 1978 | M3 [6], p. 18–20, M1 [FILS78], p. 23, M2 [5], p. 16. L’estimation abstraite par réflexions guide la preuve pour les lois finies. | à verser |
| Ben Green et Mehtaab Sawhney, *New bounds for the Furstenberg–Sárközy theorem* | 2025 | M3 [9], p. 23, 28 et 35. L’analyse des sommes pondérées sur les carrés et des changements d’échelle sert de point de départ au noyau signé. | à verser |
| Jason Lucier, *Intersective sets given by a polynomial* | 2006 | M1 [Luc06], p. 4, 6 et 32, M2 [12], p. 3. Les racines compatibles et les polynômes auxiliaires transportent la condition sur les différences lors du changement de progression. | à verser |
| Alex Rice, *Sárközy’s theorem for P-intersective polynomials* | 2013 | M2 [18], p. 2–3. La famille auxiliaire est employée sous sa forme qui préserve les arguments premiers. | à verser |
| OpenAI, *A power saving for square-difference-free sets* | 2026 | M1 [Ope26], p. 12–42, M2 [15], p. 15 et 18. Les lois finies, le noyau signé et l’induction à pas carré sont repris pour des valeurs polynomiales. | [[3 - Veille OpenAI Math/openai-math-182\|fiche 182, M3]] |
| OpenAI, *A power saving for intersective polynomial differences with an exponent depending only on the degree* | 2026 | M2 [14], p. 8, 15, 18, 29 et 35. Le compagnon donne la construction pour arguments entiers que M2 adapte aux classes inversibles et aux arguments premiers. | [[3 - Veille OpenAI Math/openai-math-182\|fiche 182, M1]] |
| OpenAI, *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) > 7/8* | 2026 | M2 [16], p. 23, théorème 5.1. La région sans zéro pour les fonctions de Dirichlet est l’hypothèse externe de l’estimation sur les arcs majeurs. | [[3 - Veille OpenAI Math/openai-math-003\|fiche 003, M1]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-182/README.md`](../../../fiches/openai-math-182/README.md)
