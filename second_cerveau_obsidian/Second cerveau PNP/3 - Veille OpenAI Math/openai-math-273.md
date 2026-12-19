---
aliases:
  - "Famille 273 · L’entropie à la sortie d’une lame séparatrice"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-273/README.md"
---

# Famille 273 · L’entropie à la sortie d’une lame séparatrice

Statut — Appui local au contrôle des collisions de CYC-0017  
Relevé — 2026-11-28  
Mots-clés — entropie de von Neumann, nombre de photons, somme parallèle, profils cubiques, collisions  
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Quelle est la plus petite entropie que l’on puisse obtenir en mélangeant deux faisceaux indépendants dont on connaît les entropies ?** À nombre fini de modes et à énergie moyenne finie, deux faisceaux thermiques réalisent le minimum. Leurs températures peuvent différer, et la borne couvre aussi les entrées dont les modes sont intriqués.

**Les modes d’une même entrée de la lame séparatrice doivent-ils être indépendants ?** Les deux entrées doivent être indépendantes, chacune sur un nombre fini de modes et d’énergie moyenne finie. Les modes au sein d’une même entrée peuvent être intriqués.

**Quelle collision minimale subsiste dans une fibre du cycle 17 si un mot a la fréquence p ?** Avec K mots possibles, les K−1 autres minimisent la somme de leurs carrés en se partageant 1−p également. La collision totale vaut donc au moins p²+(1−p)²/(K−1) pour K > 1.

## En mots simples

Deux faisceaux traversent une lame qui détourne une partie de chacun vers la même sortie. On connaît le désordre de chaque faisceau, mais les différents modes d’un même faisceau peuvent être liés. Pour obtenir la borne la plus basse, on compare les faisceaux à des sources thermiques ayant exactement leurs niveaux de désordre. Si une paire faisait mieux, on pourrait pousser cette amélioration jusqu’à une situation où les sources seraient elles-mêmes thermiques. La paire thermique atteint justement la borne.

## Ce qui a débloqué

- **Familles** — variations, contradiction
- **Sphère de départ** — information
- **Transformation** — Chercher une violation minimale après pénalisation et caractériser la limite des états qui la réaliseraient.
- **Sphère d’accueil** — analyse
- **Outil** — Minimisation pénalisée et interpolation de comparaisons entre formes quadratiques. — ancrage : « Les auteurs supposent une violation stricte, ajoutent des pénalités pour obtenir un minimum et interpolent quatre comparaisons de formes quadratiques. »
- **Hypothèse qui rend l’outil applicable** — Les deux entrées sont indépendantes, avec un nombre fini de modes et une énergie moyenne finie. — ancrage : « Les deux entrées doivent être indépendantes, chacune sur un nombre fini de modes et d’énergie moyenne finie. »
- **Forme d’obstacle levé** — Exclure qu’un autre état fasse mieux que les états thermiques aux mêmes entropies. — ancrage : « Lorsque la pénalité sur le quatrième moment disparaît, les équations d’équilibre imposent des limites thermiques, incompatibles avec la violation. »
- **Ce que l’outil ne donne pas** — Dans le comptage des collisions, le calcul du minimum à une fréquence donnée permet seulement d’écarter certaines répartitions.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une lame séparatrice mélange deux faisceaux lumineux. Si l’on connaît l’entropie de chacun, quelle est la plus petite entropie possible à une sortie ? Le manuscrit unique de cette famille, signé OpenAI le 24 septembre 2026, compare chaque faisceau à une lumière thermique de même entropie. À entropies d’entrée fixées, deux faisceaux thermiques indépendants atteignent le minimum, même lorsque leurs températures diffèrent. [M1, p. 2, théorème 1.1 et cas d’égalité.] [Manuscrit dans sa version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-entropy-photon-number-inequality-September-24-2026/paper.pdf)

Chaque entrée a le même nombre fini de modes $n\geq1$ et un nombre total moyen de photons fini. Les deux entrées sont indépendantes, avec état conjoint $\rho_A\otimes\rho_B$. Les modes d’une même entrée peuvent être intriqués. Pour une entropie de von Neumann $S(\rho)=-\operatorname{Tr}(\rho\log\rho)$ en logarithmes naturels, le nombre thermique équivalent par mode est $\nu(\rho)=g^{-1}(S(\rho)/n)$, où $g(t)=(t+1)\log(t+1)-t\log t$ et $0\log0=0$. Pour toute transmissivité $0\leq\eta\leq1$, les modes retenus ont pour opérateurs d’annihilation $c_j=\sqrt{\eta}\,a_j+\sqrt{1-\eta}\,b_j$. Leur état réduit $\rho_C$ vérifie

