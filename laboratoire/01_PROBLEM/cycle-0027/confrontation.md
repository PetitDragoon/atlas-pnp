# CYC-0027 · Portée des trois rapports au rayon effectif

Soit S={F : s(F)=M, s(TF)=M+1}, V=|E_M(n)| et Δ=∑_{F∈S}(−1)^t(F). Il faut |Δ|/V≤1/(24√k) pour des longueurs arbitrairement grandes de chaque couple fixé. Les trois rapports sont ouverts, et leur population de référence est la même.

| Rapport | Première conséquence pour le passage entier | Domaine et ce qui manque |
|---|---|---|
| A | Écrire L=V_{M−2}(n−3)−V_{M−3}(n−3). Neuf familles disjointes ont des tailles exactes (M,M+1), toutes de signe positif. Donc P₀≥9L et Δ=9L+solde du complément. L’injection à deux indices marqueurs donne 9L/V≤9/[n(n−1)]. | Pour M≥n≥4, y compris les repères 49 et 52. Pour tout couple fixé et tout n assez grand, un argument de comptage, d’interpolation et de remplissage garantit L>0 au rayon prescrit. Il ne majore pas le solde complémentaire. |
| B | Retirer du passage 4(n−3) extrémités issues d’un noyau multiplexeur/majorité conserve exactement Δ, avec 2(n−3) de chaque signe. | Pour M=n. À n=M=49, 92 de chaque signe. À (52,104), les tailles construites sont (52,53). Le complément demeure inconnu. |
| C | Retirer 12(n−3) extrémités du noyau « exactement un », après substitution d’un produit, conserve Δ, avec 6(n−3) de chaque signe. | Pour M=n. À 49, 276 de chaque signe. Comme pour B, M(n)/n→∞ à paramètres fixés, ce qui laisse hors d’atteinte les grandes longueurs du calendrier par ce prolongement seul. |

Les restrictions qui éliminent une entrée essentielle servent aux trois équipes. B et C emploient deux petits noyaux différents puis la même parité sur les entrées fraîches et une translation du bit distingué pour équilibrer les signes. A admet un fond de taille minimale M−2 et code ce fond dans la boule entière avec n(n−1) choix d’indices décodables. La priorité revient à ce changement d’échelle. La borne en O(1/n²) porte sur la contribution des neuf familles. Elle laisse ouverte celle des autres fonctions. La traduction à quatre entrées du contrôle d’ouverture donne 2 896 contre 1 584 puis, pour les partitions des 45 variables restantes, un solde +1 312 B₄₅ dont la contribution à V₄₉ est inférieure à 2⁻⁶⁰. Les orientations de B et de C n’ont pas vocation à s’ajouter à ce solde sans traiter les recouvrements.

**Argument nouveau à vérifier.** Pour les trois pivots x et les autres entrées z, classer les fonctions par R(x,z)=F(x,z)⊕F(x,0). Les 256 octets u=F(·,0) indexent les fonctions Fᵤ=R⊕u de chaque classe. Au rayon exact, poser A_R={u:s(Fᵤ)=M} et B_R={u:s(Fᵤ)=M+1}. Pour chaque u∈A_R, d⁺(u) compte ses voisins de Hamming dans B_R. Poser C_R=∑_{u∈A_R}(−1)^|u| d⁺(u) et ρ_R=E_z(−1)^|R(·,z)|. Vérifier l’identité pour le passage **entier**

$$
\Delta=\tfrac18\sum_R \rho_R C_R .
$$

Les translations des pivots parcourent les huit mintermes sans changer la parité du bit testé sur une face. Les translations des autres entrées commutent avec T et déplacent la face d’évaluation. Ces deux moyennes doivent conserver les deux coûts exacts, avec le même dénominateur V. Vérifier aussi ∑_R∑_{u∈A_R}d⁺(u)≤8V. Pour τ=1/(48√k), la contribution normalisée des classes de |ρ_R|≤τ est au plus τ en valeur absolue. Le reste est une somme signée au rayon prescrit sur les classes de |ρ_R|>τ. Une preuve de sa petitesse pourrait exploiter les déséquilibres des degrés C_R des deux orientations, y compris leur compensation entre classes. La construction de A atteint déjà ces rayons et peut servir de témoin adverse. Aucun rapport ne prouve une telle estimation. Contrôler l’identité sur une boule exhaustive accessible, sans prétendre énumérer E₄₉(49). La contradiction et l’audit décideront du statut des identités et des bornes.
