---
aliases:
  - "Famille 204 · La saturation des invariants tensoriels pour les groupes Spin pairs"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-204/README.md"
---

# Famille 204 · La saturation des invariants tensoriels pour les groupes Spin pairs

Statut — Prépublication lue, rapprochement mathématique contrôlé sur un exemple  
Relevé — 2026-11-28  
Mots-clés — groupe Spin, réseau des racines, saturation, critère de Hall, cercle signé  
Concepts — transfert, verification, decision, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Si trois poids agrandis admettent un vecteur fixe, quand les poids de départ en admettent-ils un ?** Pour les représentations considérées, il suffit que les poids soient dominants et intégraux et que leur somme initiale appartienne au réseau des racines. Un agrandissement entier qui admet un invariant suffit alors à en garantir un à l’échelle initiale.

**À quelle condition la saturation des invariants de Spin permet-elle de revenir à l’échelle un ?** Pour trois poids dominants intégraux de $\operatorname{Spin}(2n)$, $n\ge2$, leur somme initiale doit appartenir au réseau des racines. L’existence d’un invariant à une échelle entière positive entraîne alors son existence à l’échelle un. Sa multiplicité reste libre.

**Comment attester un couplage clause–bloc par un déterminant ?** On affecte une indéterminée distincte à chaque incidence. Un couplage couvrant fournit un produit dans un mineur de plein rang que les autres permutations ne peuvent annuler. Le certificat donne des blocs distincts pour construire un mot du cycle 37.

## En mots simples

Une symétrie peut fixer un vecteur après qu’on a multiplié trois poids par le même nombre. En revenant aux poids de départ, une condition de parité peut faire disparaître ce vecteur. Quand la somme initiale appartient au réseau requis, on peut construire un chemin dont les changements de direction ont des coefficients entiers. Ses segments donnent un vecteur fixe à la taille de départ. Le raisonnement ne compte pas les vecteurs indépendants ainsi obtenus.

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — algèbre
- **Transformation** — Passer des poids à une configuration géométrique réelle, puis reconstruire un invariant à partir d’un chemin entier.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Convertir la solution réelle en un chemin à changements de direction entiers. — ancrage : « La preuve passe d’une solution géométrique réelle à un chemin dont les changements de direction ont des coefficients entiers. »
- **Hypothèse qui rend l’outil applicable** — Les trois poids sont dominants et intégraux et leur somme initiale appartient au réseau des racines. — ancrage : « Pour trois poids dominants intégraux de $\operatorname{Spin}(2n)$, $n\ge2$, leur somme initiale doit appartenir au réseau des racines. »
- **Forme d’obstacle levé** — Redescendre des poids agrandis aux poids initiaux sans perdre l’existence d’un invariant. — ancrage : « L’existence à une seule échelle entière positive suffit donc à conclure à l’échelle 1. »
- **Ce que l’outil ne donne pas** — L’équivalence décide la présence d’un invariant et laisse sa multiplicité libre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Un invariant après agrandissement existe déjà à l’échelle initiale

M1 est l’unique manuscrit de la famille. Trois poids décrivent trois représentations d’un même groupe de symétries. Leur produit tensoriel peut contenir un vecteur non nul fixé par toutes ces symétries. Si on trouve un tel vecteur après avoir multiplié les trois poids par le même entier, existait-il déjà un invariant aux poids de départ ?

Pour $G=\operatorname{Spin}(2n)$, à tout rang $n\ge 2$, le manuscrit répond oui sous une condition sur **la somme initiale**. Les trois poids $\lambda,\mu,\nu$ doivent être dominants et intégraux pour le groupe, et leur somme doit appartenir au réseau des racines $Q(D_n)$, constitué des vecteurs à coordonnées entières de somme paire. Chaque poids a $n$ coordonnées et peut notamment avoir toutes ses coordonnées demi-entières non entières. Si $I(\lambda,\mu,\nu)$ désigne le sous-espace fixe du produit des trois représentations, alors, pour **tout entier** $N\ge 1$,

$$
I(\lambda,\mu,\nu)\ne 0
\quad\Longleftrightarrow\quad
I(N\lambda,N\mu,N\nu)\ne 0.
$$

L’existence à une seule échelle entière positive suffit donc à conclure à l’échelle 1. L’équivalence porte sur la présence d’un invariant. Elle laisse sa multiplicité libre. [M1, p. 1, théorème 1.1 et p. 3, §2.1, numérotation PDF]. [Manuscrit d’OpenAI, 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf)

La preuve passe d’une solution géométrique réelle à un chemin dont les changements de direction ont des coefficients entiers. Une construction sur les segments de ce chemin fournit ensuite l’invariant. Quand les trois poids se terminent tous par au moins deux zéros, les auteurs passent en rang plus petit à l’échelle $2N$, divisent par $2N$ au stade réel, puis reconstruisent le chemin à l’échelle 1. La remarque finale permet de tester la condition sur $N$. Pour $n\ge4$, trois copies du poids $2e_1$, où $e_1$ est le premier vecteur de base, admettent un invariant. En divisant par deux on obtient trois poids $e_1$ dont la somme $3e_1$ est de somme impaire, et l’invariant disparaît. [M1, p. 2, introduction, p. 31, proposition 5.1, p. 42–43, preuve et figure 2, p. 43–44, remarque 6.6.]

## Le couplage dans la preuve

