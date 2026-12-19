# CYC-0094 · Expérience du rédacteur : identités algébriques pour un degré formel D > n, et table des marges

Rédacteur du cycle, 11 décembre 2026 (modèle claude-opus-5-5, contexte neuf). Démonstration contrôlée : `laboratoire/05_PROOFS/DRAFTS/CYC-0094.md`.

## Questions et réponses

**Que contrôle ce programme ?** Toutes les identités algébriques qu'emploie la démonstration pour D > n : le lemme B, le pliage tronqué du théorème 0, l'homogénéisation tronquée avec annulation, la couverture par la palette, le développement en arbres d'analyse filtrés par support, les témoins de l'énoncé. Il calcule aussi la table des marges d'exposant du budget, en rationnels exacts.

**Qu'a-t-il trouvé ?** 10 097 contrôles exacts, aucun échec, en 0,55 s. La dichotomie sur ε casse toujours d'abord sur la longueur chargée (l. 1074–1078), au seuil exact 199τ/300 sous la lecture littérale des polylogarithmes, et 2τ/3 si ρ est pris après ε.

**Que ne contrôle-t-il pas ?** Le rejeu lui-même : la RAM compilée, le lemme d'époque, le serrage. Les postes de budget ne sont contrôlés qu'au niveau de leurs exposants.

## Commande

```
cd laboratoire/07_EXPERIMENTS/CYC-0094
python3 -I experience.py > sorties/experience.txt
```

Options : `--graine 94` (défaut), `--tau 1/10000000 1/1000 1/100` (valeurs de τ, constante non explicite des l. 834–836), `--logR 1/10000000` (log_n R ≤ 10^(−7), l. 836). Bibliothèque standard seulement. Code de retour 0 si aucun échec.

- **Durée mesurée** : 0,55 s (`time.perf_counter`, trois exécutions identiques), 0,60 s réelles par `/usr/bin/time`, sur la machine de l'auteur.
- **Déterminisme** : la sortie standard est identique d'une exécution à l'autre. SHA-256 de `sorties/experience.txt` : 3a82fddef605c469ced91969599c84a32d011654e8cacdc49d3dc82a66935fa3. La durée est écrite sur la sortie d'erreur, pour ne pas casser le déterminisme.
- **Programme** : `experience.py`, SHA-256 6604c228a1f8d8c1b2206c784d26b7415d888e97eb4f8d205cdaf6437b6aba61.

## Résultats

