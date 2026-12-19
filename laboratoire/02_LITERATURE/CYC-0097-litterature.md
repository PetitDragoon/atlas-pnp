# CYC-0097 · Littérature

Statut — Rapport du bibliothécaire (phase 2), rédigé le 15 décembre 2026 dans un contexte neuf (modèle claude-opus-5-5). Lus : l'énoncé figé, l'adaptateur du workflow, les deux fiches du 15 décembre sur le prolongement masqué, le rapport du contre-auditeur O, les rapports N et G-A de la passe du 11 décembre, la section « Transfert au mot manquant » de la famille 284, le CSV de consolidation. Non lus : les notes de la direction et tout rapport d'exploration du cycle. Recherche web sur des concepts généraux, pages de résumé, notices et versions HTML seulement ; aucun PDF ouvert ni téléchargé. Aucune construction du carnet n'a été transmise à un service extérieur.  
Relevé — 2026-12-15  
Mots-clés — antériorité, prolongement masqué, semi-anneau idempotent, largeur d'un demi-treillis, breadth, famille irrédondante, Ditor, fonction OU, complexité en requêtes aléatoire, erreur exacte, principe de Yao, minimax, couverture fractionnaire, hypergraphe transitif sur les sommets, jeu de cache-cache, Scheinerman–Ullman, Fortnow–Sipser, oracle aléatoire, épreuve interactive en boîte noire, Bloniarz–Hunt–Rosenkrantz, équivalence coNP-difficile, ensemble de test universel tropical, Grigoriev–Podolskii, sommation en boîte noire, Juma–Kabanets–Rackoff–Shpilka, algébrisation, décision contre recherche, Bellare–Goldwasser  
Concepts — oracles, borne, decision, recherche, verification, barriere

## Questions et réponses

**La valeur exacte de l'erreur à q évaluations est-elle publiée ?** Pas sous cette forme dans ce que j'ai pu lire. Ses deux pièces sont classiques : l'argument de l'aiguille (le chemin suivi sur la fonction nulle est fixe) et la dualité linéaire, qui donne la meilleure couverture garantie comme l'inverse d'un nombre de couverture fractionnaire. Sous la symétrie des rails, la réduction à C_q est un corollaire d'une proposition publiée sur les hypergraphes transitifs (Scheinerman et Ullman 1997, proposition 1.3.4). La formule (N − q)/(2N − q) pour la fonction OU n'a été retrouvée dans aucune source lue.

**La borne |D(z)| ≤ largeur est-elle publiée ?** La largeur est publiée (Ditor 1984, § 4 ; Notaro 2025, définition 8 et lemme 9), et 2^largeur ≤ |S| en découle immédiatement. L'étape propre au cycle, « les témoins visibles forment une famille irrédondante », dépend du masque et des carrés. Elle n'a pas été retrouvée.

**Qu'est-ce qui menace le plus l'originalité ?** Bloniarz, Hunt et Rosenkrantz 1984 pour la question 6 et le prolongement sans masque ; Fortnow et Sipser 1988 pour la question 5 ; le folklore de la borne de la fonction OU pour la question 3. Le masque lui-même, la restitution et la région exacte (c, s) restent non retrouvés.

## Ce que le carnet savait déjà

Index par le sens : manifeste du 15 décembre 2026 à 22 h 04, postérieur aux deux fiches du prolongement masqué (21 h 34). Trois fiches du 15 décembre ont été modifiées après (22 h 05 et 22 h 06) ; leurs titres portent sur d'autres sujets.

