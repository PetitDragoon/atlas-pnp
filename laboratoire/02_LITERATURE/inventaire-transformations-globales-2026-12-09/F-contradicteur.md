# Inventaire des transformations globales · F, le contradicteur : ce que chaque transformation transporte vraiment

Statut — Remise de l'agent F (contradicteur, Claude Opus, contexte neuf), phase 2 de l'inventaire, 9 décembre 2026. Relecture des rapports B, C et D, sans recherche web. Les preuves de B et les calculs de D ont été relus ligne à ligne ; six scripts Python les éprouvent sur de petits cas. Tout ce qui n'est ni lu dans le carnet ni démontré ici est marqué `[de mémoire]` ou `[Inférence]`. Rien n'est inscrit au registre. Les rapports A à D n'ont pas été modifiés.  
Relevé — 2026-12-09  
Mots-clés — contradicteur, reformulation exacte, implication, analogie, traduction par NP-complétude, structure de P, composition, uniformité, tautologie, comptage modulaire, ⊕P, Mod_q P, produit de Cauchy, involution sans point fixe, quasi-morphisme et torsion, corps pseudofini, relations logiques finitaires, fonction de Dehn, quasi-isométrie, rigidité, groupe de Baumslag–Gersten, invariant spectral, MAX-SAT, extension multilinéaire, polynômes nuls modulo 2^m, opérateurs de Dunkl, polynôme χ_φ, degré NP-difficile, échelle d'oracles  
Concepts — barriere, transfert, verification, modele, meta

## Questions et réponses

**Combien de ces trente et une propositions transportent la classe P avec sa structure ?** Six seulement transportent P avec sa composition. Quatre le font en version uniforme : le groupe des bijections polynomiales (TA), la logique douce (TE), les machines sur un corps pseudofini (TD, dans un seul sens) et la doctrine de Lawvere (T7). Deux le font en version non uniforme : les circuits réversibles et la géométrie de Nielsen (T3, D4). Quatre autres transportent les circuits ou P/poly sans la composition, ou en moyenne (D1, T4, D6, T9). Toutes les autres traduisent un problème NP-complet, SAT ou le problème du mot, dans la branche d'arrivée. Les outils d'arrivée y voient une instance, jamais la classe P. Le reste est fait de métaphores, que leurs auteurs ont presque toujours annoncées comme telles.

**Les trois preuves courtes de B tiennent-elles ?** Oui, toutes les trois, avec un trou réparable dans la première. Telle qu'elle est écrite, l'involution τ de TA n'est pas une bijection : un script en donne un contre-exemple. Elle le devient si le marqueur porte sur une variable réservée unique. Les deux autres preuves sont justes, mais presque immédiates. Pour TD, la séparation se prouve encore plus court en dimension 1, car les carrés de K ne forment ni un ensemble fini ni le complémentaire d'un ensemble fini. Elle est sans doute déjà connue `[de mémoire]`. Tous les calculs de D sont exacts. Une formule de D3 dépend d'une convention, que D n'a pas précisée.

**Quel constat la relecture ajoute-t-elle ?** Trois transformations venues de trois agents (TB, D1, T2) aboutissent au comptage modulaire, et non à NP. Dans TB, le produit de Cauchy des séries garde les ensembles de P si et seulement si ⊕P = P, et je le démontre plus bas. Dans D1, la chaîne 2-adique compte modulo 2^m. Dans T2, le p-rang du Frobenius lit la parité. Le carnet le savait déjà sous une autre forme : sa fiche des formes de P contre NP dit que le comptage « ne dit rien de la décision ». `[Inférence]` Quand on arithmétise, la structure d'anneau de la branche d'arrivée additionne. Elle voit donc des comptes, pas des existences. Pour atteindre NP, il manque un pont de ⊕P vers NP dans le bon sens. Valiant–Vazirani va dans l'autre sens.

## En mots simples

