# CYC-0064 · Formalisation du raccord au poids huit

Relecture indépendante du 28 novembre 2026 de la [proposition v1](../../05_PROOFS/DRAFTS/CYC-0064.md), SHA-256 `bd1adcc8d3e3061c673cbf1a277a8120e546a7b0fe53c77ab880b8bd4500ee54`. L’[énoncé figé](../../01_PROBLEM/cycle-0064/spec.md) a pour empreinte `934612a5fb4026c5d84fe964c4897519775b92a4f2de0fd0902b017d95e2fe3a`.

## Proposition et domaine

Soit \(F\) l’ensemble des orientations de `reseau(4)` à deux entrées et deux sorties par site, avec la liaison 0 orientée de A vers B. Écrivons \(s\sim t\) lorsqu’un chemin fini dans \(F\) relie \(s\) à \(t\) par inversions de cycles simples cachés, dirigés au moment du pas, de longueur au plus huit. La référence \(P\) porte le bit 1 sur les types 0 et 1. Pour \(D=\{0,\ldots,15\}\) et \(E=\{0,10\}\), la famille initiale est

\[
S=\{s\in F:(I_0,I_1,I_2,I_3)=(M,M,N,N),\ N=M\mathbin\triangle E,\ |M|=8,\ |M\cap E|=1\}.
\]

Les deux différences d’interfaces nulles imposent les égalités entre masques consécutifs et les deux autres imposent \(N=M\triangle E\). L’égalité \(|N|=|M|\) équivaut à \(|M\cap E|=1\). Il y a \(2\binom{14}{7}=6\,864\) choix initiaux pour \(M\). Chaque choix reste distinct sur les liaisons étiquetées. La proposition à contrôler est \(\forall s\in S,\ s\sim P\), avec \(|S|=1\,185\,581\,126\,728\). [Énoncé figé](../../01_PROBLEM/cycle-0064/spec.md)

## Quotas et classes horizontales

La liaison \(64k+4i+t\) est issue de \(A(i,k)\), où \(i=x+4y\). Le type 3 rejoint \(B(i,k-1)\), avec indices de couches modulo quatre. Le quota de bits horizontaux à 1 est donc \(2-\mathbf1_{I_k}(i)\) en \(A(i,k)\), et \(2-\mathbf1_{I_{k+1}}(j)\) en \(B(j,k)\). Le bit horizontal \(t=0\) de la cellule 0 de la couche 0 vaut 1. Pour les masques prescrits, l’orientation complète est en bijection avec le produit des quatre ensembles de mots horizontaux \(H_k(I_k,I_{k+1})\). Son inverse recolle les verticales prescrites aux mots choisis. [Générateur étiqueté](../../../experiences/reseau_glace.py) · [Noyau de CYC-0056](../CYC-0056/colonnes.cpp)

`Layer::enumerate` choisit, à chaque A, l’un des trois mots de somme 1 si sa verticale vaut 1, ou l’un des trois mots de somme 2 si elle vaut 0. Le test de lecture s’applique à la couche et à la cellule observées. Le quota résiduel de chaque B touché doit rester entre zéro et son nombre de voisins A restant à traiter. Tout mot réalisable survit à ces tests. Après le dernier voisin de chaque B, le quota résiduel vaut zéro. Chaque feuille donne un mot admissible et chaque mot admet une unique suite de choix étiquetés.

Les masques de support utilisés dans `partition` proviennent de cycles simples du graphe privé de la liaison 0. Si l’inversion d’un tel support donne un autre mot admissible à bords fixés, chacune des paires de bits incidentes sur le cycle contenait exactement un bit à 1. La bipartition A–B impose alors une entrée et une sortie à chaque sommet du cycle. Celui-ci est dirigé, et la réciproque vaut aussi. Le parcours de `partition` donne donc les composantes par mouvements horizontaux. Toute classe produit \(U=C_0\times C_1\times C_2\times C_3\) est connexe par mouvements d’une couche à la fois. Les quatre classes peuvent avoir des tailles différentes. Si un \(H_k\) est vide, la fibre produit est vide et `pour_chaque_classe` n’émet aucun sommet. [Implémentation des fibres](profil.cpp)

## Relèvement des unions

