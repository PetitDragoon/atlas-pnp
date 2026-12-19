---
aliases:
  - "Isoler un seul témoin pour décider si une solution existe"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-cikp-2008/README.md"
---

# Isoler un seul témoin pour décider si une solution existe

Statut — Veille bibliographique sur un article publié en 2008. Constantes vérifiées sur l’édition paginée, exemples finis vérifiés par énumération, transfert à l’interpolation évalué séparément.  
Relevé — 2026-11-28  
Mots-clés — Calabro, Impagliazzo, Kabanets, Paturi, Unique k-SAT, Valiant–Vazirani, isolation, témoin unique, zéro ou une solution, hachage, essais aléatoires, coût des répétitions, largeur des clauses, précision 2-adique  
Concepts — decision, promesse, comptage, restriction, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 9)

## Questions et réponses

**Comment garder une seule solution d’une formule sans ajouter de variables ni créer de solution là où il n’y en avait aucune ?** On ajoute des contraintes tirées au hasard sur les variables de départ. Sur toute formule satisfaisable, un tirage a une probabilité explicitement minorée de conserver exactement une solution. Un refus sur la formule filtrée laisse donc ouverte la question de départ.

**Que garantit le lemme d’isolation de Calabro, Impagliazzo, Kabanets et Paturi pour une k-CNF ?** Un essai aléatoire polynomial garde les $n$ variables, autorise une largeur $k'$ déterminée par $k$ et la précision choisie, et laisse une unique solution avec une probabilité minorée explicitement sur toute entrée satisfaisable. Une entrée impossible le reste.

**Le coût des tentatives annule-t-il le gain ?** Il faut multiplier le prix d’un essai, solveur compris, par le budget de répétitions. Pour un choix fixe du paramètre, la garantie publiée donne un budget exponentiel en $n$. Un seul bit suffit à lire un compte promis nul ou un. Il reste à savoir obtenir ce bit assez vite pour payer les essais.

## En mots simples

On voudrait employer un solveur qui sait traiter les formules ayant au plus une solution. On lui donne la formule avec des contraintes supplémentaires tirées au hasard sur les mêmes variables. Ces contraintes peuvent éliminer des solutions, sans jamais en créer. Il arrive qu’elles laissent une seule solution, mais elles peuvent aussi faire disparaître la dernière. Pour savoir si l’opération fait gagner du temps, il faut compter chaque tirage et chaque appel au solveur.

## Ce qui a débloqué

- **Familles** — réduction, probabilités
- **Sphère de départ** — complexité et algorithmes (satisfiabilité à largeur de clause fixée)
- **Sphère d’accueil** — complexité et algorithmes (satisfiabilité sous promesse de zéro ou une solution)
- **Outil** — estimer au hasard l’échelle du nombre de solutions, imposer des parités sur peu de variables, puis fixer certaines valeurs — ancrage : « Le tirage devine une échelle pour le nombre de témoins, ajoute des équations de parité sur au plus $w$ coordonnées, puis des fixations de coordonnées. »
- **Hypothèse qui rend l’outil applicable** — la largeur initiale et le paramètre de précision sont fixés pour garantir un coût polynomial par tirage — ancrage : « Cela explique pourquoi le coût polynomial d’un essai est annoncé à paramètres fixés. »
- **Forme d’obstacle levé** — il fallait pouvoir garder une seule solution parmi plusieurs, malgré le risque de toutes les éliminer — ancrage : « Une sortie unique est garantie avec probabilité au moins $p_0$. »
- **Ce que l’outil ne donne pas** — pour le compteur étudié dans le carnet, lire un seul bit du compte final ne paie ni la sélection des contrôles ni les répétitions.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat publié et prix du hasard

Sous la promesse *Unique k-SAT*, zéro solution appelle NON, une solution appelle OUI, et une entrée à plusieurs solutions autorise toute réponse. Le décideur aléatoire de l’article ne produit aucun faux OUI sur les entrées impossibles et accepte un cas unique avec probabilité au moins $1/2$. La question posée est l’existence sous promesse. [Convention de calcul, p. 388](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=3) · [Notice publiable](../../../fiches/veille-cikp-2008/PUBLICABLE.md)

