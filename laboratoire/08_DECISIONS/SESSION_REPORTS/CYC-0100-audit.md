# CYC-0100 · Audit indépendant des partitions ordonnées

## Questions et réponses

**Quelle version retenir ?** Avis favorable au niveau 3 pour la preuve complétée par la réponse. La conclusion uniforme dans P porte sur la variante entière.

**Quel critère échoue ?** Exiger au moins $2^{T_*}$ coupures de toute petite réalisation ne distingue pas la demi-clique du témoin facile. Cette borne commune ne compare pas leurs minima exacts.

Relecture interne par Audit100. Empreintes SHA-256 des pièces examinées

- [Preuve](../../05_PROOFS/DRAFTS/CYC-0100.md) `00179ab3f9e69b3c9c8771ca1795c080cc4e03a1f6ccf033c80222df829970e9`
- [Réponse](../../05_PROOFS/CRITICISM/CYC-0100-reponse.md) `4b02f3e6cd26a5cb52bbecfab6682ab022f00c6c859f28858ab562a8b7b4c848`

## Six contrôles

Source — OK. [Amireddy 2023, th. 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) justifie la substitution successive. [Kardeş 2026, §2](https://arxiv.org/html/2612.00464v1#S2) donne le lemme 2.1 pour toute profondeur et toute base monotone non constante sur blocs indépendants. L’équation (2) vaut pour tout ordre $u$ assez grand. Fixer les bits inutilisés conserve le minorant. Le [th. 5.2](https://arxiv.org/html/2612.00464v1#S5) donne bien $\lceil\log b\rceil-c$ pour $c\ge1$ fixé et une famille monotone dans P/poly. Prendre $c=\max(1,\Delta)$. L’exposant peut dépendre de $c$.

J’ai relu [OpenGoat 2026, L-clb-470](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Outside/L_clb_470.lean#L2838), empreinte conforme à la [littérature](../../01_PROBLEM/cycle-0100/litterature.md). Pour ses paramètres, choisir un nombre premier $q'$ entre $n=\lfloor v/(4q)\rfloor$ et $2n$, strictement. Ainsi $qq'\le\lfloor v/2\rfloor$ et finalement $q'\ge q$, $2^{T_*+2}\le v^2/(16q^2)<q'^2$. L’inégalité sur $a$ compare au plus $8L^6+O(L^5)$ à $16L^6-4L^3$. La base après division entière est $\Theta(L/\log^2 L)$. Retrancher $2T_*+3$ préserve le minorant. Dans les deux parités, la jointure laisse assez de place et toute clique de taille $k$ évite les isolés et contient au moins $4L^3$ anciens sommets.

Logique — OK. Le premier désaccord suffit à calculer la coupe après gel, même pour une fibre vide. La croissance du rang et celle de la sortie excluent chacune un sens de comparaison des graphes inversés. Le choix du premier bord droit élimine tous les intervalles le contenant. Les survivants commencent au-delà, donc on obtient autant d’intervalles disjoints que de coupures. Le premier rang positif fournit la feuille du morceau, zéro convient sans positif. Cela minimise les coupures des regroupements contigus sans inversion. La projection sur le premier bit montre pourquoi une feuille commune reste possible malgré $p=M-1$.

Un seul préfixe actif justifie un NON par étage. Les copies partagées, les deux portes par morceau et la sélection respectent la borne annoncée, indices câblés compris dans la description topologique. Même pour $p=0$, $p<2^U$ équivaut à $\lceil\log(p+1)\rceil\le U$. Comme $2^j\le M<2b$, à tout exposant fixé la reconstruction reste polynomiale. Les deux minorants donnent donc la conclusion pour toutes grandes tailles, éventuellement à vide pour $H$.

Hypothèses — OK avec la réponse. La longueur binaire de $b-1$ donne $L_b$. On calcule $u=1+\lfloor\sqrt{L_b^5-1}\rfloor$ par dichotomie entière. La longueur binaire de $1+\lfloor b/u^2\rfloor$ moins deux donne $d$. Si $d<0$, sortir zéro. Sinon au plus $b$ couplages et autant de majorités suffisent en temps polynomial uniforme. Ainsi $\sqrt u=\Theta((\log b)^{5/4})$ et $d=\log b-5\log\log b+O(1)\ge T_*$ finalement. À déficit fixé le témoin admet effectivement de petites réalisations. Le plafond réel initial suffit directement au câblage non uniforme. Aucune procédure de recherche polynomiale des coupures optimales dans le DAG ne découle de cet argument.

Contre-exemple — OK. J’ai rejoué [verifier.py](../../07_EXPERIMENTS/CYC-0100/verifier.py) et [contre_epreuve.py](../../07_EXPERIMENTS/CYC-0100/contre_epreuve.py) avec assertions. Les 17 740 couples redonnent les effectifs 11 299, 5 946, 489 et 6. Les neuf lignes des graphes concordent avec [l’expérience](../../07_EXPERIMENTS/CYC-0100/experience.md). Pour chaque nombre pair de sommets de 6 à 14, deux supports disjoints imposent la même coupure. La [critique](../../05_PROOFS/CRITICISM/CYC-0100-critique.md) exige donc à raison des choix compatibles. Autour de $2^{256}$, les couples $(d,T_*)$ valent successivement $(465,377),(465,378),(464,377)$. Ces essais contrôlent les arrondis.

Formalisation — Non réalisée. Le [contrôle](../../01_PROBLEM/cycle-0100/formalisation.md) recense les obligations. Aucune cible Lean figée, compilation ni vérification des axiomes du cycle.

Correspondance — Mathématique uniquement. Les DAG de l’[énoncé](../../01_PROBLEM/cycle-0100/spec.md) se traduisent après propagation des constantes et permutation des arêtes. L’interpolation conserve un dialogue déterministe donné en facturant les coupes, sans garantie sur une fibre entière. Pour les bandes de poids étudiées, chaque intervalle inclus dans une fibre a au plus $2^{\lfloor b/2^T\rfloor}$ points. Cela justifie l’extension à un nombre polynomial d’intervalles si $2^\Delta=O(\log b)$. Même un seuil commun $b^D$, $D>0$ fixé, impose $\Omega_D(\log b)$ bits par bloc par énumération. Une montée par bloc disjoint reste insuffisante pour $\Delta=o(\log\log v)$. Aucun gain d’ordre ni séparation générale.
