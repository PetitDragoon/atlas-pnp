# Ponts cachés — Top 20

*Généré par `pipeline/assembler.py`. Deux notes très proches par le sens (plongements `bge-m3`), sans lien direct ni voisin commun hors hubs, de sources différentes. Chaque phrase a été écrite après lecture des deux notes : c'est une hypothèse de lien, pas un fait.*

Score de surprise = (z de la similarité + 10 × similarité corrigée de la généralité des notes) × 1,2 si les familles diffèrent × 1,4 si les piliers diffèrent. Détails dans `references/explorer.md` de la skill.

## 1. Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection ↔ 45ck/p-np-research — Ce que la structure d’une formule permet de résoudre

- **A** : `3 - Veille OpenAI Math/openai-math-378.md` (3 - Veille OpenAI Math)
- **B** : `4 - Dépôts extérieurs/45ck-p-np-research.md` (4 - Dépôts extérieurs)
- **Scores** : similarité 0.763 · surprise 3.98 · verdict à la lecture : fort

Les deux notes semblent décrire la même limite : remplacer un bloc par sa relation de bord conserve la satisfaisabilité mais perd les multiplicités, que le produit des comptes par mot de ports rétablit.

*Usage* : Éprouver les îlots H471 avec la table pondérée de CYC-0038 ; relie les dépôts extérieurs, la famille 378 et les fiches 19 et 62.

## 2. Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités ↔ Famille 112 · Dépasser l’exposant en racine carrée pour les circuits OU–ET–OU

- **A** : `2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites.md` (2 - Constatations du laboratoire)
- **B** : `3 - Veille OpenAI Math/openai-math-112.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.760 · surprise 3.81 · verdict à la lecture : fort

Les deux notes semblent isoler le même obstacle de transfert vers Gap-MCSP, le XOR à une seule porte, et la même limite des CNF étroites pour représenter une relation projetée, avec ou sans variables auxiliaires.

*Usage* : Consigner un obstacle commun pour CYC-0005, 0009 et 0027 ; rapprocher le bord gardé de CYC-0008 du seuil d’auxiliaires d’Open Goat.

## 3. Deux lampes à fixer, deux voisines à retenir ↔ Retrouver le compteur quand plusieurs fils servent au décor

- **A** : `2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure.md` (2 - Constatations du laboratoire)
- **B** : `2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.809 · surprise 3.40 · verdict à la lecture : fort

Les deux notes semblent appliquer la même élimination par tables à témoin : une lampe à deux voisines d’un côté, un bloc d’au plus six fils intérieurs et quatre ports de l’autre.

*Usage* : Relier le solveur par quotas au détecteur de compteur : résumer un bloc à quatre ports avant l’élimination à deux voisines.

## 4. Famille 131 · Tirer un graphe au hasard en conservant ses degrés ↔ Famille 181 · Partager les arêtes en cycles pour orienter la glace

- **A** : `3 - Veille OpenAI Math/openai-math-131.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-181.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.794 · surprise 3.22 · verdict à la lecture : fort

Les deux notes semblent complémentaires : 131 tire des états de glace par inversions de carrés et reste bloquée en période quatre ; 181 garantit une partition en cycles retournables indépendamment.

*Usage* : Relier l’échantillonnage de CYC-0020 aux témoins de CYC-0016 : essayer les cycles d’une partition comme mouvements quand les carrés manquent.

## 5. Famille 202 · Compter les représentations d’un groupe à partir de ses sous-groupes ↔ Famille 244 · Le principe de partition et le choix d’un représentant

- **A** : `3 - Veille OpenAI Math/openai-math-202.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-244.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.795 · surprise 3.18 · verdict à la lecture : fort

Les deux notes semblent attaquer le même décompte des mots violant une clause, l’une par une involution qui annule des termes signés, l’autre par des morceaux disjoints sans signe.

*Usage* : Confronter les deux méthodes sur le banc à seize lampes de CYC-0035 ; le lien touche aussi le comptage de CYC-0037.

## 6. Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ? ↔ Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?

- **A** : `3 - Veille OpenAI Math/openai-math-092.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-329.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.856 · surprise 4.84 · verdict à la lecture : evident

Les deux notes semblent décrire le même objet géométrique, le nombre de translatés nécessaires pour recouvrir un corps convexe, l’une par une densité optimale, l’autre par l’échec d’une dualité d’entropie.

*Usage* : Regrouper les familles 092 et 329 sous un thème de recouvrement ; aucun rapprochement entre leurs cycles ne ressort.

## 7. Famille 033 · Sous-additivité d’Iitaka, variation des fibres et additivité logarithmique ↔ Famille 034 · Abondance logarithmique et fibrations d’Iitaka sur les espaces kählériens compacts

- **A** : `3 - Veille OpenAI Math/openai-math-033.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-034.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.842 · surprise 4.53 · verdict à la lecture : evident

