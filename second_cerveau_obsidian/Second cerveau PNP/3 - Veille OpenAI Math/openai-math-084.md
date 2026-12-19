---
aliases:
  - "Famille 084 · Éviter une progression géométrique dans un ensemble de grande mesure"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-084/README.md"
---

# Famille 084 · Éviter une progression géométrique dans un ensemble de grande mesure

Statut — Appui local au calcul de probabilité du test cubique de CYC-0011 sous la loi uniforme.  
Relevé — 2026-11-28  
Mots-clés — conjecture de similitude d’Erdős, mesure de Lebesgue, conditionnement, adresses distinctes, coefficients cubiques  
Concepts — uniforme, comptage, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment garder presque tout un intervalle sans y laisser une seule copie entière d’une suite géométrique donnée ?** Pour une raison fixée entre zéro et un, un ouvert rencontre toutes les copies translatées et dilatées de la suite. On peut rendre sa mesure dans l’intervalle unité aussi petite que voulu. Son complément dans cet intervalle est alors un compact qui ne contient aucune copie entière.

**Pourquoi révéler les bits de paire rend-il indépendantes les contraintes du test cubique uniforme ?** Chaque coefficient cubique conserve un bit neuf à son adresse triple. Pour trois indices fixés à 49 variables, chaque condition impose 1 035 contraintes indépendantes et a donc probabilité 2 puissance −1 035.

**Peut-on réutiliser cette probabilité pour la loi uniforme sur les fonctions calculables à budget fixé ?** Cette loi porte sur des fonctions distinctes contraintes par leur complexité. Après révélation des bits de paire, l’indépendance des bits triples y reste à établir.

## En mots simples

Une suite de points se rapproche de son centre en réduisant toujours les distances dans la même proportion. On veut faire un trou dans chaque copie, quels que soient son centre et sa taille. On répartit de petits trous à l’aide de choix aléatoires dont les adresses restent distinctes. Il suffit de tester un nombre fini de tailles à chaque étape. Un petit voisinage des centres encore manqués touche les copies correspondantes, car leurs points finissent par s’y trouver.

## Ce qui a débloqué

- **Familles** — probabilités, construction
- **Sphère de départ** — analyse
- **Transformation** — Construire le complément en organisant les essais aléatoires sur un arbre et en réservant une petite mesure pour les centres exceptionnels.
- **Sphère d’accueil** — probabilités
- **Outil** — Un arbre de tables aléatoires qui organise les essais locaux. — ancrage : « Un arbre de tables aléatoires dirige chaque point vers une feuille. »
- **Hypothèse qui rend l’outil applicable** — Les adresses terminales des essais sont distinctes et les entrées des tables sont indépendantes. — ancrage : « Dans la preuve, fixer tous les sélecteurs détermine les adresses terminales. Leur distinction et l’indépendance des entrées des tables justifient alors le produit. »
- **Forme d’obstacle levé** — Il fallait contrôler toutes les dilatations alors qu’un essai probabiliste porte sur une échelle fixée. — ancrage : « Chaque frontière et un point de chaque intervalle intermédiaire suffisent donc pour une borne d’union. »
- **Ce que l’outil ne donne pas** — La construction traite chaque raison géométrique fixée. Le cas d’un motif infini arbitraire reste ouvert dans les manuscrits.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats des manuscrits

**M2, le cas dyadique.** Peut-on retirer une petite partie de l’intervalle unité de façon qu’un point au moins manque à chaque copie de la suite $1/2,1/4,1/8,\ldots$ ? Pour tout $0<\eta<1$, le manuscrit construit un compact $E_\eta\subseteq[0,1]$ de mesure de Lebesgue strictement supérieure à $1-\eta$. Pour tout centre réel $x$ et toute dilatation réelle $s\ne0$, de l’un ou l’autre signe, il existe un entier $n\ge1$ tel que $x+s2^{-n}\notin E_\eta$. Le compact est choisi avant $x,s$, et l’indice peut dépendre des deux. C’est le premier cas de la famille, daté du 25 septembre 2026. [M2, p. 2, théorème 1.1] [Manuscrit dyadique](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf)

