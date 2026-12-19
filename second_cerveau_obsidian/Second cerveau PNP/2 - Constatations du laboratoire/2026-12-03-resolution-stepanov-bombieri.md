---
aliases:
  - "Résolution · Comment compter les points d'une courbe sur un corps fini à la racine carrée près, sans la géométrie de la surface produit ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-stepanov-bombieri.md"
---

# Résolution · Comment compter les points d'une courbe sur un corps fini à la racine carrée près, sans la géométrie de la surface produit ?

Statut — Résultats publiés : Stepanov 1969 (Izvestiya, cas hyperelliptique), Schmidt 1973 et 1976 (cas général), Bombieri 1973 (Séminaire Bourbaki, exposé 430, paru en 1974). Lus en entier : Stepanov 1969 en russe et l'exposé de Bombieri. Lus en partie : Schmidt 1976 (introduction), Kedlaya (chapitre 5 des notes en ligne) et van Frankenhuijsen 2008. Lecture par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — hypothèse de Riemann pour les courbes sur un corps fini, borne de Hasse–Weil, méthode de Stepanov, méthode de Thue–Stepanov, polynôme auxiliaire, coefficients indéterminés, multiplicité, dérivées de Hasse, Frobenius, espaces de Riemann–Roch, puissances p-ièmes, revêtement galoisien, Weil, inégalité de Castelnuovo, théorème de l'indice de Hodge, construction, algébrisation, compter les zéros d'une fonction contre ses pôles, borner un nombre de solutions par une fonction qui s'annule beaucoup  
Concepts — transfert, borne, comptage

## Questions et réponses

**Comment borner finement le nombre de solutions d'une équation polynomiale sur un corps fini, quand la seule preuve connue passe par une géométrie lourde sur un objet de dimension deux ?** On fabrique, par algèbre linéaire, une fonction sur la courbe qui s'annule à un ordre élevé en chaque solution. Ses pôles sont contrôlés et une fonction non nulle n'a pas plus de zéros que de pôles. Le nombre de solutions est donc au plus le nombre de pôles divisé par la multiplicité. Il reste à choisir les paramètres pour obtenir une borne de l'ordre de la racine carrée de la taille du corps.

**Que fait la méthode de Stepanov, simplifiée par Bombieri, pour l'hypothèse de Riemann des courbes ?** Stepanov (1969) construit un polynôme auxiliaire en une variable, par coefficients indéterminés, qui s'annule avec multiplicité au moins 2m en chaque abscisse convenable. Il contrôle cette multiplicité par des dérivées et obtient |N − p| ≤ n√(3n)·√p pour les courbes y² = f(x) (théorème, § 1). Bombieri (1973) travaille dans les espaces de Riemann–Roch de la courbe et compose avec le Frobenius. La multiplicité vient alors de ce que les fonctions construites sont des puissances p^μ-ièmes, sans dérivées. Il obtient N₁ < q + (2g+1)√q + 1 quand q est un carré pair de p et q > (g+1)⁴ (théorème 1, p. 236). La fonction zêta et un revêtement galoisien donnent ensuite la borne inférieure et l'hypothèse de Riemann complète.

**Quelle hypothèse ne peut-on pas retirer ?** Le corps de base doit être fini : le Frobenius fixe exactement les points rationnels, et les puissances p-ièmes sont des fonctions ordinaires dont la multiplicité est gratuite. La méthode ne donne directement qu'une borne supérieure ; la borne inférieure demande un argument séparé.

## En mots simples

On veut compter les solutions d'une équation dans un ensemble fini de nombres, et montrer que ce nombre s'écarte peu de la valeur attendue. La preuve connue passait par un objet de dimension deux construit à partir de la courbe et par une inégalité de géométrie sur cet objet. La nouvelle idée reste sur la courbe. On fabrique, en résolvant un système linéaire plus grand que ses contraintes, une fonction qui s'annule très fortement en chaque solution. On sait borner ses pôles, et une fonction non nulle a autant de zéros que de pôles. Chaque solution comptant beaucoup de fois, il ne peut pas y en avoir trop. Pour l'autre sens, on fait passer le problème sur une courbe plus grande qui le recouvre symétriquement, et l'on additionne les bornes supérieures.

