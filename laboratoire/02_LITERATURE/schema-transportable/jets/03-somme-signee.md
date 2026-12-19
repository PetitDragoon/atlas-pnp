# Schéma transportable · La somme signée sans annulation

Relevé — 2026-12-02 · Bibliothécaire. Document de travail, non indexé.
Blocage étudié — `fiches/2026-11-28-blocage-somme-signee-sans-annulation.md` (C-238, passage adjacent M → M+1).
Schéma appliqué — `fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md`.

## Questions et réponses

**Existe-t-il un cadre où l’on prouve qu’un coefficient cubique fixé est presque sans biais pour des fonctions tirées parmi des petits circuits ?** Oui, si l’on tire un *circuit* au hasard, porte par porte : les circuits réversibles aléatoires sont presque indépendants 8 à 8, et le coefficient se lit sur 8 valeurs. Le carnet, lui, tire une *fonction distincte* de taille minimale exacte. C’est là que la preuve casse.

**Le mécanisme de la preuve de Riemann, un signe et un Parseval itéré, parle-t-il à ce blocage ?** En partie. Son analogue en complexité est l’astuce de mise au carré (Babai–Nisan–Szegedy, normes de Gowers, lemme XOR de Viola–Wigderson). Elle demande que le biais se multiplie quand on combine des morceaux indépendants. Il faudrait que la taille de circuit s’additionne sur des sommes directes, ce qu’on ne sait pas montrer pour les fonctions typiques de la boule.

**Que proposer à un cycle ?** D’abord mesurer, aux petites tailles déjà énumérées, l’écart entre la mesure des circuits et celle des fonctions distinctes. Ensuite, mesurer la part de la couche haute qui se décompose en somme directe.

## Le blocage, reformulé

Soit t(F) le coefficient de x₁x₂x₃, c’est-à-dire la parité de F sur le petit cube {0,1}³ × {0}. Il se lit sur 8 valeurs de la table. L’opération T ajoute x₁x₂x₃ et renverse le signe. Dans la boule, les paires (F, TF) internes s’annulent. Le solde ne vient que des fonctions dont le partenaire sort de la boule. `[Inférence]` T coûte au plus trois portes (deux ET, un XOR) : le solde vit donc sur les trois couches du haut. Or ces couches portent au moins 1 − M^(−1/96) de la boule (fiche « masse relative et somme signée » [lu]).

Le carnet a aussi la forme D_M/V_M = 1 − 2μ/(n−2), où μ est l’influence totale moyenne de la dérivée triple g_F (même fiche [lu]). `[Inférence]` Le seuil 1/(4√k) demande donc μ = (n−2)/2 à O(√n) près : l’influence d’une fonction au hasard, avec une erreur en racine carrée. C’est une annulation « en racine carrée », comme dans le schéma de Riemann.

`[Inférence]` Autre lecture : D_M est, à un facteur près, le coefficient de Fourier de l’indicatrice de la boule (une instance de MCSP), vue comme fonction des N = 2ⁿ bits de la table, au caractère de poids 8 porté par ce cube.

## A · Routes abandonnées

1. **Appariement par involution ou translation** (carnet). Les translations des entrées hors pivots, la famille Q ∪ (e₃ + Q) et la famille 248 (annulation de type Følner) annulent exactement certaines orbites (fiche « orientations 49–50 », famille 248 [lu]). Les neuf familles connues ont une masse relative O(1/n²) (C-238 [lu]). `[Inférence]` Le défaut est structurel : la borne de Følner |C| ≤ |A Δ TA| est inutile quand le bord porte presque toute la masse. *Tentative arrêtée* ; la concentration au bord, elle, est démontrée.
2. **Réarrangement et discrépance** (famille 097 [lu]). Ces théorèmes choisissent les signes ou l’ordre. Ici les signes sont imposés. *Voie fermée* : l’outil ne s’applique pas. Ce n’est pas une impossibilité du résultat.
3. **Capacités, valeurs absolues, second moment** (CYC-0050, CYC-0052, CYC-0055 [lu]). L’intervalle [−0,824 ; 0,9999] reste à plus de 260 fois le seuil. Le second moment reste indécidé à 49. *Tentative arrêtée.*
4. **Mise au carré et normes de Gowers** (littérature). Corrélation des polynômes de degré d sur GF(2) avec Mod_m : au plus exp(−n/4^d) (Viola–Wigderson, ToC 2008 [résumé seulement]). Chaque mise au carré coûte un facteur 4. Le degré log n reste une question ouverte, listée par les auteurs (diapositives CCC 2007 [résumé seulement]). *Tentative arrêtée*, pas une impossibilité démontrée.
5. **Ce que disent les petits budgets** (contre-témoin, pas une route). Le contrôle exhaustif à n = M = 4 donne un solde de 1 312/13 624, non annulé (CYC-0027, CYC-0039 [lu]). Pour m = o(n), Pr[J = 0] → 1 (fiche 54 [lu]). En AC⁰, l’influence totale est polylogarithmique (Boppana 1997 [de mémoire]). `[Inférence]` Avec la formule ci-dessus, le biais y reste proche de 1. Les cadres restreints classiques *démontrent l’absence* d’annulation.

