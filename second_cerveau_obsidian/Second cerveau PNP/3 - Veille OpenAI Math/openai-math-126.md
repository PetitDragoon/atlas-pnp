---
aliases:
  - "Famille 126 · Le coût d’une description exacte de tous les couplages parfaits"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-126/README.md"
---

# Famille 126 · Le coût d’une description exacte de tous les couplages parfaits

Statut — Borne externe sur les formulations semi-définies exactes. Aucun transfert de borne établi pour les cycles 20 et 37.  
Relevé — 2026-11-28  
Mots-clés — couplage parfait, coupe impaire, rang semi-défini positif, flot biparti, théorème de Hall  
Concepts — borne, modele, restriction, coupure, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Quelle taille de matrice faut-il pour décrire exactement tous les appariements possibles lorsque chaque sommet doit avoir un partenaire ?** Pour un graphe complet d’ordre pair assez grand, toute description semi-définie exacte de leur enveloppe convexe exige une matrice de taille exponentielle en nombre de sommets. La preuve passe par une matrice dont les entrées comptent les arêtes d’un appariement à travers une coupe impaire.

**Sur quel objet porte la borne de taille des formulations semi-définies du couplage parfait ?** Sur une description exacte de toute l’enveloppe convexe des vecteurs d’incidence des couplages parfaits du graphe complet. La taille est celle de la matrice positive utilisée dans la formulation.

**Cette borne semi-définie impose-t-elle une borne au flot d’orientation de la glace ?** Le flot construit ou exclut un témoin pour des quotas déterminés. Transférer la borne exigerait de tirer de ce calcul une formulation exacte du polytope visé avec un contrôle de sa taille.

## En mots simples

Trouver comment mettre les sommets par paires est une tâche. Décrire dans une même matrice tous les choix possibles en est une autre. On demande à cette description de reproduire exactement de combien chaque choix dépasse le minimum imposé sur chaque coupe. Sur un grand graphe où toutes les paires sont permises, la taille nécessaire croît exponentiellement avec le nombre de sommets.

## Ce qui a débloqué

- **Familles** — réduction, spectral
- **Sphère de départ** — optimisation
- **Transformation** — Transporter un système de parités incompatible dans la matrice des écarts de couplage, puis convertir une borne de rang en borne de taille pour la description convexe.
- **Sphère d’accueil** — algèbre
- **Outil** — Un graphe auxiliaire à parités incompatibles est codé dans les cellules du graphe complet. — ancrage : « La preuve utilise elle-même un graphe auxiliaire biparti dont les contraintes de parité sont globalement incompatibles. Elle le code dans $K_n$ en remplaçant chaque sommet par une cellule où certaines paires de sommets sont couplées en interne. »
- **Hypothèse qui rend l’outil applicable** — Dans la matrice décalée, le déplacement de chaque entrée est le même. — ancrage : « Entre ces deux valeurs, chaque entrée reçoit **exactement le même décalage**. »
- **Forme d’obstacle levé** — Il fallait une borne qui s’applique simultanément à toutes les descriptions exactes, même sans symétrie imposée aux facteurs. — ancrage : « À $\rho=0$, le corollaire donne une borne $2^{c_0n}$ pour le rang et pour la taille de **toute** formulation semi-définie exacte de $P_n$, pour une constante $c_0>0$ et tout $n$ pair assez grand. »
- **Ce que l’outil ne donne pas** — La taille d’une formulation exacte et le temps de calcul d’une orientation compatible mesurent deux opérations différentes.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le résultat du manuscrit

Un couplage parfait associe chaque sommet d’un graphe à un unique voisin. M1, seul manuscrit de cette famille, demande quelle taille de matrice il faut pour représenter **simultanément tous les couplages parfaits du graphe complet** $K_n$. À chaque couplage $M$ correspond un vecteur de zéros et de uns qui indique ses arêtes. Leur enveloppe convexe est le polytope $P_n$. Une formulation semi-définie de taille $r$ décrit $P_n$ comme l’image affine d’une section affine du cône des matrices réelles symétriques positives semi-définies de taille $r\times r$. La grandeur $n$ compte les sommets du graphe, qui possède $\binom n2$ coordonnées d’arêtes. [M1, p. 1–2, §1 et §1.1]. [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/shifted-matching-psd.pdf)

