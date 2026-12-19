# CYC-0071 · Formalisation mathématique du retournement historique

Contrôle indépendant du 29 novembre 2026 sur le réseau étiqueté `reseau(4)`. L’[énoncé figé](../../01_PROBLEM/cycle-0071/spec.md) a pour SHA-256 `b595668724df1b0febb9a73f73f4c117c250fceb14ebef5a1c4429ef2ea8dd5b`. Le [générateur du graphe](../../../experiences/reseau_glace.py) a pour SHA-256 `ef0b6114a968f56b54de4b21ec4c111b32be189be9e0a31e5f6874720935645c`.

## Quantificateurs et raccord

Fixons le cycle \(C=(80,147,145,156,157,152,153,148,151,81)\). Pour tout mot \(x\) de 256 bits vérifiant les quotas, \(x_0=1\) et la directivité de \(C\) dans l’un ou l’autre sens, il existe une suite finie de retournements de cycles simples évitant 0, de longueur au plus huit et dirigés au moment de leur retournement, qui conduit à \(x\mathbin{\mathrm{xor}}m_C\). Ici \(m_S=\sum_{e\in S}2^e\).

Soient \(u,v\) deux sommets distincts d’un cycle simple dirigé et \(P\) un chemin simple caché, dirigé de \(u\) vers \(v\), ne rencontrant ce cycle qu’en ses extrémités et évitant ses arêtes. En parcourant le cycle dans son sens, prenons d’abord son arc de \(v\) à \(u\). L’union de cet arc et de \(P\) est un cycle simple dirigé. Après son retournement, \(P\) va de \(v\) à \(u\) et le deuxième arc va toujours de \(u\) à \(v\). Leur union est alors un cycle simple dirigé. La deuxième opération restaure \(P\), change une fois chaque arête du cycle initial et préserve tout le reste. On choisit les noms \(u,v\) selon le sens effectif de \(P\). Pour une corde cachée, ce choix est toujours possible. Cette simulation respecte le plafond si chaque longueur d’arc augmentée de \(|P|\) est au plus huit.

L’énumération indépendante des cycles cachés de longueur dix, à partir du sommet de plus petite étiquette dans un seul sens de parcours, donne 5 166 supports. Pour chacun j’ai testé l’adjacence cachée de toutes les paires de sommets non consécutifs. Exactement 2 389 supports ont une corde cachée, chacun en a une seule et ses arcs ont chacun cinq arêtes.

Les sommets successifs de \(C\) sont \((40,41,72,79,78,77,76,75,74,43)\). Le chemin \(P=(144,149)\) va de 72 à 74 par 73, extérieur au cycle. Les bouts enregistrés dans l’ordre A–B sont \((72,73)\) et \((74,73)\). Le chemin est donc dirigé exactement lorsque \(x_{144}\ne x_{149}\). Les deux arcs de \(C\) ont six et quatre arêtes. Les deux cycles utilisés ont huit et six arêtes.

## Descente et transport du chemin

Appelons extérieur un cycle caché dont aucune arête n’appartient à \(C\). Il peut rencontrer les sommets de \(C\). Un cycle simple dans ce graphe biparti est dirigé exactement si les bits lus dans son ordre cyclique alternent. Son retournement préserve les quotas entiers, puisque les deux bits touchés à chaque sommet ont pour somme un. Pour un cycle extérieur \(D\) de longueur au plus huit, le retournement diminue strictement l’entier \(x\) exactement lorsque le bit de plus grand indice de \(D\) vaut un. Parmi les deux motifs dirigés sur \(D\), un seul a cette propriété. Interdire ce motif pour chaque \(D\) exprime exactement l’absence de pas descendant. J’ai retrouvé 210 hexagones et 515 octogones extérieurs par parcours de tous les chemins simples jusqu’à longueur huit.

Depuis \(x\), répétons un pas extérieur descendant aussi longtemps qu’il existe. La valeur entière décroît strictement et atteint donc en temps fini un puits \(s\). Les quotas, le bit 0 et l’orientation de \(C\) ont été préservés. Si les bits du raccord sont égaux en \(s\), le calcul ci-dessous donne une suite de un à trois pas extérieurs qui les rend différents. S’ils sont déjà différents, la suite vide convient. Notons \(W\) la concaténation de la descente et de cette préparation. Le raccord fournit ensuite les deux pas centraux.

