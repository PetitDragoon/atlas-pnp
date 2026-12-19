---
aliases:
  - "Famille 209 · Deux contre-exemples entiers à la conjecture de Gersten"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-209/README.md"
---

# Famille 209 · Deux contre-exemples entiers à la conjecture de Gersten

Statut — Appui méthodologique local au certificat du cycle 32.  
Relevé — 2026-11-28  
Mots-clés — K-théorie de Quillen, conjecture de Gersten, localisation, détecteur additif, intersections triples  
Concepts — verification, restriction, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment montrer qu’une classe entière était non nulle avant de passer au corps des fractions, où elle disparaît ?** Les deux manuscrits poussent une classe depuis un diviseur. En degré cinq, garder la position des points donne une valeur non nulle alors que la somme des poids s’annule. En degré trois, une valuation distingue le point choisi de tous les points omis.

**Quelle étape de la suite entière de Gersten échoue dans les deux exemples ?** Une classe non nulle dans l’anneau local régulier devient nulle dans son corps des fractions, ce qui fait échouer l’injectivité de la première flèche. Les exemples portent respectivement sur les degrés cinq et trois.

**Sur quel sous-ensemble les deux huitièmes clauses du cycle 32 deviennent-elles distinguables ?** Les mots violant simultanément les clauses 6 et 7 se réduisent à 001101. Celui-ci viole la huitième clause de $U$ et respecte celle de $S$. Restreindre le compte à cette intersection révèle l’écart que toutes les observations par paires effaçaient.

## En mots simples

Une classe construite sur un diviseur disparaît dès que l’on passe au corps des fractions. Il faut donc montrer qu’elle existait vraiment avant ce passage. Dans le premier exemple, additionner les poids de quatre points efface toute différence. Garder la position de chacun donne une valeur non nulle. Dans le second exemple, une mesure annule les contributions des points écartés et distingue celle du point choisi.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — algèbre
- **Transformation** — Chercher sur un diviseur une mesure qui conserve assez d’information pour détecter la classe entière.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — En degré cinq, envoyer les classes de diviseurs vers un quotient du groupe des points d’une courbe elliptique. — ancrage : « En gardant la position de chaque point, un homomorphisme du groupe des classes de diviseurs à valeurs dans $E(k)/5E(k)$ donne $4Q\ne0$, où $E$ est une courbe elliptique et $Q\notin5E(k)$. »
- **Hypothèse qui rend l’outil applicable** — En degré cinq, le point détecté sur la courbe elliptique ne se divise pas par cinq dans le groupe des points rationnels considéré. — ancrage : « En gardant la position de chaque point, un homomorphisme du groupe des classes de diviseurs à valeurs dans $E(k)/5E(k)$ donne $4Q\ne0$, où $E$ est une courbe elliptique et $Q\notin5E(k)$. »
- **Forme d’obstacle levé** — Détecter une valeur non nulle que la somme des seuls poids efface en degré cinq. — ancrage : « En degré cinq, garder la position des points donne une valeur non nulle alors que la somme des poids s’annule. »
- **Ce que l’outil ne donne pas** — Ces exemples laissent ouverts le premier degré d’échec et le passage aux coefficients rationnels.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

La conjecture entière de Gersten exige, pour tout anneau local régulier noethérien intègre $A$ et tout degré $n\geq 0$, l’exactitude d’une suite de groupes de K-théorie. Sa première condition signifie qu’une classe de $K_n(A)$ devenue nulle dans le corps des fractions de $A$ était déjà nulle sur $A$. Chaque manuscrit construit un anneau et une classe qui violent cette condition. Les anneaux ont dimension deux, leur corps des fractions est de caractéristique zéro et leur corps résiduel de caractéristique cinq. Les degrés 5 et 3 désignent les groupes étudiés. La taille d’une entrée algorithmique ne figure dans aucun des deux énoncés. [M1, p. 1, équation (1.1) et théorème 1.1] [M2, p. 1, théorème 1.1]

