---
aliases:
  - "Vojta, Bombieri–Lang et Zilber–Pink · Que peut-on borner lorsqu’une famille entière d’exceptions intervient ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink.md"
---

# Vojta, Bombieri–Lang et Zilber–Pink · Que peut-on borner lorsqu’une famille entière d’exceptions intervient ?

Statut — Veille du 8 décembre 2026. Cibles annoncées par Alpöge. Les déclarations de l’archive sont sans preuve. Les cas antérieurs comparés ont une portée propre.  
Relevé — 2026-12-12  
Mots-clés — Alpöge, Alpoge, Vojta, Bombieri–Lang, Zilber–Pink, lieu exceptionnel, intersections atypiques, sous-groupes algébriques, translatés de torsion, dimension attendue, hauteur, sous-variétés optimales, corps de nombres, variété de Shimura mixte, non-densité, corps de définition, uniformité en degré, terme d’erreur  
Concepts — uniforme, comptage, borne, transfert
Format — 2026-12-12, Codex, étude des quantificateurs et des définitions d’exception.

## Questions et réponses

**Comment contrôler les rencontres exceptionnelles d’une courbe avec une infinité de sous-groupes algébriques ou de leurs translatés ?** Même si chaque rencontre est finie, leur réunion peut être infinie. Une piste consiste à regrouper les intersections de dimension excessive dans des composantes maximales. Pour une estimation uniforme, il faut préciser ce qui borne le nombre ou la complexité de ces composantes.

**Que promettent les cibles de Vojta, Bombieri–Lang et Zilber–Pink dans l’annonce d’Alpöge ?** La première donne une inégalité hors d’un fermé propre, la deuxième localise les points rationnels et la troisième borne des sous-variétés optimales. Chacune précise les données dont l’exception peut dépendre. Les trois conclusions répondent à des questions différentes.

**Le lieu exceptionnel peut-il rester fixe lorsque le degré du corps de définition des points augmente ?** Dans la première version de l’inégalité de Vojta, on borne le degré des extensions et on autorise le fermé à dépendre de cette borne. La seconde version annoncée conserve un seul fermé pour tous les degrés. Le prix de cette uniformité se lit dans le terme d’erreur, qui croît avec le degré et le discriminant.

## En mots simples

Une estimation peut être précise partout où elle s’applique et laisser échapper certaines solutions. Quand les conditions varient, leurs exceptions peuvent s’accumuler. Une liste de régions qui les contient toutes permet de reprendre le travail sur chacune. Pour savoir si cette liste suffira, il faut connaître la taille des régions et ce qui peut encore varier à l’intérieur.

## Ce que le carnet savait déjà

« Zilber Pink » et la recherche par le sens sur les rencontres exceptionnelles plaçaient la [[3 - Veille OpenAI Math/openai-math-016|famille 016]] en tête. Dans son premier manuscrit, $X$ est une sous-variété irréductible d’une variété abélienne et $S$ le plus petit translaté de torsion d’une sous-variété abélienne contenant $X$. Une composante $Y$ de $X\cap T$ avec $T$ spécial dans $S$ est atypique si
$$
\dim Y>\dim X+\dim T-\dim S.
$$
Le manuscrit conclut à la finitude des composantes atypiques maximales lorsque $T$ varie. La fiche signale l’absence de majorant effectif de leur nombre dans cet énoncé. Si deux courbes dans un espace de dimension trois se coupent en un point, la dimension observée est zéro, strictement supérieure à la dimension attendue $1+1-3=-1$.

## Trois lectures de l’exception

