---
aliases:
  - "Famille 258 · De la conjecture de Gersten à un modèle cubique fini"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-258/README.md"
---

# Famille 258 · De la conjecture de Gersten à un modèle cubique fini

Statut — Appui local à la condition de fermeture de CYC-0044, déjà démontrée dans le laboratoire.

Relevé — 2026-11-28

Mots-clés — groupes à une relation, hyperbolicité, complexes cubiques spéciaux, différence modulo deux, cercle XOR

Concepts — transfert, affine, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Pour un groupe défini par une seule relation, quelle obstruction faut-il exclure pour obtenir un modèle fait d’un nombre fini de cubes après passage à un sous-groupe d’indice fini ?** Il faut écarter toute copie fidèle d’un des groupes à deux générateurs dont la relation conjugue deux puissances non nulles, décrits dans M1. M1 obtient alors l’hyperbolicité et M2 construit le modèle cubique pour un sous-groupe d’indice fini.

**Quelle obstruction de sous-groupe le premier manuscrit écarte-t-il avant de conclure à l’hyperbolicité ?** Pour un groupe de type fini à une relation, il faut exclure tous les sous-groupes BS(m,n) avec m et n entiers non nuls.

**Pourquoi le bit remonté au bout d’un tour de CYC-0044 dépend-il seulement de la parité des différences ?** Chaque arête ajoute son bit modulo deux. Le dernier état est le premier augmenté du XOR de toutes les étiquettes, qui doit donc être nul pour refermer.

## En mots simples

Une seule relation entre des générateurs laisse ouvertes de nombreuses géométries possibles. Une certaine famille de sous-groupes empêche les triangles de rester uniformément minces. En son absence, on peut décomposer le groupe et conserver cette minceur en réassemblant les morceaux. On peut ensuite passer à un sous-groupe d’indice fini et le représenter au moyen d’un complexe fait d’un nombre fini de cubes.

## Ce qui a débloqué

- **Familles** — décomposition, géométrisation
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Remonter la hiérarchie de Magnus en conservant l’hyperbolicité dans le cas du relateur non trivial sans puissance propre. — ancrage : « Pour un relateur non trivial qui n’est pas une puissance propre, la preuve décompose le groupe selon Magnus et montre comment l’hyperbolicité se conserve quand on remonte cette décomposition. »
- **Hypothèse qui rend l’outil applicable** — Écarter les sous-groupes de Baumslag–Solitar pour toutes les paires d’exposants non nuls. — ancrage : « Pour un groupe de type fini à une relation, il faut exclure tous les sous-groupes BS(m,n) avec m et n entiers non nuls. »
- **Forme d’obstacle levé** — Obtenir l’hyperbolicité jusque dans les groupes terminaux nécessaires à la construction cubique. — ancrage : « M2 emploie M1, notamment pour obtenir l’hyperbolicité des groupes à une relation qui apparaissent au bout de sa décomposition. »
- **Ce que l’outil ne donne pas** — Les tailles des témoins ne sont pas chiffrées en fonction de la présentation.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les deux manuscrits établissent

**M1. Qu’est-ce qui empêche un groupe à une relation d’être hyperbolique ?** On se donne un alphabet fini de générateurs \(X\) et un mot \(r\) dans le groupe libre sur \(X\). On impose l’unique relation \(r=1\). L’hyperbolicité signifie qu’il existe une épaisseur fixe, propre au groupe muni de ses générateurs, telle que chaque côté de tout triangle géodésique reste à cette distance des deux autres côtés réunis. M1 démontre que le groupe obtenu est hyperbolique dès qu’il ne contient aucun sous-groupe isomorphe à \(BS(m,n)=\langle a,t\mid ta^m t^{-1}=a^n\rangle\), pour **tous** les entiers \(m,n\) non nuls, de signes quelconques. Le cas \(m=n=1\) exclut déjà \(\mathbb Z^2\). Le mot vide et les puissances propres sont admis. Pour un relateur non trivial qui n’est pas une puissance propre, la preuve décompose le groupe selon Magnus et montre comment l’hyperbolicité se conserve quand on remonte cette décomposition. [M1, p. 2, théorème 1.1, p. 4, §1.2, et p. 50, preuve finale](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Baumslag-Solitar-free-one-relator-groups-are-hyperbolic-September-25-2026/paper.pdf)