Les deux notes semblent s’enchaîner : 033 énonce la sous-additivité logarithmique d’Iitaka, 034 en fait l’hypothèse de son abondance kählérienne, et chacune bute sur les effectifs exacts des fibres booléennes.

*Usage* : Noter la dépendance de 034 envers 033 ; côté projet, rapprocher leurs deux tests de fibres, cycle 2 et CYC-0037.

## 8. Retrouver les 19 clauses après avoir changé leur décor ↔ Retrouver le compteur quand plusieurs fils servent au décor

- **A** : `1 - Fiches de fond/45-reperer-le-bloc-cache.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.772 · surprise 4.38 · verdict à la lecture : evident

Les deux notes semblent être deux étapes du même repérage du compteur de parité gardée : par ses portes dans un décor irrégulier, puis quand deux fils intérieurs alimentent aussi le décor.

*Usage* : Compléter la filiation de la fiche 45 vers le complément de CYC-0014, qui lève l’hypothèse de fils intérieurs privés.

## 9. Famille 001 · Rationalité de Milne et spécialisation algébrique des classes de Hodge ↔ Famille 032 · La conjecture de Hodge rationnelle pour les variétés abéliennes à multiplication complexe

- **A** : `3 - Veille OpenAI Math/openai-math-001.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-032.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.833 · surprise 4.33 · verdict à la lecture : evident

Les deux notes semblent liées par une dépendance directe : la rationalité de Milne invoque le théorème de Hodge pour les variétés à multiplication complexe, et chacune échoue au même test de coïncidence des lampes.

*Usage* : Tracer la dépendance de 001 envers 032 et mutualiser le test de CYC-0018 ; aucun appui P/NP n’en ressort.

## 10. Famille 157 · Colorations de graphes, mineurs de clique et certificats par flot ↔ Famille 184 · Colorier un graphe qui exclut un sous-graphe fixé

- **A** : `3 - Veille OpenAI Math/openai-math-157.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-184.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.849 · surprise 4.26 · verdict à la lecture : evident

Les deux notes semblent certifier la même étape du cycle 37, le couplage entre clauses et blocs, par deux voies : des chemins disjoints qui redonnent Hall, un retrait glouton qui s’arrête sur un K4.

*Usage* : Comparer les deux certificats du couplage de CYC-0037 et rappeler qu’aucun ne compte les modèles du cercle.

## 11. Retrouver les 19 clauses après avoir changé leur décor ↔ Quand un fil intérieur du compteur sert aussi au décor

- **A** : `1 - Fiches de fond/45-reperer-le-bloc-cache.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-un-fil-du-compteur-sert-au-decor.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.764 · surprise 4.24 · verdict à la lecture : evident

Les deux notes semblent éprouver la même hypothèse d’isolement du compteur : la fiche 45 la suppose pour repérer le bloc, l’autre montre qu’oublier un fil partagé admet un réglage impossible.

*Usage* : Rattacher la limite annoncée en fiche 45 à l’expérience à une liaison ; relie les fiches 44 à 47 au complément de CYC-0014.

## 12. Reconnaître une parité calculée par plusieurs portes ↔ Famille 274 · Pourquoi la parité échappe aux circuits quantiques de profondeur constante

- **A** : `1 - Fiches de fond/49-parite-par-groupes-de-portes.md` (1 - Fiches de fond)
- **B** : `3 - Veille OpenAI Math/openai-math-274.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.762 · surprise 4.09 · verdict à la lecture : evident

Les deux notes semblent parler de la même parité vue par deux modèles : reconnue dans des clauses par groupes de portes, ou hors d’atteinte des circuits quantiques de profondeur constante.

*Usage* : Ajouter le lien manquant de 274 vers la fiche 49 ; la borne QAC⁰ ne renforce pas le détecteur de clauses.

## 13. Famille 166 · Combien de distances différentes impose un ensemble de points ? ↔ Famille 167 · Distances distinctes depuis un point et paires à distance un

- **A** : `3 - Veille OpenAI Math/openai-math-166.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-167.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.832 · surprise 4.04 · verdict à la lecture : evident

Les deux notes semblent tirer du même problème de distances deux contrôles voisins : lire les paires de même longueur comme des collisions, avec une minoration inutilisable d’un côté, une convention de tirage de l’autre.

