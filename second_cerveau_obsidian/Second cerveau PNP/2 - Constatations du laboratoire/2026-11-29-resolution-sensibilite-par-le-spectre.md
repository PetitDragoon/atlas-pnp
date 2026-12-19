---
aliases:
  - "Résolution · Une fonction booléenne sensible à peu de bits isolés l’est-elle aussi à peu de groupes de bits ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md"
---

# Résolution · Une fonction booléenne sensible à peu de bits isolés l’est-elle aussi à peu de groupes de bits ?

Statut — Résultat publié (Huang, *Annals of Mathematics*, 2019), lu dans le rendu HTML d’arXiv, version 2, par un agent Claude le 29 novembre 2026.  
Relevé — 2026-11-29  
Mots-clés — conjecture de sensibilité, sensibilité, sensibilité par blocs, degré d’une fonction booléenne, sous-graphe induit de l’hypercube, Gotsman–Linial, matrice signée, valeurs propres, entrelacement de Cauchy, spectral, algébrisation, gros ensemble forcé de contenir un point très connecté  
Concepts — transfert, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses
**Comment montrer qu’une fonction booléenne qui change de valeur pour peu de bits isolés change aussi de valeur pour peu de groupes de bits disjoints ?** En passant par le degré. Depuis 1992, on savait que l’énoncé revient à un problème de graphes : tout ensemble de sommets du cube un peu plus grand que la moitié contient un sommet ayant beaucoup de voisins dans l’ensemble. Huang résout ce problème de graphes par l’algèbre linéaire, ce qui donne une borne polynomiale entre les deux mesures.

**Que démontre Huang avec une matrice signée de l’hypercube et le théorème d’entrelacement de Cauchy ?** Tout sous-graphe induit du cube de dimension n sur 2ⁿ⁻¹ + 1 sommets a un degré maximal au moins √n. Il en tire s(f) ≥ √deg(f) pour toute fonction booléenne f, puis bs(f) ≤ s(f)⁴.

**Que la méthode ne donne-t-elle pas ?** L’exposant optimal. Les meilleures séparations connues entre s et bs sont quadratiques, et la borne obtenue est de degré quatre. Huang suggère d’appliquer la méthode spectrale directement aux fonctions booléennes, ce qui n’est pas fait dans l’article.

## En mots simples

On mesure de deux façons la fragilité d’une fonction : le nombre de bits qui, retournés seuls, changent la réponse, et le nombre de groupes de bits qui, retournés ensemble, la changent. La seconde mesure est toujours au moins égale à la première. Pendant près de trente ans, on n’a pas su montrer qu’elle ne peut pas être démesurément plus grande. Le problème se ramenait à une question sur les cubes : un ensemble de sommets un peu plus gros que la moitié contient-il forcément un sommet entouré de beaucoup de voisins de l’ensemble ? La réponse est venue en attachant au cube un tableau de nombres bien choisi, dont les valeurs caractéristiques sont toutes connues.

## Ce qui a débloqué

- **Familles** — spectral, algébrisation
- **Sphère de départ** — complexité et algorithmes (mesures de complexité des fonctions booléennes)
- **Transformation** — en deux temps : Gotsman et Linial (1992) ramènent la conjecture à un problème de sous-graphes induits du cube ; Huang remplace la matrice d’adjacence du cube par une matrice de même support dont certains coefficients valent −1
- **Sphère d’accueil** — algèbre (algèbre linéaire, spectre des matrices symétriques), combinatoire et graphes (étape intermédiaire : sous-graphes induits du cube)
- **Outil** — matrice signée Aₙ avec Aₙ² = nI, donc de spectre ±√n chacun de multiplicité 2ⁿ⁻¹ ; théorème d’entrelacement de Cauchy pour une sous-matrice principale — ancrage : « Lemme 2.1 (entrelacement de Cauchy) appliqué à la sous-matrice principale de H sur m = 2ⁿ⁻¹ + 1 sommets : λ₁(A_H) ≥ λ₂ⁿ⁻¹(Aₙ) = √n. »
- **Hypothèse qui rend l’outil applicable** — le sous-graphe a strictement plus de la moitié des sommets, si bien que sa sous-matrice hérite d’une valeur propre au moins √n ; les signes ne changent que le spectre, pas les adjacences, donc la plus grande valeur propre borne encore le degré maximal — ancrage : « Dès que le groupe dépasse la moitié du cube, sa sous-matrice conserve une valeur propre au moins égale à cette racine. »
- **Forme d’obstacle levé** — il fallait montrer qu’un ensemble à peine plus grand que la moitié contient un point très connecté, alors qu’on savait seulement garantir une connexion logarithmique en la dimension — ancrage : « L’écart entre log n et √n est resté ouvert. »
- **Ce que l’outil ne donne pas** — l’exposant optimal entre sensibilité et sensibilité par blocs, ni une méthode qui s’applique directement à la fonction booléenne
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Comment la preuve marche

