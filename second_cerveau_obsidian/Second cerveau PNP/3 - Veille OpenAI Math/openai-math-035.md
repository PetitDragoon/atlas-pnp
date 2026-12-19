---
aliases:
  - "Famille 035 · Quand un diviseur sur une variété de dimension trois définit une application vers une courbe"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-035/README.md"
---

# Famille 035 · Quand un diviseur sur une variété de dimension trois définit une application vers une courbe

Statut — Aucun appui établi pour une conclusion du laboratoire P/NP  
Relevé — 2026-11-28  
Mots-clés — abondance, dimension numérique, semi-amplitude, caractéristique positive  
Concepts — promesse, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Quand des degrés positifs ou nuls sur les courbes garantissent-ils assez de sections pour définir partout une application vers une courbe ?** Pour les paires de dimension trois décrites dans M1, la dimension numérique un et la caractéristique strictement supérieure à trois entrent dans la garantie. Si la dimension nef valait trois, un entier positif fixe devrait être divisible par des puissances arbitrairement grandes de la caractéristique.

**Sous quelles hypothèses un diviseur adjoint de dimension numérique un est-il semi-ample en dimension trois ?** M1 traite les paires log canoniques projectives de dimension trois sur un corps algébriquement clos de caractéristique supérieure à trois. Le diviseur K+B est rationnellement Cartier et nef.

**La semi-amplitude seule peut-elle séparer une formule avec double allumage d’une formule sans double allumage ?** Si les deux images vérifient toutes les hypothèses du théorème, elles sont toutes deux semi-amples. Il faudrait un invariant qui puisse prendre des valeurs différentes sur ces deux entrées.

## En mots simples

Les degrés mesurés sur les courbes imposent une condition numérique. Il reste à trouver des sections qui, ensemble, ne s’annulent nulle part. La preuve examine ce qui arriverait si la dimension détectée par les courbes était trop grande. Un même entier strictement positif devrait alors être divisible par des entiers qui finissent par le dépasser.

## Ce qui a débloqué

- **Familles** — contradiction, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire le cas géométrique restant en une divisibilité impossible.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — M1 reprend l’obstruction de M2 sur un diviseur auxiliaire. — ancrage : « Dans ce cas hypothétique, M1 construit, en contrôlant les composantes de $B$, un diviseur auxiliaire $D$ auquel s’applique l’obstruction de M2. »
- **Hypothèse qui rend l’outil applicable** — Le cas à exclure impose la divisibilité par la caractéristique dans le groupe considéré. — ancrage : « Le groupe des fibrés en droites sur son voisinage formel ponctué serait divisible par $p$. »
- **Forme d’obstacle levé** — Il fallait exclure la divisibilité répétée d’un degré entier strictement positif. — ancrage : « La divisibilité répétée imposerait $p^n\mid d$ pour tout $n\geq1$. »
- **Ce que l’outil ne donne pas** — Un coût de construction des sections à partir de données finies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Du nombre d’intersection aux sections globales

**M1, le résultat avec bord.** Sur une variété projective $X$ de dimension trois, on étudie le diviseur $L=K_X+B$, somme du diviseur canonique et d’un bord $B$. Dire que $L$ est *nef* signifie que son degré sur chaque courbe est positif ou nul. Deux nombres d’intersection précisent l’hypothèse de dimension numérique un. Pour un diviseur de Cartier ample $H$, on a $L\cdot H^2>0$ et $L^2\cdot H=0$. Peut-on en déduire l’existence de sections qui définissent une application partout sur $X$ ? [M1, p. 1, introduction]

Oui, pour toute paire log canonique projective $(X,B)$ sur un corps algébriquement clos de caractéristique $p>3$, avec $X$ normale, $B$ effectif à coefficients rationnels et $L$ $\mathbb Q$-Cartier, nef et de dimension numérique un. Il existe alors un entier $m>0$ tel que $mL$ soit de Cartier et que ses sections globales l’engendrent en tout point. C’est la *semi-amplitude*. Le même $m$ convient sur tout $X$, mais l’énoncé permet qu’il dépende de la paire. Les coefficients de $B$ peuvent prendre toutes les valeurs rationnelles compatibles avec la log-canonicité. [M1, p. 1, théorème 1.1] [PDF de M1, 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/paper.pdf)

**M2, le cas terminal et l’obstruction réutilisée.** Sur un corps satisfaisant les mêmes hypothèses, soit $X$ une variété normale, projective, $\mathbb Q$-factorielle, de dimension trois, à singularités terminales. Si $K_X$ est nef et de dimension numérique un, un multiple de Cartier positif de $K_X$ admet au moins deux sections globales indépendantes. La dimension de Kodaira vaut un et $K_X$ est semi-ample. Géométriquement, un multiple de $K_X$ provient d’un diviseur ample sur une courbe projective normale, par un morphisme à fibres connexes. [M2, p. 1, théorème 1.1 et paragraphe suivant] [PDF de M2, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/paper.pdf)