*Usage* : Réunir les deux lectures des collisions de CYC-0017 issues des distances ; simple vérification, sans borne aux grandes tailles.

## 14. Famille 011 · Les facteurs premiers du voisin inférieur d’un nombre premier ↔ Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs

- **A** : `3 - Veille OpenAI Math/openai-math-011.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-012.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.820 · surprise 4.01 · verdict à la lecture : evident

Les deux notes semblent étudier la même friabilité d’entiers voisins, gouvernée par la loi de Dickman, et conclure pareillement qu’une fréquence limite ne décide rien sur une formule donnée.

*Usage* : Regrouper 011 et 012 sous un thème de lois limites arithmétiques ; aucun usage direct pour les cycles 17, 18 ou 22.

## 15. Famille 217 · À basse température, de combien fluctue l’énergie libre d’un verre de spins ? ↔ Famille 227 · Combien de temps un verre de spins garde-t-il la mémoire de son départ ?

- **A** : `3 - Veille OpenAI Math/openai-math-217.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-227.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.829 · surprise 4.00 · verdict à la lecture : evident

Les deux notes semblent éclairer le même écart du cycle 17 : 217 l’écrit comme une somme de variances de fréquences, 227 calcule la collision par translation à temps fini et son témoin extrême.

*Usage* : Associer l’identité de centrage de 217 au calcul à temps fini de 227 pour chiffrer l’écart entre les deux tirages de CYC-0017.

## 16. Famille 035 · Quand un diviseur sur une variété de dimension trois définit une application vers une courbe ↔ Famille 036 · Semi-amplitude numérique et modèles minimaux généralisés

- **A** : `3 - Veille OpenAI Math/openai-math-035.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-036.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.817 · surprise 3.78 · verdict à la lecture : evident

Les deux notes semblent poser la même question, quand la positivité d’un diviseur adjoint donne des sections, et constater qu’un prédicat toujours vrai ou une classe d’équivalence efface l’état 11 cherché.

*Usage* : Réunir les deux leçons pour CYC-0018 : un invariant utile doit distinguer deux montages de mêmes marges.

## 17. Famille 036 · Semi-amplitude numérique et modèles minimaux généralisés ↔ Famille 056 · Quand les transformations d’une variété de dimension quatre s’arrêtent

- **A** : `3 - Veille OpenAI Math/openai-math-036.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-056.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.821 · surprise 3.77 · verdict à la lecture : evident

Les deux notes semblent partager le même objet, l’existence et la terminaison d’un programme des modèles minimaux, et le même constat : aucune borne en bits sur le nombre ou le coût des étapes.

*Usage* : Regrouper 036 et 056 sous un thème de modèles minimaux ; aucun usage pour les cycles 18 et 29 ne ressort.

## 18. Famille 071 · Arrondir les trous d’un domaine et borner un reste de collisions ↔ Famille 079 · Lissage local des ondes et comptage des collisions

- **A** : `3 - Veille OpenAI Math/openai-math-071.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-079.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.822 · surprise 3.76 · verdict à la lecture : evident

Les deux notes semblent fournir deux contrôles du même second moment des collisions du cycle 17 : un encadrement par histogramme partiel, et une lecture par signes aléatoires qui annule les termes croisés.

*Usage* : Relier 079 à la fiche 52 comme l’est déjà 071 ; combiner les deux contrôles reste à tester aux grandes tailles.

## 19. Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs ↔ Famille 021 · Combien d’entiers consécutifs peuvent tous partager un facteur avec un même nombre ?

- **A** : `3 - Veille OpenAI Math/openai-math-012.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-021.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.801 · surprise 3.59 · verdict à la lecture : evident

Les deux notes semblent opposer la même indépendance arithmétique entre premiers distincts aux dépendances imposées par un câblage, où marges et intersections par paires laissent indécise l’existence d’un témoin.

*Usage* : Lien surtout thématique ; au mieux, rapprocher les témoins de CYC-0018 et de CYC-0032 sur l’insuffisance des statistiques d’ordre bas.

## 20. Famille 312 · Ajouter une cellule sans changer le type d’homotopie ↔ Famille 317 · Recoller des catégories en conservant leur type d’homotopie

- **A** : `3 - Veille OpenAI Math/openai-math-312.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-317.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.799 · surprise 3.58 · verdict à la lecture : evident

Les deux notes semblent lire le retrait par autarcie privée comme un relèvement à bord fixé, par bijection sur les composantes pour l’une, par rétraction vers un représentant pour l’autre.

*Usage* : Regrouper les deux appuis de CYC-0019, quasi-doublons ; tous deux séparent conservation du support et conservation des multiplicités.
