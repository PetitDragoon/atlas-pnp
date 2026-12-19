---
aliases:
  - "Famille 030 · Modularité des courbes elliptiques sur les corps quadratiques imaginaires"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-030/README.md"
---

# Famille 030 · Modularité des courbes elliptiques sur les corps quadratiques imaginaires

Statut — Application du double comptage du cycle 1. Aucun appui établi à une décision de SAT en temps polynomial.  
Relevé — 2026-11-28  
Mots-clés — courbes elliptiques, modularité, traces de matrices, inclusion-exclusion, lampes équilibrées  
Concepts — comptage, borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment retrouver dans un même objet les nombres de points d’une courbe à chaque bonne réduction et les données de ses dégénérescences ?** Sur un corps quadratique imaginaire, le manuscrit associe une représentation automorphe à la courbe. Hors multiplication complexe, trois relèvements propagent la modularité avant la descente au corps initial.

**Quelle identité de double comptage borne les couples de matrices dont au moins une trace est mauvaise ?** La somme des effectifs des deux événements égale l’effectif de leur union plus celui de leur intersection. Elle majore donc le nombre de couples défavorables.

**Que donne exactement cette majoration sur les extinctions de deux lampes équilibrées ?** Les deux probabilités d’extinction s’ajoutent à un. Leur soustraction à un garantit seulement une proportion de doubles allumages supérieure ou égale à zéro, compatible avec les deux verdicts.

## En mots simples

Une courbe donne un nombre de points différent selon le premier choisi pour réduire ses équations. Aux premiers où la courbe dégénère, il faut aussi retenir comment elle dégénère. On voudrait qu’un seul objet rende compte de tous ces comportements locaux. Dans le cas où la courbe n’a pas de multiplication complexe, la preuve passe par trois relèvements successifs, puis revient au corps de départ.

## Ce qui a débloqué

- **Familles** — transformation, local-global
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Dans le cas sans multiplication complexe, propager la modularité par trois relèvements puis redescendre. — ancrage : « Elle transfère la modularité par trois relèvements, successivement en caractéristiques $p,3,p$, avant de redescendre au corps $K$. »
- **Hypothèse qui rend l’outil applicable** — Choisir hors multiplication complexe un premier auxiliaire donnant une grande image résiduelle. — ancrage : « Dans le cas sans multiplication complexe, la preuve choisit un premier auxiliaire $p>100$ tel que l’image de Galois sur les points de $p$-torsion de $E$ contienne $\mathrm{SL}_2(\mathbf F_p)$. »
- **Forme d’obstacle levé** — Obtenir une correspondance valable aussi aux places de mauvaise réduction. — ancrage : « Aux places de mauvaise réduction, elle conserve aussi l’inertie et la monodromie, qui décrivent la dégénérescence de la courbe. »
- **Ce que l’outil ne donne pas** — L’existence de la représentation ne chiffre pas son calcul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montre le manuscrit

Une même courbe elliptique donne une suite de problèmes de comptage lorsqu’on réduit ses équations modulo différents idéaux premiers. Peut-on retrouver toutes ces données à partir d’un seul objet de la théorie des formes automorphes ? L’unique manuscrit de la famille, signé OpenAI le 4 octobre 2026, donne une réponse affirmative sur tout corps quadratique imaginaire $K$, par exemple le corps des rationnels de Gauss $\mathbf Q(i)$. Aux places de bonne réduction, la correspondance restitue le nombre de points. Aux places de mauvaise réduction, elle conserve aussi l’inertie et la monodromie, qui décrivent la dégénérescence de la courbe. [M1, p. 1, théorème 1.1, pagination du PDF] [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/paper.pdf)

Pour **toute** courbe elliptique $E/K$, le théorème affirme l’existence d’une représentation automorphe isobare $\pi_E$ de $\mathrm{GL}_2(\mathbf A_K)$, de poids zéro et de caractère central trivial. La même représentation réalise la première cohomologie étale de la courbe pour tout premier $\ell$ et tout isomorphisme $\overline{\mathbf Q}_\ell\simeq\mathbf C$. Pour $\ell$ fixé, la comparaison locale des paramètres de Weil–Deligne, après semi-simplification de Frobenius, porte sur toute place finie $v\nmid\ell$. On peut donc couvrir chaque place finie en choisissant $\ell$ différent de sa caractéristique résiduelle. Avec la normalisation du manuscrit, les fonctions $L$ satisfont $L(E/K,s)=L(\pi_E,s-1/2)$. Hors multiplication complexe, $\pi_E$ est cuspidale. En présence de multiplication complexe, la construction passe par induction d’un caractère de Hecke, ou par somme de deux caractères lorsque le corps de multiplication complexe est déjà $K$. [M1, p. 1, théorème 1.1 et p. 27–28, §9.4]

Dans le cas sans multiplication complexe, la preuve choisit un premier auxiliaire $p>100$ tel que l’image de Galois sur les points de $p$-torsion de $E$ contienne $\mathrm{SL}_2(\mathbf F_p)$. Elle transfère la modularité par trois relèvements, successivement en caractéristiques $p,3,p$, avant de redescendre au corps $K$. Le premier 5 intervient pour établir la modularité de la courbe de départ de cette chaîne. Les données du théorème sont $K$ et $E$. Son énoncé ne fixe ni taille d’encodage binaire ni coût pour calculer $\pi_E$. [M1, p. 3, (1.1), p. 11, §5 et p. 26–27, proposition 9.3 et §9.3]

