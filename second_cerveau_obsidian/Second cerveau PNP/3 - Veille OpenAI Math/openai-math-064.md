---
aliases:
  - "Famille 064 · Quand le nombre de Milnor reste constant, tous les niveaux se correspondent"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-064/README.md"
---

# Famille 064 · Quand le nombre de Milnor reste constant, tous les niveaux se correspondent

Statut — Fiche de lecture ciblée de prépublication. Aucun appui établi pour les conclusions P/NP du laboratoire.

Relevé — 2026-11-28

Mots-clés — singularité de surface, nombre de Milnor, trivialité topologique à droite, projection booléenne

Concepts — promesse, modele, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Quand la déformation d’une équation de surface permet-elle de suivre tous ses niveaux en conservant leur valeur ?** Le manuscrit suppose que l’origine reste un point critique isolé et que le nombre de sphères d’un niveau lisse voisin reste constant. Sur un disque plus petit, un changement continu de coordonnées, inversible et dépendant du paramètre, transporte chaque point vers le niveau de même valeur.

**Quel invariant constant assure la trivialité topologique à droite dans la déformation de singularités de surface étudiée ?** La famille holomorphe à un paramètre conserve le nombre de Milnor. Le changement local de coordonnées identifie les niveaux de la fonction pour une même valeur.

**Quelle propriété des fibres le cycle 38 doit-il préserver pour projeter un bloc de clauses ?** Pour chaque affectation publique, il conserve l’existence d’un prolongement privé. Le transfert demanderait de coder ces fibres discrètes par les niveaux d’une famille satisfaisant l’hypothèse sur le nombre de Milnor.

## En mots simples

On déforme une équation de surface et l’on veut suivre les points qui donnent une valeur choisie. Près du point singulier, un niveau lisse voisin se décrit par un bouquet de sphères. On suppose que leur nombre reste constant pendant la déformation. Sur un voisinage plus petit, un même changement de coordonnées permet alors de suivre à la fois toutes les valeurs. Il varie continûment avec le paramètre.

## Ce qui a débloqué

