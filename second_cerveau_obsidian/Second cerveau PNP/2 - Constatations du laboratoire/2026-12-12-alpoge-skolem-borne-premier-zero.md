---
aliases:
  - "Problème de Skolem · Quand une borne sur le premier zéro rend-elle la décision possible ?"
origine: "laboratoire"
releve: "2026-12-12"
source: "fiches/2026-12-12-alpoge-skolem-borne-premier-zero.md"
---

# Problème de Skolem · Quand une borne sur le premier zéro rend-elle la décision possible ?

Statut — Veille conditionnelle. La déduction algorithmique ci-dessous se vérifie directement. La borne arithmétique qui en serait la prémisse figure parmi les annonces du 8 décembre 2026.  
Relevé — 2026-12-12  
Mots-clés — Skolem, récurrence linéaire entière, premier zéro, borne effective, calculabilité, premier témoin, progression arithmétique, positivité, suite récurrente, ordre arbitraire, Alpöge, SkolemDecidable  
Concepts — decision, borne, transfert  
Format — 2026-12-12, Codex, lecture des définitions et vérification de l’implication.

## Questions et réponses

**Comment certifier qu’une suite calculable ne rencontrera jamais zéro si on n’en a vu aucun jusqu’ici ?** Il suffit de prouver que, chaque fois qu’un zéro existe, l’un d’eux apparaît avant une limite calculable à partir de l’entrée. Une fois tous les termes jusqu’à cette limite examinés, on peut aussi conclure sur les entrées sans zéro.

**Quelle partie du problème de Skolem l’archive d’Alpöge formule-t-elle en Lean ?** Pour les récurrences linéaires entières d’ordre arbitraire, elle énonce l’existence d’un décideur, une borne explicite sur un premier zéro éventuel et un calcul de l’ensemble des indices d’annulation. Le théorème qui regroupe ces déclarations porte encore `sorry`.

**Cette borne donnerait-elle une procédure rapide, et que dit le fichier de la positivité ?** La calculabilité garantit la terminaison. Le coût en bits dépend aussi de la borne et de la taille des termes calculés. Le volet de décision de la positivité dans `SkolemProblem.lean` impose une hypothèse supplémentaire de récurrence simple.

## En mots simples

Chaque terme est déterminé par les précédents. On sait donc chercher un zéro et s’arrêter dès qu’on en trouve un. Sur une suite qui l’évite toujours, cette recherche peut continuer indéfiniment. Une borne calculable sur la première rencontre possible donnerait une règle d’arrêt pour les deux réponses.

## Ce que dit le fichier

Dans `SkolemProblem.lean`, prendre un ordre $N$, des coefficients entiers et $N$ valeurs initiales, tous de valeur absolue au plus $M$. La définition `SkolemBound B` impose que toute suite de ces paramètres qui rencontre zéro le rencontre à un indice $k\le B(N,M)$. L’égalité au seuil compte. Le fichier donne la formule `skolemExplicit`, sa calculabilité comme proposition distincte et la propriété qui la relie au premier témoin. Il énonce aussi une représentation calculable des zéros par une liste finie d’indices et une liste finie de progressions arithmétiques. La restriction de simplicité concerne la décision du signe dans `positivityDecision` (polynôme caractéristique séparable et de terme constant non nul). [Archive primaire, SkolemProblem.lean et SkolemPositivity.lean](https://alpo.ge/statements_only.tar.gz) · [Description des énoncés 40 et 41](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)

## Ce qui rendrait la décision possible

- **Familles** — logique
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — logique et preuve

**Déduction vérifiée.** Calculer $M$ sur l’entrée, puis $B(N,M)$. Tester exactement les termes d’indice 0 à $B(N,M)$ inclus. Si l’un est nul, son indice est un témoin. Si aucun ne l’est, la contraposée de `SkolemBound B` donne la réponse négative. Cette déduction utilise deux prémisses distinctes, la calculabilité de $B$ et la garantie que $B$ couvre un premier témoin. Écrire une formule pour $B$ laisse à démontrer sa propriété de couverture.

**Limite de transfert.** Pour un autre problème d’existence, il faudrait définir ses propres paramètres d’entrée et prouver sa propre borne de témoin. Pour une conclusion en temps polynomial il faudrait aussi borner le coût du calcul et du parcours dans la longueur binaire de l’entrée. L’archive ne fournit pas un tel transfert.

## Ce que le carnet savait déjà

Sur la question « Comment passer de la finitude des points rationnels à une borne que l’on peut calculer ? », le moteur retrouvait le [[2 - Constatations du laboratoire/2026-12-03-resolution-stepanov-bombieri|comptage sur corps finis]]. Ici le paramètre à majorer est l’indice d’une première occurrence dans une suite infinie. La [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|fiche d’ensemble]] situe cette cible parmi les annonces et identifie l’archive dont elle provient.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-12-alpoge-41-enonces-arithmetiques|Alpöge, 8 décembre 2026 · Que contient l’annonce sur abc, Roth, Mordell, Vojta et les fonctions L ?]] (précise les hypothèses pour passer d’une borne effective du premier zéro à une décision sur les récurrences entières)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-12-alpoge-skolem-borne-premier-zero.md`](../../../fiches/2026-12-12-alpoge-skolem-borne-premier-zero.md)
