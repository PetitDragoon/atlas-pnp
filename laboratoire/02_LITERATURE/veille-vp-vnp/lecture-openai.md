# VP ≠ VNP · Lecture de la preuve d'OpenAI

Source : dépôt openai/math, révision 3344da59, TeX lu, pages du PDF (30 p.). Le README dit que les textes du 24 novembre englobent ces résultats.

## 1. Énoncé exact

- **Modèle** (p. 2) : circuits non uniformes, constantes libres, portes binaires +, −, ×. Le calcul porte sur des polynômes formels. Aucune hypothèse sur les degrés intermédiaires.
- **Témoin** (p. 2) : f_n(Z) = Σ_x c_x Z_{1,x₁}…Z_{n,xₙ}, avec 2n variables et le degré n. c_x compte les chemins acceptants d'une machine universelle. Elle exécute le programme codé dans un préfixe de x, sur l'entrée x, en au plus n^1000 pas. f_n est dans VNP par un tableau de Cook–Levin.
- **Théorème 1.1** (p. 2) : sur tout corps, les circuits de bord pour f_n demandent exp(Ω((log n)^{5/4})) portes. Cela vaut même si l'on n'approche que la composante de degré n. « De bord » désigne les limites coefficient par coefficient (clôture de Zariski).
- **Corollaire 1.2** (p. 2–3) : la même borne vaut en ordre de matrice pour le cycle hamiltonien orienté, et pour le permanent hors caractéristique deux. Elle vaut aussi pour la complexité déterminantale, y compris de bord. En caractéristique zéro, le permanent rembourré sort de l'adhérence d'orbite du déterminant pour m ≤ N ≤ exp(c(log m)^{5/4}).
- **Vérifié par moi** : exp((log n)^{5/4}) = n^{(log n)^{1/4}}. C'est superpolynomial, mais sous-quasi-polynomial. L'article dit viser l'échelle polynomiale (p. 3). La fiche 12 rapporte m^{c(log m)^{1/3}} pour Anthropic.

**Lean** (sans compilation). L'énoncé Comparator `ComparatorChallenges/VPVNP.lean` (lu en entier) dit : IsVP ≠ IsVNP sur tout corps. Il porte sur des circuits **exacts** avec portes +, −, ×. Les familles ont 2n variables, un degré polynomial, et VNP somme un vérificateur VP sur des témoins booléens. `Separation.lean` donne, pour tout C et toute caractéristique, une taille > n^C à partir d'un seuil, et le corollaire 1.2 sous la même forme. Selon la notice 379, la borne en exp((log)^{5/4}) n'est formalisée que pour un autre polynôme, P_n^⋆, en circuits exacts. **Non couvert** : le bord, la borne quantitative pour f_n, l'adhérence d'orbite. Les commentaires Lean citent une « Proposition 9.1 » absente du TeX du 23 : la formalisation suit une autre rédaction.

## 2. Méthode

**Charnière** (§2, p. 4–5). Des tenseurs sont placés dans l'espace euclidien. Un câble de b bits coûte b fois sa longueur. Un « raccourcissement strict » (déf. 2.1) réalise l'égalité sur D diamètres orthogonaux pour moins que la longueur des fils. La preuve distingue deux cas.

1. **Sans raccourcissement** (§2.1, p. 5–6). On prend une fonction de partition g sur un expandeur à d ≍ √(log n) sommets, avec c·log n bits par arête. C'est une projection de f_n. Un petit circuit donne une somme de termes de rang ≤ 2^{O(d)}poly(n+s), un terme par coupure équilibrée, et la coupure varie d'un terme à l'autre. Déplacer un nœud central vers les terminaux économise du fil si ce rang est petit. Contradiction, d'où la borne. *Catalogue* : rang, goulot d'information, invariant, réduction.
   **Vérifié par moi** : la variation de coût −mu√(γd)+Dmu²+hu (p. 6) vient de √(1+x) ≤ 1+x/2. Les terminaux qui franchissent la coupure sont orthogonaux, donc leur somme a une norme ≥ √(γd). Avec u = b/√d, le gain dépasse mb√γ/2 − O(mb²). Et h > m√(γd)/2 donne log s ≳ (log n)^{5/4}.
2. **Théorème d'étirement** (§3, p. 6–7). S'il existe un raccourcissement strict, il faut plus de 2^{n^σ} portes. Une application Y(X) de degré 2n−1 paramètre les circuits de taille M. Le lemme de rejeu (3.2) et le lemme du bord (3.3) donnent e_*Ω = 0, ce qui est absurde. *Catalogue* : diagonalisation, absurde.
3. **Bord** (§4, p. 7–10). On réduit modulo un premier de taille polynomiale (lemme 4.1, bornes de degré de Bézout et de Heintz, Hadamard). Puis une courbe passe par le point limite (prop. 4.2). *Catalogue* : degré ; intégralité et taille.
4. **Résidus** (§5, p. 11–14). La valeur limite devient une valeur propre, (Σ W_μ)Ω = zΩ. Les entrées se calculent par comptage modulo p. L'opérateur de Cartier fait ce passage (lemmes 5.1–5.2). *Catalogue* : simulation (nommée dans la fiche, absente du tableau).
5. **Rejeu** (§6, p. 14–17). Un grand réseau contient R·r processeurs de table c_x. Ils rejouent toute la contraction en substituant partout le circuit supposé. Économie : une requête coûte environ son degré, car on suit un seul arbre d'analyse (p. 4, p. 17). *Catalogue* : diagonalisation, comptage.
6. **Compression itérée** (§7, p. 18–22). Le lemme d'époque 7.1 économise une fraction fixe de fil à chaque époque. *Catalogue* : comptage et compression.
7. **Liens extérieurs** (§8, p. 22–23). Une identité tirée de l'algèbre extérieure gagne 11/12. Elle adapte le « schéma carré » du texte d'Anthropic sur 3-SAT en 2^{o(n)}. *Catalogue* : goulot d'information.
8. **Assemblage** (§9, p. 23–26) : identité de comptage, contradiction.

