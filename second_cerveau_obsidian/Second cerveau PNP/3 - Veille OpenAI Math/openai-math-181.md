---
aliases:
  - "Famille 181 · Partager les arêtes en cycles pour orienter la glace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-181/README.md"
---

# Famille 181 · Partager les arêtes en cycles pour orienter la glace

Statut — Prépublication mathématique, appui local à la construction de témoins de CYC-0016.  
Relevé — 2026-11-28  
Mots-clés — Erdős–Gallai, partition d’arêtes, cycles simples, orientation eulérienne, glace Ih, flèche forcée  
Concepts — borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Comment ranger toutes les arêtes d’un graphe sans répétition en un nombre de cycles ou d’arêtes seules proportionnel au nombre de sommets ?** Le manuscrit obtient une telle partition pour tout graphe fini simple non orienté. Quand les degrés sont tous pairs, retirer les cycles de cette partition laisse encore des degrés pairs. On peut alors grouper aussi les arêtes restantes en cycles sans augmenter le nombre de parties.

**Pourquoi un graphe simple dont tous les degrés sont pairs admet-il une partition en $O(n)$ cycles simples ?** La partition initiale utilise au plus $Cn$ cycles et arêtes isolées. Après retrait des cycles, les degrés restants sont encore pairs. On peut regrouper les arêtes restantes en cycles en gardant la même borne.

**Que permet de conclure un conflit entre lectures sur un cycle fixé de la glace ?** Il exclut les deux sens de parcours de ce cycle pour cette partition. Sur le réseau de période deux, deux sorties prescrites au même site éliminent les 256 orientations de la partition testée, alors que 495 états de glace respectent encore ces lectures.

## En mots simples

Chaque lien doit être utilisé une seule fois, dans une boucle qui ne repasse par aucun point avant de se refermer ou comme lien isolé. Pour refermer beaucoup de chemins à la fois, la preuve garde des liens en réserve. Elle contrôle aussi le nombre de points dans les morceaux qui restent à traiter, ce qui borne le nombre total de groupes. Quand chaque point touche un nombre pair de liens, retirer une boucle conserve cette parité partout. Les liens isolés peuvent alors être regroupés en boucles sans dépasser le nombre de groupes déjà garanti.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Partir de la partition linéaire en cycles et arêtes du théorème principal et traiter le reste pair pour obtenir le corollaire en cycles seuls.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Retirer des cycles simples du reste constitué d’arêtes seules. — ancrage : « Tant qu’il reste une arête, on peut encore retirer un cycle simple. »
- **Hypothèse qui rend l’outil applicable** — La parité de tous les degrés se conserve quand on retire les cycles de la partition initiale. — ancrage : « En effet, retirer les cycles de la première partition laisse des degrés pairs. »
- **Forme d’obstacle levé** — Regrouper les arêtes seules sans accroître le nombre de parties. — ancrage : « Cette opération regroupe en cycles les arêtes prises séparément dans la partition sans augmenter le nombre total de parties. »
- **Ce que l’outil ne donne pas** — Les orientations cohérentes d’une partition fixée ne comprennent pas forcément toutes celles qui respectent les sens imposés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

Pour le théorème principal, des réservoirs d’arêtes servent à fermer des chemins. L’induction contrôle le nombre total de sommets des graphes restants aux différentes échelles. Le corollaire sur les degrés pairs intervient après cette étape. [M1, p. 2, 8 et 12, puis § 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf#page=8)

## Ce que démontre le manuscrit

Peut-on ranger chaque arête d’un graphe exactement une fois, soit dans une boucle qui ne repasse par aucun sommet avant son retour, soit comme arête seule ? Un arbre sur $n$ sommets exige déjà $n-1$ arêtes seules. Le manuscrit unique d’OpenAI, daté du 24 septembre 2026, démontre qu’il existe une constante absolue $C>0$ telle que **tout** graphe fini, simple et non orienté sur $n$ sommets admette une telle partition en au plus $Cn$ parties. Les cycles ont au moins trois arêtes et peuvent partager des sommets. Un graphe sans arête admet la partition vide. La borne compte les parties. Décrire tous leurs parcours arête par arête demande encore de lister les $m$ arêtes du graphe [M1, p. 1, théorème 1.1]. [Manuscrit original, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf)

Le passage décisif pour la glace est le corollaire 1.2. Si tous les degrés sont pairs, la même borne $Cn$ vaut avec des cycles seuls, même en présence de plusieurs composantes. En effet, retirer les cycles de la première partition laisse des degrés pairs. Tant qu’il reste une arête, on peut encore retirer un cycle simple. Cette opération regroupe en cycles les arêtes prises séparément dans la partition sans augmenter le nombre total de parties. Le manuscrit donne aussi une borne plus fine sous une hypothèse de densité sur toutes les grandes coupes. Le transfert ci-dessous utilise uniquement la première assertion [M1, p. 2, corollaire 1.2 et preuve].

## Ce que le laboratoire demande aux cycles

Dans CYC-0016, chaque oxygène a quatre liaisons et doit recevoir deux flèches. Les observations fixent déjà certains sens. Le laboratoire décide par flot si un état complet les respecte. Dans un état compatible, une flèche cachée $u\to v$ est réversible exactement quand un chemin caché orienté de $v$ à $u$ permet de fermer un cycle. Retourner ce cycle conserve les deux entrées de chaque site. [Énoncé de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Preuve et expérience de la flèche forcée]]

