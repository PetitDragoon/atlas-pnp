---
aliases:
  - "Le permanent exige un nombre quadratique de sites ternaires dans la glace pondérée"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-borne-quadratique-sites-ternaires.md"
---

# Le permanent exige un nombre quadratique de sites ternaires dans la glace pondérée

Statut — Complément mathématique au résultat de CYC-0042 sur le tore Ih.  
Relevé — 2026-11-28  
Mots-clés — glace pondérée, permanent, sites ternaires, dimension affine, projections signées, coefficients, polytope de Birkhoff  
Concepts — modele, borne, comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Combien de sites à trois états faut-il pour représenter toutes les permutations, même si les sites à deux états sont gratuits ?** Dans la composante qui porte le permanent, chaque liaison de l’arbre couvrant impose une égalité indépendante. La dimension disponible borne le nombre de directions indépendantes des exposants et impose au moins m(m−2) sites ternaires pour m ≥ 3.

**Pourquoi une projection du permanent exige-t-elle au moins m(m−2) sites ternaires de glace ?** L’irréductibilité du permanent concentre ses monômes dans une composante de liaisons variables. Avec t sites ternaires, l’arbre couvrant y laisse au plus t+1 dimensions affines. Les matrices de permutation exigent (m−1)² dimensions.

**Les constantes négatives ou les sites binaires gratuits changent-ils l’ordre de cette borne ?** Pour m ≥ 3, le minimum reste compris entre m(m−2) et 2m(m−2), avec constantes rationnelles signées ou non négatives et sans borne sur les sites binaires. Le facteur deux entre les bornes reste à résoudre.

## En mots simples

Un montage doit représenter tous les choix qui associent chaque ligne à une colonne différente. Ces choix varient dans un nombre de directions qui croît comme le carré du nombre de lignes. Ils doivent tous tenir dans une même partie connectée du montage. Une fois les liaisons prises en compte, le nombre de directions disponibles y dépasse d’au plus une unité le nombre de sites à trois états. Des poids négatifs peuvent effacer des termes sans créer de directions nouvelles.

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — algèbre
- **Outil** — Comparer la dimension affine disponible sur un arbre couvrant à celle des exposants du permanent (§ L’obstruction générale). — ancrage : « Sur un arbre couvrant la composante, chaque liaison impose une égalité indépendante entre les indicatrices de ses extrémités. »
- **Hypothèse qui rend l’outil applicable** — L’irréductibilité concentre tous les monômes utiles dans une seule composante de liaisons variables (§ L’obstruction générale). — ancrage : « Le permanent générique étant irréductible, une seule composante doit porter tous ses monômes, à un facteur scalaire près. »
- **Forme d’obstacle levé** — Minorer le nombre de sites à trois états même quand des coefficients s’annulent (§ L’obstruction générale). — ancrage : « Les signes peuvent annuler des termes, ce qui laisse les exposants survivants dans ce même espace. »
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**Aucune famille sous-quadratique n’existe dans le modèle de CYC-0042.** Pour le permanent générique d’ordre m ≥ 3, le nombre minimal de sites ternaires est compris entre **m(m−2)** et **2m(m−2)**. Cet intervalle vaut séparément avec des constantes rationnelles signées ou avec des constantes rationnelles positives ou nulles. La période et le nombre de sites binaires peuvent être arbitraires. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats|Modèle et résultat antérieur]]

## L’obstruction générale

Pour analyser une projection, regardons toutes les orientations dont le produit individuel est non nul avant les éventuelles annulations. Quand une liaison garde la même direction dans toutes ces orientations, les choix de ses deux côtés sont compatibles d’office. Les composantes reliées par les liaisons qui peuvent changer de sens donnent ainsi une factorisation exacte du polynôme. Le permanent générique étant irréductible, une seule composante doit porter tous ses monômes, à un facteur scalaire près.