| Famille | Ce qui est contrôlé | Contrôles | Résultat |
|---|---|---|---|
| K1 | Lemme B pour P = f_n + élément aléatoire de I de degré ≤ D, avec des monômes de support S_x à exposants ≥ 2 ; justesse sur tout le cube ; (B0) sur des polynômes quelconques. p = 2, 3, 5 ; (n, D) = (2,3), (2,4), (3,4), (3,6), (4,6) | 2 466 | tout juste. La lecture de degré n (case du motif) est fausse sur 11 à 34 cases par configuration, ce qui montre que le contrôle n'est pas vide |
| K2 | Théorème 0. Système triangulaire (★) sur ℤ pour n ≤ 30 (5 455 égalités) ; action de Φ_i sur un monôme (32) ; pliage Q_k juste pour deg P ≤ n + k, p = 2, 3, 5, (n, k) = (2,1), (3,1), (3,2), (4,2), (4,3) ; égalité polynomiale avec la forme Σ Π(Φ_i − Id) de B ; témoin à k + 1 blocs en excès lu c_(0…0) − 1 ; forme renforcée (degré total > n + k, au plus k blocs en excès par monôme du motif, termes mixtes) | 7 038 | tout juste ; le témoin à k + 1 blocs est lu faux dans les 15 configurations, comme prévu |
| K3 | Homogénéisation tronquée au degré D, porte par porte, sur des circuits aléatoires avec un bloc (u + w)^p − u^p − w^p (nul en caractéristique p) qui porte le degré syntaxique au-delà de D ; couverture par la palette : expressions des nœuds (g, k) évaluées en un même point de F_p. p = 2, 3, 5 ; D = 3, 4, 5 ; plus 12 circuits de degré formel > D | 282 | composantes ≤ D exactes 90/90 et 12/12 ; somme = [C] 90/90 ; palette 90/90 ; degré syntaxique > D ≥ degré formel dans 90/90 cas |
| K4 | Format Y^Σ sur six palettes jouets (p = 2, 3, 5, 7 ; n = 2, 3 ; D = 3 à 5 ; 1 ou 2 portes par degré ; jusqu'à 15 760 arbres) : nœuds = 2k − 1 et maximum 2D − 1 ; nombre d'arbres validés par support et d'histogramme μ = coefficient symbolique [X^μ]Y^Σ_x, sur ℤ et modulo p ; somme des a^μ filtrés = somme de support des sorties évaluées ; variante rembourrée homogène de degré 2D − 1 ; poids scalaires Σ_μ [X^μ]G(Y^Σ(X))a^μ = G(Y^Σ(a)) ; identification de bout en bout (circuit juste sur le cube, deg ≤ D, bloc d'annulation, palette, lecture Y^Σ_x(a) = c_x) | 206 | tout juste ; degrés en X présents de 2n − 1 à 2D − 1 ; bout en bout 80/80 |
| K5 | Témoins de l'énoncé, p = 2, 3, 5, n = 2, 3, 4 : T2 = f_n + (Z_(1,0)² − Z_(1,0))Z_(2,0)⋯Z_(n,0) (D = n + 1) ; f_n(Z²) (D = 2n) | 81 | T2 : juste sur le cube, case (0…0) lue c_(0…0) − 1, sommes de support et Q₁ justes. f_n(Z²) : motif nul, sommes de support et Q_n justes, Q_(n−1) faux sur toutes les cases non nulles |
| K6 | Marges d'exposant pour D = n^(1+ε), τ ∈ {10^(−7), 10^(−3), 10^(−2)}, deux lectures des polylogarithmes ; seuil exact de chaque contrainte, dichotomie à 80 pas en rationnels, contrainte cassée juste au-dessus du seuil | 24 | ε_max = 199τ/300 (lecture littérale, κ = ξ/100) et 2τ/3 (ρ après ε), exactement ; la première contrainte cassée est toujours la longueur chargée (l. 1074–1078) |
| **Total** | | **10 097** | **0 échec** |

**Table des seuils (K6, τ = 10^(−7))**, en exposant de n, pour D = n^(1+ε) :

| Poste | Seuil en ε | Statut |
|---|---|---|
| l. 1074–1078, premier terme | 199τ/300 ≈ 6,63·10^(−8) (2τ/3 si ρ après ε) | démontré sous H1★ ; **limitant** |
| l. 1216, profils au grand livre | 0,08 | inférence d'échelle |
| l. 1087–1095 et 1225, reconstruction | 0,13 | inférence d'échelle |
| l. 1116–1121, étiquetage | 0,147 | inférence d'échelle |
| l. 1072–1078, second terme (V₀) | 0,2 − τ/3 − κ | démontré |
| l. 1271, terme Õ(X₀) | indépendant de ε | inchangé |
| l. 1292, l. 290–296, l. 803–804 | toujours vraies pour D polynomial | démontré |

Contrefactuel non retenu (logarithme naturel, alors que la l. 213 fixe la base 2) : ε < 0,3565τ. Remarque non démontrée (ξ = τ/100) : ε < 0,99τ.

## Limites

- **Petits cas seulement** : n ≤ 4, D ≤ 6, palettes d'une ou deux portes par degré. Les identités sont exactes, mais leur généralité vient des preuves, pas de l'expérience.
- **Pour n = 3 et une porte par degré**, les comptes d'arbres d'un même histogramme sont des multiples de 3! et s'annulent modulo 2 et 3 : ce contrôle serait vide. Le programme prend donc p = 5 et 7 pour n = 3, et compare aussi les comptes sur ℤ.
- **K3** construit l'annulation par un bloc fixe (u + w)^p − u^p − w^p, et non par des circuits adverses quelconques.
- **K4** vérifie l'identité de comptage du lemme 5, pas la RAM compilée ni son coût en pas.
- **K6** ne contrôle que l'arithmétique des exposants : les constantes du texte (0,8, 0,82, 0,90, 0,95, 0,803) sont prises telles quelles, et les mises à l'échelle E2–E4 restent des inférences d'échelle.
- **Les scripts de l'explorateur C** (dossier temporaire) n'existaient plus au moment de la rédaction. Le programme recalcule tout depuis les définitions et ne réutilise pas leur code. Ceux de A et de B (`explorateur-a/`, `explorateur-b/`) restent en place et ne sont pas modifiés.
