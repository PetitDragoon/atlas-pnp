---
aliases:
  - "Résolution · Comment connaître la taille exacte des valeurs propres de Frobenius d'une variété sur un corps fini ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-deligne-weil-i.md"
---

# Résolution · Comment connaître la taille exacte des valeurs propres de Frobenius d'une variété sur un corps fini ?

Statut — Résultat publié (P. Deligne, « La conjecture de Weil : I », *Publ. Math. IHÉS* 43 (1974), p. 273-307). Lu en partie dans le PDF local : introduction, § 1 (p. 273-277), § 3 (p. 283-287), § 5 (p. 289-294), début du § 6 (p. 294-295), § 7-8 (p. 298-302) et bibliographie (p. 306-307). Lecture par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — conjectures de Weil, hypothèse de Riemann pour les variétés sur un corps fini, cohomologie étale ℓ-adique, formule des traces de Lefschetz–Grothendieck, valeurs propres de Frobenius, poids, pureté, pinceaux de Lefschetz, cycles évanescents, formule de Picard–Lefschetz, monodromie, groupe symplectique, théorie des invariants de Weyl, astuce de Rankin, puissances tensorielles, séries à coefficients positifs, conjecture de Ramanujan–Petersson, transformation, spectral, borner une valeur propre par la convergence d'une série et passer à la limite sur les puissances  
Concepts — transfert, borne, asymptotique

## Questions et réponses

**Comment montrer que des nombres algébriques ont tous exactement la même valeur absolue, quand on sait seulement que leurs sommes de puissances comptent des solutions d'équations ?** On les réalise comme valeurs propres d'un opérateur qui agit sur des espaces fabriqués à partir de la géométrie. On fait varier l'objet dans une famille dont la symétrie est assez grande. On élève ensuite tout à une puissance paire : les traces deviennent des carrés de nombres réels, donc positives. La positivité des coefficients d'une série relie alors son rayon de convergence à son premier pôle, ce qui donne une borne. Comme l'exposant tend vers l'infini, la perte disparaît, et une dualité donne la borne dans l'autre sens.

**Que démontre Deligne dans « La conjecture de Weil I » avec la cohomologie étale, les pinceaux de Lefschetz et l'astuce de Rankin ?** Pour X₀ projective et lisse sur F_q, le polynôme caractéristique du Frobenius sur Hⁱ est à coefficients entiers, indépendant de ℓ, et ses racines sont de valeur absolue q^{i/2} pour tout plongement complexe (théorème 1.6, p. 274-275). Le cœur est le théorème 3.2 (p. 283-284). Un faisceau lisse F sur une courbe y est supposé muni d'une forme alternée non dégénérée à valeurs dans Q_ℓ(−β), avec une monodromie géométrique ouverte dans le groupe symplectique et des polynômes caractéristiques locaux rationnels. Alors F est pur de poids β. La récurrence sur la dimension par pinceaux de Lefschetz (§ 7) et l'argument des puissances X^k (7.3) en déduisent le théorème.

**Que ne donne pas cette méthode ?** Elle ne démontre ni le théorème de Lefschetz difficile ni les conjectures standard de Grothendieck ; Deligne contourne le premier par un dévissage (p. 300). Les faisceaux non lisses et les variétés non propres relèvent de Weil II (1980). Rien ne passe aux corps de nombres.

## En mots simples

On compte les solutions d'un système d'équations dans des ensembles finis de plus en plus grands. Les comptes s'écrivent comme des sommes de puissances de quelques nombres fixes, et l'on veut que ces nombres aient une taille précise. On savait les voir comme valeurs propres d'une transformation agissant sur des espaces construits à partir de la forme de l'objet, mais rien ne fixait leur taille. L'idée est de déformer l'objet dans une famille dont les symétries forment un très gros groupe. On élève les données à une grande puissance paire pour que tout devienne positif. On lit alors une borne sur la taille dans le domaine de convergence d'une série. En faisant tendre la puissance vers l'infini, la perte disparaît, et une symétrie fournit l'inégalité inverse.

## Ce qui a débloqué

