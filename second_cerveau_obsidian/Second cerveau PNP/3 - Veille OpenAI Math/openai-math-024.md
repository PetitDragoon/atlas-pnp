---
aliases:
  - "Famille 024 · Combien de valeurs distinctes prend l’indicatrice d’Euler ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-024/README.md"
---

# Famille 024 · Combien de valeurs distinctes prend l’indicatrice d’Euler ?

Statut — Rapprochement méthodologique avec le comptage des collisions. Aucun appui démonstratif établi pour P/NP.  
Relevé — 2026-11-28  
Mots-clés — indicatrice d’Euler, valeurs distinctes, antécédents, collisions, profils cubiques  
Concepts — comptage, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment compter les valeurs distinctes sous un seuil quand plusieurs entiers peuvent donner la même valeur ?** On sépare les grands facteurs premiers de chaque antécédent de sa partie restante. Une union élimine les doubles comptes pour cette dernière, et une estimation des collisions contrôle les répétitions dues aux grands facteurs.

**Sur quel objet porte la borne x dans le nombre V(x) des valeurs de l’indicatrice d’Euler ?** On compte chaque valeur de φ inférieure ou égale à x une fois, même si elle possède plusieurs antécédents ou si ses antécédents dépassent x.

**À quel stade les collisions du cycle 17 sont-elles comptées ?** Le cycle identifie d’abord les descriptions de circuits réalisant la même fonction. Deux fonctions distinctes peuvent ensuite partager le même profil cubique, ce qui constitue une seconde sorte de collision.

## En mots simples

On cherche combien de résultats différents tombent sous un seuil. Plusieurs entrées peuvent donner le même résultat, et certaines dépassent elles-mêmes le seuil. On sépare les grands facteurs de chaque entrée de la partie restante. On compte une seule fois les possibilités communes à cette partie, puis on borne le nombre de fois où deux choix différents des grands facteurs coïncident.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Séparer les grands facteurs puis borner les collisions de leurs tuples. — ancrage : « Pour les grands facteurs, la proposition 5.1 majore le nombre de paires **ordonnées et distinctes** de tuples admissibles donnant la même valeur. »
- **Hypothèse qui rend l’outil applicable** — La profondeur de la décomposition reste fixée dans la première limite. — ancrage : « Dans cette estimation, on fait tendre $x$ vers l’infini à profondeur $H$ fixée, puis $H$ vers l’infini. »
- **Forme d’obstacle levé** — Compter une seule fois ce que plusieurs témoins peuvent représenter. — ancrage : « Pour la partie restante, une union finie compte une seule fois les régions compatibles avec plusieurs témoins. »
- **Ce que l’outil ne donne pas** — Pour les plus petits antécédents, la première branche du théorème 2.2 reste ouverte à multiplicateur arbitraire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

L’indicatrice d’Euler $\varphi(n)$ compte les entiers de $1$ à $n$ premiers avec $n$. Plusieurs entiers donnent la même valeur. Le manuscrit M1 compte chaque valeur une seule fois dans $V(x)=|\{v\le x:\exists n\ge1,\ \varphi(n)=v\}|$. La borne $x$ porte sur la valeur obtenue et laisse libre son antécédent. [M1, p. 2, introduction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf)

Le théorème principal donne un équivalent de $V(x)$ avec une erreur relative qui tend vers zéro. Il multiplie l’échelle de Ford $xG_m/\log x$ par un coefficient $A(1;\theta)$, où $m$ et la phase $\theta\in[0,1)$ sont déterminés par $x$ dans les formules (2.2)–(2.4). Ce coefficient, borné supérieurement et minoré par une constante strictement positive, est la limite uniforme en la phase d’approximations arithmétiques. Pour **tout réel $c>0$ fixé**, $V(cx)/V(x)\to c$ quand $x\to\infty$. Ainsi, doubler la borne double asymptotiquement le nombre de valeurs distinctes. Pour un entier $x$ codé en binaire, l’entrée aurait $\lfloor\log_2 x\rfloor+1$ bits (logarithme en base deux ici). Le théorème estime un cardinal et ne donne aucun temps de calcul en fonction de cette longueur. [M1, p. 4, théorème 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf)

La preuve sépare les plus grands facteurs premiers d’un antécédent de sa partie restante. Pour la partie restante, une union finie compte une seule fois les régions compatibles avec plusieurs témoins. Pour les grands facteurs, la proposition 5.1 majore le nombre de paires **ordonnées et distinctes** de tuples admissibles donnant la même valeur. Dans cette estimation, on fait tendre $x$ vers l’infini à profondeur $H$ fixée, puis $H$ vers l’infini. Plusieurs antécédents complets d’une même valeur restent possibles. Le théorème 2.2 traite séparément le plus petit, noté $\ell(v)$. Pour tout entier $k\ge1$ fixé, le nombre de valeurs $v\le x$ vérifiant $kx<\ell(v)\le(k+1)x$ est du même ordre que $V(x)$ s’il existe une valeur $d$ telle que $\ell(d)>kd$. Sinon ce nombre vaut zéro pour tout $x>0$. Le manuscrit établit le premier cas pour $k=1,2$ et laisse ouverte sa validité pour tout $k$. [M1, p. 5, formule (2.8), p. 6, théorème 2.2, et p. 22, proposition 5.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf)

