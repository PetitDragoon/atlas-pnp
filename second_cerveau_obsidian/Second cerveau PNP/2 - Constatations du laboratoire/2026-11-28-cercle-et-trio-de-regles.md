---
aliases:
  - "Le trio qui distingue deux cercles de six lampes"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-cercle-et-trio-de-regles.md"
---

# Le trio qui distingue deux cercles de six lampes

Statut — Témoin fini et règle de comptage sur un cercle d’ordre fourni  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, cercle, lampes, recouvrement, inclusion-exclusion, multiplicité, Stepanov, triangle, Hunter, Kounias  
Concepts — comptage, decision, modele, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment savoir combien de choix satisfont toutes les règles lorsque les nombres de violations individuelles et par paires sont identiques dans deux exemples ?** Un choix peut avoir été éliminé par trois règles à la fois. On ne doit examiner que les trios dont chaque paire admet une violation commune. Dans les deux exemples, un seul trio doit être testé et son compte distingue les deux verdicts.

**Comment repérer les trois règles qu’il vaut la peine d’examiner ensemble ?** On trace un trait entre deux règles quand un même réglage peut les enfreindre. Trois règles ne peuvent échouer ensemble que si les trois traits forment un triangle. Sur les deux cercles étudiés, seul le triangle des règles 6, 7 et 8 subsiste.

**Pourquoi vérifier les règles deux par deux ne suffit-il pas à savoir s’il reste un réglage ?** Deux cercles de six lampes donnent les mêmes nombres pour les 28 paires de règles. Un seul réglage enfreint ensemble les règles 6, 7 et 8 dans le premier cercle, aucun dans le second. Cette différence suffit pour que le premier n’ait aucune solution et que le second en garde une.

## En mots simples

On veut compter les choix qui survivent à toutes les règles. Un choix éliminé trois fois apparaît aussi dans trois recouvrements par paires. Si on soustrait ces trois recouvrements, il faut compter ce choix une dernière fois parmi les choix éliminés. Il suffit de vérifier les trios dont toutes les paires peuvent échouer ensemble, pourvu qu’aucun groupe de quatre règles ne soit entièrement relié de cette façon. Dans les deux exemples, il ne reste qu’un trio à vérifier.

## Ce qui a débloqué

- **Familles** — combinatoire
- **Sphère de départ** — logique et preuve
- **Transformation** — Représenter les recouvrements non vides par des arêtes pour sélectionner les intersections triples à compter.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Ne calculer une intersection triple que si les trois intersections par paires sont non vides. — ancrage : « Pour qu’un réglage enfreigne trois règles, les trois traits doivent être présents. »
- **Hypothèse qui rend l’outil applicable** — Le graphe des violations communes par paires ne contient aucun groupe de quatre sommets tous reliés. — ancrage : « L’argument se généralise dès que le dessin ne contient aucun groupe de quatre règles toutes reliées deux à deux. »
- **Forme d’obstacle levé** — Distinguer deux cas dont les tableaux de recouvrements par paires donnent exactement les mêmes nombres. — ancrage : « Un seul réglage enfreint ensemble les règles 6, 7 et 8 dans le premier cercle, aucun dans le second. »
- **Ce que l’outil ne donne pas** — Lorsque des groupes de quatre règles ou davantage sont entièrement reliés, la garantie d’arrêt aux trios disparaît.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur un cercle de six lampes, toute suite de trois voisines doit contenir les deux couleurs. Cette règle laisse 20 réglages. Ajoutons huit règles numérotées. Un réglage est éliminé dès qu’il en enfreint une. Si plusieurs règles éliminent le même réglage, comment le compter une seule fois ?

## Deux expériences aux mêmes résultats deux à deux

Les sept premières règles sont identiques dans les deux expériences. Pour la huitième, le cercle U interdit « 1, 2 et 5 éteintes ». Le cercle S interdit « 3 éteinte, 4 et 6 allumées ». Chacune de ces deux versions élimine deux des vingt réglages.

| Mesure | Cercle U | Cercle S |
|---|---:|---:|
| Réglages éliminés par chaque règle, dans l’ordre | 5, 5, 3, 2, 5, 2, 5, 2 | 5, 5, 3, 2, 5, 2, 5, 2 |
| Somme des 28 recouvrements deux à deux | 10 | 10 |
| Réglages qui enfreignent à la fois 6, 7 et 8 | 1 | 0 |
| Réglages qui satisfont tout | **0** | **1** |

