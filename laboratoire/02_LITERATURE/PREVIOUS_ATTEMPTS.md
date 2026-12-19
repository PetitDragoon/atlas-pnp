# Arguments déjà mis à l’épreuve

Ces contre-exemples appartiennent au carnet de départ. Leur portée est indiquée pour qu’une équipe puisse reprendre une variante en changeant explicitement l’hypothèse mise en défaut.

| Proposition examinée | Témoin et objection | Question qui subsiste |
|---|---|---|
| Un grand rang à une coupe de la table suffit à établir une difficulté générale. | Pour p égalités indépendantes entre paires de bits, regrouper les premières coordonnées donne un rang 2ᵖ. Entrelacer les paires donne un rang maximal de 2. La vérification prend p comparaisons. [Calcul et preuve](../../fiches/15-controles-representation.md) | Dans quel modèle de représentation et pour quel ensemble d’ordres ce rang borne-t-il le coût ? |
| Prendre le minimum sur les coupes en deux moitiés égales répare le critère. | Des systèmes de parités ont un rang exponentiel à chacune de ces coupes. Le compte reste calculable par Gauss en temps polynomial. La preuve d’existence et les vérifications finies sont distinctes. [Preuve et résultats](../../fiches/16-coupures-affines.md) | Quel travail supplémentaire le mélange de contraintes non linéaires impose-t-il ? |
| Des conditions indépendantes deux à deux peuvent être toutes multipliées pour compter. | Pour des mots de trois bits U, V et W=U⊕V, chaque paire de conditions « bloc non nul » accepte 49 des 64 entrées. Les trois en acceptent ensemble 42. [Données et justification](../../fiches/17-clauses-mixtes.md) | Quelles formes communes faut-il conserver lors d’un regroupement successif ? |
| Une petite représentation finale garantit de petits intermédiaires. | Certaines compilations ascendantes de CNF insatisfiables engendrent des objets exponentiels avant d’atteindre la fonction constante zéro. L’article précise les opérations de compilation permises. [De Colnet et Mengel, AAAI 2022](https://cdn.aaai.org/ojs/20496/20496-13-24509-1-2-20220628.pdf) | Pour la méthode proposée, quelle borne contrôle **chaque** résultat intermédiaire ? |

Dans le cas de deux événements qui se recouvrent, l’addition directe de leurs cardinalités compte deux fois l’intersection. Une liste réduite à un élément satisfaisant les deux prédicats donne 2 pour la somme simple et 1 pour l’union. Ce témoin fournit un contrôle négatif pour le lemme d’inclusion-exclusion. [Identité de référence](KNOWN_THEOREMS.md)