Pour tout \(M\) vérifiant \(|M\cap E|=1\), le vérificateur conserve les quatre bords \((M,M,N,N)\), y compris aux poids intermédiaires. Il essaie chacune des quatorze colonnes \(i\in D\setminus E\) dont le bit est initialement nul dans \(M\). Les quatre verticales portent alors le même bit dans cette colonne. Passer à \(M'=M\cup\{i\}\) inverse une verticale à chaque interface, tout en gardant \(N'=M'\triangle E\). Le programme vérifie sur le catalogue qu’un unique octogone caché possède ces quatre verticales et les quatre horizontales de type 0 de la même colonne. Sa partie horizontale à chaque couche a pour masque \(f_i=2^{4i}\).

Fixons ces masques et cette colonne. Dans la couche \(k\), `transfers` retient exactement les couples de classes \((C_k,C'_k)\) pour lesquels il existe un mot \(w_k\in C_k\) tel que \(w_k\mathbin{\rm XOR} f_i\in C'_k\), cette seconde classe étant calculée avec ses nouveaux bords. Si une classe cible manque, aucun tel couple n’est émis. `join` n’intervient que pour un quadruplet de ces couples établi sur le **même octogone**.

Soient un membre arbitraire \(s\) du produit source et un membre arbitraire \(t\) du produit cible. On peut préparer successivement, à partir de \(s\), les quatre témoins \(w_k\) dans leurs classes, en laissant fixes les verticales. On retourne ensuite l’octogone. Le mot complet obtenu respecte les quotas, car chacune de ses couches est celle d’un témoin cible et ses verticales sont les bords prescrits. Les deux états complets diffèrent exactement sur ce cycle simple, qui était donc dirigé. Une préparation horizontale dans le produit cible mène à \(t\). Chaque chemin est réversible, ce qui justifie les unions non orientées et l’examen du seul passage du bit 0 au bit 1. Les numéros de sommets utilisent les quatre indices de classes en bases mixtes, puis un décalage propre au masque. `construire_fibres` vérifie pour chaque ajout son rang dans la numérotation globale. Par induction sur les unions, deux sommets portant la même racine représentent des classes dont tous les membres sont mutuellement accessibles.

## Ancres et dénombrement

Une fois les unions achevées, `ancres` marque la racine de toute classe non vide de poids 1 ou 15. Tout état de ces deux secteurs, avec la lecture 1 ici imposée, rejoint \(P\) par la proposition v1 de CYC-0056. Ce résultat antérieur s’applique également aux ancres de la forme \((M,M,N,N)\) avec \(M\ne N\). Choisir dans la classe d’ancrage un mot complet puis relever le chemin jusqu’à ce mot suffit pour composer avec CYC-0056. [Proposition CYC-0056, § 3](../../05_PROOFS/DRAFTS/CYC-0056.md)

Le rejeu de `python3 -B laboratoire/07_EXPERIMENTS/CYC-0064/reproduire.py` donne 144 416 classes produits sur l’ensemble des poids du profil. Les racines ci-dessous sont limitées à celles qui rencontrent le poids huit.

| Ancres rencontrées | Racines | Classes produits initiales | Orientations initiales |
|---|---:|---:|---:|
| Aucune | 0 | 0 | 0 |
| Poids 1 seul | 0 | 0 | 0 |
| Poids 15 seul | 0 | 0 | 0 |
| Poids 1 et poids 15 | 2 | 39 028 | 1 185 581 126 728 |

Les 6 864 masques initiaux ont tous une classe. Une classe produit contribue \(\prod_k |C_k|\) orientations, et une racine rencontrant plusieurs classes ne figure qu’une seule fois dans la colonne des racines. Les contrôles de capacité précèdent le produit et l’addition des effectifs. Le calcul indépendant par matrices de rangées ferme les quatre rangées par une trace à étiquettes fixées. Chaque mot définit son unique masque de coupure entre la dernière et la première rangée. En multipliant les quatre effectifs de couche et en sommant sur \(M\), le rejeu de `python3 -B laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py` donne 935 872 198 154 orientations lorsque \(0\notin M\), et 249 708 928 574 lorsque \(0\in M\). Leur somme redonne le dénominateur du tableau. [Comptage par rangées](b_comptage.py) · [Vérificateur principal](reproduire.py)

## Hauteur optimale jusqu’à l’alignement

Posons \(A=\{z\in F:I_0(z)=I_1(z)=I_2(z)=I_3(z)\}\) et \(d(z)=\sum_k |I_k(z)\triangle I_{k+1}(z)|\). Pour chaque \(s\in S\), la deuxième affirmation du manuscrit est

\[
\min_{\gamma:s\leadsto A}\ \max_{z\in\gamma}d(z)=6.
\]

Le rejeu de `a.cpp` retrouve deux racines sur l’ensemble des 144 416 classes, toutes deux rencontrées au départ. Les classes des témoins ont les identifiants 48 435 et 81 122 dans cette numérotation. Le premier appartient à la racine de 73 880 classes avec \(0\in M\), le second à celle de 70 536 classes avec \(10\in M\). Le contrôle ventilé `c_colonnes.cpp` redonne respectivement 19 126 et 19 902 classes au poids huit. Les mouvements horizontaux et les quatorze tours de préparation fixent les deux bits exceptionnels et conservent le profil exact. Le relèvement précédent permet de préparer, dans la racine de tout départ, le **mot témoin complet** qui y figure. Pendant ce préfixe, le désaccord est constamment égal à 4, même si le poids commun des quatre interfaces change. [Certificat des deux témoins](a.cpp) · [Contrôle ventilé](c_colonnes.cpp)

J’ai recalculé les deux suffixes à partir des bits du mot sur 256 liaisons et des quatre supports inscrits dans `a.cpp`. À chaque pas les huit liaisons cachées forment un seul cycle dirigé de huit sites distincts dans l’état précédent. Les cinq états de chaque suffixe respectent la lecture et les 128 quotas. La translation de \((2,2)\) échange les bits de colonnes 0 et 10 et envoie la liaison 40 sur la liaison 0. Le bit 40 vaut 1 dans le premier témoin. L’admissibilité du second départ et des supports translatés a donc également été contrôlée sur les étiquettes originales. Le tableau donne les masques qui varient, \(I_0=I_1=M\) pendant chacun des deux suffixes.

| Étape | \(I_2,I_3\) pour \(M=\mathtt{522f}\) | \(I_2,I_3\) pour \(M=\mathtt{8f58}\) | Désaccord |
|---|---|---|---:|
| Départ préparé | `562e 562e` | `8b59 8b59` | 4 |
| 1 | `52ae 562e` | `ab58 8b59` | 6 |
| 2 | `52ae 52ae` | `ab58 ab58` | 4 |
| 3 | `522f 52ae` | `8f58 ab58` | 4 |
| 4 | `522f 522f` | `8f58 8f58` | 0 |

Ces suffixes donnent une majoration de 6 jusqu’à l’alignement. Pour la minoration, le [vérificateur de CYC-0059](../../../experiences/glace_barriere_desaccord.py), également rejoué, contrôle pour chacun des 903 supports que son action conserve le profil de départ ou crée un désaccord d’au moins 6. Tant qu’un chemin issu de \(S\) reste strictement au-dessous de 6, son profil reste donc égal à celui de départ, par récurrence. Il ne peut atteindre \(A\). L’égalité annoncée s’ensuit. Les quatre retournements sont ceux du suffixe après préparation. La suite du chemin de l’état aligné jusqu’à \(P\) bénéficie du théorème d’accessibilité de CYC-0056. La borne de hauteur démontrée ici s’arrête au premier alignement du chemin construit. [Barrière de la proposition CYC-0059](../../05_PROOFS/DRAFTS/CYC-0059.md) · [Raccord des masques égaux dans CYC-0056, § 2](../../05_PROOFS/DRAFTS/CYC-0056.md)

## Conclusion du contrôle

Les deux constructions établissent \(s\sim P\) pour chacun des départs comptés. La seconde établit aussi l’optimum de hauteur jusqu’aux masques égaux. Les deux racines décrivent le graphe de préparation, dont les mouvements conservent les deux bits exceptionnels. Le résultat porte sur le profil, la lecture et la période de l’énoncé figé. Cette formalisation mathématique et les vérifications finies exécutables documentent le niveau 3 visé.