## Ce qui a débloqué

- **Familles** — construction, algébrisation
- **Sphère de départ** — théorie des nombres (nombre de points rationnels d'une courbe sur un corps fini ; sommes de caractères)
- **Transformation** — remplacer l'étude géométrique de la courbe, par sa jacobienne ou par les intersections sur la surface produit, par la construction d'une fonction auxiliaire sur la courbe elle-même ; la borne de points devient un bilan entre zéros et pôles (méthode empruntée à l'approximation diophantienne de Thue, d'après Schmidt 1976, p. 2)
- **Sphère d'accueil** — algèbre (algèbre linéaire sur les espaces de Riemann–Roch, action du Frobenius, puissances p-ièmes en caractéristique p)
- **Outil** — le lemme clé de Bombieri : si ℓp^μ < q, l'application de R_ℓ^{(p^μ)} ⊗ (R_m ∘ φ) vers le produit est injective (p. 237-238) ; elle fait de δ une application linéaire dont le noyau est grand et formé de fonctions qui s'annulent aux points fixes du Frobenius — ancrage : Bombieri, théorème 1 et inégalité (7), ν₁ ≤ ℓ + mq/p^μ + 1 (p. 238-239)
- **Hypothèse qui rend l'outil applicable** — caractéristique p : les puissances p^μ-ièmes sont additives, et une puissance p^μ-ième nulle en un point y est nulle à l'ordre p^μ ; les points rationnels sont exactement les points fixes du Frobenius φ ; le théorème de Riemann–Roch donne la dimension de R_m ; q est un carré et grand devant le genre (q > (g+1)⁴)
- **Forme d'obstacle levé** — il fallait borner un nombre de solutions à la racine carrée près, alors qu'on savait seulement le faire par une inégalité géométrique sur un objet de dimension deux, ou en famille particulière par des sommes trigonométriques
- **Ce que l'outil ne donne pas** — la borne inférieure, qui demande un revêtement galoisien et la fonction zêta (Bombieri, § III, p. 239-240) ; la constante optimale 2g, qui ne vient qu'après passage aux extensions et à la rationalité de la zêta ; les variétés de dimension supérieure, traitées par Deligne (1974) par la cohomologie ℓ-adique
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (résultat de théorie des nombres, ni borne inférieure de complexité ni séparation de classes)

## Comment la preuve marche

Version de Stepanov (1969), courbe y² = f(x), degré n impair, p > 9n² :

1. Lemme 1 (§ 2) : construire R(x) = (1 + f^{(p−1)/2}) Σ r_j(x)(x^p − x)^{j−1} + Σ t_j(x)(x^p − x)^j, de degré au plus (p−1)n/2 + (m−1)p + (n−1)m² + n. Les coefficients sont choisis pour que R s'annule avec multiplicité au moins 2m en chaque β tel que f(β) ne soit pas un carré. Les conditions de dérivées forment un système linéaire qui a plus d'inconnues que d'équations, d'où une solution non nulle. Le lemme 2 traite les β où f(β) est un carré.
2. § 3 : comparer le degré de R au nombre de racines comptées avec multiplicité, puis prendre m = [√(p/3n)].

Version de Bombieri (1973) :

3. Espaces R_m des fonctions à pôles bornés par m fois un point fixé ; leur dimension vient de Riemann–Roch. Une fonction de R_m ∘ φ est une puissance q-ième (faits (i)-(vi), p. 236-237).
4. Lemme clé (p. 237-238) : injectivité de R_ℓ^{(p^μ)} ⊗ (R_m ∘ φ) vers le produit, en comparant les ordres en un point.
5. Application δ : Σ σ_i^{p^μ}(s_i ∘ φ) ↦ Σ σ_i^{p^μ} s_i (p. 238). Son noyau a une dimension au moins (ℓ+1−g)(m+1−g) − (ℓp^μ + m + 1 − g). Un élément du noyau s'annule en chaque point fixe de φ ; c'est une puissance p^μ-ième, donc il s'annule à l'ordre p^μ.
6. Bilan zéros-pôles : p^μ(ν₁ − 1) ≤ ℓp^μ + mq, d'où (7). Avec μ = α/2, m = p^μ + 2g, ℓ = [gp^μ/(g+1)] + g + 1, on obtient le théorème 1 (p. 239).
7. § III (p. 239-240) : borne inférieure. On prend un revêtement galoisien C' → C → P¹, de groupes G ⊃ H. Pour chaque substitution de Frobenius η, la même méthode donne ν₁(C', η) ≤ q + (2g'+1)√q + 1. Les ν₁(C', η) se somment en |G|·ν₁(P¹) + O(1), donc chacun vaut q + O(√q), et la somme sur H donne ν₁(C). La rationalité de la zêta fait ensuite passer de q + O(√q) à |α_i| = √q.