$$
\nu(\rho_C)\ \geq\ \eta\,\nu(\rho_A)+(1-\eta)\,\nu(\rho_B).
$$

Le paramètre $n$ compte les modes. Même à un seul mode, le nombre de photons peut prendre toute valeur entière positive ou nulle. Pour une entrée thermique de moyenne 2, un port dans le vide et $\eta=1/2$, le mélange thermique a pour moyenne 1. Son entropie à un mode vaut exactement $g(1)=2\log 2$. Le corollaire 1.2 donne, à entropie d’entrée fixée, le minimum exact pour tout nombre fini d’atténuateurs thermiques identiques avec environnement thermique produit indépendant. Le corollaire 7.1 en déduit, dans le cas de pertes pures, la région des débits classiques pour deux récepteurs dégradés sous contrainte moyenne de photons, sans rétroaction ni coopération. [M1, p. 2, corollaire 1.2, p. 7, proposition 2.3, et p. 26–27, corollaire 7.1.]

## L’étape qui passe aux profils de circuits

**Dans la preuve de M1.** Les auteurs supposent une violation stricte, ajoutent des pénalités pour obtenir un minimum et interpolent quatre comparaisons de formes quadratiques. Lorsque la pénalité sur le quatrième moment disparaît, les équations d’équilibre imposent des limites thermiques, incompatibles avec la violation. Un ingrédient de l’interpolation est élémentaire et se détache de l’optique. Pour deux coûts $a,b>0$ et une somme fixée $u+v=z$, le minimum de $a|u|^2+b|v|^2$ vaut $\frac{ab}{a+b}|z|^2$. Il est atteint pour $u=bz/(a+b)$ et $v=az/(a+b)$. Autrement dit, on sait borner la somme des carrés avant de connaître le partage exact d’une masse. [M1, p. 8, théorème 3.1, p. 9, équation (3.5) et calcul qui suit, p. 25–26, §6.2.]

