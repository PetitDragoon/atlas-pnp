---
aliases:
  - "Famille 352 · Une singularité du flot de Calabi et deux seuils vérifiables"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-352/README.md"
---

# Famille 352 · Une singularité du flot de Calabi et deux seuils vérifiables

Statut — Appui local de vérification pour CYC-0041  
Relevé — 2026-11-28  
Mots-clés — flot de Calabi, courbure scalaire, arithmétique d’intervalles, arrondi dirigé  
Concepts — verification, borne, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Une évolution peut-elle devenir singulière en temps fini dans une classe qui contient pourtant une métrique de courbure scalaire constante ?** En dimension complexe dix, une métrique initiale lisse de cette classe développe une singularité en un point fixe. La construction suit un profil radial dont la correction sur l’espace compact reste d’ordre inférieur au terme divergent.

**Quelle singularité le flot de Calabi peut-il développer dans la classe de Fubini–Study ?** Sur l’espace projectif complexe de dimension dix, le manuscrit construit une métrique initiale lisse dont la courbure scalaire en un point diverge comme une constante positive fois (T−t)⁻¹ᐟ² à un temps fini T.

**Dans quel sens faut-il arrondir les termes pour certifier la marge à 49 entrées ?** On retranche la borne supérieure des termes soustraits à la borne inférieure du premier terme. La marge obtenue dépasse 0,003081626410, au-dessus du seuil publié de 0,003081626.

## En mots simples

Une même classe de géométries contient une forme dont la courbure est constante. Cela laisse ouverte la question de ce qui arrive si l’évolution part d’une autre forme de la classe. La symétrie permet de chercher un profil qui dépend seulement de la distance au centre. On raccorde ses deux parties, puis on vérifie que la correction nécessaire sur l’espace compact est trop petite pour empêcher la courbure de diverger au centre.

## Ce que démontre le manuscrit

Le flot de Calabi fait évoluer une métrique kählérienne à partir de l’écart entre sa courbure scalaire et la courbure moyenne. Peut-il cesser d’être lisse en temps fini alors que la même classe contient une métrique de courbure scalaire constante ? L’unique manuscrit de la famille construit une donnée initiale pour laquelle cela arrive. Sur l’espace projectif complexe $\mathbb{CP}^{10}$, il existe une forme kählérienne lisse invariante sous $U(10)$, dans la classe de Fubini–Study, dont le flot lisse maximal existe sur $[0,T_*)$, avec $0<T_*<\infty$. En un point fixe $p$, sa courbure scalaire est équivalente à $a(T_*-t)^{-1/2}$ quand $t$ tend vers $T_*$ par valeurs inférieures, pour une constante $a>0$. Cet exemple réfute la conjecture d’existence lisse globale de Chen. En prenant le produit avec un facteur kählérien compact connexe à courbure scalaire constante, on conserve le même temps maximal. On obtient ainsi un exemple en chaque dimension complexe $n\ge10$, sur $\mathbb{CP}^{10}\times\mathbb{CP}^{n-10}$. La donnée initiale est une métrique lisse, sans paramètre de longueur binaire dans l’énoncé. [M1, p. 1, théorème 1.1 et p. 1–2, corollaire 1.2]. [Prépublication d’OpenAI du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/paper.pdf)

La symétrie ramène la construction à un profil radial. Les auteurs raccordent une solution issue de l’origine à une autre définie jusqu’à l’infini, puis corrigent le profil sur la variété compacte. La correction est d’ordre strictement inférieur au terme qui diverge à l’origine. Le profil $G$ vérifie $G'(0)<0$, ce qui donne $a=-110G'(0)>0$. Une continuation lisse bornerait la courbure au point $p$, d’où la contradiction. [M1, p. 9, lemme 2.3, p. 10, théorème 3.1, p. 17, §3.4 et p. 41, preuve du théorème 1.1.]

## Ce qui a débloqué

- **Familles** — construction, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — L’invariance par rotations transforme le problème d’évolution d’une métrique en un problème de raccordement pour un profil radial.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — La construction raccorde deux solutions radiales, puis corrige le profil sur l’espace compact. — ancrage : « Les auteurs raccordent une solution issue de l’origine à une autre définie jusqu’à l’infini, puis corrigent le profil sur la variété compacte. »
- **Hypothèse qui rend l’outil applicable** — La symétrie de la métrique permet de travailler avec un seul profil radial. — ancrage : « La symétrie ramène la construction à un profil radial. »
- **Forme d’obstacle levé** — Il faut que le terme singulier subsiste après la correction qui produit une métrique sur l’espace compact. — ancrage : « La correction est d’ordre strictement inférieur au terme qui diverge à l’origine. »
- **Ce que l’outil ne donne pas** — Le certificat numérique transféré encadre deux marges suffisantes. Le contrôle du solde réel exige une estimation supplémentaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## La partie du certificat qu’on peut réutiliser

Pour raccorder les solutions, les auteurs doivent contrôler **tout** un carré de paramètres de rayon $R=5\cdot10^{-10}$. Pour chaque paramètre du carré, ils garantissent que la solution radiale normalisée $p(s)$ vérifie $1+p(s)>0$ sur $[0,56]$. Au point de raccord, la coordonnée réelle est bornée en valeur absolue par $0{,}25R$ et l’écart des deux autres coordonnées au paramètre choisi par $0{,}13R$ en norme maximale. Le certificat représente les intervalles par deux entiers sur un dénominateur commun $2^{256}$. Chaque arrondi agrandit l’intervalle. Les estimations analytiques de l’annexe A justifient séparément les erreurs de troncature et de linéarisation. [M1, p. 41, proposition A.1, p. 42, §A.1 et p. 50, §A.8.]

