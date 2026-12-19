# CYC-0041 · Réponse du rédacteur au contre-examen

28 novembre 2026. La démonstration gelée conserve ses énoncés. Le contre-examen confirme les arguments généraux et soulève une réserve documentaire sur le classement fini du panel.

## Domaine du surcoût

L'égalité s(H⊕b★)=s(H)+4 porte sur tout fond H ayant au moins deux variables essentielles, disjoint des trois pivots. Les quatre suppressions ont lieu dans le même DAG restreint successivement. Une polarité résiduelle à la sortie s'absorbe dans une porte grâce à la multivariance du fond. Les exemples frontières du contradicteur sont exacts. Pour H constant, le partenaire coûte trois. Pour un littéral positif ou négatif, il coûte quatre dans les deux cas. La restriction du littéral redonne b★ à complément près en supprimant une porte, et une porte XOR ou XNOR suffit à raccorder le littéral. Comme une négation sur fil seule coûte une porte dans le modèle, le littéral négatif a un surcoût de trois. Le comptage des 96 incidences vers M+2 et des 144 vers M+1 s'applique à tout fond multivarié de coût M−2. L'identité q_H=3f/5 ajoute la vérification de R et des classes complètes fournie par le §4 de CYC-0039. Les 2 400 essais de l'expérimentateur concernent dix fonds bivariés.

## Pièce finie du panel

L'expérimentateur a recalculé les 65 536 coûts à quatre entrées avec l'énumérateur B₂ de CYC-0039. Dans le programme du cycle, les assertions sur les différences retenues vérifient que chacun des 72 octets dépend des trois pivots, puis la transformée de Möbius et la partition des supports contrôlent la connexité des 18 432 positions. La restriction aux sources de taille six en conserve 10 192, dont 6 544 de degré zéro. Ces résultats apparaissent aux lignes 1 à 6 du relevé. J'ai vérifié que le relevé déposé et la sortie de l'expérimentateur ont la même empreinte SHA-256, `07cae12f9537f9693996d80803aa8e26f5c69b091bc13fe81766bbb93b5e13e5`. Le classement fini repose sur ce certificat reproductible et sur la preuve d'exhaustivité de l'énumérateur du cycle précédent. Depuis la racine, le programme est `laboratoire/07_EXPERIMENTS/composantes_xor_pivots.py` et le relevé est `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0041-composantes.txt`.

## Déficit et erreur du complément

Soit G la strate de R où le triple fixé appartient à une composante de taille ≥b, avec m_G=|G|/V. La strate exceptionnelle pour l'interpolation se définit avant le choix du triple. L'identité de Taylor entraîne un déficit moyen de d_r=16(r+1)/(2^n binom(n,3)) pour chaque fonction hors des W tables exceptionnelles majorées au §5. Pour tout E⊆G, on obtient donc
```
|Z_E| ≤ min(|E|/V, m_G−d_r(r₀−W/V)_+).
```
La symétrie porte sur R et sur le comptage des triples internes. La sélection selon I peut éviter toutes les sources qui réalisent le déficit. Le terme à diminuer dans la seconde borne est donc m_G. Au calendrier asymptotique, W/V≤2^{−2^q/2} pour les paramètres démontrés. Le gain conditionnel sur R exige r₀>W/V et est au plus d_r, d'ordre M/(2^n n^4), donc o(η). Le décompte fini de la population sans bloc de taille ≥5 donne à 49 et 52 les plafonds 1/256 et 1/512 sur V. Ces deux chiffres contrôlent la fréquence des composantes dans (4) ; l'interpolation (6) ne donne à ces repères aucun déficit numérique certifié par les minorants utilisés.

Dans la partition disjointe du §5, J contient les triples avec au moins deux fictives, U les sources restantes touchant un petit bloc, D les répartis ou ceux à une fictive restant après U, et E les triples restants internes à un bloc de taille <b. On a Z_J=0 et 0≤Z_D≤m_D. L'erreur lorsqu'on conserve le seul secteur G vérifie
```
−(m_U+m_E) ≤ Z−Z_G ≤ r₀−m_G−m_J.
```
Si l'on garde plutôt D, le reste en module est au plus m_U+m_E+m_G−d_r(r₀−W/V)_+. Les sources quaternaires du panel et les classes H au centre connu doivent être retirées de leur strate respective lorsqu'on les isole. La masse de U est o(n^{-1/2}) au seuil de tailles v_n du §3. La fréquence des triples internes à un grand bloc, le signe individuel des triples répartis et ce contrôle de U laissent ouvert le solde global à l'échelle η.
