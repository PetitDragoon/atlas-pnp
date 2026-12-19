# Contre-audit de CYC-0048

Avis communiqué par l’utilisateur le 28 novembre 2026. Le corps ci-dessous reproduit son compte rendu. Les calculs complémentaires de la direction figurent dans la [fiche de vérification](../../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md).

### Verdict

La démonstration tient : je n'ai trouvé aucune erreur, et tous ses tableaux et constantes sortent à l'identique de mes propres calculs. Sa portée pour C-238 est en revanche très faible. La borne de population ne couvre qu'un secteur défini par ses monômes, le reste des sources n'est pas majoré, et les gains chiffrés à 49 sont inférieurs à 1,5·10⁻²⁷ pour une fenêtre de 0,0043.

J'ai arrêté ce verdict avant de lire le bilan, la critique, la réponse du rédacteur et l'audit. Leur lecture ne l'a pas changé : ils disent la même chose sur la validité et laissent eux aussi C-238 ouverte. J'ajoute plus bas deux remarques qu'ils ne font pas.

### Ce que j'ai refait moi-même

- **Coûts à quatre entrées.** Mon énumérateur redonne 6, 64, 456, 2 474, 10 624, 24 184, 25 008 et 2 720, avec un témoin à sept portes pour chacune des 2 720 dernières tables.
- **Tableau du §3.** Les six lignes sortent à l'identique, ainsi que les profils de h=23, 27 et 111. Les sommes valent 8 432, 7 120 et 1 312 sources, puis 664, 448, 328 et 304.
- **Panel du cycle 43.** Je retrouve 108, 120, 8 et 18 types, les capacités 4 236 et 2 442 et le solde 2 116 du centre c₁.
- **Entiers du §5.** e*₃₀ est exact, les quatre comparaisons sont vraies, λ ≤ 1,4708·10⁻³⁰ et la marge vaut 0,00052939581…
- **Contrôle à quatre entrées du bilan.** Je retrouve 10 496, 17 600, 10 928, 12 944, puis 1 440 et 9 776 après découpage.

J'ai vérifié à la main les identités du §1, le double comptage (1), le codage par cliques, la majoration du volume, l'appartenance du panel à R et les formules (2) à (6).

### L'étape la plus fragile

C'est l'égalité s(F_b) = 43 + s(J_b) du §3 : tout le contenu numérique à 49 en dépend, et elle doit résister au partage dans un DAG. Je l'ai testée sur cinq entrées, par énumération exhaustive jusqu'à quatre portes.

- Greffe d'une variable fraîche par XOR : coût +1 dans les 2 990 cas vérifiables, aucun contre-exemple ailleurs.
- Remplacement du sélecteur par un produit de deux variables : coût +1 dans les 2 766 cas vérifiables.
- L'égalité échoue dès que le noyau n'a qu'une variable (NON w devient NON(y₁y₂), coût 1 des deux côtés). L'hypothèse « multivariée » de la preuve est donc nécessaire, et elle est bien vérifiée pour tous les J_b du panel.

Les autres lemmes passent aussi leurs tests : appariements par force brute (3 000 cas), critère de dérivée et comptage des triples (6 000 formes aléatoires à huit variables), borne des cliques (622 862 hypergraphes sur six points), produit de clauses OU à dix variables.

### Ce que le 48 ajoute au 43