Même examinés individuellement, les 28 recouvrements sont identiques. Seules six paires ont un compte positif. Ce sont (1,5) de poids 4, (3,7) de poids 2, et (2,7), (6,7), (6,8), (7,8) de poids 1.

## Comment choisir le trio à regarder

Dessinons un trait entre deux règles dès qu’au moins un réglage les enfreint ensemble. Pour qu’un réglage enfreigne trois règles, les trois traits doivent être présents. Le dessin ne contient qu’un seul triangle, entre 6, 7 et 8. Cette observation permet de choisir le test avant de connaître la solution. Les 55 autres trios sont déjà exclus.

Les règles 6 et 7 échouent ensemble sur un seul réglage, `001101`. La lampe 1 correspond au premier chiffre. Sur ce réglage, la huitième règle échoue dans U et tient dans S. Dans U, le réglage a donc été compté trois fois dans la somme des événements, puis soustrait trois fois avec les paires. Il faut le remettre une fois dans le nombre de réglages éliminés. On obtient **29 − 10 + 1 = 20** pour U et **29 − 10 = 19** pour S. Le réglage qui survit dans S est **`001001`**.

L’argument se généralise dès que le dessin ne contient aucun groupe de quatre règles toutes reliées deux à deux. Un même réglage peut alors enfreindre au plus trois règles. Les tailles individuelles, les recouvrements par paires et le compte réel de chaque triangle donnent le nombre exact de solutions. Pour mesurer un recouvrement, on fixe les lampes demandées et on parcourt le cercle en mémorisant les deux premières et les deux dernières valeurs. Ce comptage demande un nombre d’additions proportionnel au nombre de lampes.

Il existe aussi de grands dessins où toutes les règles sont reliées. Sur un cercle pair, prenons des règles exigeant qu’au moins une lampe soit allumée dans chaque trio de positions paires. Le réglage alterné qui éteint toutes les positions paires enfreint toutes ces règles simultanément. L’autre réglage alterné les satisfait. Le nombre de triangles à examiner et la présence de groupes plus grands dépendent donc de la structure de l’instance.

## Origine et portée

Stepanov construit en arithmétique une fonction auxiliaire dont on peut contrôler les multiplicités. Dans notre expérience, la multiplicité est le nombre de règles qu’un réglage enfreint. Le calcul exact repose sur l’inclusion-exclusion. Le cycle étudie aussi deux bornes classiques qui peuvent déjà donner un verdict à partir des seules paires. Sur quatre règles à six lampes, la somme naïve est 20 et la correction par arbre garantit 11 solutions ; le dénombrement en retrouve exactement 11. [Bombieri d’après Stepanov](https://www.numdam.org/article/SB_1972-1973__15__234_0.pdf) · [Hunter, 1976](https://doi.org/10.2307/3212481) · [Kounias, 1968](https://doi.org/10.1214/aoms/1177698049)

Le cycle antérieur sait retrouver un cercle caché. Ici l’ordre est fourni pour isoler la question du comptage. La contradiction entre les deux verdicts établit la perte d’information du tableau des paires, même pour un calcul de durée illimitée. La question générale P contre NP reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-cercle-cache-et-regles-transversales|Cercle caché]] · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Banc et mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0032) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

Pour rejouer depuis la racine du dépôt et vérifier que toutes les mesures sont identiques, exécuter

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0032/essai.py | cmp - laboratoire/07_EXPERIMENTS/CYC-0032/mesures.json
```

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-cercle-cache-et-regles-transversales|Retrouver un cercle caché et décider ce que ses règles supplémentaires permettent]] (compte les recouvrements des règles ajoutées au cercle de)
- précise : [[1 - Fiches de fond/20-recette-laboratoire|Une identité de comptage peut masquer une erreur sur le sens des données]] (sélectionne les intersections triples après le premier comptage d’inclusion-exclusion de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-cercle-et-trio-de-regles.md`](../../../fiches/2026-11-28-cercle-et-trio-de-regles.md)