Un dictionnaire de traduction peut faire deux choses différentes. Il peut traduire une phrase, et l'on ne sait alors rien de la langue. Il peut aussi traduire la grammaire : l'accord des mots, la façon de les enchaîner. Ici, la phrase est un problème difficile, et la grammaire est la façon dont les calculs rapides se composent. Presque toutes les propositions traduisent une phrase très bien. Six seulement traduisent aussi la grammaire. Dans ces six-là, la langue d'arrivée ne dit encore rien de plus que la langue de départ. Ce dossier dit, pour chaque proposition, ce qui est traduit, et ce qu'on peut garder même quand la traduction échoue.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`), 9 décembre 2026 :

- « une reformulation exacte de P contre NP qui ne voit qu'un problème NP-complet et pas la classe P » : la dichotomie des CSP, la fiche 01, [les formes de P contre NP](../../../fiches/2026-11-29-formes-de-p-contre-np.md), le [cadrage T1](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md), le panorama, la résolution Williams, les problèmes à promesse booléens, le démenti pequalnp, le blocage des preuves, la résolution MA_EXP. Aucune fiche ne sépare les deux sortes de dictionnaires.
- « fonction de Dehn quasi-isométrie complexité du problème du mot en temps polynomial » : compter sur le cercle, les veilles Hirahara et Liu–Pass, ETH, les quatre pistes de transformation, le concept « transporter un résultat », les familles 255 et 182, la géométrie de la complexité, le dépôt Breuker. `memoire.py mots "Dehn"` rend trois familles OpenAI (306, 255, 259), sans lien avec la complexité du problème du mot.
- « le comptage modulo 2 ou modulo 2^m comme point d'arrivée d'une transformation, parité ⊕P » : la résolution de la parité hors de AC⁰[p], la fiche 15, les familles 006, 029, 142 et 339, le [blocage algébrique](../../../fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md) (section des trois transformations candidates), le blocage de la partie multilinéaire, les concepts « compter les solutions » et « borner les ressources ».

Lues en entier : les trois fiches de blocage demandées (lecture sur les bits, cadrage T1, quatre blocages relus), les rapports B, C et D, les notes de la direction. Lus en partie : le tableau des douze formes de P contre NP, et l'en-tête et le plan du rapport A.

Ce que le carnet savait :

- Le comptage « ne dit rien de la décision » (formes de P contre NP, ligne « Comptage »).
- Sur F₂, les classes algébriques sans borne de degré se lisent comme P/poly et ⊕P/poly (blocage algébrique, d'après Bürgisser 2024). La transformation « comptage modulaire » y est la première candidate.
- L'extension multilinéaire d'une fonction booléenne est exactement ce que l'algébrisation accorde à tout oracle (blocage algébrique, section des barrières).
- Une reformulation n'est pas un argument : elle relativise, sauf ingrédient en plus (cadrage T1, section des barrières).
- Il manque un théorème de fermeture « à la bonne échelle » (quatre blocages relus).

Il n'avait ni le tri des propositions selon ce qu'elles transportent, ni le constat que trois arithmétisations indépendantes aboutissent toutes à ⊕P.

## Le tableau

Légende de la deuxième colonne. « Équivalence » : P ≠ NP équivaut à l'énoncé d'arrivée. « Implication → » : l'énoncé d'arrivée entraîne P ≠ NP. « Implication ← » : P ≠ NP entraîne l'énoncé d'arrivée. « Tautologique » : l'équivalence est vraie, mais l'énoncé d'arrivée est la définition renommée.

Légende de la troisième colonne. « Oui » : la classe P entière, avec sa composition, est envoyée sur un objet de la branche. « P/poly » : la même chose, en version non uniforme. « NP-c. » : seul un problème NP-complet est traduit.

| Prop. | Reformulation exacte, implication ou analogie | Structure de P transportée | Barrières : ce que je vérifie | Blocage du carnet où elle retombe | Ce qui survit |
|---|---|---|---|---|---|
| **TA** groupe G(SAT) | Équivalence, juste après réparation de τ (voir plus bas). Tautologique au fond : « a ∈ N₊ a pour support SAT » signifie seulement que SAT est décidable en temps polynomial | Oui, mais seulement la partie inversible : le groupe des bijections polynomiales d'inverse polynomial. La composition est la loi du groupe | Relativisation : soumise, d'accord avec B, car l'équivalence vaut mot pour mot avec un oracle. Algébrisation : soumise aussi pour tout invariant du groupe abstrait. Obstacle nouveau : τ est une involution, et un quasi-morphisme homogène s'annule sur la torsion. Il faut un élément d'ordre infini (σ, construit plus bas) | Théorème de fermeture : l'étape 1 de B demande une preuve de la hiérarchie en temps par un invariant de groupe | La variante de Stone est juste. L'élément σ rend les quasi-morphismes utilisables. La question de l'atomicité de B_P modulo les ensembles finis reste ouverte |
| **TB** séries formelles | Équivalence tautologique : 𝒮_P est P renommé | P seulement comme ensemble. Le produit de Hadamard garde P, mais **le produit de Cauchy envoie P sur ⊕P** (q = 2) ou Mod_q P (preuve plus bas) | B est honnête sur les preuves naturelles. Relativisation : inconnue. Toute propriété de transcendance passe par des produits de Cauchy, donc par des comptes modulo q | Comptage modulaire (blocage algébrique, candidat T1) ; échelle : Christol caractérise l'espace constant, pas le temps | Le lemme « 𝒮_P est un anneau ⟺ Mod_q P = P ». Cobham, qui force une étude simultanée de toutes les bases |
| **TC** réécriture, Squier | Implication ← seulement. Si P ≠ NP, le groupe NP-complet de BORS n'a aucun surgroupe à présentation convergente polynomiale, car un tel surgroupe mettrait son problème du mot dans P. La réciproque demande un « BORS déterministe » qui manque | NP-c. (par BORS). P manque, comme B le dit | Relativisation : la présentation finie est un codage localement vérifiable, comme le tableau de Cook–Levin. Cela ne fait pas sortir de la barrière (Arora, Impagliazzo et Vazirani 1992) `[de mémoire]` | Ingrédient manquant nommé : un plongement de Higman–BORS pour le temps déterministe | Le groupe de Stallings 1963 `[de mémoire]` a son problème du mot dans P et n'est pas FP₃, donc il n'a pas de présentation convergente finie (Squier). Le passage aux surgroupes est donc obligatoire |
| **TD** corps pseudofini | Implication → : « SAT ∉ BP(P_K) » entraîne P ≠ NP. L'énoncé est plus fort que P ≠ NP | Oui, dans un sens : P ⊆ BP(P_K), et les machines se composent | La séparation-jouet est juste, et sans doute connue. Pour la partie booléenne, rien n'est évité : il faut un ingrédient non relativisant | Lecture sur les bits, comme B le dit : le cube est de mesure nulle et fermé pour Zariski | La mesure galoisienne, vérifiée numériquement (proportion de S_d avec point fixe) |
| **TE** logique douce, Plotkin | Équivalence, par les théorèmes de capture (logique douce pour P, opérateur de choix pour NP) | Oui : les termes typables sont les fonctions de P, et la coupure est la composition | Relativisation : soumise pour toute relation extensionnelle, d'accord avec B. Le constat d'effondrement est juste | Plus que l'uniformité : la relation doit lire le code. C'est la relativisation sous forme sémantique | Le constat d'effondrement est un lemme propre, mais facile. Une relation de Kripke indexée par la taille reste à construire |
| **TF** espace des mondes | Analogie, déclarée par B | Non | « S n'est ni vide ni plein » est bien Baker, Gill et Solovay | — | La lecture « point spécial contre point générique » de la relativisation |
| **TH** monodromie | Dictionnaire partiel. Le système de B n'est pas carré (n + m équations à n inconnues), mais on le répare par des combinaisons génériques | NP-c. | Lecture des équations : arithmétisation, donc exposée à l'algébrisation | Lecture sur les bits : un algorithme n'est pas continu, et le cube est un fermé de Zariski (D8 dit la même chose) | La première marche, Lemke–Howson par la monodromie, est un énoncé local bien posé |
| **TK** entropies | Implication → exacte : E ≠ NE ⟹ P ≠ NP (Book 1974, rembourrage). Le dictionnaire des entropies est une conjecture | NP-c. pour les langages unaires seulement | Relativisation : soumise, d'accord avec B | Échelle : Hochman–Meyerovitch vaut pour la calculabilité, pas pour le temps polynomial (même manque que TB) | Le langage unaire comme réel binaire est exact. La question « quelles entropies au recollement polynomial » est bien posée |
| **T1** Dehn, QI | Équivalence juste, par BORS : il existe un groupe de présentation finie à fonction de Dehn polynomiale dont le problème du mot n'est pas dans P. Le critère des deux groupes QI est cohérent mais redondant | NP-c. | « Plausiblement évitée » est trop fort : même argument de vérifiabilité locale que pour TC | Fermeture, et absence d'un invariant QI du temps déterministe | Voir la section sur T1 : les théorèmes de rigidité jouent contre le critère. Le groupe de Baumslag–Gersten réfute le lien entre algorithme et remplissage |
| **T2** Frobenius | Implication ← (demi-dictionnaire), honnête | NP-c. | Algébrisation : la plus exposée, d'accord avec C. « Un oracle n'a pas d'équation » ne protège pas ; c'est la vérifiabilité locale | Lecture sur les bits (passage de 𝔽₂ à 𝔽̄₂) et comptage modulaire (p-rang, ⊕P) | L'invariant β minimisé sur les encodages ; le régime de Lang–Weil |
| **T3** Cayley de Alt(2ⁿ) | Équivalence avec NP ⊄ P/poly | P/poly : les circuits sont des mots, et la composition est le produit dans le groupe | Preuves naturelles : soumise si la propriété se lit sur la table, d'accord avec C. L'impasse des quasi-morphismes est juste | Fiche 03 (propriété de la table) | L'inégalité isopérimétrique relative à une classe à gauche explicite |
| **T4** Loeb, Furstenberg–Zimmer | Implication → (une forme en moyenne et non uniforme, plus forte que P ≠ NP) | P/poly, comme σ-algèbre seulement : la composition est perdue | Le choix de la loi casse l'exemple. Pour les 3-CNF aléatoires à densité fixe, Pr[SAT] tend vers 0 ou 1, donc S est trivialement B_P-mesurable | Uniformité (l'ultrafiltre l'achète au prix du non uniforme) et fermeture (un théorème de récurrence manque) | Identique à D6 : deux agents sur trois y convergent. C'est une prémisse commune |
| **T5** invariant spectral | Équivalence de décision juste : SAT(φ) ⟺ c([pt], εF_φ) = 0. **Calculer** c revient à calculer MAX-SAT, ce qui est plus fort (voir plus bas) | NP-c. (Friedman–Ko) | F_φ, en coordonnées ℓ, **est** l'extension multilinéaire du nombre de clauses violées : exposée à l'algébrisation. L'invariance par Ham est vide pour un minimum, qui est invariant par tout homéomorphisme | Lecture sur les bits (extension multilinéaire) | Le code-barre est un objet propre de l'instance. Mais il ne distingue pas P de NP : les 2-CNF ont des paysages aussi accidentés (script) |
| **T6** h-principe | Équivalence tautologique (C le dit) | Non | Sans objet | — | L'analogie entre Moser–Tardos et l'intégration convexe, comme lecture |
| **T7** doctrine de Lawvere | Équivalence juste. Mais « P = PH ⟺ adjoints à droite aussi » est redondant : les adjoints à gauche suffisent déjà à donner P = NP = PH | **Oui** : la catégorie des applications polynomiales, avec composition et uniformité | Relativisation et algébrisation : soumises, d'accord avec C | Fermeture (il manque un ingrédient non formel) | La preuve de l'adjoint utilise le même fait que TE : retirer un point garde un ensemble dans P |
| **T8** sélections lipschitziennes | Modèle restreint | Non (seulement les algorithmes stables) | Relativise, comme C le dit | — | Les nombres de Helly des convexités des CSP |
| **T9** renormalisation | Équivalence tautologique avec NP ⊄ P/poly. La phrase « autrement dit P = NP ⟺ … » mêle uniforme et non uniforme : il faudrait écrire « NP ⊆ P/poly ⟺ … » | P/poly, comme hamiltoniens à champs déterminés | « Localité » : vérifiabilité locale, déjà connue et insuffisante seule | Uniformité sur les encodages (« pour tout encodage ») | La condition de Peierls comme critère d'algorithme, énoncé local testable |
| **T10** Galois différentiel | Modèle restreint, presque une métaphore (C le dit) | Non | Sans objet | — | Morales–Ramis contre une famille de solveurs analogiques |
| **T11** Roth | Métaphore (C le dit) | Non | Contre-argument : le rembourrage rend l'ensemble des tailles à petits circuits presque fermé vers le bas. Une « répulsion » entre deux tailles n'a donc pas de place `[Inférence]` | — | Rien de démontrable |
| **D1** δ₂ et tube 2-adique | Implication → sous condition (borne en N^(m+ω(1))). Calculs exacts | P/poly : les circuits booléens deviennent des δ-circuits | Algébrisation : probablement soumise, d'accord avec D | **Lecture sur les bits, déplacée** : les δ-circuits ne sont justes que comme fonctions sur (ℤ/2^m)^N, où des polynômes non nuls sont nuls. Puis comptage modulaire : A_m(f) donne #SAT pour m ~ N log N (script) | La traduction « multiplicité = divisibilité » est exacte et propre |
| **D2** Stepanov | Connu (Smolensky) | — | Naturelle | Fiche 03 | — |
| **D3** Dunkl, Cherednik | Analogie appuyée sur des calculs exacts | Non : seule la mesure de rang est déformée | Naturelle en λ = 1 | Lecture sur les bits : un rang plafonne (le produit scalaire mod 2 a un rang plein et des circuits linéaires) | Le Leibniz tordu est exact. La famille d'**algèbres** est plate, mais le module des fonctions du cube n'existe qu'en λ = 1 |
| **D4** flot de Ricci | Implication → par Nielsen, pour la distance. Le flot est une métaphore | P/poly, en version quantique | Le flot est le même pour toutes les cibles : il ne voit pas U_SAT | — | La borne d_{g(t)} ≤ e^{Kt} d_{g₀}, juste |
| **D5** restrictions | Connu | — | Naturelle | Fiche 03 | — |
| **D6** Loeb | = T4 | P/poly en moyenne | Même objection sur la loi | Uniformité, fermeture | Convergence de deux agents |
| **D7** χ_φ(q) | Équivalence de décision exacte : χ_φ ≢ 0 ⟺ SAT. Calculs exacts | NP-c. | Sans objet pour la reformulation | Fermeture : la route de Barvinok casse à l'étape 1, car le degré de χ_φ est NP-difficile à connaître | Le polynôme, sa formule, la caractéristique d'Euler en q = 1, l'arrangement V_φ |
| **D8** monodromie de Deligne | Métaphore pour les circuits (D le dit) | Non | — | Lecture sur les bits (Zariski) | Le choix cohérent d'un témoin, pour le blocage 9 |
| **D9** Lovász | Connu | — | — | — | — |
| **D10** dichotomie à deux issues | Connu (magnification) | — | — | Fermeture | — |
| **D11** échelle des oracles | Les deux barreaux sont justes. Le barreau PH **équivaut** à P ≠ NP (prendre A = ∅) : c'est une tautologie, pas un pas | Non (transformation de la barrière) | — | Fermeture | Le barreau PSPACE est une implication propre. Question bien posée : la plus petite classe qui contient un oracle séparateur |
| **D12** Brauer–Manin | Métaphore (D le dit, et c'est juste : x² = x tue le local-global) | Non | — | — | Le besoin d'un codage en dimension positive |

Lecture du tableau `[Inférence]` :

- **Transportent la structure de P, en uniforme** : TA, TE, TD (dans un sens), T7. **En non uniforme** : T3, D4, et D1 avec perte. **En partie** : T4/D6 (sans composition), T9.
- **Traductions par NP-complétude seulement** : TB (avec un piège : l'anneau voit ⊕P), TC, TH, TK, T1, T2, T5, D7. L'ingrédient qui manque est le même partout : une image du calcul polynomial dans la branche. Chez TC et T1, c'est un « BORS déterministe ». Chez TH, un relèvement de chemin qui simule un algorithme. Chez T5, un modèle d'algorithme qui ne soit pas un minimum. Chez D7, une région sans zéro dont le calcul ne présuppose pas la réponse.
- **Métaphores ou modèles restreints** : TF, T6, T8, T10, T11, D8, D9, D12, et le flot de D4.
- **Les quatre propositions qui transportent P en uniforme sont toutes tautologiques ou formelles** : TA, TE et T7 relativisent tant qu'on n'ajoute rien, et TD perd l'équivalence. Ce n'est pas un hasard `[Inférence]`. Un dictionnaire qui transporte la composition polynomiale sans rien perdre transporte aussi la composition avec un oracle.

## Vérification des trois preuves de B

### (i) TA : P = NP ⟺ G(SAT) = N₊ × N₋

**Lignes justes.** N₊ et N₋ sont distingués. Si n ∈ N₊ et h ∈ G, pour x ∉ SAT on a h⁻¹x ∉ SAT, donc hnh⁻¹(x) = x. Leur intersection est triviale. Leurs supports sont disjoints, donc ils commutent. Le sens direct est juste : g₊ = g sur SAT et l'identité ailleurs se calcule avec un test d'appartenance, et c'est une bijection, puisque g permute SAT. La déduction finale est juste aussi : si τ = ab, alors a = τ sur SAT et a = id hors de SAT, donc SAT = {x : a(x) ≠ x} est dans P.

**Le trou : τ, tel qu'écrit, n'est pas une bijection.** B prend des marqueurs (zᵢ ∨ ¬zᵢ) « sur des variables neuves ». On ajoute un marqueur sur une variable neuve ; on retire le dernier marqueur. Le marqueur retiré peut porter sur une autre variable que celui qu'on rajoute. Contre-exemple, avec ψ = (x₁ ∨ x₂) :

```
V1 : tau(psi ∧ (x5∨¬x5)) = ((1, 2),)
V1 : tau(psi ∧ (x3∨¬x3)) = ((1, 2),)
V1 : tau(tau(psi ∧ (x5∨¬x5))) = ((1, 2), (-3, 3))   involution : False
```

τ envoie deux formules distinctes sur ψ. Il n'est donc pas injectif.

**Réparation.** Le marqueur est une seule clause réservée (z₀ ∨ ¬z₀), toujours la même, et k est la longueur de la série maximale de marqueurs en fin de formule. Ajouter ou retirer un marqueur change alors k d'exactement une unité, et l'on apparie k pair avec k + 1. τ est une involution polynomiale, sans point fixe sur les formules, qui préserve SAT, puisqu'une tautologie ne change pas la satisfiabilité :

```
V2 : formules testées 3000  échecs (involution, point fixe, satisfiabilité) : 0
```

Avec cette réparation, la proposition est **juste**. Pour les langages « rembourrables » que B mentionne, il y a un petit trou du même genre. Les mots de L qui ne sont pas dans l'image de la fonction de rembourrage restent fixes. On le comble en remplaçant L par L ∩ Im(pad), qui lui est équivalent.

**Une remarque qui change l'étape manquante de B.** B propose un quasi-morphisme qui s'annule sur N₊N₋ et pas sur τ. C'est impossible tel quel. τ est une involution, et un quasi-morphisme homogène φ vérifie φ(τ) = φ(τ²)/2 = 0. C (T3) fait la même remarque pour ses involutions. Correctif : on remplace τ par un élément σ d'ordre infini, sans point fixe sur les formules. σ décale la longueur de la série de marqueurs selon le décalage z ↦ z + 1 de ℤ, transporté sur ℕ. La même preuve donne SAT = {x : a(x) ≠ x} :

```
sigma : longueurs de série le long d'une orbite : [0, 2, 4, 6, 8, 10, 12]
sigma sans point fixe sur 200 formules : True
```

**Variante de Stone : juste.** Si L est dans P, L est ouvert et fermé dans X_P. Sinon, les complémentaires des ensembles de P inclus dans L ou dans son complément ont la propriété des intersections finies. En effet, une réunion finie de tels ensembles qui recouvrirait Σ* mettrait L dans P. Un ultrafiltre de B_P qui contient cette famille rencontre L et son complément. La preuve vaut pour toute algèbre de Boole de parties : c'est un fait de topologie générale, pas de complexité.

**Verdict.** Juste après réparation. Mais c'est une équivalence tautologique : l'élément a ∈ N₊ **est** un algorithme de décision pour SAT. Le contenu possible est ailleurs : dans un invariant de G qui ne soit pas abstrait, comme B le dit lui-même.

### (ii) TE : les relations logiques finitaires ne séparent rien au premier ordre

**Juste.** Soit (w₁, …, w_k) ∈ R_W. Pour tout motif b ∈ {0,1}^k compatible avec les égalités entre les wᵢ, la fonction à support fini qui vaut bᵢ en wᵢ est dans P. R_B doit donc contenir tous les motifs compatibles, et celui de SAT en fait partie. La preuve n'utilise que deux hypothèses :

- la classe contient les fonctions à support fini ;
- la relation est d'arité finie, et posée au type des mots.

Elle tombe dès que la relation porte sur des suites infinies, ou sur un type d'ordre supérieur. C'est d'ailleurs là que la méthode de Plotkin agit : le « ou parallèle » est une fonctionnelle.

**Portée.** Le constat est presque immédiat. `[Inférence]` On l'attend dans toute présentation des relations logiques, sans pouvoir citer de source. La conclusion de B, « on retombe sur l'uniformité », est juste mais incomplète. Une relation de Kripke indexée par la taille reste extensionnelle, donc elle relativise. Elle doit lire le code, ce que B dit dans sa section des barrières. On retombe donc d'abord sur la relativisation, puis sur l'uniformité.

### (iii) TD : sur un corps pseudofini, P_K ≠ NP_K est gratuit

**Juste, à une constante près.** On suit une machine à tests d'égalité, de temps T, sur une entrée générique. Elle suit un chemin unique, et l'ensemble des entrées qui le suivent est un ouvert de Zariski U. Le complémentaire de U est contenu dans la réunion d'au plus T hypersurfaces de degré au plus 2^T. L'ensemble accepté contient donc U ou évite U. Le nombre de points sur 𝔽_p est alors au moins pⁿ − T·2^T·pⁿ⁻¹, ou au plus T·2^T·pⁿ⁻¹ (B écrit 2^T au lieu de T·2^T, sans effet sur la suite). Or SQ_n(𝔽_p) a ((p + 1)/2)ⁿ points. Pour n fixé, quand p grandit le long de l'ultrafiltre, cette proportion tend vers 2⁻ⁿ et ne peut tendre ni vers 0 ni vers 1.

**Preuve plus courte** `[Inférence, élémentaire]`. En dimension 1, tout ensemble accepté par une machine à égalités de temps borné est fini ou cofini, car un polynôme non nul n'a qu'un nombre fini de racines. Or les carrés de K forment un ensemble infini, de complémentaire infini, par le théorème de Łoś. Donc « être un carré » est dans NP_K et hors de P_K. Il n'est même pas besoin de compter.

**Contrôle numérique.**

```
(a) p=1009 n=1 : 0.5005  (2^-n = 0.5000) ; n=2 : 0.2505 ; n=3 : 0.1254
(b) proportions acceptées par 12 machines à égalités aléatoires (p=61, n=2, profondeur 3, degré 2) :
    [0.017, 0.983, 0.016, 0.032, 0.952, 0.001, 0.97, 0.016, 0.0, 0.984, 1.0, 0.016]
    SQ_2(F_61) : 0.258
