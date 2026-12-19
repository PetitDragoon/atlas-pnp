---
aliases:
  - "Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md"
---

# Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?

Statut — Veille ciblée du 29 novembre 2026 : lecture séparée des deux articles par deux contextes Claude Opus 5.5, confrontée par la direction. Résultats annoncés, non vérifiés par un mathématicien ; aucune compilation Lean rejouée.  
Relevé — 2026-11-29  
Mots-clés — VP, VNP, Valiant, permanent, cycle hamiltonien, diagonalisation, compression, géométrie métrique, espace CAT(0), longueur de fil, rang sur coupures équilibrées, spectre de Strassen, borne à toute longueur, passage au booléen  
Concepts — borne, barriere, transfert, verification, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment montrer qu’un circuit doit être grand à toute taille assez grande lorsque le coût de son calcul dépend des distances entre ses parties ?** Les deux articles examinés annoncent un argument qui couvre deux cas. Si les distances résistent au raccourcissement, les rangs aux coupures imposent la borne. Si elles se contractent, les auteurs tirent une contradiction de l’accélération du calcul supposé. Ces conclusions portent sur des circuits algébriques.

**La preuve passe-t-elle par une compression et une diagonalisation ?** Chez OpenAI, oui, explicitement : on raccourcit des fils, et l’économie sert à diagonaliser. Chez Anthropic, la diagonalisation conclut un des deux cas ; le mot « compression » n’apparaît pas, l’équivalent le plus proche est une accélération par découpage des calculs.

**Que fournissent-elles au carnet ?** Un contact fort avec le blocage « borne à toute longueur » : les deux obtiennent la borne pour toute taille assez grande, et non de loin en loin.

## En mots simples

On suppose qu’un petit circuit effectue le calcul voulu et on examine ce qui passe entre ses parties. On traduit cette information en distances. Si ces distances résistent à tout raccourcissement, elles imposent déjà un circuit de grande taille. Dans le cas contraire, le raccourcissement permet de reprendre le calcul plus vite et conduit à une contradiction. Les deux articles annoncent ainsi une borne à toute taille assez grande.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Dans les deux arguments annoncés, lire des rangs sur des coupures comme des distances, puis distinguer rigidité et contraction.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Lire le rang comme une longueur ou une donnée spectrale de la géométrie métrique. — ancrage : « Ce rang devient une longueur : longueur euclidienne d’un fil chez OpenAI, « point spectral » proche du spectre asymptotique de Strassen chez Anthropic. »
- **Hypothèse qui rend l’outil applicable** — L’hypothèse d’un petit circuit donne des termes de petit rang aux coupures du réseau. — ancrage : « Un petit circuit donne une somme de termes de petit rang à travers des coupures équilibrées d’un réseau. »
- **Forme d’obstacle levé** — Dans le cas où les distances se contractent, l’économie permet de rejouer le calcul assez vite pour obtenir une contradiction. — ancrage : « Il permet de rejouer le circuit supposé à l’intérieur de lui-même plus vite qu’il ne s’exécute, ce qui mène à une contradiction : une diagonalisation. »
- **Ce que l’outil ne donne pas** — Les arguments lisent une composante du polynôme formel. Les valeurs sur les entrées binaires ne la déterminent pas.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Les deux énoncés

| | Anthropic | OpenAI |
|---|---|---|
| Polynômes visés | cycle hamiltonien sur tout corps ; permanent hors caractéristique deux | une famille explicite de VNP, puis cycle hamiltonien, permanent hors caractéristique deux, complexité déterminantale |
| Borne | plus de 2^(c·(log m)^(4/3)) portes | exp(Ω((log n)^(5/4))) portes |
| Circuits approchés | oui | oui (circuits de bord) |
| Couvert par Lean | les quatre énoncés principaux ; pas le lien avec la conjecture de Mulmuley et Sohoni | circuits exacts, borne superpolynomiale ; pas le bord, pas la borne quantitative pour la famille témoin |

Les deux bornes sont superpolynomiales et restent sous la quasi-polynomiale. L’exposant d’Anthropic (4/3) est le plus fort. [Lecture Anthropic](../../../laboratoire/02_LITERATURE/veille-vp-vnp/lecture-anthropic.md) · [Lecture OpenAI](../../../laboratoire/02_LITERATURE/veille-vp-vnp/lecture-openai.md)

## La méthode commune : une dichotomie géométrique

1. **On change des rangs en distances.** Un petit circuit donne une somme de termes de petit rang à travers des coupures équilibrées d’un réseau. Ce rang devient une longueur : longueur euclidienne d’un fil chez OpenAI, « point spectral » proche du spectre asymptotique de Strassen chez Anthropic.
2. **Premier cas : la géométrie est rigide** (aucun raccourcissement chez OpenAI, cas « plat » chez Anthropic). Le rang sur les coupures équilibrées force alors un grand circuit. C’est la borne.
3. **Second cas : la géométrie se contracte.** Le raccourcissement est une compression. Il permet de rejouer le circuit supposé à l’intérieur de lui-même plus vite qu’il ne s’exécute, ce qui mène à une contradiction : une diagonalisation. Chez Anthropic, elle passe par des « accélérateurs » et se dit « indirecte ».
4. **Aucune des deux ne sait lequel des deux cas est vrai.** La preuve couvre les deux.

`[Inférence]` La diagonalisation échappe ici à la relativisation parce qu’elle lit les paramètres du circuit supposé, pas seulement ses réponses. Les articles n’analysent ni la relativisation ni l’algébrisation ; Anthropic note que ses points spectraux ne sont pas explicites, ce qui les éloigne d’une « propriété naturelle ».