## B · Cas modèles déjà résolus

- **B1 · Toutes les fonctions.** Au rayon de Lupanov, (1+ε)2ⁿ/n, la boule contient toutes les fonctions et le biais est nul [de mémoire]. Hors calendrier (β ≤ 1/4).
- **B2 · Classes fermées par T.** Polynômes de degré ≥ 3 sur GF(2), familles du carnet (Q ∪ (e₃+Q), orbites où g_F est équilibrée, coefficient x₁x₂x₃xⱼ non nul) : annulation exacte (fiches « masse relative », « orientations » [lu]).
- **B3 · Circuits réversibles aléatoires.** Un trou spectral η pour une porte aléatoire donne une indépendance k à k à ε près avec O(1/η)(nk + log 1/ε) portes. Gowers (1996) avait un trou 1/poly(n,k) ; Gay, He, Kocurek et O’Donnell (arXiv 2502.07159, 2025) traitent des portes de 3 bits voisines [résumé seulement]. Le texte de He et O’Donnell (arXiv 2404.14648) a été retiré en v4 pour sa partie cryptographique [résumé seulement]. `[Inférence]` Pour k = 8, toute statistique lue sur 8 points, donc t, a un biais au plus ε + O(64/2ⁿ).
- **B4 · Formules aléatoires.** Savický (1987) : la fonction calculée par un processus de croissance tend vers la loi uniforme sur toutes les fonctions [résumé seulement]. Lefmann et Savický : log P(f) est lié à la taille de formule minimale de f [résumé seulement].
- **B5 · Polynômes de degré borné contre Mod_m.** Annulation par mise au carré itérée (voir A4) [résumé seulement].

## C · Preuve transportable et point de rupture

**B2, l’involution.** Le seul ingrédient est la fermeture de la classe par T. Dans le cas général, T envoie E_M dans E_(M+3). *Rupture* : la fuite au bord, qui porte toute la masse (A1).

**B3, le trou spectral.** C’est le meilleur cas modèle. Ses trois ingrédients :
(i) la loi est un produit de portes indépendantes, donc une chaîne de Markov ;
(ii) cette chaîne a un trou spectral sur les k-uplets d’entrées ;
(iii) l’indépendance 8 à 8 contrôle tout test lu sur 8 points.
`[Inférence]` (iii) se transporte tel quel : t est exactement un tel test. (ii) a un analogue plausible, une dynamique qui change une porte d’un circuit de taille M. (i) casse. Le carnet pèse chaque *fonction distincte* une fois, et la conditionne à une taille *minimale exacte*. La mesure des circuits pèse F par son nombre de circuits. Passer de l’une à l’autre demande de diviser par le nombre de circuits minimaux de F, et de tester la minimalité, une condition globale de type MCSP.

**Point de blocage nommé :** la repondération des circuits en fonctions distinctes de taille minimale exacte. Les résultats de Lefmann–Savický sur log P(f) sont l’outil le plus proche pour mesurer cette repondération (B4), mais ils portent sur des formules ET/OU, pas sur des DAG à partage.

**B5 et le mécanisme de Riemann.** La preuve « par le seul signe » écrit qN = Mᵏ + R et applique Parseval k fois (fiche Riemann [lu]). `[Inférence]` Voici les analogues :
- *Signe.* Moyennée sur toutes les directions, la quantité E_z ∏_a (−1)^F(a,z) devient la norme U³ de Gowers, qui est positive. Avec des directions de coordonnées fixées, il n’y a aucune positivité. La norme de boîte sur {0,1}³ vaut (56 + 8∏)/64, ce qui ne dit rien.
- *Un seul Parseval.* Par symétrie, tous les caractères de l’orbite (triples × translations, environ C(n,3)·2^(n−3)) ont le même coefficient. Parseval donne alors (D/V)² ≤ 2^N / (V · |orbite|). Comme V ≪ 2^N, cette borne vaut plus de 1.
- *Itérer.* Il faudrait un produit tensoriel : le biais de F(x) ⊕ G(y) sur variables disjointes est le produit des biais. C’est le principe du lemme XOR de Viola–Wigderson. Pour l’appliquer à la boule, il faudrait (a) que s(F ⊕ G) = s(F) + s(G) + 1 sur variables disjointes, la question de la somme directe, ouverte pour les circuits généraux [de mémoire], et (b) qu’une part non négligeable de la couche haute se décompose ainsi.
- *Chaîne de relèvements.* Le relèvement exact du carnet, F = f ⊕ q_π avec s(F) = s(f) + h (fiche « orientations » [lu]), *transporte* le solde (2 896 contre 1 584) sans le diviser : « multiplicité un ». Riemann demande un gain à chaque pas.

