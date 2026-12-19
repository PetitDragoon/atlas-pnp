# CYC-0084 · Expérience du rédacteur

Rédacteur de la démonstration et de l'expérience du cycle 84 (phase 6), 4 décembre 2026, session Claude (Opus 5.5), contexte distinct des explorateurs et de la direction. Programme : [`07_EXPERIMENTS/CYC-0084/experience.py`](../CYC-0084/experience.py). Démonstration contrôlée : [`05_PROOFS/DRAFTS/CYC-0084.md`](../../05_PROOFS/DRAFTS/CYC-0084.md). Pièces lues : énoncé, carte, confrontation, explorations A, B et C, dossier du bibliothécaire, seconde recherche, programmes des trois explorateurs. Non lus : notes de la direction, `memoire/evaluation/`.

## Questions et réponses

**D'où vient l'écart entre 447 480 et 455 062 bits à n = 103 ?** Il vient du minorant du coefficient binomial, pas du majorant U de log₂|Eₘ₋d|. C minore binom(N, H) par (N/H)^H. Dans son programme, le terme d'entropie perd en flottants sa partie ≈ H·log₂ e. La seconde recherche emploie un minorant complet. L'écart mesuré vaut 7 577,9 bits, contre p·log₂ e = 7 578,5. Les deux nombres sont des minorants justes. La valeur certifiée en arithmétique exacte est **θ₁₀₃ ≤ 2^(−455 063)**, avec h = 16.

**La fenêtre β = 1, c = 1 est-elle décidée ?** En partie. Les bornes du cycle décident θₙ < 1/4 pour n = 15 à 20 (Plünnecke, meilleur h) et pour n = 45 à 50 (pas renforcé et Plünnecke), puis pour tout n ≥ 46 par le théorème B. Les longueurs 21 à 44 ne sont décidées par aucune borne.

**Qu'est-ce qui est calculé, et qu'est-ce qui est démontré ?** Le programme calcule des valeurs numériques de bornes démontrées : paramètres exacts, premiers rangs, majorants. Il relance aussi les contrôles finis de B et de C aux longueurs 2, 3 et 4. Il ne vérifie aucune preuve. Le régime m ≥ d commence à n = 15 et n'est jamais énuméré.

## Ce que le carnet savait déjà

