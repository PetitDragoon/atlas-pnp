---
aliases:
  - "Famille 081 · Quand les transformées de Riesz révèlent la géométrie d’une mesure"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-081/README.md"
---

# Famille 081 · Quand les transformées de Riesz révèlent la géométrie d’une mesure

Statut — Prépublication mathématique. Appui au contrôle du mot manquant de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — transformée de Riesz, rectifiabilité uniforme, polarisation, support projeté, omission unique  
Concepts — uniforme, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment garantir qu’une part de la masse dans chaque boule se laisse paramétrer avec une déformation bornée ?** La masse des boules doit croître comme une puissance fixée du rayon, avec deux bornes uniformes. Une même borne quadratique sur toutes les troncatures de la transformée permet alors de capter une fraction uniforme de masse dans chaque boule par une image lipschitzienne.

**Comment le désaccord de deux supports sur un préfixe localise-t-il un mot manquant ?** Sur les mots du préfixe, le nombre de désaccords est la somme des deux effectifs moins deux fois l’effectif de leur intersection. Avec un désaccord unique, on descend dans le préfixe enfant où ce nombre reste un.

**Quelles données sont indispensables au certificat de polarisation ?** Il faut les comptes conjoints du support projeté et du modèle de parité gardée sur les mêmes mots distincts. Produire ces comptes à partir des clauses reste une opération à chiffrer.

## En mots simples

Une mesure peut mettre la bonne quantité de masse dans chaque boule sans que sa forme se lise dans ce seul chiffre. On compare son support à un plan et on suit les hauteurs au-dessus de ce plan. En regardant de plus près, on peut incliner le plan pour améliorer l’accord. Les régions où cette amélioration échoue ont une masse cumulée contrôlée. Dans chaque boule, une part de la masse peut alors être décrite par une application dont la déformation reste bornée.

## Ce qui a débloqué

- **Familles** — compacité et limite, géométrisation
- **Sphère de départ** — analyse
- **Transformation** — Transformer un contrôle d’oscillation en une estimation de la masse des boules où aucun plan n’approche bien le support.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Passer à la limite sur les hauteurs normalisées et incliner le plan suivant le profil affine obtenu. — ancrage : « Après normalisation et passage à la limite, ces hauteurs sont affines. Incliner le plan permet alors d’améliorer l’approximation à l’échelle suivante. »
- **Hypothèse qui rend l’outil applicable** — Deux bornes de croissance de la masse et une borne quadratique uniforme sur les troncatures. — ancrage : « La masse des boules doit croître comme une puissance fixée du rayon, avec deux bornes uniformes. Une même borne quadratique sur toutes les troncatures de la transformée permet alors de capter une fraction uniforme de masse dans chaque boule par une image lipschitzienne. »
- **Forme d’obstacle levé** — Il fallait borner le poids total des échelles où le support reste mal approché. — ancrage : « Le lemme 7.1 borne la masse cumulée des cellules en échec en la rapportant à celle de cellules intermédiaires où la transformée oscille. »
- **Ce que l’outil ne donne pas** — L’argument de comptage appliqué aux supports suppose leurs effectifs conjoints disponibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Dans chaque boule, une mesure de dimension \(n\) peut avoir la bonne quantité de masse tout en étant difficile à décrire géométriquement. La transformée de Riesz tient compte de la direction entre deux points et de leur distance. L’unique manuscrit de la famille montre que, si toutes ses troncatures obéissent à une même borne, une partie de masse appréciable dans chaque boule se laisse paramétrer avec une déformation contrôlée.