## Ce que cela change pour le carnet

- **Blocage « borne à toute longueur »** : contact fort, relevé par les deux lecteurs. Chez Anthropic, une accélération obtenue à une seule échelle se propage à toutes les échelles plus grandes. Chez OpenAI, la contradiction se fait à la longueur même du circuit supposé : vérifié par le lecteur dans le fichier Lean de la diagonale. [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|Blocage]]
- **Blocage « témoin choisi par oracle »** : contourné dans le monde algébrique. On ne choisit aucun témoin, on somme sur tous les calculs puis on réduit modulo un premier. L’analogue booléen serait une classe de comptage modulaire. [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|Blocage]]
- **Fiches 06, 11 et 378** : l’article d’OpenAI adapte un « schéma carré » tiré du texte d’Anthropic sur 3-SAT en temps sous-exponentiel. Algorithmes et bornes inférieures partagent ici leurs outils.
- **La voie géométrique de pequalnp.com**, dont le carnet a compilé une borne le 29 novembre, n’est pas celle qui a abouti.

## Deux questions vérifiables pour un cycle

`[Inférence]` Propositions des lecteurs, non éprouvées.

- ~~**Jusqu’où le rejeu tolère-t-il le degré ?**~~ **Question mal posée, corrigée le 29 novembre 2026 par le bibliothécaire du cycle 81.** Le degré du circuit n’est pas l’obstacle : par l’homogénéisation de Strassen, un circuit de taille s, quel que soit son degré formel, donne ses composantes homogènes de degré au plus d en taille O(s·d²) ([Bürgisser, *Completeness classes in algebraic complexity theory*, 2024, proposition 2.2](https://arxiv.org/abs/2406.06217), lu par le bibliothécaire). La borne d’OpenAI, qui ne vise que la composante de degré n, vaut donc pour un circuit de degré quelconque. L’obstacle booléen est ailleurs : un circuit booléen calcule f_n + Σ(Z_i² − Z_i)·Q_i, dont la composante de degré n n’est plus f_n. Il manque une borne « fonctionnelle », vraie pour tout polynôme qui coïncide avec f_n sur les entrées 0 et 1 ; on n’en connaît que pour des circuits de profondeur 3 ou 4 ([Forbes, Kumar et Saptharishi, 2016](https://arxiv.org/abs/1605.04207)). [Sources du cycle 81](../../../laboratoire/02_LITERATURE/CYC-0081-sources.md)
- **Le langage du cycle 62 admet-il une version rembourrée ?** Un solveur rapide à une longueur donnerait un solveur à toute longueur plus grande, comme la propagation d’échelle d’Anthropic. Critère : le témoin C-429 doit être exclu par construction.

## Limites

- Lecture d’un seul contexte par article ; textes extraits sans rendu des formules pour Anthropic ; environ mille fichiers Lean non lus côté OpenAI.
- Les preuves ne sont pas vérifiées par des mathématiciens ; leur formalisation Lean n’a pas été recompilée par le carnet.
- La formalisation d’OpenAI renvoie à une rédaction différente du texte du 23 novembre.
- Les rapprochements avec le carnet sont des inférences des lecteurs et de la direction.

## Provenance

Lecteurs : deux contextes Claude Opus 5.5, consigne commune, partis du carnet avant les articles. Confrontation et rédaction : direction. Signalement initial de la méthode : l’auteur du carnet. Voir la [[1 - Fiches de fond/12-vp-vnp|fiche 12]].

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 13), aligné sur la correction de la fiche de résolution VP ≠ VNP (lot 1).**
  - Dans « Les deux énoncés », « restent sous la quasi-polynomiale » est ambigu. Les bornes 2^(c·(log m)^(4/3)) et exp(Ω((log n)^(5/4))) sont quasi-polynomiales au sens large (2^polylog). Lire : elles sont superpolynomiales mais restent en deçà de n^(log n) = 2^((log n)²).
  - Dans les « Autres questions », « espaces à courbure négative » est inexact : un espace CAT(0) admet aussi le cas plat. Lire : espaces à courbure négative ou nulle (CAT(0)).

## Autres questions

**Les deux preuves suivent-elles la voie géométrique attendue ?** Non. Aucune n’utilise les représentations de groupes ni les orbites du programme de Mulmuley. Les deux sont géométriques, mais d’une géométrie de distances : longueurs de fils dans l’espace euclidien chez OpenAI, espaces à courbure négative chez Anthropic.

**Qu’est-ce qui empêche d’en tirer P ≠ NP ?** Les deux preuves lisent le polynôme formel calculé (sa partie multilinéaire, sa composante de bas degré). Un circuit booléen peut ajouter des termes en x² − x qui faussent ces lectures sans changer les valeurs sur {0, 1}. Ce n’est pas une affaire de degré du circuit, que l’homogénéisation neutralise, mais de partie multilinéaire.

## Liaisons

- précise : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (précise la méthode des deux preuves annoncées dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-borne-a-toute-longueur|Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?]] (relie la propagation de la borne à toutes les tailles au blocage décrit dans)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|Blocage · Peut-on choisir un témoin cohérent sans oracle ?]] (relie la somme sur tous les calculs au blocage décrit dans)
- compare : [[3 - Veille OpenAI Math/openai-math-379|Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols]] (compare la preuve d’OpenAI aux manuscrits recensés dans)
- prolonge : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (complète par un exemple récent la diagonalisation du catalogue de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md`](../../../fiches/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode.md)
