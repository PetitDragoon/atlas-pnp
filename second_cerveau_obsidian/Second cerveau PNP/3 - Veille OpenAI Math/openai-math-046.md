---
aliases:
  - "Famille 046 · Deux contre-exemples à la convexité holomorphe de Shafarevich"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-046/README.md"
---

# Famille 046 · Deux contre-exemples à la convexité holomorphe de Shafarevich

Statut — Prépublications examinées sur leurs énoncés et leurs témoins géométriques. Aucun appui établi pour les conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — Shafarevich, revêtement universel, convexité holomorphe, surface de Stein, groupe fondamental  
Concepts — transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Comment montrer que l’enveloppe d’un compact peut être non compacte dans le revêtement universel d’une variété projective lisse ?** Sur la surface de M2, une fonction holomorphe est constante sur toute une chaîne non compacte de courbes compactes qui se rencontrent. Dans l’exemple de dimension quatre de M1, le revêtement ne contient aucune courbe compacte et une surface fermée dont le troisième groupe d’homologie est non nul empêche ce revêtement d’être de Stein.

**Quel témoin utilise le contre-exemple de surface à la convexité holomorphe de Shafarevich ?** Une chaîne de courbes rationnelles rencontre les autres composantes en des nœuds. Les boucles passant entre les composantes ont ensemble une image infinie dans le groupe fondamental de la surface.

**Pourquoi le graphe de ces intersections ne certifie-t-il pas une obstruction d’orientation de glace ?** L’obstruction du cycle 26 compare les nombres d’arêtes entrantes et sortantes d’une coupe. Le graphe des courbes sert à contrôler des boucles dans l’espace ambiant et ne porte pas ce bilan orienté.

## En mots simples

On voudrait retenir une région compacte en bornant toutes les fonctions holomorphes sur un compact donné. Sur la surface construite, ces fonctions restent constantes sur une courbe entière, puis sur toute courbe qui la rencontre. Elles prennent ainsi la valeur d’un seul point sur une chaîne qui n’est pas compacte. Un autre exemple écarte même l’espoir de garantir la convexité en interdisant les courbes compactes dans le revêtement.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M2 relève une courbe réductible et suit les valeurs des fonctions sur ses composantes. M1 relève une surface abélienne et calcule son troisième groupe d’homologie.
- **Sphère d’accueil** — géométrie et topologie, analyse
- **Outil** — Exhiber une chaîne non compacte dans M2 et une obstruction homologique dans M1. — ancrage : « Sur la surface de M2, une fonction holomorphe est constante sur toute une chaîne non compacte de courbes compactes qui se rencontrent. Dans l’exemple de dimension quatre de M1, le revêtement ne contient aucune courbe compacte et une surface fermée dont le troisième groupe d’homologie est non nul empêche ce revêtement d’être de Stein. »
- **Hypothèse qui rend l’outil applicable** — Dans M2, les rencontres entre sphères doivent engendrer une image infinie dans le groupe de la surface. — ancrage : « Chaque composante est une sphère, mais les boucles qui passent d’une sphère à une autre par les points de rencontre ont, ensemble, une image infinie dans le groupe fondamental de $X$. »
- **Forme d’obstacle levé** — Les fonctions holomorphes ne séparent pas un point des autres points d’une chaîne non compacte. — ancrage : « Une fonction holomorphe est constante sur chacune, puis sur toute leur réunion par connexité. »
- **Ce que l’outil ne donne pas** — Le graphe d’intersection ne traduit pas l’équilibre imposé aux arêtes dans le témoin du carnet.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de chacun des deux manuscrits et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-projective-fourfold-with-large-fundamental-group-and-non-Stein-universal-cover-October-5-2026/large-fundamental-group-non-stein.pdf#page=41) et [M2, p. 24–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-surface-counterexample-to-Shafarevich-holomorphic-convexity-September-23-2026/paper.pdf#page=24)