- **Familles** — invariants, transformation
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Dans le cas central non log canonique, obtenir une résolution simultanée puis redescendre au disque initial. — ancrage : « Elle permet d’obtenir une résolution simultanée après un changement fini du paramètre, puis de redescendre la trivialisation au disque initial. »
- **Hypothèse qui rend l’outil applicable** — Conserver le point critique isolé et son nombre de Milnor pour tout paramètre du disque. — ancrage : « que l’origine est un point critique isolé de $f_t$ et que $\mu(f_t,0)=\mu(f_0,0)$. »
- **Forme d’obstacle levé** — Suivre tous les niveaux par un changement de coordonnées continu avec le paramètre. — ancrage : « Dans M1, un changement de coordonnées envoie bijectivement chaque niveau complexe sur le niveau de même valeur. »
- **Ce que l’outil ne donne pas** — L’énoncé géométrique ne donne pas les coûts du codage et de la lecture dans le problème discret.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/main.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 28 travaux](../../../laboratoire/02_LITERATURE/familles-de-surfaces-a-nombre-de-milnor-constant-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Okuma, *On $(-P\cdot P)$-constant deformations of Gorenstein surface singularities* | 2004 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/03-invariant.tex#L30) Conventions d’intersection et critère de résolution simultanée par constance du carré logarithmique. | à verser |
| Langer, *Logarithmic orbifold Euler numbers of surfaces with applications* | 2003 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/build/sections/09-surface-estimates.tex#L71) Inégalité logarithmique de surface qui borne le carré d’intersection par la caractéristique d’Euler. | à verser |

## Ce que démontre le manuscrit

M1 est l’unique manuscrit de la famille. Près d’un point singulier, un niveau lisse voisin d’une fonction a le type d’homotopie d’un bouquet de sphères. Le nombre de Milnor $\mu$ compte ces sphères. Si l’on déforme continûment les coefficients d’une équation de surface, garder ce nombre suffit-il à suivre chaque niveau de la fonction par un changement continu de coordonnées ? M1 répond par l’affirmative lorsque la déformation dépend holomorphiquement d’un paramètre complexe. [M1, p. 2, introduction et théorème 1.1]. [Prépublication d’OpenAI du 24 septembre 2026, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Topological-triviality-of-mu-constant-families-of-surface-singularities-September-24-2026/main.pdf)

Soit $f_t(x)=F(x,t)$, où $x$ possède trois coordonnées complexes et $t$ appartient à un disque $\Delta$ centré en zéro. On suppose $F$ holomorphe et, **pour tout** $t\in\Delta$, que $f_t(0)=0$, que l’origine est un point critique isolé de $f_t$ et que $\mu(f_t,0)=\mu(f_0,0)$. Après restriction du disque et des voisinages, il existe un homéomorphisme $\Phi(x,t)=(\phi_t(x),t)$ qui fixe la section des origines, vérifie $\phi_0=\mathrm{id}$ et satisfait

$$f_t(\phi_t(x))=f_0(x).$$

Ainsi un point du niveau de valeur $c$ à l’instant zéro est envoyé sur le niveau de même valeur à l’instant $t$. Le changement de coordonnées et son inverse dépendent continûment du couple $(x,t)$. Le théorème porte sur tout le disque restreint du paramètre d’origine. Ses données sont des germes de fonctions, c’est-à-dire leur comportement sur un voisinage arbitrairement petit de la section. L’énoncé ne fixe aucune longueur d’entrée en bits. [M1, p. 2, théorème 1.1]

Dans la branche où la surface centrale est non log canonique, la preuve compare numériquement des surfaces supplémentaires apparues dans une résolution. La somme de leurs caractéristiques d’Euler à supports compacts, prises hors du bord, plus une correction positive ou nulle, vaut zéro. Une inégalité de surface montre que chaque caractéristique est positive ou nulle et majore, après multiplication par trois, un carré d’intersection lui-même positif ou nul. Chaque carré vaut donc zéro. Cette annulation donne la constance de l’invariant logarithmique de Wahl. Elle permet d’obtenir une résolution simultanée après un changement fini du paramètre, puis de redescendre la trivialisation au disque initial. Le manuscrit traite séparément le cas de multiplicité centrale deux et le cas log canonique. [M1, p. 4, comparaison numérique], [M1, p. 21–22, théorème 7.3], [M1, p. 27–28, proposition 10.1 et §10.1]

**Calcul de contrôle sur un exemple choisi pour cette fiche.** Pour $f_t(x,y,z)=(x+ty)^2+y^2+z^2$, les dérivées spatiales sont $2(x+ty)$, $2t(x+ty)+2y$ et $2z$. Elles engendrent l’idéal $(x,y,z)$ pour tout $t$. Le quotient de l’anneau des germes par cet idéal se réduit aux constantes et a dimension complexe $1$, donc $\mu=1$. Le changement $\phi_t(x,y,z)=(x-ty,y,z)$ donne directement $f_t(\phi_t(x,y,z))=x^2+y^2+z^2$. Le calcul contrôle le sens de la composition dans le théorème. [M1, p. 2, définition de $\mu$ et théorème 1.1]

## Ce que le rapprochement permet de conclure

**Fait du laboratoire.** Le cycle 38 remplace 871 clauses d’un bloc par deux clauses qui décrivent exactement les valeurs autorisées à trois ports. Pour le premier port faux, les deux autres doivent être égaux. Pour le premier port vrai, ils sont libres. Sur le fichier canonique, le rapport indique que les formules avant et après remplacement donnent la même réponse sur les $2^{12}=4\,096$ affectations publiques. [Rapport du cycle 38, « Référence de projection et coûts séparés »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

**Inférence de transfert.** Les deux travaux comparent les fibres d’une application. Dans M1, un changement de coordonnées envoie bijectivement chaque niveau complexe sur le niveau de même valeur. Dans le cycle 38, la fibre d’une affectation publique est l’ensemble de ses prolongements privés qui satisfont les clauses. Le cycle demande de préserver son caractère vide ou non vide. Pour utiliser M1, il faudrait encoder ces fibres booléennes par des niveaux de germes, prouver l’équivalence des deux tests de non-vacuité et établir la constance de $\mu$ le long d’une déformation holomorphe. Pour une conclusion de complexité, il faudrait aussi borner le coût du codage et celui de la lecture de la réponse en fonction de la taille du fichier. Ces étapes manquent. **Verdict — aucun appui établi pour le cycle 38 ni pour une décision générale de SAT.**

**Portée des contrôles.** Lecture ciblée du texte paginé, p. 1–5, 21–22 et 27–28, et confrontation aux pages PDF 2, 4 et 28 rendues à 200 ppp. La contre-lecture a porté sur la constance pour tout le disque, les signes dans l’annulation, les deux branches de preuve et le retour au paramètre d’origine. Le calcul d’exemple est propre à la fiche. La recherche du titre et du chemin du manuscrit dans l’index de formalisation fourni n’a donné aucune entrée. Aucune compilation Lean ni reproduction des expériences du laboratoire n’a été effectuée. La vérification des résultats géométriques invoqués et l’audit par un lecteur indépendant restent ouverts.

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-064/README.md`](../../../fiches/openai-math-064/README.md)
