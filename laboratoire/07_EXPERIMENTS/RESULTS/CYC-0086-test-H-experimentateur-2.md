<!-- CYC-0086 · test H · expérimentateur 2 (recalcul indépendant) · 7 décembre 2026 · modèle claude-opus-5-5 · programmes écrits de zéro ; ni le dossier experimentateur-1 ni les programmes de 07_EXPERIMENTS/CYC-0086/ n'ont été ouverts · aucune opération git, aucun réseau -->

# CYC-0086 · Test de la conjecture H · expérimentateur 2

## Questions et réponses

**Les nombres exacts du cycle 86 se retrouvent-ils avec une autre méthode ?** Oui. Une recherche par niveaux sur les ensembles de fonctions portées par les portes redonne exactement |E⁼ₖ| à n = 4 (tout k) et à n = 5 (k ≤ 6), ainsi que p_0,25, p_0,1 et E[D] publiés à n = 5. Elle va plus loin : n = 5 jusqu'à k = 8 et n = 6 jusqu'à k = 7, en valeurs exactes.

**Le proxy est-il retenu ?** Non, de justesse. Il passe à n = 5 (écart maximal 0,083 sur p_0,1), mais pas à n = 6, k = 7, où l'écart vaut +0,104 pour un seuil de 0,10. Il penche vers le déséquilibre, et ce biais grandit avec k.

**Que dit-on de H ?** Le verdict est **indécis**. Sous le proxy, p_0,1 ne descend jamais sous ½, de n = 7 à 10, jusqu'à deux fois l'échelle 2ⁿ/n. Ce serait une indication pour H si le proxy était retenu. Mais il ne l'est pas, et son biais rend fragile justement un signal pour H. La loi exacte à n = 6 décroît, elle, d'environ 0,025 par niveau.

## 1. Empreinte et écarts

- **Empreinte.** SHA-256 de `test-H/protocole.md` : `e5b1374e90c14487039e63ebe7a7b4935131cbfaab9755c5edd2a7a566318bbc`. Vérifiée avant le premier calcul et de nouveau à la fin : elle est conforme.
- **Indépendance.** Je n'ai lu ni `test-H/experimentateur-1/`, ni les programmes de `07_EXPERIMENTS/CYC-0086/`. J'ai lu le protocole, `spec.md`, la v2 de la démonstration (théorème 18, corollaires 20, 20′ et 20″, conjecture H) et les tables publiées de `CYC-0086-experience.md`.
- **Écarts déclarés :**
  1. **ŝ(n) n'est pas observable.** La taille réduite moyenne des circuits aléatoires où toutes les portes servent (P0, réduits par ma réduction R) **ne se stabilise pas** jusqu'à K = 199 portes pour n ≥ 6 (table du § 4). J'emploie donc, en le déclarant, l'échelle ŝ_th(n) = 2ⁿ/n (ordre de Lupanov), et je donne κ en bornes.
  2. **Le P0 de la mesure de saturation** est uniforme sur les circuits non ordonnés dont toutes les portes servent (classes de DAG). Il diffère des programmes ordonnés : le protocole ne fixe pas ce point.
  3. **Le proxy Q n'est ni P0, ni P1, ni P2** (§ 3). Les proxys P0, P1 et P2 n'ont pas été calculés : ce n'était pas mon périmètre.
  4. **Table de référence uniforme.** Je retrouve toutes les valeurs du protocole, sauf p_z à n = 10 : 0,00245, qui s'arrondit à 0,0024 et non à 0,0025.
  5. **ρ.** La loi ρₖ est **estimée** par chaîne de Markov (§ 3), et non calculée exactement.

## 2. Loi exacte

