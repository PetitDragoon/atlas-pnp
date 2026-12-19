---
aliases:
  - "Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ?"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md"
---

# Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ?

Statut — Cadrage interne du 15 décembre 2026. Arguments proposés et contrôles finis par un seul intervenant. À contredire et à vérifier pour l’antériorité. Aucun cycle ouvert et aucun niveau de validation attribué.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, valeurs absolues, désaccords, copies, lecture interne, parité, syndrome, sous-espace, invariance, fonction séparatrice, témoin commun, Tseitin, couverture affine, forme normale algébrique, profondeur multiplicative, certificat de Nullstellensatz booléen  
Concepts — borne, transfert, verification, decision  
Format — 2026-12-15, Codex

## Questions et réponses

**Savoir où des copies diffèrent suffit-il à prouver qu'elles ne peuvent pas satisfaire toutes les règles ?** Oui, en vérifiant que tous les écarts sont nuls. Mais exprimer cette séparation par un polynôme peut exiger un degré proportionnel à la taille du réseau. Voir les valeurs elles-mêmes permet ici de descendre au degré trois.

**Que change le fait de choisir la question après avoir vu les désaccords ?** Sur un graphe simple connexe à trois arêtes par sommet, avec charge totale impaire, une seule parité choisie après les écarts donne un degré minimal proposé de six. Si les parités sont choisies d’avance, le meilleur degré est de l’ordre du nombre de sommets divisé par un plus le nombre de parités conservées, avec un plancher à trois.

**Une preuve de faible degré donne-t-elle un algorithme rapide pour toutes les formules ?** La famille étudiée se décide déjà par addition des contraintes. Le résultat proposé compare deux représentations d’un certificat sur cette famille. Trouver un certificat pour une formule quelconque reste une autre question.

## En mots simples

Un bureau vérifie que chaque copie d’un même renseignement donne la même valeur. Un autre vérifie chaque règle avec sa propre copie, sans regarder les autres. Une solution doit passer les deux bureaux. Sur une entrée impossible, on cherche une même fonction qui réponde 1 à tout ce que le premier accepte et 0 à tout ce que le second accepte.

On mesure le degré nécessaire si cette fonction a accès à tous les désaccords, mais seulement à quelques informations sur les valeurs. Elle reçoit déjà bien plus que le simple verdict de la formule. Ce changement de modèle doit être explicite.

- **Familles** — transformation, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — algèbre

## Ce que le carnet savait déjà

Recherche par les mots « témoin masque » et « hachage linéaire ». La [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|fiche du masque]] délimite les évaluations idempotentes. La [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|fiche d’erreur optimale]] traite les requêtes. Le hachage renvoie notamment à la veille CIKP. Par le sens, parmi dix réponses par question, le 15 décembre :

- « Comment détecter un témoin commun en lisant l'intérieur de deux circuits dont les évaluations cachent les solutions ? » a donné « Contrôler un témoin ou une preuve » et « Un fil du compteur sert au décor ».
- « Peut-on comprimer les désaccords entre copies d'une même variable par des contraintes de parité sans réintroduire de faux témoin ? » a rendu les fiches 39 et 41 sur les parités masquées et la substitution des copies.
- « Quelle structure des solutions permet de certifier qu'aucune affectation ne respecte simultanément toutes les contraintes ? » a ramené le blocage sur les recouvrements et le degré du certificat sur le cercle.

La [[2 - Constatations du laboratoire/2026-12-15-veille-opengoat-lectures-partielles-et-colorations|veille sur les lectures partielles]] distingue un défaut fixé d’avance d’une famille entière de défauts. Le [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|cycle 91]] emploie la parité en caractéristique **impaire**. Ici le corps est de caractéristique deux et chaque occurrence a son propre bit. Aucune conclusion sur le sens manquant de la réduction du 91.

## Le problème transformé

Pour une formule en forme normale conjonctive, attribuer un bit brut à chaque occurrence d’une variable, avant négation éventuelle. Il y a $r$ occurrences. L’application $p$ répète une affectation des variables actives sur toutes ses occurrences. Dans $\mathbb F_2^r$, poser

- $P=\mathrm{im}\,p$, l’espace linéaire des copies cohérentes,
- $Q$, l’ensemble des mots qui satisfont chaque clause avec ses propres bits.