La [démonstration](../../05_PROOFS/DRAFTS/CYC-0084.md#ce-que-le-carnet-savait-déjà) donne les requêtes au carnet, par les mots et par le sens, et ce qu'elles ont rendu. Pour le calcul lui-même, le carnet avait :
- les tables de B, en flottants, sortie `explorateur-b/analyse_sortie.txt` ;
- les bornes de C, en flottants avec lgamma, dans `bornes2.py` ;
- le recalcul de la seconde recherche, non versé.

Aucun calcul n'était en arithmétique exacte.

## Commandes et durées

Machine du carnet, Python 3.14.8, 4 décembre 2026.

| Commande | Durée mesurée | Sortie |
|---|---:|---|
| `cd laboratoire/07_EXPERIMENTS/CYC-0084 && python3 -I experience.py > sorties/experience_sortie.txt` | 62 s au total, dont 58 s pour la relance des petits contrôles | `sorties/experience_sortie.txt` |
| même commande avec `--sans-petits` | 3,7 s | — |

La relance des petits contrôles se fait dans un dossier temporaire (`tempfile`), par `python3 -B`. Les programmes de B et de C écrivent leurs fichiers intermédiaires dans ce dossier (`couts_n*.bin`, `E4.pkl`). Leurs sorties complètes sont conservées dans `07_EXPERIMENTS/CYC-0084/sorties/`.

## Méthode exacte

- **Entiers exacts** pour a = ⌊2^(βn)/(cn)⌋ : recherche dichotomique sur (a·u·n)^Q ≤ 2^(Pn)·v^Q, avec β = P/Q et c = u/v. Mêmes entiers pour m, p et d, et pour les conditions de persistance (lemme 9) : n* et 2^(βn) ≥ c·n·q(n).
- **Logarithmes.** Tout log₂ est encadré par deux rationnels de dénominateur 2^64. On élève au carré en virgule fixe, avec 128 bits, arrondi par défaut pour la borne basse et par excès pour la borne haute. Les invariants sont écrits dans le code. log₂ e est encadré à partir de la série de e, tronquée à 25 termes avec son reste.
- **Factorielles.** log₂ k! est exact pour k ≤ 3 000. Au-delà, on emploie l'encadrement e·(k/e)^k ≤ k! ≤ e·√k·(k/e)^k (lemme 10).
- **Coefficients binomiaux.** On prend le maximum de trois minorants démontrés (lemmes 11 et 12), et l'on majore par N^H/H!.
- **Décisions.** « Sous 1/4 » signifie que la borne haute de l'encadrement de log₂ θ est < −2. « Non » signifie que la borne basse est ≥ −2. « Indécis » ne s'est jamais produit. Les flottants ne servent qu'à proposer des candidats h ; les candidats sont ensuite comparés en rationnels.

## 1. Couples (c, β) : premier n, persistance, bornes (sortie, § 1)

| (c, β) | n₀ | n* | n₁ | trous dans [n₀, n₁] | a | m | d | s = m − d |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| (1, 1/4) | 103 | 23 | 103 | aucun | 547 879 | 547 775 | 541 059 | 6 716 |
| (1, 1/2) | 41 | 12 | 41 | aucun | 36 168 | 36 126 | 33 620 | 2 506 |
| (1, 3/4) | 23 | 8 | 23 | aucun | 6 777 | 6 753 | 5 819 | 934 |
| (1, 9/10) | 17 | 6 | 18 | aucun | 2 373 | 2 355 | 2 312 | 43 |
| (1000, 1/4) | 152 | 23 | 152 | aucun | 1 808 407 | 1 808 254 | 1 744 352 | 63 902 |

Pour chaque couple, le programme vérifie aussi que m < d pour tout n < n₀.

Majorants de log₂ θₙ au premier n (bornes hautes sûres). « Iso » renvoie au théorème 1 et « Pl. » à l'annexe A :

| (c, β) | n | iso (Lₙ/N)^p | forme explicite (oₙ) | iso (Λ′/N)^p | iso renforcée | U = Λ′_{m−d} | Pl. forme close | Pl. meilleur h (h) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| (1, 1/4) | 103 | −412 571,2 | −412 218,2 (−0,2229) | −416 676,8 | −421 929,8 | 122 248,2 | −446 714,3 | −455 062,9 (16) |
| (1, 1/2) | 41 | −17 023,0 | −16 954,5 (−0,1763) | −17 626,4 | −18 446,4 | 42 062,4 | −20 181,8 | −21 457,9 (36) |
| (1, 3/4) | 23 | −1 365,8 | −1 340,5 (−0,1334) | −1 542,0 | −1 792,3 | 14 374,3 | −2 065,4 | −2 457,9 (39) |
| (1, 9/10) | 17 | −146,1 | −130,3 (−0,1064) | −236,6 | −340,7 | 514,7 | −905,0 | −1 154,7 (3) |
| (1000, 1/4) | 152 | −1 442 576,1 | −1 441 863,6 (−0,6759) | −1 451 722,5 | −1 463 198,5 | 1 368 361,7 | −1 498 810,7 | −1 516 492,8 (83) |

Les valeurs en flottants de A, de B, du bibliothécaire et de la seconde recherche sont retrouvées à moins de deux unités près : 412 571, 416 677, 421 930, 17 023, 1 366, 146, 1 442 576, 446 713 et 21 457.

## 2. L'écart à n = 103 (sortie, § 2)

| U (majorant de log₂\|Eₛ\|, s = 6 716) | valeur | minorant de binom(N, hp) | h | log₂(1/θ) ≥ |
|---|---:|---|---:|---:|
| lemme 8, M = ⌊16^s(n+s+2)^(2s+1)/s!⌋ entier exact | 122 241,919 | (N/H)^H seul | 16 | 447 485,4 |
| idem | 122 241,919 | maximum des trois | 16 | **455 063,3** |
| code de C, n + 2 + s·T(s) entier exact | 122 254,610 | (N/H)^H seul | 16 | 447 484,6 |
| idem | 122 254,610 | maximum des trois | 16 | 455 062,5 |
| forme close du lemme 2 de C | 122 267,749 | (N/H)^H seul | 16 | 447 483,8 |
| idem | 122 267,749 | maximum des trois | 16 | 455 061,7 |

À h = 16 et H = 84 048 : 7 403 255,009 ≤ log₂ binom(2^103, H) ≤ 7 403 263,189. La largeur est de 8,2 bits, soit 0,5 bit sur log₂ θ.

**Conclusion.**
- Le choix de U déplace le résultat de moins de 2 bits.
- Le choix du minorant binomial le déplace de 7 578 bits.
- C retrouve 447 480 avec (N/H)^H. Les 5 bits restants viennent de ses flottants (lgamma).
- La seconde recherche retrouve 455 062 avec un minorant complet.
- **Valeur certifiée : θ₁₀₃ ≤ 2^(−455 063).**

## 3. Fenêtre β = 1, c = 1, n = 15 à 50 (sortie, § 3)

Le contrôle préalable vérifie qu'à (1, 1), m < d pour n = 2 à 14 (lemme 5). Extrait de la table complète, en majorants de log₂ θₙ ; ✗ signifie « pas sous 1/4 », et un tiret « sans objet » :

| n | iso (Lₙ/N)^p | iso (Λ′/N)^p | iso renforcée | théorème B | Pl. close | Pl. meilleur h (h) |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | 83,29 ✗ | 13,74 ✗ | 28,85 ✗ | — | −93,35 | −241,17 (53) |
| 20 | 156,06 ✗ | 14,84 ✗ | 30,54 ✗ | — | 182,85 ✗ | −9,94 (2 709) |
| 21 | 173,29 ✗ | 14,73 ✗ | 30,20 ✗ | — | — | 0,20 ✗ (4 995) |
| 27 | 296,50 ✗ | 12,74 ✗ | 25,80 ✗ | — | — | 16,30 ✗ |
| 43 | 794,83 ✗ | 0,50 ✗ | 1,00 ✗ | — | — | 0,69 ✗ |
| 44 | 834,24 ✗ | −0,52 ✗ | −1,04 ✗ | −0,52 ✗ | 945,48 ✗ | −0,72 ✗ |
| 45 | 874,63 ✗ | −1,56 ✗ | **−3,12** | −1,56 ✗ | 988,44 ✗ | **−2,16** |
| 46 | 916,00 ✗ | **−2,63** | −5,25 | −2,63 | 1 032,37 ✗ | −3,64 |
| 50 | 1 091,27 ✗ | −7,12 | −14,22 | −7,12 | 1 217,88 ✗ | −9,87 |

Longueurs où chaque borne décide θₙ < 1/4 :
- isopérimétrie, comptage grossier : aucune ;
- isopérimétrie, comptage par m! : 46–50 ;
- isopérimétrie renforcée, comptage par m! : 45–50 ;
- théorème B analytique, (1 − δₙ)^p : 46–50 ;
- Plünnecke, forme close : 15 ;
- Plünnecke, meilleur h : 15–20 et 45–50 ;
- **réunion : 15–20 et 45–50 ; non décidées : 21–44.**

Ce que cela tranche entre les rapports :
- C avait raison sur 15–20 et sur la fenêtre ouverte 21–44.
- A annonçait 46 (théorème B), B « non vide dès 44 », ce qui n'est pas « sous 1/4 ». Le pas renforcé gagne la longueur 45.
- Au-delà de 50, le théorème B démontre θₙ < 1/4 pour tout n ≥ 46.

Les marges ne sont pas minces au sens numérique. À n = 45, la borne vaut −3,12, avec un encadrement de largeur < 10⁻¹².

## 4. β > 1 (sortie, § 4)

Premier n où m − d ≥ nN − 1 (lemme D), donc θₙ = 1 :
- 44 pour (1, 5/4) ;
- 144 pour (1, 11/10) ;
- 93 pour (1000, 5/4).

La condition est vérifiée en entiers sur les deux cents longueurs suivantes.

## 5. Contrôles exacts de B et de C aux longueurs 2, 3, 4 (relance, sortie § 5)

| Programme | Durée | Sortie conservée | Résultat |
|---|---:|---|---|
| `explorateur-b/couts.py 2` | 0,0 s | `sorties/b-couts-n2.txt` | coûts : 4 de coût 0, 12 de coût 1 |
| `explorateur-b/couts.py 3` | 0,1 s | `sorties/b-couts-n3.txt` | 5, 33, 114, 80, 24 |
| `explorateur-b/couts.py 4` | 18,5 s | `sorties/b-couts-n4.txt` | 6, 64, 456, 2 474, 10 624, 24 184, 25 008, 2 720 (coût maximal 7) |
| `explorateur-b/naif.py 4 4` | 23,9 s | `sorties/b-naif-n4.txt` | \|Eⱼ\| = 6, 70, 526, 3 000, 13 624 : concorde avec `couts.py` |
| `explorateur-b/analyse.py` | 8,5 s | `sorties/b-analyse.txt` | aucune ligne d'échec, aucun « False » |
| `explorateur-c/ej4.py` | 5,2 s | `sorties/c-ej4.txt` | [6, 70, 526, 3000, 13624] |
| `explorateur-c/controle.py` | 1,6 s | `sorties/c-controle.txt` | « TOUS LES CONTROLES PASSENT » |

La sortie de `analyse.py` est identique à `explorateur-b/analyse_sortie.txt`, à l'écriture des petits flottants près (contrôle par `diff`).

Ce que contrôlent ces programmes, pour tous les j calculés :
- |Eⱼ| exact : n = 2 : 4, 16 ; n = 3 : 5, 38, 152, 232, 256 ; n = 4 : 6, 70, 526, 3 000, 13 624, 37 808, 62 816, 65 536 ;
- le lemme 1, y compris sur toutes les parties de {0,1}^N pour N ≤ 4 ;
- le lemme 2 : coût mesuré n − 1 ;
- les propositions 3 et 3 bis pour tous les écarts k = 1, …, n ;
- le comptage grossier (lemme 7) et le comptage par m! (lemme 8) ;
- la constante de domination κ de B (κ = 1 600/1 963 à n = 4, j = 6, contre θ = 0) ;
- chez C, l'inclusion Eₛ ⊕ G_t ⊆ Eₛ₊ₜₙ, l'inégalité de Plünnecke avec le K exact et la borne |Eₛ|/|Eₛ₊ₜₙ| ≤ (|Eₛ|/binom(N, ht))^(1/h), pour tous les (s, t, h) admissibles à n = 2, 3 et pour (n = 4, s = 0, t = 1).

Limite : `controle.py` de C compare des rationnels en flottants, avec une tolérance de 10⁻¹². Aux tailles en jeu (N ≤ 16), cela ne change aucune décision. Ce n'est pas pour autant de l'arithmétique exacte.

## Calculé contre démontré

- **Calculé ici, en arithmétique exacte** : toutes les valeurs des §§ 1 à 4. Ce sont des évaluations de bornes démontrées dans le brouillon ; elles ne prouvent rien par elles-mêmes au-delà des longueurs affichées.
- **Calculé par B et C, relancé ici** : les contrôles du § 5 aux longueurs 2, 3, 4. Ils éprouvent les lemmes. Ils ne touchent pas le régime m ≥ d, qui commence à n = 15.
- **Démontré dans le brouillon** : les théorèmes 1, 2, A et B. Pour toute longueur au-delà des tables, seule la démonstration fait foi.
- **Coût** : environ une minute de calcul. Aucun budget de calcul n'a été fixé à l'avance.