**Méthode** (`src/exact.c`, `src/exact2.c`, `src/exact3.c`, en C sur 12 fils) :
- **Représentation.** Tables de vérité sur 64 bits, normalisées modulo la négation (f(0) = 0). B₂ est stable par négation des entrées et de la sortie, si bien que les dix types non dégénérés se ramènent à cinq opérations : a∧b, a∧¬b, ¬a∧b, a∨b, a⊕b.
- **États.** Un état de niveau j est un ensemble de j fonctions de portes distinctes, ni nulles ni littérales, calculables dans un certain ordre. Toute F avec C(F) = k ≥ 2 est portée par une porte d'un état de niveau k.
- **Dernier niveau.** Dans un ordre topologique d'un circuit minimal, l'avant-dernière porte n'est lue que par la sortie. On énumère donc les couples (état de niveau K−2, porte ajoutée g), puis les sorties op(g, w).
- **Symétries.** `exact2` ne garde qu'un représentant par orbite d'états sous les permutations des variables. `exact3` réduit aussi par les translations x ↦ x ⊕ e. Dans ce cas, la loi de D sur une orbite est calculée exactement en entiers : n!·(c_e + c_{t−e})/|stab|.
- **Contrôles croisés.**
  - Les trois programmes coïncident sur toutes les lignes communes : (5, K = 6), (6, K = 5) pour exact et exact2 ; (5, K = 7), (6, K = 6) pour exact2 et exact3.
  - À n = 4, la somme vaut 2¹⁶ (65 534 fonctions de coût ≥ 1, plus les deux constantes).

**n = 4** (uniforme : p_0,1 = p_0,25 = 0,625, E[D] = 0,1875 ; p_z = 0, car t = 4) :

| k | \|E⁼ₖ\| | publié | p_0,1 = p_0,25 | E[D] |
|---|---|---|---|---|
| 2 | 456 | 456 ✓ | 0,6842 | 0,2149 |
| 3 | 2 474 | 2 474 ✓ | 0,6993 | 0,2243 |
| 4 | 10 624 | 10 624 ✓ | 0,6024 | 0,1758 |
| 5 | 24 184 | 24 184 ✓ | 0,6318 | 0,1899 |
| 6 | 25 008 | 25 008 ✓ | 0,6166 | 0,1845 |
| 7 | 2 720 | 2 720 ✓ | 0,6515 | 0,2007 |

**n = 5** (uniforme : 0,7539 ; 0,1094 ; 0,0020 ; 0,1230) :

| k | \|E⁼ₖ\| | publié | p_0,1 | p_0,25 | p_z | E[D] |
|---|---|---|---|---|---|---|
| 2 | 1 140 | 1 140 ✓ | 0,7368 | 0,3509 | 0,0175 | 0,1702 |
| 3 | 11 570 | 11 570 ✓ | 0,8704 | 0,2861 | 0,0156 | 0,1790 |
| 4 | 109 826 | 109 826 ✓ | 0,8181 | 0,2334 | 0,0179 | 0,1648 |
| 5 | 995 240 | 995 240 ✓ | 0,8003 | 0,2011 | 0,0069 | 0,1522 |
| 6 | 8 430 800 | 8 430 800 ✓ | 0,7873 | 0,1632 | 0,0056 | 0,1412 |
| 7 | **63 401 728** | nouveau | 0,7734 | 0,1384 | 0,0036 | 0,1331 |
| 8 | **383 877 392** | nouveau | 0,7639 | 0,1248 | 0,0030 | 0,1283 |

À n = 5, les valeurs publiées au § 4 (p_0,25 : 0,3509 ; 0,2861 ; 0,2334 ; 0,2011 ; 0,1632 — p_0,1 : 0,737 ; 0,870 ; 0,818 ; 0,800 ; 0,787 — E[D] : 0,170 ; 0,179 ; 0,165 ; 0,152 ; 0,141) sont retrouvées **à toutes les décimales publiées**. La densité y portait sur S₃(e), avec e uniforme. Pour k ≥ 2, E⁼ₖ est invariant par translation, donc les deux lois coïncident.

**n = 6** (uniforme : 0,5034 ; 0,0414 ; 0,0026 ; 0,0881) :

| k | \|E⁼ₖ\| | p_0,1 | p_0,25 | p_z | E[D] |
|---|---|---|---|---|---|
| 2 | 2 280 | 0,7719 | 0,2456 | 0,1404 | 0,1684 |
| 3 | 33 910 | 0,7771 | 0,3613 | 0,1003 | 0,1731 |
| 4 | 500 076 | 0,7310 | 0,2662 | 0,0828 | 0,1590 |
| 5 | 7 543 890 | 0,7058 | 0,2446 | 0,0710 | 0,1500 |
| 6 | 115 960 560 | 0,6796 | 0,2130 | 0,0544 | 0,1404 |
| 7 | 1 876 904 128 | 0,6565 | 0,1827 | 0,0416 | 0,1321 |