**M1, le degré cinq.** Soit $V$ l’anneau des entiers de l’extension non ramifiée de degré huit de $\mathbb Q_5$. Pour $A=(V[x,y]/(5+x^4+y^4))_{(5,x,y)}$, le noyau de $K_5(A)\to K_5(\operatorname{Frac}A)$ contient une classe non nulle. L’anneau $A$ est lui-même ramifié, puisque $5\in(x,y)^4$. Les auteurs relèvent une classe modulo cinq en classe entière puis la poussent depuis un diviseur, ce qui explique son annulation au point générique. Pour prouver qu’elle était non nulle, ils suivent quatre points sur une courbe. Leurs valuations valent toutes un. L’addition des seuls poids donne $1+4+4+1=10\equiv0\pmod 5$. En gardant la position de chaque point, un homomorphisme du groupe des classes de diviseurs à valeurs dans $E(k)/5E(k)$ donne $4Q\ne0$, où $E$ est une courbe elliptique et $Q\notin5E(k)$. Cet exemple identifie précisément l’information perdue par le premier calcul. [M1, p. 1, théorème 1.1, p. 3, guide de preuve, p. 12, proposition 4.1, p. 16, lemme 5.1, p. 21, remarque 7.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf)

**M2, le degré trois.** Fixons une racine primitive cinquième $\zeta$, $L=\mathbb Q_5(\zeta)$ et $\pi=1-\zeta$. Sur la quintique projective $(X-Z)^5-XY^4+Y^5+\zeta Z^5=0$ définie sur l’anneau des entiers de $L$, on prend l’anneau local $A$ au point $[0:0:1]$ de la fibre spéciale. Il vérifie $\pi\in\mathfrak m_A^2$. Il existe une classe entière $c\in K_3(A)$ qui s’annule sur $\operatorname{Frac}A$ et dont la restriction à $A[1/\pi]$ reste non nulle après réduction modulo cinq. Ici la relation de Steinberg permet le relèvement entier sur un diviseur. La valuation d’une norme, prise modulo cinq, annule les contributions de tous les points omis par les ouverts de la preuve, car leurs degrés résiduels sont multiples de cinq. Le point choisi donne au contraire la valeur un, puisque la norme de son uniformisante est $\pi$. Cette seconde construction est indépendante de M1. Le plus petit degré d’échec et le sort des classes après passage aux coefficients rationnels restent indéterminés. [M2, p. 1, théorème 1.1, p. 3, lemme 2.1, p. 5, proposition 3.1, p. 7, lemme 4.2, p. 9, preuve du théorème] [M1, p. 2, discussion des limites] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf)

## Ce que l’on peut reprendre au cycle 32

