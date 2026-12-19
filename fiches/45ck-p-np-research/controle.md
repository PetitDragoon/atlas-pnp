# Journal de vérification de la fiche 45ck/p-np-research

**27 novembre 2026.** La fiche porte sur les 100 chemins suivis à la révision `01ce9c0273bdb34ccc2757228bd82fdc5c07b861`, datée du 12 mars 2026. Les références désignent les lignes des sources natives. Les PDF de présentation, les versions antérieures dans les ZIP et les copies des tableurs représentent en partie le même travail. Le périmètre retenu est une fiche de lecture du dépôt, avec contrôle des arguments et des scripts qui fondent ses principaux résultats. [Instantané GitHub](https://github.com/45ck/p-np-research/tree/01ce9c0273bdb34ccc2757228bd82fdc5c07b861) · [Fiche de lecture](README.md)

## Pièces examinées

| Question | Pièces et contrôle | Limite |
|---|---|---|
| Pourquoi H471 a-t-elle été retenue ? | Deux classements CSV, synthèse du tri et feuille de pondération. Comparaison des rangs, des scores et des effectifs par catégorie. | Le score reflète l’appréciation du dépôt. |
| Que mesure le profil structurel ? | Définitions, lemmes révisés, deux notes de preuve sur les portes récursives et sorties numériques. Les neuf cases du tableau ont été relues. Deux sont des déductions explicites de la fiche. | La profondeur suit la convention opérationnelle du dépôt. |
| Quand GSH reconnaît-elle une entrée ? | Définition révisée, preuve de reconnaissance, priorité du sélecteur, comparaison des scripts v1 et v2 et test exhaustif ci-dessous. | Une comparaison finie ne garantit pas le programme sur des tailles arbitraires. |
| Que compte la famille d’ambiguïté ? | Comparaison de la récurrence, de la construction des clauses et du parcours mémoïsé. La fiche donne les nombres d’arbres et d’états en fonction du nombre de clauses écrites. | Ces quantités caractérisent les parcours spécifiés. |
| Que supposent les compressions H471 ? | Index des quatorze parties, notes techniques et bilan. Relecture des paramètres fournis, des interfaces, de la largeur et de la profondeur arborescentes. | L’instanciation complète des théorèmes externes de décomposition reste à auditer. |
| Quelles approches universelles l’archive examine-t-elle ? | Rapport transversal et tableau des frontières. Vérification des hypothèses sur l’accès à un modèle et examen du cas limite de largeur nulle. | Les obstructions concernent chaque construction précise. |

La méthode *Puissance 3* a été adaptée aux fichiers Markdown, Python et CSV. Une première lecture a reconstitué l’argument. En parallèle, une extraction indépendante a relevé les nombres et les formules avant de voir la rédaction. Une passe technique a rejoué les programmes et construit les témoins. Un autre lecteur a confronté le brouillon aux sources et à l’extraction, notamment sur le sens des inégalités, les cas de base et la présence des hypothèses. La fiche conserve les points de désaccord dans le texte aux endroits où ils changent l’interprétation.

## Rejouer les huit scripts du dépôt

Dans une copie de la révision indiquée, depuis sa racine, le bloc suivant exécute chaque programme et compare sa sortie aux octets archivés. Il utilise la bibliothèque standard de Python.

```sh
python3 -B - <<'PY'
from pathlib import Path
import subprocess
import sys

for script in sorted(Path("scripts").glob("*.py")):
    suffixe = "_sample_output" if script.stem == "structural_sat_toy_families" else "_output"
    archive = Path("outputs") / f"{script.stem}{suffixe}.txt"
    essai = subprocess.run([sys.executable, "-B", str(script)], capture_output=True, check=True)
    if essai.stderr or essai.stdout != archive.read_bytes():
        raise SystemExit(f"Écart pour {script.name}")
    print(f"OK  {script.name}")
PY
```

**Résultat observé.** Sous Python 3.14.8 sur macOS arm64, les huit scripts ont terminé avec le code 0, sans sortie d’erreur. Les huit sorties standard correspondent à leurs archives. Lors du premier passage, les durées individuelles allaient de 0,029 à 5,422 secondes, avec au plus trois processus simultanés. Ces durées sont des mesures d’exécution sur cette machine. Les parts d’effort du plan de recherche sont des budgets annoncés. Le coût total de rédaction et de relecture en jetons est inconnu.

| Contrôle numérique | Domaine parcouru | Résultat observé |
|---|---|---|
| Deux cliques $S_n$ | $1\le n\le6$ | Taille forte 1, largeurs de consensus de 0 à 5 |
| Tous les signes $A_m$ | $1\le m\le5$ | Tailles fortes 0, 0, 1, 2, 3 et largeur de consensus toujours nulle |
| Portes $R_h$ | $0\le h\le2$ pour les formules explicites | Tailles fortes 1, 3, 7 et profondeurs récursives 1, 2, 3 |
| Récurrence des portes | $0\le h\le8$ pour la table numérique | Accord de la récurrence et de sa forme fermée sur les seuils parcourus |
| Gardes relâchées $E_k$ | $1\le k\le6$ | De 1 à 16 511 297 126 400 arbres, de 1 à 63 états bruts dans l’exploration exhaustive |

## Un contrôle indépendant sur la définition de GSH

Depuis le dossier de la fiche, remplacer le chemin d’exemple par celui de la copie du dépôt. Le script teste la définition stricte en énumérant les bipartitions possibles des clauses. Il compare ensuite ses verdicts avec les deux implémentations d’origine. [Code du contrôle](verifier_gsh.py)

```sh
python3 -B verifier_gsh.py /chemin/vers/p-np-research
```

Chaque variable parmi trois peut être absente, positive ou négative dans une clause. En retirant la clause vide, il reste $3^3-1=26$ clauses distinctes sans tautologie. Le choix d’au plus trois clauses donne $1+26+325+2\,600=2\,952$ formules, ensemble vide compris. Parmi elles, 1 680 appartiennent à GSH selon la définition stricte.

| Implémentation | Faux positifs | Faux négatifs |
|---|---:|---:|
| v1 comparée à la définition révisée | 432 | 0 |
| v2 comparée à la même définition | 0 | 0 |

Le témoin supplémentaire $(z\lor a\lor b)\land(z\lor c\lor d)$ utilise cinq variables. Il est extérieur à la classe stricte, accepté par la v1 et rejeté par la v2. Le contrôle termine avec une erreur si ces résultats changent. Une nouvelle définition autorisant une garde unilatérale demanderait de redéfinir la valeur de référence.

## Audit documentaire par une autre famille de modèles

Gemma 4 a reçu localement vingt propositions du premier brouillon et les extraits correspondants du dépôt. Le tirage sans remise portait sur les 57 liens GitHub du brouillon, dans leur ordre de lecture, avec la graine texte `45ck-p-np-research-2026` et la méthode `random.Random(graine).sample(liens, 20)`. L’empreinte SHA-256 du brouillon était `50a94e964baff6000b806232f6a4204d867def1d4144a11620a4a9306fd64b17`. Les ajouts documentaires faits après ce tirage ont été contrôlés sur les sources.

Sur les vingt paires proposition–source, Gemma a rendu **19 verdicts fidèles et un écart mineur**. Le premier paragraphe de la fiche précise désormais les deux conditions de largeur portant sur les îlots et sur leurs interactions. Le tableau conserve les verdicts avant correction.

| N° | Proposition et passage tiré | Verdict de Gemma |
|---:|---|---|
| 01 | [Cœur H471 et largeur de ses interactions](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/h471_program/parts/14_part_14_final_assessment_and_recommended_direction.md#L19-L31) | mineur |
| 02 | [Construction de la famille ambiguë](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/relaxed_ambiguity_explosion_note_v1.md#L22-L48) | fidèle |
| 03 | [Adversaire pour la profondeur des portes](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/recursive_gate_depth_note.md#L46-L92) | fidèle |
| 04 | [Cinq statuts de preuve](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/README.md#L103-L113) | fidèle |
| 05 | [Consensus de la famille de tous les signes](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/toy_family_lemmas_v2.md#L66-L88) | fidèle |
| 06 | [Clique monotone et profondeur](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/reports/program_archive/Part_by_Part_Report.md#L119-L140) | fidèle |
| 07 | [Solutions isolées par paires égales](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/reports/program_archive/Part_by_Part_Report.md#L36-L64) | fidèle |
| 08 | [Pondération du tri](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/reports/02_BARRIER_ADJUSTED_TRIAGE.md#L6-L21) | fidèle |
| 09 | [Coût optimal sur les arbres](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/h471_program/parts/06_part_06_tree_corridor_dynamic_program.md#L39-L55) | fidèle |
| 10 | [Profondeur récursive opérationnelle](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/recursive_gate_depth_note.md#L32-L40) | fidèle |
| 11 | [Scores ajustés de H1 et H471](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/data/p_np_600_barrier_adjusted_research_triage.csv#L1-L3) | fidèle |
| 12 | [Prototypes et travaux ouverts](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/h471_program/Recommended_Next_Steps.md#L3-L25) | fidèle |
| 13 | [Récurrence du nombre d’arbres](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/relaxed_ambiguity_explosion_note_v1.md#L140-L172) | fidèle |
| 14 | [But et portée du dépôt](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/README.md#L3-L24) | fidèle |
| 15 | [Deux enfants non vides de la garde](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/raw_recognition_theorem_v2.md#L14-L37) | fidèle |
| 16 | [Coût du certificat fourni](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/h471_program/parts/02_part_02_weighted_depth_refinement.md#L12-L46) | fidèle |
| 17 | [Trois états et coût en largeur bornée](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/h471_program/parts/07_part_07_three_state_labeling_and_small_cycle_core.md#L7-L42) | fidèle |
| 18 | [Dénombrement des arbres dans le script](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/scripts/relaxed_ambiguity_explosion.py#L85-L121) | fidèle |
| 19 | [Effectifs des catégories de tri](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/reports/02_BARRIER_ADJUSTED_TRIAGE.md#L29-L37) | fidèle |
| 20 | [Appartenance relâchée et exclusion stricte](https://github.com/45ck/p-np-research/blob/01ce9c0273bdb34ccc2757228bd82fdc5c07b861/source_notes/relaxed_ambiguity_explosion_note_v1.md#L85-L117) | fidèle |

**Relecture des verdicts.** Le contrôle sur les sources a apporté trois précisions que le modèle n’avait pas relevées. Pour le n° 04, le statut des résultats et la liste des catégories figurent à deux endroits du README. Pour le n° 10, la référence tirée définit la profondeur seule. Dans la fiche finale, le triplet renvoie directement à la note qui en donne les trois coordonnées. Pour le n° 17, la justification du modèle a perdu le facteur exponentiel. La fiche et la source donnent toutes deux $\lvert G\rvert\,3^{O(t)}$, où $t$ est la largeur du graphe de support.

**Coût de cette passe.** Le moteur a mesuré 4 225 jetons d’entrée, 581 évaluations de génération et 29,49 secondes pour la passe finale après initialisation. Une première passe a atteint la limite de sortie avec 4 225 jetons d’entrée et 1 799 évaluations de génération. Ces mesures concernent uniquement l’auditeur local.

**Vérifications finales.** Les 65 renvois GitHub avec plages de lignes de la fiche ont été contrôlés contre les fichiers de la révision figée. La citation anglaise du premier classement a été retrouvée mot pour mot dans sa plage. Les deux index du carnet retrouvent la fiche, par le terme *H471* et par le concept *compression*.