## Ce que le laboratoire peut en tirer

**Fait du laboratoire.** CYC-0017 tire indépendamment, avec remise, deux fonctions parmi toutes les fonctions booléennes distinctes calculables avec au plus $m$ portes sur $n$ entrées. Pour chaque profil cubique $y$, on note $a_y$ le nombre de fonctions de ce profil et $A=\sum_y a_y$. La probabilité que les deux fonctions aient le même profil est $\sum_y a_y^2/A^2$. Le cycle minore les effectifs de chaque profil complet à $n=52$, $m=104$. Il laisse ouverte la borne de collision visée à des longueurs arbitrairement grandes. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Bilan de CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Contrôle fini.** Sur les six entrées $n=1,\ldots,6$, le calcul direct par PGCD donne les sorties $1,1,2,2,4,2$. Leur image contient trois valeurs. Les fibres ont pour tailles $2,3,1$. Deux tirages uniformes avec remise coïncident en sortie dans $2^2+3^2+1^2=14$ des $36$ paires ordonnées. Exiger des entrées distinctes retire les six paires diagonales et laisse huit collisions. Cet exemple distingue trois grandeurs qui interviennent dans le rapprochement. La restriction à six entrées sert uniquement à ce calcul.

**Inférence et verdict.** La notion commune est la fibre d’une application. Le manuscrit utilise les collisions entre représentations arithmétiques pour compter des valeurs distinctes. Le cycle doit borner les collisions entre *profils de fonctions* après avoir déjà compté chaque fonction une seule fois. Pour transférer la majoration, il faudrait relier les paires de fonctions de chaque profil aux tuples arithmétiques en contrôlant les multiplicités et le budget de portes. Le manuscrit ne fournit aucune telle correspondance. **La famille éclaire la différence entre compter une image et mesurer les tailles de ses fibres. Elle n’établit pas la borne de CYC-0017 et ne change aucune conclusion sur P contre NP.**

## Portée des vérifications

Lecture ciblée du texte paginé, contre-lecture de la définition de $V$, de l’ordre des limites et des conventions de collision. Les deux théorèmes et la formule d’union ont été contrôlés sur les pages PDF 4 à 6 rendues à 200 ppp. Le calcul à six entrées a été exécuté localement. L’index Lean du dépôt figé ne répertorie pas le titre. La vérification porte sur les énoncés cités et leur comparaison, sans compilation Lean ni audit indépendant de la preuve analytique. [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 39](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-asymptotic-formula-for-the-number-of-totients-September-25-2026/An-asymptotic-formula-for-the-number-of-totients-September-25-2026.pdf#page=39).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Erdős, *Some remarks on Euler’s ϕ function and some related problems* | 1945 | M1 [2], p. 3. Donne le précédent de contrôle des collisions entre produits de premiers décalés. | à verser |
| Erdős, *Some remarks on Euler’s ϕ function* | 1958 | M1 [3], p. 36. Précédent pour la conservation de toute la fibre inverse après multiplication par un premier. | à verser |
| Ford, *The distribution of totients* | 1998 | M1 [7], p. 2, 6–11, 37–38. Donne la forme typique des antécédents, l’échelle de comptage et la construction qui propage un rapport élevé entre le plus petit antécédent et sa valeur. | à verser |
| Ford, *Sieve methods lecture notes* | 2023 | M1 [8], p. 17. Majore uniformément le nombre de valeurs simultanément premières de plusieurs formes linéaires. | à verser |
| Ford et Lau, *Asymptotics of a recurrent sequence: 10682* | 2000 | M1 [9], p. 10. Donne la preuve simplifiée de la récurrence utilisée dans l’estimation des volumes. | à verser |
| Maier et Pomerance, *On the number of distinct values of Euler’s φ-function* | 1988 | M1 [10], p. 3, 16. Fournit la comparaison par couches des factorisations et la normalité des premiers décalés. | à verser |
| Pollack, Pomerance et Treviño, *Sets of monotonicity for Euler’s totient function* | 2013 | M1 [13], p. 36. Variante à deux graines de la conservation des fibres. Le lemme utilisé par M1 est la variante à une graine tirée de Ford. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-024/README.md`](../../../fiches/openai-math-024/README.md)
