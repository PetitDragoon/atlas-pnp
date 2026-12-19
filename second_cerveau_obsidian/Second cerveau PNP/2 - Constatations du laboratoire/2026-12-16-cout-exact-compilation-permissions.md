---
aliases:
  - "Combien de portes faut-il pour compiler des permissions sur un hypergraphe ?"
origine: "laboratoire"
releve: "2026-12-16"
source: "fiches/2026-12-16-cout-exact-compilation-permissions.md"
---

# Combien de portes faut-il pour compiler des permissions sur un hypergraphe ?

Statut — Cadrage exploratoire interne, sans cycle ni niveau de validation. Démonstration à contre-auditer, antériorité ouverte.  
Relevé — 2026-12-16  
Mots-clés — SAT, DNNF, lecture unique, read-k, permissions, hypergraphe, traces, compilation, portes partagées, recollement, frontière, programmation dynamique, potentiel, 2-SAT  
Concepts — decision, coupure, recollement, borne, verification  
Format — 2026-12-16, Codex

## Questions et réponses

**Quel est le coût exact quand les contraintes portent sur des groupes de variables quelconques ?** On cherche le meilleur arbre binaire de regroupement des contraintes. Chaque ligne à réunir coûte un ET. Réduire plusieurs lignes à une seule coûte autant de OU qu’il y a de lignes à éliminer.

**Un circuit peut-il gagner des portes en changeant de regroupement selon le témoin ?** Dans les deux modèles étudiés, un arbre fixe atteint déjà le coût minimal. La preuve autorise pourtant un choix différent des branches du circuit pour chaque témoin.

**Que se passe-t-il si chaque paire de variables apparaît ensemble dans une contrainte ?** Sur \(n\) variables présentes, tout arbre de la construction utilise exactement \(2^n-1\) OU. Pour toutes les contraintes binaires, un autre calcul monotone de taille polynomiale existe si on autorise des lectures répétées.

## En mots simples

Chaque contrainte a sa propre table de permissions. Pour assembler deux morceaux, il faut leur faire choisir les mêmes valeurs sur les variables communes. On garde également les valeurs dont le reste du calcul aura besoin. Dès qu’une valeur ne sert plus, on peut réunir les lignes de table qui diffèrent seulement sur cette valeur.

Pour savoir si le partage des portes permet de faire mieux, on regarde les entrées où chaque table autorise un seul motif. Échanger deux calculs à une porte commune oblige cette porte à garder les mêmes contraintes et à fixer les mêmes valeurs sur sa frontière. La fréquence à laquelle on passe par la porte permet ensuite de compter aussi le travail des OU.

- **Familles** — transformation, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Par les mots, « DNNF » retrouve le [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|blocage sur le recollement]] et les [[2 - Constatations du laboratoire/2026-12-15-traces-decision-et-conflits-de-lecture|traces de décision]]. « traces conflits lecture » retrouve ces traces et la [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|fonction de décision par permissions]]. « états partagés » renvoie notamment aux fiches 63 et 64.

Par le sens, « Que coûte à un décideur une petite quantité de croisements entre contraintes binaires et équations linéaires ? » retrouve entre autres [[1 - Fiches de fond/16-coupures-affines|16]], [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|61]], [[1 - Fiches de fond/17-clauses-mixtes|17]] et les traces du 15 décembre. La fiche 16 distingue le coût des tables du temps de décision. Les traces donnent déjà un minorant exponentiel pour toutes les paires ou tous les triplets. « Que perd-on en remplaçant un bloc par un échantillon quand il faut rester exact face à toutes les contraintes qui pourront lui être ajoutées ? » retrouve [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|63]]. Deux extensions ne se recollent que si leurs choix sur les états partagés coïncident.

Les rapprochements à examiner restent les rectangles à partitions variables en compilation (Bova 2016), les lectures bornées sur les implicants minimaux (Jukna 2022) et les arbres de calcul des polynômes d’homomorphismes en arithmétique monotone (Komarath 2022). Aucune priorité revendiquée pour la formule exacte ou sa preuve.

## 1. Fonction, modèles et coût proposé

