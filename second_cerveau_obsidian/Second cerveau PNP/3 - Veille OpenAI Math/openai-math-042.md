---
aliases:
  - "Famille 042 · Quelles surfaces complexes compactes minimales ont la propriété d’Oka ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-042/README.md"
---

# Famille 042 · Quelles surfaces complexes compactes minimales ont la propriété d’Oka ?

Statut — Aucun appui établi pour une conclusion P/NP  
Relevé — 2026-11-28  
Mots-clés — propriété d’Oka, surfaces K3, dimension de Kodaira, classe VII, approximation holomorphe  
Concepts — decision, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Comment approcher sur un compact convexe une application holomorphe qui n’est définie que près de ce compact, en gardant la même surface d’arrivée ?** Le manuscrit établit une propriété locale en chaque point de la surface K3. Un théorème de recollement la transforme en approximation par des applications entières, dans toute dimension de départ.

**Quelle approximation globale fournit la propriété d’Oka pour les surfaces K3 ?** Toute application holomorphe définie près d’un compact convexe de ℂᵐ peut y être approchée à toute précision par une application entière à valeurs dans la surface, même si la K3 est non projective.

**Que faudrait-il préserver en transposant cette approximation au montage des lampes ?** Le verdict exige un état satisfaisant exactement les clauses et réalisant 11. Selon que la formule source est vraie ou fausse, la seconde lampe copie ou inverse la première.

## En mots simples

Une application est connue sur un voisinage d’une région convexe et prend ses valeurs dans une surface donnée. On voudrait la remplacer par une application définie partout, en respectant une marge d’erreur fixée sur toute la région. La preuve établit d’abord une possibilité de prolongement près de chaque point de la surface. Elle recolle ensuite ces prolongements et contrôle leur erreur lorsqu’elle agrandit le domaine.

## Ce qui a débloqué

- **Familles** — local-global, approximation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Passer d’une opération locale sur la surface à l’approximation uniforme sur un compact convexe.
- **Sphère d’accueil** — analyse
- **Outil** — Le théorème 3.1 assemble les prolongements locaux par recollement. — ancrage : « Le théorème 3.1 passe de l’opération locale en chaque point à l’approximation sur un compact convexe par recollement sur des polydisques, puis le long des faces réelles. »
- **Hypothèse qui rend l’outil applicable** — L’opération locale doit être disponible sur toute la surface cible. — ancrage : « La preuve du théorème 1.1 établit cette opération en chaque point de la surface, puis applique le théorème 3.1. »
- **Forme d’obstacle levé** — Il fallait garder une erreur uniforme sur tout le compact en passant à un domaine entier. — ancrage : « La borne porte sur l’erreur en chaque point de $K$. »
- **Ce que l’outil ne donne pas** — Un coût de construction de cette approximation sur des données finies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats du manuscrit

Peut-on approcher une application holomorphe définie près d’un compact convexe par une application définie sur tout l’espace, avec une erreur aussi petite qu’on le souhaite sur ce compact ? Dans l’unique manuscrit de la famille, OpenAI répond oui pour toute surface K3 complexe, y compris non projective. La dimension de la source peut être arbitraire. [M1, p. 2, théorème 1.1] [Every complex K3 surface is Oka, PDF figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/paper.pdf)

Précisément, soient une surface K3 complexe $X$ et une distance hermitienne lisse quelconque $d_X$. Pour tout entier $m\geq 1$, tout compact convexe non vide $K\subset\mathbb C^m$, tout voisinage ouvert $U$ de $K$, toute application holomorphe $f:U\to X$ et tout $\epsilon>0$, il existe une application holomorphe $F:\mathbb C^m\to X$ telle que $\sup_{z\in K}d_X(F(z),f(z))<\epsilon$. Cette approximation caractérise la propriété d’Oka. La borne porte sur l’erreur en chaque point de $K$. L’énoncé ne fixe ni codage fini des données ni coût en bits pour construire $F$. [M1, p. 2, théorème 1.1]

Le théorème 3.1 passe de l’opération locale en chaque point à l’approximation sur un compact convexe par recollement sur des polydisques, puis le long des faces réelles. La preuve du théorème 1.1 établit cette opération en chaque point de la surface, puis applique le théorème 3.1. [M1, p. 4, p. 12, théorème 3.1, et p. 52, fin de la preuve]

Le corollaire de classification s’applique aux surfaces complexes **connexes, minimales et compactes**. [M1, p. 54, corollaire 10.2]

