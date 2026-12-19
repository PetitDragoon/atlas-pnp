# Jeux à gain moyen et critère de parité

Comment déterminer les sommets gagnants lorsque les récompenses positives ou négatives sont codées en binaire ?

## Résultats des auteurs

Dans un jeu stochastique fini à tours alternés, à récompenses entières et probabilités rationnelles, un algorithme déterministe sélectionne exactement les sommets dont la valeur est positive ou nulle. Le critère est l’espérance de la limite inférieure des gains moyens. Le coût en bits est quasipolynomial en la longueur binaire de l’entrée. [Turn-Based Stochastic Mean-Payoff Games in Deterministic Quasipolynomial Time, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Turn-Based-Stochastic-Mean-Payoff-Games-in-Deterministic-Quasipolynomial-Time-October-5-2026/stochastic-mean-payoff-games.pdf#page=1)

La deuxième construction détermine en temps quasipolynomial les sommets depuis lesquels un joueur peut imposer simultanément le critère de parité et un gain moyen inférieur-limite au moins nul. La borne accepte des priorités et des récompenses codées en binaire. [Mean-payoff parity games in quasipolynomial time, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Mean-payoff-parity-games-in-quasipolynomial-time-October-5-2026/mean-payoff-parity.pdf#page=1)

Pour le jeu à gain moyen déterministe, les auteurs donnent les sommets gagnants au seuil zéro. Une réduction retrouve les valeurs rationnelles exactes et les stratégies positionnelles optimales avec la même borne quasipolynomiale. [Deterministic quasipolynomial-time mean-payoff games, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf#page=1)

Une variante aléatoire obtient simultanément les régions gagnantes avec une probabilité d’au moins 7/8. Un contrôle polynomial des stratégies permet de répéter en cas d’échec et d’obtenir un résultat toujours correct en temps quasipolynomial espéré. [Randomized quasipolynomial-time mean-payoff games, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Randomized-quasipolynomial-time-mean-payoff-games-September-25-2026/paper.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