Soit \(H\) une famille finie non vide de supports \(T\), et \(V=\bigcup_{T\in H}T\) l’ensemble des \(n\) noms présents. Les variables de départ sont binaires. Une entrée du circuit est une collection de bits de permission indépendants \(z_{T,a}\), un pour chaque support et chaque motif \(a\in\{0,1\}^T\). On demande

\[
F_H(z)=\bigvee_{x\in\{0,1\}^V}\ \bigwedge_{T\in H} z_{T,x|_T}.
\]

Les tailles des supports sont quelconques. Un support vide a un seul bit. Si la famille entière est vide, la fonction est la constante vraie, de coût nul, et l’on s’arrête là.

Compter les portes ET et OU binaires d’un circuit acyclique à sortie unique, avec partage libre. Les entrées et les constantes sont gratuites. Une trace acceptante déplie à chaque utilisation les deux fils d’un ET et un fils vrai d’un OU. Le mot \(D_x\) permet seulement \(x|_T\) sur chaque \(T\). Ces mots sont exactement les OUI minimaux. Une trace sur \(D_x\) doit lire positivement chacun de ses bits à 1, puisque le retirer rendrait l’entrée négative.

On minimise la taille des circuits exacts dans chacun des deux modèles suivants.

1. Une DNNF admet des littéraux signés. Les deux fils de chaque ET utilisent syntaxiquement des ensembles disjoints de bits de permission. Cela interdit de lire deux fois un même bit dans une trace, car les deux lectures bifurqueraient à un ET.
2. Un circuit monotone admet seulement les permissions positives et les constantes en entrée. Pour chaque \(x\), on exige l’existence d’au moins une trace sur \(D_x\) sans répétition positive. Les autres traces restent libres.

Pour \(A\subseteq H\), poser \(V(A)=\bigcup_{T\in A} T\) et définir son bord par

\[
B(A)=V(A)\cap V(H\setminus A).
\]

Prendre un arbre binaire enraciné complet au sens où tout nœud interne a deux fils. Ses feuilles sont les supports, chacun une fois. Au sommet \(v\), écrire \(A_v\) pour les supports sous \(v\) et \(s_v=|B(A_v)|\). Définir l’ensemble de noms à traiter en \(v\) par

\[
L_v=
\begin{cases}
T & \text{à la feuille de support }T,\\
B(A_1)\cup B(A_2)&\text{au nœud de fils }1,2.
\end{cases}
\qquad w_v=|L_v|.
\]

On a \(B(A_v)\subseteq L_v\) et \(s_{\rm racine}=0\). Pour un arbre \(R\), définir

\[
E(R)=\sum_{v\ {\rm interne}}2^{w_v},\qquad
O(R)=\sum_{v\ {\rm quelconque}}(2^{w_v}-2^{s_v}).
\]

**Proposition.** Le minimum dans chacun des deux modèles vaut

\[
\boxed{\min_R\bigl(E(R)+O(R)\bigr).}
\]

Un arbre réalisant le minimum donne simultanément \(E(R)\) ET et \(O(R)\) OU. La minimisation porte sur leur somme. Les arbres qui minimisent séparément les deux coûts ne sont pas supposés identiques.

## 2. Construire le circuit d’un arbre

À chaque \(v\), produire une réponse par affectation de \(B(A_v)\). Elle dit si cette affectation s’étend à un témoin sur \(V(A_v)\) respectant les permissions de \(A_v\).

À la feuille, partir des \(2^{|T|}\) bits de la table. À un nœud interne, pour chacune des \(2^{w_v}\) affectations de \(L_v\), prendre le ET des réponses des deux fils aux restrictions correspondantes. Toute variable commune aux deux fils figure dans les deux bords. Deux témoins locaux choisis pour cette ligne coïncident donc sur leur intersection et se recollent. Les deux fils utilisent des familles disjointes de supports, même si les noms se recoupent.

Dans les deux cas, regrouper les lignes selon leur restriction à \(B(A_v)\). Un OU de \(m\) lignes coûte \(m-1\) portes binaires. On dépense ainsi \(2^{w_v}-2^{s_v}\) OU, y compris à une feuille où des noms peuvent être privés. La racine fournit la réponse unique. Le circuit est monotone et décomposable. Cela prouve la majoration, même pour un arbre réduit à une feuille.

## 3. Ce que fige le partage d’une porte