| Entrée $F$ | Sorties possibles du lemme 3 | Interprétation |
|---|---|---|
| Aucun témoin | Aucun témoin, pour tout tirage | Tous les appels au solveur sont des NON dans la promesse. |
| Un témoin | Le même témoin ou aucun | La probabilité de conserver l’unique témoin est au moins $p_0$. |
| Plusieurs témoins | Aucun, un seul, ou plusieurs parmi ceux d’origine | Une sortie unique est garantie avec probabilité au moins $p_0$. Un NON isolé laisse ouverte la décision d’origine. |

Dans l’édition JCSS, pour $0<\varepsilon<1/4$, poser $h(t)=-t\log_2t-(1-t)\log_2(1-t)$. La largeur de sortie est au plus $w=\max\{k,\lceil\ln(1/\varepsilon)/\varepsilon\rceil\}$, sur **les mêmes $n$ variables**, et $p_0=2^{-3h(2\varepsilon)n}/(32n)$. Le tirage devine une échelle pour le nombre de témoins, ajoute des équations de parité sur au plus $w$ coordonnées, puis des fixations de coordonnées. Pour une équation sur $j\ge1$ bits, interdire chacune des $2^{j-1}$ affectations de mauvaise parité suffit à l’écrire en clauses de largeur $j$ sans auxiliaire. Cela explique pourquoi le coût polynomial d’un essai est annoncé à paramètres fixés. Le PDF daté de 2006 indiqué comme *journal version* sur la page SFU emploie la largeur suffisante $\lceil\ln(2/\varepsilon)/\varepsilon\rceil$ dans le maximum. Les valeurs de cette fiche suivent le tirage imprimé en 2008. [Lemme 3, JCSS, p. 389–390](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=4) · [Page des auteurs](https://www2.cs.sfu.ca/~kabanets/Research/cikp.html) · [PDF SFU, p. 4](https://www.cs.sfu.ca/~kabanets/papers/CIKP.pdf#page=4)

Pour une probabilité d’erreur au plus $\delta$ sur une entrée satisfaisable, $r=\lceil(2/p_0)\ln(1/\delta)\rceil$ essais indépendants suffisent avec ce décideur, car $(1-p_0/2)^r\le\delta$. Avec un oracle exact sur la promesse, on remplace $2/p_0$ par $1/p_0$. On peut plafonner chaque appel au temps annoncé, y compris hors promesse. Une réponse OUI hors promesse implique tout de même que $F$ est satisfaisable, car toutes ses sorties sont des restrictions. Après épuisement du budget, NON comporte le risque $\delta$ sur un OUI d’origine. Les temps ci-dessous sont des **budgets suffisants**. [Convention et lemme 5, p. 388 et 390–391](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=5)

| Réduction suivie du solveur promis | Coût total pour une erreur constante, construction comprise |
|---|---|
| CIKP, sortie de largeur $w$ | $O\big(n\,2^{3h(2\varepsilon)n}[P_{k,\varepsilon}(L)+T_{U,w}(n,L')]\big)$. $P$ est le coût polynomial d’un tirage à paramètres fixés, $L'$ une borne sur la longueur produite et $T_{U,w}$ le budget du solveur sur cette sortie. |
| Valiant–Vazirani sur une entrée de largeur trois, puis codage des parités denses en 3-CNF par chaînes de XOR | Une sortie aléatoire isole avec probabilité $\Omega(1/n)$. Les chaînes ont un prolongement unique sur leurs fils internes et jusqu’à $O(n^2)$ variables au total. Le budget est $O(n[P_{\rm VV}(L)+T_{U,3}(N,L')])$, où $N$ peut être d’ordre $n^2$. Ainsi, substituer $N$ à $n$ dans $2^{aN}$ peut coûter bien plus que le facteur des répétitions. Même un majorant $2^{O(\sqrt N)}$ ne donne alors que $2^{O(n)}$ par cette voie. [Comparaison de CIKP, § 1.1](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=2) · [Construction originale, Valiant–Vazirani, § 2, p. 87–89](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=3) |

**Largeur trois.** Sur l’intervalle admis pour $\varepsilon$, $\lceil\ln(1/\varepsilon)/\varepsilon\rceil\ge6$. Pour appeler un solveur Unique 3-SAT, la preuve du corollaire 2 enchaîne raréfaction, isolation et retour à la largeur trois. Sur une formule de largeur $w\ge3$ à $m'$ clauses, ce dernier codage ajoute au plus $(w-3)m'$ variables avec prolongement unique. Pour $k,\varepsilon$ fixés, la composition donne au plus $C(k,\varepsilon)n$ variables. La raréfaction coûte $\operatorname{poly}(n)2^{\varepsilon n}$ et réussit sur une entrée positive avec probabilité au moins $2^{-\varepsilon n}$. Pour exploiter l’hypothèse d’un solveur Unique 3-SAT en $O(2^{\eta N})$ pour **tout** $\eta>0$, on choisit son exposant assez petit pour absorber $C(k,\varepsilon)$, puis on amplifie. Le corollaire donne ainsi $s_k=0$ pour chaque largeur fixe $k\ge3$ si $\sigma_3=0$. Il ne chiffre pas un gain pour un solveur 3-SAT donné à exposant positif. [Corollaire 2 et lemme 6, p. 388 et 391](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=6)

**Quand $k$ augmente.** $s_k$ et $\sigma_k$ désignent les infimums des exposants aléatoires pour $k$-SAT et Unique $k$-SAT. Pour $k$ assez grand, prendre $\varepsilon=(\ln k)/k$ conserve la largeur $k$. Le lemme 5 donne $\sigma_k\le s_k\le\sigma_k+O((\ln k)^2/k)$ et le théorème 1 l’égalité des limites. L’égalité à chaque largeur est une conjecture de l’article. Les théorèmes ne déterminent ni la meilleure probabilité sur une entrée concrète, ni l’exposant exact $\sigma_3$, ni un seuil numérique de rentabilité, ni une procédure déterministe de même coût. En outre, la borne du théorème 8 pour chercher un témoin par PPZ s’améliore quand le nombre de solutions augmente. [Lemme 5, p. 390](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=5) · [Théorème 8 et discussion, p. 392–393](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=7)

## Un filtre peut effacer la dernière solution

Exemple construit pour la lecture. La formule $(\neg x\lor y)\land(x\lor\neg y)$ admet exactement $00$ et $11$. Parmi les quatre réglages de deux bits, on vérifie les trois lignes suivantes. Chaque ligne illustre l’effet d’un filtre du type utilisé dans la preuve, sans prétendre reproduire la distribution complète du lemme.

| Filtre ajouté | Témoins restants |
|---|---|
| $x\oplus y=1$ | Aucun |
| $x\oplus y=0$ | $00$ et $11$ |
| $x=1$ | $11$ |

Dans la première ligne, un solveur correct répond NON à la formule filtrée, alors que la formule initiale était satisfaisable. Dans la deuxième, il peut répondre OUI ou NON. La troisième réalise l’effet recherché.

## Rapprochement privé avec la décision sans comptage

**Étape précise.** La fiche 11 obtient la décision en testant la positivité du compte exact. Dans sa version par interpolation, le compteur de zéros communs relève les indicatrices puis tronque leur produit modulo $V^\ell$ pour restituer le nombre de zéros modulo $2^\ell$. Avec $\ell=n+1$, tout entier entre $0$ et $2^n$ se restitue exactement. Pour un **système final dont les zéros sont déjà les témoins de la formule isolée**, un seul bit distinguerait zéro et un. À $\ell=1$, seuls les termes d’ordre zéro en $V$ subsistent. Même hors promesse, un compte impair certifie un OUI. C’est l’économie locale envisageable sur le calcul du dernier résidu. [[1 - Fiches de fond/11-sat-sous-exponentiel|Fiche 11]] · [Manuscrit figé, lemme « total-order », choix des contrôles et proposition « interpolation-bound »](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex) · [Énoncé du cycle 57](../../../laboratoire/01_PROBLEM/cycle-0057/spec.md)

**Ce qui coûte en amont.** Le choix déterministe des contrôles compare, pour chaque ligne candidate, le nombre de réglages qui passent les tests déjà posés. Ces systèmes intermédiaires admettent aussi de faux témoins. Même si $(x)\land(y)$ a pour seul modèle $11$, le test « le nombre de ces deux clauses violées est pair » accepte $00$ et $11$. Son compte vaut deux et son résidu modulo deux vaut zéro. La promesse sur la formule finale ne permet donc pas d’ordonner les comptes candidats par leurs résidus. Le procédé du manuscrit effectue jusqu’à $3n(2m)^P$ comparaisons par appels au compteur pour une formule raréfiée à $m$ clauses et des contrôles de longueur $P$. Le minimum exact obtenu lors de la dernière sélection vaut déjà le compte final et peut être mémorisé. Recalculer seulement son dernier bit économiserait au mieux un appel final redondant. La raréfaction, la sélection des contrôles et les interpolations antérieures restent à payer. [Manuscrit, sections « Choosing additional equations by counting common zeros » et « Counting one sparse formula »](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex) · [[3 - Veille OpenAI Math/openai-math-378|Fiche de lecture du compteur]]

**Bilan de coût.** La référence par interpolation est déterministe et coûte $\operatorname{poly}(L)\,2^{O_k(n(\log\log n)^2/\sqrt{\log n})}$ à largeur fixée. Pour tout $\varepsilon$ fixé, le budget de répétitions déduit de CIKP a un exposant linéaire $3h(2\varepsilon)n$, avant la dépense du solveur. Cette garantie dépasse asymptotiquement le facteur sous-exponentiel que l’on cherche à améliorer. Prendre $\varepsilon$ décroissant avec $n$ ferait croître la largeur $w$. Les estimations à largeur fixée ne contrôlent pas uniformément les nouvelles constantes ou le coût du retour à trois. Enfin, la procédure répétée rend une décision à erreur unilatérale alors que la référence demande une décision déterministe. **Aucun gain de temps total n’est établi pour ce transfert.** Il faudrait une méthode moins coûteuse pour choisir les contrôles ou calculer directement la parité finale, avec une borne sur l’ensemble des tentatives et, pour la cible déterministe, une garantie couvrant toutes les entrées. [[1 - Fiches de fond/11-sat-sous-exponentiel|Référence et portée de la borne]] · [Lemme d’isolation publié, p. 389](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=4)

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 9), vérifié sur l'article (p. 388).** La fiche présente *Unique k-SAT* comme une question de décision (OUI ou NON sous promesse). L'article le définit comme un problème de **recherche** sous promesse : l'algorithme doit rendre une affectation satisfaisante sur une entrée positive avec probabilité au moins 1/2, et répondre « non » avec probabilité 1 sur une entrée négative. Le verdict de décision s'en déduit, puisqu'une affectation rendue se vérifie en temps polynomial, mais ce n'est pas la convention de l'article. Les exposants σ_k et s_k sont définis pour ces algorithmes de recherche. Les conclusions de la fiche sur l'isolation et le coût des répétitions sont inchangées.

## Autres questions

**Puis-je conserver un seul témoin sans perdre le verdict ?** Tout témoin conservé certifie l’existence d’une solution d’origine. Même si plusieurs réglages conviennent, une tentative peut tous les éliminer ou en garder plusieurs. On répète avec de nouveaux tirages et on accepte dès qu’un essai répond oui.

## Liaisons

- compare : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (compare le coût des tirages nécessaires à une décision par témoin unique avec le test de positivité du compte exact de)
- précise : [[3 - Veille OpenAI Math/openai-math-378|Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection]] (précise pourquoi la promesse finale sur le nombre de témoins laisse ouverts les comptes intermédiaires du procédé étudié dans)
- prolonge : [[2 - Constatations du laboratoire/2026-11-28-panorama-p-contre-np|Recherches sur P contre NP, corpus et chemins de preuve]] (complète la comparaison des réductions aléatoires de Valiant et Vazirani dans la bibliographie de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/veille-cikp-2008/README.md`](../../../fiches/veille-cikp-2008/README.md)