Soient \(d\ge4\) et \(2\le n\le d-2\) entiers. La mesure de Radon \(\mu\) sur \(\mathbb R^d\), de support \(E\), doit vérifier \(C_{\rm AD}^{-1}r^n\le\mu(B(x,r))\le C_{\rm AD}r^n\) pour tout \(x\in E\) et tout \(0<r\le\operatorname{diam}E\). Pour tout scalaire réel \(f\in L^2(\mu)\) et tout \(\varepsilon>0\), le noyau \(z/|z|^{n+1}\), intégré sur \(|x-y|>\varepsilon\) contre \(f(y)\,d\mu(y)\), doit donner une norme \(L^2\) vectorielle au plus \(C_R\|f\|_2\). Alors il existe \(\theta>0\) et \(M<\infty\), dépendant seulement de \(d,n,C_{\rm AD},C_R\). Pour chaque centre et rayon admissibles, une application \(M\)-lipschitzienne de la boule de rayon \(r\) de \(\mathbb R^n\) dans \(\mathbb R^d\) a une image qui capte au moins \(\theta r^n\) de masse dans \(B(x,r)\). L’application peut changer avec la boule. Si le support a diamètre nul, il n’y a aucun rayon à tester. L’entrée du théorème est une mesure, sans taille d’encodage finie prescrite. [M1, p. 2, définition 1.1 et équations (1.1)–(1.2), puis p. 3, définition 1.2 et théorème 1.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=2)

La preuve étudie les hauteurs perpendiculaires à un plan approchant le support. Après normalisation et passage à la limite, ces hauteurs sont affines. Incliner le plan permet alors d’améliorer l’approximation à l’échelle suivante. Le lemme 7.1 borne la masse cumulée des cellules en échec en la rapportant à celle de cellules intermédiaires où la transformée oscille. Un critère géométrique en déduit les paramétrisations [M1, p. 4, §1.2, p. 46, théorème 6.4, et p. 47–51, §7].

## Un contrôle du mot manquant de CYC-0013

**Fait du manuscrit.** Sur une région bornée commune, le lemme 6.1 transforme une convergence de seconds moments et d’intégrales contre des fonctions tests en convergence quadratique vers une cible lipschitzienne. Son calcul développe le carré de la différence. Le terme croisé compare les deux fonctions au même point [M1, p. 42, lemme 6.1].

