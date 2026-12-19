---
aliases:
  - "Famille 240 · À partir de quelle taille un modèle est-il unique ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-240/README.md"
---

# Famille 240 · À partir de quelle taille un modèle est-il unique ?

Statut — Lecture ciblée. Appui méthodologique au recollement de CYC-0044. Aucun nouveau résultat de complexité établi.
Relevé — 2026-11-28
Mots-clés — catégoricité éventuelle, hypothèse du continu, isomorphisme, masque affine, états partagés
Concepts — modele, uniforme, borne, transfert, affine
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Si à une grande taille tous les modèles coïncident à renommage près, quand peut-on en dire autant à toutes les tailles au-delà d’un même seuil ?** Une borne commune sur la taille des petites sous-structures suffit à définir un seuil commun. Sous l’hypothèse du continu, deux modèles distincts à la valeur proposée montrent pourquoi lui attribuer cette valeur serait trop fort.

**Un seuil uniforme de catégoricité impose-t-il la valeur explicite proposée pour ce seuil ?** Le théorème donne dans ZFC un seuil dépendant de la borne de Löwenheim–Skolem. Sous l’hypothèse du continu, la construction dénombrable possède encore deux modèles non isomorphes à la valeur explicite discutée.

**Pourquoi tester chaque relation de CYC-0044 isolément ne suffit-il pas ?** Deux choix de bits peuvent satisfaire chaque contrainte prise seule tout en se contredisant sur les ports partagés. Il faut imposer les mêmes valeurs à chaque identification lors du recollement.

## En mots simples

À une taille donnée, il peut exister un seul modèle à renommage près. Si cette unicité se rencontre à des tailles arbitrairement grandes, la preuve la propage à toutes les tailles au-delà d’un seuil. Il faut encore trouver un même point de départ pour toute une collection de classes. On rassemble leurs descriptions dans un ensemble pour pouvoir majorer à la fois les dernières exceptions.

## Ce qui a débloqué

- **Familles** — logique, construction
- **Sphère de départ** — logique et preuve
- **Transformation** — Coder par un ensemble les classes de taille de sous-structure bornée, puis prendre une borne commune sur leurs spectres.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Majorer ensemble les spectres bornés et les débuts de queue des autres spectres — ancrage : « Il majore simultanément les spectres bornés et les débuts de queue des spectres non bornés. »
- **Hypothèse qui rend l’outil applicable** — Fixer une borne commune sur le nombre de Löwenheim–Skolem des classes — ancrage : « Pour uniformiser, il code par un ensemble les classes de nombre de Löwenheim–Skolem borné. »
- **Forme d’obstacle levé** — Obtenir un seul seuil valable pour toutes les classes soumises à la borne — ancrage : « Ce passage donne un cardinal commun sans en prescrire la valeur. »
- **Ce que l’outil ne donne pas** — Le passage à une borne commune ne donne pas une valeur explicite du seuil.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M2 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. T. Baldwin et A. H. Lachlan, *On strongly minimal sets* | 1971 | Géométrie des ensembles fortement minimaux adaptée aux propriétés d’échange et de changement de base. (M2, réf. BL71) | à verser |
| Will Boney et Sebastien Vasey, *A survey on tame abstract elementary classes* | 2017 | Application de la borne uniforme à la classe des modèles d’une phrase en logique infinitaire. (M2, réf. BV17) | à verser |
| Andrzej Ehrenfeucht et Andrzej Mostowski, *Models of axiomatic theories admitting automorphisms* | 1956 | Construction d’une présentation indexée par un ordre. (M2, réf. EM56) | à verser |
| Paul Erdős et Richard Rado, *A partition calculus in set theory* | 1956 | Argument de partition pour homogénéiser les colorations de tuples d’arité finie dans le gabarit d’ordre. (M2, réf. ER56) | à verser |
| Christian Espíndola, *A proof of Shelah’s eventual categoricity conjecture and an extension to accessible categories with directed colimits* | 2022 | Convention de taille interne du site dans la comparaison catégorique. (M1, réf. 4) | à verser |
| Christian Espíndola, *A complete classification of categoricity spectra of accessible categories with directed colimits* | 2023 | Étape précise du transfert par double négation confrontée au contre-exemple. (M1, réf. 5) | à verser |
| G. Fodor, *Eine Bemerkung zur Theorie der regressiven Funktionen* | 1956 | Stabilisation d’un indice régressif sur un ensemble stationnaire. (M2, réf. Fod56) | à verser |
| Saharon Shelah, *Classification theory for nonelementary classes. I. the number of uncountable models of ψ ∈Lω1,ω. Part B* | 1983 | Passage entre dimension finie et cardinalité dans les arguments d’existence et d’unicité. (M2, réf. She83) | à verser |
| Saharon Shelah, *Classification Theory for Abstract Elementary Classes* | 2009 | Présentations par ordres et indépendance stationnaire dans les bons cadres. (M2, réf. She09) | à verser |
| Saharon Shelah et Sebastien Vasey, *Categoricity and multidimensional diagrams* | 2024 | Comparaison multidimensionnelle pour passer aux cardinaux supérieurs en contrôlant les applications de frontière. (M2, réf. SV24) | à verser |
| Sebastien Vasey, *Shelah’s eventual categoricity conjecture in universal classes: Part I* | 2017 | Réduction de la question uniforme à une borne sur les spectres codés par un ensemble. (M2, réf. Vas17a) | à verser |
| Will Boney et Sebastien Vasey, *Good frames in the Hart–Shelah example* | 2018 | Torsors à support fini qui inspirent la construction sur les lignes et les colonnes. (M1, réf. 2) | à verser |
| Kurt Gödel, *The consistency of the axiom of choice and of the generalized continuum-hypothesis* | 1938 | Cohérence relative de l’hypothèse du continu pour la conséquence d’indémontrabilité. (M1, réf. 6) | à verser |
| Bradd T. Hart et Saharon Shelah, *Categoricity over P for first order T or categoricity for ϕ ∈Lω1ω can stop at ℵk while holding for ℵ0,...,ℵk−1* | 1990 | Construction par groupes et torsors à support fini adaptée au contre-exemple. (M1, réf. 8) | à verser |
| Andrzej Mostowski, *An undecidable arithmetical statement* | 1949 | Effondrement d’un ordre bien fondé pour borner les rangs du diagramme. (M1, réf. 11) | à verser |