Choisir pour chaque \(D_x\) une trace où chaque permission positive requise apparaît exactement une fois. À une occurrence d’un sommet du circuit, appeler **portée** la famille des supports des lectures positives situées en dessous. Une occurrence sans lecture positive a une portée vide, y compris quand elle lit des littéraux négatifs.

**Échange.** Prendre deux occurrences d’un même sommet dans deux traces choisies et échanger leurs sous-arbres dans les deux sens. Les occurrences peuvent aussi se trouver dans une seule trace, où elles sont alors incomparables par acyclicité. Dans ce cas faire chaque remplacement à partir de la trace initiale. En monotone, chaque arbre obtenu est satisfaisable. Dans une DNNF, les littéraux du sous-arbre importé ne peuvent contredire le contexte. Aux ET ancêtres, toute branche sœur retenue utilise des bits disjoints de ceux de ce sommet. Les OU du chemin ne retiennent aucun autre fils.

Mettre à 1 exactement les bits lus positivement dans chaque arbre obtenu. Le circuit accepte et chaque support doit donc être représenté. Pour un support donné, les deux arbres avaient ensemble deux lectures positives avant échange et en ont encore deux après échange. Il en reste exactement une dans chacun. Il en résulte que les deux sous-arbres échangés avaient la même portée. Cette propriété inclut les occurrences vides. En particulier, à un ET donné, le statut vide ou non de chaque fils est fixe.

Pour une portée commune \(A\), le premier mélange doit admettre un témoin qui réalise les motifs de l’un des mots sur \(A\) et ceux de l’autre sur \(H\setminus A\). Les deux mots coïncident donc sur \(B(A)\). Enfin un sommet de portée non vide ne peut apparaître deux fois dans une même trace choisie, car un support de cette portée serait lu deux fois.

On peut maintenant élaguer les traces en ne gardant que les chemins vers les permissions positives. Un OU garde un fils, un ET en garde un ou deux. Conserver d’abord tous ces sommets, même unaires. Leur portée est bien définie dans le circuit sur l’ensemble des traces choisies. Après contraction des sommets unaires, la trace de \(x\) donne un arbre \(R_x\) du type considéré à la section 1.

## 4. Compter les OU malgré le partage

Tirer \(x\) uniformément dans \(\{0,1\}^V\). Pour un sommet \(g\) présent dans au moins une trace élaguée, de portée \(A\), considérer l’ensemble des projections distinctes

\[
P_g=\{x|_{V(A)}:g\text{ apparaît dans la trace élaguée de }x\},
\quad c_g=\frac{|P_g|}{2^{|V(A)|}},\quad \varphi_g=\frac1{c_g}.
\]

La probabilité \(p_g\) de passer par \(g\) est au plus \(c_g\), puisque toute projection a la même probabilité. L’accord sur le bord donne \(c_g\le 2^{-|B(A)|}\). À la sortie, le potentiel \(\varphi\) vaut 1. À une feuille positive \(z_{T,a}\), il vaut \(2^{|T|}\).

**OU.** Pour un fils utilisé \(i\), noter \(q_i\) la probabilité de traverser l’arête correspondante. On a \(q_i\le c_i\). Chaque fils utilisé a la portée de son parent, et les ensembles \(P_i\) couvrent \(P_g\), même si les fils peuvent aussi servir ailleurs. Ainsi \(\sum_i c_i\ge c_g\). La contribution d’un OU vaut zéro dans les traces qui ne le visitent pas. Son espérance sur **tous** les mots vérifie

\[
\sum_i q_i(\varphi_i-\varphi_g)
\ \le\ \sum_i\max(0,1-c_i/c_g)\ \le\ 1.
\]

En effet, si les deux termes sont positifs, leur somme vaut \(2-\sum_i c_i/c_g\le1\). S’il y en a au plus un de positif, la conclusion est immédiate. On omet toute arête jamais empruntée.

**ET à un seul fils conservé.** La portée reste la même et \(P_g\subseteq P_1\), donc \(\varphi_g-\varphi_1\ge0\).

