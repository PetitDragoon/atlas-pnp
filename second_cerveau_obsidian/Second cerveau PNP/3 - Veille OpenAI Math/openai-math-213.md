---
aliases:
  - "Famille 213 · Percolation au seuil critique et certificat de coupure dans la glace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-213/README.md"
---

# Famille 213 · Percolation au seuil critique et certificat de coupure dans la glace

Statut — Lecture ciblée de deux prépublications. Appui local à la construction du témoin de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — percolation de Bernoulli, quasi-transitivité, couplage, flux, glace Ih  
Concepts — modele, coupure, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Un amas infini peut-il apparaître exactement à la probabilité critique d’ouverture des liaisons ?** Sur un graphe infini, connexe, localement fini et quasi-transitif, la réponse est presque sûrement négative si le seuil est strictement inférieur à un. Sur le réseau cubique à trois dimensions, le résultat vaut aussi pour les sites ouverts indépendamment, à leur propre seuil.

**Sur quels réseaux la percolation indépendante des liaisons exclut-elle un amas infini au seuil critique ?** M2 couvre les graphes infinis, connexes, non orientés, localement finis et quasi-transitifs avec $p_c<1$. Pour le réseau cubique $\mathbb Z^3$, M1 traite aussi les sites indépendants, à leur propre seuil.

**Comment préparer une coupure de glace impossible qui échappe à la propagation locale ?** Sur un bord de taille $b$, choisir strictement plus de $b/2$ liaisons sans extrémité commune et les orienter vers l’extérieur. Chaque site ne reçoit qu’une prescription au plus, alors que le bilan global exige autant d’entrées que de sorties. Le test suppose la région déjà fournie.

## En mots simples

On ouvre les liaisons d’un réseau indépendamment les unes des autres. Au-dessous du seuil, aucune région connectée par ces liaisons ne s’étend à l’infini. La définition du seuil ne dit pas ce qui se passe exactement à cette valeur. Dans le réseau cubique, si une région infinie y apparaissait avec une chance positive, on pourrait assembler des connexions entre morceaux finis et en faire apparaître une à une probabilité d’ouverture un peu plus faible. Cela contredirait la définition du seuil.

## Ce qui a débloqué

- **Familles** — local-global, contradiction
- **Sphère de départ** — probabilités
- **Transformation** — Dans le cas cubique, traduire l’existence au seuil en conditions de connexion finies qui persistent sous une petite diminution du paramètre.
- **Sphère d’accueil** — probabilités
- **Outil** — Comparer les connexions finies puis assembler les régions. — ancrage : « La preuve compare des connexions dans des régions finies, puis assemble ces régions. »
- **Hypothèse qui rend l’outil applicable** — Dans le modèle cubique de M1, les liaisons ou les sites sont ouverts indépendamment, chacun des deux modèles à son propre seuil. — ancrage : « Sur le réseau cubique infini $\mathbb Z^3$ des plus proches voisins, la probabilité d’un amas infini au seuil critique est nulle. Le manuscrit l’établit aussi pour l’ouverture indépendante des *sites*, où tous les sommets du chemin, extrémités comprises, doivent être ouverts. Chaque modèle a son propre seuil. »
- **Forme d’obstacle levé** — Faire passer une connexion infinie supposée au seuil à un paramètre où elle est impossible. — ancrage : « Si un amas infini existait au seuil, l’assemblage en produirait un avec probabilité positive à un paramètre strictement inférieur »
- **Ce que l’outil ne donne pas** — Le transfert déterministe au témoin de coupure contrôle un bord fourni en entrée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que se passe-t-il au seuil critique ?

On ouvre au hasard et indépendamment chaque liaison d’un réseau avec probabilité $p$. Un amas réunit les sommets reliés par des chemins ouverts. Le seuil $p_c$ est la borne inférieure des paramètres pour lesquels un amas infini existe avec probabilité strictement positive. La définition laisse ouverte la question de ce qui se passe exactement en $p_c$.