M1 étend le résultat aux paires log canoniques en reprenant une contradiction de M2. Après passage à un corps non dénombrable, il reste à exclure que la *dimension nef* vaille trois alors que la *dimension numérique* vaut un. Dans ce cas hypothétique, M1 construit, en contrôlant les composantes de $B$, un diviseur auxiliaire $D$ auquel s’applique l’obstruction de M2. Le groupe des fibrés en droites sur son voisinage formel ponctué serait divisible par $p$. Or un degré entier sur ce groupe prend la valeur $d=D\cdot H^2>0$ sur la classe de $H$. La divisibilité répétée imposerait $p^n\mid d$ pour tout $n\geq1$. Prendre $p^n>d$ donne la contradiction. L’extension du corps et le passage à un modèle terminal servent à la preuve de M1. Le théorème s’applique sur le corps initial. [M1, p. 3, th. 2.1, p. 4, prop. 2.3, p. 12, prop. 6.1 et p. 15, conclusion] [M2, p. 42, prop. 6.6 et p. 43, prop. 6.8, éq. 6.15]

## Épreuve de transfert au cycle des deux lampes

**Fait du laboratoire.** Dans CYC-0018, l’entrée est une liste finie de clauses. Chacune de deux sorties $U,V$ est allumée dans la moitié des modèles. Il faut décider si les deux peuvent être allumées ensemble. Une réduction de 3-SAT donne autant de doubles allumages que la formule source a de solutions. Un décideur uniforme polynomial pour toutes les entrées promises équivaudrait donc à P = NP. [Démonstration de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Test recalculé.** Pour les deux formules de la fiche locale, j’ai énuméré les 16 choix de trois bits et de $U$. On pose $V=U$ si la formule est vraie et $V=1-U$ sinon. Pour $a\land b\land c\land a$, les nombres de sorties $00,01,10,11$ sont respectivement $(1,7,7,1)$. Remplacer le dernier $a$ par $\neg a$ donne $(0,8,8,0)$. Les entrées satisfont la même promesse et exigent deux réponses différentes. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle des lampes]]

**Inférence et verdict.** Le rapprochement porte sur l’existence d’un témoin global sous des hypothèses données. Chez M1, toutes les paires qui satisfont les hypothèses donnent une réponse positive à la question de semi-amplitude. Ce prédicat seul ne peut donc distinguer les deux montages du test si leur traduction respecte les hypothèses dans les deux cas. Un transfert demanderait une construction qui conserve la réponse oui/non, une représentation finie des données géométriques et un coût polynomial dans la longueur des clauses. Les théorèmes ne fixent ni cette représentation ni une borne sur le coût de calcul du multiple ou de ses sections. **Aucun appui établi pour décider la coïncidence des lampes ou trancher P contre NP.**

**Portée de la vérification.** Lecture ciblée des textes paginés de M1 (p. 1–5, 12 et 15) et M2 (p. 1–4 et 42–44). Contrôle visuel à 200 dpi de M1 p. 1 et 3 et de M2 p. 1 et 43. La contre-lecture a porté sur le quantificateur de $m$, le seuil strict de caractéristique et les deux notions de dimension. L’index de formalisation fourni à la révision citée ne répertorie aucun des deux titres. Aucune compilation Lean locale. Un seul agent a effectué cette lecture et le recalcul booléen. Les preuves géométriques restent sans audit indépendant dans cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où ils emploient ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 31 travaux](../../../laboratoire/02_LITERATURE/openai-math-035-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Abundance in numerical dimension one for terminal threefolds in positive characteristic* | 2026 | Fournit l’obstruction sur le voisinage formel ponctué du cycle préparé, réutilisée pour les paires avec bord. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/build/sections/torsion.tex#L138) | [[3 - Veille OpenAI Math/openai-math-035\|Famille 035]] |
| Zheng Xu, *Note on the Three-Dimensional Log Canonical Abundance in Characteristic >3* | 2024 | Traite le cas où la dimension nef est au plus deux après élimination du cas restant. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/build/sections/cycle.tex#L250) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/build/sections/cartier.tex#L594) | à verser |
| Zheng Xu, *Abundance for Threefolds in Positive Characteristic When ν=2* | 2026 | Fournit les réductions du programme partiel et les résultats d’abondance qui s’appliquent après celles-ci. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/build/sections/foundations.tex#L112) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/build/sections/preparation.tex#L487) | à verser |
| Quentin Posva, *Abundance for slc Surfaces over Arbitrary Fields* | 2023 | Donne l’abondance des surfaces semi-log-canoniques pour trivialiser un multiple sur le bord. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Log-abundance-in-numerical-dimension-one-for-threefolds-in-positive-characteristic-October-5-2026/build/sections/torsion.tex#L151) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/build/sections/preparation.tex#L616) | à verser |
| Nicholas M. Katz, *Nilpotent Connections and the Monodromy Theorem: Applications of a Result of Turrittin* | 1970 | Donne la descente de Cartier pour les connexions en caractéristique positive. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abundance-in-numerical-dimension-one-for-terminal-threefolds-in-positive-characteristic-September-24-2026/build/sections/cartier.tex#L153) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-035/README.md`](../../../fiches/openai-math-035/README.md)