- **Familles** — spectral, transformation
- **Sphère de départ** — théorie des nombres (nombre de points d'une variété sur les extensions finies d'un corps fini ; fonction zêta de la variété)
- **Transformation** — traduire les nombres de points en traces du Frobenius sur la cohomologie ℓ-adique (formule des traces de Grothendieck, 1.5.1 et 1.5.4, p. 274-275). Puis traduire la question de taille des valeurs propres en une question de monodromie d'une famille à un paramètre (pinceau de Lefschetz) et de convergence de séries à coefficients positifs
- **Sphère d'accueil** — géométrie et topologie (cohomologie étale, cycles évanescents, monodromie), algèbre (groupe symplectique, invariants des groupes classiques), analyse (séries à coefficients positifs, rayon de convergence)
- **Outil** — théorème 3.2, pureté d'un faisceau lisse symplectique à grande monodromie (p. 283-284), démontré par les puissances tensorielles ⊗^{2k}F (lemmes 3.3 à 3.7) — ancrage : « une borne avec une perte fixe, appliquée à une puissance k-ième, devient une borne exacte quand k tend vers l'infini »
- **Hypothèse qui rend l'outil applicable** — la monodromie géométrique est ouverte dans le groupe symplectique, ce que fournit le théorème de Kazhdan–Margulis appliqué aux cycles évanescents conjugués (5.4, 5.10) ; il faut une forme alternée non dégénérée (dualité de Poincaré) et des polynômes caractéristiques locaux à coefficients rationnels (théorème 6.2) ; la formule des traces et la rationalité de la zêta de Grothendieck (SGA 4, SGA 5) sont acquises
- **Forme d'obstacle levé** — il fallait la valeur absolue exacte des valeurs propres, alors qu'on savait seulement que leurs sommes de puissances comptent des points et qu'elles vivent sur des espaces sans structure positive connue
- **Ce que l'outil ne donne pas** — le théorème de Lefschetz difficile et les conjectures standard ; le cas des faisceaux et des variétés générales (Weil II, 1980) ; un analogue sur Spec Z
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (résultat de géométrie arithmétique, ni borne inférieure ni séparation de classes)

## Comment la preuve marche

1. Réduction (§ 1, p. 274-277) : la formule des traces de Grothendieck écrit la zêta comme Π det(1 − F*t, Hⁱ_c)^{(−1)^{i+1}} (1.5.4). Le théorème 1.6 se ramène au lemme 1.7 : il suffit de borner les valeurs propres sur la cohomologie médiane d'une variété de dimension paire.
2. Cœur, théorème 3.2 (p. 283-287). Les traces de F_x^n sur ⊗^{2k}F sont des puissances 2k-ièmes de nombres rationnels, donc positives (3.3-3.5). La dérivée logarithmique de la fonction L de ⊗^{2k}F a donc des coefficients positifs, et le premier pôle sur l'axe réel positif fixe le rayon de convergence. Par Weyl (3.7, invariants du groupe symplectique), H²_c(U, ⊗^{2k}F) = Q_ℓ(−kβ − 1)^N et H⁰_c = 0. Les pôles sont donc en |t| = q^{−kβ−1}, ce qui donne |α|^{2k} ≤ q^{kβ+1}. En faisant tendre k vers l'infini, |α| ≤ q^{β/2}. La forme symplectique échange α et q^β α⁻¹, d'où l'égalité.
3. Corollaire 3.8-3.9 : sur H¹_c, q^{(β+1)/2 − 1/2} ≤ |α| ≤ q^{(β+1)/2 + 1/2}, avec une perte de q^{1/2}.
4. Pinceaux de Lefschetz (§ 4-5, p. 287-294) : formule de Picard–Lefschetz Tx = x ± (x, δ)δ, cycles évanescents conjugués (5.4), existence de pinceaux après plongement de degré ≥ 2 (5.7). Par Kazhdan–Margulis (5.10), l'image de la monodromie est ouverte dans Sp.
5. Rationalité (§ 6, théorème 6.2, p. 294-295) des polynômes caractéristiques locaux sur E/(E ∩ E⊥).
6. Récurrence (§ 7, lemme 7.1, p. 298-300) : pour X de dimension paire d, q^{d/2 − 1/2} ≤ |α| ≤ q^{d/2 + 1/2}. La preuve passe par la suite spectrale de Leray du pinceau et Lefschetz faible. Faute de Lefschetz difficile, il faut « dévisser » (p. 300).
7. Astuce des puissances (7.3, p. 301-302) : α^k est valeur propre sur H^{kd}(X^k) par Künneth. Pour k pair, |α|^k ≤ q^{kd/2 + 1/2}, et k → ∞ efface la perte q^{1/2}. On obtient |α| = q^{d/2} (lemme 7.2 et réductions a-d, p. 301).
8. Applications (§ 8, à partir de la p. 302, lu en partie) : intersections complètes (8.1), conjecture de Ramanujan–Petersson |a_p| ≤ 2p^{(k−1)/2} (8.2), comparaison avec Deligne–Serre pour k = 1 (8.3), sommes exponentielles suggérées par Bombieri (8.4).