**M1.** Sur le réseau cubique infini $\mathbb Z^3$ des plus proches voisins, la probabilité d’un amas infini au seuil critique est nulle. Le manuscrit l’établit aussi pour l’ouverture indépendante des *sites*, où tous les sommets du chemin, extrémités comprises, doivent être ouverts. Chaque modèle a son propre seuil. La preuve compare des connexions dans des régions finies, puis assemble ces régions. Si un amas infini existait au seuil, l’assemblage en produirait un avec probabilité positive à un paramètre strictement inférieur [M1, p. 1, théorème 1.1, p. 3 et 19]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-bond-and-site-percolation-on-the-cubic-lattice-September-24-2026/paper.pdf)

**M2.** Pour tout graphe non orienté infini, connexe, localement fini et quasi-transitif, si $p_c(G)<1$, la percolation indépendante des **liaisons** n’a presque sûrement aucun amas infini au seuil. La quasi-transitivité signifie que les symétries du graphe répartissent ses sommets en un nombre fini d’orbites. L’inégalité stricte est indispensable car à $p=1$ le graphe entier est ouvert. M2 englobe ainsi la partie « liaisons » de M1 et tous les réseaux $\mathbb Z^d$ de dimension $d\geq2$. Les théorèmes portent sur des graphes infinis et ne prennent aucune instance SAT finie en entrée [M2, p. 2, théorème 1.1, p. 39, corollaire 10.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/paper.pdf)

## Deux opérations sur un bord

Les deux textes comparent la probabilité d’atteindre à la fois un ensemble non vide de relais et une cible à celle d’atteindre les relais, multipliée par une borne commune aux probabilités de poursuivre vers la cible. En prenant le minimum sur les relais, ce produit donne une **borne inférieure**. M1 traite les hyperarêtes indépendantes d’un hypergraphe fini, M2 les arêtes indépendantes d’un graphe dénombrable et prend l’infimum si les relais sont en nombre infini. L’affectation des flèches de glace sous la règle « deux entrent, deux sortent » couple les liaisons voisines. Le rapprochement avec le laboratoire porte sur la partie déterministe des preuves [M1, p. 3, proposition 2.1] [M2, p. 21, théorème 6.1].

**Dans les manuscrits.** Sur le quadrillage plan, M1 considère les arêtes traversées par un contour dual de longueur $m$. En choisir une et écarter toutes celles qui touchent ses extrémités élimine au plus sept arêtes, choix compris, puisque chaque sommet a degré quatre. En répétant l’opération, on en garde au moins $m/7$ sans extrémité commune, ce qu’on appelle un couplage [M1, p. 8, lemme 3.1]. M2 additionne les bords orientés des carrés représentant les sites atteints dans une exploration plane. Chaque côté intérieur figure deux fois en sens opposés. Après annulation, le contour restant permet de compter des échecs distincts [M2, p. 39, preuve de la proposition 9.3].

**Dans le laboratoire.** CYC-0026 exhibe, pour toute période paire $n\geq4$, une région $R$ de huit sites du réseau de glace. Chaque site doit recevoir et émettre deux flèches. Les neuf liaisons intérieures comptent chacune deux fois dans la somme des degrés, d’où $4\times8-2\times9=14$ liaisons de bord. Le cycle prescrit huit sorties aux extrémités toutes distinctes. Elles passent la propagation locale et les contrôles de tranches. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin et mesures]]

**Transfert et test.** La région étant fournie, on peut chercher un couplage sur son bord. Si celui-ci a $b$ liaisons et que le couplage en contient strictement plus de $b/2$, les orienter toutes vers l’extérieur construit un certificat. Chaque site voit au plus une flèche, trop peu pour déclencher la règle locale. Pourtant la somme des bilans « sorties moins entrées » sur la région doit être nulle. Chaque flèche intérieure s’y annule avec le signe opposé à son autre extrémité, comme les côtés intérieurs de M2. Il faut donc exactement $b/2$ sorties. Pour $b=14$, la sélection gloutonne de M1 garantit seulement deux liaisons. Il faut vérifier que le bord considéré en offre huit.