La formule est satisfaisable exactement quand $P\cap Q\ne\varnothing$. Dans le cas contraire, un séparateur $h$ vaut 1 sur $P$ et 0 sur $Q$. Ses valeurs ailleurs sont libres. Son degré est celui de son unique polynôme multilinéaire sur le cube binaire.

Pour $t$ informations conservées, on choisit une application linéaire $L$ de rang au plus $t$ sur les variables d’origine. On exige, pour **tout** mot $w$ et **tout** $x\in\ker L$,

$$h(w+p(x))=h(w).$$

C’est exactement ce que permet la connaissance des écarts entre copies et de $L$ évaluée sur un représentant par variable. Deux mots donnant ces mêmes données diffèrent de $p(x)$ pour un tel $x$. Tout traitement ultérieur est permis. On minimise le degré sur les choix de $L$ et de $h$. On ne facture pas les écarts dans $t$. Il s’agit d’un degré global, pas du nombre de bits lus ni du temps de décision.

## Proposition à contrôler

Soit $G$ un graphe simple connexe à $N$ sommets, tous de degré trois. Un bit par arête et des charges $b_i$ aux sommets, de somme impaire. À chaque sommet, le XOR des trois arêtes incidentes doit valoir $b_i$. Encoder **séparément** les quatre triplets interdits, par une clause de trois littéraux chacun. On obtient $4N$ clauses et $12N$ occurrences. L’addition modulo deux des équations donne la contradiction.

Pour un arbre couvrant, soit $a$ le nombre de sommets incidents à une arête hors arbre. Pour $0\le t\le 3N/2$, soit $D(t)$ le degré minimal ci-dessus et $g=\min(N,t+1)$. Le cadrage propose

$$\max(3,\lceil a/(t+1)\rceil)\ \le D(t)\le 1+12\lceil N/g\rceil,\qquad a\ge N/2+1.$$

Donc $D(t)=\Theta(1+N/(t+1))$ uniformément. De plus $D(t)=3$ **si et seulement si** $t=3N/2$. L’échelle asymptotique et ce dernier seuil exact sont deux assertions différentes.

### Minorant par relâchements indépendants

Fixer les arêtes hors arbre à zéro. Pour chacun des $a$ sommets retenus $i$, il existe une affectation $x_i$ qui respecte toutes les charges sauf celle de $i$. En inversant la charge de $i$, le total est pair. Résoudre depuis les feuilles de l’arbre, la dernière équation est alors automatique. L’arbre utilise $2N-2$ incidences dont au moins une à chaque sommet. Les sommets écartés en utilisent trois chacun. Il y en a au plus $(N-2)/2$.

Au sommet $i$, choisir une arête hors arbre. Dans chacune des deux clauses interdisant un triplet où elle vaut zéro, retourner **uniquement sa copie dans cette clause**. Noter $z_i$ cette paire de retournements. Tout triplet ayant cette arête à zéro passe désormais les quatre clauses locales. Les deux anciennes interdictions à zéro ont été déplacées vers des triplets à un. Les autres interdisaient déjà un triplet à un. Les supports des $z_i$ sont disjoints, même si deux sommets ont choisi la même arête.

Pour un $L$ arbitraire, former les colonnes $(1,Lx_i)$. Prendre une base parmi les colonnes, l’enlever, puis refaire une base sur le reste, jusqu’à épuisement. Cela donne $q\ge\lceil a/(t+1)\rceil$ bases. Une colonne de la dernière appartient à l’espace engendré par **chacune** des précédentes. Ses décompositions donnent des ensembles disjoints $B_1,\ldots,B_q$, tous de cardinal impair à cause de la première coordonnée.

Poser $u_j=\bigoplus_{i\in B_j}x_i$ et $Z_j=\bigoplus_{i\in B_j}z_i$. Tous les $Lu_j$ sont égaux. Les défauts de $u_j$ sont exactement les sommets de $B_j$, car le nombre de termes est impair. Pour toute partie non vide $J$, choisir $j\in J$. Le mot $p(u_j)+\sum_{\ell\in J}Z_\ell$ appartient à $Q$. Les défauts sont levés et les autres relâchements ne créent aucun défaut puisque les arêtes hors arbre valent zéro.

