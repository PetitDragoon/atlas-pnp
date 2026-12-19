# CYC-0022 · Contrôles entiers des volumes et des contributions signées

Le calcul porte sur les deux longueurs (n=52,80) du couple (c=1,\beta=1/4). On note (V_s=|E_s(n)|), chaque fonction comptant une fois, et (B_s=A_0(s)-A_1(s)). Les quotients ci-dessous encadrent une masse et une couverture dans la boule entière. Le test de rang un sur cette boule reste ouvert aux deux longueurs.

## Petites tailles et couverture à 52 entrées

Le budget du calendrier vaut (m=104) et (k=25). Le minorant des membres appariés par (F\mapsto F\oplus x_1x_2x_3), repris de l'ouverture auditée de CYC-0017 et de l'expérience de frontière de CYC-0022, est

\[
 L=2\cdot 2^{49}\cdot 4\cdot 49!!\cdot 104
    \sum_{j=0}^{26}\binom{1275}{j}>2^{343}.
\]

La première puissance de deux d'exposant un convertit les paires en membres. Pour majorer (V_s), le rapport A autorise le rembourrage de la description et le choix d'un fil de sortie. Son majorant uniforme est (U_s^{\rm brut}=(n+s+2)[16(n+s+2)^2]^s). On trouve (U_{12}^{\rm brut}/L<2^{-144}), (U_{104}^{\rm brut}<2^{1943}) et (L/U_{104}^{\rm brut}>2^{-1599}).

Un codage plus court donne la majoration

\[
 U_s=2(n+s+1)\prod_{i=0}^{s-1}5\binom{n+i}{2}.
\]

Par induction dans l'ordre topologique, chaque fil d'origine est représenté par zéro ou par un fil primaire ou calculé, avec un bit de complémentation. Avant de traiter une porte, incorporer les bits de complémentation de ses prédécesseurs dans sa table. Une table réduite à une constante ou à une fonction unaire renvoie directement une représentation signée existante. Cette réduction s'applique également aux deux entrées identiques et à l'emploi d'une constante. Pour une porte qui dépend de deux fils distincts, ordonner les deux numéros de fils en transposant la table au besoin. Parmi les dix tables dépendant effectivement des deux arguments, cinq prennent la valeur zéro en ((0,0)). Choisir cette représentante en enregistrant au besoin le bit de complémentation de sa sortie. La prochaine porte absorbera ce bit conformément à l'induction. Les (s) emplacements peuvent être complétés par des portes inutilisées sur deux entrées primaires. La sortie choisit l'un des (n+s) fils ou zéro, avec une polarité. Toute fonction de la boule dispose ainsi d'au moins une description, ce qui suffit pour le majorant.

Les deux comparaisons exactes sont (2^{180}U_{12}<L\le 2^{181}U_{12}) et (2^{1178}L\le U_{104}<2^{1179}L). Les exposants sont les plus serrés pour les quotients de ces bornes entières. Ils donnent

\[
 \frac{|B_{12}|}{V_{104}}\le\frac{V_{12}}{V_{104}}<2^{-180},
 \qquad
 \frac{|B_{104}|}{V_{104}}
 \le 1-\frac{L}{V_{104}}<1-2^{-1179}.
\]

La seconde inégalité tient à l'annulation des contributions sur les paires connues. Même la borne resserrée laisse un intervalle beaucoup plus large que le seuil (1/20). La première inégalité porte uniquement sur la contribution des tailles minimales de 0 à 12 avec le dénominateur complet (V_{104}).

## Instance de l'injection à 80 entrées

Le budget vaut (m=\lfloor 2^{20}/80\rfloor-81=13026) et le petit rayon est (d=\lfloor m/512\rfloor=25). Les paramètres du rapport A donnent deux entrées de données et onze entrées d'adresse. Les seize tables sur deux bits sont préparées avec au plus (16\cdot3(4-1)=144) portes. La sélection parmi (2^{11}) feuilles en coûte au plus (3(2048-1)=6141). Chaque multiplexeur emploie deux produits dont l'un complémente le bit de sélection dans sa table, puis un OU.

