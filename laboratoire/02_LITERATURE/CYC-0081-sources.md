# CYC-0081 · Sources des énoncés externes

Bibliothécaire, 29 novembre 2026. Source : `Paper.tex` (révision 3344da59), lignes de la copie locale.

## 1. Ce que le carnet savait déjà

Sens par plongements indisponible (`mots_sens.py` non construit).

- `sens "le degré limite-t-il les bornes inférieures de circuits arithmétiques"`, `sens "passage d'une borne arithmétique à une borne booléenne"` : concept trop général, plus de cinquante fiches. Seule la question-réponse de la fiche 12 sert.
- `mots "degré homogénéisation Strassen"`, `mots "fonctionnel booléen multilinéaire"`, `mots "rejeu arbre d'analyse"`, `mots "VNP booléen degré"` : la fiche « deux preuves par la méthode », puis les fiches 12, 04 et 66.
- Lues en entier : fiches 12, 2026-11-29-deux-preuves-de-vp-vnp-par-la-methode, 04, 66, 11, openai-math-378, et `veille-vp-vnp/lecture-openai.md`.
- Acquis : la question vient de la lecture d'OpenAI (§4, §5). Elle infère que l'étape 5 « suppose le degré n » et casse au degré exponentiel. Les termes en x² − x sont déjà nommés. Le carnet n'a aucune fiche sur l'homogénéisation ni sur les bornes fonctionnelles.

## 2. Rôle du degré dans le texte d'OpenAI

Il y a deux degrés. Le **degré du circuit** n'est jamais borné : « No assumptions are made about degrees along the way » (l. 54). Le **degré visé** vaut n. Les inégalités ci-dessous portent toutes sur lui.

| Lignes | Où intervient n |
|---|---|
| 72, 96–97 | composante de degré n seule ; homogénéiser coûte poly(taille, degré) |
| 246–251 | coût poly(n+s) ; rang ≤ 2^{O(d)} poly(n+s), où d ≍ √log n compte des sommets, ce n'est pas un degré |
| 290–298 | palettes par degré ≤ n ; Y de degré 2n − 1 |
| 306 | M = 2^{n^σ}, r = 2^{n^ρ}, L = r² |
| 315–318, 336 | monômes de degré ≤ L ; F et G de degré ≤ L/(2n) |
| 353, 385–390 | d = 2n − 1 ; adhérence de degré ≤ d^h ; C(h+dD, h) lignes ; Hadamard |
| 436–441, 513 | (d+1)^h, (h+1)(d+1)^h, puis (d+2)^h (Bézout) |
| 455–462, 520 | B = (n+1)^{2n} ; exposants (n+1)^{j−1} |
| 642, 659 | H = 4(L+S+2) ; degré de la courbe ≤ Π deg g_i |
| 731–732 | n ports par processeur |
| 754, 856–864 | Õ(rn) par équipe ; degré total r(2n − 1) ; Õ(n) par arbre |
| 834, 843–846 | X₀ = r n^{1−ξ} ; n^{1−ξ}/R liens ; B = n^{1−ξ/2} ; tout tient dans n ports |
| 1072, 1077 | O(2^{−T}) Õ(rn) + O(V₀) = o(X₀) |
| 1271 | O(r n^{.95}) + Õ(X₀) ticks |
| 1292 | Rr ≤ L/(2n) |
| 1296–1301 | la borne vaut aussi pour une clique de degré polylogarithmique |

`[Inférence]` Pour f_{n,D}, les ports, la longueur d'un arbre et le coût par équipe passent tous de n à D. Le bilan l. 1077 reste homogène. L'énoncé ne fixe pas l'horloge, n^1000 ou D^1000 : si c'est D^1000, f_{n,D} est f_D renuméroté. Un seuil n'apparaît que si l'on découple les ports (n) du degré visé (D). Dans ce cas, l. 1077 demande D ≤ n^{1+2τ/3−o(1)} et l. 1292 demande D ≤ r/(2R). À vérifier dans R2.

## 3. Le théorème connu le plus général

**Énoncé.** Homogénéisation de Strassen. Bürgisser, *Completeness classes in algebraic complexity theory*, 2024, Proposition 2.2, https://arxiv.org/abs/2406.06217 (texte lu). Pour un circuit de taille s et d ≥ 1, un circuit homogène de taille O(sd²) calcule les composantes homogènes. Les notes de Waterloo (2024, Théorème 1, https://cs.uwaterloo.ca/~r5olivei/courses/2024-spring-cs860/lecture-notes/lecture04/, lu) donnent O(r²s) pour H₀…H_r. Le même survol de Bürgisser fournit deux énoncés de classes (lus). Remarque 4.9 : sur tout corps, VP_nb = VNP_nb entraîne VP = VNP. Théorème 4.8 : en caractéristique p, les deux égalités sont équivalentes. VP_nb désigne la taille polynomiale **sans borne de degré**.

