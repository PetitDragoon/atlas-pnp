# CYC-0085 · Seconde recherche avec les mots de C

Direction, 4 décembre 2026, après ouverture des trois rapports (A, B, C). Le rapport de C ([CYC-0085-C.md](../03_EXPLORATION/CYC-0085-C.md), SHA-256 36fa3cb1…) avance cinq idées. Pour chacune, j'ai cherché dans le carnet par les mots et par le sens, puis rapproché le résultat du dossier du bibliothécaire.

## Requêtes tapées et ce qu'elles ont rendu

| Requête | Rendu |
|---|---|
| `memoire.py mots "type de porte"` | Rien sur le recâblage des types de portes (familles OpenAI hors sujet, fiche des symétries des contraintes). |
| `memoire.py mots "représentations minimales"` | Fiche « orientations 49-50 », familles OpenAI hors sujet. |
| `memoire.py mots "involution translation coefficient"` | Fiches « biais cubique et paires » et « orientations 49-50 ». |
| Sens : « Permuter les types des portes d'un circuit minimal sans changer sa taille déplace-t-il le profil des coefficients ? » | Veille 286, Liu–Pass 2020, fiche pequalnp du 28 novembre, « solde du passage au rayon prescrit », « orientations 49-50 », fiches 54 et 50. Aucune ne traite d'une permutation des types de portes. |
| Sens : « Le nombre de circuits minimaux d'une fonction est-il concentré, et biaise-t-il la loi uniforme sur les fonctions distinctes ? » | Hirahara 2018, fiche 54, Liu–Pass 2020, fiche 52, « masse relative et somme signée », veille 186. Rien sur la concentration des représentations minimales. |
| Sens : « Les symétries de la boule de circuits suffisent-elles à rendre uniforme la loi d'un profil de coefficients ? » | Fiches 54, 52, 48 (rangs 1 à 3), « biais cubique et paires ». |

## Idée par idée

1. **Vue locale par translation des entrées** (propositions 1 et 2 de C). Déjà dans le carnet : fiche 54 (CYC-0017, « pour m ≥ 1, translater les entrées conserve la boule »), et le biais 1 − 2μ/(n−2) de CYC-0022. Le bibliothécaire la cite aussi (§ 2).
2. **Identités de Fourier par complémentation d'une entrée** (proposition 3, corollaire (a) : u_{ij} équitable sachant t_{ijk} = 1). Déjà dans le carnet : fiche 48 (« complémenter x₂ permute les fonctions de la boule… envoie le profil z sur z ⊕ y »). C les étend à tous les caractères et vérifie 256 caractères à n = 4 : c'est un contrôle plus complet, pas une idée nouvelle.
3. **Impossibilité par les seules symétries** (proposition 7 : une orbite du groupe hyperoctaédral × ℤ/2 est à distance ≥ 1 − 2^(n+1)·n!·2^(−(p+t)) de l'uniforme). Esquissée sans preuve par le bibliothécaire (§ 6, ligne O'Donnell 2014, « les orbites sont trop petites pour moyenner »). C en donne l'énoncé exact et la preuve.
4. **Écart du modèle des circuits tirés au hasard** (proposition 6 : la porte de sortie est constante avec probabilité 1/8). Trouvée indépendamment par B le même jour.
5. **Recâblage par permutation des huit types « ET »** d'une porte, à multiplicités contrôlées (hypothèse H_rep). **Non retrouvée** : ni le carnet ni le dossier du bibliothécaire ne traitent d'une opération sur les types de portes qui conserve la taille. Le bibliothécaire nomme le même manque sous un autre nom (« bijection de Eₘ à coût conservé qui brasse le profil », « contrôle de la multiplicité des descriptions »), sans proposer d'opération.

Verdict — non retrouvée après la seconde recherche

Le verdict porte sur l'idée 5, le recâblage par types de portes. Les idées 1 et 2 sont déjà dans le carnet ; les idées 3 et 4 ont été retrouvées par la bibliographie et par B.

Test — Le recâblage de la seule porte de sortie donne, sous H_rep, deux bits uniformes de mélange (C, ingrédient manquant). L'idée vaut quelque chose si l'on peut, à n = 4 et n = 5, mesurer exactement la dispersion du nombre r(F) de circuits minimaux sous ν, et montrer que la permutation des types d'une porte interne déplace le profil de sortie d'une quantité non nulle sur une part fixe de Eⱼ. Si r(F) varie de plusieurs ordres de grandeur entre fonctions de même coût, H_rep tombe et l'idée ne porte pas.
