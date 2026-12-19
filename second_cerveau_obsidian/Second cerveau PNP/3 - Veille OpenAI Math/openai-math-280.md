---
aliases:
  - "Famille 280 · Relier les champs aux observables et isoler une multiplicité"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-280/README.md"
---

# Famille 280 · Relier les champs aux observables et isoler une multiplicité

Statut — Lecture ciblée. Appui de méthode au comptage de CYC-0032.  
Relevé — 2026-11-28  
Mots-clés — algèbre d’opérateurs de vertex, réseau conforme, unitarité, moments polynomiaux, multiplicité, inclusion-exclusion  
Concepts — comptage, transfert, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Comment retrouver les mêmes représentations et leurs règles de composition quand on passe de champs formels à des observables locales ?** Il faut d’abord établir que les champs attachés à des intervalles disjoints commutent comme opérateurs. Sous les hypothèses du manuscrit, la complétion identifie alors les modules de longueur finie aux secteurs d’indice fini et conserve leur fusion.

**Quels secteurs du réseau conforme sont récupérés à partir des modules de l’algèbre vertex ?** Pour une algèbre simple unitaire fortement rationnelle, la catégorie de modules à graduation restreinte et de longueur finie est équivalente, comme catégorie tensorielle unitaire tressée, aux secteurs d’indice fini du réseau.

**Pourquoi les trois premiers comptes de recouvrement suffisent-ils au témoin de CYC-0032 ?** Un mot peut y violer au plus trois clauses supplémentaires. Le polynôme d’inclusion-exclusion de degré trois vaut un pour zéro violation et zéro pour les multiplicités 1, 2 et 3.

## En mots simples

On décrit un même système soit par des règles de calcul sur des champs, soit par ce que l’on peut observer dans chaque intervalle. Une égalité entre expressions formelles ne suffit pas à garantir que deux mesures sur des intervalles disjoints commutent. Il faut aussi vérifier que les quantités qui mesurent la taille des états composés sont positives. En approchant une énergie isolée par des tests sur toutes les énergies, on retrouve le signe de sa contribution. On peut alors comparer la composition des états dans les deux descriptions.

## Ce qui a débloqué

- **Familles** — transformation, approximation
- **Sphère de départ** — algèbre
- **Transformation** — Passer des modules algébriques aux secteurs du réseau en contrôlant les champs et la positivité de la fusion.
- **Sphère d’accueil** — analyse
- **Outil** — Approcher un niveau d’énergie par des polynômes pour lire la positivité sur chaque composante. — ancrage : « La preuve approche l’indicatrice d’une énergie par des polynômes et passe à la limite dans la somme pondérée par leurs modules au carré. »
- **Hypothèse qui rend l’outil applicable** — L’algèbre de champs doit être simple, unitaire et fortement rationnelle. — ancrage : « Pour toute algèbre d’opérateurs de vertex complexe, simple, unitaire et fortement rationnelle, le réseau associé est complètement rationnel. »
- **Forme d’obstacle levé** — Il fallait retrouver la même loi de composition après le passage des champs formels aux observables. — ancrage : « La difficulté est de passer des identités formelles entre champs à des opérateurs qui commutent effectivement sur des intervalles disjoints, puis de retrouver les mêmes représentations et les mêmes règles de fusion dans les deux descriptions. »
- **Ce que l’outil ne donne pas** — Dans le transfert au comptage, isoler une multiplicité suppose de disposer des intersections nécessaires.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qu’établit le manuscrit

Une théorie conforme chirale peut décrire les champs par leurs coefficients algébriques, ou associer une algèbre d’observables à chaque intervalle du cercle. La difficulté est de passer des identités formelles entre champs à des opérateurs qui commutent effectivement sur des intervalles disjoints, puis de retrouver les mêmes représentations et les mêmes règles de fusion dans les deux descriptions. M1, seul manuscrit de la famille, construit ce passage. [M1, p. 2–4, §1.1–1.2]