**Dans le laboratoire.** CYC-0017 tire uniformément deux fonctions distinctement dénombrées dans la boule des circuits, de façon indépendante et avec remise. Chaque fonction donne un mot de $k$ coefficients cubiques observés. Si $p_y$ est la probabilité du mot $y$ et $K=2^k$, les deux tirages coïncident avec probabilité $\sum_y p_y^2$. Le cycle étudie l’excès normalisé $X=K\sum_y p_y^2-1$ et cherche à établir $X\leq1/16$ aux longueurs et budgets prescrits. Sa preuve contient déjà un contrôle nécessaire à partir d’une seule fréquence. [Démonstration du cycle, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Transfert.** Fixons la fréquence $p$ d’un mot. Les $K-1$ autres se partagent une masse $1-p$. En itérant le minimum de M1 avec un coût initial 1 par mot, le coût de réunir $r$ mots devient $1/r$. La contribution des autres mots à la collision est donc au moins $(1-p)^2/(K-1)$, avec égalité quand ils sont équiprobables. On retrouve ainsi le contrôle du cycle

$$
X\ \geq\ K\left(p^2+\frac{(1-p)^2}{K-1}\right)-1
       =\frac{(Kp-1)^2}{K-1}.
$$

**Contre-épreuve.** Sur la boule à quatre entrées et quatre portes au plus, le laboratoire donne 8 360 et 5 264 fonctions pour les deux valeurs du seul bit observé. Avec $K=2$ et $p=8360/13624$, il reste un seul autre mot. Le minorant est donc exact. Les deux calculs donnent $2(8360^2+5264^2)/13624^2-1=(2p-1)^2=149769/2900209<1/16$. Pour plus de deux mots, la répartition réelle de la masse restante peut augmenter la collision. Un minorant supérieur au seuil permettrait d’écarter une taille, tandis qu’un minorant inférieur laisse la question ouverte. À 52 entrées et 104 portes, le nombre absolu de réalisations par mot donné par le cycle laisse justement inconnues les fréquences requises. [Effectifs, tailles et portée du témoin](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Verdict.** La minimisation scalaire de M1 redonne le test nécessaire d’une fibre de CYC-0017. La borne supérieure sur les collisions de toute la boule et la question P contre NP restent ouvertes.

**Vérifications.** Lecture ciblée du PDF de 32 pages et de son texte paginé, avec examen des énoncés, de la stratégie variationnelle et du passage à la limite. Les pages 2 et 9 ont été relues sur les images rendues à 200 dpi pour contrôler les pondérations, le sens de l’inégalité et les conditions d’égalité. Le calcul sur deux fibres a été refait en arithmétique rationnelle à partir des effectifs publiés par le laboratoire. L’index de formalisation fourni ne comporte aucune entrée au titre de ce manuscrit. La lecture et la contre-lecture ont été faites par un seul lecteur, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du [manuscrit, p. 30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-entropy-photon-number-inequality-September-24-2026/paper.pdf#page=30) et les passages de preuve indiqués pour chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| W. N. Anderson, Jr. et R. J. Duffin, *Series and parallel addition of matrices* | 1969 | Somme parallèle pour minimiser le coût d’un partage de formes quadratiques. M1, p. 9 (réf. 1). | à verser |
| E. A. Carlen et J. Maas, *Gradient flow and entropy inequalities for quantum Markov semigroups with detailed balance* | 2017 | Moyenne logarithmique dépendant de la fréquence dans la comparaison de formes. M1, p. 20, 23 (réf. 5). | à verser |
| V. Giovannetti, S. Guha, S. Lloyd, L. Maccone, J. H. Shapiro et H. P. Yuen, *Classical capacity of the lossy bosonic channel: the exact solution* | 2004 | Capacité à un récepteur pour le cas limite du corollaire de diffusion. M1, p. 30 (réf. 18). | à verser |
| S. Guha, B. I. Erkmen et J. H. Shapiro, *The entropy photon-number inequality and its consequences* | 2008 | Paramétrage des états thermiques par le nombre de photons à entropie donnée. M1, p. 8 (réf. 20). | à verser |
| S. Guha, J. H. Shapiro et B. I. Erkmen, *Classical capacity of bosonic broadcast communication and a minimum output entropy conjecture* | 2007 | Réciproque pour le canal à deux récepteurs, complétée par la borne à entrée vide. M1, p. 27–28 (réf. 21). | à verser |
| G. Herglotz, *Über Potenzreihen mit positivem, reellen Teil im Einheitskreis* | 1911 | Représentation intégrale d’une fonction holomorphe à partie imaginaire positive. M1, p. 11 (réf. 22). | à verser |
| F. Kubo et T. Ando, *Means of positive linear operators* | 1980 | Calcul des moyennes d’opérateurs qui préservent les comparaisons. M1, p. 9 (réf. 25). | à verser |
| A. Lesniewski et M. B. Ruskai, *Monotone Riemannian metrics and relative entropy on noncommutative probability spaces* | 1999 | Métrique duale sur les perturbations obtenue par la hessienne de l’entropie relative. M1, p. 17 (réf. 26). | à verser |
| D. Petz et G. Toth, *The Bogoliubov inner product in quantum statistics* | 1993 | Produit scalaire sur les observables dans le calcul différentiel de l’entropie. M1, p. 17 (réf. 27). | à verser |
| M. E. Shirokov, *Entropy characteristics of subsets of states. I* | 2006 | Compacité et continuité de l’entropie sous une contrainte d’énergie. M1, p. 6 (réf. 29). | à verser |
| H. Umegaki, *Conditional expectation in an operator algebra, IV (Entropy and information)* | 1962 | Entropie relative qui donne le principe variationnel thermique. M1, p. 6 (réf. 31). | à verser |
| A. Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints* | 2016 | Continuité de l’entropie sous contrainte d’énergie lors du passage à la limite. M1, p. 6 (réf. 32). | à verser |
| J. Yard, P. Hayden et I. Devetak, *Quantum broadcast channels* | 2011 | Codage par superposition à alphabet fini pour les débits réalisables. M1, p. 28 (réf. 33). | à verser |
| G. De Palma et S. Huber, *The conditional entropy power inequality for quantum additive noise channels* | 2018 | Générateur de relaxation thermique mobilisé au point de minimum régularisé. M1, p. 23 (réf. 9). | à verser |
| S. Huber, R. König et A. Vershynina, *Geometric inequalities from phase space translations* | 2017 | Production d’entropie pour le générateur de relaxation en espace des phases. M1, p. 23 (réf. 23). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-273/README.md`](../../../fiches/openai-math-273/README.md)
