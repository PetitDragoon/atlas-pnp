# CYC-0013 · Recherche de la garde et d’une solution manquante

Sur sept tailles, le détecteur retrouve la garde, sa valeur activante, la parité exigée et, quand il y a une omission, le mot manquant dans l’ordre des coordonnées fournies. Les 42 essais combinent sept tailles, deux présentations et trois états. À chaque taille, le banc présente le bloc intact, puis deux variantes avec un mot retiré respectivement sur la branche contrainte et sur la branche libre. La seconde présentation permute les noms de toutes les variables, les clauses, les littéraux et le bord, et complémente une partie des variables. Les contrôles connaissent les étiquettes. Le détecteur ne reçoit que les clauses du bloc et la liste des noms de bord. [Résultats bruts avec les témoins et leurs coordonnées](CYC-0013-mesures.json)

Les blocs utilisent la chaîne de portes OU et ET de CYC-0012. À trois données le programme lit les 19 premières clauses du fichier historique de 74 clauses. Aux autres tailles il extrait le bloc du générateur historique. La coupure est fournie. Le retrait d’un mot est obtenu en ajoutant sa clause d’interdiction éclatée en clauses de largeur trois avec des variables fraîches. Le contrôle intitulé « zero_historique » reproduit la variante de la fiche 43 avec la variable privée 18. [Banc](../../../experiences/essai_tomographie.py) · [Témoin historique](../CYC-0012/contre-exemple-3-donnees.cnf)

## Mesures sur le bloc fourni

Chaque valeur de coût est le maximum de sa colonne sur les six essais à la taille indiquée. Les colonnes de durée peuvent donc atteindre leur maximum sur des essais différents. La projection compte aussi la construction de l’ordre des variables privées. Le temps de préparation du banc, notamment la création de la clique extérieure par le générateur historique, et l’oracle des petites instances sont extérieurs au temps d’analyse. Les nœuds accessibles et alloués excluent les deux terminaux. Les allocations comptent tous les nœuds créés jusqu’à la fin de la reconnaissance, y compris les nœuds intermédiaires qui ont cessé d’être accessibles. Mesures d’une exécution de CPython 3.14.8 sur Darwin arm64, avec l’horloge monotone de Python. Ces durées varient d’une exécution à l’autre.

| Données | Clauses intact / avec trou | Nœuds accessibles dans la projection | Nœuds alloués en tout | Projection (ms) | Reconnaissance (ms) | Analyse entière (ms) |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 19 / 21 | 8 | 121 | 0,133 | 0,020 | 0,158 |
| 4 | 28 / 31 | 11 | 201 | 0,177 | 0,022 | 0,201 |
| 8 | 64 / 71 | 23 | 585 | 3,994 | 0,062 | 4,077 |
| 16 | 136 / 151 | 47 | 1 693 | 1,423 | 0,122 | 1,583 |
| 32 | 280 / 311 | 95 | 5 253 | 3,934 | 0,195 | 4,198 |
| 64 | 568 / 631 | 191 | 17 750 | 12,858 | 0,266 | 13,429 |
| 128 | 1 144 / 1 271 | 383 | 64 247 | 48,269 | 0,636 | 50,097 |

Au dernier rang, le bord contient 129 bits. Pour le bloc intact, le compte exact vaut 3 × 2¹²⁷. Pour les deux blocs amputés, il vaut un de moins. Dans les six essais, seules deux phases d’une même garde ont nécessité une comparaison après le filtrage. Le compte est celui des configurations du bord, chaque mot y figurant au plus une fois. Le programme conserve aussi les compteurs de paires de nœuds examinées pour les conjonctions et les disjonctions.

## Contrôles indépendants et adverses

L’oracle DPLL fixe chaque mot du bord et cherche une extension dans les clauses brutes. Aux tailles de 3, 4 et 8 données et sur les sept contrôles supplémentaires, il a examiné 3 464 mots. Les comparaisons portent sur les marges, les comptes et l’ensemble des candidats, y compris leur témoin. Aux grandes tailles, le banc compare la garde, la polarité, la phase et le mot rendu à la construction connue, tandis que le détecteur certifie le support par égalité de diagrammes. Aucun parcours exhaustif du grand bord n’intervient.

- Sur le bloc des 19 clauses, le port 4 actif à 0 impose la parité paire des trois autres. Le support contient douze mots. Les retraits de 1010 et 1001 sont localisés dans leurs branches respectives. Le retrait historique de 0000 donne onze mots et les marges (1,1,1,5).
- Deux trous, l’échange d’un mot avec un intrus, deux trous compensés par un intrus et un bord entièrement libre obtiennent le verdict « hors modèle ». Les deux cas avec intrus éprouvent successivement le compte d’un modèle intact et celui d’un modèle amputé.
- Ajouter des variables privées satisfaisant une disjonction binaire triple le nombre d’extensions de chaque mot du témoin et conserve la réponse. Un contrôle à trois ports rend trois diagnostics possibles et leurs mots distincts dans l’ordre demandé.

Depuis la racine du projet, `python3 -B experiences/essai_tomographie.py` reproduit la campagne et écrit le JSON sur la sortie standard. Les temps décrivent les présentations exécutées. La taille du diagramme pendant la projection reste le facteur limitant pour d’autres familles. [Démonstration et borne du modèle par requêtes](../../05_PROOFS/DRAFTS/CYC-0013.md)
