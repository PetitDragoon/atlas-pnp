# Réponse du rédacteur aux trois objections de CYC-0022

## 1. Provenance et disjonction des paires

À 52 entrées, écrivons \(z=(x_3,\ldots,x_{52})\). Choisissons un couplage parfait \(D\) de ces 50 indices, un mot \(w\) de 50 bits, deux bits \(a,\delta\) et une fonction de fond \(g(x_2,z)\) de taille au plus 52. Posons
\[
 q_D(z)=\bigoplus_{\{i,j\}\in D}z_i z_j,\qquad
 h=q_D(z)\oplus w\cdot z\oplus\delta,\qquad
 F=g(x_2,z)\oplus x_1(a\oplus x_2 h).
\]
Pour chaque paire \(\{i,j\}\), le produit \((z_i\oplus w_j)(z_j\oplus w_i)\) tient dans une porte. La somme des 25 produits contient les termes linéaires demandés. On ajuste son terme constant dans la dernière table. Les 25 produits et 24 XOR donnent \(s(h)\le49\), puis trois portes suffisent pour incorporer \(x_2,x_1\) et le fond. Chaque \(F\) coûte donc au plus \(49+3+52=104\) portes.

À \(a,\delta,D,g\) et \(w_2,\ldots,w_{50}\) fixés, remplacer \(w_1\) par \(w_1\oplus1\) ajoute \(x_1x_2z_1=x_1x_2x_3\) à \(F\). Les deux extrémités ont ainsi des bits opposés et respectent le même budget. La restriction \(x_1=0\) restitue \(g\). La différence selon \(x_1\), évaluée aux deux valeurs de \(x_2\), restitue \(a\) et \(h\). Dans \(h\), les termes quadratiques identifient \(D\), les termes linéaires donnent \(w\) et la constante donne \(\delta\). Chaque paire a un seul membre avec \(w_1=0\), qui restitue donc son index unique.

Il y a \(49!!\) couplages. Pour les fonds sur 51 variables, les choix d'au plus 26 monômes quadratiques parmi 1 275, d'un terme linéaire facultatif parmi 52 choix et d'une constante parmi deux donnent des polynômes distincts. Pour \(j\ge1\) produits, il faut \(j\) portes pour les produits, \(j-1\) XOR pour leur somme et au plus un XOR pour le terme linéaire. La constante s'absorbe dans la table finale. Pour \(j=0\), une porte suffit. Tous ces fonds ont taille au plus 52. Ainsi le nombre de paires disjointes est au moins
\[
 P_* = 2^{49}\cdot4\cdot49!!\cdot104\sum_{j=0}^{26}\binom{1275}{j}.
\]
La construction et son injectivité figurent dans la démonstration CYC-0017, lignes 37 à 49. Son audit contrôle le nombre de fonds et le coût. La sortie d'ouverture de CYC-0022 donne l'entier \(P_*\) à la ligne portant \(n=52\). Pièces depuis la racine du projet :

- [Construction des couplages](../../05_PROOFS/DRAFTS/CYC-0017.md)
- [Audit de la construction et des fonds](../../08_DECISIONS/SESSION_REPORTS/CYC-0017-audit.md)
- [Sortie du contrôle d’ouverture](../../07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt)

À quatre entrées et quatre portes, 5 264 est le **maximum certifié** pour les 64 masques à deux portes dont la table a un poids impair. Le fichier de certificats donne dans chaque classe les arêtes du couplage et une couverture de même cardinal. Toute arête d'un couplage requiert un sommet distinct de la couverture. Leur égalité certifie l'optimalité. On obtient au total 5 264 paires, laissant \(13\,624-2\cdot5\,264=3\,096\) membres seuls. Le masque monôme pris isolément donne 3 022 paires. [Certificats par classe](../../07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json) · [Vérification des couplages et couvertures](../../07_EXPERIMENTS/couplage_masques_cubiques.py)

## 2. Biais total à 52 et contribution des petites tailles