L’invariance autorise maintenant à remplacer **dans l’évaluation de $h$** tout $u_j$ par $u_1$. La restriction

$$h\left(p(u_1)+\sum_{j=1}^q s_j Z_j\right)=\prod_{j=1}^q(1+s_j)$$

vaut donc 1 uniquement à l’origine. Elle a degré $q$ et une substitution affine ne peut augmenter le degré. Le point délicat est l’ordre des quantificateurs. Le témoin cohérent peut dépendre de $J$, mais la restriction finale utilise un unique point de départ.

### Majorant par regroupement

Répartir les sommets en $g$ groupes équilibrés non vides, sans hypothèse de connexité des groupes. Garder la parité des arêtes sortantes de chaque groupe. Leur somme est nulle, donc $g-1$ bits suffisent.

Pour chaque groupe, multiplier l’indicatrice de cohérence des copies **intérieures au groupe** par la somme modulo deux de ses charges et des valeurs de ses arêtes sortantes prises côté groupe. L’indicatrice est un produit de facteurs $1+w_i+w_j$ comparant chaque copie à une copie de référence du groupe pour la même arête. Son degré est au plus le nombre d’occurrences du groupe. Additionner les produits modulo deux.

Sur $P$, les parités des frontières s’annulent et les charges donnent 1. Sur $Q$, chaque produit vaut zéro, soit par incohérence, soit par addition des équations locales. Les comparaisons sont invariantes et les parités de frontière sont conservées sous les translations permises. D’où la borne annoncée. Cette construction utilise un nombre linéaire de portes même quand le degré est linéaire.

### Pourquoi le degré trois exige toutes les valeurs indépendantes

Changer chaque coordonnée en l’indicatrice que son littéral est faux. Cette translation conserve le degré. Dans ces coordonnées, $Q$ est stable par passage à un sous-ensemble des bits à 1. Un polynôme nul sur $Q$ ne peut contenir que des monômes dont le support inclut un triplet interdit complet d’une clause. En effet, sur un support autorisé, tous les sous-supports sont autorisés et l’inversion de la somme des coefficients donne zéro. D’où le plancher trois. À ce degré, les seuls termes possibles sont les produits des trois indicatrices d’une clause.

Sur les mots cohérents, ces termes sont les quatre indicatrices de triplets interdits par sommet. Pour que leur somme sélectionnée soit constamment 1, la fonction sélectionnée en chaque sommet doit être affine en ses trois bits. Tout monôme de degré au moins deux serait propre à ce sommet, puisque deux sommets distincts partagent au plus une arête. Une fonction affine nulle sur le plan des triplets admis vaut zéro ou la parité de violation. La somme peut être constante seulement si les sommets choisis n’ont aucune arête sortante. Par connexité et puisque la constante vaut 1, ils sont tous choisis.

Ainsi le seul séparateur cubique est le XOR des $4N$ violations locales. Sur $P$, les parités des arêtes s’annulent et les charges donnent 1. Sur $Q$, chaque terme vaut zéro. Aucune translation non nulle ne le conserve sur tout le cube. Chaque coordonnée déplacée crée dans la différence un monôme quadratique sur ses deux partenaires de clause, impossible à annuler ailleurs. Il faut donc $\ker L=0$. Cet argument couvre aussi les graphes avec pont.

### Deux comparaisons à ne pas confondre

**Degré et réfutation.** Pour une formule sans clause vide, à variables distinctes dans chaque clause, noter $v_j$ le produit des indicatrices de fausseté d’une clause. Sans contrainte d’invariance, le degré minimal est le minimum de $\max_{b_j\ne 0} (|C_j|+\deg b_j)$ dans les identités booléennes $\sum_j v_j(x)b_j(x)=1$ sur les variables d’origine, coefficients dans $\mathbb F_2$. La mesure additionne les degrés **avant** réduction du produit. Regrouper chaque monôme du séparateur selon une clause complète qu’il contient, en retirer le bloc puis identifier les copies. Cela donne les multiplicateurs $b_j$. En sens inverse, relever chaque variable d’un multiplicateur sur une occurrence arbitraire et remettre le bloc complet. La réduction des carrés n’augmente pas le degré. Cette traduction fournit une formulation de certificat de type Nullstellensatz, sans résoudre sa recherche générale.