**M2. Quelle géométrie obtient-on une fois l’hyperbolicité acquise ?** Pour tout \(X\) fini et tout \(r\), si le groupe \(G=\langle X\mid r\rangle\) est hyperbolique, il possède un sous-groupe \(H\) d’indice fini qui est le groupe fondamental d’un complexe cubique fini, connexe, à courbure non positive. Ce complexe admet une isométrie locale cubique dans le complexe de Salvetti associé à un graphe simplicial fini. C’est le sens précis de *virtuellement compact spécial*. Les témoins dépendent de \(G\). Les énoncés principaux ne chiffrent ni l’indice ni la taille du complexe en fonction du nombre de générateurs et de la longueur de \(r\). M2 emploie M1, notamment pour obtenir l’hyperbolicité des groupes à une relation qui apparaissent au bout de sa décomposition. Avec les résultats de Kielak et Linton, les deux textes obtiennent aussi un sous-groupe d’indice fini ayant un noyau libre et un quotient contenu dans \(\mathbb Z\). Le noyau peut être de rang infini et le quotient trivial. [M2, p. 1, théorème 1.1, p. 5, proposition 2.2, et p. 139, corollaire 18.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virtual-compact-specialness-of-hyperbolic-one-relator-groups-September-25-2026/paper.pdf)

## Le passage de preuve qui rejoint CYC-0044