Pour toute algèbre d’opérateurs de vertex complexe, simple, unitaire et fortement rationnelle, le réseau associé est complètement rationnel. La rationalité forte exige ici une graduation en poids entiers positifs ou nuls avec seulement le vide au degré zéro, l’autodualité graduée, la complète réductibilité des modules admissibles et la dimension finie du quotient par le sous-espace $C_2(V)$. Tout module simple à graduation restreinte admet une forme hermitienne invariante définie positive. Les formes canoniques de fusion sont également définies positives. Après choix des formes sur les modules simples, la complétion de Carpi–Weiner–Xu donne une équivalence tensorielle unitaire tressée entre les modules à graduation restreinte de longueur finie et les secteurs d’indice fini du réseau. Le théorème porte sur ces objets. Sa borne polynomiale d’énergie contrôle une norme pour chaque champ fixé, sans attribuer de taille binaire à une entrée de calcul. [M1, p. 2, §1.1 et p. 3, théorème 1.1 et (1.1)] [Manuscrit d’OpenAI du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf)

## Une opération dans la preuve

Comment déduire le signe de la contribution d’une énergie particulière quand on sait tester des sommes sur toutes les énergies ? Soit $\Lambda$ un ensemble dénombrable de réels minoré. Si des coefficients complexes $c_\lambda$ vérifient $\sum_{\lambda\in\Lambda} e^{\epsilon\lambda}|c_\lambda|<\infty$ pour **au moins un** $\epsilon>0$, et si $\sum_\lambda |p(\lambda)|^2 c_\lambda$ est réelle et positive ou nulle pour **tout** polynôme complexe $p$, alors chaque $c_\lambda$ est réel et positif ou nul. La preuve approche l’indicatrice d’une énergie par des polynômes et passe à la limite dans la somme pondérée par leurs modules au carré. Dans le manuscrit, les coefficients sont les valeurs de la forme de fusion sur les composantes d’énergie d’un vecteur. [M1, p. 29–30, lemme 6.2 et son application]

## Ce que cela éclaire dans CYC-0032

**Fait du laboratoire.** Sur un cercle de six lampes dans un ordre donné, les deux instances témoins ont huit clauses supplémentaires. Elles ont les mêmes comptes étiquetés par clause et par paire. Le graphe des recouvrements possibles comporte un seul triangle, formé des clauses 6, 7 et 8. Leur intersection contient un mot dans l’instance U et aucun dans S. [Rapport CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Clauses et oracle du banc](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Transfert de la preuve.** À la place de l’énergie, prendre le nombre $k$ de clauses supplémentaires violées par un mot légal du cercle. La masse à isoler en $k=0$ est le nombre de solutions. Ici $k$ appartient à $\{0,1,2,3\}$ car quatre violations simultanées exigeraient six recouvrements par paires entre ces quatre clauses. Sur ce support, le polynôme $q(k)=1-k+\binom{k}{2}-\binom{k}{3}$ prend exactement les valeurs $(1,0,0,0)$. Ainsi $|q(k)|^2=q(k)$ sur le support. L’indicatrice que le lemme approche s’obtient ici exactement. La somme de $\binom{k}{j}$ sur les mots compte les intersections de $j$ clauses, chaque groupe étant compté une fois.

**Recalcul.** J’ai énuméré les 64 mots de six bits et retenu les 20 qui évitent trois bits égaux consécutifs, y compris au raccord du cercle. Le tableau donne les fréquences obtenues, puis les quatre sommes nécessaires à l’évaluation de $q$.

| Instance | Mots violant 0, 1, 2, 3 clauses | Sommes des $\binom{k}{j}$ pour $j=0,1,2,3$ | Solutions |
|---|---|---|---|
| U | 0, 12, 7, 1 | 20, 29, 10, 1 | $20-29+10-1=0$ |
| S | 1, 9, 10, 0 | 20, 29, 10, 0 | $20-29+10-0=1$ |

**Verdict.** L’extraction d’une masse par un polynôme explique exactement pourquoi le troisième comptage suffit dans CYC-0032. Le cycle possédait déjà ce calcul par inclusion-exclusion. Les deux premières mesures de recouvrement coïncident jusque dans leur détail étiqueté. En présence de multiplicités supérieures à trois, le polynôme affiché cesse en général d’isoler zéro, par exemple $q(4)=-1$. Le manuscrit ne fournit ni les intersections manquantes ni une borne sur le coût de leur acquisition.

**Portée des contrôles.** Lecture ciblée du texte paginé sur les hypothèses, la stratégie de preuve, l’extraction par moments et les extensions. Vérification visuelle des pages PDF 3, 29 et 30 à 200 dpi, contre-lecture des quantificateurs et recalcul fini des deux témoins. L’index officiel fourni ne répertorie pas ce titre. Aucune compilation Lean locale ni expertise indépendante de la preuve complète.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 45–47](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf>).

