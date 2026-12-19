---
aliases:
  - "Famille 025 · Combien de fractions unitaires faut-il pour écrire un rationnel ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-025/README.md"
---

# Famille 025 · Combien de fractions unitaires faut-il pour écrire un rationnel ?

Statut — Borne arithmétique uniforme. Aucun appui établi pour décider la coïncidence du cycle 18.  
Relevé — 2026-11-28  
Mots-clés — fractions égyptiennes, conjecture d’Erdős, dénominateur prescrit, densité, lampes équilibrées  
Concepts — borne, comptage, asymptotique, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment écrire chaque fraction de dénominateur fixé avec peu d’inverses d’entiers distincts, même pour le numérateur le plus difficile ?** Sur un dénominateur auxiliaire commun, la construction laisse au plus $X/8$ numérateurs sans écriture courte parmi les entiers de 1 à $\lfloor X\rfloor$. Après changement d’échelle, il reste assez de décompositions du numérateur en deux termes pour que chacun admette une telle écriture.

**Combien de fractions égyptiennes peuvent être nécessaires à dénominateur de départ b fixé ?** Le maximum en a du nombre minimal de termes à dénominateurs distincts pour a/b est d’ordre log log b. La taille des dénominateurs de sortie reste libre.

**Quelle limite du double comptage apparaît sur deux lampes équilibrées ?** Chacun des deux ensembles d’extinction peut occuper huit états sur seize. Leur union peut alors contenir les seize états, et aucune coïncidence d’allumage n’est garantie.

## En mots simples

Certains numérateurs admettent facilement une somme courte, mais il faut couvrir chacun d’eux. On prépare des écritures courtes pour une grande partie des entiers dans un même intervalle. On coupe ensuite l’entier visé en deux de toutes les manières possibles. Les entiers laissés de côté sont trop peu nombreux pour gâcher chaque paire. On peut donc réunir deux écritures courtes puis rendre leurs dénominateurs distincts.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Construire sur un dénominateur commun une famille dense de sommes courtes. — ancrage : « La preuve construit un ensemble $G$ de numérateurs qui admettent une somme courte sur un même dénominateur auxiliaire. »
- **Hypothèse qui rend l’outil applicable** — Le nombre de décompositions autorisées dépasse celui que les exceptions peuvent éliminer. — ancrage : « Parmi les $n-1$ choix de $u$ dans l’écriture $n=u+(n-u)$ en deux entiers positifs, au plus $2(X/8)=X/4$ ont un terme hors de $G$. Quand $X$ est grand, $n-1>X/4$. »
- **Forme d’obstacle levé** — Passer d’écritures disponibles pour de nombreux numérateurs à une écriture pour celui qui est prescrit. — ancrage : « Il reste donc une paire dont on peut additionner les deux sommes courtes. »
- **Ce que l’outil ne donne pas** — La longueur de la somme ne chiffre pas le coût de sa production.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats du manuscrit

Une fraction unitaire est l’inverse d’un entier positif. Pour $1\le a<b$, même si $a/b$ est réductible, notons $N(a,b)$ le plus petit nombre de fractions unitaires **à dénominateurs distincts** dont la somme vaut $a/b$. Les dénominateurs sont au moins égaux à 2 et leur taille est libre. M1, unique manuscrit de la famille, démontre la borne supérieure conjecturée par Erdős. Il existe des constantes absolues $c_1,c_2>0$ et $b_0$ telles que, pour tout entier $b\ge b_0$,

$$c_1\log\log b\ \le\ \max_{1\le a<b}N(a,b)\ \le\ c_2\log\log b.$$

La majoration vaut pour chaque numérateur. Le seul choix $a=b-1$ fournit déjà la minoration classique, tandis que $N(1,b)=1$. En écriture binaire usuelle, la paire $(a,b)$ occupe $\Theta(\log b)$ bits. La borne porte sur le nombre de termes de la somme. Le manuscrit ne chiffre pas le temps nécessaire pour les trouver. [M1, p. PDF 1–2, théorème 1.1, et p. 6–7, minoration.] [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf)

Deux conséquences concernent les écritures de **1 en exactement $k$ termes distincts**, rangés par dénominateurs croissants. Leur nombre $F(k)$ vérifie $\log\log F(k)=\Theta(k)$. Soit $v(k)$ le premier entier $m\ge2$ qui n’apparaît comme dénominateur dans aucune de ces écritures. Pour tout $k$ assez grand, $\exp(\exp(k/600))\le v(k)\le 1+k^{2^{k-1}}$. Chaque entier de 2 à $v(k)-1$ peut figurer dans une écriture **différente**. Pour contrôler cette définition à petite taille, une énumération en arithmétique exacte donne pour $k=3$ la seule liste $(2,3,6)$. Ainsi $F(3)=1$ et $v(3)=4$. [M1, p. PDF 2–3, corollaires 1.2 et 1.3, p. 24–26 et 31–32, dénominateur prescrit.]

## Le passage d’une forte densité à une coïncidence

**Fait du manuscrit.** La preuve construit un ensemble $G$ de numérateurs qui admettent une somme courte sur un même dénominateur auxiliaire. Parmi les entiers de 1 à $\lfloor X\rfloor$, au plus $X/8$ manquent à $G$. Un changement d’échelle ramène le numérateur visé à un entier $n$ entre $X/2$ et $X$. Parmi les $n-1$ choix de $u$ dans l’écriture $n=u+(n-u)$ en deux entiers positifs, au plus $2(X/8)=X/4$ ont un terme hors de $G$. Quand $X$ est grand, $n-1>X/4$. Il reste donc une paire dont on peut additionner les deux sommes courtes. [M1, p. PDF 5, proposition 2.1, p. 6, preuve du théorème 1.1, et p. 22, contrôle des exceptions.]

