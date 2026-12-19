---
aliases:
  - "Veille OpenAI 383 · Comment calculer la meilleure constante d’abc et cerner les exceptions ?"
origine: "laboratoire"
releve: "2026-12-13"
source: "fiches/2026-12-13-veille-openai-383-abc-effectif-et-exceptions.md"
---

# Veille OpenAI 383 · Comment calculer la meilleure constante d’abc et cerner les exceptions ?

Statut — Trois prépublications du 11 décembre 2026 diffusées le 12. Lecture des notices, de l’introduction d’abc, des énoncés sur la constante et du compte rendu de vérification. Pas de recompilation locale.  
Relevé — 2026-12-13  
Mots-clés — OpenAI Math, famille 383, abc effectif, radical, constante optimale, seuil de recherche, hauteur logarithmique, Vojta tronqué, Bombieri–Lang fort, Zilber–Pink effectif, exceptions, variétés de Shimura mixtes, Alpöge, MinimalFourTermException  
Concepts — uniforme, borne, transfert, verification  
Format — 2026-12-13, Codex, comparaison des hypothèses et des constantes.

## Questions et réponses

**Savoir que seules quelques plages de tailles contiennent des exceptions suffit-il pour arrêter la recherche ?** Même une seule plage pourrait commencer arbitrairement loin. Une borne sur la dernière taille possible permet de passer à une recherche finie.

**Comment obtenir le meilleur multiplicateur de l’inégalité abc pour un exposant rationnel ?** Au-delà d’un seuil calculable, le rapport à maximiser est strictement inférieur à celui d’un triplet connu. Sous le seuil, élever les rapports à une même puissance entière permet de comparer exactement des rationnels.

**L’échec signalé par le comparateur Lean touche-t-il l’inégalité abc ordinaire ?** Les contrôles publiés passent pour les entiers, la version effective et la cible en dimension supérieure. La différence signalée concerne un autre fichier sur les exceptions à quatre termes.

## En mots simples

On cherche le record parmi une infinité de candidats. Un candidat très simple fournit un score à battre. Si tout candidat suffisamment grand fait strictement moins bien, on peut s’arrêter à la taille indiquée. La durée d’une telle recherche peut rester immense.

## Deux arguments à distinguer

[The abc conjecture](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/README.md) traite $a,b>0$ premiers entre eux, $a+b=c$. Écrire $R=\operatorname{rad}(abc)$ pour le produit des premiers distincts. La preuve directe borne le nombre d’intervalles dyadiques de hauteur logarithmique où se trouvent des exceptions. La preuve effective recourt à l’inégalité de Vojta tronquée sur la droite marquée en $0,1,\infty$. [Énoncé et distinction des deux arguments](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L119-L158).

Dans la preuve directe, une position spéciale est insérée dans un produit de $m$ facteurs. Le choix de sa position est enregistré en un seul site. L’extraction simultanée par une application linéaire locale évite de payer un terme en $\log m$ qui absorberait le gain. Le texte utilise explicitement la comparaison adélique de la [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|famille 382]]. [Description de l’empilement](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L589-L651).

## Comparaison des trois bornes sur les entiers

- **Manuscrit.** Avec $T_0(t)=t$, $T_{j+1}(t)=2^{T_j(t)}$, et $N=1+\lceil1/\varepsilon\rceil$, l’énoncé donne $c\le\max(T_6(10^{15}N),R^{1+\varepsilon})$.
- **Cible Lean d’OpenAI.** Poser $\eta=\varepsilon/(1+2\varepsilon)$, $w=2^{\lceil64000/\eta\rceil}$, $d=2^{w^{50}}$, $h=2^{d^3}$ et $B=3^h$. Le multiplicateur $B$ est admissible. Dès $c\ge B$, le rapport $c/R^{1+\varepsilon}$ est strictement inférieur à celui de $(1,1,2)$, soit $2^{-\varepsilon}$. Pour $\varepsilon=p/q>0$, les maximisateurs peuvent être énumérés par fonctions primitives récursives. Comparer $c^q/R^{p+q}$ suffit. [Définitions et six cibles](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveABC.lean#L16-L106).
- **Archive d’Alpöge.** À $\varepsilon=1/(n+1)$, la [[2 - Constatations du laboratoire/2026-12-12-alpoge-abc-szpiro-radical|cible du 8 décembre]] demande $T_3(12n+90)$ comme multiplicateur. Ici $\eta=1/(n+3)$ et $w=2^{64000(n+3)}$. Donc $d>T_2(12n+90)$ et $h>T_3(12n+90)$. La seule majoration par $B$ laisse ouverte la constante plus petite. Calculer théoriquement l’optimum pour chaque exposant rationnel ne prouve aucune comparaison uniforme de ces optima avec la tour annoncée.

## Exceptions géométriques

[Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/README.md) traite les points de degré borné avec comptage tronqué. L’algorithme prend une présentation finie et fournit un fermé propre et une constante additive. La notice distingue la finitude sur les corps de type fini du majorant uniforme en fonction du seul genre et du corps pour les courbes.

[Effective Zilber–Pink for mixed Shimura varieties](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/README.md) fixe une immersion d’une variété de Shimura mixte complexe. La borne récursive porte sur la somme des degrés des sous-variétés optimales en fonction du degré de l’entrée irréductible. Le listage demande des données algébriques supplémentaires. Pour rapprocher ce résultat des [[2 - Constatations du laboratoire/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink|bornes d’Alpöge]], il faut encore traduire les encodages et les mesures de taille.

## Ce qui reste à vérifier

- **Familles** — décomposition, logique
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — géométrie et topologie, logique et preuve

La [notice de portée 383](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md) donne huit fichiers distincts. Le [rapport de Sutherland](https://math.mit.edu/~drew/abc/) du 12 décembre à 21 h 39 UTC en examine quatre. Les contrôles passent pour ClassicalABC, EffectiveABC et SharpHigherABC. Deux comparateurs refusent MinimalFourTermException sur le terme de preuve d’une instance auxiliaire. Les propositions de cette instance concordent à un nom de variable liée près. Ce rapport ne conclut ni à la fausseté du théorème ni au succès de tous les contrôles.

## Ce que le carnet savait déjà

« abc radical » plaçait la fiche abc et Szpiro en tête. Par le sens, « Comment contrôler la hauteur des solutions par les seuls nombres premiers qui y apparaissent ? » donnait la famille 308 puis la même fiche abc. Elle établit le comptage des premiers sur la droite marquée. L’élément nouveau pour cette lecture est le critère explicite d’arrêt qui conserve tous les maximisateurs.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs]] (utilise dans l’argument direct la comparaison adélique des tenseurs pour traiter simultanément les positions d’une contribution dans)
- compare : [[2 - Constatations du laboratoire/2026-12-12-alpoge-abc-szpiro-radical|abc et Szpiro · Jusqu’où les facteurs premiers distincts contrôlent-ils la taille d’une somme ?]] (compare pour le même exposant le seuil calculable et la constante demandée par)
- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink|Vojta, Bombieri–Lang et Zilber–Pink · Que peut-on borner lorsqu’une famille entière d’exceptions intervient ?]] (précise quelles mesures de complexité du lieu exceptionnel doivent être traduites pour confronter les résultats à)
- éclaire : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (illustre la différence entre le contrôle des dépendances formelles et la comparaison de la cible dans)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-13-veille-openai-383-abc-effectif-et-exceptions.md`](../../../fiches/2026-12-13-veille-openai-383-abc-effectif-et-exceptions.md)
