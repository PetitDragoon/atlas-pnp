# Test de la conjecture H aux tailles accessibles · confrontation de la direction (7 décembre 2026)

Protocole figé : [protocole.md](../CYC-0086/test-H/protocole.md), SHA-256 e5b1374e90c14487039e63ebe7a7b4935131cbfaab9755c5edd2a7a566318bbc, en lecture seule. Je l'ai recontrôlé après les deux calculs, et il n'a pas changé.

Les deux rapports viennent d'intervenants distincts, qui ne se sont pas lus :
- l'expérimentateur 1, qui a mené l'expérience complète : [compte rendu](CYC-0086-test-H-experimentateur-1.md), SHA-256 6435ecff… ;
- l'expérimentateur 2, qui a fait le recalcul indépendant avec un code écrit de zéro et un autre proxy : [compte rendu](CYC-0086-test-H-experimentateur-2.md), SHA-256 a4927fe0….

## Questions et réponses

**Le test confirme-t-il ou réfute-t-il la conjecture H ?** Ni l'un ni l'autre. Les deux expérimentateurs concluent « indécis » selon les règles figées. Aucun proxy de la loi ν ne passe la calibration : les trois proxys de l'expérimentateur 1 et le proxy Q de l'expérimentateur 2 manquent tous le seuil de 0,10, de 0,0006 à 0,06 près. Tous penchent vers le déséquilibre, c'est-à-dire du côté de H. Leurs nombres pour n = 7 à 10 (p_0,1 entre 0,67 et 0,85, sans jamais descendre sous ½) ne peuvent donc pas compter pour H.

**Qu'apprend-on de sûr ?** Deux choses.
- **La loi exacte est connue plus loin qu'avant**, jusqu'à n = 6, k = 7 et n = 5, k = 8. Elle montre un déséquilibre qui **diminue** quand k croît. À n = 6, la part déséquilibrée au-delà de trois écarts-types du bruit passe de 0,14 à 0,04. Ce recul est attendu près de la saturation et ne décide rien.
- **La cause de l'échec des proxys est identifiée**, de la même façon par les deux. Les circuits « réduits » ne sont pas minimaux : seuls 29 % le sont à (n, k′) = (6, 5) chez le premier, et 37 % à (6, 7) chez le second. Les fonctions plus simples qui s'y glissent sont plus déséquilibrées.

**Que faut-il pour aller plus loin ?** Un test de minimalité exact à n ≥ 7 : la synthèse exacte de circuits par satisfiabilité. Il faut aussi une saturation mesurable.

## Concordance des deux calculs exacts

| (n, k) | \|E⁼ₖ\| | p_0,1 | p_0,25 | p_z | E[D] | Implantations |
|---|---|---|---|---|---|---|
| (5, 7) | 63 401 728 | 0,7734 | 0,1384 | 0,0036 | 0,1331 | E1, E2 (deux programmes) ; \|E⁼₇\| déjà chez B au cycle 86 |
| (5, 8) | 383 877 392 | 0,7639 | 0,1248 | 0,0030 | 0,1283 | E2 seul (exact3) |
| (6, 2) | 2 280 | 0,7719 | 0,2456 | 0,1404 | 0,1684 | E1, E2 |
| (6, 3) | 33 910 | 0,7771 | 0,3613 | 0,1003 | 0,1731 | E1, E2 |
| (6, 4) | 500 076 | 0,7310 | 0,2662 | 0,0828 | 0,1590 | E1, E2 |
| (6, 5) | 7 543 890 | 0,7058 | 0,2446 | 0,0710 | 0,1500 | E1, E2 |
| (6, 6) | 115 960 560 | 0,6796 | 0,2130 | 0,0544 | 0,1404 | E1 (0,679595 ; 0,213022 ; 0,054401 ; 0,140386), E2 : identiques |
| (6, 7) | 1 876 904 128 | 0,6565 | 0,1827 | 0,0416 | 0,1321 | E2 seul (exact2) |

Références de l'uniforme : à n = 5, p_0,1 = 0,7539 et E[D] = 0,1230 ; à n = 6, p_0,1 = 0,5034, p_z = 0,0026 et E[D] = 0,0881.

Les deux expérimentateurs retrouvent à toutes les décimales publiées les valeurs exactes du § 4 de [CYC-0086-experience.md](CYC-0086-experience.md) (n = 4 et 5). J'ai moi-même rapproché la ligne (6, 6) dans les sorties brutes des deux dossiers.

Deux lignes viennent d'une seule implantation, (5, 8) et (6, 7). L'expérimentateur 2 signale que ses trois programmes coïncident sur leurs lignes communes. Elles restent à recalculer par un second programme avant de servir à une décision.

