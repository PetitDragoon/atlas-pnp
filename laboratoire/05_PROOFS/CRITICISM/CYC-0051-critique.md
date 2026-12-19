# CYC-0051 · Relecture des deux minima

**Critique51, 28 novembre 2026.** Les deux égalités de coût correspondent à l’énoncé gelé. Le cas d’un cœur sans garde réfute le minorant du premier cercle dès qu’on retire la surjectivité. Une imprécision de rédaction sur la restriction est corrigée dans la réponse de l’auteur. [Démonstration](../DRAFTS/CYC-0051.md) · [Réponse de l’auteur](CYC-0051-reponse.md)

La relecture porte sur la cible `f638626960d4688b14d071ac4bcbe8a7d35ffb3fa1053526242738d6333cce08` et sur la démonstration de phase 6 `8dd7ce84299aaca2fe2d620370b13ec575f732c5cc13450f6bcb86e4a538ec64`. Les deux bornes inférieures quantifient sur tout tableau justifié par les axiomes de la famille. Les bornes supérieures fournissent un tableau et son vide désigné pour chaque taille admise. L’existence fait partie de `Minimum`. Pour k ≥ 3, le domaine des 2k obligations est non vide et la surjection implique 1 ≤ g ≤ 2k. [Cible](../../06_LEAN/CYC-0051/Cible.terme) · [Conclusion formelle](../../06_LEAN/CYC-0051/Minima51.lean)

## Racine, ancêtres et étiquettes

`Refutes` impose r < n et l’étiquette vide en r. Pour chaque ligne i < n, une inférence a deux parents strictement inférieurs à i. Ainsi tout chemin rétrograde à partir de r reste dans le tableau et décroît strictement. Le codage de `Reach` par les prédicats fermés pourrait, à première lecture, masquer des ancêtres fictifs. Prendre pour prédicat « joignable par un chemin fini de r vers les parents » prouve une inclusion, puis l’induction sur un tel chemin prouve la réciproque. Les deux contrôles Lean figurent en annexe. Les valeurs des fonctions au-delà de n sont donc sans effet. La validité s’impose également aux lignes hors du cône, qui peuvent figurer avant ou après r. [Modèle de DAG](../../06_LEAN/CYC-0051/Base51.lean)

Chaque ligne est égale à sa liste de littéraux triée et dédoublonnée. La clé 2v + s distingue les deux signes de chaque variable. `qcanon_ext` identifie les listes ayant les mêmes membres après canonisation. `Clean` exclut les deux signes d’un même nom. Une ligne valide de longueur quatre exige donc quatre variables différentes. La présence des deux signes du pivot dans les parents, la propreté de chacun et l’égalité au résultat canonique imposent exactement l’union des résidus. Ajouter un littéral, en omettre un, donner deux fois le même parent propre ou invoquer une identification arbitraire de variables échoue à justifier une telle ligne. [Canonisation](../../06_LEAN/CYC-0051/Canon51.lean) · [Résolution exacte](../../06_LEAN/CYC-0051/Base51.lean)

Le calcul du coût sélectionne les indices ancêtres de largeur quatre, prend leurs étiquettes et les dédoublonne. Le minorant injecte les obligations choisies dans cette liste d’étiquettes. Pour le majorant, `compile_built` garantit que toute ligne quaternaire émise possède une étiquette de la liste de longueur g ou 2k, y compris si le compilateur réémet une sous-preuve partagée. [Injection](../../06_LEAN/CYC-0051/Restriction.lean) · [Compilation](../../06_LEAN/CYC-0051/Compile51.lean)

