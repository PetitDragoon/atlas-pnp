# Lot 3 · Impossibilités hors informatique

Conventions : « prépub. » = prépublication OpenAI de septembre ou octobre 2026, lue par un seul lecteur sans audit indépendant. « Lean indexé » = déclaration présente dans l'index, sans compilation vérifiée par la fiche.

### 005 · Catalan irrationnelle
1. G n'est égale à aucune fraction a/b. La prépub. ne donne pas de mesure d'irrationalité.
2. Prépub. ; certificat mod 101 reproduit, estimations non reproduites ; pas de Lean.
3. A15 (avec A1) : un déterminant de moments Δ_N serait rationnel. Les valuations donnent une borne inférieure et les intégrales une borne supérieure ; l'écart vaut 0,000099875.
4. Oui : matrice de côté 48N, certificat de non-nullité.
5. Cycle 22 : aucun appui.
6. F12 : rien ne fournit d'« entier non nul trop petit » lié à un coût. **Faible.**

### 017 · Exposant de π
1. Pour ν>2, aucune p/q avec q≥Q(ν) n'approche π à moins de q^−ν. Le seuil Q(ν) n'est pas calculable.
2. Prépub. ; interpolation non reproduite ; pas de Lean.
3. A15 et A1 : un déterminant d'interpolation non nul est pris entre une borne arithmétique et une borne analytique.
4. Oui : le déterminant.
5. CYC-0005 : aucun appui, car q est compté en valeur et non en bits.
6. F5 : **faible.**

### 090 · Réseau triangulaire
1. Aucune configuration de densité un n'a une énergie inférieure au réseau triangulaire (gaussiennes, Riesz, Coulomb). Aucun empilement de disques ne dépasse π/(2√3).
2. Quatre prépub. ; vérificateurs d'intervalles non rejoués ; pas de Lean.
3. A7 : fonction de Fourier auxiliaire, positive en transformée et nulle sur le dual (type Cohn–Elkies). M4 relève de A7 et A14 : l'écart vaut exactement ½∫|∇(h−H)|².
4. Oui : certificats et potentiel auxiliaire.
5. CYC-0032 : résidu 22/37 sur le témoin U, au prix de l'intersection triple.
6. F4 (sommes de carrés) : il faudrait des fonctions tests de degré borné dont le résidu passe sous 1 sur toute instance insatisfaisable. **Plausible.**

### 155 · Tuile apériodique dans ℤ³
1. Aucun pavage par T n'est invariant par un sous-groupe d'indice fini.
2. Prépub. ; Lean indexé (`OAI.PeriodicTilingThree...`).
3. A18, avec A1 : une période minimale serait divisible par p, puis divisée par p.
4. Oui : la tuile.
5. CYC-0030 : orbites engendrées par les pas.
6. **Faible.**

### 158 · Plan non 5-coloriable
1. Aucun coloriage du plan à cinq couleurs n'évite une paire monochrome à distance un.
2. Prépub. (ZFC) ; Lean indexé (`OAI.EuclideanFiveColor.no_proper_five_coloring`) ; fuseau de Moser recalculé.
3. A16 : fuseau de Moser non 3-coloriable. S'y ajoutent le passage au mesurable par symétries et rigidité spectrale (A8, A14), puis la compacité (A20 ci-dessous).
4. Oui : le fuseau. Le graphe fini non 5-coloriable n'est pas exhibé.
5. CYC-0036 : le gadget projette g∨(x=y).
6. F7 : définition primitive positive classique. **Faible.**

### 179 · Hadamard circulantes
1. Pas de Hadamard circulante d'ordre différent de 1 ou 4, ni de suite de Barker paire de longueur supérieure à 4.
2. Prépub. ; Lean indexé (`OAI.CirculantHadamard.exists_iff_order_one_or_four`) ; le cas impair est antérieur.
3. A8 et A15 : des sommes de caractères comparées par valuations laissent un seul résidu non nul. A2 : congruence modulo 4.
4. Non.
5. CYC-0013 : mot manquant lu dans les marges.
6. F10 : **faible.**

### 266 · Bases non biaisées dans ℂ⁶
1. Pas de quatre bases (N(6)=3, M1) ; M2 exclut sept bases en exact, d'où N(6)≤5.
2. Prépub. M1 dépend d'un calcul machine en binary64 (22 379 régions, dont 163 raffinées). M2 a un certificat rationnel. Pas de Lean.
3. A16 pour M1 (boules et recherche de cliques). A7 pour M2 : une somme de formes positives serait strictement négative.
4. Oui : recouvrement certifié, certificat rationnel.
5. CYC-0040 (témoin commun) ; CYC-0032 (entrée de Gram triple).
6. F4 : **faible** au-delà de 090.

### 370 · Lane–Emden
1. Aucune solution positive quand (n+A)/(p+1)+(n+B)/(q+1)>n−2.
2. Prépub. ; Lean indexé (`OAI.HenonLaneEmden.main_nonexistence`) ; l'existence en dessous du seuil vient d'un théorème antérieur.
3. A14 et invariance d'échelle : l'énergie est bornée uniformément sur la boule, alors que la dilatation la ferait croître.
4. Non ; le seuil est exact.
5. CYC-0048 : W=Σ|p_t−q_t|.
6. F5 : ressemblance verbale. **Faible.**

### 304 · Hilbert–Smith
1. Aucune action fidèle et continue des entiers p-adiques sur une variété de dimension finie.
2. Prépub. ; pas de Lean.
3. A15 et A9 : avec L_d fixé avant k, 4L_d/p^k devrait être entier, ce qu'exclut p^k>4L_d. A8 sert à permuter les parts.
4. Non.
5. CYC-0015 : 164 n'est pas divisible par 16.
6. F4 : l'étape finale est un principe de comptage modulaire. Ce rapprochement n'est pas dit par la fiche. **Faible.**