## Calibration des proxys

| Proxy | Principe | Pire écart sur p_0,1 (n = 5, 6) | Sens | Retenu |
|---|---|---|---|---|
| P0 (E1) | circuits aléatoires, toutes portes utiles | 0,142 | vers le déséquilibre | non |
| P1 (E1) | P0 réduit à un minimum local, classé par k′ | 0,162 | vers le déséquilibre | non |
| P2 (E1) | P1 repondéré par 1/r̂, r̂ = ∏(2d − 3)!! sur les blocs associatifs | 0,1006 ± 0,0036 à (6, 6) | vers le déséquilibre, croissant avec k | non, à la limite |
| Q (E2) | Metropolis sur les circuits irredondants, filtre de resubstitution et de fenêtres à 4 entrées | 0,104 à (6, 7), IC [0,098 ; 0,109] | vers le déséquilibre, croissant avec k | non, à la limite |

Mécanismes distincts, même diagnostic. E1 vise ν par une repondération et E2 vise ρ, puis compare. Tous deux mesurent que l'écart vient surtout de la **contamination par des fonctions de complexité plus petite**. L'oracle de E1 (restreint aux circuits vraiment minimaux, repondéré par le r exact) n'est qu'à 0,02 de la loi exacte : la repondération n'est pas le maillon faible.

## Verdict selon les règles figées

**Indécis**, pour les deux. Je n'en change pas la lecture.
- **Aucun proxy n'est retenu.** Le signal « p_0,1 ne descend jamais sous ½ jusqu'à environ 2ⁿ/n » (E2) ou jusqu'à 6·2ⁿ/n (E1, sous P0 et P1) vient de proxys biaisés vers le déséquilibre. Les règles le classent comme fragile.
- **κ(n) n'est défini sous aucun proxy**, et l'ajustement log-log est impossible.
- **ŝ(n) n'est pas observable** : la taille réduite ne plafonne pas. Les deux ont pris 2ⁿ/n, écart déclaré.
- La lecture de p_z aux petits k est dégénérée chez les deux : E2 trouve k*_z = 2 et 3 à n = 7 et 8, puis aucune transition à n = 9 et 10.

**Critère secondaire de C.** Sous les proxys, p_0,1 reste au-dessus de 0,7 presque partout. Sous la loi exacte, à n = 6, il passe sous 0,7 dès k = 6.

**Point de rupture 1 de C.** Ni E1 ni E2 ne voient l'écart ρ − ν sur p_0,25 croître de façon suivie. Les deux notent une remontée à n = 5 sur les derniers niveaux (+0,041, +0,060, +0,062 chez E1 ; +0,044, +0,060, +0,076 chez E2, estimés par la chaîne) et une baisse à n = 6. À surveiller, sans conclusion.

## Ce que la direction retient

1. **Le test ne déplace pas C-493.** H reste une conjecture. Aucun calcul à n ≤ 10 ne vit dans son régime, comme le protocole l'annonçait.
2. **La loi exacte va dans le sens d'un rééquilibrage avec k aux tailles calculées.** `[Inférence]` Si la baisse d'environ 0,025 par niveau de p_0,1 à n = 6 se prolongeait, p_0,1 passerait sous ½ vers k ≈ 13, soit à peu près 2⁶/6. Rien ne permet aujourd'hui de dire si ce point suit la saturation ou une taille polynomiale : c'est exactement la question de κ(n).
3. **L'ingrédient qui manque est technique, et il est nommé.** Il faut un échantillonneur de fonctions de complexité **exacte** k pour n = 7 à 10. Concrètement : un tirage de circuits, puis une certification de minimalité par synthèse exacte avec un solveur de satisfiabilité (Kojevnikov 2009 ; Haaswijk 2020 ; Knuth 2011, § 7.1.2), puis la repondération par r, dont l'oracle de E1 montre qu'elle suffit.

## Pièces

- Protocole : `07_EXPERIMENTS/CYC-0086/test-H/protocole.md`.
- Programmes et sorties :
  - `07_EXPERIMENTS/CYC-0086/test-H/experimentateur-1/` (`lancer.sh` rejoue tout ; les gros binaires sont régénérés hors du projet) ;
  - `07_EXPERIMENTS/CYC-0086/test-H/experimentateur-2/` (`src/lancer.py`, `sorties/analyse.md`).

## Coût mesuré

- Expérimentateur 1 : environ 318 000 jetons, 32 minutes d'agent, dont environ 25 minutes de calcul sur 12 fils.
- Expérimentateur 2 : environ 303 000 jetons, 50 minutes d'agent, dont 2,2 heures de processeur.