Notons \(L=2P_*\), \(U_s^{\rm brut}=(52+s+2)[16(52+s+2)^2]^s\), \(D_s=A_0(s)-A_1(s)\) et \(B_s=D_s/V_s\). La formule de couverture est
\[
 |B_{104}|\le 1-\frac{L}{V_{104}}
             \le 1-\frac{L}{U_{104}^{\rm brut}}
             <1-2^{-1600}.
\]
En effet, les paires ci-dessus contribuent zéro au signé, \(L>2^{343}\) et \(U_{104}^{\rm brut}=158(16\cdot158^2)^{104}<2^{1943}\). Pour la contribution des seules tailles jusqu'à 12, \(U_{12}^{\rm brut}=66(16\cdot66^2)^{12}<2^{200}\), d'où \(|D_{12}|/V_{104}\le V_{12}/V_{104}<2^{-143}\).

L'expérience a comparé les entiers directement. Avec les mêmes descriptions brutes, elle obtient \(V_{12}/V_{104}<2^{-144}\) et \(|B_{104}|<1-2^{-1599}\). Son codage normalisé resserre ces deux bornes à \(2^{-180}\) et \(1-2^{-1179}\) respectivement. À 80 entrées, il donne \(V_{25}/V_{13026}<2^{-7825}\). Les bornes sur les petites tailles ne contrôlent pas le signe du complément. À 52, la borne sur le biais total reste supérieure à \(1/20\). [Sortie du contrôle des volumes](../../07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt) · [Calcul entier et normalisation](../../07_EXPERIMENTS/volumes_biais_cubique.py)

## 3. La réciproque pour la collision et le cas à un bit

Pour la loi uniforme sur \(H=Q\cup(e_3+Q)\) **sur les \(n\) entrées**, les deux moitiés équiprobables ont respectivement \(Y=0^k\) et \(Y=1^k\). Ainsi \(B=0\), tandis que deux tirages indépendants ont le même mot avec probabilité \(1/2\). Donc \(X=2^{k-1}-1\), qui dépasse \(1/16\) pour tout \(k\ge2\). En donnant aux moitiés les masses \((1+B)/2\) et \((1-B)/2\), on obtient de même \(X=2^{k-1}(1+B^2)-1\). À \(n=6\), par exemple, \(k=2\) et \(X=1\) sous l'uniforme sur \(H\). Cette loi vérifie le critère marginal. C'est un témoin de l'information jointe manquante, avec inclusion de \(H\) garantie dès \(m\ge2\binom n2+6n+2\). Ce seuil pour \(H\) sur 52 variables dépasse 104.

L'expérience à \((52,104)\) utilise sept variables actives. Dans la réunion restreinte sur ces sept variables, il y a \(2^{22}\) classes de 128 membres par signe, avec annulation entre classes. En ajoutant le monôme aux 128 membres d'une classe, son coût total reste au plus \(86+3=89\), et les 256 octets sont présents dans la boule. Chacune de ces signatures est donc équilibrée dans la boule entière. À \((80,13026)\), le même raisonnement s'applique avec les 80 variables actives et le budget \(6802+3=6805\). Le signé des autres signatures demeure inconnu. [Effectifs et budgets des classes](../../07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt)

Lorsque \(k=1\), soit \(n=4,5\), toute loi sur un bit vérifie au contraire \(X=2[p^2+(1-p)^2]-1=(1-2p)^2=B^2\). À ces longueurs, le test \(|B|\le1/4\) équivaut au certificat \(X\le1/16\). Pour la boule entière et tout \(k\), l'implication ponctuelle générale \(X\le1/16\Rightarrow |B|\le 1/(4\sqrt{k})\) demeure celle de CYC-0017. Une violation stricte à toutes les longueurs recevables assez grandes d'un même couple exclurait C-169 avec ses quantificateurs. Les bornes établies laissent ouverts C-208, la variation totale et la prémisse de magnification.