### 319 · Hahn–Wilson
1. Un spectre X n'appartient pas à la sous-catégorie épaisse engendrée par BP⟨2⟩ : aucune construction finie ne l'atteint.
2. Prépub. ; pas de Lean.
3. A10 : toute tour finie garde des noyaux conjoints en O(N^{1/3}), alors que X conserve cN^β paires avec β>1/3. A18 pour la construction.
4. Oui : X.
5. CYC-0021 : le lemme du coin.
6. F1 : classe fermée par opérations, comme une classe de circuits. Il faudrait une mesure stable par opération et calculable sur des fonctions booléennes. **Plausible.**

### 249 · Eilenberg–Ganea
1. Aucun espace classifiant de dimension 2 pour un groupe de dimension cohomologique 2.
2. Prépub. ; pas de Lean.
3. A14 et A9 : un modèle de dimension 2 imposerait un seuil de rigidité η. Or, pour tout ε, il existe un étiquetage quaternionique plat sur les triangles et non trivial sur une boucle. La cible est non commutative.
4. Oui : le groupe et les étiquetages.
5. CYC-0044 (télescopage XOR) ; CYC-0026.
6. F4 : la cohérence locale n'entraîne pas la cohérence globale ; il faudrait une version finie. **Plausible, priorité basse.**

### 240 · Catégoricité
1. Sous CH, H(K) n'est pas un seuil. Si ZFC est cohérente, l'énoncé au seuil prescrit y est indémontrable. M2 est positif : un seuil uniforme existe.
2. Prépub. ; Lean indexé pour M1 (`OAI.CHObstruction.main`).
3. A17 et A18.
4. Oui : une classe avec deux modèles non isomorphes.
5. CYC-0044 ; CYC-0009 (analogie écartée).
6. **Aucun.**

### 244 · Partition sans choix
1. ZF+PP+choix ordinal ne prouve pas AC (cohérence relative).
2. Prépub. ; pas d'artefact Lean.
3. A17 : forçage, modèle symétrique.
4. Oui : le modèle W.
5. CYC-0035/37 : décompte par première violation.
6. F6 : vocabulaire seulement. **Faible.**

### 157 · Hadwiger
1. M1 et M2 réfutent χ≤h et la borne de Colin de Verdière (graphes avec α≤2). M3 est positif : χ_liste≤C·h.
2. Prépub. ; Lean indexé pour M1 (`OAI.HadwigerCounterexample.not_hadwiger_conjecture`).
3. A18 et A4 (h≤(m+4cm+2)/3). M2 relève de A10 : rang supérieur à ms/2+1 pour toute matrice de signe prescrit. M3 utilise le flot (A7).
4. Oui : les graphes.
5. CYC-0037 (Hall) ; CYC-0016 (coupe).
6. F9 : la borne de M2 ressemble au rang de signe, ce que la fiche ne dit pas. **Plausible.**

### 095 · Cônes d'hyperbolicité
1. M2 : un cône sans représentation directe. M1 : un cône sans aucun relèvement semidéfini fini. M3 est positif : il relève le cône de M2.
2. Prépub. ; Lean indexé pour M2 (`OAI.Paper256.main_result`, revue « unchecked »).
3. M2 relève de A7 : ℓ²≤b force ℓ=0. M1 relève de A13 : une inégalité de trace est violée, et un relèvement ne la corrigerait qu'à l'ordre ε⁸ pour un déplacement en ε¹⁶.
4. Oui : polynômes et test par moments.
5. CYC-0032 : Schur pour un Gram singulier.
6. F4 et F1 : forme qualitative d'une borne de complexité d'extension. Il faut une version qui dépende de la taille. **Plausible.**

### 351 · Ricci
1. M1 : une courbure scalaire bornée n'exclut pas une singularité en grande dimension. M2 : en dimension 4, elle l'exclut.
2. Prépub. ; pas de Lean.
3. A18 pour M1. A14 pour M2 et M3 : inégalité sur les arbres de bulles et sélection de chemin.
4. Oui (M1) : le flot.
5. CYC-0032 : compte triple par signes.
6. **Aucun.**

### 187 · Snaky
1. La fiche ne porte pas sur une absence. Elle établit une stratégie de Maker qui gagne en 21 coups au plus.
2. Prépub. ; certificat reconstruit par la fiche ; Lean partiel pour la table à 35 coups.
3. A16 : certificat fini ; le pivot possède les intersections.
4. Oui : les cartes.
5. CYC-0035.
6. **Faible.**

## (a) Trois ponts prometteurs

1. **090, 095 et 266 vers F4.** Sur les cercles de n lampes, quel degré minimal de produits d'indicatrices faut-il pour que le résidu passe sous 1 sur **toutes** les formules insatisfaisables ? Ce degré croît-il avec n ?
2. **095 M1 vers F4 et F1.** L'écart d'ordre ε¹⁶ contre ε⁸ donne-t-il une borne sur la taille d'un relèvement pour une famille paramétrée de cônes ?
3. **319 vers F1.** La borne O(N^{1/3}) se transmet-elle par somme, cofibre et rétracte avec une perte contrôlée, comme une mesure par porte ?
En réserve : la famille 157 M2 face au rang de signe (F9).

## (b) Techniques absentes

A3, A5, A6, A11, A12 et A19. A4 et A13 n'apparaissent qu'en appui.

## (c) Technique oubliée

**A20 · Compacité.** Une absence sur un objet infini équivaut à une obstruction finie (de Bruijn–Erdős). Prise : la localisation finie. La famille 158 l'emploie. Variante : le changement d'échelle avec borne uniforme (370), dont la prise est un groupe de dilatations.