Pour tout ensemble impair de sommets $U$, au moins une arête de $M$ traverse la coupe $\delta(U)$. La ligne $U$ et la colonne $M$ de la matrice $A_n(\rho)$ contiennent l’écart à ce minimum, augmenté de $\rho$, soit $|M\cap\delta(U)|-1+\rho$. Son rang semi-défini positif réel est le plus petit $r$ tel que chaque entrée soit exactement $\operatorname{tr}(F_U G_M)$, avec des facteurs positifs semi-définis réels de taille $r$. Aucune hypothèse de symétrie entre les différents facteurs, de parcimonie ou de précision finie ne les restreint. Il existe **une même constante** $c>0$ telle que, pour chaque $0<\rho<1$ fixé, il existe un seuil $n_0(\rho)$ à partir duquel tout $n$ pair satisfait $\operatorname{rang}_{\mathrm{psd}} A_n(\rho)\ge 2^{cn}$. [M1, p. 1, équation (1.1) et théorème 1.1].

**Cas limites et approximation.** À $\rho=0$, le corollaire donne une borne $2^{c_0n}$ pour le rang et pour la taille de **toute** formulation semi-définie exacte de $P_n$, pour une constante $c_0>0$ et tout $n$ pair assez grand. Le sens de l’inégalité vient de l’ajout d’un bloc scalaire aux facteurs, qui donne $\operatorname{rang}_{\mathrm{psd}} A_n(1/2)\le\operatorname{rang}_{\mathrm{psd}} A_n(0)+1$. À $\rho=1$, les indicatrices diagonales des arêtes de la coupe et du couplage donnent une factorisation de taille $\binom n2$. Entre ces deux valeurs, chaque entrée reçoit **exactement le même décalage**. Si l’erreur peut varier d’une entrée à l’autre, M1 rappelle un résultat antérieur de rang sous-exponentiel pour approcher la matrice sans décalage à une erreur absolue d’au plus $2^{-\sqrt{n/2}}$ par entrée. [M1, p. 1, après le théorème 1.1, p. 2, corollaire 1.2, et p. 3, §1.2].

La preuve utilise elle-même un graphe auxiliaire biparti dont les contraintes de parité sont globalement incompatibles. Elle le code dans $K_n$ en remplaçant chaque sommet par une cellule où certaines paires de sommets sont couplées en interne. La bipartition du graphe auxiliaire ne contraint donc pas les colonnes de $A_n(\rho)$ à respecter une bipartition fixe de $K_n$. [M1, p. 3, §1.3, et p. 17, figure 1 et équation (6.4)].

## Ce que changent les hypothèses du laboratoire

**Cycle 20 — prolonger des flèches.** Sur le réseau de glace biparti, chaque site doit recevoir deux flèches et en envoyer deux. Le flot cherche une orientation compatible avec les observations. En période deux, sur 16 sites, le rejeu du témoin donne 16 prolongements avant la cinquième lecture, 16 si la liaison 16 vaut zéro et aucun si elle vaut un. Dans ce dernier cas, cinq sorties sont imposées sur un bord de huit liaisons. Même en orientant les trois autres vers l’intérieur, il reste $5-3=2$ sorties nettes, alors que le bilan doit être nul. C’est une contrainte de conservation sur cette région de **huit sommets**. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin et table du cycle 20]] · [Audit du cycle 20](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0020-audit.md)