`[Inférence]` Le procédé apparaît deux fois (étapes 2 et 7) : une borne avec une perte fixe, appliquée à une puissance k-ième, devient une borne exacte quand k tend vers l'infini. Rankin l'avait employé pour les coefficients des formes modulaires.

## Travaux antérieurs employés

Liste établie d'après la bibliographie de l'article (p. 306-307) et les renvois du § 1 et du § 5. Kazhdan–Margulis est nommé sans référence dans les pages lues.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Grothendieck, formule de Lefschetz et rationalité (Bourbaki 279 ; SGA 4, SGA 5) | 1964-1977 | Formule des traces et écriture cohomologique de la zêta (1.5) | à verser |
| SGA 7 (Deligne, Katz), cycles évanescents | 1972-1973 | Théorie locale de Lefschetz, formule de Picard–Lefschetz (§ 4) | à verser |
| Lefschetz, *L'analysis situs et la géométrie algébrique* | 1924 | Pinceaux et cycles évanescents, modèle complexe (§ 5) | à verser |
| Rankin, coefficients des formes modulaires | 1939 | Idée des puissances paires et de la positivité (§ 3) | à verser |
| Weil, *Numbers of solutions of equations in finite fields* | 1949 | Énoncé des conjectures | à verser |
| Weyl, *The Classical Groups* | 1939 | Invariants du groupe symplectique (3.7) | non versé : résultat de cours |
| Kazhdan et Margulis | référence non donnée | Monodromie ouverte dans Sp (5.10) | à verser |
| Dwork, rationalité p-adique | 1960 | Première preuve de la rationalité (p. 274) | à verser |
| Lubkin, cohomologie p-adique | 1968 | Approche p-adique citée (p. 274) | non versé |
| Deligne, Bourbaki 355 (formes modulaires et représentations ℓ-adiques) | 1969 (paru en 1971) | Réduit Ramanujan–Petersson aux conjectures de Weil (8.2) | non versé |
| Deligne et Serre, *Formes modulaires de poids 1* | 1974 | Cas k = 1 par une autre voie (8.3) | non versé |

## Ce qui avait échoué avant