Dans cette composante, représenter un site binaire par deux indicatrices d’états de somme 1 donne un degré de liberté affine. Un site ternaire en donne deux. Sur un arbre couvrant la composante, chaque liaison impose une égalité indépendante entre les indicatrices de ses extrémités. On le voit en enlevant successivement les feuilles. Si la composante contient t sites ternaires, il reste donc au plus t+1 dimensions. L’exposant de chaque variable dans un terme est une somme d’indicatrices locales. Les signes peuvent annuler des termes, ce qui laisse les exposants survivants dans ce même espace.

Or les exposants du permanent sont les matrices de permutations, dont l’enveloppe affine a dimension (m−1)². Ainsi (m−1)² ≤ t+1. La démonstration fournit les (m−1)² différences indépendantes par des échanges sur deux lignes et deux colonnes. La dimension classique est aussi celle du polytope de Birkhoff. [Paffenholz, *Faces of Birkhoff polytopes*](https://www.math.kth.se/math/GRU/2012.2013/SF2742/texter/Birkhoff.pdf)

## Comptage dans le montage publié

Le montage C de période 2m+4 déclarait 2m(m−1) sites ternaires. À m ≥ 2, les m premiers choix de ligne et les m derniers choix de colonne avant la sortie ont déjà un signal imposé. À chacun, l’état vide est inaccessible. Les 2m suppressions ramènent le nombre de sites ternaires à 2m(m−2). Chaque état qui reste sur un site ternaire est atteint par une permutation explicite. Enlever cet état sans modifier les autres poids supprime un monôme de coefficient 1. Le décompte exact en période donnée concerne ce câblage et ces poids.

| Ordre | Borne inférieure générale | Sites ternaires déclarés | Sites ternaires effectivement utilisés | Monômes, tous de coefficient 1 |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 1 |
| 2 | 0 | 4 | 0 | 2 |
| 3 | 3 | 12 | 6 | 6 |
| 4 | 8 | 24 | 16 | 24 |
| 5 | 15 | 40 | 30 | 120 |
| 6 | 24 | 60 | 48 | 720 |

Le programme reconstruit le tore physique entier et compare les deux dictionnaires de coefficients, avant et après élagage, au dictionnaire des permutations. Il sonde individuellement les états des cases de calcul jusqu’à l’ordre 4. À l’ordre 3, une boucle ajoutée dans le fond donne deux réalisations par monôme. Avec les poids 2 et −1, chaque coefficient vaut 1 après collecte. Avec 1 et −1, les six coefficients s’annulent. [Programme](../../../experiences/glace_borne_sites_ternaires.py) · [Résultats numériques](../../../laboratoire/07_EXPERIMENTS/RESULTS/glace-borne-sites-ternaires.json)

## Ce que la recherche de construction a appris

Un essai indépendant de routage sur quatre fils atteint bien les 24 permutations. Ses 64 réglages donnent toutefois un coefficient 2 pour seize permutations et 4 pour les huit autres, même avec un marquage idéal des destinations. Un facteur de normalisation commun ne les corrige pas. La preuve de dimension couvre aussi les routages qui essaieraient de compenser ces multiplicités avec des signes. [Recherche constructive](../../../laboratoire/07_EXPERIMENTS/glace-ternaires-suite/a.md) · [Recherche d’obstruction](../../../laboratoire/07_EXPERIMENTS/glace-ternaires-suite/b.md) · [Recomptage indépendant](../../../laboratoire/07_EXPERIMENTS/glace-ternaires-suite/c.md)

L’ordre quadratique est déterminé. Le minimum exact, dans l’intervalle d’un facteur deux ci-dessus, reste ouvert. Les deux optima correspondant aux constantes non négatives et signées pourraient différer à cette échelle. [Contre-examen et audit](../../../laboratoire/05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-glace-ponderee-seuil-trois-etats|Deux états locaux se factorisent, trois suffisent pour le permanent]] (résout la question de la croissance du nombre de sites ternaires laissée ouverte dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-borne-quadratique-sites-ternaires.md`](../../../fiches/2026-11-28-glace-borne-quadratique-sites-ternaires.md)
