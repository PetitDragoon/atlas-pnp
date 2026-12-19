---
aliases:
  - "Famille 207 · La trace de Bass sur les groupes discrets"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-207/README.md"
---

# Famille 207 · La trace de Bass sur les groupes discrets

Statut — Fiche de lecture ciblée, appui local à la recherche de groupes connexes de CYC-0014.

Relevé — 2026-11-28

Mots-clés — trace de Hattori–Stallings, algèbre de groupe, idempotent, marche dans un graphe, parité

Concepts — borne, recherche, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment limiter à un nombre fini de classes les contributions d’une trace quand la matrice a une infinité de coefficients ?** Pour un idempotent dont les coefficients sont absolument sommables sur un groupe discret, on conserve la trace en passant à un représentant à décroissance exponentielle. Une même boule finie rencontre alors toutes les classes susceptibles de contribuer, et chacune est formée d’éléments d’ordre fini.

**Sur quelles classes de conjugaison la trace d’un idempotent de $\ell^1(G)$ peut-elle être non nulle ?** Pour chaque matrice idempotente sur l’algèbre d’un groupe discret, sa trace est portée par un ensemble fini de classes d’éléments d’ordre fini. Une de ces classes peut elle-même contenir une infinité d’éléments.

**Comment énumérer les groupes connexes de $s$ variables privées et vérifier leur bord ?** Parcourir un arbre couvrant dans les deux sens visite l’ensemble en $2(s-1)$ pas. Depuis une racine, au plus $D^{2(s-1)}$ marches suffisent au degré privé maximal $D\ge2$. Après déduplication, on compte les voisins extérieurs dans le graphe entier.

## En mots simples

La matrice peut attribuer un poids à une infinité d’éléments du groupe. On réunit les éléments conjugués et on additionne leurs contributions. Pour savoir combien de classes peuvent subsister, éliminer chaque classe séparément ne suffit pas. On remplace la matrice en préservant ses sommes, puis on choisit un seul rayon pour toutes les classes à éliminer. Chaque classe qui subsiste doit alors rencontrer une même boule finie.

## Ce qui a débloqué

- **Familles** — transformation, approximation
- **Sphère de départ** — algèbre
- **Transformation** — Remplacer l’idempotent par un représentant à décroissance contrôlée pour obtenir une même borne de rayon.
- **Sphère d’accueil** — analyse
- **Outil** — Passer à un idempotent semblable à décroissance exponentielle en préservant les coefficients de trace. — ancrage : « La preuve remplace $e$ par un idempotent semblable à décroissance exponentielle sur un sous-groupe de type fini. Elle conserve ainsi chaque coefficient de trace. »
- **Hypothèse qui rend l’outil applicable** — Les entrées sont absolument sommables et la matrice est idempotente pour la convolution. — ancrage : « Dans $\ell^1(G)$, la somme des valeurs absolues de ces poids est finie. Soit $e$ une matrice carrée de taille $q\ge1$ à entrées dans cette algèbre, telle que $e^2=e$ pour le produit défini par convolution. »
- **Forme d’obstacle levé** — Enfermer simultanément des représentants de toutes les classes qui peuvent subsister. — ancrage : « Toutes les classes susceptibles de subsister rencontrent alors une même boule finie. »
- **Ce que l’outil ne donne pas** — L’énoncé ne précise ni représentation finie des entrées ni coût pour déterminer ce support.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

**M1 · Une trace à support fini, même avec une infinité de coefficients.** À chaque élément d’un groupe discret $G$, on peut attacher un poids complexe. Dans $\ell^1(G)$, la somme des valeurs absolues de ces poids est finie. Soit $e$ une matrice carrée de taille $q\ge1$ à entrées dans cette algèbre, telle que $e^2=e$ pour le produit défini par convolution. Pour une classe de conjugaison $C$, son coefficient de trace est $\tau_C(e)=\sum_{g\in C}\sum_{i=1}^q e_{ii}(g)$. Le théorème affirme que, pour tout $G$, tout $q$ et tout tel $e$, il existe un **ensemble fini** $F$ de classes d’éléments d’ordre fini tel que $\tau_C(e)=0$ pour chaque $C\notin F$. L’ordre fini signifie qu’une puissance positive de l’élément vaut l’identité. Une classe peut elle-même contenir une infinité d’éléments. [M1, p. 1, formule (1.1) et théorème 1.1.]

La preuve remplace $e$ par un idempotent semblable à décroissance exponentielle sur un sous-groupe de type fini. Elle conserve ainsi chaque coefficient de trace. Elle fixe ensuite un rayon commun à toutes les classes à éliminer, puis fait tendre une dimension paire vers l’infini. Toutes les classes susceptibles de subsister rencontrent alors une même boule finie. La taille $q$ est arbitraire et l’énoncé ne donne aucun encodage fini des coefficients d’entrée ni coût de calcul de $F$. M1 reprend des constructions cycliques de M2 et établit ses propres estimations pour autoriser le support infini. [M1, p. 2, §1.1, p. 4, proposition 2.2, et p. 32, formules (7.1)–(7.2).] [Manuscrit M1, 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-l1-Bass-Conjecture-for-Discrete-Groups-October-5-2026/l1-bass-conjecture.pdf)