**Nombre de portes.** Pour toute formule minimalement insatisfaisable à $r$ occurrences et $m$ clauses, un résumé linéaire fixe de $k$ bits permettant un séparateur, même après traitement arbitraire, vérifie $k\ge r-m+1$. En effet, si $A$ est le résumé, $E=A^{-1}(A(P))$ a dimension au moins $r-k$ et évite $Q$. Les ensembles de violation des clauses recouvrent $E$ de manière irrédundante, car chaque clause a un témoin privé dans $P$. Les directions communes s’annulent car chaque coordonnée appartient à une clause. Le théorème de [Brouwer 1986, p. 315](https://ir.cwi.nl/pub/2507/2507D.pdf#page=1) donne $\dim E\le m-1$.

Un circuit à $s$ portes ET binaires, avec XOR et constantes libres, dépend d’au plus $2s+1$ formes linéaires des entrées. Dans l’ordre topologique, écrire chaque opérande de ET, puis la sortie, comme une forme affine des entrées et des résultats des ET précédents. Garder leur seule partie linéaire en les entrées suffit à rejouer le circuit. Donc $2s\ge r-m$.

Quand retirer n’importe quel sommet laisse le graphe connexe, la formule de parité est minimale. Fixer les trois arêtes du sommet au triplet interdit visé. La charge résiduelle du reste est paire, donc soluble sur un arbre couvrant. Seule la clause désignée échoue. Ici $r=12N$ et $m=4N$, donc $4N\le s\le 8N$ pour le minimum sans restriction d’information. La borne haute utilise deux ET par clause. On ne déduit pas la minimalité de la seule connexité du graphe.

## Contre-épreuve. Choisir la parité après avoir vu les écarts

Si les écarts peuvent déterminer quelle parité lire, une seule question permet le degré **six** sur tout le graphe. Le minorant proposé ci-dessous vaut pour tout séparateur, même si ses termes mélangent plusieurs sommets. Ce résultat demande une contre-lecture indépendante.

Choisir une copie de référence par arête et noter $x$ leurs valeurs. Les autres bits valent $x_e$ plus un écart connu. Une question binaire de parité choisie après les écarts signifie que, pour chaque tableau d’écarts fixé, la réponse finale est affine en $x$. Réciproquement, calculer les coefficients de cette fonction affine à partir des écarts suffit.

**Construction.** Au sommet $i$, prendre la somme modulo deux des quatre violations $V_i$. Multiplier par

$$A_i=\prod_{e\ni i}\left(1+\sum_{c=1}^4 w_{i,c,e}\right),$$

où $w_{i,c,e}$ est la copie brute de l’arête $e$ dans la clause $c$ du sommet. Rendre $\sum_i A_i V_i$. Sur $P$, les facteurs valent tous 1. Sur $Q$, les violations valent toutes zéro. Le degré global est au plus six.

À écarts fixés, $A_i$ est constant. Dans $V_i$ le terme cubique en $x$ apparaît quatre fois et disparaît. Pour deux arêtes, le coefficient de leur produit est la somme des quatre écarts de la troisième. En effet, dans les quatre triplets interdits chaque coordonnée contient deux fois 1. Ce coefficient est nul quand $A_i=1$. Ainsi chaque produit est affine en $x$. Calculer sa constante et ses trois coefficients par quatre évaluations locales sur des valeurs fictives, les additionner, puis lire la seule parité désignée. Construire la question et calculer la parité coûtent au total $O(N)$ opérations binaires sur un réseau déjà indexé. La question peut toucher un nombre linéaire de bits.

### Minorant global proposé, y compris si plusieurs sommets interviennent dans un monôme

Supposer $h$ de degré au plus cinq, nul sur $Q$ et affine sur chaque translaté de $P$. Montrons qu’il est identiquement nul. Aucun découpage de $h$ en contributions locales n’est supposé.

**1. Isoler un sommet par des valeurs extérieures.** Choisir un sommet $i$. À chaque clause extérieure d’un voisin, imposer qu’au moins un des deux littéraux **ne concernant pas** l’arête commune soit vrai. À toute autre clause extérieure, imposer qu’au moins un littéral soit vrai. Ces conditions portent sur des copies indépendantes. Elles assurent que les clauses extérieures restent satisfaites lorsqu’on inverse simultanément toutes les copies de n’importe quelle partie des trois arêtes de $i$. La simplicité du graphe intervient ici.

Fixer un extérieur respectant ces conditions. Pour chacune des quatre clauses locales, additionner au triplet brut son triplet interdit. Soient $a_1,a_2,a_3,a_4$ les quatre vecteurs obtenus. Sur l’orbite d’un mot brut par les translations des trois arêtes, $h$ est affine en la translation $x$ de trois bits. Elle ne peut être non nulle que si $x$ est l’un des quatre $a_j$, puisque toutes les clauses extérieures restent satisfaites. Une fonction affine non nulle sur trois bits et de support d’au plus quatre points a pour support un plan affine entier de quatre points. Donc si $h$ est non nulle au mot de départ, les quatre vecteurs sont distincts et leur somme est nulle.

**2. Le degré cinq impose la nullité sur ces extérieurs.** Revenir à la restriction $H$ de $h$ où l’extérieur est fixé. Il n’est pas nécessaire que $H$ soit affine sous les translations des seules copies locales. Le raisonnement précédent lui impose déjà une condition de support. Utiliser les coordonnées locales inversibles

$$a=a_1,\quad u=a_2+a_1,\quad v=a_3+a_1,\quad s=a_1+a_2+a_3+a_4.$$

$H$ s’annule dès que $s\ne 0$, donc $H=\prod_{\ell=1}^3(1+s_\ell)\,B(a,u,v)$. Les variables étant disjointes, $B$ a degré au plus deux. Il s’annule si $u=0$ ou si $v=0$, cas de répétition d’un vecteur. Chaque monôme doit donc contenir au moins un bit de $u$ et un bit de $v$. Il ne reste aucun degré pour $a$. Or pour chaque couple $u,v$ on peut choisir $a$ hors de $\{0,u,v,u+v\}$. À $s=0$ les quatre vecteurs évitent alors zéro. Le mot local satisfait toutes les clauses, donc $H=0$ pour ce choix. Comme $B$ ne dépend pas de $a$, il est identiquement nul.

**3. Répertorier les seuls monômes possibles.** Repasser aux indicatrices $y$ de littéraux faux. La nullité sur $Q$ oblige chaque monôme à contenir une clause entière $c$. Avec cinq degrés, il n’en contient qu’une. Appliquer les deux étapes précédentes au sommet de $c$. Les mots à extérieur autorisé et intérieur quelconque forment un ensemble stable par sous-support. Chaque monôme doit ainsi aussi contenir une paire extérieure interdite ou une clause extérieure entière. Seule la paire tient dans les deux degrés disponibles. Tout terme restant est de la forme

$$y_{c,e}y_{c,f}y_{c,g}\, y_{d,r}y_{d,s},$$

où $d$ est une clause du sommet voisin par l’arête $e$, ses deux autres arêtes étant $r,s$. Les deux copies de $e$ sont des coordonnées distinctes. Seule celle de $c$ figure dans le terme.

**4. Annulation impossible.** Prendre la différence finie suivant toutes les copies de $f$, puis celle suivant toutes les copies de $g$. Le résultat doit être nul puisque $h$ est affine sur chaque translaté de $P$. Le monôme affiché laisse exactement $y_{c,e}y_{d,r}y_{d,s}$. Aucun autre monôme possible ne peut contenir ces trois coordonnées. Il lui faudrait ces deux clauses précises et, s’il avait $d$ pour clause complète, la paire en $c$ omettrait $e$. Une différence par translation ne crée pas de nouvelle variable. Chaque coefficient est donc nul, contradiction avec $h=1$ sur $P$.

**Prochaine épreuve.** Que devient ce seuil avec deux parités dont les indices dépendent des écarts ? Définir d’abord deux questions simultanées, avec post-traitement arbitraire des deux réponses. Le degré sur chaque translaté est alors au plus deux, mais cette condition ne suffit pas pour garantir deux questions. Sur trois bits, un polynôme quadratique non nul peut déjà avoir un support de deux points. L’étape 1 perd donc son argument de plan affine. Comparer ensuite au cas où la seconde question dépend de la première réponse. Un autre transport consiste à changer la relation locale sans supposer que le XOR des violations est constant.

## Contrôles et limite

Lancer depuis la racine `python3 -B experiences/separation_copies_parite.py`. Le [programme](../../../experiences/separation_copies_parite.py) énumère tous les mots cohérents pour une charge concentrée au sommet 0. Le rang est celui des colonnes de violations sur ces mots. La dernière colonne compte les contrôles de mots après relâchement, avec répétitions, pour les lectures échantillonnées.

| Graphe | Sommets | Activables | Mots cohérents | Clauses isolables | Rang | Contrôles |
|---|---:|---:|---:|---:|---:|---:|
| Graphe complet à quatre sommets | 4 | 3 | 64 | 16/16 | 16 | 125 |
| Biparti complet 3 par 3 | 6 | 4 | 512 | 24/24 | 24 | 207 |
| Prisme triangulaire | 6 | 5 | 512 | 24/24 | 24 | 579 |
| Cube | 8 | 6 | 4 096 | 32/32 | 32 | 761 |
| Deux graphes complets subdivisés, joints par un pont | 10 | 7 | 32 768 | 36/40 | 40 | 2 062 |

Pour chaque nombre de lectures positif, un choix de coordonnées et huit matrices pseudo-aléatoires. Le programme teste toutes les unions non vides de groupes produites pour ces choix. Les essais du majorant sont échantillonnés. Il ne cherche pas le degré optimal intermédiaire.

**Contrôle de la lecture adaptative.** Les deux charges, les 4 096 décalages de douze bits et les huit valeurs des références ont été parcourus pour vérifier l’affinité locale, soit 65 536 cas. Le calcul global par une seule question a été comparé au polynôme direct sur 200 mots par graphe, dont la moitié construits dans $Q$. Le programme teste aussi les 14 plans affines, les 64 choix de $u,v$ et l’unicité des traces de l’étape 4 sur $48N$ termes candidats par graphe. Ces calculs ne remplacent pas une validation indépendante de la démonstration.

**Arrêt.** Le degré ne suffit pas à séparer les tailles générales de circuits. Cette famille se décide déjà par la somme des charges. La fiche ne déduit ni accélération générale de SAT, ni borne sur un langage explicite de NP. Une relecture indépendante et une recherche d’antériorité sur le compromis avec invariance restent nécessaires.

## Repères

- [Tseitin 1968](https://doi.org/10.1007/978-1-4899-5327-8_25), repère bibliographique du carnet pour les contraintes de parité. L’argument de cette fiche est détaillé ci-dessus.
- [Brouwer 1986, An inequality in binary vector spaces](https://ir.cwi.nl/pub/2507/2507D.pdf), théorème des recouvrements affines. Seule la comparaison sur le nombre de formes linéaires l’utilise.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a]] (prolonge la question de l’accès aux témoins en donnant au lecteur les écarts entre copies, au-delà des seules évaluations étudiées dans)
- compare : [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|Combien de coups de phare pour voir un bateau caché ? · L'erreur optimale à q évaluations du prolongement masqué]] (compare les informations linéaires sur les valeurs au nombre de requêtes masquées de)
- compare : [[2 - Constatations du laboratoire/2026-12-08-pont-vers-tseitin-et-maille-impaire-sur-les-mycielski-generalises|En caractéristique impaire, la 3-coloration des Mycielski généralisés se ramène à Tseitin sur le graphe des cases, et le degré vaut 7 à maille impaire 9]] (compare le degré en caractéristique deux, occurrences séparées, à la mesure en caractéristique impaire de)
- compare : [[1 - Fiches de fond/41-substituer-les-copies-avant-parite|Substituer les copies privées avant de retrouver la parité]] (compare les désaccords conservés à la suppression de copies cohérentes de)
- éclaire : [[2 - Constatations du laboratoire/2026-12-15-veille-opengoat-lectures-partielles-et-colorations|Veille OpenGoat · Détecter un défaut, certifier une lecture partielle, colorier un graphe]] (éclaire la différence entre un défaut fixé et une famille entière de défauts soulevée par)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md`](../../../fiches/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees.md)
