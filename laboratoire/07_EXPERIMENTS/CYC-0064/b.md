# Exploration B · CYC-0064 · 28 novembre 2026

## Objectif

Calculer le nombre exact d’orientations complètes de la famille initiale, en permettant une comparaison masque par masque avec les certificats de raccord. Équipe B, contexte neuf recevant l’énoncé et la carte des obligations.

## Résultats connus

Dans CYC-0056, chaque quadruplet uniforme rejoint P. CYC-0059 impose une hausse de désaccord à au moins 6 et quatre retournements au minimum pour atteindre un quadruplet uniforme depuis le profil étudié. Ces bornes concernent toute la famille.

## Approche

Les quadruplets sont exactement (s,s,t,t) où t = s XOR 0x0401. Parmi les deux positions 0 et 10, s en contient précisément une. Il faut choisir sept autres positions parmi quatorze. On compte donc 2 × 3 432 = 6 864 candidats étiquetés. Dans chaque couche, on tranche le graphe horizontal en quatre lignes de quatre cellules et on calcule un produit de matrices de transfert. Le programme n’utilise aucun catalogue de cycles, aucune partition en composantes et aucun énumérateur horizontal de CYC-0056.

## Dérivation

Soient a et b les masques verticaux incidents sur les A et B d’une couche k et d = −1 aux couches paires, +1 aux impaires. Dans la ligne y, les bits h₀(x), h₁(x), h₂(x) partent respectivement des A vers les B des cellules (x,y), (x+d,y), (x,y+d). Un choix par A doit avoir somme 2−a(x,y). À la ligne 0 de la couche 0, le premier A impose en outre h₀(0)=1. Le vecteur qui sort de cette ligne a pour bit en x la valeur h₂(x). Le vecteur qui entre doit valoir en x

    2 − b(x,y) − h₀(x) − h₁(x−d).

Une valeur hors de {0,1} élimine le choix. Chacun des choix restants ajoute un à la case (entrée,sortie) de la matrice de la ligne. On multiplie ces quatre matrices dans l’ordre y = 0,d,2d,3d modulo 4 et on prend la trace. La fermeture sur la première ligne respecte la périodicité. Toute orientation de couche détermine ses quatre triplets par ligne et ses bits traversant la dernière coupure, donc exactement un terme du comptage, avec ses étiquettes. Réciproquement chaque terme respecte tous les quotas.

Si Hₖ(a,b) désigne cette trace, le nombre étiqueté de la fibre de s est H₀(s,s) H₁(s,t) H₂(t,t) H₃(t,s). Les interfaces prescrites laissent indépendants les choix horizontaux des quatre couches. L’énumération donne les effectifs suivants.

| Condition sur le masque s | Quadruplets réalisables | Orientations |
|---|---:|---:|
| Bit 0 égal à 0 | 3 432 | 935 872 198 154 |
| Bit 0 égal à 1 | 3 432 | 249 708 928 574 |
| Ensemble | 6 864 | 1 185 581 126 728 |

Les quatre facteurs sont strictement positifs sur chacun des 6 864 masques. Leur produit varie de 230 400 (s = 15049) à 1 307 322 720 (s = 3982).

## Hypothèses

Le sens de décalage alterné, la périodicité étiquetée de longueur quatre, la liaison observée en couche 0 et les quatre contraintes verticales au départ interviennent dans le calcul. La convention du bit 1 est A vers B. Les états intermédiaires d’un chemin de raccord restent libres.

## Points de rupture

La somme des poids de classes rattachées doit être comparée à ce dénominateur, avec disjonction des classes initiales. La seule atteignabilité d’un quadruplet de masques ne donne pas de chemin depuis chaque membre de sa fibre. La barrière de CYC-0059 réfute en particulier la stratégie qui chercherait à préserver ou diminuer le désaccord pendant tout le raccord. Le présent certificat de comptage laisse le raccord à prouver.

## Références

[Générateur des liaisons](../../../experiences/reseau_glace.py) · [CYC-0056](../../05_PROOFS/DRAFTS/CYC-0056.md) · [CYC-0059](../../05_PROOFS/DRAFTS/CYC-0059.md) · [Calcul indépendant](b_comptage.py), SHA-256 `34854d51caac5f8190322afe1f34a43d82b85250fc7b97219ea1abf938cbb497`.

## Prochaine expérience

Lancer `python3 -B laboratoire/07_EXPERIMENTS/CYC-0064/b_comptage.py --detail` depuis la racine. La sortie donne s en décimal, les quatre facteurs, puis le produit. Comparer les quatre projections, ou le produit par s, à un calcul par composantes horizontales permet de localiser une éventuelle divergence.

## Confiance argumentée

La bijection ligne par ligne explique le calcul de chaque multiplicité. Trois contrôles sont exécutés avant le tableau. Les masques tous vides et tous pleins redonnent respectivement (278,417,417,417) et (139,417,417,417) en imposant la lecture. La couche 0 incompatible de CYC-0056, avec a=0x3333 et b=0xcccc, redonne zéro. L’arithmétique entière de Python protège les produits et les sommes contre un débordement.
