---
aliases:
  - "Famille 132 · Quand retourner un groupe de bits change le résultat"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-132/README.md"
---

# Famille 132 · Quand retourner un groupe de bits change le résultat

Statut — Appui ciblé à la loi des poids cubiques sur la famille de couplages de CYC-0017.  
Relevé — 2026-11-28  
Mots-clés — sensibilité, sensibilité par blocs, fonction booléenne totale, composition disjointe, couplage, coefficient cubique  
Concepts — borne, comptage, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Combien de groupes disjoints de bits peuvent changer la sortie quand peu de bits y parviennent seuls ?** La construction multiplie les groupes sensibles à l’entrée nulle tout en bornant, à chaque entrée, le nombre de bits sensibles. En augmentant la profondeur, le rapport entre le premier nombre et le carré du maximum du second dépasse toute constante fixée.

**Quelles disjonctions exige la définition de la sensibilité par blocs ?** Les blocs sont non vides et deux à deux disjoints. Inverser chaque bloc entier depuis la même affectation doit changer la sortie.

**Comment lire le poids cubique d’un profil par la sensibilité d’une dérivée booléenne ?** Prendre le XOR des quatre restrictions aux deux pivots. Pour la fonction h obtenue, un coefficient du profil vaut h(0) XOR h(eᵢ). À une origine translatée, le poids compte les coordonnées sensibles en ce point.

## En mots simples

On part toujours du même mot et on essaie de changer la réponse. On peut retourner un seul bit ou retourner ensemble plusieurs bits. Pour compter les groupes, on exige qu’aucun bit ne serve dans deux groupes. En assemblant plusieurs étages, on fait croître le nombre de groupes efficaces plus vite que le carré du nombre maximal de bits efficaces isolément.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Imposer entre les rangées de prédicats des contraintes orientées, puis composer sur des entrées disjointes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Un tournoi règle les contraintes entre rangées aux étages successifs. — ancrage : « Aux niveaux suivants, des rangées de sous-fonctions s’imposent mutuellement des conditions selon un tournoi orienté. »
- **Hypothèse qui rend l’outil applicable** — Pour amplifier la séparation à l’origine, la fonction intérieure doit y valoir zéro et les copies doivent porter sur des entrées disjointes. — ancrage : « Pour composer des copies sur des entrées disjointes, le lemme 4.2 majore la sensibilité par le produit des sensibilités. Quand la fonction intérieure vaut zéro à l’origine, les produits cartésiens de blocs sensibles donnent aussi un minorant multiplicatif à l’origine. »
- **Forme d’obstacle levé** — Il fallait dépasser tout multiple fixé du carré de la sensibilité maximale. — ancrage : « Pour **tout** réel $C>0$, il existe un entier $n$ et une fonction booléenne totale non constante sur $n$ bits telle que $bs(f)>C\,s(f)^2$. »
- **Ce que l’outil ne donne pas** — La séparation entre maxima ne détermine pas les fréquences dans la boule du laboratoire.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Deux façons de faire changer la sortie

Fixons une entrée $x$ d’une fonction booléenne $f$ définie sur tous les mots de $n$ bits. La **sensibilité** $s(f,x)$ compte les bits dont l’inversion, à elle seule, change la sortie. La **sensibilité par blocs** $bs(f,x)$ compte le plus grand nombre de groupes non vides, disjoints deux à deux, dont chacun change la sortie si l’on inverse tous ses bits. Chaque essai repart du même $x$. Pour la porte ET à l’entrée $00$, aucun bit seul ne suffit, tandis que le groupe des deux bits fait passer la sortie à 1. On a donc $s(\mathrm{ET},00)=0$ et $bs(\mathrm{ET},00)=1$. Les grandeurs globales $s(f)$ et $bs(f)$ prennent chacune le maximum sur toutes les entrées. [M1, p. 1, définitions]

## Le résultat du manuscrit

Pour **tout** réel $C>0$, il existe un entier $n$ et une fonction booléenne totale non constante sur $n$ bits telle que $bs(f)>C\,s(f)^2$. La borne polynomiale $bs(f)\le s(f)^4$, rappelée dans l’introduction, reste compatible avec ce résultat. M1 est l’unique manuscrit de la famille. [M1, p. 2, théorème 1.1] [Prépublication d’OpenAI, 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/paper.pdf)

La construction part de boules de Hamming de rayons entiers successifs. À ce premier niveau, inverser un bit ne peut franchir deux rayons à la fois. Aux niveaux suivants, des rangées de sous-fonctions s’imposent mutuellement des conditions selon un tournoi orienté. La preuve compte séparément les inversions qui font basculer un prédicat et celles qui en font basculer deux ensemble. Cela borne la sensibilité à toute entrée. En parallèle, à l’entrée nulle, les auteurs construisent des blocs sensibles disjoints en recopiant un même bloc dans tous les enfants d’une rangée. [M1, p. 3–5, lemmes 2.1–2.3 et figure 1, p. 5–7, proposition 3.1]

Pour chaque profondeur entière $d\ge1$, prendre un entier $M\ge9^{d+1}$, $L=d+2$, $k=2M^2+1$ et $r=\lceil\sqrt M\rceil$. Un OU de $M$ copies disjointes définit $f$ sur $n=LM^2(kr)^d$ bits. Les deux estimations donnent

$$
s(f)\le 2LM^{d+1},\qquad bs(f,0)\ge M^2 k^d,\qquad
\frac{bs(f,0)}{s(f)^2}\ge \frac{2^d}{4(d+2)^2}.
$$