Si \(x_i\) désigne le mot atteint après \(i\) pas de \(W\), le mot juste après les deux pas centraux vaut \(x_{|W|}\mathbin{\mathrm{xor}}m_C\). Pour le \(i\)-ème cycle de \(W\), le mot \(x_i\mathbin{\mathrm{xor}}m_C\) porte sur ce cycle exactement les bits de \(x_i\). Il autorise donc son retournement inverse et donne \(x_{i-1}\mathbin{\mathrm{xor}}m_C\). L’induction décroissante restitue toute l’orientation extérieure initiale. La borne de trois s’applique uniquement aux pas effectués depuis le puits pour préparer le raccord.

Les clauses de calcul fixent un sens de \(C\). Le retournement des seules arêtes de \(C\) est une bijection entre les mots qui portent ce sens et ceux qui portent le sens inverse. À chaque sommet de \(C\), les deux bits intérieurs ont pour somme un dans les deux sens. Les deux bits extérieurs doivent donc toujours avoir pour somme un. Ailleurs, aucune contrainte ne change. La lecture 0 et toute décision de directivité d’un cycle extérieur se transportent par la même bijection. Les deux pas du raccord s’ordonnent à nouveau selon le sens effectif des arcs. Ceci traite chaque extérieur pour les deux sens sans retourner la liaison 0.

## Contrôle du calcul fini

Une garde \((M,B)\), avec \(B\subseteq M\), est la prescription \(x\mathbin{\&}M=B\). J’ai vérifié chaque garde en avant sur des bits partiellement connus. Pour chaque cycle de la suite annoncée, il faut que toutes ses arêtes soient prescrites, que ses bits soient alternés, que ses sommets soient distincts et que son support évite \(C\) et 0. Je complémente ces bits sur le support du cycle, puis je contrôle le pas suivant. À la fin, les deux bits du raccord sont connus et différents. Ce test porte sur toute extension de la garde, quels que soient les bits libres. Les 129 666 gardes distinctes du catalogue complet ont passé le test, avec 16 suites d’un pas, 1 152 de deux et 128 498 de trois.

Le problème booléen qui subsisterait pour un puits où ces gardes échouent a 256 variables et 131 428 clauses. La numérotation DIMACS est \(e+1\) pour la liaison \(e\).

| Clauses | Nombre | Justification |
|---|---:|---|
| Quotas | 1 024 | Sur chaque triplet parmi quatre incidences, interdire trois bits nuls et trois bits égaux à un impose exactement deux bits positifs. |
| Lecture publique et sens de \(C\) | 11 | Une clause unitaire pour la lecture et dix pour le sens choisi. |
| Raccord indisponible | 2 | Les deux implications entre les variables 145 et 150 imposent leur égalité. |
| Puits extérieur | 725 | Interdire le motif alterné dont le bit de plus grand indice vaut un, pour chaque cycle du catalogue extérieur. |
| Préparations inapplicables | 129 666 | Pour chaque garde, une disjonction de littéraux qui exprime que l’un de ses bits prescrits diffère. |

J’ai reconstruit ces clauses et contrôlé une preuve d’insatisfiabilité, en reprenant les justifications du solveur une par une. Le SHA-256 de la formule DIMACS dans l’ordre de cette reconstruction est `3d86b4325663767f8f5c6e33c1271b57720ae18ea03e87506ac3d641bebf6891`. La trace LRAT textuelle de CaDiCaL contenait 551 867 ajouts de clauses et 639 757 suppressions de clauses. Pour chaque ajout, j’ai posé faux tous les littéraux de la clause proposée et vérifié dans l’ordre que les prémisses indiquées forcent une affectation unitaire, jusqu’à une contradiction. Une des clauses ainsi démontrées est vide. Toutes les références de justification étaient positives. Le calcul établit que chaque puits où le raccord est indisponible satisfait au moins une garde contrôlée. Il suffit de ce recouvrement, même si certaines préparations possibles manquent au catalogue.