Requêtes `mots_sens.py -k 10` :
- « erreur optimale exacte pour chercher une aiguille parmi N avec q requêtes qui couvrent chacune un ensemble de candidats » : rangs 1 et 2, la [fiche de l'erreur optimale](../../fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md) et la [fiche du masque](../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) ; puis la veille OpenAI 383, les familles 122, 139, 284, 113 et 373, la quatrième coupe de la glace, la fiche de fond 67. Seule la famille 284 traite du sujet (coût de décision du mot manquant).
- « prolongement d'une fonction booléenne dans un semi-anneau idempotent, test d'identité en boîte noire et équivalence de polynômes tropicaux » : la fiche du masque, la fiche de fond 04 (algébrisation), le concept « Tester une preuve avec accès à une boîte noire », la [passe du 11 décembre](../../fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md), la fiche de l'erreur optimale, la résolution d'IP = PSPACE, les familles 004, 264, 141, 283. Rien sur l'identité de polynômes tropicaux au-delà de Grigoriev et Podolskii, déjà relevés par N.
- « preuve interactive en boîte noire relativisée, Fortnow Sipser, région complétude et sûreté » : la résolution d'IP = PSPACE (travaux antérieurs), la fiche de l'erreur optimale (version interactive), le concept de boîte noire, la méthode de vérification locale, la veille du 6 décembre, la fiche du masque, les familles 283, 284, 241, 004. Aucune région exacte (c, s).
- « décider qu'un témoin existe sans pouvoir le restituer, recherche contre décision en complexité en requêtes » : la fiche de l'erreur optimale (« Décider n'est pas restituer »), la veille CIKP 2008, la fiche de fond 01, la famille 004, le dépôt Khanukov, la résolution de Williams, la fiche « prouver une absence », la famille 242, le panorama, la passe du 11 décembre. Aucun énoncé publié de séparation décision–restitution en requêtes.

Par les mots :
- `memoire.py mots "group testing"` : la résolution d'IP = PSPACE seule, où le terme apparaît en passant.
- `memoire.py mots "largeur demi-treillis"` : la fiche du masque seule.
- `memoire.py mots "tropical identité"` : la passe du 11 décembre et la fiche du masque.
- `rg -il "group testing|tests groupés"` dans `fiches/` et `laboratoire/02_LITERATURE` : les deux fiches du 15 décembre.
- `rg -il "Bloniarz"` : la fiche du masque, le contre-audit O et le registre maître (BIB-08634, BIB-08638).
- `rg -il "Fortnow.{0,10}Sipser"` dans `fiches/` : la résolution d'IP = PSPACE et les deux fiches du 15 décembre.

Lues en entier : les deux fiches du 15 décembre, le contre-audit O, les rapports N et G-A, la section de la famille 284.

**Bilan.**
- Le carnet avait : la largeur et son usage (Choi, Ghandehari et Pham 2020, lus en partie ; Birkhoff 1967 non lu) ; Bloniarz, Hunt et Rosenkrantz 1984 en texte intégral ; Fortnow et Sipser 1988 et Aaronson et Wigderson 2009 en texte intégral ; Juma, Kabanets, Rackoff et Shpilka 2009 sur résumé ; Grigoriev et Podolskii 2020 en partie ; la borne de décision de la famille 284.
- Le carnet n'avait pas : la source de référence de la largeur (Ditor 1984), la proposition sur les hypergraphes transitifs, l'oracle aléatoire de Chang et coauteurs 1994 rapproché du cycle, la littérature décision contre recherche, et aucun antécédent pour la valeur exacte de l'erreur.

## Question 1 · Indices distingués par un point

**Théorème antérieur le plus général.** La largeur (breadth) d'un demi-treillis.
- Source : Ditor 1984, *Cardinality questions concerning semilattices of finite breadth*, Discrete Math. 48(1), p. 47-59, § 4 `[notice, d'après Notaro 2025]`. Forme lue : Notaro 2025, arXiv:2505.00414v2, définition 8 et lemme 9 `[HTML lu en partie]`.
- Énoncé (Notaro, déf. 8) : P a une largeur au plus n si toute partie finie non vide X contient Y, avec |Y| ≤ n, de même borne supérieure. Lemme 9 : il suffit de le vérifier pour les parties à n + 1 éléments.
- Équivalence avec β(S) des fiches, déduite ici : une famille irrédondante de taille m force une largeur ≥ m ; une partie minimale Y de même borne supérieure est irrédondante. Donc β(S) = largeur du demi-treillis (S, ⊕).
- Lecture déjà au carnet : Choi, Ghandehari et Pham 2020, déf. 4.3 et 4.5 (partie incompressible ; largeur 1 si et seulement si l'ordre est total).

**Traduction.** Le demi-treillis est (S, ⊕) avec l'ordre naturel de l'énoncé. Les u_a(z), a ∈ D(z), sont une famille de S.

**Déduction.**
1. Étape propre au cycle : a ∈ D(z) entraîne u_a(z) ≰ ⊕_{b≠a} u_b(z) (contre-audit O, théorème 1, point 3). Elle utilise le masque et les carrés. **Non retrouvée.**
2. Ensuite, corollaires immédiats de la définition : (a) chaîne, largeur 1 ; (d) largeur β(S) ; (c) les 2^{|D(z)|} sous-sommes d'une famille irrédondante sont distinctes, d'où |D(z)| ≤ ⌊log₂|S|⌋ ; (b) un sous-demi-treillis d'un produit de K chaînes a une largeur ≤ K, car chaque coordonnée désigne au plus un élément strictement maximal. Ce dernier point est élémentaire ; je ne l'ai pas lu écrit tel quel.
3. Atteinte dans 𝔹^K : construction du carnet, non cherchée dans la littérature.

**Voisins.** Couceiro et Marichal 2010 (polynôme de treillis déterminé par le cube, f monotone) ; Goodstein 1967 (non lu). Ils ne traitent pas de masque.

**Verdict : voisin publié, étape manquante nommée** — l'irrédondance des témoins visibles. Une fois acquise, les quatre bornes sont des corollaires immédiats de la largeur.

## Question 2 · Ce que vaut une évaluation

**Théorèmes antérieurs.**
- Aaronson et Wigderson 2009, lemme 4.3 (p. 18-19) `[lu par le carnet]` : une extension multiquadratique **adverse**, sur un corps, qui coïncide avec l'oracle sur le cube et ne révèle aucun point non interrogé.
- Juma, Kabanets, Rackoff et Shpilka 2009 `[résumé]` : la somme sur le cube d'un polynôme de degré 2 par variable demande 2ⁿ requêtes en boîte noire ; pour un polynôme multilinéaire hors caractéristique 2, une seule.
- Goldreich et Levin 1989, Kushilevitz et Mansour 1993 : arbre des préfixes et test de la masse d'un préfixe par une somme de carrés `[notes de cours, par le carnet]`.

**Traduction.** Chez Aaronson et Wigderson, l'extension est choisie après les requêtes. Dans le cycle, f̂ est une formule fixée, et l'évaluation porte sur un semi-anneau idempotent, pas sur un corps.

**Déduction.**
- Dépendance de f̂(z) envers f sur D(z) seulement : conséquence directe de l'absorption par H. Non retrouvée pour un prolongement fixé.
- Calcul de D(z) sans requête, par préfixes : même schéma que Goldreich–Levin et Kushilevitz–Mansour, où l'idempotence et la scission remplacent Parseval. Étape manquante : l'identité exacte U_p² ⊕ H = H ⊕ ⊕ u_a². Non retrouvée.
- Coût exact |D(z)| au pire cas déterministe : argument d'adversaire élémentaire. Non retrouvé pour ce prolongement.
- Non-détermination dans les plats affines : non retrouvée.

**Verdict : voisin publié, étape manquante nommée** — un prolongement **canonique fixé** qui reste muet. Sur un corps, le prolongement canonique multilinéaire révèle la somme en une requête (Juma et coauteurs) ; le seul prolongement muet publié est adverse (Aaronson et Wigderson).

## Question 3 · Erreur optimale de la décision

**Pièces publiées.**
- **Principe minimax de Yao.** Yao 1977 ; énoncé moderne R_ε(f) = max_μ D^μ_ε(f) dans Ben-David, Blais, Göös et Maystre 2022, équation (2), § 1.3 `[HTML lu en partie]`, et dans les notes de cours de Blais (Waterloo, hiver 2025, leçon 4) `[page lue]`. Le théorème minimax de von Neumann (registre maître, BIB-06683) en est la base.
- **Couverture fractionnaire et jeu de couverture.** Le meilleur min_a Pr[a ∈ U] sur les lois de réunions U vaut 1/τ*, où τ* est le nombre de couverture fractionnaire de l'hypergraphe des réunions (dualité linéaire) `[de mémoire]`.
- **Hypergraphe transitif.** Scheinerman et Ullman 1997, proposition 1.3.4 : si H est transitif sur les sommets, τ*(H) = |V(H)|/r, r la taille maximale d'une arête. Énoncé lu dans Loeb et West 2016, arXiv:1609.01612, § 2 `[HTML lu en partie]` ; le livre n'a pas été ouvert.
- **Fonction OU.** Ordre Θ(N) de la complexité aléatoire, classique. Je n'ai lu aucune formule exacte à erreur ε. Sources examinées sans résultat : Blais et Brody 2019 (HTML : aucune formule pour OU), Ben-David, Blais, Göös et Maystre 2022 (OU dans une note seulement), notes de Blais (leçons 4 et 8). Le survol de Buhrman et de Wolf 2002 n'a pas été ouvert (PDF).

**Traduction.** Sommets : les N indices. Arêtes : les réunions de q ensembles D(z), z ∈ 𝒵. L'échange des rails de la coordonnée i translate D(z) par eᵢ (contre-audit O, § 4). Si 𝒵 est stable par ces échanges, le groupe (ℤ/2)ⁿ agit transitivement sur les sommets et préserve l'hypergraphe.

**Déduction.**
1. κ_q = 1/τ* (dualité) ; sous la symétrie, κ_q = C_q/N (Scheinerman et Ullman, prop. 1.3.4). **Corollaire immédiat.**
2. ε* = (1 − κ_q)/(2 − κ_q) : demande l'argument de l'aiguille (chemin fixe sur f ≡ 0, à la manière de Fortnow et Sipser 1988), puis l'égalisation de p. Chaque pas est classique ; l'énoncé exact n'a pas été lu.
3. Le cas C_q = q redonne (N − q)/(2N − q), soit q ≥ (1 − 2ε)N/(1 − ε). Non retrouvé.
4. Contre-exemple sans symétrie (un seul point autorisé) : construction du carnet ; il illustre que τ* ne se réduit pas à N/r sans transitivité.
5. Adaptativité inutile, aléa indispensable : conséquence de la forme canonique. Classique pour OU `[de mémoire]`.

**Verdict : voisin publié, étape manquante nommée** — l'énoncé exact de l'erreur en fonction de κ_q. Le passage de κ_q à C_q est un corollaire immédiat de Scheinerman et Ullman 1997. La valeur exacte pour OU est probablement du folklore ; non retrouvée.

## Question 4 · Restitution du témoin

**Théorèmes antérieurs.**
- Décision contre recherche en complexité des problèmes NP : Bellare et Goldwasser 1994 `[notice]` construisent, sous une hypothèse de séparation en temps doublement exponentiel, un langage de NP où la recherche ne se réduit pas à la décision.
- En requêtes quantiques, détecter n'est pas trouver pour les marches de Szegedy ; Ambainis, Gilyén, Jeffery et Kokainis 2020 `[notice]` rendent la recherche aussi rapide que la détection, au logarithme près.

**Traduction.** Aucun des deux ne porte sur des requêtes classiques dont la réponse révèle un ensemble sans désigner son élément.

**Déduction.** La minoration (N − C_q)/(N + 1) suit du même chemin fixe et d'un compte des succès. L'atteinte sous injectivité et l'écart dans les plats affines de 𝔽₃ (0 contre 1/3) ne sont pas retrouvés.

**Verdict : non retrouvé** (sources examinées : Bellare et Goldwasser 1994, Ambainis et coauteurs 2020, les sources de la question 3).

## Question 5 · Version interactive

**Théorème antérieur.** Fortnow et Sipser 1988, théorème 1 (p. 2 de la version de l'auteur) `[lu par le carnet]` : un oracle A tel que L(A) = {1ⁿ : A contient tous les mots de longueur n} n'est pas dans IP^A. Prolongement : Chang, Chor, Goldreich, Hartmanis, Håstad, Ranjan et Rohatgi 1994 `[notice]`, coNP^A ⊄ IP^A pour presque tout oracle A.

**Hypothèses et traduction.** Le vérificateur interroge un oracle bit par bit ; le prouveur honnête pour l'oracle plein ne dépend pas du mot retiré. Dans le cycle, une évaluation vaut au plus |D(z)| bits (question 2), et l'affirmation « ⊕ = 0 » joue le rôle de « l'oracle est plein ».

**Déduction.** La nécessité s ≥ c(1 − κ_q) est la preuve de Fortnow et Sipser rendue quantitative, une fois la simulation acquise. La suffisance (un vérificateur seul atteint la frontière) et l'indépendance envers le nombre de tours ne figurent pas dans les parties lues.

**Verdict : voisin publié, étape manquante nommée** — la frontière exacte de la région (c, s), avec κ_q à la place du nombre de bits lus. Hors du périmètre : IP ⊇ coNP sans oracle (Lund, Fortnow, Karloff et Nisan 1992).

## Question 6 · Extension à 3-SAT

**Théorème antérieur.** Bloniarz, Hunt et Rosenkrantz 1984, théorème 3.1 (p. 887), affirmation 3.1.1 (p. 888), corollaire 3.7 (p. 893) `[lu par le carnet en texte intégral]` : l'équivalence est coNP-difficile dans tout semi-anneau à addition idempotente où 0 ≠ 1. Leur réduction contient le codage à deux rails, une formule de référence fixe et le point du cube qui distingue.

**Traduction.** Leur formule de référence correspond au prolongement sans masque. Le cycle remplace la référence par H et part d'une forme conjonctive.

**Déduction.**
- Taille polynomiale de P_F, Q_F, G_F et identité « G_F = H si et seulement si F insatisfaisable » : même schéma que BHR ; l'étape manquante est le masque des termes croisés, qui absorbe les produits P_F ⊗ Q_F hors diagonale.
- Extraction en un point quelconque par scission : l'auto-réductibilité de SAT est classique `[de mémoire]`, mais elle interroge un oracle de décision sur des formules restreintes, pas un seul point de S. Non retrouvée.
- Cas dégénérés (formule vide, clause vide, tautologie, répétitions) : non traités dans les parties lues de BHR.

**Verdict : voisin publié, étape manquante nommée** — le masque H ; l'extraction par scission est non retrouvée. Hunt, Rosenkrantz et Bloniarz 1987 (treillis) et Reith 2003b n'ont pas été lus : ils restent la menace principale (voir « Lectures nécessaires »).

## Question 7 · Nécessité des ingrédients

- **Sans masque.** Le prolongement ⊕_{f(a)=1} u_a est exactement F(f) de BHR 1984. Une évaluation au point de coordonnées toutes égales à 1 rend ⊕_a f(a). **Déjà publié** pour la construction ; la remarque « une évaluation lit ∃ » en est un corollaire immédiat.
- **Sans carrés.** Contre-exemple de max-plus (contre-audit O) : non retrouvé ; aucune source lue ne traite ce prolongement.
- **Addition non idempotente.** Sur un corps, Schwartz et Zippel ; Juma et coauteurs 2009 (une requête suffit pour un multilinéaire hors caractéristique 2, 2ⁿ pour le degré 2 par variable) ; Aaronson et Wigderson 2009, lemme 4.3. **Voisin publié** : la question 7 du cycle demande ce que deviennent les réponses 1 à 3 pour f̂ lui-même, ce qui n'est pas écrit.
- **Ensembles de test tropicaux.** Grigoriev et Podolskii 2020 `[HTML lu en partie]` : un ensemble de test universel garantit à tout polynôme à k monômes un point qui n'est pas racine tropicale (§ 1) ; taille exacte k sur ℝ (théorème 9), Θ(kn) sur ℚ (théorèmes 10 et 12), 2k − 1 pour n = 2 (théorème 19) ; analogue de Schwartz–Zippel (théorème 7, corollaire 8). Ils ne traitent ni l'égalité de deux fonctions en boîte noire ni un minorant du nombre d'évaluations. Aucune autre source de test d'identité tropical en boîte noire n'a été trouvée.

**Verdict : voisin publié, étape manquante nommée** — sans masque, déjà publié ; sans carrés, non retrouvé ; non idempotent, voisin publié.

## Tableau récapitulatif

| Question | Source la plus proche | Ce qui est publié | Étape manquante ou non retrouvée | Verdict |
|---|---|---|---|---|
| 1 | Ditor 1984 (§ 4) ; Notaro 2025 (déf. 8, lemme 9) ; Choi et coauteurs 2020 | largeur, sous-sommes distinctes, largeur 1 des chaînes | irrédondance des témoins visibles | voisin publié, étape manquante nommée |
| 2 | Aaronson et Wigderson 2009 (lemme 4.3) ; Juma et coauteurs 2009 ; Kushilevitz et Mansour 1993 | extension adverse muette ; sommation en boîte noire sur un corps ; préfixes par Parseval | prolongement canonique fixé muet ; identité des préfixes ; coût exact | voisin publié, étape manquante nommée |
| 3 | Yao 1977 ; Scheinerman et Ullman 1997 (prop. 1.3.4) | minimax ; τ* = N/r sous transitivité | valeur exacte (1 − κ_q)/(2 − κ_q) ; formule pour OU | voisin publié, étape manquante nommée (κ_q = C_q/N : corollaire immédiat) |
| 4 | Bellare et Goldwasser 1994 ; Ambainis et coauteurs 2020 | décision et recherche peuvent différer (autres modèles) | valeur (N − C_q)/(N + 1), écart dans les plats affines | non retrouvé |
| 5 | Fortnow et Sipser 1988 ; Chang et coauteurs 1994 | coNP hors de IP relativement à un oracle | région exacte (c, s), suffisance sans prouveur | voisin publié, étape manquante nommée |
| 6 | Bloniarz, Hunt et Rosenkrantz 1984 (th. 3.1, cor. 3.7) | coNP-difficulté de l'équivalence, deux rails | masque pour la forme conjonctive ; extraction par scission | voisin publié, étape manquante nommée |
| 7 | BHR 1984 ; Juma et coauteurs 2009 ; Grigoriev et Podolskii 2020 | prolongement sans masque ; cas d'un corps | cas sans carrés | voisin publié, étape manquante nommée |

## Lectures nécessaires

Par ordre d'utilité :
1. **Hunt, Rosenkrantz et Bloniarz 1987**, *SIAM J. Comput.* 16(1), p. 129-148, payant (SIAM). Lire la réduction pour les treillis : un terme y absorbe-t-il les monômes croisés ? Décide l'originalité du masque.
2. **Buhrman et de Wolf 2002**, survol, *TCS* 288, p. 21-43 ; version gratuite de l'auteur : https://homepages.cwi.nl/~rdewolf/publ/qc/dectree.pdf. Lire la section sur les arbres de décision aléatoires : formule exacte de R_ε(OU) ?
3. **Scheinerman et Ullman 1997**, *Fractional Graph Theory*, Wiley ; réédition Dover 2011 ; version gratuite annoncée sur la page de l'auteur `[de mémoire, adresse non vérifiée]`. Lire la proposition 1.3.4 et le chapitre 1 (jeu d'incidence d'un hypergraphe).
4. **Reith 2003b**, MFCS 2003, LNCS 2747, p. 632-641, payant (Springer). Réduction pour les formules monotones.
5. **Chang et coauteurs 1994**, *JCSS* 49(1), p. 24-39 ; version gratuite : https://userpages.cs.umbc.edu/chang/papers/roh/roh.pdf. Borne quantitative du vérificateur face à l'oracle aléatoire.
6. **Juma, Kabanets, Rackoff et Shpilka 2009**, ECCC TR07-125, gratuit. Modèle exact de la sommation en boîte noire et forme de la borne 2ⁿ.
7. **Ditor 1984**, *Discrete Math.* 48(1), p. 47-59, Elsevier (archive ouverte possible, à vérifier). § 4 : définition auto-duale de la largeur.

## Limites

- Aucun PDF ouvert. Les verdicts reposent sur des résumés, des pages HTML partielles et les lectures déjà au carnet.
- Environ quinze requêtes web, en anglais. Ni MathSciNet, ni zbMATH, ni index de citations : les travaux qui citent BHR n'ont pas été recensés.
- La proposition 1.3.4 de Scheinerman et Ullman est connue par une citation (Loeb et West 2016). La dualité « κ = 1/τ* » est de mémoire.
- « Non retrouvé » ne veut pas dire « nouveau ». La formule exacte pour OU est probablement dans des notes de cours.
- Je ne vérifie pas les preuves du cycle, seulement leur antériorité.
- Modèle de la même famille que les auteurs des fiches.

## Sources

- Ditor 1984, *Discrete Math.* 48(1), p. 47-59 `[notice par Notaro 2025]`.
- Notaro 2025, arXiv:2505.00414v2 `[HTML lu en partie : définition 8, lemme 9, bibliographie]`.
- Scheinerman et Ullman 1997, *Fractional Graph Theory* `[non lu ; prop. 1.3.4 par Loeb et West 2016]`.
- Loeb et West 2016, arXiv:1609.01612 `[HTML lu en partie, § 2]`.
- Ben-David, Blais, Göös et Maystre 2022, arXiv:2208.12896 `[HTML lu en partie, § 1 et 2]`.
- Blais et Brody 2019, arXiv:1908.01020 `[HTML lu en partie]`.
- Buhrman et de Wolf 2002, doi:10.1016/S0304-3975(01)00144-X `[notice]`.
- Yao 1977 ; théorème minimax de von Neumann, BIB-06683 `[non rouverts]`.
- Fortnow et Sipser 1988 `[lu par le carnet]` ; Chang et coauteurs 1994 `[notice]`.
- Bellare et Goldwasser 1994, doi:10.1137/S0097539792228289 `[notice]`.
- Ambainis, Gilyén, Jeffery et Kokainis 2020, arXiv:1903.07493 `[notice]`.
- Bloniarz, Hunt et Rosenkrantz 1984 `[lu par le carnet]` ; Hunt, Rosenkrantz et Bloniarz 1987 `[notice]` ; Reith 2003b `[notice]`.
- Aaronson et Wigderson 2009 `[lu par le carnet]` ; Juma, Kabanets, Rackoff et Shpilka 2009 `[résumé]`.
- Grigoriev et Podolskii 2020, arXiv:1706.00080 `[HTML lu en partie, § 1, 2, 4, 5]`.
- Choi, Ghandehari et Pham 2020 ; Couceiro et Marichal 2010 ; Goodstein 1967 ; Birkhoff 1967 `[par le carnet]`.
- Goldreich et Levin 1989 ; Kushilevitz et Mansour 1993 `[par le carnet]`.
- Lund, Fortnow, Karloff et Nisan 1992 `[non rouvert]`.
- Notes de cours de Blais, Waterloo, hiver 2025, leçons 4 et 8 `[pages lues]`.
- CSV d'attente : `memoire/bibliographie-a-integrer/2026-12-15-cyc97-litterature.csv`.