| Apport                                               | Population                                                            | Longueurs                       | Mon contrôle               |
| ---------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------- | -------------------------- |
| Prix minimal W et ordre \|C\| ≤ W ≤ T ≤ K (C-349)    | Tout masque de sources                                                | Toutes                          | Démontré et testé          |
| Secteur H_d ≤ 6d²/[n(n−1)] de la population (C-350)  | Dérivée triple constante, deux grands monômes dans le bloc des pivots | Toutes ; 1/392 à 49, 1/442 à 52 | Démontré et testé          |
| Dérivée constante ≤ 1−β³+o(1) (C-355)                | Toutes les sources de R                                               | Grandes longueurs seulement     | Démontré ; rien à 49 ni 52 |
| Nouveau panel : centre +304λ, rayon −664λ (C-351)    | 64 types à 14 variables extérieures                                   | 49 uniquement                   | Recalculé                  |
| W < K réfuté par h=23 (C-352)                        | Classe réelle de 188 sources                                          | 49                              | Recalculé : C=W=T=K=208    |
| V ≤ Catalan_M·16^M·(n+M+2)^{M+1} (C-356)             | Boule entière                                                         | Toutes                          | Démontré ; 2⁻³⁰³ à 49      |
| Décomposition Z = c + P_D + Z_H + Z_U (C-353)        | Fortes restantes                                                      | Toutes ; constantes à 49        | Démontré ; seuil recalculé |
| Dérivée non constante mais presque constante (C-354) | Une fonction par longueur                                             | 49 et grandes longueurs         | Démontré et testé          |

Par rapport à l'intervalle du 43, seules deux choses bougent : la borne basse monte de 968λ et la haute descend de 360λ. Le reste est fait d'outils, de reformulations et de témoins.

### Deux remarques absentes des avis déposés

1. **Réserver 1/392 durcit la condition à 49.** 1/392 vaut 0,00255, soit 59 % de la fenêtre 0,00432. Sans isoler le secteur H, la condition suffisante serait |P_D+Z_H+Z_U| ≤ 0,00308. Avec la réserve, elle devient |P_D+Z_U| ≤ 0,000529, près de six fois plus étroite. Le plafond 1/392 est un plafond de masse sur un secteur dont la masse réelle est inconnue. Il ne faut pas lire 0,000529 comme un progrès sur le budget.
2. **La borne 1−β³ converge lentement.** D'après mon calcul, elle ne devient non triviale qu'à partir de n=107 pour β=1/4 et c=1, et de n=334 pour β=0,1. À n=107 elle retire 0,5 % de la masse, et jamais plus de 1,6 %.

### Ce qu'un chercheur peut en déduire pour C-238

- **Aucune borne.** P_D (pivots répartis ou une fictive) et Z_U (pivots réunis hors secteur) ne sont pas majorés. C-238 reste une conjecture.
- **Une porte suffisante.** Il suffirait d'établir |c+P_D+Z_U| ≤ η − Π(H) − r − 1/p! à des longueurs arbitrairement grandes, avec le forfait η pour les faibles. Rien ne montre que cette somme est petite.
- **Deux voies fermées.** Un facteur uniforme inférieur à un entre prix et capacité est exclu par une classe réelle. Le comptage de triples par fonction ne s'étend pas aux dérivées presque constantes.
- **Rien ne se transporte du repère.** Le panel n'existe qu'à 49. Aux grandes longueurs, le centre ne contient que les familles à solde nul du 43.
- **Le damier saturé n'est pas un obstacle réel.** Ses étiquettes de coût sont postulées, ce que la preuve dit elle-même.

C-238 n'est qu'un des six passages vers C-208 ; rien n'en découle pour P contre NP.

### Ce que je reprends du dépôt sans l'avoir refait

- Les plafonds 424θ ≤ 0,000001661666 et f ≤ 19/9212, contrôlés lors de mon contre-audit des cycles 39 et 41, pas cette fois.
- Les douze incidences du grand bloc du 43 §3. J'ai seulement relu l'argument d'involution qui donne le solde nul.
- Le théorème 1 de Keevash, cité de mémoire sans ouvrir l'article.
- Le rejeu du programme d'expérience. Il compile un énumérateur C++, donc écrit des fichiers ; je ne l'ai pas lancé. Son relevé déposé concorde avec mes chiffres.

Je n'ai pas lu les explorations, la confrontation ni la formalisation. La démonstration sur disque est identique au dépôt gelé (empreinte aa0ddf7bce34…). Aucun fichier du projet n'a été créé ni modifié, et aucun auteur n'a été contacté.
