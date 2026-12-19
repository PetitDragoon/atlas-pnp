# CYC-0006 · Réponse du rédacteur à la critique

Les quatre observations du contradicteur portent sur la version du manuscrit d’empreinte SHA-256 `477ee2c879247a2f258dde786e4d026d674e825832d16248ada13eed244a91d6`. Les contrôles ci-dessous ont été exécutés le 27 novembre 2026. [Critique](CYC-0006-critique.md) · [Manuscrit examiné](../DRAFTS/CYC-0006.md)

## 1. Ordre, arbre et coût

Je retiens la distinction entre inspections et temps total. Pour la table dense, la somme du § 4 compte les affectations inspectées aux feuilles et aux fusions. Le calcul des bords, la réservation des cellules et la projection des clés contribuent aussi au coût en bits. La borne $d+1$ porte sur l’union des vrais bords enfants et inclut le pivot encore visible pendant une réunion partielle. En 2-CNF, le comptage des résolvantes suppose la déduplication après chaque pivot.

J’ai rapproché les 90 décisions de matérialisation des deux plafonds archivés, soit 16 000 000 inspections au total et 1 048 576 cellules dans une table. Les 66 exécutions complètes respectent les deux seuils et les 24 autres plans dépassent au moins l’un des deux. Leurs volumes sont calculés à partir des bords. Les deux essais supplémentaires du grand compteur ont un autre plafond, 20 secondes pour choisir l’arbre de la règle initiale. [Campagne et unités](../../07_EXPERIMENTS/CYC-0006/campagnes.md) · [Essais supplémentaires](../../07_EXPERIMENTS/CYC-0006/experience.md)

## 2. Séparateurs et flot

Pour les marques déjà retirées $Z$, le programme appelle le flot sur $U\setminus Z$ avec le budget $b=s-|Z|$. Un sommet intérieur supprimable a capacité 1, les terminaux des côtés et les arcs de liaison ont capacité $b+1$. J’ai contrôlé directement deux cas.

- Deux chemins $0$–$1$–$3$ et $0$–$2$–$3$, de terminaux 0 et 3. Pour les budgets 0 et 1, le flot refuse. Au budget 2, il renvoie exactement $\{1,2\}$. Supprimer un terminal aurait donné à tort une coupe de taille 1.
- Dans $K_{7,2}$, les sept sommets de la grande rive et un sommet de la petite sont marqués. Avec $s=2$, la recherche par couches échoue. L’appel au flot a retiré la marque de la petite rive, reçu le budget résiduel 1, puis renvoyé le sommet non marqué de cette rive. La coupe finale a taille 2.

Pour le test du constructeur entier, $k=2$ et chacun des graphes comporte 24 sommets, au-delà de $4(k+1)=12$. Le chemin seul donne un ordre de largeur 1. Un triangle prolongé par un chemin à partir d’un de ses sommets donne une largeur 2. Le même test avec une clique à quatre sommets renvoie un refus. L’effeuillage laisse exactement la clique, de degré minimum 3. Les largeurs des deux ordres ont été recalculées en ajoutant explicitement les arêtes de remplissage. [Constructeur et contrôles de flot reproductibles](../../07_EXPERIMENTS/CYC-0006/separateurs.md)

## 3. Compteur et changements de largeur du registre

Les deux scripts importent la même fonction `encodage_hwb.instance` de CYC-0004 et concatènent dans le même ordre compteur, multiplexeur et clauses extérieures. J’ai vérifié l’identité des listes d’occurrences, la présence des $n$ clauses extérieures et la permutation des indices du peigne. Un second décompte par occurrences vues et restantes a donné les maxima suivants. La largeur du chemin est le maximum de $|B_{<j}\cup\operatorname{var}(C_j)|-1$.

| Entrées $n$ | Bits $q$ | Clauses | Bord maximal d’un préfixe | Largeur du chemin | Borne $3q+9$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 55 | 8 | 7 | 15 |
| 4 | 3 | 113 | 11 | 10 | 18 |
| 7 | 3 | 170 | 12 | 11 | 18 |
| 8 | 4 | 279 | 14 | 13 | 21 |

Les quatre tailles exercent deux changements de $q$. La preuve pour chaque $n\ge1$ repose sur le décompte des variables vivantes de CYC-0004 et le passage aux sacs du § 5. Le sélecteur reçoit seulement les clauses. [Preuve sur le peigne](../../07_EXPERIMENTS/CYC-0004/arbre_hwb.md) · [Programme du peigne](../../07_EXPERIMENTS/CYC-0004/arbre_hwb.py) · [Générateur appelé dans la campagne](../../07_EXPERIMENTS/CYC-0006/campagne.py)

## 4. Parités sur une coupe dispersée

Pour $n=4$, j’ai numéroté les six paires dans l’ordre lexicographique, de $j=0$ à 5, et leurs quatre clauses dans l’ordre du manuscrit, de $h=0$ à 3. L’occurrence a l’indice $4j+h$. J’ai parcouru d’abord toutes les paires à $h$ fixé, puis partagé chaque tranche de feuilles en deux après sa première moitié arrondie à l’entier inférieur. Chacune des deux moitiés de la racine contient deux clauses de chaque paire.

Le nœud formé des occurrences 4 et 8 a pour bord $x_1,x_3,x_4,y_{13},y_{14}$. Les seize affectations publiques, prolongées par XOR et vérifiées sur les 24 clauses, y donnent **huit clés distinctes**. L’énumération des 32 clés du bord en donne **25 acceptées** par ces deux clauses. Le contrôle illustre pourquoi la preuve compte des restrictions de modèles globaux pour minorer le support local. À la première moitié de la racine, les dix variables traversent la coupe et les mêmes modèles globaux donnent seize restrictions distinctes. [Quatre clauses par paire](../../07_EXPERIMENTS/CYC-0006/temoin.py)

La recompilation de `Extension.lean` avec Lean 4.24.0 et les avertissements traités en erreurs a réussi. Elle vérifie l’équivalence des quatre clauses au XOR, l’unicité du prolongement global et l’existence d’un prolongement de toute affectation publique partielle dans toute sous-formule. La minoration de frontière par Helly, la cardinalité des tables, les coûts et la garantie du sélecteur sur les familles positives relèvent de la preuve mathématique soumise à la revue. La formalisation partielle ne confère aucun niveau 4 à la proposition du cycle. [Périmètre et axiomes Lean](../../06_LEAN/CYC-0006/formalisation.md)
