---
aliases:
  - "Roth effectif · À partir de quel dénominateur peut-on exclure les approximations trop précises ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-roth-effectif-sous-espaces.md"
---

# Roth effectif · À partir de quel dénominateur peut-on exclure les approximations trop précises ?

Statut — Veille du 8 décembre 2026. La finitude de Roth est établie. Les seuils de l’archive d’Alpöge restent à démontrer.  
Relevé — 2026-12-12  
Mots-clés — Alpöge, Alpoge, Roth effectif, approximation rationnelle, irrationnel algébrique, dénominateur, exposant deux, fraction, théorème des sous-espaces, formes linéaires, hyperplan de petite hauteur, Ridout, EffectiveRoth, EffectiveSubspace  
Concepts — borne, asymptotique, transfert, verification
Format — 2026-12-12, Codex, confrontation des trois déclarations Lean.

## Questions et réponses

**Une fraction peut-elle approcher une racine algébrique irrationnelle mieux que l’inverse du carré de son dénominateur, et jusqu’où faut-il chercher ?** On fixe un gain strict sur l’exposant deux. Le théorème classique garantit que seul un nombre fini de fractions atteint cette précision. Pour toutes les trouver, on voudrait calculer le dernier dénominateur possible à partir de l’équation et du gain exigé.

**Quelle précision le seuil de Roth effectif d’Alpöge prétend-il garantir ?** Pour une racine réelle d’un polynôme entier irréductible sur les rationnels, il donne une limite explicite au-delà de laquelle aucune fraction n’atteint l’erreur demandée. La limite dépend notamment de la taille des coefficients. Le fichier fournit la formule et laisse la preuve en attente.

**Que gagne-t-on en dimension supérieure en bornant la hauteur des hyperplans exceptionnels ?** Leurs équations ont alors des coefficients de taille contrôlée à un facteur commun près. Pour un corps fixé, cela réduit les directions possibles à une liste finie. Un hyperplan peut encore contenir une infinité de solutions.

## En mots simples

Une excellente approximation isolée peut apparaître très tard. En connaître le nombre maximal ne donne pas sa position. Une formule qui borne le dernier dénominateur permettrait de savoir où interrompre la recherche. Avec plusieurs variables, le même besoin apparaît quand on veut décrire toutes les directions dans lesquelles les exceptions se concentrent.

## Ce que le carnet savait déjà

« Roth approximation » et la question sur une précision meilleure que l’inverse du carré ont fait ressortir la [[3 - Veille OpenAI Math/openai-math-017|famille 017]]. Sa cible concerne $\pi$, un nombre transcendant. L’hypothèse algébrique de Roth exclut cette application. Le rapprochement utile porte sur la différence entre un exposant critique et un seuil calculable.

Pour un irrationnel algébrique réel $\alpha$ et tout $\varepsilon>0$ fixé, il existe seulement un nombre fini de fractions réduites $p/q$, $q>0$, telles que $|\alpha-p/q|<q^{-2-\varepsilon}$. La preuve classique laisse le dernier dénominateur indéterminé. [Roth, 1955, BIB-08315](https://doi.org/10.1112/S0025579300000644) · [Guide de Waterloo, section VI](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Le seuil lu dans la source

Soit $f$ un polynôme entier irréductible sur $\mathbb Q$, de degré $d\ge2$, de norme $L=\sum_i|f_i|$, et $\alpha$ une racine réelle. Pour $n\ge0$ entier, poser $\varepsilon=1/(n+1)$ et

$$
T=2^{\,2^{64}(n+1)^6(\lfloor\log_2(d(n+1))\rfloor+2)^5}.
$$

Pour tous entiers $p,q$ avec $q>0$, `EffectiveRoth.lean`, lignes 12–27, propose
$$
\log q\ge T(1+\log L)\ \Longrightarrow\
|\alpha-p/q|>q^{-2-\varepsilon}.
$$

L’égalité du côté du seuil est incluse. La conclusion est stricte. La fraction peut être non réduite. La cible de Ridout, elle, suppose $p\ne0$ et $p,q$ premiers entre eux. Elle multiplie l’erreur réelle par les normes locales du numérateur et du dénominateur aux premiers d’un ensemble fini, avec son propre seuil. [Archive, EffectiveRoth et EffectiveRidout, lignes 30–36 du second fichier](https://alpo.ge/statements_only.tar.gz)

**Contrôle de taille.** Pour $f=X^2-2$ et $n=0$, le facteur $T$ vaut $2^{243\cdot 2^{64}}$. Il multiplie $1+\log 3$ dans la condition sur $\log q$. Même ce premier exemple rend coûteuse une énumération fondée uniquement sur la formule proposée.

## L’alternative géométrique

Dans `EffectiveSubspace.lean`, lignes 33–40 et 50–75, on fixe un corps de nombres $K$ de degré $d$, une dimension $r\ge2$, une liste de $R$ formes linéaires et un ensemble fini de places finies $S$. À chaque place considérée, y compris les places infinies, les $r$ formes choisies sont indépendantes. Pour un vecteur $x\ne0$, le produit local normalisé doit être au plus $\exp(-(r+\varepsilon)d\,h(x))$, selon les normes du fichier.

Il faut aussi $h(x)>B(1+h(L_{\rm formes})+\log|D_K|+\sum_{v\in S}\log Nv)$ avec $B=$ `singleBound r R d n`. Ici $D_K$ désigne le discriminant, $Nv$ la norme du premier et $h(L_{\rm formes})$ la plus grande hauteur des listes de coefficients précédées de 1. La cible donne alors un vecteur $y\ne0$ tel que
$$
y\cdot x=0,\qquad h(y)\le4^r(r+1)^2(1+h(L_{\rm formes})).
$$
Le vecteur $y$ peut dépendre de $x$. Sa borne est uniforme en $x$. La fonction nommée `affineHeight` prend ici la hauteur logarithmique projective. [Archive, EffectiveSubspace](https://alpo.ge/statements_only.tar.gz)

## Ce qui reste à vérifier

- **Familles** — approximation, transformation
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — géométrie et topologie

Les trois fichiers de l’[[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|inventaire]] terminent leur cible par `sorry`. La formule du seuil et le calcul sur la racine de deux se vérifient indépendamment de la preuve manquante. Pour exploiter le volet géométrique, il faut encore traiter les solutions à l’intérieur des hyperplans retenus.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (précise les seuils proposés pour les dénominateurs et la taille des hyperplans exceptionnels)
- compare : [[3 - Veille OpenAI Math/openai-math-017|Famille 017 · Jusqu’où une fraction peut-elle approcher π ?]] (compare le seuil calculable annoncé pour une racine algébrique et le seuil existentiel du manuscrit sur π)
- compare : [[2 - Constatations du laboratoire/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink|Vojta, Bombieri–Lang et Zilber–Pink · Que peut-on borner lorsqu’une famille entière d’exceptions intervient ?]] (rapproche le problème de décrire les hyperplans exceptionnels de celui de borner les équations des lieux à écarter)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-roth-effectif-sous-espaces.md`](../../../fiches/2026-12-12-alpoge-roth-effectif-sous-espaces.md)
