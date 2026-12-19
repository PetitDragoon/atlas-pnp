# CYC-0069 · Deux réseaux à quatre fils et récupération d’Hermite

Les réseaux des formules OUI $(x)\land(\neg y)$ et NON $(x)\land(\neg x)$ ont le même support sur les 48 coefficients transmis par les quatre jets. Leurs quatre contributions d’Hermite sont toutes non nulles. Leurs sommes exactes sont respectivement 1 et 0. Les signes des quatre contributions distinguent cette paire.

## Réseaux et préparation

Chaque formule déclare deux variables. Dans NON, $y$ est absente et le facteur final des variables libres vaut 2. Dans OUI, ce facteur vaut 1. Les deux réseaux directs ont deux clauses et quatre fils après subdivision. Les lignes 0 et 1 portent respectivement la clause positive et la clause négative. Les lignes 2 et 3 aboutissent à une même égalité d’occurrences pour NON, à deux unaires libres pour OUI. Les deux égalités de subdivision, côté colonnes, imposent $X=(i,j,i,j)$. Les deux réseaux tiennent dans un paquet de quatre positions. Des étiquettes identiques aux sommets réalisent ces positions pour l’identité de noyau. L’équilibrage asymptotique et le découpage récursif ne font pas partie de cette expérience.

Les paramètres locaux sont $M=L=4$, $a=2$, $u=1$, $\alpha=8$, $h=q_t=12$ et $P_0=3$. Les quatre centres de multiplicité positive sont $-3,-1,1,3$. Le degré autorisé est 28. Les jets se calculent à $p_t=483$ bits. La petite taille déclenche la somme directe dans l’algorithme du manuscrit.

## Deux évaluations indépendantes

Pour chaque déplacement $d=y-x$, le programme prépare le polynôme de degré sept

$$W_{xy}(T)=\frac{1}{\mathcal C'(0)}\prod_{q\in\{-4,\ldots,3\}\setminus\{d\}}(T-q).$$

Avec $z=WX$, la première méthode construit les coefficients de $F$ sur les rationnels. Elle somme $z_0(1-z_1)$ sur $i,j$ pour OUI, et multiplie cet intégrande par $(1-z_2)(1-z_3)+z_2z_3$ pour NON. Les degrés obtenus sont 14 et 28. La seconde méthode évalue directement le produit scalaire des poids du réseau en parcourant les mots binaires $X,Y$ de longueur quatre. Elle vérifie les tables avant de sommer les facteurs de lignes et recalcule chaque poids au point choisi. Les deux évaluations coïncident sur les 29 entiers de $-4$ à 24, ce qui vérifie l’identité polynomiale sur $\mathbb Q$ par la borne de degré. Cette grille d’essai sur les rationnels sert exclusivement à la comparaison des deux calculs.

Au point réel $T_*=-4-1/(16\cdot8!)=-2580481/645120$, la seconde méthode confirme aussi la première. Tous les poids du paquet sont strictement positifs et la somme des poids de chaque ligne est inférieure à 1. Les fractions exactes dans le fichier de mesures donnent environ $0{,}00008241071525$ pour OUI et $0{,}00008239933975$ pour NON. Ce point extérieur à la grille porte un dénominateur pair. Il sert au contrôle réel du noyau et ne figure pas parmi les évaluations 2-adiques du manuscrit.

## Jets et signes

Les signes ci-dessous portent sur les représentants rationnels exacts. L’ordre des douze caractères suit les puissances $z^0,\ldots,z^{11}$ de $F(t+8z)$. Pour les deux formules, le support calculé sur les rationnels coïncide avec celui des coefficients réduits modulo $2^{483}$.

| $t$ | $F_{\rm OUI}(t)$ | $F_{\rm NON}(t)$ | Signes du jet OUI | Signes du jet NON |
|---:|---:|---:|:---|:---|
| −3 | 0 | 0 | `0+-++-+--+-+` | `0+-+-++-++-+` |
| −1 | 0 | 0 | `0+--++--++--` | `0+--++--++--` |
| 1 | −55/9 | −440/27 | `--++---+++--` | `---++---+++-` |
| 3 | −70 | −70 | `------------` | `------------` |

Les deux supports comprennent 46 des 48 couples $(t,k)$. Seuls $(-3,0)$ et $(-1,0)$ manquent. Les signes des valeurs aux quatre centres coïncident. Les signes de tous les coefficients des jets distinguent les deux réseaux, par exemple en $(-3,4)$.

## Reconstruction

Pour chaque centre, le programme forme $E_t(T)=\prod_{j\ne t}((T-j)/(t-j))^{12}$ sur les trois autres centres. Il divise le jet de $F(t+8z)$ par celui de $E_t(t+8z)$ à l’ordre 11, évalue le quotient tronqué en $-t/8$ et multiplie le résultat par $E_t(0)$. Les contributions rationnelles exactes du tableau sont données par leurs numérateurs pour un dénominateur commun $2^{68}=295147905179352825856$.

| $t$ | Numérateur OUI | Numérateur NON |
|---:|---:|---:|
| −3 | 6253463158520410 | 36867792549014988 |
| −1 | 138191696872357247199 | 13306841398792541943 |
| 1 | 157687539457120667046 | −29160240066861821388 |
| 3 | −737584613283608799 | 15816530875520264457 |
| **Somme** | **295147905179352825856** | **0** |

Les termes de Hermite pour NON comprennent des contributions positives et négatives dont la somme s’annule exactement. Remplacer les quatre contributions par leur support, même joint au support des jets, confond cette paire. Une seconde reconstruction à partir des représentants canoniques des coefficients réduits modulo $2^{483}$ donne respectivement 1 et 0 modulo 8 après addition et réduction. Le calcul vérifie l’étage de récupération. Les signes rationnels des contributions individuelles ne définissent pas un ordre dans l’anneau quotient.

## Reproduction et coût observé

Depuis la racine du projet, la commande suivante recalcule les coefficients, les fractions des jets, les contributions et les vérifications, puis compare les 8 603 octets au résultat déposé.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0069/hermite.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0069/mesures.json
```

Trois exécutions complètes de Python 3.14.8, démarrage compris, ont pris respectivement 0,0907 s, 0,0942 s et 0,0849 s. Cette mesure porte sur deux réseaux, la préparation des noyaux, les comparaisons exactes et la production du JSON. Elle ne mesure aucune accélération du solveur sur la promesse entière. Les polynômes, jets et contributions sont conservés dans [mesures.json](mesures.json). Le calcul utilise uniquement la bibliothèque standard de Python. [Programme de reproduction](hermite.py)