**Lecture.** Le déséquilibre décroît avec k à n = 5 et 6, mais reste au-dessus de l'uniforme à tous les niveaux calculés. À n = 6, p_0,1 perd environ 0,025 par niveau de k = 4 à 7. Un prolongement linéaire le ferait passer sous ½ vers k ≈ 13 `[Inférence]`, sans que la saturation à n = 6 soit connue.

## 3. Le proxy Q, sa justification et sa calibration

**Définition** (`src/proxy.c`, mode `q`) :
- **Chaîne.** Marche de Metropolis sur les circuits **non ordonnés** de taille k, à portes étiquetées, dont l'une est la sortie.
- **Contraintes d'irredondance :**
  - graphe sans cycle ;
  - toutes les portes dans le cône de la sortie ;
  - aucune porte ne calcule 0, une variable, ou la même fonction (modulo négation) qu'une autre.
- **Mouvement.** On tire une porte v, un type parmi cinq et une paire de fils parmi les variables et les portes qui ne descendent pas de v. Recâbler v ne change pas ses descendants : la proposition est symétrique. Le mouvement est accepté si l'état reste irredondant.
- **Loi stationnaire.** Elle est uniforme sur les circuits irredondants, donc sur leurs classes. Les fonctions des portes sont distinctes, il n'y a donc aucun automorphisme, et le facteur 2^(k−1) des polarités est constant.
- **Filtre de minimalité locale.** On garde un échantillon si aucune des deux réductions suivantes ne raccourcit le circuit :
  - **R** : propagation des constantes et des doublons, élagage, puis élimination d'une porte quand chacun de ses lecteurs se recalcule par une seule porte sans elle ;
  - **W4** : réécriture exacte des fenêtres à au plus 4 feuilles, avec la table exacte de n = 4 et le cône libre de la racine.
- **Pourquoi ce choix.** Les circuits minimaux de taille k sont exactement les circuits irredondants de taille k dont la fonction a la complexité k, et ils passent toujours les deux filtres (vérifié : aucun rejet de minimal). Sur E⁼ₖ, la loi de Q est donc ρₖ (pondération par r). Elle est contaminée par les fonctions de complexité < k que le filtre local laisse passer. Q supprime trois biais de P0 :
  - l'ordre des portes ;
  - les portes dégénérées ;
  - les doublons.

  Il cible ρ, dont l'écart à ν sur p_0,1 est faible à n = 5 (publié).
- **Validation de la chaîne.** Filtrée par la table exacte, elle estime ρₖ. À n = 5, elle redonne les valeurs ρ publiées sur p_0,25 :

| k | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| ρ̂ (chaîne) | 0,4761 | 0,3764 | 0,2910 | 0,2450 | 0,2230 |
| ρ publiée | 0,4800 | 0,3745 | 0,2903 | 0,2423 | 0,2234 |

**Calibration (règle figée : |p_Q − p_exact| ≤ 0,10 sur p_0,1, à tous les niveaux communs de n = 5 et 6) :**