Le tableau reprend 8 travaux décisifs. La [liste complète des 35 travaux](../../../laboratoire/02_LITERATURE/shafarevich-convexite-holomorphe-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Aldo Andreotti et Theodore Frankel, *The Lefschetz theorem on hyperplane sections* | 1959 | M1 [1] · La dimension homotopique d’une surface de Stein exclut le troisième groupe d’homologie observé (p. 6). | à verser |
| Helmut A. Hamm et Lê Dũng Tráng, *Lefschetz theorems on quasi-projective varieties* | 1985 | M1 [13] · Conservation du groupe fondamental par sections hyperplanes quasi projectives (p. 36). | à verser |
| Matthew Stover et Domingo Toledo, *Residual finiteness for central extensions of lattices in PU(n,1) and negatively curved projective varieties* | 2022 | M1 [23] · Sous-groupes de congruence et revêtements ramifiés virtuels requis (p. 14 et 16). | à verser |
| Yuri G. Zarhin, *Hyperelliptic Jacobians without complex multiplication* | 2000 | M1 [25] · Simplicité de la jacobienne de genre deux choisie (p. 13). | à verser |
| Fedor Bogomolov et Ludmil Katzarkov, *Complex projective surfaces and infinite groups* | 1998 | M2 [2] · Obstruction par une chaîne infinie de composantes compactes, rendue effective au lemme 1.2 (p. 3–4). | à verser |
| Mikhail Ershov, *Kazhdan quotients of Golod–Shafarevich groups* | 2011 | M2 [9] · Inégalité pour l’algèbre complétée et conséquence d’infinitude pour le groupe pro-p (p. 6). | à verser |
| E. S. Golod, *On nil-algebras and finitely approximable p-groups* | 1964 | M2 [14] · Ajout de relations de grande puissance en conservant l’infinitude (p. 20). | à verser |
| Alexander Grothendieck et al., *Revêtements étales et groupe fondamental (SGA 1)* | 2003 | M2 [16] · Algébrisation des revêtements finis et compatibilité avec la normalisation (p. 18 et 22–23). | à verser |

## La question et les deux témoins

La conjecture demande si le revêtement universel de toute variété complexe projective, lisse et connexe est holomorphiquement convexe. L’enveloppe holomorphe d’un compact non vide $K$ rassemble les points où le module de toute fonction holomorphe reste inférieur ou égal à son maximum sur $K$. La convexité demandée signifie que cette enveloppe est compacte pour chaque $K$. Les deux manuscrits construisent chacun une variété où cette propriété échoue. [M2, p. 2 du PDF, § 1]

**M2 · Une surface et une chaîne de courbes.** Il existe une surface projective complexe lisse et connexe $X$ contenant une courbe nodale connexe $Z_0$ dont chaque composante irréductible est une courbe rationnelle lisse. Chaque composante est une sphère, mais les boucles qui passent d’une sphère à une autre par les points de rencontre ont, ensemble, une image infinie dans le groupe fondamental de $X$. Dans le revêtement universel, chaque composante connexe $W$ au-dessus de $Z_0$ est une réunion fermée, localement finie et non compacte de courbes rationnelles compactes. Une fonction holomorphe est constante sur chacune, puis sur toute leur réunion par connexité. Pour tout point $w$ de $W$, l’enveloppe de $\{w\}$ contient donc $W$ et est non compacte. Le contre-exemple existe dès la dimension complexe deux. [M2, p. 2, théorème 1.1, p. 4–5, lemme 1.2, et p. 23–24, lemme 6.3] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-surface-counterexample-to-Shafarevich-holomorphic-convexity-September-23-2026/paper.pdf)

