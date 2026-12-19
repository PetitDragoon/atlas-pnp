---
aliases:
  - "Famille 309 · L’invariant de Kervaire au nombre premier trois"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-309/README.md"
---

# Famille 309 · L’invariant de Kervaire au nombre premier trois

Statut — Appui local vérifié sur le témoin à deux gardes de CYC-0028  
Relevé — 2026-11-28  
Mots-clés — homotopie stable, suite spectrale d’Adams, élimination de monômes, parités gardées, certificat de contradiction  
Concepts — transfert, affine, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Parmi les candidats à une application stable entre sphères au premier trois, lesquels passent tous les tests sans disparaître ?** Trois indices survivent, zéro, deux et trois. Pour les indices à partir de quatre, la preuve force une différentielle sortante. Pour l’indice trois, elle construit un élément d’ordre trois en degré 322 à partir d’un élément connu en degré 106.

**Quels détecteurs de Kervaire modulo trois survivent dans la suite spectrale d’Adams étudiée ?** Les candidats bⱼ survivent avec valeur finale non nulle exactement pour j = 0, 2 et 3. Ils détectent des éléments d’ordre trois dans les degrés 10, 106 et 322.

**Que certifie l’addition des quatre équations obtenues après avoir éteint les gardes 72 et 73 ?** Chaque variable apparaît deux fois modulo deux et il reste la constante un. Les douze clauses correspondantes interdisent donc que les deux gardes soient simultanément fausses.

## En mots simples

Un candidat peut disparaître parce qu’un test l’élimine ou parce qu’un autre élément vient l’effacer. Voir seulement qu’il a disparu ne permet pas de trancher entre ces deux causes. Pour tous les grands indices, la preuve détermine le sens de l’élimination. Pour le dernier indice qui survit, elle part d’un élément connu et corrige une application jusqu’à obtenir le témoin voulu.

## Résultat du manuscrit

M1, unique manuscrit de la famille, étudie des candidats à l’existence de classes d’applications stables entre sphères. La suite spectrale d’Adams modulo trois soumet chaque candidat standard $b_j$ à des tests successifs. Pour tout entier $j\geq 0$, $b_j$ survit avec une valeur non nulle à la page finale exactement pour $j\in\{0,2,3\}$. Pour chacun de ces trois indices, **au moins un** élément d’homotopie détecté a pour ordre additif trois. Son degré vaut $4\cdot 3^{j+1}-2$, soit respectivement 10, 106 et 322. La classification porte sur une famille indexée par un entier, au premier trois. Elle ne spécifie aucune taille d’instance SAT. [M1, p. 1, théorème 1.1] [Manuscrit original, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/paper.pdf)

Les indices 0, 1 et 2 relèvent de résultats antérieurs. Pour tout $j\geq4$, la preuve force une différentielle **sortante** sur le détecteur du candidat. La seule disparition après localisation aurait aussi permis une différentielle entrante, insuffisante pour l’exclure. Pour $j=3$, la construction part de l’élément connu en degré 106 et corrige une application pour la relever au spectre de Moore. Elle produit en degré 322 un élément non nul $\theta$ avec $3\theta=0$. [M1, p. 4, §1.3 ; p. 5, lemme 1.3 ; p. 39, théorème 5.1 ; p. 58, théorème 6.1]

L’étape réutilisable appartient au calcul de ces corrections. Des équations quadratiques sur le corps à trois éléments imposent que deux différentielles successives aient une composée nulle. En éliminant d’abord les colonnes des monômes quadratiques, on obtient des sommes de lignes qui imposent des équations affines aux paramètres. Chaque restriction nouvelle conserve toutes les différentielles admissibles et diminue la dimension affine, d’où l’arrêt. L’espace final peut encore contenir des paramètres qui violent les équations quadratiques. [M1, annexe A, p. 85, équation (A.33) et lemme A.4]

## Ce qui a débloqué

