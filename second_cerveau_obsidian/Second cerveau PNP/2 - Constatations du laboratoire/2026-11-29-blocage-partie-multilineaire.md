---
aliases:
  - "Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-partie-multilineaire.md"
---

# Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?

Statut — Blocage ouvert. Constat du bibliothécaire du cycle CYC-0081, suspendu le 29 novembre 2026.  
Relevé — 2026-11-29  
Mots-clés — passage au booléen, borne fonctionnelle, partie multilinéaire, idéal x² − x, homogénéisation, VP ≠ VNP, circuit arithmétique, circuit booléen, Forbes–Kumar–Saptharishi  
Concepts — barriere, borne, transfert, modele
Repasse — 2026-11-29, Claude (direction) : question de blocage ajoutée en tête, troisième question déplacée en fin de fiche ; complément 2026-12-02, GPT (Fournit, Manque)  

## Questions et réponses

**Une borne qui vaut pour les calculs algébriques exacts survit-elle quand le calcul n’a qu’à donner les bonnes valeurs sur les entrées 0 et 1 ?** On ne le sait pas pour des circuits généraux. Les preuves connues lisent des parts de l’expression calculée que des termes nuls sur 0 et 1 peuvent modifier à volonté.

**Pourquoi la séparation de VP et VNP ne donne-t-elle pas P ≠ NP ?** Elle borne les circuits qui calculent exactement un polynôme. Un circuit booléen n’a besoin que de donner la bonne valeur sur les entrées 0 et 1 : il calcule le polynôme cible plus des termes en x² − x, qui s’annulent sur ces entrées.

**Le degré du circuit booléen est-il en cause ?** Non. L’homogénéisation extrait à faible coût la partie de degré voulue, quel que soit le degré total. Ce qui change, c’est cette partie elle-même : les termes en x² − x la modifient.

## En mots simples

On sait montrer qu’une formule ne peut pas être écrite avec peu d’opérations quand on exige l’égalité exacte des expressions. Mais un ordinateur n’exige pas l’égalité des expressions : il lui suffit que les deux donnent le même résultat sur toutes les entrées qu’on lui soumet. Entre ces deux exigences, il y a une infinité d’expressions qui se ressemblent sur les entrées autorisées et diffèrent ailleurs. Les preuves connues lisent des parts de l’expression que ces variantes peuvent changer à volonté. Il manque une mesure qui ne dépende que des valeurs prises sur les entrées autorisées, et qui soit pourtant assez fine pour voir la difficulté.

## Ce qui manquait

Une borne inférieure superpolynomiale, pour des circuits arithmétiques généraux, valable pour tout polynôme qui coïncide avec la cible f_n sur {0,1}ⁿ, c’est-à-dire modulo l’idéal engendré par les x_i² − x_i. Aucune affirmation du registre ne porte cet énoncé.

## Témoin