**M1, toute raison géométrique fixée.** Pour tous $q,\eta\in(0,1)$, il existe un compact $E_{q,\eta}\subseteq[0,1]$ de mesure supérieure à $1-\eta$ tel que, pour tout $x\in\mathbb R$ et tout $s\ne0$ réel, au moins un terme $x+sq^n$, avec $n\ge1$, tombe hors du compact. Le compact peut changer avec $q$. Le manuscrit du 5 octobre traite ainsi chaque progression géométrique décroissante. La conjecture pour un ensemble infini arbitraire reste ouverte dans ces travaux. Les données du théorème sont des paramètres réels et un motif infini. Aucune taille d’entrée binaire ni borne de temps algorithmique ne figure dans cet énoncé. [M1, p. 1, théorème 1.1] [Manuscrit géométrique](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf)

## Comment la preuve passe d’une échelle à toutes les copies

Les auteurs construisent d’abord un ouvert de période 1, de mesure au plus $6p$ par période, qui rencontre chaque copie d’échelle $t\in[1,2]$, pour tout $0<p<1$ et tout centre. Un arbre de tables aléatoires dirige chaque point vers une feuille. Des intervalles séparés d’indices préservent les choix antérieurs du trajet aux centres dits stables. Au premier choix par défaut du centre, un test utilise une nouvelle case de sélection, puis une case terminale. Pour une échelle fixée et les choix du centre déjà révélés, la probabilité que tous ces tests locaux échouent vaut $(1-p/2)^{(M-1)r}$, où $M$ est le nombre de branches par sommet et $r$ la longueur de chaque intervalle testé à ce sommet. Dans la preuve, fixer tous les sélecteurs détermine les adresses terminales. Leur distinction et l’indépendance des entrées des tables justifient alors le produit. [M1, p. 3, proposition 2.1, et p. 9, lemme 4.3] [M2, p. 4, lemme 2.1, et p. 10–11, lemme 4.3]

Quand $t$ varie, les tests changent seulement aux frontières des grilles de leurs propres sous-arbres. Chaque frontière et un point de chaque intervalle intermédiaire suffisent donc pour une borne d’union. Pour $q$ quelconque, M1 conserve les grilles dyadiques emboîtées et adapte leur finesse à l’écart des puissances de $q$. Un petit voisinage ouvert des centres encore manqués assure la rencontre grâce à $x+tq^n\to x$. L’indice peut alors dépasser les fenêtres finies de l’arbre. Des dilatations et des réflexions dont les mesures retirées forment une série convergente traitent ensuite tous les $s\ne0$. [M1, p. 4, équations (2.2)–(3.1), p. 10, lemme 5.1, et p. 12, fin de la preuve de la proposition 2.1] [M2, p. 12, preuve du lemme 5.1, et p. 14–15, §§5.1–6]

## Un calcul réutilisable dans CYC-0011

**Fait du laboratoire.** À 49 variables, le test cubique choisit deux indices $i<j$ et en écarte un troisième $k$. Pour chacune des paires $\{a,b\}$ des 46 indices restants, il lit deux coefficients cubiques, ceux des monômes $x_ix_ax_b$ et $x_jx_ax_b$. Il accepte si, pour au moins un choix de $i,j,k$, l’une des deux lignes est nulle ou les deux lignes sont égales. Le laboratoire borne la probabilité d’acceptation sous sa loi uniforme $U$ par $165\,816\,2^{-1035}$. [Démonstration de CYC-0011, « Test cubique proposé en confrontation »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md)