**M1 · Un exemple sans courbe compacte dans le revêtement.** Il existe une variété projective complexe lisse et connexe $X$ de dimension quatre contenant une surface abélienne simple $A$ telle que l’image de $\pi_1(A)\to\pi_1(X)$ est isomorphe à $\mathbb Z$. Le groupe fondamental de $X$ est grand au sens précis suivant. Pour toute sous-variété fermée irréductible de dimension positive, le groupe fondamental de sa normalisation a une image infinie dans $\pi_1(X)$. Le revêtement universel ne contient donc aucune sous-variété analytique compacte de dimension positive. Pourtant, le noyau du morphisme issu de $\pi_1(A)\simeq\mathbb Z^4$ a rang $4-1=3$. Une composante au-dessus de $A$ est une surface complexe fermée dans le revêtement, de type d’homotopie du tore réel de dimension trois. Son troisième groupe d’homologie vaut $\mathbb Z$, alors qu’il s’annulerait pour une surface de Stein. Cela exclut que le revêtement ambiant soit de Stein. En l’absence de sous-variétés compactes de dimension positive, la réduction de Remmert ferait d’un revêtement holomorphiquement convexe un espace de Stein. M1 écarte ainsi la conjecture même sous l’hypothèse du grand groupe fondamental. [M1, p. 1, théorème 1.1, p. 2, § 1.1, p. 4, lemme 2.2, et p. 6, preuve de la proposition 2.1] [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-projective-fourfold-with-large-fundamental-group-and-non-Stein-universal-cover-October-5-2026/large-fundamental-group-non-stein.pdf)

**Contrôle de l’infinitude.** Dans M1, montrer qu’une image est cyclique laisse encore possible un groupe cyclique fini. Les auteurs détectent chaque puissance non nulle d’une boucle par des lectures de chemins dans des revêtements locaux compatibles [M1, p. 3, § 1.2, et p. 28, théorème 6.1]. M2 utilise une inégalité pondérée de Golod–Shafarevich pour construire un quotient infini. On peut en vérifier le signe. Pour $t=49/200$, le polynôme $G(t)=3t(1+t)(1+t^2)^2$ vérifie $G(t)>257/250$. Le majorant de l’expression pondérée est donc strictement inférieur à $1+1/50-257/250=-1/125$. Le passage de ce quotient au groupe de la courbe dans la surface demande encore la preuve géométrique des auteurs. [M2, p. 6, lemme 2.2, p. 18, (30), p. 20, proposition 5.3, et p. 23–24, lemme 6.3]

## Le rapprochement avec le laboratoire

**Fait local.** Dans le cycle 26, pour chaque période paire $n\geq4$, une région de huit sommets du graphe de glace contient neuf arêtes internes. Son bord a donc $4\times8-2\times9=14$ arêtes. Une orientation équilibrée en impose sept dans chaque sens. Huit sorties prescrites rendent l’extension impossible alors que les filtres étudiés acceptent les observations. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Fiche et témoin de CYC-0026]]

**Inférence de transfert.** Le graphe est un objet commun. Dans M2, son rôle est de décrire comment les courbes se rencontrent. Il faut encore établir que ses boucles ont une image infinie dans l’espace ambiant. Dans CYC-0026, l’obstruction est une égalité entre nombres d’arêtes entrantes et sortantes. Aucune des constructions lues ne traduit cette égalité en une propriété du groupe fondamental. Pour SAT, il faudrait de plus associer à chaque formule un objet de taille contrôlée et relier sa propriété géométrique à l’existence d’une affectation satisfaisante. Les dimensions deux et quatre sont celles des exemples, sans paramètre mesurant la longueur d’une formule. **Verdict — aucun appui établi pour une conclusion P/NP du laboratoire.**

**Portée des contrôles.** Lecture ciblée du texte paginé, notamment M1 p. 1–6, 28, 40–41 et M2 p. 1–4, 6, 18, 20, 23–24. Les deux théorèmes 1.1 et les formules décisives ont été relus sur les images à 200 ppp de M1 p. 1 et 6 et de M2 p. 2 et 20. Le calcul rationnel et la taille du bord ont été refaits. La contre-lecture par le même lecteur a porté sur la différence entre l’image d’une composante et celle de la courbe entière, et entre cyclicité et infinitude. L’index officiel fourni ne répertorie aucun des deux manuscrits sous son titre. Cette lecture ciblée ne constitue ni une compilation Lean locale ni un audit indépendant des preuves.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-046/README.md`](../../../fiches/openai-math-046/README.md)