Le tableau retient 10 travaux décisifs. Le [relevé complet des 32 travaux](../../../laboratoire/02_LITERATURE/openai-math-280-champs-et-reseaux-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| T. Abe, G. Buhl et C. Dong, [*Rationality, regularity, and C2-cofiniteness*](<https://arxiv.org/abs/math/0204021v1>) | 2004 | M1, réf. [1], p. 6,42. Décomposer les modules faibles en modules simples ordinaires. | à verser |
| S. Carpi, Y. Kawahigashi, R. Longo et M. Weiner, [*From vertex operator algebras to conformal nets and back*](<https://arxiv.org/abs/1503.01260v4>) | 2018 | M1, réf. [5], p. 16. Construire le réseau local irréductible à partir de la localité forte. | à verser |
| S. Carpi, Y. Tanimoto et M. Weiner, [*Correction to: Local Energy Bounds and Strong Locality in Chiral CFT*](<https://doi.org/10.1007/s00220-023-04791-w>) | 2023 | M1, réf. [6], p. 16. Imposer l’hypothèse hermitienne du critère corrigé de localité forte. | à verser |
| S. Carpi, Y. Tanimoto et M. Weiner, [*Local energy bounds and strong locality in chiral CFT*](<https://arxiv.org/abs/2103.16475v5>) | 2022 | M1, réf. [7], p. 14,16. Passer des bornes d’énergie aux commutations locales fortes. | à verser |
| B. Gui, [*Comparison of Extensions of Unitary Vertex Operator Algebras and Conformal Nets*](<https://arxiv.org/abs/2505.03235v3>) | 2026 | M1, réf. [14], p. 39,44–45. Comparer le foncteur tensoriel et les extensions des deux descriptions. | à verser |
| B. Gui, [*Errata to “Unbounded field operators in categorical extensions of conformal nets”*](<https://binguimath.github.io/Files/Errata/2020_Strong-Braiding_Errata.pdf>) | 2026 | M1, réf. [15], p. 39. Vérifier les conditions corrigées de localisation des produits et sommes de champs. | à verser |
| B. Gui, [*Unbounded field operators in categorical extensions of conformal nets*](<https://arxiv.org/abs/2001.03095v5>) | 2026 | M1, réf. [17], p. 39–40. Identifier unitairement le produit des secteurs et l’image de la fusion des modules. | à verser |
| A. G. Henriques et J. E. Tener, [*Every conformal net has an associated unitary VOA*](<https://arxiv.org/abs/2507.20735v3>) | 2025 | M1, réf. [20], p. 17–19,41. Reconstruire les champs du réseau et identifier les espaces propres d’énergie. | à verser |
| Y. Kawahigashi, R. Longo et M. Müger, [*Multi-interval Subfactors and Modularity of Representations in Conformal Field Theory*](<https://arxiv.org/abs/math/9903104v2>) | 2001 | M1, réf. [25], p. 43–44. Calculer l’indice de deux intervalles par les dimensions des secteurs. | à verser |
| J. E. Tener, [*Fusion and positivity in chiral conformal field theory*](<https://arxiv.org/abs/1910.08257v3>) | 2024 | M1, réf. [30], p. 20–22,28. Écrire la matrice des formes de transport comme une matrice de produits d’opérateurs. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-280/README.md`](../../../fiches/openai-math-280/README.md)