**Fait du laboratoire.** Sur un cercle ordonné de six lampes, 20 des 64 mots évitent trois bits consécutifs égaux, y compris à travers la fermeture du cercle. Dans les deux instances $U$ et $S$, les sept premières règles supplémentaires sont communes. La huitième change. Les huit nombres de mots interdits par une règle et les 28 nombres de mots interdits par chaque paire coïncident, indices compris. Une seule intersection triple distingue les instances. [Démonstration du cycle 32, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Traduction et test.** La remarque 7.1 de M1 invite à chercher une mesure additive qui suit *où* portent les contributions, quand leur somme les efface. Ici, pour chaque mot admissible $w$, posons $d(w)=1_{E_8^U}(w)-1_{E_8^S}(w)$, où $E_i$ désigne les mots interdits par la règle $i$. La somme de $d$ sur les 20 mots vaut $2-2=0$. Sur chacun des sept événements communs $E_i$, les deux listes de comptes de la huitième règle sont également $(0,0,0,0,0,1,1)$. Les restreindre à $E_6\cap E_7$ change le résultat. Cette intersection contient le seul mot $001101$, interdit par la huitième règle de $U$ et admis par celle de $S$. Le détecteur $d\mapsto\sum_{w\in E_6\cap E_7}d(w)$ vaut donc **un**. Ainsi le témoin qui distingue les deux entrées est invisible à chacune des observations simples et doubles.

**Vérification par énumération.** À partir des huit supports et des bits interdits de chaque instance, les sommes des tailles des intersections d’ordres un, deux et trois valent respectivement $(29,10,1)$ et $(29,10,0)$. Toutes les intersections à quatre sont vides. L’inclusion-exclusion donne $20-29+10-1=0$ modèle pour $U$ et $20-29+10-0=1$ pour $S$. Le modèle de $S$ est $001001$, distinct du mot qui distinguait les deux intersections triples. [Table des huit événements et masques du témoin](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** La famille éclaire une étape déjà démontrée du cycle 32, le choix d’une mesure qui détecte une différence malgré l’égalité des comptes disponibles. Le trio précis vient du graphe des intersections du cycle. Les théorèmes de Gersten supposent des anneaux et des classes de K-théorie dont le cercle ne fournit aucun analogue construit. Le rapprochement donne une relecture du certificat local, sans procédure supplémentaire pour choisir de tels trios sur une formule quelconque. [Bilan et périmètre du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Contrôles et portée.** Lecture ciblée des textes paginés et vérification sur les images à 200 ppp des pages PDF 1, 16 et 21 de M1, 1 et 7 de M2. La contre-lecture a distingué l’extension de base non ramifiée de M1 et son anneau ramifié, ainsi que l’inversion de $\pi$ et le passage au corps des fractions dans M2. Les 64 affectations du témoin local ont été réénumérées et les intersections recoupées avec les masques du laboratoire. L’index de formalisation de la révision figée ne donne aucune entrée Gersten. Aucune preuve Lean de ces manuscrits n’a été compilée ici. Ces contrôles relèvent d’un seul lecteur et laissent ouverte la vérification indépendante des preuves de K-théorie.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026/An-Integral-Counterexample-to-Gerstens-Conjecture-September-25-2026.pdf#page=23) · [M2, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-Integral-Degree-Three-Gersten-Counterexample-September-26-2026/paper.pdf#page=10).

La [liste complète des 19 travaux](../../../laboratoire/02_LITERATURE/contre-exemples-entiers-gersten-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Niels Feld, *Finite-coefficient Gersten injectivity fails in ramified mixed characteristic* | 2026 | M1 [2] · Donne le précédent de la construction par poussée depuis un diviseur avec coefficients finis. M2 [2] · Donne le précédent du choix d’une classe sur un diviseur et de sa poussée. | à verser |
| Daniel Quillen, *Higher algebraic K-theory: I* | 1973 | M1 [18] · Fournit localisation, dévissage et applications résiduelles pour la poussée depuis le diviseur. M2 [11] · Identifie la K-théorie et la G-théorie sur les anneaux réguliers et fournit la localisation. | à verser |
| Joseph H. Silverman, *The Arithmetic of Elliptic Curves* · ISBN 9780387094939 | 2009 | M1 [19] · Identifie la classe de degré zéro à son point sur la courbe elliptique. | à verser |
| Hideya Matsumoto, *Sur les sous-groupes arithmétiques des groupes semi-simples déployés* | 1969 | M1 [10] · Présente le deuxième groupe de K-théorie par symboles et relations. M2 [7] · Annule le symbole qui fait obstacle au relèvement entier en degré trois. | à verser |
| Daniel Quillen, *On the cohomology and K-theory of the general linear groups over a finite field* | 1972 | M1 [16] · Calcule les groupes de K-théorie du corps fini qui figurent dans la suite de localisation. M2 [10] · Calcule le groupe du corps résiduel qui permet de relever ensuite sur le diviseur. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-209/README.md`](../../../fiches/openai-math-209/README.md)
