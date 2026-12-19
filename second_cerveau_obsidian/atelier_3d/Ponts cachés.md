# Ponts cachés — Top 20

*Généré par `pipeline/assembler.py`. Deux notes très proches par le sens (plongements `bge-m3`), sans lien direct ni voisin commun hors hubs, de sources différentes. Chaque phrase a été écrite après lecture des deux notes : c'est une hypothèse de lien, pas un fait.*

Score de surprise = (z de la similarité + 10 × similarité corrigée de la généralité des notes) × 1,2 si les familles diffèrent × 1,4 si les piliers diffèrent. Détails dans `references/explorer.md` de la skill.

## 1. Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection ↔ 45ck/p-np-research — Ce que la structure d’une formule permet de résoudre

- **A** : `3 - Veille OpenAI Math/openai-math-378.md` (3 - Veille OpenAI Math)
- **B** : `4 - Dépôts extérieurs/45ck-p-np-research.md` (4 - Dépôts extérieurs)
- **Scores** : similarité 0.767 · surprise 3.43 · verdict à la lecture : fort

Les deux notes semblent décrire la même limite : remplacer un bloc par sa relation de bord conserve la satisfaisabilité mais perd les multiplicités, que le produit des comptes par mot de ports rétablit.

*Usage* : Éprouver les îlots H471 avec la table pondérée de CYC-0038 ; relie les dépôts extérieurs, la famille 378 et les fiches 19 et 62.

## 2. Ce que pequalnp.com apporte à nos travaux sur les circuits, les coupures et les parités ↔ Famille 112 · Dépasser l’exposant en racine carrée pour les circuits OU–ET–OU

- **A** : `2 - Constatations du laboratoire/2026-11-28-pequalnp-circuits-coupures-et-parites.md` (2 - Constatations du laboratoire)
- **B** : `3 - Veille OpenAI Math/openai-math-112.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.764 · surprise 3.32 · verdict à la lecture : fort

Les deux notes semblent isoler le même obstacle de transfert vers Gap-MCSP, le XOR à une seule porte, et la même limite des CNF étroites pour représenter une relation projetée, avec ou sans variables auxiliaires.

*Usage* : Consigner un obstacle commun pour CYC-0005, 0009 et 0027 ; rapprocher le bord gardé de CYC-0008 du seuil d’auxiliaires d’Open Goat.

## 3. Famille 131 · Tirer un graphe au hasard en conservant ses degrés ↔ Famille 181 · Partager les arêtes en cycles pour orienter la glace

- **A** : `3 - Veille OpenAI Math/openai-math-131.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-181.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.805 · surprise 3.05 · verdict à la lecture : fort

Les deux notes semblent complémentaires : 131 tire des états de glace par inversions de carrés et reste bloquée en période quatre ; 181 garantit une partition en cycles retournables indépendamment.

*Usage* : Relier l’échantillonnage de CYC-0020 aux témoins de CYC-0016 : essayer les cycles d’une partition comme mouvements quand les carrés manquent.

## 4. Deux lampes à fixer, deux voisines à retenir ↔ Retrouver le compteur quand plusieurs fils servent au décor

- **A** : `2 - Constatations du laboratoire/2026-11-28-deux-voisins-apres-coupure.md` (2 - Constatations du laboratoire)
- **B** : `2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.812 · surprise 3.04 · verdict à la lecture : fort

Les deux notes semblent appliquer la même élimination par tables à témoin : une lampe à deux voisines d’un côté, un bloc d’au plus six fils intérieurs et quatre ports de l’autre.

*Usage* : Relier le solveur par quotas au détecteur de compteur : résumer un bloc à quatre ports avant l’élimination à deux voisines.

## 5. Famille 202 · Compter les représentations d’un groupe à partir de ses sous-groupes ↔ Famille 244 · Le principe de partition et le choix d’un représentant

- **A** : `3 - Veille OpenAI Math/openai-math-202.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-244.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.806 · surprise 2.99 · verdict à la lecture : fort

Les deux notes semblent attaquer le même décompte des mots violant une clause, l’une par une involution qui annule des termes signés, l’autre par des morceaux disjoints sans signe.

*Usage* : Confronter les deux méthodes sur le banc à seize lampes de CYC-0035 ; le lien touche aussi le comptage de CYC-0037.

## 6. Retrouver les 19 clauses après avoir changé leur décor ↔ Retrouver le compteur quand plusieurs fils servent au décor

- **A** : `1 - Fiches de fond/45-reperer-le-bloc-cache.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.822 · surprise 5.69 · verdict à la lecture : evident

Les deux notes semblent être deux étapes du même repérage du compteur de parité gardée : par ses portes dans un décor irrégulier, puis quand deux fils intérieurs alimentent aussi le décor.

*Usage* : Compléter la filiation de la fiche 45 vers le complément de CYC-0014, qui lève l’hypothèse de fils intérieurs privés.

## 7. Le compteur recâblé échappe au repérage ↔ Retrouver le compteur quand plusieurs fils servent au décor

- **A** : `1 - Fiches de fond/46-recabler-le-compteur-de-parite.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-plusieurs-fils-du-compteur.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.805 · surprise 5.18 · verdict à la lecture : evident