**M2 · La version algébrique et les idempotents scalaires.** Dans $\mathbb C G$, chaque entrée a déjà un support fini. Pour tout groupe discret $G$, pour toute classe $x\in K_0(\mathbb C G)$ de modules projectifs de type fini ou de différences de tels modules, et pour tout $g$ d’ordre infini, le coefficient de sa trace sur la classe de $g$ vaut zéro. Si $G$ est sans torsion et si $R$ est un anneau commutatif intègre unitaire de caractéristique zéro, les seuls éléments de $RG$ vérifiant $e^2=e$ sont $0$ et $1$. Cette dernière assertion porte sur les éléments de l’anneau. Avec torsion, le contraste se calcule déjà pour $G=\{1,s\}$, $s^2=1$ : dans $\mathbb C G$, $(1+s)^2/4=(1+s)/2$ et chacune des deux classes reçoit le coefficient $1/2$. [M2, p. 3, théorème 1.1, exemple du groupe fini et corollaire 1.2(ii).] [Manuscrit M2, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf)

## L’étape qui se transpose au cycle 14

**Argument de M2.** Dans un graphe simple de degré maximal au plus $D$, avec $D\ge2$, fixons un sommet $v$ et une taille $s\ge1$. Il y a au plus $D^{2(s-1)}$ ensembles connexes de $s$ sommets contenant $v$. En effet, parcourir dans les deux sens chaque arête d’un arbre couvrant de l’ensemble donne une marche partant de $v$, de longueur $2(s-1)$. Ses sommets visités restituent exactement l’ensemble. Choisir une telle marche par ensemble donne l’injection. M2 emploie ce comptage pour majorer un volume de simplexes. [M2, p. 10, §3.3, argument précédant (3.5).]

**Besoin du laboratoire.** Le cycle 14 recherche dans le graphe primal des clauses des ensembles connexes de variables privées de taille au plus $k$. Deux variables sont voisines si elles figurent dans une même clause. Un candidat doit avoir exactement trois voisins extérieurs. Le détecteur vérifie alors si les clauses incidentes autorisent exactement une parité sur ces trois ports. Sa propre recherche à trois ports dispose déjà d’une borne de $O(d(k+3)^4)$ états pour $d$ variables actives, même si le degré augmente. [Preuve de CYC-0014, §1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md)

**Transfert et calcul.** On peut énumérer les marches de M2 dans le sous-graphe des privés, dédupliquer les ensembles visités de taille $s$, puis compter leurs voisins dans le graphe **entier** du bloc. Pour $d_p$ privés et une borne $D\ge2$ sur leur degré entre privés, il suffit d’examiner au plus $d_p D^{2(s-1)}$ marches à cette taille. Sur les 19 premières clauses du fichier de 74 clauses, il y a six privés, de degré maximal quatre entre eux. Pour $s=2$, la borne vaut $6\cdot4^2=96$. L’énumération donne 46 marches de longueur deux et, après filtrage sur la taille et déduplication, huit paires. Un parcours indépendant de la liste des paires adjacentes redonne les huit. Deux passent le filtre des trois ports. [DIMACS et identification du bloc](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

| Paire de privés | Ports dans l’ordre testé | Clauses incidentes | Mots prolongeables, recalculés |
|---|---|---:|---|
| 7, 8 | 1, 2, 5 | 9 | 000, 011, 101, 110 |
| 9, 10 | 3, 5, 6 | 9 | 000, 011, 101, 110 |

**Verdict.** Le parcours d’arbre de M2 fournit un contrôle concret de l’énumération de CYC-0014. Pour $D$ fixé et $k$ logarithmique en la taille du fichier, la recherche par marches reste polynomiale. La borne dépend du degré et donne ici un contrôle complémentaire sans gain de coût démontré. Le témoin renforcé du cycle conserve au moins quatre voisins extérieurs pour chaque intérieur privé admissible par connexité, ce qui bloque toujours le filtre à trois ports. Les deux théorèmes de trace ne donnent aucune décision supplémentaire sur les clauses. [Rapport et témoin de CYC-0014](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md)

## Portée des vérifications

Les deux PDF comptent 33 pages chacun. La lecture ciblée des textes paginés et la contre-lecture sur les images à 200 dpi ont porté en particulier sur les pages 1 et 32 de M1 et 3 et 10 de M2. J’ai vérifié l’ordre des quantificateurs, la condition sans torsion du corollaire et l’exposant de la borne par marche. Pour chaque paire retenue, le recalcul a essayé les 32 affectations des cinq variables. Ce contrôle local par le même lecteur ne constitue pas un audit indépendant des démonstrations. L’index de formalisation fourni signale pour la trace algébrique la déclaration Lean nommée `OAI.BassTrace.RightProjective.bassTraceModules_vanishing_and_support`. Sa compilation et la preuve analytique de M1 n’ont pas été reproduites ici.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-l1-Bass-Conjecture-for-Discrete-Groups-October-5-2026/l1-bass-conjecture.pdf#page=32) · [M2, p. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026/The-Bass-trace-conjecture-for-complex-group-rings-September-24-2026.pdf#page=31).

La [liste complète des 16 travaux](../../../laboratoire/02_LITERATURE/trace-bass-groupes-discrets-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | M1 [8] · Borne la probabilité d’un écart pour une somme de variables bornées. | à verser |
| OpenAI, *The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture* | 2026 | M1 [12] · Fournit les configurations cycliques pondérées et le procédé de détection par pfaffien, repris pour le support infini. | [[3 - Veille OpenAI Math/openai-math-207\|fiche de la famille 207]] |
| Hannah Alpert, *Simplicial volume and 0-strata of separating filtrations* | 2024 | M2 [1] · Fournit les filtrations séparantes et le comptage des simplexes adaptés dans la preuve géométrique. | à verser |
| P. A. Linnell, *Decomposition of augmentation ideals and relation modules* | 1983 | M2 [19] · Restreint les coefficients non nuls de la trace entière sur les éléments d’ordre fini. | à verser |
| Panos Papasoglu, *Uryson width and volume* | 2020 | M2 [22] · Fournit la méthode des ensembles séparants pour contrôler les aires traversant une boule. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-207/README.md`](../../../fiches/openai-math-207/README.md)