Les 2048 choix de feuille sont indépendants et chacun comporte quatre bits libres. Les tables de vérité sur les treize entrées actives se récupèrent par restriction à chaque adresse, d'où (V_{13026}\ge2^{8192}). Comme contrôle de la réalisation, le programme évalue effectivement les multiplexeurs sur les 8192 affectations d'une table fixée par SHAKE-256. Il retrouve les 8192 bits du témoin et emploie les seize tables du dictionnaire. L'injectivité générale découle de la restriction à l'adresse de la première feuille qui diffère.

En arithmétique entière, (2^{48\cdot8192}>13026^{13026}\ge (U_{25}^{\rm brut})^{128}). Ce calcul contrôle les deux constantes logarithmiques de A à la même longueur. Le comptage normalisé donne (2^{7825}U_{25}<2^{8192}\le 2^{7826}U_{25}), donc (|B_{25}|/V_{13026}\le V_{25}/V_{13026}<2^{-7825}). Les tailles minimales 26 à 13026 restent à analyser pour le signé total. Les deux contrôles numériques ne généralisent pas, à eux seuls, cette estimation aux autres longueurs.

## Compensation sur une sous-population et classes complètes dans la boule

Pour (s\ge4), soit (Q_s) l'espace de tous les polynômes multilinéaires de degré au plus deux sur les (s) premières variables et (e_3) le symétrique élémentaire cubique sur ces mêmes variables. Les autres entrées sont ignorées. On prend la sous-population (S=Q_s\cup(e_3+Q_s)). Chaque moitié a (2^D) membres pour (D=1+s+\binom{s}{2}). Le budget suffisant du rapport C vaut (b_s=2\binom{s}{2}+6s+2).

Dans chacune des moitiés, deux membres ont même signature (R(x,z)=F(x,z)\oplus F(x,0)) exactement lorsque leur différence est quadratique de degré au plus deux sur les trois premières variables. Il existe 128 différences possibles, toutes de parité cubique nulle. Les classes des deux moitiés sont disjointes, car le coefficient de (x_1x_2x_4) dans (R) y vaut respectivement zéro et un. Dans (S), chaque classe a donc 128 membres de signe commun. Les deux signes comptent chacun (2^{D-7}) classes, d'où (\sum_R d_R(S)=0) et (\sum_R|d_R(S)|=|S|).

| Entrées (n) | Budget du calendrier | Variables actives (s) | (b_s) | Classes par signe dans (S) | (\sum_R|d_R(S)|) | Membres des mêmes classes dans la boule entière |
|---:|---:|---:|---:|---:|---:|---:|
| 52 | 104 | 7 | 86 | (2^{22}) | (2^{30}) | (2^{31}) |
| 80 | 13026 | 80 | 6802 | (2^{3234}) | (2^{3242}) | (2^{3243}) |

Aux deux repères, (b_s+3\le m). En ajoutant (x_1x_2x_3) à chacun des 128 membres d'une de ces classes, on obtient les 128 octets complémentaires, de l'autre parité. Les 256 octets possibles sont alors présents dans la boule. Pour chacune de ces signatures, (d_R(E_m)=0). La compensation entre classes de signes opposés observée sur (S) précise la différence entre les deux sommes pour cette sous-population. Les déséquilibres des autres classes dans la boule entière demeurent inconnus.

## Reproduction et coût

Depuis la racine du projet, exécuter

```sh
python3 -B laboratoire/07_EXPERIMENTS/volumes_biais_cubique.py
```

La sortie de référence se trouve dans `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt`. Un second passage donne une sortie identique octet par octet. Le programme utilise la bibliothèque standard de Python et travaille sur des entiers. Le seul témoin de circuit développé est la table de 8192 bits. La couverture minorée à 52 entrées reprend la famille déjà prouvée. Les populations quadratiques et les volumes sont comptés ou encadrés par formules. Aucun cardinal complet (V_{104}(52)) ou (V_{13026}(80)) n'a été mesuré.