**Cycle 37 — construire un certificat.** Les deux côtés du graphe sont les clauses et les blocs de deux ou trois lampes. Par disjonction des supports, $k$ clauses occupent $3k$ positions distinctes et touchent au moins $k$ blocs. Le théorème de Hall permet donc de saturer le côté des clauses, puis d’orienter chaque bloc choisi pour satisfaire le littéral retenu. Le couplage fournit un mot en temps polynomial. Le compte de tous les mots est une autre quantité. Sur six lampes et les ports 1, 3, 5, l’énumération des 64 mots donne un prolongement pour chacun des profils 000 et 111, trois pour chacun des six autres. La clause positive élimine 000 et laisse $1+6\times3=19$ mots. Le comptage pour tout câblage disjoint reste ouvert dans ce cycle. [Démonstration du cycle 37, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Test de transfert.** Retirons de la matrice de M1 les couplages qui ne respectent pas une bipartition fixée $L,R$. Pour une coupe impaire $U$, posons $p=|U\cap L|$ et $q=|U\cap R|$. Si $x$ compte les arêtes du couplage allant de $U\cap L$ à $R\setminus U$, et $y$ celles allant de $U\cap R$ à $L\setminus U$, alors $x-y=p-q$. En effet, chaque arête interne à $U$ consomme un sommet de chaque côté. Il s’ensuit que

$$
|M\cap\delta(U)|-1+\rho
= |p-q|-1+\rho + 2h,\qquad
h=\begin{cases} y & p>q,\\ x & q>p.\end{cases}
$$

Comme $p+q$ est impair, $|p-q|\ge1$. Le terme constant est positif ou nul pour $0\le\rho\le1$. Pour une ligne fixée, $h$ compte les arêtes du couplage dans un ensemble fixé par $U$. Une coordonnée diagonale pour la constante et une par arête suffisent donc à une factorisation exacte de taille au plus $|E|+1$, où $E$ désigne les arêtes biparties autorisées. Sur $K_{3,3}$, la vérification des 32 ensembles impairs et des six couplages donne 192 égalités pour chacun des trois décalages $0,1/2,1$. Cette identité est une déduction de lecture. Elle explique pourquoi restreindre les colonnes à des couplages bipartis peut effacer la borne exponentielle.

**Verdict.** M1 illustre la distinction que fait déjà le cycle 3 entre la taille d’une représentation et le coût de résoudre un problème. Il ne fournit de borne inférieure ni pour le flot du cycle 20, ni pour la construction de témoins ou le comptage du cycle 37, ni pour SAT. [Bilan du cycle 3](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

**Contrôles.** Lecture ciblée du texte des pages 1–5, 14 et 16–19, contre-lecture des hypothèses et des cas limites, contrôle visuel des pages PDF 1–3 à 200 ppp et de l’exposant de la page 3 à 400 ppp. Les vérifications finies ci-dessus ont été exécutées pour cette fiche. L’index de formalisation du dépôt figé ne contient pas d’entrée identifiée pour M1. La preuve analytique complète n’a fait l’objet ici ni d’une reproduction locale ni d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 23–24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exponential-PSD-rank-of-positively-shifted-matching-matrices-October-5-2026/shifted-matching-psd.pdf#page=23).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jack Edmonds, *[Maximum matching and a polyhedron with 0,1-vertices](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn1-2p125_A1b.pdf)* | 1965 | La description par les degrés et les coupes impaires identifie la matrice des écarts du polytope (M1, §1.1). | à verser |
| João Gouveia, Pablo A. Parrilo et Rekha R. Thomas, *[Lifts of convex sets and cone factorizations](https://doi.org/10.1287/moor.1120.0575)* | 2013 | La factorisation conique convertit le rang de la matrice des écarts en taille de formulation exacte (M1, corollaire 1.2). | à verser |
| James R. Lee, Prasad Raghavendra et David Steurer, *[Lower bounds on the size of semidefinite programming relaxations](https://arxiv.org/abs/1411.6317v1)* | 2015 | Les fonctionnelles séparatrices de faible degré fournissent le schéma de preuve contre les petites formulations (M1, §§1.2–1.3). | à verser |
| Dima Grigoriev, *Linear lower bound on degrees of Positivstellensatz calculus proofs for the parity* | 2001 | La fonctionnelle de faible degré pour des parités incompatibles est adaptée aux coordonnées par blocs (M1, §5, p. 13). | à verser |
| W. T. Gowers, *[Quasirandom groups](https://arxiv.org/abs/0710.3877v1)* | 2008 | La multiplicité des espaces propres convertit un contrôle de trace en contraction (M1, §2, p. 6). | à verser |
| Carl W. Helstrom, *Detection theory and quantum mechanics* | 1967 | La projection spectrale de la différence de deux matrices sert à les séparer en blocs orthogonaux (M1, §3). | à verser |
| Hamza Fawzi, James Saunderson et Pablo A. Parrilo, *[Sparse sums of squares on finite abelian groups and improved semidefinite lifts](https://arxiv.org/abs/1503.01207v1)* | 2016 | La translation des caractères réduit le degré des fréquences conservées sans changer les carrés (M1, §§4 et 6). | à verser |
| Anatoly M. Vershik et Andrei Yu. Okounkov, *[A new approach to the representation theory of the symmetric groups. II](https://arxiv.org/abs/math/0503040v3)* | 2005 | La règle de branchement et les dimensions des représentations bornent les multiplicités dans l’argument de l’annexe A (M1, p. 21). | à verser |
| Jędrzej Kaniewski, Troy Lee et Ronald de Wolf, *[Query complexity in expectation](https://arxiv.org/abs/1411.7280v1)* | 2015 | Pour délimiter le résultat exact, M1 reprend la factorisation de rang sous-exponentiel quand une erreur variable est permise sur chaque entrée (§1.2, théorème 19 cité). | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (borne la taille d’une factorisation sur la restriction bipartie comparée aux orientations de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-126/README.md`](../../../fiches/openai-math-126/README.md)