**Dans M2.** La construction de parois doit prolonger un étiquetage binaire autour d’un cycle extérieur. La preuve de la proposition 17.6 additionne deux contributions impaires sur ce cycle. Leur somme a un total nul modulo deux. On choisit alors librement une première étiquette et on retrouve les suivantes à partir des différences prescrites entre voisines. Au terme du tour, on retrouve l’étiquette initiale. Les deux choix possibles de la première étiquette se traduisent par le retournement de toutes les étiquettes du tour. [M2, p. 128, preuve de la proposition 17.6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virtual-compact-specialness-of-hyperbolic-one-relator-groups-September-25-2026/paper.pdf#page=128)

**Dans le laboratoire.** Pour un mot public fixé, chaque segment reconnu de CYC-0044 impose une égalité ou une opposition entre deux états privés. Sur un cercle de \(k=rd\) chemins, avec \(r\ge2\) et \(d\) positif impair, chaque paire de ports publics sert \(d\) fois. Les agents démontrent que le mot admet un prolongement exactement lorsque ses \(2r\) bits ont une parité paire. [Démonstration du cycle, §3 et §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

**Transfert.** Écrivons \(b_i\) pour la différence prescrite sur l’arête \(i\) et \(s_i\) pour le bit du sommet à son départ. Dans M2, \(b_i\) vient de la paroi. Dans CYC-0044, il vaut \(u_j\oplus v_j\) sur un segment et zéro sur une liaison d’égalité. Dans les deux cas, la propagation \(s_{i+1}=s_i\oplus b_i\) donne, après un tour de \(L\) arêtes, \(s_L=s_0\oplus\bigoplus_{i=0}^{L-1}b_i\). Cela fournit un témoin pour chaque choix de \(s_0\) si le total est nul et un certificat de contradiction si le total vaut un. Sur un graphe ayant plusieurs cycles indépendants, chacun demande son contrôle de fermeture. Une disjonction entre deux états peut autoriser trois couples sur quatre, alors qu’une différence fixée en autorise exactement deux. Le transfert s’arrête donc aux arêtes portant les différences reconnues. La découverte de ces arêtes dans le DIMACS et le coût de préparation relèvent du laboratoire. [Résultats et limites de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Contrôle sur les clauses.** J’ai repris le générateur du laboratoire avec \(r=2,d=1\) et évalué directement les 20 clauses sur les \(2^{4+6}=1\,024\) affectations des quatre bits publics et des six bits privés. Chacun des huit mots pairs a exactement deux prolongements, chacun des huit mots impairs en a zéro. Ainsi \(0011\) se prolonge de deux façons et \(0001\) produit une contradiction à la fermeture. L’énumération vérifie ces comptes sur cette seule taille. [Générateur du cercle testé](../../../laboratoire/07_EXPERIMENTS/CYC-0044/instances44.py)

**Verdict.** La famille apporte une seconde occurrence démontrée du mécanisme qui justifie le test de parité de CYC-0044. Ce rapprochement porte sur l’étape de reconstruction des états. Il laisse ouverts la reconnaissance de relations booléennes générales et le coût de décision de SAT.

**Portée de la lecture.** Relecture ciblée des introductions, des conclusions et des passages de preuve cités dans les textes paginés des deux originaux (53 et 145 pages PDF). Contrôle sur les images à 200 dpi du théorème 1.1 de chaque manuscrit et du calcul de la proposition 17.6. La contre-lecture a porté sur les signes autorisés dans \(BS(m,n)\), le rang du noyau et la nécessité de fermer chaque cycle. L’index Lean fourni à la révision indiquée ne répertorie aucun des deux titres. Aucune compilation Lean ni reproduction de la démonstration géométrique complète n’a été effectuée. La lecture et l’énumération sont du même lecteur, sans audit indépendant de cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Baumslag-Solitar-free-one-relator-groups-are-hyperbolic-September-25-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Virtual-compact-specialness-of-hyperbolic-one-relator-groups-September-25-2026/paper.pdf). Le tableau retient les étapes décisives. La [liste complète des 68 travaux](../../../laboratoire/02_LITERATURE/famille-258-groupes-a-une-relation-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mladen Bestvina et Mark Feighn, *Addendum and correction to “a combination theorem for negatively curved groups”* | 1996 | Le critère de combinaison ramène l’hyperbolicité du groupe assemblé à l’expansion des anneaux. (M1 [1] · M1, p. 11) | à verser |
| Donald J. Collins, *Intersections of conjugates of Magnus subgroups of one-relator groups* | 2008 | Le théorème sur les intersections de conjugués borne les recouvrements non cycliques des groupes de bord. (M1 [4] · M1, p. 49) | à verser |
| Marco Linton, *Hyperbolic one-relator groups* | 2026 | La quasiconvexité des sous-groupes de Magnus contrôle les groupes de bord. M2 utilise aussi la réduction aux groupes terminaux de la tour. (M1 [13] · M1, p. 50 et M2, p. 5) | à verser |
| OpenAI, *Baumslag–Solitar-free one-relator groups are hyperbolic* | 2026 | M1 garantit l’hyperbolicité des groupes à une relation sans les sous-groupes exclus dans la construction de M2. (M2 [52] · M2, p. 5) | [[3 - Veille OpenAI Math/openai-math-258\|Fiche de famille]] |
| N. Bergeron et D. T. Wise, *A boundary criterion for cubulation* | 2012 | La séparation des paires de points du bord fournit l’action cubique propre et cocompacte. (M2 [7] · M2, p. 137) | à verser |
| I. Agol, *The virtual Haken conjecture* | 2013 | Une fois l’action cubique propre et cocompacte obtenue, le théorème donne la spécialité après passage à indice fini. (M2 [2] · M2, p. 137) | à verser |
| Dawid Kielak et Marco Linton, *Virtually free-by-cyclic groups* | 2024 | Le critère virtuellement libre-par-cyclique transforme le modèle spécial obtenu en corollaire structurel. (M1 [10] · M1, p. 51 et M2, p. 139–140) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-258/README.md`](../../../fiches/openai-math-258/README.md)
