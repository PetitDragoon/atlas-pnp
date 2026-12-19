---
aliases:
  - "abc et Szpiro · Jusqu’où les facteurs premiers distincts contrôlent-ils la taille d’une somme ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-abc-szpiro-radical.md"
---

# abc et Szpiro · Jusqu’où les facteurs premiers distincts contrôlent-ils la taille d’une somme ?

Statut — Veille du 8 décembre 2026. La réduction aux unités pour un ensemble fixé de premiers est vérifiable. Les inégalités uniformes de l’archive d’Alpöge sont annoncées, avec preuves en attente.  
Relevé — 2026-12-12  
Mots-clés — Alpöge, Alpoge, conjecture abc, Szpiro, somme de deux entiers premiers entre eux, radical, facteurs premiers distincts, multiplicité, S-unités, discriminant minimal, conducteur, courbe elliptique, hauteur, AbcInequalityRationals  
Concepts — uniforme, borne, transfert, verification
Format — 2026-12-12, Codex, vérification des formules et du changement de variables.

## Questions et réponses

**Peut-on borner la taille de trois entiers liés par une addition si l’on sait quels nombres premiers les divisent, en ignorant leurs exposants ?** Pour deux termes positifs premiers entre eux, fixer la liste des premiers autorisés ramène la question à une équation en unités. La conjecture abc demande une estimation valable quand la liste varie, en fonction du produit des premiers distincts.

**Quelle borne la version rationnelle d’abc annoncée par Alpöge propose-t-elle ?** Pour chaque précision de la forme $1/(n+1)$, elle fixe une constante avant de choisir les entiers. Elle majore leur somme par cette constante multipliée par le radical du produit élevé à la puissance $1+1/(n+1)$. Le fichier Lean contient la formule avec une preuve en attente.

**Pourquoi la minimalité de l’équation intervient-elle dans la cible de Szpiro ?** Changer les coordonnées d’une même courbe elliptique peut augmenter le discriminant de son équation tout en conservant le conducteur de la courbe. Il faut donc préciser quel modèle fournit la quantité à majorer.

## En mots simples

Un entier peut être très grand tout en ayant peu de facteurs premiers différents. En additionnant deux entiers sans facteur commun, on impose aussi une contrainte aux facteurs de leur somme. Une première question fixe la liste des nombres premiers disponibles. Une seconde exige une même règle de calcul pour toutes les listes.

## Ce que le carnet savait déjà

« abc Szpiro » ramenait l’[[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|inventaire des annonces]]. Sur la question du contrôle d’une somme par les facteurs premiers distincts, il apparaissait en sixième position. La [[3 - Veille OpenAI Math/openai-math-011|famille 011]], classée première, étudie les facteurs du prédécesseur d’un nombre premier. L’équation à deux termes variables exige un autre point de départ.

## Le passage aux unités, vérifiable dès maintenant

Soient $a,b>0$ premiers entre eux et $c=a+b$. Les trois entiers sont alors deux à deux premiers entre eux. Fixons un ensemble fini $S$ de nombres premiers contenant tous ceux de $abc$. Alors $x=a/c$ et $y=b/c$ sont des unités de $\mathbb Z[1/p:p\in S]$ et $x+y=1$. Réciproquement, deux unités positives de somme un donnent, après mise au même dénominateur puis division par le facteur commun, un unique triplet primitif. En effet, si $x=a/c$ est réduit, $1-x=(c-a)/c$ est déjà réduit. Les facteurs des deux numérateurs et du dénominateur appartiennent donc à $S$.