**Vojta.** Pour une variété lisse propre sur un corps de nombres $k$, un diviseur canonique $K$, un diviseur $D$ à croisements normaux et un diviseur gros $A$, on fixe $\varepsilon>0$ et un ensemble fini de places $S$. Hors du fermé exceptionnel, la cible sur un corps de nombres $F$ contenant $k$ a la forme
$$
h_K(P)+h_D(P)\le N^{(1)}_{D,S}(P)+\varepsilon h_A(P)+\mathrm{erreur}(F).
$$
Le comptage tronqué retient une seule fois chaque premier rencontré hors de $S$, avec son poids logarithmique normalisé. Pour $[F:k]\le r$, l’exception peut dépendre de $r$ et l’erreur contient $\log|D_F|/[F:\mathbb Q]$ avec coefficient un, plus une constante. La seconde version fixe le fermé indépendamment du degré en autorisant une erreur plus grande dépendant du degré et du discriminant. [VojtaConjecture, lignes 312–345 et 376–388](https://alpo.ge/statements_only.tar.gz)

En posant $d=[F:\mathbb Q]$ et $u_F=\log|D_F|/d$, on lit deux choix dans la même déclaration. À données géométriques, hauteurs, places et précision fixées, les lettres $C_r,C,B$ regroupent les constantes du fichier.

| Extensions du corps de base | Fermé à exclure | Terme d’erreur |
|---|---|---|
| Degré relatif au plus $r$ | Un fermé $Z_r$ pour chaque plafond $r$ | $u_F+C_r$ |
| Degré relatif arbitraire | Un seul fermé $Z$ pour toutes les extensions | $C(\log(2d))^B(1+u_F)$ |

Une réunion infinie de fermés propres peut être dense. Prendre la réunion des $Z_r$ ne suffit donc pas à justifier le second choix. [VojtaConjecture, lignes 339–345](https://alpo.ge/statements_only.tar.gz)

**Bombieri–Lang.** Pour une variété projective de type général de dimension positive, la cible de non-densité s’énonce pour chaque extension finie $F/k$. Le volet quantitatif exige une présentation de taille $g$, incluant notamment les données pluricanoniques et une carte. Dans cette carte, soit certaines coordonnées vérifient une relation polynomiale entière non nulle de taille bornée indépendamment de $F$, soit la hauteur est majorée en fonction de $g$, du degré et du discriminant de $F$. Un point exclu de la carte demande son propre traitement. [BombieriLangConjecture, lignes 13–17, 95–108 et 138–147](https://alpo.ge/statements_only.tar.gz)

**Zilber–Pink.** Le défaut de $W$ est la dimension minimale d’un ensemble spécial qui le contient, diminuée de $\dim W$. Dans $V$, une sous-variété $W$ est optimale si tout agrandissement strict de $W$ dans $V$ a un défaut strictement supérieur. Les cibles supposent les conditions `Small` et `Index` de taille $s$, un point de période et une présentation de $V$ en poids au plus $\delta$. Les fonctions proposées pour le nombre de sous-variétés optimales sont
$$
\operatorname{ack}(22,\delta+s+1)\quad\text{(cas pur)},\qquad
\operatorname{ack}(26,\delta+s+1)\quad\text{(cas mixte)}.
$$
Chaque sous-variété optimale doit aussi être composante d’un ensemble défini en poids au plus cette borne. Le contrôle de hauteur des équations entières fait l’objet d’un fichier distinct. [ZilberPinkConjecture, lignes 128–136, 264–269 et 301–313, et ZilberPinkHeights, lignes 380–395](https://alpo.ge/statements_only.tar.gz) · [Guide de Waterloo, sections VIII et IX](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Que peut encore contenir le lieu exceptionnel ?

Sur une courbe irréductible, un fermé propre est de dimension zéro ou vide. En dimension supérieure il peut contenir une courbe entière. Il reste alors à étudier les points de cette courbe, même lorsque son équation est connue.

## Ce qui reste à vérifier

- **Familles** — décomposition, logique
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — théorie des nombres

Les quatre théorèmes finaux lus dans l’[[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|archive]] portent `sorry`. Même sous ces hypothèses, pour appliquer la borne à la famille 016, il faudrait traduire ses données dans la présentation requise et relier ses composantes atypiques maximales aux objets optimaux dénombrés. La [[2 - Constatations du laboratoire/2026-12-12-alpoge-abc-szpiro-radical|fiche abc]] montre sur des fractions comment le comptage tronqué fait disparaître les multiplicités.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (précise les dépendances des lieux exceptionnels et des bornes de complexité en géométrie diophantienne)
- compare : [[3 - Veille OpenAI Math/openai-math-016|Famille 016 · Combien de rencontres exceptionnelles sur une courbe ?]] (compare la finitude des composantes atypiques maximales dans le cadre abélien aux bornes proposées sur les sous-variétés optimales)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink.md`](../../../fiches/2026-12-12-alpoge-vojta-bombieri-lang-zilber-pink.md)