| n | k | gardés | p_0,1 Q [IC 95 %] | exact | écart | p_0,25 Q / exact | p_z Q / exact | E[D] Q / exact | part de C = k parmi les gardés |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 2 | 20 921 | 0,803 [0,797 ; 0,808] | 0,737 | +0,066 | 0,476 / 0,351 | 0,041 / 0,018 | 0,212 / 0,170 | 1,00 |
| 5 | 3 | 21 918 | 0,874 [0,870 ; 0,879] | 0,870 | +0,004 | 0,376 / 0,286 | 0,052 / 0,016 | 0,208 / 0,179 | 1,00 |
| 5 | 4 | 21 030 | 0,838 [0,832 ; 0,842] | 0,818 | +0,019 | 0,291 / 0,233 | 0,048 / 0,018 | 0,186 / 0,165 | 1,00 |
| 5 | 5 | 21 890 | 0,833 [0,828 ; 0,838] | 0,800 | +0,033 | 0,296 / 0,201 | 0,030 / 0,007 | 0,182 / 0,152 | 0,86 |
| 5 | 6 | 20 854 | 0,848 [0,843 ; 0,852] | 0,787 | +0,060 | 0,322 / 0,163 | 0,037 / 0,006 | 0,191 / 0,141 | 0,60 |
| 5 | 7 | 18 789 | 0,852 [0,847 ; 0,857] | 0,773 | +0,079 | 0,340 / 0,138 | 0,044 / 0,004 | 0,197 / 0,133 | 0,30 |
| 5 | 8 | 16 731 | 0,847 [0,841 ; 0,852] | 0,764 | +0,083 | 0,337 / 0,125 | 0,042 / 0,003 | 0,195 / 0,128 | (C ≥ 8 inconnu) |
| 6 | 2 | 21 007 | 0,798 [0,792 ; 0,803] | 0,772 | +0,026 | 0,401 / 0,246 | 0,318 / 0,140 | 0,208 / 0,168 | 1,00 |
| 6 | 3 | 20 045 | 0,758 [0,752 ; 0,764] | 0,777 | −0,019 | 0,450 / 0,361 | 0,229 / 0,100 | 0,204 / 0,173 | 1,00 |
| 6 | 4 | 18 737 | 0,728 [0,722 ; 0,735] | 0,731 | −0,003 | 0,360 / 0,266 | 0,179 / 0,083 | 0,184 / 0,159 | 1,00 |
| 6 | 5 | 19 010 | 0,760 [0,754 ; 0,766] | 0,706 | +0,054 | 0,372 / 0,245 | 0,184 / 0,071 | 0,190 / 0,150 | 0,86 |
| 6 | 6 | 21 830 | 0,754 [0,748 ; 0,760] | 0,680 | +0,075 | 0,389 / 0,213 | 0,191 / 0,054 | 0,191 / 0,140 | 0,62 |
| 6 | 7 | 23 057 | 0,760 [0,755 ; 0,766] | 0,657 | **+0,104** | 0,386 / 0,183 | 0,197 / 0,042 | 0,193 / 0,132 | 0,37 |

**Conclusion de la calibration.** L'écart maximal sur p_0,1 vaut 0,083 à n = 5 et **0,104 à n = 6** (k = 7 ; l'intervalle de l'écart, [0,098 ; 0,109], contient le seuil). **Q n'est pas retenu.**
- **Sens du biais.** Q penche **vers le déséquilibre** sur p_0,25, p_z et E[D] à tous les niveaux, et sur p_0,1 à 11 niveaux sur 13. L'écart sur p_0,1 **croît avec k** à n = 5 comme à n = 6.
- **Origine du biais.** La contamination par les complexités inférieures domine : la part de C = k parmi les gardés tombe à 0,37 à (6, 7). La multiplicité vient en second (ρ̂ − ν sur p_0,1 : +0,028, +0,025, +0,037 à n = 6, k = 5, 6, 7).
- **Conséquence (règle figée).** Le biais vers le déséquilibre rend fragile un signal pour H.

**ρ − ν sur p_0,25 (point de rupture 1 de C), ρ estimée par la chaîne filtrée exactement :**

| n | k = 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| 4 | +0,083 | +0,024 | +0,014 | +0,041 | +0,037 | +0,009 |
| 5 | +0,125 | +0,090 | +0,058 | +0,044 | +0,060 | +0,076 |
| 6 | +0,156 | +0,089 | +0,094 | +0,076 | +0,076 | +0,061 |

L'écart ne croît pas de façon suivie avec k. Il remonte seulement à n = 5 pour k = 5 à 7, et décroît à n = 6. Le point de rupture 1 **ne se réalise pas**. Ces valeurs sont des estimations, avec une incertitude d'environ ±0,01, plus large à (4, 7) où l'on n'a que 1 592 échantillons.

## 4. Tables n = 7 à 10 (proxy Q, biais vers le déséquilibre)

L'IC à 95 % est un intervalle de Wilson. L'écart type par lots (une chaîne par fil, douze chaînes) est donné dans `sorties/analyse.md` : il vaut 0,002 à 0,009 tant qu'on garde au moins 15 000 échantillons. Extrait :

