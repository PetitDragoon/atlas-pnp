# Énoncé de P contre NP

Le problème est ouvert au 27 novembre 2026. La question porte sur les langages de mots binaires. Tout langage qui admet des témoins de longueur polynomiale, vérifiables en temps polynomial, admet-il un algorithme déterministe qui le décide en temps polynomial ? [Statut officiel du Clay Mathematics Institute](https://www.claymath.org/millennium/p-vs-np/) · [Stephen Cook, *The P versus NP Problem*, p. 87 et suivantes](https://www.claymath.org/library/monographs/MPPc.pdf)

## Cible pour un algorithme

Le langage 3-SAT contient les encodages de formules booléennes satisfiables dont chaque clause a au plus trois littéraux. La NP-complétude de 3-SAT permet de viser l’énoncé suivant. Il existe une seule machine déterministe M et un polynôme p tels que, pour **tout** mot binaire x, M termine en au plus p(|x|) étapes et accepte exactement les encodages appartenant au langage. Une entrée mal formée est rejetée. L’algorithme doit aussi terminer sur chaque formule insatisfiable. Le traitement des noms de variables, la lecture de l’entrée et la construction des données intermédiaires entrent dans ce temps. [Définitions](DEFINITIONS.md) · [Réduction et uniformité](../../fiches/01-probleme.md)

## Cible pour une séparation

Il suffit de construire un langage de NP et de prouver qu’il échappe à tout décideur déterministe polynomial. Une borne superpolynomiale sur la taille des circuits booléens généraux pour ce même langage suffirait, puisque P ⊆ P/poly. Une borne en résolution, en profondeur fixée, ou dans un modèle arithmétique, appelle un théorème de transfert avant de conclure à cette séparation. [Circuits booléens](../../fiches/05-circuits.md) · [Complexité des preuves](../../fiches/09-complexite-preuves.md)

## Cible expérimentale du laboratoire

Sur des entrées mêlant clauses et parités, déterminer si un découpage constructible permet de compter exactement les solutions avec une borne de coût utile sur une famille définie. Le premier certificat attendu comprend une preuve de correction, une borne de construction, une comparaison dans le même modèle et le domaine précis des entrées. Le cas où toute 3-CNF serait couverte avec coût polynomial demanderait une démonstration supplémentaire. [Carte des dépendances](RESEARCH_MAP.md)