**Fait du laboratoire.** Le cycle reçoit les clauses et \(k\) bits visibles. Il construit leur support \(R\) en comptant chaque mot une fois, quel que soit le nombre de prolongements privés. Une fois un modèle de parité gardée \(T\) proposé, le détecteur compare les diagrammes de \(R\) et \(T\), suit un désaccord et vérifie la réparation. [Démonstration et coût de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Transfert.** Prenons pour fonctions les indicatrices de \(T\) et \(R\), avec la mesure de comptage sur les mots visibles. Sur un ensemble \(Q\) de mots de même préfixe, le calcul du lemme 6.1 donne le nombre exact de désaccords

\[
D(Q)=\sum_{x\in Q}(1_T(x)-1_R(x))^2
=|T\cap Q|+|R\cap Q|-2|T\cap R\cap Q|.
\]

À la racine, \(D=1\) et \(|T|-|R|=1\) certifient ensemble une omission unique. Le désaccord appartient ensuite à l’unique sous-préfixe de valeur \(D=1\). J’ai énuméré les affectations des quatre petits blocs du banc ci-dessous, puis projeté leurs solutions sur les bits 1, 2, 3 et 4. [Générateur du banc](../../../experiences/essai_tomographie.py) · [Résultats du cycle](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

| Bloc à trois données et une garde | Mots attendus | Mots observés | Communs | Désaccords |
|---|---:|---:|---:|---:|
| Intact | 12 | 12 | 12 | 0 |
| Omission historique | 12 | 11 | 11 | 1 |
| Échange d’un mot | 12 | 12 | 11 | 2 |
| Deux omissions et un intrus | 12 | 11 | 10 | 3 |

Dans la deuxième ligne, les préfixes \(0,00,000,0000\) comptent chacun un désaccord et leurs branches sœurs zéro. Les deuxième et quatrième lignes ont les mêmes effectifs séparés. Le nombre de mots communs tranche entre elles. Ce contrôle suppose qu’on peut calculer l’intersection des supports. Le cycle dispose déjà d’une comparaison exacte après projection, et cette projection peut demander une place exponentielle.

**Verdict.** L’identité de polarisation de la preuve fournit un certificat numérique du nombre et de la localisation des désaccords de CYC-0013 lorsqu’on dispose des comptes conjoints. Aucun gain de complexité pour produire ces comptes à partir des clauses n’est établi.

## Portée de la vérification

Le PDF de 56 pages correspond à l’empreinte du catalogue. J’ai confronté le texte paginé aux formules rendues des pages 2, 3, 42, 47 et 48, en particulier l’ordre des quantificateurs, les troncatures strictes et le facteur \(-2\). La contre-lecture porte sur les passages cités et les quatre supports finis. L’index officiel associe au résultat la déclaration Lean **OAI.RieszRectifiability.quantitative_higher_codimension_riesz_rectifiability**. Je n’ai vérifié ni journal de compilation tiers ni compilation locale. Cette lecture ciblée par un seul lecteur laisse la preuve analytique complète à un audit indépendant. [Index Lean figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages de preuve qui y renvoient. [M1, p. 55–56](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=55).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jonas Azzam, Mihalis Mourgoglou et Michele Villa, *[Quantitative differentiability on uniformly rectifiable sets](<https://arxiv.org/abs/2306.13017>)* | 2025 | [P. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=8) : conventions d’échelle et de diamètre fini pour les cellules régulières. | à verser |
| Guy David et Stephen Semmes, *Analysis of and on uniformly rectifiable sets* | 1993 | [P. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=8) et 51 : construction des cellules et critère qui transforme le contrôle des mauvaises boules en paramétrisations. | à verser |
| Fedor Nazarov, Xavier Tolsa et Alexander Volberg, *On the uniform rectifiability of AD-regular measures with bounded Riesz transform operator: the case of codimension 1* | 2014 | [P. 10–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=10) : tests d’oscillation et alternative entre boule plate et grand anneau, repris en codimension supérieure. | à verser |
| Benjamin Jaye et Fedor Nazarov, *[Reflectionless measures for Calderón–Zygmund operators](<https://arxiv.org/abs/1309.6661>)* | 2013 | [P. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=10) : estimation des tests de moyenne nulle pour sommer les cellules où la transformée oscille. | à verser |
| Benjamin Jaye et Fedor Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory* | 2018 | [P. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=25) : passage par compacité à une mesure limite sans oscillation. | à verser |
| Lars Hörmander, *The analysis of linear partial differential operators I: Distribution theory and Fourier analysis* | 2003 | [P. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=40) : description des distributions portées par un seul point, redémontrée pour conclure à l’affinité. | à verser |
| Xavier Tolsa, *Uniform measures and uniform rectifiability* | 2015 | [P. 51](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=51) : formulation euclidienne du critère géométrique à toutes les échelles. | à verser |
| David Bate, Matthew Hyde et Raanan Schul, *[Uniformly rectifiable metric spaces: Lipschitz images, Bi-Lateral Weak Geometric Lemma and corona decompositions](<https://arxiv.org/abs/2306.12933>)* | 2023 | [P. 51](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=51) et 54–55 : critère en diamètre fini et extraction d’un morceau de masse positive paramétré dans les deux sens. | à verser |
| Albert Mas et Xavier Tolsa, *Variation for the Riesz transform and uniform rectifiability* | 2014 | [P. 52–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Riesz-transforms-and-uniform-rectifiability-in-higher-codimension-September-24-2026/paper.pdf#page=52) : théorème de variation pour les troncatures lisses dans l’application aux noyaux singuliers. | à verser |

## Liaisons

- éprouve : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (vérifie par le nombre de désaccords la promesse du diagnostic de)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-081/README.md`](../../../fiches/openai-math-081/README.md)