## Rejeu d’une trace

Le [simulateur du cycle](historique.py) a produit le même multiensemble de 131 428 clauses que le catalogue intégral du prototype, avec un ordre différent. L’empreinte de son DIMACS est `5c5d9ffed080189fc7fd5627310bafb9ad912eef29e2b492dac8d30fcb5c5682`. J’ai également généré une trace pour cet ordre de clauses et rejoué ses 506 876 ajouts avec le [vérificateur publié](verifier_lrat.py), jusqu’à la clause vide. Sur l’extérieur de l’orientation U de CYC-0056, j’ai exécuté le simulateur dans chacun des deux sens. Il trouve 42 pas dans chaque cas. Le trajet de quatre pas déjà connu pour cette paire confirme que la procédure de descente vise l’existence.

Le contrôle d’une trace LRAT constituée de telles justifications se reproduit avec le code suivant. Il reçoit le DIMACS et une trace textuelle générée pour **ce même ordre de clauses**, par exemple avec `cadical -q --lrat --no-binary formule.cnf preuve.lrat`. La commande `python3 -B verifier_rup.py formule.cnf preuve.lrat` exécute le bloc extrait dans un fichier. Dans un nouveau calcul, les nombres d’ajouts et de suppressions peuvent varier selon l’ordre des clauses et la version du solveur.

```python
import sys
from pathlib import Path


def verifier_rup(clauses, lignes):
    if not __debug__:
        raise RuntimeError("Exécuter sans -O pour activer les contrôles.")
    actives = dict(enumerate(clauses, start=1))
    ajouts = suppressions = 0
    vide = False
    for ligne in lignes:
        mots = ligne.split()
        if not mots or mots[0] in (b"c", b"s"):
            continue
        if mots[1] == b"d":
            assert mots[-1] == b"0"
            for numero in map(int, mots[2:-1]):
                del actives[numero]
                suppressions += 1
            continue
        valeurs = list(map(int, mots))
        numero = valeurs[0]
        fin = valeurs.index(0)
        clause = tuple(valeurs[1:fin])
        raisons = valeurs[fin + 1:-1]
        assert numero > 0 and numero not in actives and valeurs[-1] == 0
        assert raisons and all(k > 0 for k in raisons)
        vrais = {-v for v in clause}
        assert all(v not in vrais for v in clause)
        for i, k in enumerate(raisons):
            premise = actives[k]
            assert all(v not in vrais for v in premise)
            libres = [v for v in premise if -v not in vrais]
            if not libres:
                assert i == len(raisons) - 1
                break
            assert len(libres) == 1
            vrais.add(libres[0])
        else:
            raise ValueError("La justification ne se termine pas en contradiction.")
        actives[numero] = clause
        ajouts += 1
        if not clause:
            vide = True
    assert vide
    return ajouts, suppressions


if __name__ == "__main__":
    clauses = []
    for ligne in Path(sys.argv[1]).read_bytes().splitlines():
        mots = ligne.split()
        if not mots or mots[0] in (b"c", b"p"):
            continue
        entiers = list(map(int, mots))
        assert entiers[-1] == 0 and 0 not in entiers[:-1]
        clauses.append(tuple(entiers[:-1]))
    with Path(sys.argv[2]).open("rb") as trace:
        print(*verifier_rup(clauses, trace))
```

## Portée

Le [contrôle des transformations](portee.py) vérifie quatre permutations du graphe, obtenues en combinant l’échange des coordonnées \(x,y\) et l’inversion simultanée des coordonnées avec échange des classes A et B. Chacune fixe l’arête 0 et agit bijectivement sur les arêtes. Dans le cas où les classes sont échangées, on complète le transport géométrique par l’inversion de toutes les flèches. Écrit dans la convention « bit un pour A vers B », le bit transporté sur l’image d’une arête vaut alors le bit de départ pour les quatre transformations. La lecture 0, les quotas et la directivité des retournements sont donc préservés. En ramenant un extérieur de l’image par la transformation inverse, puis en transportant le chemin du théorème historique, on traite tout extérieur de l’image. J’ai rejoué le contrôle des quatre supports distincts ainsi atteints et de leur disjonction avec les 2 389 supports à corde cachée. Cela porte le nombre de supports couverts à 2 393 et laisse 2 773 autres supports.