**ET à deux fils conservés.** Les deux portées \(A_1,A_2\) partitionnent \(A\). Écrire \(V_i=V(A_i)\), \(B_i=B(A_i)\), \(s_i=|B_i|\), \(w=|B_1\cup B_2|\). Chaque projection du parent est déterminée par les deux projections des fils, d’où \(|P_g|\le |P_1||P_2|\). Comme \(V_1\cap V_2=B_1\cap B_2\), en posant \(u_i=\varphi_i/2^{s_i}\ge1\), on obtient

\[
\varphi_g\ge 2^{-|V_1\cap V_2|}\varphi_1\varphi_2
=2^w u_1u_2.
\]

Il en résulte deux inégalités. D’abord \(p_g2^w\le1\). Ensuite

\[
\varphi_g-\varphi_1-\varphi_2
\ge 2^w u_1u_2-2^{s_1}u_1-2^{s_2}u_2
\ge 2^w-2^{s_1}-2^{s_2}.
\]

La dernière expression avant minoration est croissante au sens large en chacun des \(u_i\ge1\), puisque \(w\ge s_i\).

**Somme.** Pour une trace élaguée, additionner les différences entre potentiel du parent et somme des potentiels des fils. Les sommets internes hors racine s’annulent. En isolant les OU, on trouve

\[
\sum_{\rm OU}(\varphi_{\rm fils}-\varphi_{\rm parent})
=\sum_{\rm ET}\left(\varphi_{\rm parent}-\sum_{\rm fils}\varphi_{\rm fils}\right)
+\sum_{T\in H}2^{|T|}-1.
\]

Après contraction des sommets unaires, les bords aux extrémités d’un chemin contracté sont les mêmes. Les termes \(-2^{s_i}\) des ET de bifurcation comptent alors une fois chaque sommet de \(R_x\) sauf la racine. Le \(-1\) paie la soustraction à la racine. Le membre de droite est donc au moins \(O(R_x)\). L’estimation par OU et l’absence de visite double donnent

\[
\#\mathrm{OU}\ \ge\ \mathbb E[O(R_x)].
\]