**Transfert.** Sur le réseau simple à quatre liaisons par site, prendre une partition du corollaire et choisir un sens de parcours pour chaque cycle construit immédiatement un état de glace. Chaque cycle apporte une entrée et une sortie à chacun de ses sommets. Deux cycles passent par chaque site. Si toutes les lectures d’un même cycle prescrivent un sens de parcours cohérent, les cycles qui restent libres peuvent être retournés indépendamment. Avec $f$ cycles libres, on obtient ainsi exactement $2^f$ témoins distincts dans cette partition. C’est un certificat positif, et une flèche sur un cycle entièrement caché a alors deux sens possibles. Sur ce réseau, $m=2n$ et chaque cycle consomme au moins trois arêtes. L’existence d’une partition en un nombre linéaire de cycles se déduisait donc déjà de la parité des degrés et de cette taille d’entrée.

## Vérification sur les 16 sites de période deux

J’ai pris les 32 liaisons dans l’ordre du générateur de CYC-0016. En groupant d’une part les indices de restes 0 et 1 modulo 4, d’autre part ceux de restes 2 et 3, on obtient huit cycles de longueur quatre. Les $2^8=256$ choix de sens donnent 256 orientations distinctes, toutes contrôlées aux seize sites. Pour compter l’ensemble des états, j’ai aussi choisi les deux sorties de chacun des huit sites A parmi ses quatre liaisons, en gardant les choix qui donnent deux entrées à chacun des huit sites B. [Générateur du réseau](../../../experiences/reseau_glace.py) · [Solveur de prolongement](../../../experiences/flot_glace.py)

| Lectures imposées | Témoins issus des huit cycles fixés | Tous les états compatibles |
|---|---:|---:|
| Aucune | 256 | 2 970 |
| Liaisons 0 et 1 toutes deux sortantes du site 0 | 0 | 495 |

Les liaisons 0 et 1 sont consécutives dans le même cycle. Les faire sortir toutes deux du site 0 empêche de suivre ce cycle dans un seul sens. Pourtant, orienter toutes les liaisons de restes 0 et 1 de A vers B, et les autres de B vers A, fournit un prolongement explicite. J’ai vérifié ses seize quotas, puis ceux d’un témoin renvoyé par le flot pour ces mêmes observations. Un conflit dans une partition fixée laisse donc ouverte la décision que prend le flot.

**Verdict.** La preuve du corollaire 1.2 fournit à CYC-0016 un moyen de construire des états et de certifier certaines flèches réversibles. Le critère exact dans un témoin général reste l’existence d’un chemin de retour orienté parmi les autres liaisons cachées. Aucune conséquence pour 3-SAT général n’est établie.

**Portée des contrôles.** Lecture du texte paginé aux p. 1–4, des principaux lemmes des sections 3 à 7 et de la fin de l’induction p. 31. Les quantificateurs et la borne du théorème 1.1 et du corollaire 1.2 ont été confrontés aux images des p. 1 et 2, avec des extraits rendus à 200 dpi. Le test adverse ci-dessus porte sur la période deux. L’index Lean fourni associe la déclaration `OAI.ErdosGallai.erdos_gallai` au fichier `OAI/Combinatorics/CycleDecomposition/Main.lean`. Je n’ai vérifié ni un journal de compilation tiers ni une compilation locale. Cette lecture ciblée et ces calculs relèvent d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 31 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-linear-cycle-and-edge-decomposition-of-every-graph-September-24-2026/main.pdf#page=31)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Matija Bucić et Richard Montgomery, *Towards the Erdős–Gallai cycle decomposition conjecture* | 2024 | M1 [4], p. 4–5, 9, 12 et 14–15. Le contrôle des extrémités, les chemins dans un réservoir et la scission par expansion sont adaptés à l’induction. | à verser |
| David Conlon, Jacob Fox et Benny Sudakov, *Cycle packing* | 2014 | M1 [5], p. 8, 18 et 22. La fermeture de chemins, le décompte sur le petit côté des coupes et la suppression d’arêtes terminales contrôlent les restes. | à verser |
| László Lovász, *On covering of graphs* | 1968 | M1 [10], p. 4. La décomposition en chemins et cycles fournit le corollaire utilisé pour limiter les multiplicités des extrémités. | à verser |
| Ron Aharoni et Penny Haxell, *Hall’s theorem for hypergraphs* | 2000 | M1 [1], p. 5. Le critère de couplage des hypergraphes garantit des choix disjoints lors du raccordement des chemins. | à verser |
| António Girão, Bertille Granet, Daniela Kühn et Deryk Osthus, *Path and cycle decompositions of dense graphs* | 2021 | M1 [7], p. 2. La proposition 6.3 donne par équivalence la borne plus fine du second volet du corollaire 1.2. | à verser |
| Ido Ben-Eliezer, Michael Krivelevich et Benny Sudakov, *Long cycles in subgraphs of (pseudo)random directed graphs* | 2012 | M1 [3], p. 15. Le lemme 2.3 est cité comme précédent de l’équilibrage par parcours en profondeur. M1 adapte ici l’argument de Bucić et Montgomery. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-181/README.md`](../../../fiches/openai-math-181/README.md)