La conclusion sur le support historique utilise expressément la géométrie du chemin 72–73–74 et la couverture vérifiée de ses puits. Pour les supports restants, il faut établir une couverture adaptée ou donner une autre construction. Le lemme du raccord se transporte aux cycles plus longs lorsque les deux cycles auxiliaires sont directement autorisés, ou déjà exactement simulables dans leurs états de départ respectifs. L’affirmation universelle sur tous les décagones reste ouverte. Aucun énoncé Lean n’a été figé pour ce cycle.

## Correspondance avec la démonstration v1

J’ai relu la [proposition v1](../../05_PROOFS/DRAFTS/CYC-0071.md), SHA-256 `8b098334177572d252597bdd5daf4c90ac61a59707081d7ef846bd7dcddf3207`. Ses trois premières parties donnent, pour chaque support de la famille de 2 393 et chaque orientation admissible où il est dirigé, un trajet dont le mot final diffère exactement sur ses dix arêtes. L’implication conditionnelle pour un cycle plus long conserve la directivité requise dans chaque état intermédiaire, grâce à la restauration exacte à chaque nœud de la décomposition. La quatrième partie distingue correctement trois quantificateurs. L’impossibilité de deux masques centraux concerne tous les extérieurs de chacun des 375 supports. L’impossibilité d’un trajet d’au plus quatre pas est attestée par un extérieur pour chacun des 2 777 supports sans corde cachée. La distance sept du témoin affiché concerne un couple déterminé. La disjonction des boules de rayon trois exclut chaque chemin de longueur au plus six entre ces deux états, sans conclure à une séparation. J’ai rejoué les [six distances historiques](a_verifier.py), les [2 777 témoins et les boules de rayon trois](b_verifier.py) et retrouvé l’empreinte annoncée de la CNF avec le vérificateur final. La démonstration et la formalisation concordent sur le domaine, la lecture, les deux sens, les mouvements autorisés, l’effet final et les 2 773 supports qui restent à traiter.

## Complément du 29 novembre 2026 · Normalisation de toute la fibre

L’[addendum de normalisation](../../05_PROOFS/DRAFTS/CYC-0071-normalisation.md) a pour SHA-256 `859339b3cd30c1d955d3c89c2a2e1f72a4d0eb8218e15a579ec5797a3d3c7acb`. Il apporte un argument supplémentaire pour les 2 773 supports laissés ouverts par la première démonstration.

J’ai énuméré les cycles simples cachés dans un parcours itératif du graphe, retrouvé les 903 supports, contrôlé la lecture et les quotas de la référence \(P\), puis vérifié en avant les suites de mouvements. Pour chaque garde, toutes les arêtes lues sont prescrites. Les bits alternent à chaque étape et le masque prescrit est exactement l’union des supports traversés. Les effectifs indépendants pour une à cinq étapes sont respectivement 903, 23 894, 18 752, 8 614 et 1 824. Les 53 987 clauses excluant ces gardes, les 1 024 clauses de quotas, la lecture et la clause excluant \(P\) redonnent exactement les 55 013 clauses de la formule livrée, SHA-256 `0c85ba361db2dd4079962da88cc966e2480dc6eb6d6126fa1dc82635e501ce81`. J’ai aussi régénéré cette même empreinte depuis le [catalogue comprimé des marches](descentes.txt.gz) avec le [programme livré](normalisation.py).

Pour toute extension d’une garde de support \(S\), le désaccord avec \(P\) est la somme du mot de désaccord sur \(S\) et du mot de désaccord hors de \(S\). Ces positions sont disjointes et le second mot reste fixe entre le début et la fin de la règle. Chacune des deux composantes du rang (nombre de bits à un, entier désaccord) reçoit donc la même contribution extérieure avant et après. Le test strict de décroissance effectué pour chaque règle sur \(S\) entraîne sa décroissance sur l’état entier. Un retournement individuel peut faire croître le rang à l’intérieur de la suite.

