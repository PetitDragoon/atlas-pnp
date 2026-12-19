<!-- CYC-0088 · rédacteur (phase 6) · 2026-12-07 · modèle claude-opus-5-5 · contexte neuf · expérience R5 : programme unique experience.py, écrit par le rédacteur sans importer le code des explorateurs · aucune opération git, rien écrit dans memoire/ -->
# CYC-0088 · Expérience R5 : ce que lit l'étape d'identification, sur de petits n

## Questions et réponses

**Un circuit juste sur tout le cube a-t-il les bonnes cases du motif ?** Pas toujours. Les témoins T1 (une porte de plus), C0 (deux portes) et T2 (n + 2 portes) sont justes sur les 2^(2n) points du cube. Pourtant l'étape d'identification lit chez eux des cases fausses, pour n = 2, 3, 4, sur ℤ, F₂ et F₃.

**Où passe la frontière ?** Au degré formel n + 1. Sur 300 perturbations aléatoires de degré ≤ n, aucune case du motif n'est fausse, dans aucun des 18 cas (3 tailles, 3 corps, 2 jeux de coefficients). Au degré n + 1, des cases sont fausses dans 65 à 265 tirages sur 300 selon le cas. Dans tous les tirages, une case est fausse exactement quand le défaut δ est non nul.

**Que voient les valeurs seules ?** La somme des coefficients de support S_x, calculée par Möbius sur les seules valeurs du cube (lemme B4), vaut toujours c_x. C'est la donnée de sorte V que fixe l'hypothèse fonctionnelle. La case lue par la preuve en diffère du défaut δ_x.

## Ce que calcule le programme

Programme : `laboratoire/07_EXPERIMENTS/CYC-0088/experience.py`, bibliothèque standard seule. Il n'importe pas le code des explorateurs. Il recalcule tout depuis les définitions de la démonstration `laboratoire/05_PROOFS/DRAFTS/CYC-0088.md` (§ Conventions).

- **Entrées.**
  - n = 2, 3, 4.
  - Corps : ℤ (caractéristique 0), F₂, F₃.
  - Coefficients c_x : tirés dans {1, …, 8} avec la graine 88, puis tous égaux à 1 (graine 89 pour les tirages de ce second mode). Les c_x du texte (l. 64–68) comptent des chemins d'une machine universelle et ne sont pas explicites : ce sont des paramètres.
- **Circuits** (programmes en ligne droite, portes +, −, ×, constantes ; la taille compte les portes +, −, ×) :
  - C_syn : la formule Σ_x c_x Z_(1,x₁)⋯Z_(n,xₙ), avec [C] = f_n ;
  - T1 : l'entrée Z_(1,0) remplacée par la porte Z_(1,0)·Z_(1,0) (taille + 1) ;
  - C0 : les deux entrées du groupe 1 remplacées par leurs carrés (taille + 2) ;
  - T2 : C_syn + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) (taille + n + 2) ;
  - T3 : C_syn + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n−1,0), le contre-témoin hors motif, de degré formel n ;
  - C_ord : C_syn + (Z_(1,0)² − Z_(1,0))^(n+1), contrôle du seuil I^(n+1) ⊆ 𝔪^(n+1).