| n | k | gardés | p_0,1 [IC 95 %] | p_0,25 | p_z | E[D] |
|---|---|---|---|---|---|---|
| 7 | 2 | 21 129 | 0,755 [0,749 ; 0,760] | 0,437 | 0,437 | 0,207 |
| 7 | 5 | 22 021 | 0,716 [0,710 ; 0,722] | 0,323 | 0,323 | 0,192 |
| 7 | 10 | 20 786 | 0,733 [0,727 ; 0,739] | 0,342 | 0,342 | 0,200 |
| 7 | 20 | 19 844 | 0,752 [0,746 ; 0,758] | 0,350 | 0,350 | 0,204 |
| 7 | 40 | 11 332 | 0,761 [0,753 ; 0,769] | 0,379 | 0,379 | 0,212 |
| 8 | 2 | 20 774 | 0,675 [0,669 ; 0,681] | 0,433 | 0,555 | 0,214 |
| 8 | 8 | 23 787 | 0,709 [0,703 ; 0,714] | 0,394 | 0,469 | 0,205 |
| 8 | 16 | 22 035 | 0,717 [0,711 ; 0,723] | 0,403 | 0,476 | 0,210 |
| 8 | 32 | 19 447 | 0,736 [0,730 ; 0,742] | 0,426 | 0,499 | 0,217 |
| 8 | 64 | 2 824 | 0,769 [0,753 ; 0,784] | 0,448 | 0,528 | 0,227 |
| 9 | 2 | 21 180 | 0,719 [0,713 ; 0,725] | 0,443 | 0,597 | 0,223 |
| 9 | 10 | 23 109 | 0,717 [0,712 ; 0,723] | 0,410 | 0,577 | 0,213 |
| 9 | 30 | 23 209 | 0,731 [0,725 ; 0,736] | 0,432 | 0,600 | 0,222 |
| 9 | 60 | 6 882 | 0,736 [0,725 ; 0,746] | 0,441 | 0,610 | 0,225 |
| 9 | 120 | 544 | 0,757 [0,720 ; 0,791] | 0,500 | 0,645 | 0,246 |
| 10 | 2 | 20 882 | 0,723 [0,717 ; 0,729] | 0,485 | 0,723 | 0,232 |
| 10 | 10 | 21 712 | 0,741 [0,735 ; 0,747] | 0,434 | 0,647 | 0,223 |
| 10 | 30 | 23 727 | 0,764 [0,759 ; 0,770] | 0,456 | 0,673 | 0,233 |
| 10 | 60 | 8 758 | 0,765 [0,756 ; 0,774] | 0,471 | 0,678 | 0,239 |
| 10 | 100 | 1 293 | 0,774 [0,751 ; 0,796] | 0,480 | 0,677 | 0,240 |
| 10 | 199 | 52 | 0,789 [0,660 ; 0,878] | 0,481 | 0,712 | 0,264 |

- **Grilles complètes** dans `sorties/analyse.md` : n = 7, k = 2 à 40 (23 points) ; n = 8, k = 2 à 64 (17) ; n = 9, k = 2 à 120 (16) ; n = 10, k = 2 à 199 (19).
- **Points à moins de 20 000 échantillons gardés**, à cause du plafond de temps : leurs IC sont donnés. Il s'agit de n = 8 avec k ≥ 40, de n = 9 avec k ≥ 50 et de n = 10 avec k ≥ 50.
- **Lecture.** Sous Q, p_0,1 reste entre 0,68 et 0,81 sur toute la grille et croît légèrement avec k, alors que l'uniforme vaut 0,31, 0,14, 0,063 et 0,035. Les circuits irredondants **non filtrés** donnent 0,72 à 0,80. Q hérite donc sa forme de la structure des circuits.

## 5. ŝ, k*, κ, k*_z, κ_z

**Saturation P0 + R** (taille réduite moyenne E[k′] selon la taille tirée K, 6 000 tirages par point) :