## Les deux questions de Shelah

Un modèle est une structure qui interprète des symboles donnés. Une classe est **catégorique** en un cardinal $\kappa$ si elle possède au moins un modèle de cette taille et si tous ses modèles de cette taille sont identiques à renommage près. Une classe élémentaire abstraite $K$ précise aussi quelles sous-structures sont *fortes*. Son nombre de Löwenheim–Skolem $\mathrm{LS}(K)$ borne la taille nécessaire pour englober un ensemble donné $A$ dans une sous-structure forte, au plus $|A|+\mathrm{LS}(K)$. Les tailles étudiées sont des cardinaux infinis. [M2, p. 3, définition 1.1]

**M2 établit l’existence d’un seuil uniforme dans ZFC.** Pour tout cardinal infini $\lambda$, il existe un cardinal $\mu(\lambda)\geq\lambda$ valable pour **toutes** les classes $K$ telles que $\mathrm{LS}(K)\leq\lambda$. Si une telle classe est catégorique en **un** cardinal $\kappa\geq\mu(\lambda)$, elle l’est en **chaque** cardinal $\kappa'\geq\mu(\lambda)$, y compris en dessous de $\kappa$. Le manuscrit ne suppose ni amalgamation ni régularité du cardinal de départ. Il commence par obtenir, pour une classe catégorique en des cardinaux non bornés, une queue entière de catégoricité. Pour uniformiser, il code par un ensemble les classes de nombre de Löwenheim–Skolem borné. Il majore simultanément les spectres bornés et les débuts de queue des spectres non bornés. Ce passage donne un cardinal commun sans en prescrire la valeur. [M2, p. 3, théorème 1.2 ; p. 10, proposition 2.3 ; p. 119, théorème 14.5 ; p. 120, conclusion] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Eventual-Categoricity-for-Abstract-Elementary-Classes-September-24-2026/paper.pdf)

**M1 met en défaut une valeur précise de ce seuil.** Sous l’hypothèse du continu (CH), le manuscrit construit une classe en langage relationnel finitaire dénombrable, avec $\mathrm{LS}(K)=\aleph_0$. Au cardinal proposé $H(K)=\beth_{(2^{\aleph_0})^+}=\beth_{\omega_2}$, deux modèles se distinguent par un ordre désigné, dénombrable dans l’un et de taille $\aleph_1$ dans l’autre. Pourtant, pour **tout** $\nu\geq\Lambda=\beth_{(2^{\aleph_1})^+}$, il existe exactement un modèle de taille $\nu$ à isomorphisme près. À ces tailles, le manuscrit établit que l’ordre désigné doit être dénombrable, puis construit l’isomorphisme. La hiérarchie beth part de l’infini dénombrable, prend la taille de l’ensemble des parties à chaque successeur et la borne supérieure aux indices limites. L’exposant $+$ désigne le cardinal successeur. Sous CH, $(2^{\aleph_0})^+=\aleph_2$ a pour ordinal initial $\omega_2$, tandis que $(2^{\aleph_1})^+>\aleph_2$. Ainsi $\Lambda>H(K)$. Sous CH, tout seuil uniforme de M2 pour la borne dénombrable doit donc dépasser $H(K)$, puisque cette classe est catégorique à des tailles arbitrairement grandes et échoue en $H(K)$. Si ZFC est cohérente, la formulation universelle au seuil prescrit, au sens précisé par le corollaire 6.1, est indémontrable dans ZFC. [M1, p. 2, théorème 1.1 ; p. 18, théorème 4.5 ; p. 26, théorème 5.10 ; p. 27, corollaire 6.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-CH-Obstruction-to-a-Prescribed-Categoricity-Threshold-September-24-2026/paper.pdf)