Aux périodes **4 et 6**, j’ai énuméré sur la région fournie les $\binom{14}{8}=3\,003$ choix de huit liaisons. À chaque période, **64** choix touchent seize sommets distincts, dont le choix publié. Orientés vers l’extérieur, les 64 passent chacun la propagation, les tranches historiques et les contrôles de la quatrième coordonnée et de sa parité. Le flot refuse les 64. Même si les six liaisons libres entraient toutes, le flux sortant net vaudrait encore $8-6=2$. L’énumération porte sur ce bord et ces deux périodes. La preuve du cycle assure l’existence du motif publié à toutes les périodes paires $n\geq4$. [Générateur et contrôles utilisés](../../../experiences/glace_motif_transportable.py) · [Audit antérieur du cycle](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0026-audit.md)

**Verdict.** La sélection d’arêtes disjointes et l’annulation des incidences intérieures aident à construire et vérifier des variantes du certificat de CYC-0026 sur une coupe donnée. La découverte de la coupe, le minimum de lectures aux grandes périodes et la complexité générale de SAT restent ouverts à ce rapprochement.

## Portée de la lecture

Lecture ciblée des textes paginés et contrôle sur les images des PDF à 200 ppp pour M1 p. 1, 3 et 8 et M2 p. 2, 21 et 39. La contre-lecture a vérifié les seuils propres aux deux modèles, la restriction de M2 aux liaisons et le sens des deux bornes sur le couplage. L’index du dépôt associe au cas cubique la déclaration Lean `OAI.CriticalZ3.critical_no_infinite`. Le contrôle effectué ici porte sur son inscription au catalogue, sans compilation locale ni audit indépendant des deux preuves. [Index Lean à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Critical-bond-and-site-percolation-on-the-cubic-lattice-September-24-2026/paper.pdf#page=19) · [M2, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/No-percolation-at-criticality-on-quasi-transitive-graphs-September-24-2026/paper.pdf#page=40).

La [liste complète des 22 travaux](../../../laboratoire/02_LITERATURE/percolation-critique-quasi-transitive-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| ChatGPT 5.6, *Percolation at criticality* | 2026 | M1 [3] · Donne la représentation des sites par un hypergraphe d’incidence indépendant. | à verser |
| G. R. Grimmett et J. M. Marstrand, *The supercritical phase of percolation is well behaved* | 1990 | M1 [7] · Donne la recherche de couches par des événements de fermeture disjoints. M2 [14] · Fournit la construction par germes, les réserves d’arêtes fraîches et l’exploration adaptative des blocs. | à verser |
| Gady Kozma, Shahaf Nitzan, *A reduction of the θ(p\_c)=0 problem to a conjectured inequality* | 2024 | M1 [12] · Fournit le cadre de renormalisation et les estimations symétriques sur les portions de faces. M2 [22] · Fournit la construction par germes, les réserves d’arêtes fraîches et l’exploration adaptative des blocs. | à verser |
| Tom Hutchcroft, *Critical percolation on any quasi-transitive graph of exponential growth has no infinite clusters* | 2016 | M2 [19] · Traite tous les graphes quasi-transitifs à croissance exponentielle. | à verser |
| Romain Tessera, Matthew C. H. Tointon, *A finitary structure theorem for vertex-transitive graphs of polynomial growth* | 2021 | M2 [30] · Fournit le quotient à une échelle et le contrôle de ses stabilisateurs. | à verser |
| J. van den Berg, O. Häggström, J. Kahn, *Some conditional correlation inequalities for percolation and related processes* | 2006 | M1 [15] · Donne le rééchantillonnage conditionnel des amas sous séparation. M2 [35] · Donne l’association conditionnelle et l’alternance des mises à jour d’amas dans la borne pivotale. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-213/README.md`](../../../fiches/openai-math-213/README.md)