- **Dimension de Kodaira zéro.** Toutes ces surfaces sont Oka. Pour une surface d’Enriques, y compris nodale, la propriété descend du revêtement holomorphe double non ramifié par une K3. Le manuscrit invoque les cas déjà connus pour les tores complexes, les surfaces bielliptiques et les surfaces de Kodaira.
- **Classe VII.** Une telle surface est Oka si et seulement si elle est de Hopf ou d’Enoki. Lorsque le deuxième nombre de Betti est strictement positif, l’exhaustivité du classement dépend du théorème de la coquille sphérique globale du manuscrit compagnon cité en référence [26]. La preuve relative aux K3 est indépendante de cet apport. Les éclatements arbitraires et les surfaces proprement elliptiques sortent du champ du corollaire.

## Comparaison avec les deux lampes du cycle 18

**Fait du laboratoire.** L’entrée est une formule booléenne écrite en clauses de largeur au plus trois. Elle est promise satisfaisable, et chacune des deux lampes désignées vaut 1 dans la moitié de ses modèles complets. Le cycle établit qu’un décideur uniforme, polynomial en la longueur de l’entrée, qui déterminerait toujours si les deux lampes peuvent valoir 1 ensemble existe si et seulement si P = NP. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Preuve de la réduction](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Contrôle de transfert.** Le seul rapprochement porte sur l’existence d’un objet global satisfaisant des conditions. Dans la construction du cycle, la deuxième lampe copie la première si la formule source est vraie et l’inverse sinon. En énumérant les quatre couples formés du bit source $x$ et de la première lampe, on obtient, dans l’ordre $00,01,10,11$, les effectifs $(1,1,1,1)$ pour la formule $x$ et $(0,2,2,0)$ pour $x\land\neg x$. La réponse à la coïncidence change. Associer une K3 à chacune de ces entrées et demander si elle est Oka donnerait deux fois « oui ». Exploiter la distinction entre types de classe VII demanderait un encodage polynomial des clauses en surfaces et un test du type géométrique de coût polynomial qui préserve les deux réponses. Aucun tel passage n’est établi dans les pièces lues.

**Verdict.** La classification d’Oka n’apporte aucun appui établi au décideur du cycle 18 ni à une conclusion sur P contre NP.

**Portée de la vérification.** Lecture ciblée du texte paginé, introduction et plan de preuve (p. 1–5), énoncé local-global (p. 12), conclusion et corollaires (p. 51–54), référence [26] (p. 56). Les pages PDF 2, 52 et 54 ont été relues sur des rendus à 200 dpi. La contre-lecture a porté sur les quantificateurs, l’inégalité stricte et la dépendance particulière de la classe VII. Les deux décomptes booléens ont été recalculés. L’index Lean fourni mentionne le dépôt `lana-agents/oka` comme dépendance, sans y répertorier le théorème 1.1 ou le corollaire 10.2 de M1 comme résultat principal formalisé. Aucune compilation de ces énoncés n’a été reproduite ici. Le détail des lemmes analytiques et la preuve du manuscrit compagnon restent hors de cette lecture individuelle. Aucun audit indépendant n’a été effectué.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 23 travaux](../../../laboratoire/02_LITERATURE/openai-math-042-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Xi Chen, Frank Gounelas, *Curves of maximal moduli on K3 surfaces* | 2022 | Produit sur une surface projective des familles de courbes de genre un donnant les directions locales requises. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/projective.tex#L25) | à verser |
| Misha Verbitsky, *Ergodic complex structures on hyperkähler manifolds: an erratum* | 2017 | Donne l’analyse corrigée des orbites des périodes pour passer des ouverts construits à la surface donnée. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dynamics.tex#L9) | à verser |
| Marina Ratner, *Raghunathan's topological conjecture and distributions of unipotent flows* | 1991 | Décrit l’adhérence des orbites qui rencontrent les régions de périodes où le prolongement est établi. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dynamics.tex#L37) | à verser |
| Franc Forstnerič, *Runge approximation on convex sets implies the Oka property* | 2006 | Caractérise la propriété d’Oka par l’approximation convexe en toute dimension de source. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dense.tex#L33) | à verser |
| OpenAI, *Global Spherical Shells on Minimal Surfaces of Class VII* | 2026 | Donne la coquille sphérique globale requise pour le classement en classe VII. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Every-complex-K3-surface-is-Oka-September-23-2026/build/sections/dense.tex#L106) | [[3 - Veille OpenAI Math/openai-math-060\|Famille 060]] |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-042/README.md`](../../../fiches/openai-math-042/README.md)