**Fait du laboratoire.** À 49 et 52 entrées, CYC-0041 publie deux marges suffisantes pour contrôler le reste signé dans une population de fonctions booléennes. Leur validité dépend du sens de l’arrondi. L’audit local donne les expressions rationnelles et les seuils retenus. [Audit de CYC-0041, « Marges suffisantes et reste signé »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041-audit.md)

**Transfert testé.** J’ai appliqué aux deux soustractions du laboratoire la grille de M1. Chaque rationnel est encadré par les deux multiples voisins de $2^{-256}$. Pour minorer une différence, on retranche la borne haute du second terme à la borne basse du premier. Voici les encadrements obtenus, élargis vers l’extérieur à douze décimales pour être lisibles.

| Entrées | Marge à encadrer | Encadrement obtenu | Seuil publié |
|---|---|---|---|
| 49 | $0{,}00432080436-0{,}000001661666-(3/5)(19/9212)$ | $[0{,}003081626410,\ 0{,}003081626411]$ | $0{,}003081626$ |
| 52 | $0{,}00406309107-(3/5)(2/1105)$ | $[0{,}002977118219,\ 0{,}002977118220]$ | $0{,}002977118$ |

**Verdict.** Les deux seuils publiés sont strictement inférieurs aux bornes basses certifiées. Le procédé de M1 reproduit donc une étape arithmétique déjà close de CYC-0041. Établir que le solde réel des fonctions respecte ces seuils demanderait encore une estimation de leur contribution signée. [Bilan scientifique de CYC-0041](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041.md)

**Contrôles et portée.** Lecture ciblée du texte paginé, avec confrontation aux images des pages PDF 1, 41, 42 et 50. J’ai recalculé en fractions exactes les deux majorants finaux de M1, $0{,}2315396<0{,}25$ et $0{,}0901084<0{,}13$, ainsi que les deux marges du tableau pour vérifier leur inclusion. Ces calculs ne rejouent ni le programme complet de l’annexe B ni la construction analytique. L’index de formalisation fourni ne contient pas d’entrée au titre du manuscrit. La contre-lecture des signes, des quantificateurs et des liens a été faite par le rédacteur seul. Aucun audit indépendant de cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 54](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-finite-time-singularity-of-Calabi-flow-on-projective-space-September-24-2026/paper.pdf#page=54) et les passages où chaque travail intervient.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Miguel Abreu, [*Kähler geometry of toric varieties and extremal metrics*](https://doi.org/10.1142/S0129167X98000282) | 1998 | M1, réf. 1, p. 2,4. La formule de courbure scalaire en coordonnées toriques intervient dans la réduction à une équation radiale. | à verser |
| Eugenio Calabi, [*Métriques kählériennes et fibrés holomorphes*](https://doi.org/10.24033/asens.1367) | 1979 | M1, réf. 3, p. 2,4. Le choix d’un potentiel radial réduit la métrique invariante à un profil. | à verser |
| Xiuxiong Chen et Weiyong He, [*On the Calabi flow*](https://arxiv.org/abs/math/0603523) | 2008 | M1, réf. 7, p. 41. L’unicité locale lisse identifie la solution construite au flot sans restriction de symétrie. | à verser |
| Hongjie Dong et Hong Zhang, [*Schauder estimates for higher-order parabolic systems with time irregular coefficients*](https://doi.org/10.1007/s00526-014-0777-y) | 2015 | M1, réf. 9, p. 23. L’estimation parabolique sur cylindre fixe borne les dérivées spatiales d’ordre maximal. | à verser |
| Victor Guillemin, [*Kaehler structures on toric varieties*](https://doi.org/10.4310/jdg/1214455538) | 1994 | M1, réf. 11, p. 2,4. Le potentiel symplectique donne les coordonnées duales utilisées pour calculer la courbure. | à verser |
| Weiyong He et Yu Zeng, [*The Calabi flow with rough initial data*](https://doi.org/10.1093/imrn/rnz050) | 2021 | M1, réf. 12, p. 27. La construction d’une paramétrix pour le noyau de chaleur d’ordre supérieur sert de modèle au calcul en espace entier. | à verser |
| Lars Hörmander, [*Hypoelliptic differential operators*](https://doi.org/10.5802/aif.117) | 1961 | M1, réf. 13, p. 23. L’hypoellipticité rend lisse le reste qui satisfait l’équation homogène. | à verser |
| Hong Huang, [*The Cauchy problem for fully nonlinear parabolic systems on manifolds*](https://arxiv.org/abs/1506.05030v8) | 2026 | M1, réf. 14, p. 25. L’existence et l’unicité à échelle fixe donnent la solution linéaire à donnée initiale nulle. | à verser |
| Andrew D. Hwang et Michael A. Singer, [*A momentum construction for circle-invariant Kähler metrics*](https://doi.org/10.1090/S0002-9947-02-02965-3) | 2002 | M1, réf. 15, p. 2,4. La coordonnée de moment permet d’écrire le profil et ses conditions aux deux orbites spéciales. | à verser |
| Tosio Kato, [*Perturbation Theory for Linear Operators*](https://doi.org/10.1007/978-3-642-66282-9) | 1995 | M1, réf. 16, p. 30. Les propriétés de la résolvante et du spectre compact isolent les modes du problème linéarisé. | à verser |
| N. S. Nedialkov, K. R. Jackson et G. F. Corliss, [*Validated solutions of initial value problems for ordinary differential equations*](https://linkinghub.elsevier.com/retrieve/pii/S0096300398100838) | 1999 | M1, réf. 19, p. 10. L’intégration de Taylor validée fournit le cadre du certificat numérique du raccord. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-352/README.md`](../../../fiches/openai-math-352/README.md)