| n | K = 10 | 20 | 40 | 80 | 120 | 150 | 199 | 2ⁿ/n |
|---|---|---|---|---|---|---|---|---|
| 5 | 2,9 | 4,0 | 5,5 | 7,5 | 7,5 | 10,2 | 11,3 | 6,4 |
| 6 | 3,7 | 5,3 | 7,9 | 12,5 | 13,5 | 17,5 | 20,2 | 10,7 |
| 7 | 4,2 | 6,4 | 10,3 | 16,5 | 19,9 | 24,3 | 28,3 | 18,3 |
| 8 | 4,6 | 7,5 | 12,1 | 19,4 | 24,8 | 31,9 | 36,7 | 32,0 |
| 9 | 5,0 | 8,4 | 13,9 | 23,1 | 29,4 | 39,2 | 48,1 | 56,9 |
| 10 | 5,7 | 9,2 | 15,1 | 27,8 | 37,6 | 44,3 | 55,6 | 102,4 |

On n'observe aucun plateau pour n ≥ 6 jusqu'à K = 199 : **ŝ(n) n'est pas déterminé**, et ŝ(n) ≥ E[k′](199) (écart 1). Avec ŝ_th = 2ⁿ/n :

| n | k* (p_0,1 ≤ ½) | κ = k*/ŝ_th | k*_z (p_z ≤ ½) | κ_z |
|---|---|---|---|---|
| 7 | non atteint jusqu'à 40 | > 2,19 | 2 | 0,11 |
| 8 | non atteint jusqu'à 64 | > 2,00 | 3 (p_z ≈ 0,46 à 0,53 sur toute la grille : fragile) | 0,09 |
| 9 | non atteint jusqu'à 120 | > 2,11 | non atteint jusqu'à 120 | > 2,11 |
| 10 | non atteint jusqu'à 199 | > 1,94 | non atteint jusqu'à 199 | > 1,94 |

- **Ajustement log-log de k*(n).** Il est impossible, faute de k* fini.
- **p_z n'est pas comparable d'un n à l'autre.** Le seuil z ≥ 3 équivaut à D ≥ 3/(2√t), soit 0,25 à n = 7 et 0,14 à n = 10. Sous une loi de forme fixe, p_z croît donc avec n.

## 6. Verdict selon les règles figées