1. Lemme 2.2 : la suite A₁ = [[0,1],[1,0]], Aₙ = [[Aₙ₋₁, I], [I, −Aₙ₋₁]] vérifie Aₙ² = nI par récurrence. Comme la trace est nulle, √n et −√n ont chacun la multiplicité 2ⁿ⁻¹.
2. En remplaçant chaque −1 par 1, on retrouve la matrice d’adjacence du cube Qⁿ : Aₙ est nulle hors des arêtes.
3. Lemme 2.3 : pour un graphe H et une matrice symétrique à coefficients dans {−1, 0, 1}, nulle hors des arêtes de H, le degré maximal de H majore la plus grande valeur propre. La preuve lit la plus grande coordonnée d’un vecteur propre.
4. Lemme 2.1 (entrelacement de Cauchy) appliqué à la sous-matrice principale de H sur m = 2ⁿ⁻¹ + 1 sommets : λ₁(A_H) ≥ λ₂ⁿ⁻¹(Aₙ) = √n. D’où le théorème 1.1, Δ(H) ≥ √n.
5. Théorème 1.4 par l’équivalence de Gotsman et Linial (théorème 1.3) : s(f) ≥ √deg(f). Avec bs(f) ≤ deg(f)² (Tal, après Nisan et Szegedy), théorème 1.5 : bs(f) ≤ s(f)⁴.

La borne est atteinte quand n est un carré parfait, par une construction de Chung, Füredi, Graham et Seymour (1988).

## Travaux antérieurs employés

Liste établie d’après la [bibliographie de Huang, version 2](https://arxiv.org/html/1907.00847v2), les théorèmes 1.1 à 1.5 et le lemme 2.1. Les lignes sur les cas d’égalité précisent où les bornes sont atteintes.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| F. Chung, Z. Füredi, R. Graham et P. Seymour, *On induced subgraphs of the cube* | 1988 | Le degré maximal de leur construction est la racine carrée de la dimension arrondie à l’entier supérieur. Elle donne le cas d’égalité du théorème 1.1 quand la dimension est un carré. | à verser |
| S. Fisk, *A very short proof of Cauchy’s interlace theorem for eigenvalues of Hermitian matrices* | 2005 | Le lemme 2.1 renvoie à cette preuve directe de l’entrelacement. Huang applique l’inégalité à la sous-matrice des sommets retenus. | à verser |
| C. Gotsman et N. Linial, *The equivalence of two problems on the cube* | 1992 | Le théorème 1.3 transporte la borne de degré maximal du sous-graphe vers la sensibilité de la fonction. | à verser |
| P. Hatami, R. Kulkarni et D. Pankratov, *Variations on the Sensitivity Conjecture* | 2011 | L’exemple 5.2, cité après le théorème 1.4, donne une conjonction de disjonctions qui atteint l’égalité entre sensibilité et racine du degré. | à verser |
| N. Nisan et M. Szegedy, *On the degree of Boolean functions as real polynomials* | 1992 | Après le théorème 1.4, Huang rappelle leur majoration de la sensibilité par blocs par deux fois le carré du degré. La ligne suivante donne la version qu’il applique. | à verser |
| A. Tal, *Properties and applications of boolean function composition* | 2013 | La majoration par le carré du degré, sans facteur deux, donne la borne de degré quatre du théorème 1.5. | à verser |

## Ce qui avait échoué avant

- Chung, Füredi, Graham et Seymour (1988) : tout sous-graphe induit sur plus de 2ⁿ⁻¹ sommets a un degré maximal au moins (1/2 − o(1)) log₂ n. Ils construisent aussi l’exemple de degré ⌈√n⌉, qui montre que √n serait optimal. L’écart entre log n et √n est resté ouvert.
- Meilleure borne supérieure de bs en fonction de s avant 2019 : exponentielle, O(e^{s(f)} √s(f)) (Kenyon et Kutin).
- Ces bornes étaient des tentatives arrêtées, pas des impossibilités : aucune barrière n’interdisait une borne polynomiale.

## Sources

- Hao Huang, « Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture », *Annals of Mathematics* 190 (2019), 949–955 ; [arXiv 1907.00847](https://arxiv.org/abs/1907.00847), version 2, sections 1 à 3 `[lu]` (rendu HTML d’arXiv, par un agent).
- C. Gotsman et N. Linial (1992), équivalence citée comme théorème 1.3 de Huang `[résumé seulement]`.
- Fiches voisines du carnet : [[3 - Veille OpenAI Math/openai-math-132|famille 132, sensibilité par blocs]] et [[3 - Veille OpenAI Math/openai-math-127|famille 127, influence et degré de seuil]].

## Autres questions

**Si l’on garde un sommet de plus que la moitié d’un cube, combien de voisins peut-on garantir à au moins un des sommets gardés ?** Le nombre maximal de voisins est au moins égal à la racine carrée de la dimension. Dès que le groupe dépasse la moitié du cube, sa sous-matrice conserve une valeur propre au moins égale à cette racine. Le degré maximal du groupe majore cette valeur.

## Liaisons

- compare : [[3 - Veille OpenAI Math/openai-math-132|Famille 132 · Quand retourner un groupe de bits change le résultat]] (compare la conjecture de sensibilité résolue par le spectre aux définitions de sensibilité par blocs de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md`](../../../fiches/2026-11-29-resolution-sensibilite-par-le-spectre.md)