`[Inférence]` L'étape 5 est un argument de dimension : un espace de fonctions plus grand que les contraintes contient un élément non nul qui s'annule beaucoup. C'est le même ressort que le lemme de Siegel en approximation diophantienne et que la méthode polynomiale en combinatoire.

## Travaux antérieurs employés

Liste établie d'après les bibliographies lues de Stepanov 1969 et de Bombieri 1973, complétée par l'introduction de Schmidt 1976 (p. 2).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hasse, courbes elliptiques | 1934 | Cas du genre 1, que Stepanov cite comme premier résultat optimal | à verser |
| Weil, *Sur les courbes algébriques…* | 1948 | Énoncé de l'hypothèse de Riemann pour les courbes et borne 2g√q ; c'est la cible | à verser |
| Davenport ; Mordell, sommes de caractères | 1931-1933 | Bornes par sommes trigonométriques, non optimales en général (Stepanov, § 1) | non versé : méthode dépassée par le résultat |
| Manin, preuve élémentaire du cas elliptique | 1956 | Montre qu'une voie élémentaire existait pour le genre 1 (Stepanov, § 1) | à verser |
| Thue, approximation diophantienne | 1908 | Origine du polynôme auxiliaire à zéros multiples (Schmidt 1976, p. 2) | à verser |
| Riemann–Roch pour les courbes | classique | Dimension des espaces R_m (Bombieri, p. 236) | non versé : résultat de cours |
| Serre, suggestion d'employer le Frobenius | 1973 | Remplace les dérivées par la composition avec φ (Bombieri, p. 235) | non versé : communication orale rapportée par Bombieri |
| Stark, cas g = 2 | année non relevée | Cas particulier cité par Bombieri (p. 234) | non versé |

## Ce qui avait échoué avant

- **Sommes trigonométriques** (Davenport, Mordell). Elles bornent le nombre de points de familles particulières, mais pas à la racine carrée près en général (Stepanov, § 1). Tentative arrêtée : la méthode ne donnait pas l'exposant 1/2.
- **Weil (1940, 1948).** Ce n'est pas un échec : Weil démontre le théorème. Mais sa preuve demande la géométrie algébrique abstraite, en particulier l'inégalité de Castelnuovo sur la surface C × C (Schmidt 1976, p. 2) ou la jacobienne. Kedlaya (chapitre 5, § 5.2) présente la version par l'indice de Hodge : Δ·Γ compte les points, Δ² = 2 − 2g, Γ² = q(2 − 2g), et la forme d'intersection est semi-définie. Le blocage était de trouver une preuve qui reste sur la courbe.
- **Stepanov lui-même** ne traite d'abord que des familles (hyperelliptiques, Kummer, Artin–Schreier), avec une constante un peu moins bonne que celle de Hasse–Weil (théorème, § 1). Schmidt étend la méthode à toutes les courbes absolument irréductibles ; Bombieri la simplifie en ôtant les dérivées (p. 235).

## Ce qui se transporte et ce qui ne se transporte pas