**Outils.** *Compression* : oui. L'introduction pose la question en ces termes (p. 2), et l'économie de fil comprime les réseaux (étapes 1, 6, 7). Les modules Lean s'appellent `Compression…`. *Diagonalisation* : oui, aux étapes 2, 5 et 8 ; « The point of saving is to diagonalize » (p. 4). *Rang* à l'étape 1, *degré* aux étapes 3 et 5. *Prix spectral* : absent ; le prix est la longueur euclidienne. Le spectre de Strassen n'apparaît que le 24 novembre (M2, intro. l. 111–117). *Géométrie* : euclidienne et algébrique. *Représentations* : non (p. 3) ; seulement des permutations signées (p. 19) et l'algèbre extérieure (p. 23).

[Inférence] La preuve ne dit pas quelle branche est vraie. L'introduction de M2 (l. 111–131) semble fermer la branche « raccourcissement » par le prix euclidien, sans parler de diagonalisation.

## 3. Barrières

- **Relativisation, algébrisation** : l'article n'en dit rien (recherche dans le TeX).
- **Preuves naturelles** : rien d'explicite. Il cite GKSS17 et FSV18, deux travaux sur une barrière naturelle algébrique, puis annonce une approche différente (p. 3).
- **GCT** : la forme orbite est jugée centrale (p. 3). « We give no explicit module of equations or representation-theoretic obstruction » (p. 3). Il rappelle l'échec des obstructions d'occurrence en cas de grand rembourrage.

[Inférence] Raisons possibles : aucune équation explicite, donc pas de propriété constructive et fréquente. La diagonalisation lit les paramètres du circuit, pas seulement ses réponses. La barrière de la fiche 03 repose sur une hypothèse cryptographique booléenne.

## 4. Passage au booléen

L'article : « Nor is this a separation for decision problems in the Boolean model » (p. 3). Il travaille sur des polynômes formels (p. 2). Il ne dit rien d'autre.

[Inférence] La méthode s'arrête à trois endroits :
- **Étape 1** : le rang vient d'un polynôme formel. La fiche 16 montre un système de parités facile de rang exponentiel sur des coupures équilibrées.
- **Étape 5** : l'économie suppose le degré n. Un circuit booléen arithmétisé a un degré exponentiel (x² = x, fiche 12).
- **Conclusion** : la contradiction compte des témoins modulo p, elle ne décide pas un problème de NP.

## 5. Pour le carnet

Les fiches de blocage du 29 novembre sont cinq, et non trois.

- **Borne à toute longueur** : touchée. *Vérifié par moi* dans `FixedProgramDiagonal.contradiction` : un petit circuit supposé à une infinité de longueurs donne l'absurde à l'une d'elles. La borne vaut alors pour tout n ≥ N. Le TeX a la même forme (p. 7). [Inférence] C'est une diagonalisation sans retard, payée par la somme exponentielle de VNP. En contrepartie, l'adversaire est algébrique et la classe compte.
- **Témoin choisi par oracle** : [Inférence] contourné. La contraction compte tous les calculs au lieu d'en choisir un (p. 15–16). L'analogue booléen serait une classe de comptage modulaire.
- **Certificat qui paie les recouvrements** : faible. [Inférence] Les sommes sur profils (p. 5) découpent exactement en paquets disjoints.
- **Indiscernables sans noms** : [Inférence] non. La borne vaut contre des circuits généraux, sans transport depuis les procédés symétriques.
- **Point d'appui du cas nº 16** : aucun lien.
- **Fiches 06, 11, 378** : outils proches des algorithmes de 3-SAT ; renvoi à Williams (p. 4).

**Question principale proposée** [Inférence] : refaire les budgets de §6 à §9 en remplaçant le degré n des arbres d'analyse par D(n). Jusqu'à quel D(n) le rejeu tient-il dans X₀ = r·n^{1−ξ} ? Le calcul est vérifiable et vise l'obstacle « passage au booléen ».
**Question secondaire** : vérifier dans Lean que la contradiction n'emploie aucune autre longueur, et isoler l'hypothèse qui le permet.

## 6. Ce que je n'ai pas lu

| Passage | Niveau |
|---|---|
| Paper.tex, §1 à §3, §2.1 | lu en entier ; étape 1 et exposant recalculés |
| §4 à §9 | lu en entier, preuves non vérifiées |
| Figures TikZ ; bibliographie | non lues ; recherche par mots |
| M2 : introduction | lue ; le reste non lu |
| Notice 379, Comparator, `Separation.lean`, `ClassSeparation.lean` | lus en entier |
| `FixedProgramDiagonal`, `Diagonal`, `FixedCompressedPairDiagonal` | survolés |
| Environ mille autres fichiers Lean | non lus ; rien compilé |

## Requêtes faites au carnet

- `sens "VP VNP permanent déterminant"` : fiches 12, 108, 379 et leurs relations.
- `mots "diagonalisation"` : fiches 02 et 12, « prouver une absence », blocage « borne à toute longueur ».
- `sens "compression borne inférieure circuits arithmétiques"` : fiche 16 (rang des coupures affines), familles 378 et 265.
- `sens "géométrie représentations Mulmuley obstruction"` et `mots "algébrisation"` : fiches 02, 04 et 12, aucune fiche GCT.
- `mots "ETH"` : fiches 11, 08 et 378. `sens "hiérarchie diagonalisation retardée presque partout"` : rien.
