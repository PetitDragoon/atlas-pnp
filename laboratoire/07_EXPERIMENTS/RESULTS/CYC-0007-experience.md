# CYC-0007 · Expérience sur les deux inégalités

Depuis la racine, exécuter `python3 -B laboratoire/07_EXPERIMENTS/fibres_gap_mcsp.py`. Le programme réutilise les DAG de CYC-0005 et le calcul indépendant de κ par énumération des partitions. Pour chacune des 16 ou 256 tables, il relève les valeurs effectives des fils du DAG. Il vérifie la promesse par inclusion de l’ensemble accepté entre Eₐ et Eᵦ. Pour chaque Y non vide inclus dans Eₐ, il essaie les deux priorités de choix du fil entre gauche et droite, en préférant toujours un fil constant sur Y. Il regroupe ensuite les tables acceptées par code et vérifie directement que chaque groupe est sa propre enveloppe affine, que sa taille dépasse ou atteint le minimum requis et que κ ≤ L ≤ 2ᵛ pour le nombre L de fibres occupées par Y. Les deux priorités peuvent produire le même choix de fils. [Programme](../fibres_gap_mcsp.py) · [Résultat intégral](CYC-0007-fibres.json)

| DAG et Y=E₀ | M | q | v | κ | Tailles des fibres occupées, priorité gauche |
|---|---:|---:|---:|---:|---|
| n=2, a=b=0, séparateur exact | 4 | 2 | 1 | 2 | 2, 2 |
| n=3, b=1, circuit historique en coefficients | 38 | 6 | 1 | 2 | 4, 8 |
| n=3, b=1, circuit du rapport B | 38 | 6 | 1 | 2 | 4, 8 |
| n=3, b=1, circuit historique par support | 38 | 11 | 10 | 2 | 2, 2, 2, 2 |
| n=2, b=1, parité paire | 16 | 0 | 0 | 1 | 8 |
| n=2, b=1, sortie constante 1 | 16 | 0 | 0 | 1 | 16 |
| n=2, a=b=0, séparateur exact puis produits à entrées répétées et fils partagés | 4 | 10 | 1 | 2 | 2, 2 |

Les 306 contrôles couvrent sept DAG, tous les ensembles d’ancres non vides des petits cas choisis et deux priorités de fils. Ils comprennent donc les singletons et le cas q+1>N. Dans les deux versions du circuit à six produits, le parenthésage des produits des coefficients de degré supérieur diffère. Leurs sorties coïncident sur les 256 tables, et v a été recompté séparément. Ils acceptent 14 tables. Pour la priorité gauche, deux tables acceptées se trouvent dans des fibres sans ancre. Le circuit par support illustre que le nombre L peut dépasser κ. À n=2, substituer v à q dans la borne de volume donnerait 2·2²=8 ≤ 4, une prédiction réfutée par le premier DAG.

Un autre contrôle utilise n=2, a=b=1 et deux blocs disjoints de masques {0,1,2} et {4,8,12}. Leurs enveloppes affines sont admissibles et se recoupent en 0. L’identité des transcriptions du circuit justifie la disjonction des fibres dans la preuve. Une partition arbitraire des ancres ne la garantit pas.

Ces épreuves portent sur des exemplaires finis et des fils réels. La minoration asymptotique déduite des tables à un seul bit non nul repose sur l’argument de dimension de la démonstration.