**Fait du laboratoire.** Le cycle 18 fournit les clauses d’un montage où chaque lampe est allumée dans exactement la moitié des modèles complets. Décider en temps polynomial sur toutes les entrées promises s’il existe un double allumage équivaut à P = NP. J’ai réénuméré les 16 couples formés d’une entrée à trois bits et de la valeur de la première lampe. Pour la formule $x\land y\land z$, les sorties $00,01,10,11$ ont les effectifs $(1,7,7,1)$. En ajoutant la clause $\neg x$, on obtient $(0,8,8,0)$. Chaque lampe reste allumée huit fois. [Construction et preuve du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples des deux lampes]]

**Inférence de transfert.** L’objet commun est l’intersection de deux sous-ensembles d’un univers fini. M1 prouve que les deux ensembles d’exceptions réunis ne peuvent couvrir tous les choix de $u$. Pour les lampes, chacun des deux ensembles d’états où une lampe est éteinte contient huit des seize états. Leur réunion peut couvrir les seize. Un transfert devrait exploiter les clauses pour distinguer ce cas de celui où un état échappe aux deux ensembles. **Verdict — la densité démontrée pour les numérateurs ne fournit aucun appui établi à une décision de la coïncidence ni à une conclusion sur P et NP.**

## Portée des contrôles

Lecture ciblée du texte paginé du PDF de 33 pages. Les énoncés des pages 2–3 et les inégalités de la page 6 ont été relus sur les images à 200 ppp. La contre-lecture a porté sur le maximum en $a$, la longueur exacte $k$, la présence du dénominateur lui-même et la stricte inégalité qui garantit une coïncidence. Les deux énumérations ci-dessus contrôlent les définitions et la comparaison à taille finie. L’index Lean répertorie trois déclarations dans `OAI/NumberTheory/EgyptianFractions/Main.lean` sous le préfixe `OAI.Problem337`. Elles se nomment `main_double_log_order`, `counting_double_log_order` et `prescribed_denominator_corollary`. Ce contrôle atteste leur référencement. Les preuves analytiques et leur formalisation n’ont pas fait l’objet ici d’un audit indépendant, d’une vérification de journal de compilation tiers ou d’une compilation locale. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 32–33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf#page=32).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Elsholtz, *Egyptian fractions with odd denominators* | 2016 | M1 [4], p. 22. Précédent pour scinder un dénominateur riche en diviseurs et obtenir de nombreuses écritures. | à verser |
| Erdős, *Az 1/x1 + 1/x2 +···+ 1/xn = a/b egyenlet egész számú megoldásairól* | 1950 | M1 [6], p. 2, 4. Donne la minoration classique et le principe du dénominateur commun dont on sélectionne les diviseurs. | à verser |
| Erdős, *On the sum ∑ₖ₌₁ˣ d(f(k))* | 1952 | M1 [7], p. 7. Fournit le découpage en facteurs premiers repris pour borner les moments du nombre de petits diviseurs. | à verser |
| Erdős et Turán, *On a problem in the theory of uniform distribution. I, II* | 1948 | M1 [9], p. 13. Contrôle l’écart entre répartition uniforme et comptage dans un intervalle par des coefficients de Fourier. | à verser |
| Gallagher, *A larger sieve* | 1971 | M1 [10], p. 28. Inspire le comptage des paires congruentes qui borne le nombre de premiers exceptionnels. | à verser |
| Glibichuk et Konyagin, *Additive properties of product sets in fields of prime order* | 2007 | M1 [11], p. 28. Donne l’estimation bilinéaire appliquée aux produits modulo un premier. | à verser |
| Graham et Kolesnik, *Van der Corput’s Method of Exponential Sums* | 1991 | M1 [12], p. 13. Fournit la différenciation et l’estimation de seconde dérivée pour les sommes exponentielles. | à verser |
| Hildebrand et Tenenbaum, *Integers without large prime factors* | 1993 | M1 [13], p. 9. Présente la pondération exponentielle qui borne la contribution des entiers à petits facteurs premiers. | à verser |
| Konyagin, *Double exponential lower bound for the number of representations of unity by Egyptian fractions* | 2014 | M1 [14], p. 4, 22. Donne l’allongement injectif des écritures et le découpage d’un dénominateur selon ses diviseurs. | à verser |
| Kumchev, *On the Piatetski-Shapiro-Vinogradov theorem* | 1997 | M1 [15], p. 28. Donne la version quantitative du théorème des trois premiers pour les grands entiers impairs. | à verser |
| Kumchev et Tolev, *An invitation to additive prime number theory* | 2005 | M1 [16], p. 28. Précise le même minorant et le rôle de la série singulière dans son uniformité. | à verser |
| Selberg, *An elementary proof of the prime-number theorem* | 1949 | M1 [19], p. 11, 27. Donne le théorème des nombres premiers pour compter les premiers d’un intervalle et estimer leur produit. | à verser |
| Takenouchi, *On an indeterminate equation* | 1921 | M1 [20], p. 5. Fournit l’argument qui élimine les répétitions de dénominateurs pour une somme inférieure à un. | à verser |
| van Doorn et Tang, *The smallest denominator not contained in a unit fraction decomposition of 1 with fixed length* | 2026 | M1 [22], p. 26. Permet d’allonger une écriture en conservant exactement le dénominateur prescrit. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-025/README.md`](../../../fiches/openai-math-025/README.md)