- Homogénéisation de Strassen : un circuit de taille s donne ses composantes homogènes de degré au plus d en taille O(s·d²), sans hypothèse sur son degré ([Bürgisser, 2024, proposition 2.2](https://arxiv.org/abs/2406.06217), lu par le bibliothécaire du cycle 81).
- Bornes fonctionnelles connues seulement en profondeur 3 et 4 ; l’équivalence fonctionnelle sur {0,1}ⁿ est l’égalité modulo les x_i² − x_i ([Forbes, Kumar et Saptharishi, 2016](https://arxiv.org/abs/1605.04207), lu par extraits).
- Les deux preuves de VP ≠ VNP lisent la partie multilinéaire ou la composante de bas degré du polynôme calculé. [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Les deux preuves]]

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une mesure de complexité invariante modulo les x_i² − x_i, et qui se comporte bien par porte.
- Une borne fonctionnelle contre une classe de circuits plus riche que la profondeur 4, même modeste.
- Une version des preuves de VP ≠ VNP qui ne lise que les valeurs sur {0,1}ⁿ, par exemple par comptage modulo un premier.
- `[Inférence]` Une bande intermédiaire : corrections Σ(x_i² − x_i)·Q_i dont les Q_i sont limités en nombre, en support ou en degré. Les corrections de degré assez bas laissent la composante de degré n intacte ; au-delà, on retombe sur le problème fonctionnel général.
- Familles : algébrisation, spectral · sphère de départ : algèbre (circuits arithmétiques) · sphère visée : analyse (Fourier sur le cube booléen) ou complexité et algorithmes.

## Conditions de réexamen

- Une borne fonctionnelle superpolynomiale est publiée pour une classe de circuits au-delà de la profondeur 4.
- Une des preuves de VP ≠ VNP est réécrite en termes de valeurs sur {0,1}ⁿ.
- Une idée précise vise la bande intermédiaire : réactiver alors la piste du cycle 81.

Note de l'orchestration, 9 décembre 2026 : la première condition est remplie **en partie** par Hakoniemi 2024 (Hakoniemi, Limaye et Tzameret, théorème 44, arXiv:2412.20114). La borne fonctionnelle vaut contre la profondeur constante, mais avec un degré individuel O(log log n), en caractéristique 0 ou grande. Lecture par extraits du bibliothécaire de la route algébrique ([dossier du cadrage C-496](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-08/cadrage-c496-anteriorite.md)). `[Inférence de l'orchestration]` Le blocage n'est pas levé pour autant : la borne reste en profondeur constante, sous une restriction de degré individuel et de caractéristique que la fiche ne posait pas.

## Pièces

[Sources du cycle 81](../../../laboratoire/02_LITERATURE/CYC-0081-sources.md) · [Énoncé du cycle 81](../../../laboratoire/01_PROBLEM/cycle-0081/spec.md) · [[1 - Fiches de fond/12-vp-vnp|Fiche 12]]

## Autres questions

**Que sait-on pour ces circuits « justes seulement sur 0 et 1 » ?** Des bornes existent pour des circuits de profondeur 3 ou 4. Pour des circuits généraux, rien.

## Suite : la multiplicité sans dérivée, examinée (3 décembre 2026)

La [grammaire des transformations](../../../laboratoire/02_LITERATURE/grammaire-des-transformations.md) proposait de fournir à ce blocage une multiplicité sans dérivée, comme dans la preuve annoncée de Riemann. La [critique de GPT](../../../laboratoire/02_LITERATURE/grammaire-critique-gpt.md) écarte la forme naïve par un calcul que la direction a refait :

- Dans l'algèbre des fonctions sur le cube, B = K[x₁, …, xₙ]/(xᵢ² − xᵢ), produit de 2ⁿ copies de K, tout idéal est engendré par un idempotent, donc I² = I. Une chaîne d'ordres d'annulation n'y porte aucune information. L'absence de dérivation, commune avec ℤ, ne dit donc pas qu'il manque le même ingrédient : dans ℤ, les puissances (pᵐ) distinguent tous les ordres.
- Dans l'anneau ambiant, modulo les puissances de J = (xᵢ² − xᵢ), les jets existent. Mais x et x² calculent la même fonction alors que x² − x appartient à J sans appartenir à J².

Ce qu'il faudrait pour rouvrir le rapprochement : un relèvement des circuits, indépendant du représentant ou borné pour tous les petits circuits d'une même fonction, de coût contrôlé porte par porte, et dont l'ordre distingue la cible. Aucun de ces lemmes n'existe dans le carnet.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?]] (isole l’obstacle du passage au booléen laissé ouvert par)
- précise : [[1 - Fiches de fond/12-vp-vnp|Séparer VP et VNP, puis comprendre le passage au booléen]] (précise ce qui manque pour passer au booléen depuis)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-partie-multilineaire.md`](../../../fiches/2026-11-29-blocage-partie-multilineaire.md)