**Inférence de transfert.** On peut retrouver cette borne en reprenant l’ordre de révélation du lemme 4.3. Sur le quotient affine du laboratoire, écrivons $u_S$ pour le bit à l’adresse de support $S$. Sous $U$, les bits d’ordre au moins deux sont indépendants et équitables. Pour un triple $S$, son coefficient vaut $u_S$ XOR les trois bits adressés par les paires incluses dans $S$. Révélons tous les bits de paire. Chaque coefficient employé conserve un bit neuf, $u_S$, à une adresse propre. Pour $i,j,k$ fixés, les $2\binom{46}{2}=2\,070$ adresses triples sont distinctes. Chacune des trois conditions impose donc $1\,035$ contraintes indépendantes, même après la révélation. Sa probabilité vaut exactement $2^{-1035}$. Additionner les probabilités des $3\binom{49}{2}\cdot47=165\,816$ conditions donne la borne du cycle, y compris quand plusieurs conditions peuvent réussir ensemble. [M1, p. 9, preuve du lemme 4.3] [Lois et fils du test local](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md)

**Contrôle fini.** À six variables, un choix de $i,j,k$ laisse trois colonnes et six bits neufs. Pour chacun des 64 couples possibles de décalages binaires des deux lignes, l’énumération des 64 réglages des bits neufs donne huit succès pour chacune des trois conditions et 22 pour leur union. Les deux lignes nulles expliquent le recouvrement. À 49 variables, le décompte des adresses retrouve les 2 070 bits distincts pour un choix fixé.

**Verdict.** Le conditionnement des manuscrits redonne une étape déjà démontrée du test cubique sous $U$. La loi des fonctions distinctes calculables avec un budget de portes ne fournit pas l’indépendance de ces bits après révélation. Le calcul laisse ouverte la fréquence de leurs profils à grande taille et conserve la portée du cycle. [Bilan de CYC-0011](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Contrôles de lecture.** J’ai confronté les textes paginés des deux manuscrits aux deux énoncés sur images des PDF (M1 p. 1 et M2 p. 2) et au calcul conditionnel sur l’image de M1 p. 9, rendus à 200 dpi. La contre-lecture a distingué l’échec des tests locaux de l’absence de toute rencontre et vérifié la dépendance du compact en $q$. Le contrôle numérique porte sur les lignes du test, sans reproduction intégrale de la construction géométrique ni du circuit local. L’index de formalisation fourni ne recense aucun des deux manuscrits. Aucune compilation Lean ni aucun audit par un second lecteur n’ont été réalisés pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 12–13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf#page=12) · [M2, p. 15–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf#page=15).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mihail N. Kolountzakis, *Infinite patterns that can be avoided by measure* | 1997 | [M2, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf#page=3) et 11–13 et [M1, p. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf#page=2) : cellules aléatoires, discrétisation des échelles à centre fixé et réparation par un ouvert. | à verser |
| Miroslav Chlebík, *[On the Erdős similarity problem](<https://arxiv.org/abs/1512.05607>)* | 2015 | [M2, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf#page=3) et 11 et [M1, p. 10–11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf#page=10) : représentants des échelles aux frontières des grilles et traitement des centres exceptionnels. | à verser |
| Mihail N. Kolountzakis et Effie Papageorgiou, *Large sets containing no copies of a given infinite sequence* | 2025 | [M2, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf#page=3) et 11 et [M1, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf#page=10) : discrétisation des dilatations, ici restreinte aux grilles du sous-arbre testé. | à verser |
| A. Iosevich, N. Kulkarni, N. Mora Cuéllar, I. Rojas Aravena et A. Yavicoli, *[The Erdős similarity conjecture and Rajchman measures](<https://arxiv.org/abs/2609.04456>)* | 2026 | [M2, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-dyadic-case-of-the-Erdos-similarity-conjecture-September-25-2026/paper.pdf#page=3) : ouverts périodiques et budgets de mesure sommables dans le passage à toutes les échelles. | à verser |
| Foster Tom, *[Sets avoiding images of a given sequence](<https://secure.math.ubc.ca/Ugrad/NSERC/USRA-PDF/S15_Tom.pdf>)* | 2015 | [M1, p. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-geometric-case-of-the-Erdos-similarity-conjecture-October-5-2026/geometric-erdos-similarity.pdf#page=11) : réparation des centres manqués par un voisinage ouvert, car les termes de la suite tendent vers zéro. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-084/README.md`](../../../fiches/openai-math-084/README.md)