De même, sommer \(p_g2^w\le1\) sur les ET de bifurcation donne \(\#\mathrm{ET}\ge\mathbb E[E(R_x)]\). Additionner dans la même espérance puis minorer par le meilleur arbre prouve la proposition. Le circuit n’a eu à choisir ni arbre commun aux mots ni alternatives disjointes aux OU.

## 5. Quand chaque paire de noms est couverte

Supposer que chaque paire de noms distincts appartient à un support. Pour tout arbre \(R\), on a alors

\[
O(R)=2^n-1.
\]

Pour le voir, chaque nom est éliminé au plus bas ancêtre commun de toutes les feuilles qui le mentionnent, éventuellement la feuille elle-même. Les noms éliminés en \(v\) sont précisément \(L_v\setminus B(A_v)\). Deux noms ayant une feuille commune, leurs sommets d’élimination sont comparables dans l’ordre des ancêtres. Tous les sommets où l’on élimine au moins un nom forment donc une chaîne.

En un tel sommet \(v\), le bord contient exactement les noms éliminés strictement plus haut. Tout nom du bord y est éliminé plus haut, car il apparaît à l’extérieur. Réciproquement, un nom éliminé plus haut partage une feuille avec un nom éliminé en \(v\), donc apparaît sous \(v\) et aussi à l’extérieur. Les différences \(2^{w_v}-2^{s_v}\) se télescopent le long de la chaîne. Les autres sommets coûtent zéro OU.

**Choix de la racine.** Pour au moins deux supports, supprimer la racine et relier ses deux voisins. Dans l’arbre non enraciné obtenu, chaque sommet interne a trois bras. Sa largeur \(w_v\) compte les noms vus dans au moins deux bras, quel que soit le choix du bras parent. Remettre une racine sur une arête de bord de taille \(s\) ajoute \(2^s\) ET. De chaque côté de cette arête il y a au moins un support, et l’un des deux côtés voit tous les noms. Sinon deux noms absents de côtés opposés ne seraient couverts par aucun support commun. Le bord contient donc au moins autant de noms que le plus petit support, de taille \(a\). L’arête d’une telle feuille atteint ce minimum. D’où la forme équivalente, sur les arbres non enracinés \(U\) à feuilles étiquetées par les supports et à sommets internes de degré trois,

\[
2^n-1+2^a+\min_U\sum_{v\ {\rm interne}}2^{w_v}.
\]

Si aucun support ne contient tous les noms, le sommet d’élimination le plus bas traite les \(n\) noms et est interne. On peut enraciner sur une feuille de taille \(a<n\), auquel cas ce sommet diffère de la racine. Pour toutes les paires avec \(n\ge3\), on obtient ainsi au moins \(2^n+4\) ET et \(2^n-1\) OU.

**Contrôle par 2-SAT.** Pour toutes les paires, chaque motif interdit fournit une clause binaire. Sur les bits d’interdiction, construire le graphe d’implications de ces clauses. Une clause \(a\vee b\) donne les arcs \(\neg a\to b\) et \(\neg b\to a\). Calculer la fermeture transitive avec des ET et des OU en ajoutant successivement chaque sommet comme intermédiaire autorisé. Signaler une contradiction quand un littéral et son opposé s’atteignent mutuellement.

Cette condition est nécessaire et suffisante. Un tel aller-retour rend les deux valeurs impossibles. En son absence, ordonner topologiquement les composantes fortement connexes et rendre vrai le littéral dont la composante est plus tardive que celle de son opposé. Une implication d’un littéral vrai vers un faux contredirait cet ordre en utilisant aussi l’implication contraposée. On obtient donc une affectation satisfaisante.

Le calcul de contradiction est monotone et coûte \(O(n^3)\) portes. Échanger ET et OU et dualiser les constantes donne le calcul de la satisfaisabilité sur les bits de permission, eux-mêmes complémentaires des interdictions. Pour \(n\) assez grand, ce circuit monotone doit donc avoir au moins un \(D_x\) dont toutes les traces acceptantes répètent une permission positive. Le coût exact établi ici concerne les deux modèles déclarés. Il ne borne pas le temps de décision général.

## 6. Contrôles finis

Le [programme de contrôle](../../../experiences/cout_exact_compilation_permissions.py) a parcouru les 255 familles non vides formées avec les huit supports de trois noms, support vide compris. Il optimise par programmation dynamique sur les sous-familles, en gardant le bord relatif à la famille entière. Une seconde énumération insère chaque nouvelle feuille à toutes les positions et calcule les coûts directement par les bras. Les minima coïncident sur **251 889 arbres** au total. Le nombre de OU a aussi été vérifié sur chaque arbre dont la famille couvre les paires des noms présents.

Pour chaque famille, un circuit optimal selon la formule a été construit. Le programme contrôle ses nombres de ET et de OU, la disjonction des familles de supports aux ET, puis compare sa table de vérité à la définition de \(F_H\). Les **473 490 374 mots de permission** des 255 tables, évalués par lots de bits, concordent.

Sur des familles complètes plus grandes, la programmation dynamique donne les coûts suivants. Le programme recalcule le coût de l’arbre retenu sans énumérer toutes les tables de vérité de ces exemples.

| Noms | Taille des supports | ET | OU | Total |
|---:|---:|---:|---:|---:|
| 4 | 2 | 44 | 15 | 59 |
| 4 | 3 | 40 | 15 | 55 |
| 5 | 2 | 100 | 31 | 131 |
| 5 | 3 | 168 | 31 | 199 |

Ces tests contrôlent la construction et le calcul du minimum sur les arbres. Ils n’énumèrent pas tous les circuits et ne certifient pas le minorant par potentiel. La recherche d’un arbre optimal a elle-même un coût exponentiel en nombre de supports dans ce programme. Ce coût n’entre pas dans le nombre de portes de la compilation.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-15-traces-decision-et-conflits-de-lecture|Quels recoupements entre deux calculs permettent d’éviter de séparer toutes les solutions ?]] (prolonge le minorant sur les paires par un coût exact sur les familles de supports de)
- s'appuie sur : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (utilise la distinction entre verdict public et compatibilité conditionnelle de)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct|Blocage · Recoller des blocs par leurs frontières peut-il coûter moins que lire le fichier d’un seul tenant ?]] (précise le prix du recollement en compilation face au direct de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-16-cout-exact-compilation-permissions.md`](../../../fiches/2026-12-16-cout-exact-compilation-permissions.md)