Les deux notes semblent être deux étapes du même repérage : un échange de deux fils qui cache le compteur au sélecteur, puis un détecteur par ports et tables de prises qui le retrouve même quand deux fils servent au décor.

*Usage* : Compléter la filiation 46 → 47/49 → fils multiples ; le Manque de 46 (essayer plusieurs orientations d’un XOR) est traité dans la même lignée.

## 8. Famille 092 · Combien de copies d’un corps convexe faut-il pour couvrir l’espace ? ↔ Famille 329 · Combien de copies d’un cube faut-il pour recouvrir un corps convexe ?

- **A** : `3 - Veille OpenAI Math/openai-math-092.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-329.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.880 · surprise 5.07 · verdict à la lecture : evident

Les deux notes semblent décrire le même objet géométrique, le nombre de translatés nécessaires pour recouvrir un corps convexe, l’une par une densité optimale, l’autre par l’échec d’une dualité d’entropie.

*Usage* : Regrouper les familles 092 et 329 sous un thème de recouvrement ; aucun rapprochement entre leurs cycles ne ressort.

## 9. Retrouver les 19 clauses après avoir changé leur décor ↔ Quand un fil intérieur du compteur sert aussi au décor

- **A** : `1 - Fiches de fond/45-reperer-le-bloc-cache.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-un-fil-du-compteur-sert-au-decor.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.791 · surprise 4.52 · verdict à la lecture : evident

Les deux notes semblent éprouver la même hypothèse d’isolement du compteur : la fiche 45 la suppose pour repérer le bloc, l’autre montre qu’oublier un fil partagé admet un réglage impossible.

*Usage* : Rattacher la limite annoncée en fiche 45 à l’expérience à une liaison ; relie les fiches 44 à 47 au complément de CYC-0014.

## 10. Famille 011 · Les facteurs premiers du voisin inférieur d’un nombre premier ↔ Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs

- **A** : `3 - Veille OpenAI Math/openai-math-011.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-012.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.858 · surprise 4.41 · verdict à la lecture : evident

Les deux notes semblent étudier la même friabilité d’entiers voisins, gouvernée par la loi de Dickman, et conclure pareillement qu’une fréquence limite ne décide rien sur une formule donnée.

*Usage* : Regrouper 011 et 012 sous un thème de lois limites arithmétiques ; aucun usage direct pour les cycles 17, 18 ou 22.

## 11. Famille 166 · Combien de distances différentes impose un ensemble de points ? ↔ Famille 167 · Distances distinctes depuis un point et paires à distance un

- **A** : `3 - Veille OpenAI Math/openai-math-166.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-167.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.859 · surprise 4.35 · verdict à la lecture : evident

Les deux notes semblent tirer du même problème de distances deux contrôles voisins : lire les paires de même longueur comme des collisions, avec une minoration inutilisable d’un côté, une convention de tirage de l’autre.

*Usage* : Réunir les deux lectures des collisions de CYC-0017 issues des distances ; simple vérification, sans borne aux grandes tailles.

## 12. Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs ↔ Famille 021 · Combien d’entiers consécutifs peuvent tous partager un facteur avec un même nombre ?

- **A** : `3 - Veille OpenAI Math/openai-math-012.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-021.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.854 · surprise 4.32 · verdict à la lecture : evident

Les deux notes semblent opposer la même indépendance arithmétique entre premiers distincts aux dépendances imposées par un câblage, où marges et intersections par paires laissent indécise l’existence d’un témoin.

*Usage* : Lien surtout thématique ; au mieux, rapprocher les témoins de CYC-0018 et de CYC-0032 sur l’insuffisance des statistiques d’ordre bas.

## 13. Détecter une parité avant la fusion et comprendre un refus ↔ Deux clauses impliquées éprouvent la reconnaissance de la parité

- **A** : `1 - Fiches de fond/39-detection-parite-masquee.md` (1 - Fiches de fond)
- **B** : `2 - Constatations du laboratoire/2026-11-28-parite-deux-clauses-impliquees.md` (2 - Constatations du laboratoire)
- **Scores** : similarité 0.784 · surprise 4.30 · verdict à la lecture : evident

Les deux notes semblent constater la même fragilité : une parité reconnue à la forme de ses clauses disparaît sous une réécriture qui garde toutes les solutions, copies forcées égales d’un côté, conséquence logique ajoutée de l’autre.

*Usage* : Regrouper les deux témoins de fragilité sous un même critère d’invariance sémantique ; [Inférence] la coNP-difficulté établie dans 39 sur un bord de deux noms borne ce qu’on peut attendre d’un tel critère hors des petits blocs.

## 14. Famille 157 · Colorations de graphes, mineurs de clique et certificats par flot ↔ Famille 184 · Colorier un graphe qui exclut un sous-graphe fixé

- **A** : `3 - Veille OpenAI Math/openai-math-157.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-184.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.856 · surprise 4.08 · verdict à la lecture : evident