## Le comptage qui rejoint le laboratoire

**Fait du manuscrit.** La preuve du lemme 8.2 cherche un élément qui évite simultanément deux mauvaises traces. Elle dispose d’un groupe fini de couples de matrices, dont chaque projection couvre $\mathrm{SL}_2(\mathbf F_p)$ avec des fibres de même taille. Parmi les $p(p^2-1)$ matrices de ce dernier groupe, exactement $p^2$ ont trace $2$ et autant ont trace $-2$. La proportion de couples ayant l’une de ces traces dans au moins une coordonnée est donc **au plus** $4p/(p^2-1)<1$. Un couple évite les deux événements, quelle que soit la dépendance entre ses coordonnées. [M1, p. 22, preuve du lemme 8.2]

**Fait du laboratoire.** Le cycle 1 a démontré pour deux prédicats sur une liste finie que la somme de leurs effectifs est l’effectif de leur union augmenté de celui de leur intersection. En énumérant les couples du groupe, on peut prendre pour prédicats « la première matrice a une mauvaise trace » et « la seconde matrice a une mauvaise trace ». Le terme d’intersection est positif ou nul, ce qui donne précisément la majoration employée dans M1. [Énoncé Lean du cycle 1](../../../laboratoire/05_PROOFS/VERIFIED/CYC-0001/preuve.lean)

**Contrôle numérique.** Pour $p=101$, l’énumération des matrices de déterminant 1 modulo 101 donne 1 030 200 matrices, dont 10 201 de trace 2 et 10 201 de trace $-2$. La somme des deux proportions défavorables vaut donc $2(10\,201+10\,201)/1\,030\,200=101/2550<1$. Ce calcul vérifie la partie combinatoire pour ce premier.

**Inférence de transfert.** Dans le cycle 18, chaque lampe est éteinte dans la moitié des états. La somme des deux proportions défavorables vaut exactement $1$. La même majoration donne seulement une borne inférieure nulle pour la proportion d’états où les deux lampes sont allumées. Sur les deux exemples à trois variables du laboratoire, l’énumération des huit affectations et des deux positions de la première lampe donne respectivement **1 et 0** doubles allumages parmi 16 états. Pour décider entre ces cas à partir des clauses, il faudrait une information sur leur intersection calculable en temps polynomial en la longueur de l’entrée. M1 fournit les proportions d’un groupe de matrices particulier. **Verdict —** Le lemme 8.2 illustre exactement un usage de l’identité du cycle 1. Sa borne stricte dépend d’une hypothèse numérique qui échoue pour les lampes équilibrées du cycle 18. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle 18]] · [Réduction et coût en bits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

## Portée des vérifications

Lecture ciblée du texte paginé pour l’énoncé, les conventions, le choix de $p$, le lemme de comptage et la fin de la preuve. Les pages PDF 1, 3 et 22 ont aussi été relues sur des rendus à 200 dpi pour contrôler le signe du décalage, l’ordre des premiers et le sens de la borne. Les deux énumérations ci-dessus ont été exécutées localement. L’index officiel fourni ne répertorie pas ce manuscrit parmi les résultats principaux formalisés en Lean. Aucune compilation Lean de M1 ni reproduction de la preuve globale n’a été effectuée. La contre-lecture a été assurée par le rédacteur seul, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 28–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026/paper.pdf#page=28). La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/modularite-courbes-elliptiques-corps-quadratiques-imaginaires-travaux-anterieurs.md) détaille leur emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Caraiani et Newton, *On the modularity of elliptic curves over imaginary quadratic fields* | 2025 | M1 [11], p. 14–15, 26. Fournit le critère de modularité résiduelle pour l’amorce et le théorème de relèvement utilisé aux trois passages. | à verser |
| Serre, *Propriétés galoisiennes des points d’ordre fini des courbes elliptiques* | 1972 | M1 [31], p. 11. Garantit un premier auxiliaire supérieur à cent dont l’image résiduelle contient le groupe spécial linéaire. | à verser |
| Serre, *Topics in Galois theory* | 2008 | M1 [32], p. 23. Combine irréductibilité hilbertienne et approximation faible pour choisir une spécialisation connexe. | à verser |
| Varma, *Local-global compatibility for regular algebraic cuspidal automorphic representations when ℓ ≠ p* | 2024 | M1 [40], p. 15, 25. Identifie les représentations de Weil semi-simplifiées, avant la vérification séparée de la monodromie. | à verser |
| Arthur et Clozel, *Simple algebras, base change, and the advanced theory of the trace formula* | 1989 | M1 [3], p. 27. Donne la descente par changement de base cyclique de la représentation cuspidale. | à verser |
| Shimura et Taniyama, *Complex multiplication of abelian varieties and its applications to number theory* | 1961 | M1 [33], p. 27. Identifie en multiplication complexe les constituants aux caractères algébriques de Hecke. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-030/README.md`](../../../fiches/openai-math-030/README.md)