- **Familles** — construction, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Suivre les détecteurs modulo trois et traduire les corrections du relèvement en contraintes sur les différentielles.
- **Sphère d’accueil** — algèbre
- **Outil** — Exclusion par différentielle sortante et construction par relèvement pour le dernier indice survivant. — ancrage : « Pour les indices à partir de quatre, la preuve force une différentielle sortante. Pour l’indice trois, elle construit un élément d’ordre trois en degré 322 à partir d’un élément connu en degré 106. »
- **Hypothèse qui rend l’outil applicable** — Le relèvement part du représentant connu pour l’indice deux. — ancrage : « Pour $j=3$, la construction part de l’élément connu en degré 106 et corrige une application pour la relever au spectre de Moore. »
- **Forme d’obstacle levé** — Il fallait établir comment les candidats de grand indice disparaissent. — ancrage : « La seule disparition après localisation aurait aussi permis une différentielle entrante, insuffisante pour l’exclure. »
- **Ce que l’outil ne donne pas** — Les restrictions affines de l’annexe sont nécessaires mais peuvent laisser des paramètres inadmissibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 88](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kervaire-Invariant-Problem-at-the-Prime-Three-September-24-2026/paper.pdf#page=88)

Le tableau retient les travaux décisifs. [Relevé complet des 33 travaux](../../../laboratoire/02_LITERATURE/openai-math-309-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Steven Amelotte, *The fibre of the degree 3 map, Anick spaces and the double suspension* | 2020 | Identifie un représentant d’ordre trois en degré 106, point de départ du relèvement. (réf. 1, p. 60) | à verser |
| Michael A. Hill, Michael J. Hopkins et Douglas C. Ravenel, *On the nonexistence of elements of Kervaire invariant one* | 2016 | Fournit la norme équivariante, sa multiplication indexée et ses points fixes géométriques. (réf. 16, p. 16) | à verser |
| Haynes R. Miller, Douglas C. Ravenel et W. Stephen Wilson, *Periodic phenomena in the Adams–Novikov spectral sequence* | 1977 | Calcule les droites alpha et bêta nécessaires pour identifier ou exclure des classes. (réf. 26, p. 11) | à verser |
| Douglas C. Ravenel, *Complex Cobordism and Stable Homotopy Groups of Spheres* | 2004 | Donne les classes connues en petits degrés et les coordonnées intégrales du calcul. (réf. 32, p. 77) | à verser |
| Paul S. Selick, *A reformulation of the Arf invariant one mod p problem and applications to atomic spaces* | 1983 | Convertit la détection recherchée en un critère sur le spectre de Moore. (réf. 35, p. 58) | à verser |
| Hirosi Toda, *Extended p-th powers of complexes and applications to homotopy theory* | 1968 | Fournit la construction diagonale du cône adaptée aux puissances tronquées. (réf. 37, p. 63) | à verser |

## Ce qui résiste dans le laboratoire

Dans CYC-0028, on cherche à savoir si les deux gardes $p,q$ peuvent être fausses ensemble. Sur le témoin à 1 605 clauses, les deux égalités de parité à trois variables forcent alors une sortie commune à valoir à la fois zéro et un. La sonde du laboratoire conserve les clauses binaires après propagation. Ce résidu admet un modèle, et la sonde manque la conséquence $p\lor q$. [Rapport CYC-0028](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0028.md) · [Fichier DIMACS du témoin](../../../laboratoire/07_EXPERIMENTS/CYC-0028/tore-1605.cnf)

## Transfert et certificat recalculé

On transpose l’élimination des termes non linéaires au corps à **deux** éléments, cette fois avec des monômes pouvant atteindre le degré trois. À chaque clause on associe l’indicateur de sa violation. C’est le produit d’un facteur $1+x$ pour chaque littéral positif $x$ et d’un facteur $x$ pour chaque littéral négatif $\neg x$. Toute solution annule chacune de ces lignes et chacune de leurs sommes. Une somme égale au polynôme constant $1$ certifie donc la contradiction.

Après fixation des gardes 72 et 73 à zéro, l’élimination sur les clauses du fichier entier, monômes de plus haut degré en premier, retrouve les occurrences 297 à 308 (numérotation à partir de 1, hors en-tête). En notant $x,y,u,v,t$ les noms 74 à 78 dans cet ordre, les sommes obtenues par groupes sont les suivantes.

| Occurrences | Somme des indicateurs modulo deux |
|---|---|
| 297–298 | $x+y$ |
| 299–300 | $1+u+v$ |
| 301–304 | $x+y+t$ |
| 305–308 | $u+v+t$ |

Additionner les quatre lignes élimine chaque variable deux fois et laisse $1$. Ces douze clauses suffisent donc à certifier $p\lor q$. En contre-épreuve, l’énumération des 32 valeurs de $(x,y,u,v,t)$ sur ces douze clauses donne respectivement **0, 4, 4 et 8** prolongements pour les gardes 00, 01, 10 et 11. Ces effectifs portent sur le fragment frais. La contradiction du cas 00 vaut pour le fichier entier puisqu’il contient les douze clauses. [Construction du témoin par l’équipe C](../../../laboratoire/03_EXPLORATION/TEAM_C/CYC-0028.md)

**Verdict.** Le lemme A.4 fournit une manière de retrouver automatiquement un certificat de la conséquence manquée sur ce témoin. Le passage au corps binaire et aux clauses cubiques relève de notre adaptation. Une élimination qui laisse subsister des termes non linéaires peut rester muette sur d’autres contradictions. La redécouverte des 25 auxiliaires après modification de toutes les sondes et le coût de cette modification restent à vérifier.

**Contrôles.** Lecture ciblée du texte paginé, notamment des pages PDF 1–5, 39, 58, 72 et 85–87. L’énoncé principal et le lemme A.4 ont été relus sur les images des pages 1 et 85. Les degrés, le sens de la différentielle et le quantificateur existentiel sur l’ordre ont été contrôlés. Le calcul binaire et l’énumération ont été exécutés sur les clauses locales. Les tables topologiques du manuscrit n’ont pas été reproduites. L’index Lean fourni ne comporte pas d’entrée Kervaire et aucune compilation locale n’a été effectuée. La contre-lecture est celle du même lecteur, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-309/README.md`](../../../fiches/openai-math-309/README.md)