Les deux notes semblent certifier la même étape du cycle 37, le couplage entre clauses et blocs, par deux voies : des chemins disjoints qui redonnent Hall, un retrait glouton qui s’arrête sur un K4.

*Usage* : Comparer les deux certificats du couplage de CYC-0037 et rappeler qu’aucun ne compte les modèles du cercle.

## 15. Famille 221 · La formule de Mézard–Parisi pour les verres de spins dilués ↔ Famille 234 · La pression d’un verre de spins et le coût d’une correction de bits

- **A** : `3 - Veille OpenAI Math/openai-math-221.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-234.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.847 · surprise 4.00 · verdict à la lecture : evident

Les deux notes semblent partager le cadre des verres de spins et un usage de comptage, mais par deux identités distinctes : développement en moments de signes, correction réversible par masque.

*Usage* : Lien de classement entre les familles 221 et 234 ; aucun mécanisme commun entre CYC-0032 et CYC-0037 ne ressort.

## 16. Famille 198 · Des résolutions finies de longueur non bornée sur une même algèbre ↔ Famille 199 · Les contre-exemples d’Auslander–Reiten et de Tachikawa

- **A** : `3 - Veille OpenAI Math/openai-math-198.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-199.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.844 · surprise 3.96 · verdict à la lecture : evident

Les deux notes semblent partager seulement le cadre, des modules sur une algèbre de dimension finie testés par extensions ou résolutions ; leurs mécanismes passés au laboratoire n’ont rien en commun.

*Usage* : Regrouper 198 et 199 sous un thème d’algèbre homologique ; aucun rapprochement entre CYC-0040 et CYC-0013 ne ressort.

## 17. Famille 151 · Une dynamique d’entropie nulle qui double une classe d’homologie ↔ Famille 152 · Une dynamique d’entropie nulle sans modèle lisse à volume positif

- **A** : `3 - Veille OpenAI Math/openai-math-151.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-152.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.833 · surprise 3.95 · verdict à la lecture : evident

Les deux notes semblent partager seulement leur objet, des systèmes d’entropie nulle construits par blocs ; l’une borne le nombre d’étapes productives d’une file de propagation, l’autre l’erreur d’une moyenne de vecteurs de probabilité.

*Usage* : Regrouper 151 et 152 sous un thème d’entropie nulle ; aucun usage commun de laboratoire ne ressort.

## 18. Famille 217 · À basse température, de combien fluctue l’énergie libre d’un verre de spins ? ↔ Famille 227 · Combien de temps un verre de spins garde-t-il la mémoire de son départ ?

- **A** : `3 - Veille OpenAI Math/openai-math-217.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-227.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.844 · surprise 3.93 · verdict à la lecture : evident

Les deux notes semblent éclairer le même écart du cycle 17 : 217 l’écrit comme une somme de variances de fréquences, 227 calcule la collision par translation à temps fini et son témoin extrême.

*Usage* : Associer l’identité de centrage de 217 au calcul à temps fini de 227 pour chiffrer l’écart entre les deux tirages de CYC-0017.

## 19. Famille 363 · Deux évolutions d’un même gaz respectent les lois de conservation ↔ Famille 364 · Du gaz de Boltzmann au regroupement des violations de clauses

- **A** : `3 - Veille OpenAI Math/openai-math-363.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-364.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.830 · surprise 3.92 · verdict à la lecture : evident

Les deux notes semblent tirer du même gaz deux calculs sans lien : un bilan de masse qui ne garde que les flèches du bord, un regroupement de graphes par arbre qui simplifie quatre clauses à deux lampes communes.

*Usage* : Regrouper 363 et 364 sous un thème cinétique ; aucun usage commun de laboratoire ne ressort.

## 20. Famille 234 · La pression d’un verre de spins et le coût d’une correction de bits ↔ Famille 281 · Approcher l’énergie optimale d’un verre de spins quand la taille tend d’abord vers l’infini

- **A** : `3 - Veille OpenAI Math/openai-math-234.md` (3 - Veille OpenAI Math)
- **B** : `3 - Veille OpenAI Math/openai-math-281.md` (3 - Veille OpenAI Math)
- **Scores** : similarité 0.841 · surprise 3.87 · verdict à la lecture : evident

Les deux notes semblent tester la même fonction de partition sur les deux lampes : avec un poids fixe le signal disparaît, avec un poids proportionnel au nombre d’états une estimation à facteur deux décide.

*Usage* : Réunir les deux calculs en une consigne pour CYC-0018 : le poids du double allumage doit croître avec le nombre d’états.
