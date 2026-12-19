---
aliases:
  - "Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-deux-lampes-equilibrees.md"
---

# Deux lampes à 50 % peuvent cacher tout 3-SAT dans leur coïncidence

Statut — Équivalence de complexité démontrée sur papier, décompte des deux sorties vérifié dans Lean  
Relevé — 2026-11-28  
Mots-clés — SAT, promesse, coïncidence, corrélation, réduction polynomiale, modèles complets  
Concepts — decision, verification, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment décider si deux sorties peuvent être vraies simultanément quand chacune est vraie dans exactement la moitié des états autorisés ?** Les fréquences individuelles autorisent aussi bien l’absence de coïncidence que sa présence. À partir d’une formule, on peut construire des clauses équilibrant chaque sortie et donnant exactement autant d’états de double allumage que de solutions de la formule. Décider la coïncidence sur ces clauses décide donc l’existence d’une solution.

**Si deux lampes s’allument chacune une fois sur deux, a-t-on une chance sur quatre de les voir allumées ensemble ?** Une chance sur quatre suppose leur indépendance. Avec 2N modèles complets et k doubles allumages, les effectifs de 00, 01, 10 et 11 sont k, N−k, N−k et k. Les mêmes fréquences individuelles permettent k = 0.

**Peut-on décider en temps polynomial si deux lampes équilibrées peuvent s’allumer ensemble quand on connaît les clauses ?** Chaque affectation source et chaque valeur de U imposent un prolongement unique dans le montage. Le nombre de doubles allumages y est exactement le nombre de solutions de la 3-SAT source. Un décideur polynomial sur tous les montages promis existe si et seulement si P = NP.

## En mots simples

Deux sorties peuvent chacune être actives la moitié du temps et ne jamais l’être ensemble. Pour voir ce que les règles peuvent cacher, on laisse une sortie libre. L’autre la copie quand le choix initial satisfait les règles et prend la valeur opposée dans les autres cas. Chaque sortie reste ainsi équilibrée. Chaque choix qui satisfait les règles donne exactement un état où les deux sorties sont actives.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Encoder l’existence d’une solution dans la coïncidence de deux sorties tout en imposant l’équilibre individuel de chacune.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Faire copier la sortie libre si la formule est satisfaite, et inverser sa valeur dans l’autre cas. — ancrage : « Si le réglage satisfait F, la lampe V copie U. Sinon, V prend la valeur opposée. »
- **Hypothèse qui rend l’outil applicable** — Le choix des entrées et de la sortie libre détermine tous les fils cachés de façon unique. — ancrage : « Chaque réglage des interrupteurs et de U a donc **une unique extension** à toutes les variables de la formule produite, fils cachés compris. »
- **Forme d’obstacle levé** — Conserver l’information sur les solutions dans des sorties dont les fréquences individuelles sont fixées. — ancrage : « Le nombre de doubles allumages y est exactement le nombre de solutions de la 3-SAT source. »
- **Ce que l’outil ne donne pas** — L’équivalence laisse ouverte la décision en temps polynomial pour l’ensemble des montages promis.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Un montage est donné par ses clauses. On garantit qu'il fonctionne dans au moins un état et que, parmi tous ses états complets autorisés, chacune de deux lampes est allumée exactement une fois sur deux. Peut-on décider rapidement s'il existe un état où **les deux sont allumées ensemble** ?

Un algorithme uniforme de temps polynomial qui répondrait correctement pour tout montage ainsi promis existe si et seulement si P = NP. Ce résultat renforce un [[1 - Fiches de fond/39-detection-parite-masquee|test antérieur sur deux ports]] et précise pourquoi les [[2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur|observations individuelles des lampes]] peuvent perdre la réponse.

Une petite identité précise ce qu'il faudrait détecter en lisant les clauses. Dans **tout** montage à 2N modèles où les deux lampes sont équilibrées, si k modèles donnent 11, alors N−k donnent 10 et N−k donnent 01. Il reste précisément k modèles donnant 00. Ainsi, exclure 11 revient à prouver que les deux lampes prennent toujours des valeurs opposées. La construction ci-dessous montre quelle difficulté peut se cacher dans cette unique question.

## Un montage qui masque son résultat dans les fréquences

On part d'une formule F quelconque et on construit un circuit qui vérifie ses règles pour un réglage donné de ses interrupteurs. La lampe U est libre. Si le réglage satisfait F, la lampe V copie U. Sinon, V prend la valeur opposée. Dans les deux cas chaque lampe passe exactement une fois par chacune de ses positions quand on essaie les deux positions de U.

Avec N réglages des interrupteurs et s solutions de F, le nombre d'états des deux lampes est donc respectivement s, N−s, N−s et s pour 00, 01, 10 et 11. Autrement dit, **le nombre exact de doubles allumages est le nombre de solutions de la formule de départ**. Si une seule solution existe pour n interrupteurs, le double allumage a une probabilité de 1/(2 × 2ⁿ) sous un tirage uniforme des états complets. Un test qui lit le câblage dispose de plus d'information qu'un observateur des fréquences individuelles.

| Source sur trois interrupteurs | Modèles complets du montage | U allumée | V allumée | Les deux allumées |
|---|---:|---:|---:|---:|
| a, b, c, a doivent être vrais | 16 | 8 | 8 | 1 |
| a, b, c, ¬a doivent être vrais | 16 | 8 | 8 | 0 |

## Pourquoi l'équivalence tient pour des clauses écrites

Chaque porte du circuit s'écrit avec un nombre constant de clauses de largeur au plus trois. Les contraintes de porte imposent sa valeur dans les deux sens. Chaque réglage des interrupteurs et de U a donc **une unique extension** à toutes les variables de la formule produite, fils cachés compris. Le nombre de clauses croît linéairement avec celui des variables déclarées et des clauses de F. La construction ne consulte aucune solution. Un décideur de la coïncidence résoudrait ainsi n'importe quelle 3-SAT en temps polynomial. Réciproquement, un décideur polynomial de 3-SAT peut imposer que U et V valent 1 en ajoutant deux clauses d'un seul littéral. [Démonstration et coût en bits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md) · [Karp, problème 11](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)

Lean vérifie les quatre multiplicités pour toute liste d'entrées, l'existence d'une sortie 11 exactement quand une entrée satisfait le prédicat, et la table des quatre dernières clauses du circuit. La preuve écrite traite la traduction de F tout entière et son coût. Le banc teste 284 formules et vérifie 4 316 couples d'un réglage source et d'une valeur de U. [Preuve Lean](../../../laboratoire/06_LEAN/CYC-0018/Lampes.lean) · [Expérience, mesures et commande de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0018/experience.md)

Les deux fréquences isolées ne peuvent pas décider la coïncidence, même connues exactement. Pour trancher P contre NP, il reste à établir l'existence d'un décideur polynomial ayant accès aux clauses ou à démontrer qu'un tel décideur est impossible pour toute la classe promise. L'équivalence constitue un critère, et la question générale demeure ouverte. [Institut Clay](https://www.claymath.org/millennium/p-vs-np/)

## Liaisons

- compare : [[2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur|Retrouver le compteur quand plusieurs fils servent au décor]] (relie à 3-SAT l'impossibilité de combiner les observations individuelles étudiées dans)
- prolonge : [[1 - Fiches de fond/39-detection-parite-masquee|Détecter une parité avant la fusion et comprendre un refus]] (complète par l’équilibre exact des marges le problème de décision sur deux ports de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-deux-lampes-equilibrees.md`](../../../fiches/2026-11-28-deux-lampes-equilibrees.md)