À $d=9$, le dernier minorant vaut $512/484=128/121>1$. Pour composer des copies sur des entrées disjointes, le lemme 4.2 majore la sensibilité par le produit des sensibilités. Quand la fonction intérieure vaut zéro à l’origine, les produits cartésiens de blocs sensibles donnent aussi un minorant multiplicatif à l’origine. En itérant une même fonction de départ, les auteurs obtiennent un **exposant fixe** $\alpha>2$ et, pour chaque $m\ge1$, une fonction $F_m$ sur $n^m$ bits telle que $bs(F_m,0)\ge s(F_m)^\alpha$ et $bs(F_m,0)\to\infty$. [M1, p. 8–9, équations (7)–(10) et lemme 4.2, p. 10, corollaire 4.3]

## Ce que le cycle 17 peut reprendre

**Fait du laboratoire.** À partir d’une fonction $F$ sur $n$ bits, les agents forment $h(z)=\bigoplus_{u,v\in\{0,1\}}F(u,v,z)$, où $z$ contient les $\ell=n-2$ autres bits. Le coefficient cubique de $x_1x_2z_i$ est $h(0)\oplus h(e_i)$. Après translation de l’origine en $t$, ce coefficient vaut 1 exactement lorsque le bit $i$ est sensible pour $h$ en $t$. Le poids $J$, nombre de coefficients valant 1, se lit donc par une sensibilité locale. Le cycle construit une sous-famille où $h$ est, à translation et constante près, un XOR de produits sur des paires disjointes, avec un terme linéaire facultatif sur le bit isolé en dimension impaire. [Démonstration de CYC-0017, §§ 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Transfert du lemme.** La preuve du lemme 4.2 donne une égalité à chaque entrée. Pour compter les bits sensibles d’une composition disjointe, on additionne les sensibilités locales des enfants dont la sortie fait basculer la fonction extérieure. Pour un XOR, tous les enfants comptent. Pour le produit $ab$, retourner $a$ change le résultat si $b=1$, et retourner $b$ le change si $a=1$. Ainsi chaque paire fournit le vecteur $(b,a)$ de bits sensibles. Sur un couplage parfait, le vecteur complet est une permutation des bits de l’origine. À origine uniforme, son poids suit donc exactement la loi binomiale $\mathrm{Bin}(\ell,1/2)$. En dimension impaire, le bit sensible isolé est le coefficient du terme linéaire. Les deux choix de ce coefficient figurent à multiplicité égale dans la famille du cycle. C’est ce choix qui complète la loi binomiale dans cette dimension. [M1, p. 9, preuve du lemme 4.2] [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Fiche du cycle, effectifs par poids]]

**Contrôle et limite.** J’ai énuméré les origines et retourné chaque bit séparément pour un XOR de deux produits sur quatre bits. Sur les 16 origines, les nombres donnant respectivement $J=0,1,2,3,4$ sont $1,4,6,4,1$. Le même test à une et trois paires retrouve aussi les coefficients binomiaux. Étendre cette conclusion à la boule entière demanderait de connaître les fréquences des autres fonctions. À $n=m=4$, le rapport expérimental du laboratoire donne déjà les effectifs $5\,080,6\,560,1\,984$ pour les trois poids possibles dans toute la boule. La séparation de M1 porte sur les maxima de fonctions construites et ne donne aucune fréquence dans cette population. [Expérience de CYC-0017](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Verdict.** L’identité locale de composition redonne la loi du poids cubique sur les couplages de CYC-0017. La fréquence des collisions dans la boule entière au budget demandé, puis le passage à P contre NP, restent ouverts. [Énoncé et seuil du cycle](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

**Portée de la vérification.** Lecture du texte paginé des onze pages et contrôle sur les images des pages 1 à 10, avec relecture des quantificateurs, des exposants et de la condition à l’origine. Le calcul fini ci-dessus et la fraction $128/121$ ont été reproduits pour cette fiche. L’index officiel associe la déclaration Lean de séparation quantitative au fichier `OAI/Combinatorics/Sensitivity/Separation.lean`. La vérification ici porte sur l’entrée de l’index. Je n’ai ni compilé le développement ni contrôlé un journal de compilation tiers. Cette lecture par un seul agent laisse l’audit indépendant ouvert. [Index Lean et déclaration OAI.Paper320.quantitative_separation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 10–11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-superquadratic-separation-between-sensitivity-and-block-sensitivity-September-25-2026/paper.pdf#page=10).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Meiburg, *Block Sensitivity can exceed Spectral Sensitivity Squared* | 2026 | M1, p. 2–3. Les rangées indexées par un tournoi et la coordonnée bloquante par arête sont reprises pour des prédicats emboîtés. | à verser |
| Andris Ambainis et Xiaoming Sun, *New separation between s(f) and bs(f)* | 2011 | M1, p. 3 et 8. Un OU sur des copies disjointes équilibre les sensibilités aux deux valeurs. | à verser |
| Andris Ambainis et Krišjānis Prūsis, *A tight lower bound on certificate complexity in terms of block sensitivity and sensitivity* | 2014 | M1, p. 3. Le principe d’itération explique comment un exemple dépassant le carré entraîne un exposant fixe supérieur à deux. | à verser |
| Avishay Tal, *Properties and applications of Boolean function composition* | 2013 | M1, p. 3 et 9. La composition amplifie la séparation. Le lemme 4.2 redémontre les deux inégalités nécessaires. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-132/README.md`](../../../fiches/openai-math-132/README.md)
