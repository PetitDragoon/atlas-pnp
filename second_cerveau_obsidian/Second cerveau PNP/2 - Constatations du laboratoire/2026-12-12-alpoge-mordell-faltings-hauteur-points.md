---
aliases:
  - "Mordell effectif et Faltings · Jusqu’où chercher les points rationnels d’une courbe ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-mordell-faltings-hauteur-points.md"
---

# Mordell effectif et Faltings · Jusqu’où chercher les points rationnels d’une courbe ?

Statut — Veille du 8 décembre 2026. La finitude classique est établie. Les bornes d’Alpöge sont des cibles Lean dont les preuves manquent dans l’archive contrôlée.  
Relevé — 2026-12-12  
Mots-clés — Alpöge, Alpoge, Mordell effectif, Faltings, points rationnels, courbe de genre au moins deux, hauteur logarithmique, dénominateur, borne effective, recherche exhaustive, modèle plan, variété abélienne, translaté, EffectiveMordell, UniformMordellCount  
Concepts — decision, borne, transfert, verification
Format — 2026-12-12, Codex, lecture des cibles et contrôle des quantificateurs.

## Questions et réponses

**Je sais qu’une équation a un nombre fini de solutions rationnelles. Comment savoir quand arrêter d’essayer des fractions ?** Il faut borner la taille des numérateurs et des dénominateurs réduits. Une borne de hauteur pour chaque coordonnée donnerait un domaine fini où chercher toutes les solutions. Une borne sur leur nombre peut laisser la dernière très loin.

**Que changerait la borne de Mordell effectif annoncée par Alpöge ?** Pour un modèle plan satisfaisant les hypothèses de genre et d’irréductibilité, le fichier donne une formule en fonction du corps et de l’équation. Elle majorerait la hauteur de chaque coordonnée de chaque point du corps considéré. La déclaration Lean contient encore `sorry`.

**Peut-on étendre cette conclusion à tous les points d’une sous-variété d’une variété abélienne ?** La cible `EffectiveFaltings` prévoit une alternative. Un point peut appartenir à un translaté d’un sous-groupe infini contenu dans la sous-variété. La borne proposée porte sur les points qui échappent à ce cas.

## En mots simples

Un inventaire peut avoir une seule entrée sans qu’on sache à quelle page la chercher. Pour une fraction, la hauteur mesure la taille des deux nombres nécessaires pour l’écrire sous forme réduite. Si l’équation donne une limite pour cette taille, on peut dresser une liste finie de candidats. À la fin de la liste, même l’absence de solution devient vérifiable.

## Ce que le carnet savait déjà

La recherche « hauteur Mordell » trouvait l’inventaire et la famille 004. Une question sur la taille des coordonnées des points d’une courbe de genre au moins deux plaçait la [[3 - Veille OpenAI Math/openai-math-019|famille 019]] en tête. Son deuxième manuscrit étudie la reconnaissance des points par les sections sur un corps $p$-adique et le passage au global sous conditions de descente. Ici, on cherche une limite numérique sur les coordonnées pour un corps de nombres fixé.

Pour une courbe lisse, projective, géométriquement intègre, de genre au moins deux sur un corps de nombres $K$, le théorème de Faltings donne la finitude de l’ensemble des points sur $K$. Cette conclusion seule laisse la taille des coordonnées indéterminée. [Faltings, 1983, BIB-02343](https://doi.org/10.1007/BF01388432)

## Trois garanties à distinguer

**Hauteur.** Dans `EffectiveMordell.lean`, lignes 47–52, $d=[K:\mathbb Q]$, $D_K$ désigne le discriminant, $\delta$ majore le degré total du polynôme en deux variables et $H$ majore la hauteur logarithmique absolue de chaque coefficient. Sur une clôture algébrique, le polynôme doit être irréductible et son corps de fonctions doit avoir genre au moins deux, au sens des définitions du fichier. Pour tout point affine $P$ sur $K$ annulant le polynôme et chaque coordonnée $j$, la cible est

$$
h(P_j)\le (15\delta d)^{2\cdot10^9 d}(1+H+\log |D_K|)+(15\delta d)^{4\cdot10^{16}d}.
$$

Le théorème final associe `Plane` et `PlaneGenus`. Le second volet relie deux définitions du genre. L’expression `JointStatement` donnée après eux est une définition distincte. Un degré total élevé peut aussi décrire une courbe singulière de petit genre. Il faut donc vérifier le genre du modèle lisse. [Archive, lignes 35–37 et 101–121](https://alpo.ge/statements_only.tar.gz)

**Nombre.** Dans `UniformMordellCount.lean`, lignes 62–73, la cible borne le cardinal par une fonction du genre augmenté du degré du corps. Une liste annoncée de longueur au plus dix peut encore contenir un point inconnu après la découverte du neuvième.

**Exception.** Dans `EffectiveFaltings.lean`, lignes 95–122, la présentation comprend les équations et les lois de groupe dans des cartes. Pour un point $P$ aux coordonnées dans le corps, le premier cas autorise un sous-groupe infini de points algébriques dont le translaté par $P$ reste dans le lieu étudié. Dans l’autre cas interviennent notamment les hauteurs des coefficients des équations et des lois. [Guide de Waterloo, section VII](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Déduction vérifiable sur les rationnels

Pour $u/v$ réduit avec $v>0$, $h(u/v)=\log\max(|u|,v)$. Avec une majoration certifiée $h\le B$, choisir un entier $T$ majorant $e^B$ par excès. Énumérer les couples avec $|u|\le T$ et $1\le v\le T$, réduire, puis tester les paires de coordonnées par substitution exacte. Par exemple, pour $B=\log 3$, les fractions positives réduites sont $1/3,1/2,2/3,1,3/2,2,3$. Avec leurs opposées et zéro, on obtient quinze valeurs possibles et 225 couples à tester.

Le passage d’une limite sur la hauteur à une recherche finie est élémentaire. Le temps de cette recherche dépend de $T$ et du coût des tests. La [[2 - Constatations du laboratoire/2026-12-12-alpoge-skolem-borne-premier-zero|borne sur un premier zéro]] fournit une autre occasion de distinguer couverture des témoins et coût du parcours.

## Ce qui reste à vérifier

- **Familles** — construction, logique
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — théorie des nombres

Les trois déclarations finales contrôlées dans l’[[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|archive recensée]] portent `sorry`. La vérification à reprendre concerne la borne, le raccord des deux genres et le traitement des translatés. L’exemple de fractions vérifie seulement la conversion de hauteur.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (précise la différence entre le nombre de points et la hauteur des coordonnées dans les cibles de Mordell et Faltings)
- compare : [[3 - Veille OpenAI Math/openai-math-019|Famille 019 · Des sections aux points rationnels, sur un corps p-adique puis sur un corps de nombres]] (compare la recherche bornée des points sur un corps de nombres et leur reconnaissance par les sections sur un corps local)
- compare : [[2 - Constatations du laboratoire/2026-12-12-alpoge-skolem-borne-premier-zero|Problème de Skolem · Quand une borne sur le premier zéro rend-elle la décision possible ?]] (rapproche deux conditions d’arrêt, couvrir toutes les coordonnées possibles ou couvrir un premier indice d’annulation)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-mordell-faltings-hauteur-points.md`](../../../fiches/2026-12-12-alpoge-mordell-faltings-hauteur-points.md)