**Contrôle adverse sur le certificat k = 3, g = 1.** Avec la numérotation DIMACS commençant à 1, insérer après la ligne 57 des copies des lignes 56 et 57. La seconde copie prend la première pour parent. Décaler de deux les anciens indices à partir de 58 et faire consommer la copie de 57 par l’ancienne ligne 58 seulement. Après le nouveau vide 143, ajouter la résolvante des axiomes 1 et 33 sur le pivot 4. Le vérificateur indépendant valide les 90 inférences, dont 89 appartiennent au cône. [Certificat de départ](../../07_EXPERIMENTS/CYC-0049/temoins/cycle3-g1.preuve.json) · [Instance](../../07_EXPERIMENTS/CYC-0049/temoins/cycle3-g1.cnf) · [Vérificateur](../../07_EXPERIMENTS/CYC-0045/verifier.py)

| Lignes quaternaires | Littéraux DIMACS | Dans le cône du vide 143 |
|---|---|---|
| 56 et 58 | −6, 16, −21, 33 | Oui, les deux |
| 144 | −33, −16, −1, 21 | Non |

Ce DAG contient trois occurrences, deux étiquettes quaternaires au total et une étiquette quaternaire ancestrale. Il éprouve simultanément le choix du vide, la présence d’une ligne postérieure licite et le dédoublonnage.

## Restrictions et substitutions

L’isolateur satisfait les gardes étrangères et garde libres les axes du cœur sélectionné ainsi que les auxiliaires de la garde visée. Pour deux exigences à séparer, les noms libres communs sont au plus le pivot 3. Le signe −+−+ permet de satisfaire les deux demi-cellules des blocs étrangers avec les axes faux en laissant ce pivot libre. L’injectivité du renommage est interne au cœur transporté. Le nom du pivot 3 est commun entre des cœurs différents. Le tableau clos de 186 clauses empêche alors une réfutation locale de largeur trois, puisque les axiomes survivants sont dans son image injective et que le vide en est exclu. [Isolation](../../06_LEAN/CYC-0051/Isolation51.lean) · [Cellules](../../06_LEAN/CYC-0051/Cells51.lean) · [Obstruction](../../06_LEAN/CYC-0051/Obstruction.lean) · [Séparation](../../06_LEAN/CYC-0051/Separate51.lean)

Le texte figé dit qu’une quaternaire « perdait un littéral libre ». La restriction conserve chaque littéral libre. Une quaternaire satisfaite disparaît. Une quaternaire survivante dont un nom est fixé perd un littéral fixé faux et a donc un résidu de largeur au plus trois. L’induction reprend une sous-clause déjà dérivée du parent lorsque le pivot fixé disparaît ou lorsqu’un parent restreint a perdu le pivot libre. Dans l’autre cas, elle résout exactement les deux sous-clauses. L’inclusion dans le résidu est un invariant sur le résultat dérivé, sans ajout de règle d’affaiblissement. Au vide, cette inclusion force le vide lui-même. Le code réalise ces étapes et la réponse de l’auteur corrige le texte. [Transport](../../06_LEAN/CYC-0051/Restriction.lean) · [Réponse](CYC-0051-reponse.md)

## Retrait de la surjectivité

Prendre k = 3, g = 2 et envoyer les six obligations vers le cœur 0. Les trente axiomes du cœur 0 et les vingt-quatre axiomes de garde constituent exactement le sous-ensemble à un cœur. La formule agrandie y ajoute les trente axiomes du cœur 1. Le DAG de coût 1 du sous-ensemble conserve chaque justification et exactement le même cône. La borne 2 est donc fausse dès ce cas. La réfutation et l’insatisfaisabilité persistent. La connexité échoue car le cœur inutilisé est disjoint, et retirer l’un de ses axiomes laisse entière la réfutation. Dans le minorant, la surjectivité sert précisément à choisir une obligation par cœur. La vérification Lean du contre-exemple en annexe utilise la majoration à un cœur, ce qui suffit pour exclure le minorant 2. [Cœurs et gardes](../../06_LEAN/CYC-0051/Base51.lean) · [Construction](../../06_LEAN/CYC-0051/Construction.lean)