- Se transporte : le schéma « espace de fonctions trop grand pour ses contraintes, donc une fonction non nulle qui s'annule beaucoup, donc peu de zéros ». Il sert en approximation diophantienne (Thue, Siegel) et dans la méthode polynomiale (Kakeya sur les corps finis, cap set). `[Inférence]`
- Se transporte : la borne de Weil pour les sommes de caractères et les sommes exponentielles en une variable, que Schmidt 1976 traite par la même méthode (introduction).
- Ne se transporte pas au corps des rationnels : la fiche de résolution sur Riemann, qui suit van Frankenhuijsen (2008, p. 26-27), explique que la multiplicité gratuite des puissances p-ièmes et le Frobenius n'ont pas d'analogue sur Spec Z. Le produit Spec Z × Spec Z se réduit à Spec Z (p. 3).
- Ne se transporte pas tel quel en dimension supérieure : le bilan zéros-pôles est propre aux courbes. `[Inférence]`

## Sources

- S. A. Stepanov, « Sur le nombre de points d'une courbe hyperelliptique sur un corps fini premier » (en russe), *Izv. Akad. Nauk SSSR Ser. Mat.* 33 (1969), p. 1171-1181 — reçu le 24 septembre 1968 ; texte entier `[lu]` (PDF local, § 1-3). La traduction anglaise de *Math. USSR-Izvestiya* 3 (1969), p. 1103-1114, n'a pas été lue.
- E. Bombieri, « Counting points on curves over finite fields (d'après S. A. Stepanov) », Séminaire Bourbaki, exposé 430, juin 1973, p. 234-241, LNM 383 (1974), [Numdam](https://www.numdam.org/item/SB_1972-1973__15__234_0/) `[lu]` en entier (PDF local).
- W. M. Schmidt, *Equations over Finite Fields: An Elementary Approach*, LNM 536, Springer, 1976 : introduction, p. 2 `[lu]` (extrait local) ; reste non lu.
- W. M. Schmidt, « Zur Methode von Stepanov », *Acta Arith.* 24 (1973) `[de mémoire]`, non lu.
- K. S. Kedlaya, *Weil cohomology in practice*, chapitre 5, [notes en ligne](https://kskedlaya.org/weil-cohom/chapter-5.html) : § 5.1 (remarque 5.1.2, lemmes 5.1.4 et 5.1.7-5.1.9, théorème 5.1.5) et § 5.2 `[lu]`.
- M. van Frankenhuijsen, *The Riemann Hypothesis for Function Fields over a Finite Field*, [arXiv:0806.0044](https://arxiv.org/abs/0806.0044), p. 3, 20-22, 26-27 `[lu]` (par la fiche de résolution sur Riemann et l'extrait local).
- A. Weil 1940, 1948 ; H. Hasse 1934 ; Yu. I. Manin 1956 ; H. Davenport 1931-1933 ; L. J. Mordell 1933 ; A. Thue 1908 `[résumé seulement]`, par les bibliographies de Stepanov et de Schmidt.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Stepanov Bombieri fonction auxiliaire"` : la fiche de résolution sur Riemann par relevés thêta itérés et la fiche « cercle et trio de règles » (2026-11-28), qui ne citent Stepanov qu'en passant.
- `mots_sens.py` sur « Comment borner le nombre de points d'une courbe par un polynôme auxiliaire qui s'annule avec multiplicité ? » : la fiche Riemann, la méthode polynomiale (2026-11-29), Kakeya sur les corps finis, cap set par le rang, les familles 030, 020, 039, 203, 166 et la géométrie métrique de VP contre VNP.
- `rg -n "Stepanov" fiches/` : quatre fichiers. La méthode polynomiale cite le cas Stepanov « de mémoire, pas encore de fiche ». La bibliothèque transversale le classe « à ficher ». La fiche Riemann le prend comme modèle de méthode transportée et en décrit l'échec du transport à Spec Z, d'après van Frankenhuijsen.
- Aucune fiche n'exposait la preuve de 1969-1973 elle-même. Le catalogue des preuves transportables (cas 3) était `[de mémoire]`. Cette fiche ajoute : la constante exacte de Stepanov, le lemme clé de Bombieri, l'argument de revêtement pour la borne inférieure, et l'origine de la méthode chez Thue.

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?]] (éclaire, par le cas Stepanov–Bombieri d'une fonction auxiliaire qui s'annule avec multiplicité, la méthode de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-stepanov-bombieri.md`](../../../fiches/2026-12-03-resolution-stepanov-bombieri.md)