À $S$ fixé, on dispose de résultats effectifs sur les solutions de cette équation. Ils dépendent des paramètres de l’anneau choisi. Pour obtenir la cible abc, il faudrait contrôler cette dépendance par la puissance prescrite du radical avec une constante uniforme quand $S$ varie. [Evertse et Győry, 2013, résumé et portée du théorème](https://arxiv.org/abs/1107.5756)

## Ce que l’archive quantifie

**Sur les entiers.** Écrire $\operatorname{rad}(m)=\prod_{p\mid m}p$, chaque premier compté une fois. Pour tout entier $n\ge0$, la proposition `AbcInequality` demande, simultanément pour tous les triplets précédents,
$$
c\le 2^{2^{2^{12n+90}}}\operatorname{rad}(abc)^{1+1/(n+1)}.
$$
La condition de coprimalité est indispensable. Par exemple, multiplier les trois termes de $1+1=2$ par des puissances de deux fait croître la somme à radical constant. [AbcInequalityRationals, lignes 15–18 et 28–40](https://alpo.ge/statements_only.tar.gz)

**Sur un corps de nombres.** Pour $x\ne0,1$ dans un corps $F$ de degré $d$, la variante `SharpInequalityAt` porte sur la hauteur logarithmique absolue. Le terme multiplié par $1+\varepsilon$ est la somme du radical logarithmique et de $\log|D_F|/d$. Une constante additive dépend de $d$ et de la précision. Le fichier relatif traite séparément le degré de l’extension et le corps de base. [AbcInequalityFields, lignes 17–21 et 45–58, et AbcInequalityRelative, lignes 25–36](https://alpo.ge/statements_only.tar.gz)

**Pour une courbe elliptique sur les rationnels.** Le volet `OverRationals` exige une équation entière globalement minimale et un discriminant $\Delta\ne0$. Pour son conducteur $N$, avec $\varepsilon=1/(n+6)$ et $K$ la constante entière du fichier à l’indice $n+5$, il pose $B=6(K(36N)^{1+\varepsilon})^{1/(2(1-5\varepsilon))}$ et demande
$$
\max(|c_4|^3,c_6^2,1728|\Delta|)\le B^{12}.
$$
La version renforcée ajoute des bornes sur la hauteur de Faltings et le produit des nombres de Tamagawa. [SzpiroConjecture, lignes 31–33 et 170–193, et SzpiroConjectureSharp, lignes 242–253](https://alpo.ge/statements_only.tar.gz) · [Guide de Waterloo, section V](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Une identité qui relie radical et exception géométrique

Pour $x=a/c$, les premiers où $x$ ou $x-1$ a une valuation non nulle sont exactement les diviseurs premiers de $abc$. En effet $x-1=-b/c$, et la coprimalité évite les simplifications. Sur la droite projective, le point de coordonnées $[a:c]$ se réduit à $0$, $1$ ou $\infty$ précisément aux premiers divisant respectivement $a$, $b$ ou $c$. Additionner une fois le logarithme de chacun donne $\log\operatorname{rad}(abc)$. Pour $1+8=9$, on obtient $\log 2+\log 3=\log 6$.

**Contrôle fini.** Pour chacun des 3 043 couples $1\le a<c\le100$ avec $\gcd(a,c)=1$, on a posé $b=c-a$ et comparé les diviseurs premiers de $a,b,c$ aux premiers où le point se réduit à $0,1,\infty$. Les ensembles coïncident dans tous les cas et les fractions $a/c,b/c$ ont bien le même dénominateur réduit.

Cette identité illustre le comptage tronqué de la [[2 - Constatations du laboratoire/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink|fiche Vojta]]. Pour retrouver la constante exacte d’abc par ce chemin, il faudrait encore contrôler les hauteurs, le terme d’erreur et les points écartés par le fermé exceptionnel.

## Ce qui reste à vérifier

- **Familles** — transformation, logique
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — géométrie et topologie

Les cinq déclarations finales contrôlées portent `sorry`. La traduction en unités et l’identité de radical se déduisent directement de la coprimalité. La puissance uniforme et les constantes affichées restent à justifier sur les preuves.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (précise les quantificateurs de la borne sur le radical et les hypothèses de minimalité du modèle elliptique)
- éclaire : [[2 - Constatations du laboratoire/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink|Vojta, Bombieri–Lang et Zilber–Pink · Que peut-on borner lorsqu’une famille entière d’exceptions intervient ?]] (illustre le comptage tronqué sur la droite projective par une identité qui retrouve le radical du produit de trois entiers)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-abc-szpiro-radical.md`](../../../fiches/2026-12-12-alpoge-abc-szpiro-radical.md)
