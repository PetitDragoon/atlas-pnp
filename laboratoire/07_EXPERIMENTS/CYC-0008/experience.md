# CYC-0008 · Épreuves de la compression aux fusions

Le moteur construit un support local depuis la clause d’une feuille ou les descripteurs des deux enfants. Il garde le bord d’origine et élimine les variables qui en sortent. Un descripteur exact peut être certifié non constant par deux mots de bord donnant des valeurs opposées. Une tentative qui dépasse la largeur trois rend la paire de clauses et le pivot qui l’ont arrêtée. Les observations ci-dessous séparent les constructions exécutées des tailles établies par la preuve. [Moteur](fusion.py) · [Règle figée](../../01_PROBLEM/cycle-0008/regle.md)

## Les triplets positifs sur les plans de CYC-0006

Les trois présentations de chaque taille utilisent le plan sélectionné à partir des clauses. Aux tailles communes avec CYC-0006, la campagne contrôle l’identité de l’arbre par son empreinte. Les 18 exécutions ont atteint une racine vraie. Sur les 149 418 nœuds contrôlés, 149 055 ont fourni deux mots de valeurs opposées, relus indépendamment. Les petits tests ont comparé 10 950 clés à l’énumération des témoins des clauses d’origine. Sur les grandes tailles, la comparaison porte sur les listes de triplets entièrement visibles à chaque nœud. Aucune paire de résolution de signes opposés n’a été nécessaire. [Données de campagne](mesures_positifs.json) · [Programme et oracles](positifs.py)

| Bits du bord étudié | Cellules de la table dense au fils gauche du premier groupe | Clauses à ce même nœud | Plus grand nombre de clauses stockées à un nœud de l’arbre |
|---:|---:|---:|---:|
| 8 | 256 | 10 | 11 |
| 16 | 65 536 | 52 | 53 |
| 32 | 4 294 967 296 | 232 | 233 |
| 48 | 281 474 976 710 656 | 540 | 541 |

À 48 variables, la présentation d’origine contient 17 296 clauses et 34 591 nœuds. Un passage de référence mesure environ 0,037 s pour le choix de l’arbre et 0,239 s pour construire et classifier les supports après ce choix. Les temps varient avec la machine. Dans la variante par intervalles, les 540 triplets du nœud ciblé se représentent avec deux triplets extrêmes et le bord. La variante a décodé 159 153 triplets pendant les fusions de cet arbre. Chaque support décodé a été comparé à la CNF du moteur de référence. [Format des intervalles, preuve et mesures](intervalles.md)

La campagne signée comprend les 256 sous-formules possibles des huit clauses ternaires signées sur trois variables (12 559 clés relues). Un exemple où l’élimination produit une résolvante utile donne un support équivalent au XOR de deux bits. Les témoins rapides peuvent y laisser la non-constance indéterminée. Un autre cas montre qu’un refus de largeur peut survenir alors que le support est une simple unité après absorption. [Détails et cas limites](positifs.md)

## Une 3-CNF dont un nœud exige de longues clauses

Une chaîne d’équivalences XOR calcule le bit de parité de n données. Le bit de garde a libère la contrainte quand il vaut un. Une clique de clauses extérieures, sur les données, a et des variables supplémentaires, maintient ce bord pendant la fusion de la chaîne. Le programme vérifie que l’arbre produit contient exactement les occurrences du bloc à un nœud. Le support y est « a vaut un ou la parité des données est paire ». L’instance entière est satisfaisable pour chaque n. [Générateur, sélecteur et oracle](adversaire.py)

| Données | Clauses de l’entrée | Bits au bord du bloc | Contrôle |
|---:|---:|---:|---|
| 3 | 37 | 4 | Premier refus au bloc. 12 clés admises sur 16 ; la CNF à largeur libre comporte 4 clauses de largeur 4. |
| 8 | 182 | 9 | 384 clés admises sur 512. La projection à largeur libre a effectivement produit les 128 clauses nécessaires, chacune de largeur 9. |
| 64 | 8 638 | 65 | Le nœud et le refus à l’intérieur de la chaîne sont identifiés sur les deux présentations. Les 2⁶³ clauses nécessaires au support du bloc sont déduites mathématiquement. |

L’algorithme borné annonce un refus exact de son test local. Pour n supérieur à trois dans les cas testés, il rencontre déjà une paire trop large sous le nœud cible. Le contrôle indépendant examine néanmoins le bord et les occurrences du bloc entier. L’ordre alternatif qui élimine la garde puis les parités intermédiaires à rebours termine avec le verdict vrai pour toutes les tailles testées jusqu’à 64. Ce choix utilise les rôles connus et teste la portée de l’obstruction. [Preuve et mesures sur la famille adverse](adversaire.md)

Depuis la racine du projet, lancer les trois commandes pour reproduire les contrôles.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0008/positifs.py --verifier
python3 -B laboratoire/07_EXPERIMENTS/CYC-0008/intervalles.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0008/adversaire.py
```