Pour vérifier la couverture indépendamment de l’exécution monolithique, j’ai partitionné la CNF selon le plus grand indice \(e\) où le mot diffère de \(P\). La branche \(e\) ajoute les unités \(x_j=P_j\) pour \(j>e\) et \(x_e=1-P_e\). Ces 256 branches sont disjointes et couvrent exactement la clause \(x\ne P\), y compris la branche contradictoire \(e=0\) en présence de la lecture. Une réfutation RUP pour chacune constitue donc une réfutation par disjonction exhaustive. J’ai utilisé un contrôleur C++ séparé, qui lit la trace du solveur sur un tube. En partant des clauses de la CNF augmentée de ces seules unités, il suppose fausse chaque clause proposée, vérifie dans l’ordre l’existence et l’activité de chaque prémisse indiquée, l’unicité du littéral restant ou la contradiction, puis exige qu’une clause vide ait été démontrée.

**Les 256 branches sont insatisfiables.** CaDiCaL a rendu le code 20 et mon contrôleur a atteint une clause vide dans chacune. Au total, le contrôle a rejoué 7 025 597 ajouts de clauses et 7 160 937 suppressions. Les 1 335 787 562 octets de sortie textuelle ont été traités en flux. La plus grande trace, branche 254, contenait 278 103 352 octets et 1 305 172 ajouts. Le [relevé des 256 branches](normalisation-branches.txt) donne pour chacune son indice, ses ajouts, ses suppressions et ses octets. Son SHA-256 est `890ce5852c7e6e7c6a9a72e2995594b6186cb89be85a108d15531c36dd77636f`.

Pour régénérer chaque branche, reprendre le DIMACS publié, porter le nombre de clauses à \(55\,013+256-e\), conserver ses 55 013 clauses dans leur ordre initial, puis ajouter dans l’ordre \(j=255,254,\ldots,e\) la clause unitaire du bit \(j\). Son littéral est \(j+1\) lorsque \((j\bmod4\in\{0,1\})\mathbin{\mathrm{xor}}(j=e)\) est vrai et \(-(j+1)\) sinon. Le [script de rejeu](normalisation_branches.py) régénère la formule depuis les règles, compile le [contrôleur C++ livré](verifier_rup.cpp), vérifie la clause vide et compare les trois compteurs à la ligne publiée. Il conserve une seule trace temporaire à la fois. Depuis la racine, `python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/normalisation_branches.py 254` rejoue la branche la plus grande. La même commande sans indice rejoue les 256 branches.

La couverture par les gardes entraîne que tout \(x\) vérifiant les quotas et la lecture rejoint \(P\). En effet, tant que \(x\ne P\), appliquer une garde prend au plus cinq mouvements et produit un nouveau mot compatible de rang strictement inférieur. L’ordre sur les états est fini. Pour un cycle simple caché dirigé \(D\), le mot \(y=x\mathbin{\mathrm{xor}}m_D\) inverse une flèche entrante et une sortante sur chaque sommet de \(D\). Les quotas et la lecture sont préservés. On concatène le chemin de \(x\) à \(P\) avec le chemin inverse de \(y\) à \(P\). La réversibilité de chaque retournement garantit la légalité du chemin inverse. Cette conclusion vaut pour les 5 166 décagones, tous les cycles simples cachés plus longs sur ce graphe et toute paire d’états compatibles avec la lecture. Le contrôle porte sur le réseau étiqueté de période quatre.

J’ai aussi rejoué deux trajets avec le catalogue livré. Le témoin de distance sept du §4 de la première démonstration est relié à sa cible en 31 pas par normalisation. Depuis \(P\), le cycle de seize arêtes \((1,79,77,131,129,207,205,242,241,230,229,43,41,54,53,2)\) est retourné exactement par six mouvements. Les chemins sont contrôlés jusqu’à l’égalité finale sur les 256 bits.