Le théorème certifie le coût minimal en étiquettes quaternaires et, avec la correction de la résolution, donne l’insatisfaisabilité. La reconnaissance à partir d’un DIMACS, la connexité, la satisfaisabilité après chaque retrait et les décomptes d’inférences du circuit de CYC-0049 relèvent de leurs pièces antérieures. La cible prend la formule construite comme donnée. La longueur minimale d’une réfutation et l’obstacle général de P contre NP restent ouverts. [Correction sémantique](../../06_LEAN/CYC-0051/Compile51.lean) · [Garanties et hypothèses de CYC-0049](../DRAFTS/CYC-0049.md)

## Annexe de reproduction Lean

Les seize modules du cycle ont été recompilés dans un répertoire temporaire vide, puis le fichier ci-dessous a été vérifié avec Lean 4.24.0 et `-DwarningAsError=true`. L’équivalence avec les chemins est sans axiome. La borne des indices utilise `propext` et `Quot.sound`. Le contre-exemple utilise `propext`, `Classical.choice` et `Quot.sound`. [Recompilation des modules](../../06_LEAN/CYC-0051/rejouer.py)

```lean
import Minima51

namespace Circle51.ContreEpreuve

inductive Chemin (par : Parents) (r : Nat) : Nat → Prop
  | racine : Chemin par r r
  | gauche {i a b x} : Chemin par r i → par i = some (a,b,x) → Chemin par r a
  | droite {i a b x} : Chemin par r i → par i = some (a,b,x) → Chemin par r b

theorem cone_chemins {par : Parents} {r j : Nat} : Reach par r j ↔ Chemin par r j := by
  constructor
  · intro hj
    exact hj _ .racine (fun _ _ _ _ hi hp => ⟨.gauche hi hp, .droite hi hp⟩)
  · intro h
    induction h with
    | racine => exact reach_self51 _ _
    | gauche _ hp ih => exact (reach_parents51 ih hp).1
    | droite _ hp ih => exact (reach_parents51 ih hp).2

theorem cone_dans_bornes {f n r tag par} (hr : Refutes f n tag par r) {j : Nat}
    (hj : Reach par r j) : j < n := by
  apply hj (fun i => i < n) hr.1
  intro i a b x hi hp
  have rule := (hr.2.2 i hi).2.2.2
  rw [hp] at rule
  exact ⟨Nat.lt_trans rule.1 hi,Nat.lt_trans rule.2.1 hi⟩

private def h1 : Fin (2*3) → Fin 1 := fun _ => 0
private def h2 : Fin (2*3) → Fin 2 := fun _ => 0

private theorem inclus {c : Clause} (hc : shared 3 1 h1 c) : shared 3 2 h2 c := by
  rcases hc with ⟨b,hb⟩ | ⟨i,hi⟩
  · have zero : b.val = 0 := Nat.lt_one_iff.mp b.isLt
    exact Or.inl ⟨0,by simpa [zero] using hb⟩
  · exact Or.inr ⟨i,hi⟩

theorem sans_surjection : ¬ Minimum (shared 3 2 h2) 2 := by
  intro hmin
  obtain ⟨n,tag,par,r,href,cout⟩ := Construction.shared_upper (k:=3) (by decide) h1
  have plus : Refutes (shared 3 2 h2) n tag par r := by
    refine ⟨href.1,href.2.1,?_⟩
    intro i hi
    obtain ⟨hc,hn,hw,hr⟩ := href.2.2 i hi
    refine ⟨hc,hn,hw,?_⟩
    cases hp : par i with
    | none => exact inclus (by simpa [hp] using hr)
    | some p => simpa [hp] using hr
  have := hmin.1 n tag par r plus
  omega

end Circle51.ContreEpreuve

#print axioms Circle51.ContreEpreuve.cone_chemins
#print axioms Circle51.ContreEpreuve.cone_dans_bornes
#print axioms Circle51.ContreEpreuve.sans_surjection
```
