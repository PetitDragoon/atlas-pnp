# État des travaux utilisables par le laboratoire

**Revue arrêtée au 27 novembre 2026.** La piste de comptage dispose d’une comparaison théorique immédiate. Pour une formule mêlant clauses et XOR, de Colnet, Szeider et Zhang donnent un coût exponentiel en la largeur de la décomposition d’incidence fournie et linéaire en la taille du graphe à largeur fixée. Tout gain revendiqué devra préciser l’encodage et le coût de production de sa propre décomposition. [Article IJCAI 2024, corollaire 25](https://ijcai.org/proceedings/2024/367) · [Fiche de comparaison](../../fiches/19-comptage-structure.md)

## Du calcul plus rapide aux bornes inférieures

Le théorème publié de Williams donne un exemple de passage rigoureux d’un algorithme pour la satisfiabilité de circuits à une borne inférieure. Il sépare NEXP d’une classe de circuits à profondeur constante. La magnification de la dureté fournit une autre implication démontrée, où la difficulté requise pour Gap-MCSP reste une hypothèse à établir. Ces deux méthodes indiquent exactement quelle classe, quels paramètres et quel type de circuits un nouvel argument aurait à traiter. [Williams](../../fiches/06-williams.md) · [Magnification](../../fiches/07-magnification.md)

Les prépublications d’octobre 2026 annoncent un comptage de k-SAT en temps sous-exponentiel pour chaque largeur k fixée. La notice de formalisation distingue l’exposant contrôlé en Lean de celui, plus fin, établi dans le manuscrit. Le corollaire sur les circuits de E^NP utilise un gain quantitatif en densité bornée. Les manuscrits de novembre sur VP et VNP concernent les polynômes formels. Le coût d’un algorithme booléen de décision demeure une cible distincte. [Comptage de SAT](../../fiches/11-sat-sous-exponentiel.md) · [Transfert quantitatif](../../fiches/08-comptage-bornes.md) · [Modèle arithmétique](../../fiches/12-vp-vnp.md)

## Comment l’IA intervient

La recherche de graphes de Ramsey illustre un usage facilement contrôlable d’une proposition produite par IA. Le graphe explicite est le témoin à vérifier. En complexité des preuves, Braun fournit une formalisation annoncée d’un résultat sur la résolution avec parités, dont une autre équipe prolonge les idées à des systèmes de profondeur fixée. L’audit public de la preuve de Riemann montre l’intérêt de comparer le type formel du théorème à un énoncé indépendant. Ces travaux donnent au labo trois opérations distinctes à reproduire : générer, attaquer et vérifier. [Ramsey et autres exemples](../../fiches/13-decouverte-ia.md) · [Parités et systèmes de preuve](../../fiches/10-parites.md) · [Audit du théorème formel](../../fiches/18-audit-formel.md)

Le [répertoire des publications](PAPERS_INDEX.md) situe les travaux mobilisés dans les 19 fiches. Le [registre des théorèmes](KNOWN_THEOREMS.md) donne les hypothèses qui importent pour les réutiliser.

## Lectures complémentaires du 28 novembre 2026

La [comparaison avec les 375 familles d’openai/math](openai-math/README.md) rattache les prépublications aux expériences du laboratoire. Pour partir d’une conclusion locale, consulter les [lectures classées par cycle](openai-math/PAR-CYCLE.md).
