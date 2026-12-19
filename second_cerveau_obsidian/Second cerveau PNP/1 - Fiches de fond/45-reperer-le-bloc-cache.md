---
aliases:
  - "Retrouver les 19 clauses après avoir changé leur décor"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/45-reperer-le-bloc-cache.md"
---

# Retrouver les 19 clauses après avoir changé leur décor

Statut — Expérience finie de suivi du témoin de CYC-0013  
Relevé — 2026-11-28  
Mots-clés — SAT, bloc caché, parité gardée, portes logiques, décor irrégulier, test à l’aveugle  
Concepts — verification, coupure, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment retrouver les clauses d’un compteur quand elles sont mélangées à d’autres clauses qui contiennent des portes semblables ?** On cherche les deux étages du câblage connu et leur garde. Les occurrences des variables dans le reste de la formule donnent les fils partagés. Sur les vingt-quatre décors irréguliers testés, la vérification retrouve exactement les clauses plantées.

**Comment repérer dans une 3-CNF mélangée les clauses d’un compteur à parité gardée ?** Le sélecteur reconnaît de petites portes OU et ET, deux étages successifs de parité et leur garde. Il déduit le bord des occurrences dans le reste de la formule, puis fait vérifier la relation projetée.

**Quel changement de décor départage le repérage par degrés et le repérage par portes ?** Sur 24 montages irréguliers qui incluent des portes leurres, la méthode par degrés ne retrouve aucun des blocs de 19 clauses. La méthode par portes retrouve les 24, sans bloc annoncé sur les décors seuls.

## En mots simples

Les clauses du compteur sont mélangées à celles qui l’entourent. Certaines des portes voisines ressemblent à celles du compteur. On cherche deux étages reliés de la façon prévue, puis on regarde quels fils servent aussi à l’extérieur. La vérification des choix possibles sur ces fils confirme les clauses retrouvées. Sur les décors essayés, les portes isolées qui servent de leurres ne produisent aucune fausse détection.

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Chercher des groupes de clauses réalisant les portes du compteur et vérifier la relation sur le bord déduit de leurs occurrences.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Reconnaître deux étages successifs de parité et leur garde à partir des portes codées par de petits groupes de clauses. — ancrage : « Il repère les petits groupes de clauses qui codent des portes OU ou ET, puis deux calculs successifs de parité et leur garde. »
- **Hypothèse qui rend l’outil applicable** — Le câblage cherché est connu et les décors testés ne contiennent pas de seconde chaîne complète. — ancrage : « Le schéma des deux étages de portes était donné au nouveau sélecteur. Le générateur autorise quatre portes leurres isolées et exclut une seconde chaîne complète dans le décor. »
- **Forme d’obstacle levé** — Les clauses du compteur peuvent être isolées sur ces décors malgré des portes leurres qui déjouent le critère des degrés. — ancrage : « Sur 24 montages irréguliers qui incluent des portes leurres, la méthode par degrés ne retrouve aucun des blocs de 19 clauses. La méthode par portes retrouve les 24, sans bloc annoncé sur les décors seuls. »
- **Ce que l’outil ne donne pas** — La garantie expérimentale concerne le câblage annoncé et les décors essayés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans la [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|fiche précédente]], le vérificateur recevait un bloc déjà découpé et ses quatre variables partagées. Ici, le repérage part des 74 clauses mélangées. La réussite exige un seul bloc confirmé, les 19 indices plantés à l’identique, les quatre variables partagées, le nom de la garde, son état activant et la parité après renommage signé.

Le premier repérage reprend l’indice qui fonctionnait sur le décor historique. Il cherche la plus grande rupture entre degrés du graphe des clauses binaires, vérifie que les variables du groupe supérieur sont toutes reliées entre elles, puis propose le complément de leurs clauses binaires. Le second repérage connaît le câblage recherché. Il repère les petits groupes de clauses qui codent des portes OU ou ET, puis deux calculs successifs de parité et leur garde. Il déduit les variables partagées des occurrences dans le reste de la formule. Le vérificateur de la fiche 44 examine les blocs proposés. [Sélecteurs](../../../experiences/reperage_portes.py) · [Vérificateur](../../../experiences/tomographie_parite.py)

Le montage et le sélecteur ont été préparés séparément. Les graines 0 à 23 étaient fixées avant les essais. Le corrigé conserve les identités des clauses plantées. Un contrôle indépendant énumère les 1 024 affectations des dix variables du bloc et compare les seize réglages visibles à la parité gardée attendue. Un dernier essai présente seulement les 55 clauses du décor pour compter les fausses détections. [Montage](../../../experiences/decor_parite.py) · [Banc et oracle](../../../experiences/essai_bloc_cache.py)

## Résultat du changement de décor

| Épreuve | Repérage par les degrés | Repérage par les portes |
|---|---:|---:|
| Décor historique, 24 présentations | 24 blocs exacts | 24 blocs exacts |
| Décors irréguliers, 24 montages | 0 bloc exact | 24 blocs exacts |
| Décors irréguliers seuls, 24 contrôles | 0 bloc confirmé | 0 bloc confirmé |

Chaque décor irrégulier relie les quatre ports aux variables extérieures par 31 clauses binaires et 24 ternaires. Quatre petites portes de même type que celles du bloc servent de leurres. Les liaisons du décor changent avec la graine. Une affectation des variables extérieures satisfait le décor pour chacun des seize réglages des ports. Les mesures portent sur la relation du bloc choisi dans la formule. Le sélecteur de portes était figé avant le banc, avec l’empreinte SHA-256 `7a265b5fdcc967c9150dd4c7f8f353f416275dcbfe32cc255f24e9f78f055a1a`.

Sur les 24 mélanges irréguliers, le premier sélecteur a proposé six découpages, tous écartés au contrôle du bord. Le second en a proposé exactement un par mélange. Le diagramme final a occupé au plus sept nœuds accessibles hors terminaux. La plus grande allocation cumulée, intermédiaires et reconnaissance inclus, a atteint 116 nœuds pour un candidat. Sur la graine 0, la garde porte le numéro 21. À zéro, elle impose une parité impaire aux variables 1, 8 et 28, conséquence du changement de signe lors de l’anonymisation. [Formule aveugle de la graine 0](../../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf) · [Compteurs de la campagne](../../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-mesures.json)

La relecture indépendante a appliqué une seconde permutation aux 72 entrées, avec de nouveaux noms non contigus, des inversions de signe et un nouveau mélange des littéraux. Les 144 ensembles de propositions des deux méthodes se transportent exactement avec la permutation. Une nouvelle énumération des affectations brutes sur les 48 formules contenant le bloc a confirmé chaque diagnostic signé.

Le test établit le repérage de cet assemblage sur ces décors. Le schéma des deux étages de portes était donné au nouveau sélecteur. Le générateur autorise quatre portes leurres isolées et exclut une seconde chaîne complète dans le décor. Un autre câblage pour la même parité, des variables internes utilisées à l’extérieur, ou un second assemblage complet changeraient l’épreuve. Le vérificateur historique de parité est réutilisé tel quel. Cette expérience postérieure à CYC-0013 conserve la portée du cycle clôturé.

Depuis la racine du projet, `python3 -B experiences/essai_bloc_cache.py` reproduit les compteurs. `python3 -B experiences/essai_bloc_cache.py --dimacs 0` reproduit le témoin sans corrigé.

## Liaisons

- éprouve : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (teste un repérage automatique du bloc fourni à)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/45-reperer-le-bloc-cache.md`](../../../fiches/45-reperer-le-bloc-cache.md)