## Deux opérations confrontées aux cycles

**Recoller sur les variables effectivement partagées.** Dans M2, une frontière regroupe les faces propres d’un système et leurs inclusions. Deux entrées venues de faces différentes peuvent désigner le même élément. Pour deux systèmes de même dimension finie, au même niveau admissible, le lemme 9.5 établit qu’une application de frontière préserve jusqu’aux égalités sur ces intersections réelles. [M2, p. 73, définition 9.4 et lemme 9.5]

Dans CYC-0044, les pièces sont des blocs de clauses. Une fois le mot public fixé, le laboratoire prouve que leurs solutions se recollent exactement quand **une même affectation** des états partagés satisfait toutes les relations projetées et que les clauses publiques sont vraies. Les témoins intérieurs sont alors disjoints. Le rapprochement fournit une question précise pour relire une fusion de blocs : deux occurrences du même nom ont-elles conservé une valeur commune après projection ? Le cycle justifie lui-même ce critère pour les affectations booléennes. [Démonstration de CYC-0044, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

**Essai sur le cercle du cycle.** Prenons deux chemins et une seule utilisation de chaque paire de ports ($r=2,d=1$). Les quatre contraintes sur les états $a,b,c,d'$ sont $a\oplus b=u_0\oplus v_0$, $b=c$, $c\oplus d'=u_1\oplus v_1$ et $d'=a$. Chaque contrainte prise seule autorise deux couples. L’énumération des 16 affectations communes en donne deux pour le mot public $(0,0,0,0)$ et zéro pour $(1,0,0,0)$. Dans ce dernier cas, additionner les quatre équations modulo deux donne $0=1$. Le test illustre l’obligation de recollement. Le lemme de M2 porte sur des applications entre systèmes déjà construits et ne fournit ni les projections du DIMACS ni le coût de leur décision. [Démonstration de CYC-0044, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

**Comparer deux tables modulo les transformations permises.** M1 fait disparaître toute matrice de différences entre deux choix d’origines, lorsque les colonnes sont dénombrables. Il corrige les cases $(n,k)$ avec $k\leq n$ dans la ligne $n$, et celles avec $n<k$ dans la colonne $k$. Chaque changement d’origine touche ainsi un support fini, de taille au plus $n+1$ ou $k$ respectivement. [M1, p. 24, lemme 5.9 ; p. 25, figure 1 et équations 5.11–5.12]

Dans CYC-0009, on ajoute à toute la table une fonction affine. Sur une face à deux variables, la différence $xy$ inverse la seule case $(1,1)$, correction autorisée dans M1. L’énumération des huit masques $a\oplus bx\oplus cy$ donne des poids $0,2,2,2,2,2,2,4$. Aucun ne réalise cette correction. La parité des quatre cases survit donc au masque du laboratoire. La normalisation de M1 effacerait précisément cette information. Elle ne permet pas de déduire l’avantage d’un circuit de test. [Rapport de CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Verdict.** La famille aide à vérifier quelles identifications une fusion doit conserver dans CYC-0044. Le test sur CYC-0009 délimite une autre analogie en montrant que les transformations autorisées diffèrent. Aucune borne sur le coût de SAT ou sur la taille des circuits ne découle de ces rapprochements.

## Contrôles et portée

Lecture ciblée des textes paginés des deux PDF (31 et 121 pages), notamment des passages cités ci-dessus. Les énoncés principaux, la répartition triangulaire et les égalités sur les intersections ont été relus sur les pages rendues à 200 ppp (M1, p. 2 et 25, M2, p. 3 et 73). La contre-lecture a porté sur l’inclusion des bornes, l’ordre des quantificateurs, le rôle de CH et la nécessité d’une affectation commune. Les deux calculs finis ci-dessus ont été exécutés par énumération. L’index de la révision signale pour M1 la déclaration Lean OAI.CHObstruction.main. Je n’y ai trouvé aucune entrée au titre de M2. Je n’ai vérifié aucune compilation ni reproduit les preuves complètes. Ces contrôles sont ceux d’un seul lecteur.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-240/README.md`](../../../fiches/openai-math-240/README.md)