(c) d=3 p=31 : 0.6670   proportion de S_d avec point fixe : 0.6667
    d=4 p=13 : 0.6436   proportion de S_d avec point fixe : 0.6250
```

Les machines aléatoires donnent bien des proportions proches de 0 ou de 1. La mesure galoisienne de B se vérifie, avec un écart en O(1/p).

**Antériorité.** B la soupçonne connue, et je pense aussi `[de mémoire]` : le mécanisme est celui des séparations de Meer et de Prunescu, déjà au carnet. La retombée sur la lecture sur les bits est juste. On peut la dire plus exactement : sur le cube, la machine ne teste que des polynômes à coefficients dans K évalués en des points de {0,1}ⁿ, et la mesure ne voit pas un ensemble fini.

## Vérification des calculs de D

Tous les calculs annoncés par D sont exacts. Le détail suit, avec les scripts.

### D1 · δ₂ et le tube 2-adique

```
1. x - x^2 pair pour x in [-500,500] : True
   zéros de (x - x^2)/2 parmi les entiers [-500,500] : [0, 1]
2. identité x^2 - x = 2y(2y+2b-1) : True
3. x^(2^m) ≡ x mod 2 (mod 2^(m+1)) pour m <= 7 : True
4. prod_{i in S}(x_i^2 - x_i) ≡ 0 mod 2^|S| (2000 tirages) : True
5. troncature f_ml(b+2y) mod 2^m aux c à distance <= m-1 de b (N=5, 200 fonctions) : True
6. comptes cnt_k (donc #SAT) retrouvés à partir de A_m(f) aux points 3,5,..,13 avec m = 26 : True
7. 2^(m-1) x(x-1) nul mod 2^m (m=1..6) : True
   x(x-1)(x-2)(x-3) nul mod 8 : True
   2 x(x-1)(x-2)(x-3) nul mod 16 : True
```

- Les lignes 1 à 5 confirment les calculs de D. Le terme de plus bas degré de Π(xᵢ² − xᵢ) est bien (−1)^|S| x_S.
- La ligne 6 confirme le point 3 de D. On a f_ml(a, …, a) = Σ_k cnt_k a^k (1 − a)^(N−k). Avec N + 1 points impairs et une précision m de l'ordre de N log N, on retrouve tous les cnt_k, donc #SAT.
- **L'objection, ligne 7.** D écrit que le passage aux coefficients 2-adiques fait disparaître l'obstacle I² = I. C'est vrai pour la multiplicité. Mais le modèle d'arrivée, des δ-circuits « justes modulo 2^m sur ℤ₂^N », est encore un modèle **fonctionnel** : A_m(f) ne dépend que de x modulo 2^m, et des polynômes non nuls, comme 2^(m−1)x(x − 1), sont nuls comme fonctions sur ℤ/2^m. L'idéal des polynômes nuls modulo 2^m joue exactement le rôle de (xᵢ² − xᵢ). L'étape manquante 1 de D, « un VP ≠ VNP pour les calculs justes modulo 2^m », est donc le blocage « lire une séparation algébrique sur les bits », déplacé de 𝔽₂ vers ℤ/2^m.
- De plus, un δ-circuit de taille s évalué modulo 2^m se simule par un circuit booléen de taille poly(s, m). Il suffit de travailler modulo 2^(m+d), où d est le nombre de divisions par 2 sur un chemin. `[Inférence]` Le modèle n'est donc pas plus fort que les circuits booléens : D1 est une borne de circuits booléens pour la fonction A_m(f), plus difficile que f.

### D3 · opérateurs de Dunkl

```
[T_c, y] = 1 + 2c s : True
T_c/(1+c) = U_lambda, lambda = c/(1+c) : True
Leibniz tordu T(fg) = (Tf)g + (sf)(Tg) + (f - sf)g' : True
[U_lambda, y] = (1-lambda) + 2 lambda s : True
U_1((y^2-1)g) = (y^2-1)(g(y)-g(-y))/y : True
U_1(a + b y) = 10 (attendu 2b = 10)
U_lambda(y^2 - 1) = 2(1-lambda) y pour lambda = 0, 1/3, 1/2, 1 : vérifié
[D, M] = sigma avec D f = f(1) - f(0) : True
[D, M] = sigma avec D f(x) = f(1-x) - f(x) : False
```

- Tous les calculs sont exacts. J'ajoute une identité que D n'écrit pas : [U_λ, y] = (1 − λ) + 2λs. La famille est donc celle des algèbres de Cherednik H_{t,c} avec t = 1 − λ et c = λ, et λ = 1 donne bien le cas dégénéré t = 0.
- **Convention.** [D, M] = σ vaut pour la dérivée booléenne D f = f(1) − f(0), qui est une constante. La relation est fausse pour la différence D f(x) = f(1 − x) − f(x). D doit préciser sa convention.
- **Objection sur la platitude** `[Inférence]`. Le théorème PBW rend plate la famille des **algèbres**, ce qui est juste `[de mémoire]`. Mais l'objet booléen est le module ℂ[y]/(y² − 1), et D montre lui-même que ce n'est un module que pour λ = 1. La platitude ne transporte donc rien vers le cube. La semi-continuité du rang reste le seul lien, et elle est déjà disponible sans Cherednik.

### D7 · le polynôme χ_φ

```
inclusion-exclusion = comptage direct (q = 2,3,4) : True
chi(2+t) = sum_k s_k t^k : True
chi(1) = sum (-1)^k s_k (caractéristique d'Euler de K_phi) : True
deg chi = n - (taille minimale d'une affectation partielle satisfaisante) : True
3-CNF aléatoires n = 10, m = 30 :
   #SAT = 10  deg chi = 1  s = [10, 4, 0, ...]
   #SAT = 11  deg chi = 2  s = [11, 11, 2, 0, ...]
```

- La formule d'inclusion-exclusion, les faces s_k, χ(2) = #SAT et χ(1) = caractéristique d'Euler sont exacts : 60 formules, n ≤ 6. La phrase « et sinon χ_φ(2 + t) > 0 » doit se lire « et alors ».
- L'identification avec l'arrangement V_φ est juste. Les points satisfaisants sur 𝔽_q forment la réunion des sous-espaces affines {x_ρ = ρ}, prise sur les affectations partielles ρ qui satisfont φ.
- **Objection à l'étape 1 de la route de Barvinok** `[Inférence]`. Le degré de χ_φ vaut n moins la taille minimale d'une affectation partielle qui satisfait toutes les clauses. Les coefficients de q^n, …, q^(deg+1) sont nuls, et sur les formules denses le degré tombe à 1 ou 2 (script). Le développement de log χ_φ autour de q = ∞ commence donc par deg·log q + log s_deg. Or décider si deg ≥ n − k demande de trouver k variables qui satisfont toutes les clauses : c'est un problème de transversal, NP-difficile en général. Et deg ≥ 0 équivaut à SAT. Les « premiers coefficients en 1/q » ne se calculent donc pas en n^(O(k)) sans connaître déjà la réponse. Il faudrait développer autour d'un autre point, ou se restreindre à une famille où ce degré est connu.

### D11 · les barreaux PSPACE et PH

- **PSPACE : juste.** Si A ∈ PSPACE et P = PSPACE, alors NP^A ⊆ NP^PSPACE = PSPACE = P ⊆ P^A. Un oracle séparateur pris dans PSPACE donne donc P ≠ PSPACE.
- **PH : juste, mais tautologique.** Si P = NP, alors PH = P, A ∈ P, et P^A = P = NP = NP^A. Réciproquement, si P ≠ NP, l'oracle vide est dans PH et sépare. Donc « il existe un oracle séparateur dans C » **équivaut** à P ≠ NP pour toute classe C avec P ⊆ C ⊆ PH. L'échelle n'a de contenu qu'au-dessus de PH, ce que D laisse entendre sans le dire.

## Deux questions demandées sur C

### T5 · Décider SAT équivaut-il au calcul d'un invariant spectral ?

**Ce qui est juste.** F_φ est multilinéaire en (ℓ₁, …, ℓₙ) quand aucune variable ne se répète dans une clause. Son minimum sur le tore est donc le minimum booléen du nombre de clauses violées (script, 40 formules) :

```
(a) min_T^n F_phi = min booléen des clauses violées (40 formules, n = 4) : True
```

Donc SAT(φ) ⟺ min F_φ = 0 ⟺ c([pt], εF_φ) = 0, si l'on admet qu'un invariant spectral d'un hamiltonien autonome C²-petit vaut son minimum, au signe de convention près `[de mémoire]`.

**Ce qui est inexact.**

- **Calculer l'invariant, ce n'est pas décider SAT : c'est calculer MAX-SAT.** c([pt], εF_φ) = ε · (nombre minimal de clauses violées). Calculer cette valeur est complet pour FP^NP[log] (Krentel 1988, `[de mémoire]`). L'équivalence ne tient qu'au niveau « P = NP ⟺ c se calcule en temps polynomial sur cette famille ». Il faut une recherche dichotomique avec un oracle SAT pour passer d'un côté à l'autre.
- **L'invariant ne voit pas la frontière entre P et NP.** Pour une 2-CNF, tester c = 0, c'est résoudre 2-SAT, dans P. Mais calculer c, c'est résoudre MAX-2-SAT, NP-difficile (Garey, Johnson et Stockmeyer 1976, `[de mémoire]`). Le code-barre suit le paysage d'optimisation, pas la difficulté de décision. Contrôle sur le code-barre de degré 0, approché par la persistance des sous-niveaux sur le graphe du cube :

```
(c) 3-CNF, n = 12, m = 36 : (barres finies, SAT/UNSAT) = [(0,'S'), (6,'S'), (3,'S'), (1,'S'), (4,'S'), (4,'S')]
(e) 2-CNF d'inégalités, n = 12, 18 arêtes : barres finies = 9, 3, 3, 3, 3   (décision dans P)
```

Des 2-CNF, dont la décision est dans P, ont autant de barres que des 3-CNF. `[Inférence]` Une obstruction qui ne lit que le code-barre frapperait aussi des problèmes de P. Le « préconditionnement symplectique » n'est donc pas un modèle de P, et une borne dans ce modèle ne sépare pas P de NP.

- **La symétrie de Ham est vide ici.** Le minimum d'une fonction est invariant par **tout** homéomorphisme, et le code-barre des sous-niveaux aussi. L'invariance par conjugaison hamiltonienne n'ajoute rien quand c est un minimum.
- **Barrière.** En coordonnées ℓ, F_φ est exactement l'extension multilinéaire du nombre de clauses violées, l'objet même de l'arithmétisation. Un argument qui ne lit que F_φ est exposé à l'algébrisation. C note la barrière « inconnue » ; je la note « exposée ».

**Verdict.** C'est une traduction par NP-complétude, à la Friedman–Ko, comme C le dit. L'invariant spectral n'est ici que le minimum, sous un autre nom.

### T1 · Deux groupes quasi-isométriques, l'un dans P, l'autre non : est-ce cohérent ?

**Cohérent, oui. Utile, non, sous cette forme.**

- La fonction de Dehn est un invariant de quasi-isométrie des groupes de présentation finie, à équivalence près (Alonso 1990, `[de mémoire]`). Les deux groupes ont donc une fonction de Dehn polynomiale, et leurs problèmes du mot sont dans NP. Rien n'oblige leurs complexités déterministes à coïncider. Il n'y a pas de contradiction.
- **Le critère est redondant.** Pour conclure P ≠ NP, le second groupe suffit à lui seul : un groupe de présentation finie à fonction de Dehn polynomiale dont le problème du mot n'est pas dans P. Le partenaire quasi-isométrique qui est dans P n'ajoute rien à la logique.
- **Les théorèmes de rigidité jouent contre lui** `[Inférence]`. Le passage à un sous-groupe d'indice fini, ou à une extension par un noyau fini, ne change la complexité du problème du mot que d'un facteur polynomial (réécriture de Reidemeister–Schreier). Dans une classe rigide pour la quasi-isométrie, où quasi-isométrique veut dire commensurable à noyau fini près, la complexité est donc un invariant de quasi-isométrie. La paire cherchée ne peut exister qu'en dehors des classes rigides. Or ce sont précisément les théorèmes de rigidité que C propose d'utiliser.
- **Contre la seconde piste de C, celle qui lie remplissage déterministe et algorithme.** Le groupe de Baumslag–Gersten a un problème du mot décidable en temps polynomial (Myasnikov, Ushakov et Won 2011, `[de mémoire]`). Sa fonction de Dehn n'est pourtant pas élémentaire (Platonov 2004, `[de mémoire]`). Un algorithme polynomial ne construit donc pas de remplissage en général, et le « lemme d'effectivisation » que demande C est faux hors de la classe à fonction de Dehn polynomiale. Dans cette classe, la question reste ouverte. Sa version de recherche, trouver un diagramme d'aire polynomiale, est un problème de recherche de NP.

## Deux lemmes démontrés en relisant

**Lemme 1 (TB)** `[Inférence, démontrée ici, à faire relire]`. Soit 𝒮_P^(2) l'ensemble des séries de 𝔽₂[[z]] dont le coefficient d'indice n se calcule en temps poly(log n). Alors 𝒮_P^(2) est stable par produit de Cauchy si et seulement si ⊕P = P. Le même énoncé vaut modulo q avec Mod_q P.

*Preuve.*

1. Supposons ⊕P = P. Le coefficient c_n = Σ_{i+j=n} a_i b_j mod 2 est la parité d'un nombre de témoins i ≤ n, qu'on vérifie en temps poly(log n). C'est un prédicat de ⊕P, donc de P.
2. Réciproquement, soit R(x, w) une relation de P, avec |w| = p(|x|). On code le couple (x, w) par l'entier dont l'écriture binaire est 1xw. Les témoins de x forment alors l'intervalle [B(x), B(x) + 2^p[, avec B(x) = 1x0^p en binaire. Soit L l'ensemble des codes des couples de R. Alors f_L est dans 𝒮_P, ainsi que 1/(1 − z), dont tous les coefficients valent 1.
3. Leur produit a pour coefficient c_n = #{i ≤ n : i ∈ L} mod 2. La parité du nombre de témoins de x vaut c_{B(x)+2^p−1} − c_{B(x)−1}. Si le produit était dans 𝒮_P, ⊕SAT serait dans P.

*Conséquence.* La transcendance et l'algébricité se lisent dans l'anneau des séries, donc à travers des produits de Cauchy. `[Inférence]` Elles voient des comptes modulo q, pas la projection booléenne qui définit NP.

**Lemme 2 (T7)** `[démontré ici]`. Pour tout π, l'adjoint à gauche ∃_π existe si et seulement si P = NP.

*Preuve.* Supposons qu'un plus petit ensemble Q de P contienne la projection E d'un prédicat de P. Si x₀ ∈ Q ∖ E, alors Q ∖ {x₀} est encore dans P et contient E, ce qui contredit la minimalité. Donc Q = E, et E est dans P. Le même argument vaut pour ∀_π.

*Conséquence.* Les adjoints à gauche seuls donnent déjà P = NP = PH. La hiérarchie « adjoints à gauche, puis tripos » de C ne sépare donc rien. On remarque que l'argument est celui de TE : retirer un point d'un ensemble de P le laisse dans P.

## Observations transversales

1. **Trois arithmétisations aboutissent au comptage modulaire** : TB (lemme 1), D1 (point 3 et ligne 6 du script), T2 (p-rang et ⊕P). `[Inférence]` Ce n'est pas une coïncidence : un anneau additionne. Le pont connu entre NP et ⊕P, Valiant–Vazirani (NP ⊆ RP^⊕P), et Toda 1991 `[carnet]` (PH ⊆ BPP^⊕P) disent que ⊕P est au moins aussi difficile que NP, en version probabiliste. Une borne contre ⊕P est donc a priori plus facile à obtenir qu'une borne contre NP, et elle n'entraîne pas P ≠ NP. Il faudrait un pont dans l'autre sens, de ⊕P vers NP, que personne ne connaît. C'est la ligne « Comptage » des formes de P contre NP, retrouvée par trois portes.
2. **Les barrières « évitées par construction » ne le sont pas.** T1, T2 et T9 invoquent des objets concrets : une présentation finie, des équations, des clauses locales. C'est la vérifiabilité locale de Cook–Levin, déjà nommée comme ingrédient non relativisant (Arora, Impagliazzo et Vazirani 1992, `[de mémoire]` ; présente au carnet sous BIB-07038). Elle ne suffit pas seule. Et dès qu'on lit des équations, on arithmétise, ce que l'algébrisation capte.
3. **Les équivalences tautologiques sont nombreuses** : TA, TB, T6, T9, D11 pour le barreau PH, et pour la décision T5 et D7. Leur valeur tient tout entière à l'outil d'arrivée. Pour chacune, j'ai cherché si l'outil voyait P ou seulement l'instance. Il voit l'instance, sauf pour TA, TE, TD et T7.
4. **Deux convergences entre agents**, qui sont des prémisses communes et non des confirmations : Loeb et Furstenberg–Zimmer (T4 de C, D6 de D) ; BORS et la réécriture (TC de B, T1 de C).

## Limites

- **Pas de recherche web.** Les énoncés marqués `[de mémoire]` sont à vérifier par l'agent E. Les plus porteurs pour mes objections :
  - le problème du mot du groupe de Baumslag–Gersten en temps polynomial, et sa fonction de Dehn non élémentaire ;
  - le groupe de Stallings, qui n'est pas FP₃ ;
  - l'invariance de la fonction de Dehn par quasi-isométrie ;
  - la complétude de MAX-SAT pour FP^NP[log] ;
  - la valeur des invariants spectraux des hamiltoniens C²-petits.
- **Scripts sur de petits cas.** Ils éprouvent les identités, ils ne les démontrent pas. Les identités de D3 sont des identités polynomiales, vérifiées sur des tirages en arithmétique exacte. Le code-barre de T5 est approché par la persistance de degré 0 sur le graphe du cube. Sur le tore, les faces de dimension 2 peuvent relier deux sommets en diagonale, donc les nombres de barres peuvent différer. Seul l'ordre de grandeur compte pour l'objection.
- **Lemmes 1 et 2 et réparation de TA.** Ils sont démontrés ici par un seul lecteur et sont à faire relire. Le lemme 1 est élémentaire et probablement connu sous une autre forme `[Inférence]`.
- **Lectures.** Je n'ai lu ni le rapport A en entier, ni les fiches de résolution citées par D. Mes verdicts sur « connu » reprennent ceux de B, C et D, sans vérification.
- **Biais.** Je suis un modèle de la même famille que B, C et D. Un contradicteur d'une autre famille pourrait trouver d'autres failles.
- **Coût.** Une quarantaine d'appels d'outils, sans sous-agent ni téléchargement. Tokens non mesurés.

## Pièces

Scripts et sorties, dans le bloc-notes de la session (non durable) : `/tmp/session`. On y trouve `ta_involution.py`, `td_pseudofini.py`, `d1_delta2.py`, `d3_dunkl.py`, `d7_chi.py` et `t5_spectral.py`, chacun avec son fichier `.out`. Les sorties utiles sont recopiées ci-dessus.

Bibliographie : les travaux cités ici et absents des rapports B, C et D sont dans [la bibliographie à intégrer](../../../memoire/bibliographie-a-integrer/2026-12-09-inventaire-f.csv).