1. **Proxy retenu : aucun.** Q échoue à n = 6, k = 7 (+0,104 > 0,10). Ses nombres ne valent que par le sens de leur biais, vers le déséquilibre, croissant avec k.
2. **Si Q avait été retenu.** p_0,1 ne descend pas sous ½ avant ŝ(n) à n = 9 et 10, ni même jusqu'à environ 2·2ⁿ/n : la règle donnerait une **indication pour H**. Mais un biais vers le déséquilibre rend fragile un signal pour H, et ce biais atteint déjà 0,10 à n = 6.
3. **Indication contre H : non.** κ ne décroît pas (k* n'est jamais atteint).
4. **Verdict : indécis.** Il manque deux choses :
   - **un proxy calibré au-delà de k ≈ 7 à n = 6.** L'ingrédient nommé est un test de minimalité plus fort que la réécriture locale à 4 feuilles : une synthèse exacte de fenêtres plus larges, ou une minimisation exacte par satisfiabilité, absente ici. La contamination par les complexités inférieures fait l'essentiel de l'écart ;
   - **une saturation ŝ(n) observable.** Il faudrait un réducteur assez fort pour que la taille réduite plafonne.
5. **Critère secondaire de C** (aucun proxy retenu ; sous Q, à titre indicatif). p_0,1 reste au-dessus de 0,7 partout, sauf à (8, 2) où il vaut 0,675, et ne décroît pas avec k (« H confortée » au sens de C, `[Inférence]`, fragile). Sous la loi **exacte** à n = 6, en revanche, p_0,1 passe sous 0,7 dès k = 6 et décroît avec k, sans atteindre 0,5 à k ≤ 7.
6. **Point de rupture 1 de C.** Il ne se réalise pas (§ 3).

Niveau de la conclusion : indication de niveau 1 au plus. Les tailles n ≤ 10 sont hors du régime de H (protocole).

## 7. Limites, temps, commandes

**Limites :**
- Le proxy n'est calibré que là où la loi exacte existe (k ≤ 8 à n = 5, k ≤ 7 à n = 6). Au-delà, sa contamination est inconnue, mais la tendance montre qu'elle croît.
- Les échantillons gardés successifs viennent d'une même chaîne. L'écart type par lots est donné à côté de l'IC de Wilson, qui suppose l'indépendance.
- Pour n ≥ 7, on n'a aucun filtre exact : le « niveau k » de Q est une borne supérieure de la complexité.
- La loi exacte s'arrête à n = 6, k = 7 : il faudrait E₇ complet en mémoire (environ 9·10⁸ classes), et la machine a 16 Go.

**Temps mesuré** (horloge murale, 12 cœurs partagés avec l'expérimentateur 1) :

| Calcul | Durée |
|---|---|
| Loi exacte, ensemble des passes | ≈ 10 min |
| dont n = 5, K = 8 | 6 min 49 s (1 658 s de processeur) |
| dont n = 6, K = 7 | 39 s |
| Calibration n = 4, 5, 6 | ≈ 1 min |
| Saturation P0 | 1 min 08 s |
| Proxy n = 7 à 10 | 18 min 39 s (5 226 s de processeur) |
| **Total** | **≈ 40 min murales, ≈ 2,2 h de processeur** |

Le budget de trois heures est respecté.

**Graines.**
- Point (n, k) : 20261207 + 1000·n + k.
- Essai pilote : la même graine + 500 000.
- Fil i : graine·1 000 003 + i, générateur xoshiro256**, 12 fils.
- Brûlage : 50 balayages. Éclaircissement : 1 balayage, soit k mouvements.
- Les résultats dépendent du nombre de fils (12).

**Commandes** (depuis `laboratoire/07_EXPERIMENTS/CYC-0086/test-H/experimentateur-2/src`) :

```
cc -O3 -march=native -o exact  exact.c  -lpthread
cc -O3 -march=native -o exact2 exact2.c -lpthread
cc -O3 -march=native -o exact3 exact3.c -lpthread
cc -O3 -march=native -o proxy  proxy.c  -lpthread
./exact2 4 7 22 20 4  ../tables/n4 > ../sorties/exact2_n4_K7.json
./exact2 5 7 26 26 12 ../tables/n5 > ../sorties/exact2_n5_K7.json
./exact2 6 7 27 26 12 ../tables/n6 > ../sorties/exact2_n6_K7.json
./exact3 5 8 26 26 8              > ../sorties/exact3_n5_K8.json
python3 -B lancer.py q 4 2,3,4,5,6,7 60
python3 -B lancer.py q 5 2,3,4,5,6,7,8,9,10 60
python3 -B lancer.py q 6 2,3,4,5,6,7,8,9,10,11,12 90
python3 -B lancer.py q 7 2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,22,24,27,30,35,40 30
python3 -B lancer.py q 8 2,3,4,6,8,10,12,14,16,20,24,28,32,40,48,56,64 30
python3 -B lancer.py q 9 2,3,4,6,8,10,14,18,24,30,40,50,60,80,100,120 60
python3 -B lancer.py q 10 2,3,4,6,8,10,14,18,24,30,40,50,60,80,100,120,150,180,199 60
for n in 5 6 7 8 9 10; do python3 -B lancer.py p0 $n 4,6,8,10,12,15,20,25,30,40,50,60,80,100,120,150,180,199; done
python3 -B analyse.py > ../sorties/analyse.md
```

Le pilote `lancer.py` ajoute ses sorties à `sorties/proxy_q.jsonl` et `sorties/proxy_p0.jsonl` : il faut les vider avant de rejouer. Le nombre de tirages s'adapte au temps mesuré, donc une machine plus lente donne d'autres tailles d'échantillon.

**Fichiers produits** (dossier `test-H/experimentateur-2/`) :
- `src/` : exact.c, exact2.c, exact3.c, proxy.c, stats.py, lancer.py, analyse.py ;
- `sorties/` : exact*_n*_K*.json, proxy_q.jsonl, proxy_p0.jsonl, analyse.md, kstar.json ;
- `tables/` : représentants canoniques sous S_n par niveau, n = 4, 5, 6 ;
- `journal/` : journaux d'exécution.