- **Voie des conjectures standard.** Grothendieck voulait déduire l'hypothèse de Riemann des conjectures standard, notamment Lefschetz difficile et la positivité de type Hodge, comme Weil l'avait fait pour les courbes avec l'indice de Hodge `[de mémoire]`. Cette voie est arrêtée, pas réfutée : les conjectures standard restent ouvertes. Deligne les contourne (p. 300).
- **Rationalité sans valeurs absolues.** Dwork (1960), puis Grothendieck, prouvent la rationalité de la zêta et l'équation fonctionnelle (p. 274) ; la taille des racines restait hors de portée.
- **Courbes et cas particuliers.** Weil (courbes, 1948) et Stepanov–Bombieri (1969-1973, voir la fiche liée) traitent la dimension 1 ; la méthode de la fonction auxiliaire ne s'étend pas telle quelle en dimension supérieure `[Inférence]`.

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte : l'astuce des puissances tensorielles. Une borne avec perte fixe, appliquée à ⊗^k ou à X^k, devient exacte à la limite. Deligne la reprend dans Weil II. `[Inférence]` Le même ressort apparaît en combinatoire et en théorie de l'information (produit tensoriel et passage à la limite, comme dans le cap set ou la capacité de Shannon).
- Se transporte : la preuve se refait en cohomologie p-adique. Kedlaya (arXiv:math/0210149) donne une version de Weil II en cohomologie rigide par la transformée de Fourier géométrique de Laumon, preuve purement p-adique (résumé `[lu]`). Laumon (1987) en avait donné une version ℓ-adique par Fourier `[de mémoire]`.
- Se transporte : vers les formes modulaires (Ramanujan–Petersson, 8.2) et les sommes exponentielles (8.4).
- Ne se transporte pas : il faut un corps de base fini, un Frobenius géométrique et une cohomologie avec formule des traces. Sur Spec Z, aucune théorie cohomologique de ce type n'est connue (voir la fiche Riemann).
- Ne se transporte pas sans la grande monodromie : sans l'image ouverte dans Sp, le calcul des invariants de 3.7 n'a plus lieu et les pôles ne sont plus contrôlés. `[Inférence]`

## Sources

- P. Deligne, « La conjecture de Weil : I », *Publ. Math. IHÉS* 43 (1974), p. 273-307, [Numdam](https://www.numdam.org/item/PMIHES_1974__43__273_0/) `[lu]` : p. 273-277, 283-287, 289-295, 298-302, 306-307 (PDF local). Manuscrit reçu le 20 septembre 1973. Le § 2, le § 4 et la fin du § 6 n'ont pas été lus en détail. Traduction anglaise arXiv:1807.10810, non lue.
- K. S. Kedlaya, « Fourier transforms and p-adic “Weil II” », [arXiv:math/0210149](https://arxiv.org/abs/math/0210149), *Compositio Math.* 142 (2006), p. 1426-1450 (référence de revue à vérifier) : résumé `[lu]`.
- R. A. Rankin 1939 ; A. Grothendieck 1964 (Bourbaki 279) ; SGA 4, 5, 7 ; S. Lefschetz 1924 ; A. Weil 1949 ; H. Weyl 1939 ; B. Dwork 1960 ; S. Lubkin 1968 `[résumé seulement]`, par la bibliographie et les renvois de Deligne.
- P. Deligne, « La conjecture de Weil : II », *Publ. Math. IHÉS* 52 (1980) ; G. Laumon 1987 ; Kazhdan et Margulis `[de mémoire]`.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Deligne conjecture de Weil"` : la fiche de résolution sur Riemann, la famille 043, la bibliothèque transversale (Deligne classé « à ficher ») et la famille 014.
- `python3 -B memoire.py mots "pinceau de Lefschetz monodromie"` : familles 068, 043, 027, 057, 014, 030, 046, 001, 032, 033. Aucune ne traite de la preuve de Deligne.
- `mots_sens.py` sur « Comment borner les valeurs propres du Frobenius par des puissances tensorielles et la positivité ? » : la famille 208, la fiche Riemann (section « Comment la preuve marche »), les familles 014, 030, 031, 130, 009, 043, 032, 308.
- `rg -n "Deligne" fiches/` : familles 043, 200, 014, 008, 030, la bibliothèque transversale et la fiche Riemann. `rg -n "Rankin" fiches/` : seulement la famille 097.
- Aucune fiche n'exposait la preuve de 1974. La fiche Riemann mentionnait Deligne `[de mémoire]`. Celle-ci lit l'article et isole l'outil (théorème 3.2) et ses trois hypothèses.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-03-resolution-stepanov-bombieri|Résolution · Comment compter les points d'une courbe sur un corps fini à la racine carrée près, sans la géométrie de la surface produit ?]] (généralise aux variétés projectives lisses, par la cohomologie ℓ-adique et non par une fonction auxiliaire, l'hypothèse de Riemann des courbes établie dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-deligne-weil-i.md`](../../../fiches/2026-12-03-resolution-deligne-weil-i.md)