*Rupture du mécanisme de Riemann* : l’additivité de la taille sous somme directe, et la décomposabilité des fonctions typiques.

## D · Propositions

L’ordre suit la disponibilité des outils : les énumérateurs du carnet et des théorèmes publiés d’abord, un outil à identifier en dernier.

**D1 · Mesure des circuits contre mesure des fonctions.**
- Transformation : de complexité et algorithmes (boule de fonctions distinctes) vers probabilités (chaîne de Markov sur les circuits, trou spectral).
- Familles : probabilités, spectral.
- Question : aux tailles énumérées (n = M = 4 et 5), le biais de t sous la mesure des circuits pondérés par multiplicité est-il plus petit que sous la mesure des fonctions ? Le rapport des deux mesures se borne-t-il par le nombre de circuits minimaux, à la manière de Lefmann–Savický ?
- Barrières (sources consultées : Gowers 1996, Gay–He–Kocurek–O’Donnell, Savický) : relativisation `non analysé`, preuves naturelles `non analysé`, algébrisation `non analysé`.

**D2 · Somme directe et produit des biais.**
- Transformation : de complexité et algorithmes vers analyse (Fourier sur le cube des tables de vérité).
- Outil : lemme XOR par normes, Viola–Wigderson.
- Familles : transformation, spectral.
- Question : quelle fraction des couches M et M+1 s’écrit F = A(pivots, Y) ⊕ B(Z), avec Y et Z disjoints et une taille additive certifiée ? Sur cette part, le biais est-il le produit des biais des morceaux ?
- Barrières (source : Viola–Wigderson, résumé) : les trois `non analysé`.

**D3 · Théorème inverse à directions de coordonnées.**
- Transformation : de combinatoire et graphes vers algèbre (polynômes sur GF(2), normes de Gowers).
- Outil : théorème inverse de la norme U³ sur GF(2)ⁿ (Samorodnitsky 2007 [de mémoire]).
- Familles : algébrisation, transformation.
- Question : une moyenne de dérivées triples prise sur les seules directions de coordonnées contrôle-t-elle une norme qui admet un théorème inverse ? Le carnet sait déjà qu’une distance ≤ 1/16 à une quadratique force le signe (CYC-0055 [lu]). Un tel théorème transformerait ce fait local en contrôle global. L’existence de cette norme est à vérifier ; c’est la proposition la plus coûteuse.
- Barrières : les trois `non analysé` (aucune source consultée).

Dans tous les cas, le plafond de la chaîne Gap-MCSP reste en place (fiche « plafond » [lu]).

## Ce que le carnet savait déjà

- `memoire.py mots "somme signée annulation"` : blocage, famille 248 (Følner), plafond, « masse et compensation », Riemann. Lus.
- `memoire.py mots "Gowers dérivée biais"` : aucune fiche avec les trois mots ; proches : famille 023 (Gauss cubiques, sans appui), fiches 54 et « masse relative ». Lues.
- `memoire.py sens "…somme de termes de signes imposés presque nulle…"` : le blocage seul et ses quatre relations (masse relative, orientations, plafond, 097). Lues.
- `mots_sens.py` sur le coefficient cubique des petits circuits : cap set, fiche 03, MA_EXP, famille 159, dépôt Breuker, sans rapport direct. Sur Fourier et pseudo-aléa : famille 192 (lue), sans appui.
- `grep` : rien sur Savický, Boppana, circuits réversibles aléatoires ; Gowers seulement comme éditeur. La carte des barrières n’a pas d’entrée sur ces outils.
- Lus aussi : CYC-0050 et sa réponse, débuts de CYC-0052 et CYC-0055, C-208, C-237, C-238.
- Bilan : le carnet connaissait les appariements, le verdict 097, l’intervalle à 49 et le relèvement exact ; il ignorait B3, B4 et la mise au carré.

## Sources

Gay, He, Kocurek, O’Donnell, arXiv 2502.07159 ; He, O’Donnell, arXiv 2404.14648 ; Viola, Wigderson, Theory of Computing 4 (2008) ; Savický 1987 ; Lefmann, Savický ; Brodsky, Pippenger, arXiv cs/0302028 : `[résumé seulement]`. Lupanov, Boppana 1997, Samorodnitsky 2007, somme directe : `[de mémoire]`.