- **Quantités, pour chaque circuit et chaque corps.**
  1. Justesse sur les 2^(2n) points du cube, par évaluation porte par porte, puis par le polynôme formel. Contrôle de C(e_x) = c_x (l. 62, 736–737).
  2. [C] porte par porte, hom_n([C]), les cases du motif (ce que lit l'étape d'identification, l. 294–296, 308, 329–330, 743), le défaut δ_x.
  3. Lemme B : B1 (sommes de support sur les coefficients), B2 (case = c_x − δ_x), B3 (degré ≤ n ⇒ δ = 0), B4 (sommes de support par Möbius sur les seules valeurs). Contrôle « case fausse ⇔ δ_x ≠ 0 ».
  4. Cases fausses comparées à l'attendu calculé à la main : aucune pour C_syn, T3, C_ord ; {x : x₁ = 0, c_x ≢ 0} pour T1 ; {x : c_x ≢ 0} pour C0 ; {0ⁿ} pour T2, avec case c_(0ⁿ) − 1.
  5. Valeur de Kronecker de hom_n (l. 520), Σ_ν a^(e(ν)) y_ν avec e(ν) = Σ_j ν_j (n+1)^(j−1) (l. 456).
     - Caractéristique 0 : valeur entière exacte. Le point a est choisi au-dessus du double des écarts de coefficients, ce qui rend l'évaluation injective. Le programme contrôle que la valeur change si et seulement si hom_n change.
     - Caractéristique 2 : dans GF(2^8) (module x⁸ + x⁴ + x³ + x + 1, dont l'irréductibilité est vérifiée), au point 3. Ce corps ne sépare tous les exposants que pour n = 2, car max e(ν) = n(n+1)^(2n−1) vaut 54, 3 072 et 312 500. On ajoute donc GF(2^k), avec k assez grand (8, 13 et 20) et le plus petit module irréductible trouvé par division, aux points 2, 3, 5 et 7.
     - Caractéristique 3 : non calculée.
- **Seuil exact.** On forme 300 polynômes f_n + g, avec g = Σ_t (Z_j² − Z_j)·Q_t, une à trois corrections, Q_t aléatoire, de degré formel ≤ n, puis n + 1 (un terme de degré n + 1 est forcé). On contrôle la justesse sur le cube, B1, B2 et B3, et l'on compte les tirages qui ont une case fausse.
- **Lemme A**, 25 tirages par cas :
  - H homogène aléatoire de degré n, égal à hom_n d'un élément g de I, nul sur le cube ;
  - un monôme de degré n égal à la composante de plus bas degré d'un élément de I^m, pour m ≤ n tiré au hasard ;
  - un élément aléatoire de I^(n+1) sans terme de degré ≤ n ;
  - la version au motif : −(Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0) a pour composante de degré n le monôme m_(0…0).
- **Question Q4**, 4 tirages par cas : pour un produit Π_j ℓ_j de n formes linéaires à coefficients entiers aléatoires, la case x du motif vaut per(M_x), avec M_x[j][i] = coefficient de Z_(i,xᵢ) dans ℓ_j.

Le programme s'arrête avec le code 1 au premier contrôle qui échoue.

## Commande, temps, empreintes

```
cd /tmp/session
/usr/bin/time -p python3 -I /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0088/experience.py \
  > /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0088/sorties/experience.txt
```

- Paramètres par défaut : `--nmax 4 --graine 88 --essais 300`.
- Temps mesuré : 3,32 s (temps réel, `time -p`) ; le programme affiche 3,27 s pour son propre calcul. Python 3.14.8, macOS.
- Code de sortie : 0. Contrôles passés : 52 316.
- SHA-256 du programme : `14e53ce27767fe98a4161c7807d53dd33b8c1fd638367acff93ba74b92e7d0b6`.
- SHA-256 de la sortie `sorties/experience.txt` (158 lignes) : `61b094e7207af565296d8a77aba332c64f90c74e70465c16bf0e5948158898c8`.

## Résultats

**Témoins** (identiques dans les deux jeux de coefficients, aux parités près sur F₂) :

| Circuit | Taille (n = 2, 3, 4) | Degré formel | Juste sur le cube | hom_n = f_n | Cases fausses | Kronecker change |
|---|---|---|---|---|---|---|
| C_syn | 11, 31, 79 | n | oui | oui | 0 | non |
| T1 | + 1 | n + 1 | oui | non | 2^(n−1) si tous les c_x sont non nuls dans le corps (2, 4, 8) | oui |
| C0 | + 2 | n + 1 | oui | non (hom_n = 0) | toutes les cases non nulles (4, 8, 16 avec c_x = 1) | oui |
| T2 | + n + 2 | n + 1 | oui | non | 1 (la case 0ⁿ vaut c_(0ⁿ) − 1) | oui |
| T3 | + n + 1 | n | oui | non | 0 | oui |
| C_ord | + n + 3 | 2n + 2 | oui | oui | 0 | non |

- Sur F₂ avec les c_x tirés, les décomptes de T1 et C0 suivent la parité des c_x. Pour n = 4 : 5 et 9 cases fausses, qui sont exactement les cases où c_x est impair. Le programme le contrôle.
- Sur F₂, GF(2^8) n'est fidèle que pour n = 2. Les changements de Kronecker sont confirmés dans GF(2^13) et GF(2^20) pour n = 3 et 4.
- Pour T3, hom_n et la valeur de Kronecker changent, mais aucune case du motif : c'est une lecture E différente sans effet sur ce que lit F.

**Seuil exact** (300 tirages par case du tableau) :

| Corps | n | degré ≤ n (graine 88 / tous à 1) | degré n + 1 (graine 88 / tous à 1) |
|---|---|---|---|
| ℤ | 2 / 3 / 4 | 0 / 0 / 0 et 0 / 0 / 0 | 265 / 157 / 71 et 257 / 161 / 75 |
| F₂ | 2 / 3 / 4 | 0 / 0 / 0 et 0 / 0 / 0 | 216 / 131 / 68 et 222 / 158 / 69 |
| F₃ | 2 / 3 / 4 | 0 / 0 / 0 et 0 / 0 / 0 | 233 / 142 / 76 et 236 / 144 / 65 |

La proportion baisse avec n au degré n + 1, parce que les corrections tirées sont creuses. Le terme forcé de degré n + 1 n'atteint une case du motif que si son support tombe exactement sur un S_x. Le seuil n'en dépend pas : le témoin T2 est de degré n + 1 et fausse toujours une case.

**Lemmes.** Lemme A (I, I^m pour m ≤ n, I^(n+1) ⊆ 𝔪^(n+1), version au motif) et lemme B (B1 à B4) : conformes dans les 18 cas, sans exception. Pour Q4, les cases de Π_j ℓ_j valent per(M_x) dans tous les tirages.

## Accord avec les programmes des explorateurs

Je les ai lancés tels quels avec `python3 -I`, sans les modifier ni les importer.

- **Explorateur A** (`explorateur-a/r5_motif.py`, SHA-256 `303c04fc…0fa7b`), avec `--nmax 4 --essais 300` (1,43 s), puis avec `--uns` (1,54 s).
  - Accord sur T1, T2 et T3 : mêmes tailles (12, 32, 80 pour T1 ; 15, 36, 85 pour T2 ; 14, 35, 84 pour T3) et mêmes décomptes de cases fausses avec c_x = 1 (T1 : 2, 4, 8 ; T2 : 1 ; T3 : 0).
  - Accord sur le seuil : 0 sur 300 au degré ≤ n dans tous les cas. Au degré n + 1, A trouve 285 à 300 sur 300 en caractéristique 0 et 194 à 226 sur F₂. Ses perturbations sont des produits de formes affines denses, qui touchent le motif plus souvent que les miennes. Les deux échantillons concluent au même seuil.
  - Écart de texte, mineur : l'exploration A écrit pour T2 une taille |C| + n + 3, alors que son propre programme et le mien comptent |C| + n + 2 portes arithmétiques (l'entrée Z_(1,0) n'est pas une porte).
  - A ne calcule pas Kronecker en caractéristique 2 ; j'ajoute ce calcul.
- **Explorateur B** (`explorateur-b/composante_lue.py`, SHA-256 `a59bc13b…e282e`), avec (n, graine) = (2, 88) et (3, 7).
  - La sortie reproduit à l'identique le fichier déposé `explorateur-b/sortie-n2-n3.txt`, à une ligne vide près.
  - Accord complet sur C0 (motif nul), sur C′ = T2 (une case fausse), sur C_kill (motif nul) et sur C_ord (lecture juste), dans les trois corps, ainsi que sur Möbius (Q4 de B, mon B4).
  - Réserve sur un détail de B : son contrôle de Kronecker dans GF(256) n'est pas fidèle pour n = 3, car l'exposant maximal 3 072 dépasse 255. Les différences qu'il affiche restent vraies, mais une égalité n'y prouverait rien. Mon programme refait ce contrôle dans GF(2^13).
- **Explorateur C** : son brouillon n'a pas été conservé. Son témoin C″ est mon T2 et son contre-témoin C′ est mon T3 ; les résultats annoncés (une case fausse en 0ⁿ ; aucune case fausse hors motif) sont retrouvés.

Aucun désaccord sur le fond.

## Limites

- Les tailles sont petites (n ≤ 4). Les constantes du texte n'y ont pas de sens asymptotique. L'expérience illustre l'étape d'identification ; elle ne teste ni le lemme de rejeu, ni le format universel Y lui-même.
- Le programme calcule hom_n([C]) directement, et non le point a_C du format Y. Que Y(a_C) soit le vecteur des coefficients de hom_n([C]) est l'énoncé de couverture du texte (l. 294–296).
- Les perturbations aléatoires sont des polynômes, pas des circuits ; leur justesse sur le cube est vérifiée point par point.