**Hypothèses et traduction.**
1. Circuit de taille s, portes +, −, ×, constantes libres : c'est le modèle du cycle.
2. Aucune borne sur le degré formel : couvre un degré 2^s, donc un circuit booléen arithmétisé.
3. On extrait les composantes de degré ≤ n : c'est la cible du théorème 1.1 (l. 72).

**Déduction.** `[Inférence]` Supposons qu'un circuit de taille s, de degré quelconque, ait f_n pour composante de degré n. Un circuit de taille O(sn²) calcule alors f_n, d'où s ≥ exp(Ω((log n)^{5/4}))/n². Donc **D\*(n) = ∞ pour le degré du circuit**. Le texte s'en sert (l. 96, 246, 1312), et l'application d'analyse ne voit que la composante de degré n (l. 294–296). Le coût d'une requête dépend du degré visé, jamais du degré du circuit. L'inférence de la lecture d'OpenAI tombe sous cette forme.

**Implication qui manque.** Un circuit booléen calcule P = f_n + Σ (Z_i² − Z_i) Q_i. La composante de degré n de P reçoit les parties de degré n − 1 et n − 2 des Q_i : elle diffère de f_n. Il manque le passage de « P = f_n sur {0,1}^{2n} » à « une petite composante de degré n vaut f_n ». Le degré n'y joue aucun rôle.

## 4. Bornes fonctionnelles

- Forbes, Kumar, Saptharishi, *Functional lower bounds for arithmetic circuits and connections to boolean circuit complexity*, CCC 2016, https://arxiv.org/abs/1605.04207 (texte lu par extraits).
  - Définition 1.2 : le circuit coïncide avec le polynôme sur {0,1}^n.
  - Théorème 1.6 : exp(Ω(d log n)) pour ΣΠΣ de degré formel d.
  - Théorème 1.7 : exp(Ω(√d log n)) pour ΣΠΣΠ de degré individuel O(1).
  - Lemme 1.3 : une borne fonctionnelle forte pour le permanent en profondeur 4 donnerait #P ≠ ACC⁰.
  - Observation 1.5 : l'équivalence fonctionnelle est l'égalité modulo ⟨x_i² − x_i⟩.
  - §1.2.1 : les dérivées de (Σx_i)^n engendrent un espace de dimension ≤ n, contre ≥ 2^n pour sa réduction.
- Forbes, Shpilka, Tzameret, Wigderson, 2016, https://arxiv.org/abs/1606.05050 (résumé seulement) : bornes fonctionnelles pour des modèles restreints.
- Hakoniemi, Limaye, Tzameret, 2024, https://arxiv.org/abs/2412.20114 (résumé seulement) : barrière pour la méthode fonctionnelle sur les CNF dures.
- Bürgisser 2024, Remarque 4.5 (lue) : sur F₂, VP_nb et VNP_nb correspondent à P/poly et ⊕P/poly, lus comme fonctions. `[Inférence]` VP ≠ VNP sur F₂ et le théorème 4.8 ne donnent qu'une séparation **formelle** de VP_nb et VNP_nb. P/poly n'est pas séparé de ⊕P/poly.

**Régime booléen.** `[Inférence]` Sur F_p, une borne fonctionnelle générale pour f_n équivaut, à un polynôme près, à une borne booléenne pour f_n mod p. C'est une fonction de comptage modulaire, pas un problème de NP. Aucune borne fonctionnelle connue ne vise des circuits généraux.

## 5. Déduction pour le cycle

- **Donné :** le degré du circuit est sans effet (Strassen ; Bürgisser 2024, Prop. 2.2, Th. 4.8). Les bornes par le degré plafonnent à Ω(n log d) et s'effondrent sur le cube, où x^d = x : Strassen 1973 et Baur–Strassen 1983, cités l. 122–123, résumé seulement.
- **Reste à établir :**
  - R2 et R3 pour f_{n,D}, horloge fixée ;
  - le modèle découplé et ses deux seuils ;
  - R5 reformulé : l'obstacle est l'idéal ⟨x² − x⟩, lu aux l. 72, 290–298 et 253–255.

## 6. Non trouvé

- Aucune conversion connue d'un circuit fonctionnel général en circuit syntaxique comparable.
- Aucune borne fonctionnelle superpolynomiale contre des circuits généraux.
- Énoncé exact de Baur–Strassen pour Σ x_i^d, et Bürgisser 2000 : non lus directement.