Dans la réduction de rang, il faut mesurer le chevauchement inévitable de deux sous-espaces. Soit $H=F_1\supseteq\cdots\supseteq F_{s+1}=0$ une filtration d’un espace complexe de dimension finie. Pour deux sous-espaces $A,C$, posons $a_b=\dim(A\cap F_b)$, $c_b=\dim(C\cap F_b)$ et $f_b=\dim F_b$. Pour $g$ dans un ouvert de Zariski non vide du groupe des transformations inversibles préservant la filtration, le lemme donne

$$
\dim(A\cap gC)=\max\bigl(0,\max_{1\le b\le s}(a_b+c_b-f_b)\bigr).
$$

À chaque niveau, $a_b+c_b$ vecteurs demandent des coordonnées parmi $f_b$ places. La preuve cherche une coordonnée distincte pour chaque vecteur. Puisque les ensembles autorisés sont emboîtés, le critère de Hall ramène le nombre minimal de vecteurs sans place au plus grand excédent sur un niveau. Les coordonnées appariées donnent un mineur génériquement non nul. [M1, p. 40, lemme 6.4, équation (6.11) et preuve.]

## Le témoin du cycle 37

**Résultat du laboratoire.** Sur un cercle ordonné d’au moins cinq lampes, chaque fenêtre de trois lampes doit contenir les deux valeurs. Les clauses supplémentaires portent chacune sur trois positions et leurs supports sont disjoints deux à deux. Le cycle 37 découpe le cercle en blocs de deux lampes, avec un bloc de trois si la taille est impaire. Dans chaque bloc, on peut choisir entre deux orientations alternées. Toute famille de $k$ clauses touche $3k$ positions distinctes, donc au moins $k$ blocs. Hall attribue à chaque clause un bloc distinct, que l’on oriente pour satisfaire un de ses littéraux. C’est la construction du témoin de C-296. [Démonstration du cycle 37, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Registre C-296](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-296)

**Inférence de transfert.** Une clause joue le rôle d’un vecteur à placer, et les blocs qu’elle touche celui des coordonnées autorisées. En mettant une indéterminée différente sur chaque incidence clause–bloc, un couplage couvrant toutes les clauses fournit un mineur de plein rang. Son déterminant contient le produit des entrées choisies et les autres permutations donnent des monômes distincts. C’est une autre présentation du certificat d’affectation déjà construit par les agents. La formule du maximum sur les seuls niveaux exige en revanche l’emboîtement des supports.

**Contrôle sur six lampes.** Prenons les blocs $(1,2),(3,4),(5,6)$ et deux clauses positives sur $\{1,2,4\}$ et $\{3,5,6\}$. Leurs voisinages sont $\{1,2\}$ et $\{2,3\}$ en numéros de blocs. Ils se recoupent sans être emboîtés. La matrice d’incidence symbolique a pour lignes $(a,b,0)$ et $(0,c,d)$. Le mineur des colonnes 1 et 3 vaut $ad$. Il correspond au choix des lampes 1 et 5 pour satisfaire les deux clauses. Avec les blocs orientés $10|01|10$, le mot obtenu est $100110$. Ses six fenêtres cycliques sont $100,001,011,110,101,010$ et les deux lampes choisies valent 1.

**Verdict.** La preuve du lemme 6.4 éclaire et reformule le certificat de Hall de C-296. Cet appui se limite à la construction d’un témoin sous la promesse du cycle 37. Le coût du comptage exact sur tout câblage disjoint et la question P contre NP demeurent ouverts. [Bilan du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Contrôles effectués.** Lecture ciblée du texte paginé, contre-lecture des conditions de réseau, de généricité et d’échelle, puis comparaison avec les pages PDF 1, 40 et 43 rendues à 200 dpi. Un calcul local a énuméré les trois couplages couvrant les deux clauses de l’exemple et contrôlé les six fenêtres et les deux clauses du mot affiché. Aucune entrée correspondant au manuscrit n’a été trouvée dans l’index Lean fourni. Ces contrôles ont été réalisés par un seul lecteur, sans compilation Lean ni audit indépendant de la preuve complète.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui appellent ses références. [M1, p. 44](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026/Tensor-Saturation-for-Even-Spin-Groups-September-24-2026.pdf#page=44).

La [liste complète des 28 travaux](../../../laboratoire/02_LITERATURE/saturation-spin-pair-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. E. J. Brouwer, *Über Abbildung von Mannigfaltigkeiten* | 1911 | M1 [6] · Assure un point fixe pour la composition des déplacements dirigés vers l’intérieur. | à verser |
| Philip Hall, *On representatives of subsets* | 1935 | M1 [14] · Assigne des coordonnées distinctes aux vecteurs dans la filtration et détermine le défaut maximal d’appariement. | [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter\|application du critère de couplage]] |
| George Lusztig, *Semicanonical bases arising from enveloping algebras* | 2000 | M1 [29] · Donne les coordonnées de composantes de la variété préprojective utilisées pour traduire l’occurrence. | à verser |
| K. R. Parthasarathy, R. Ranga Rao, V. S. Varadarajan, *Representations of complex semi-simple Lie groups and Lie algebras* | 1967 | M1 [32] · Donne le critère de multiplicité tensorielle qui sous-tend la construction des coefficients. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-204/README.md`](../../../fiches/openai-math-204/README.md)
