---
aliases:
  - "Blocage · Comment annuler la somme signée du passage adjacent ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-blocage-somme-signee-sans-annulation.md"
---

# Blocage · Comment annuler la somme signée du passage adjacent ?

Statut — Blocage ouvert. Lecture du registre au 28 novembre 2026 par le contre-auditeur, sans résultat nouveau.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, passage adjacent, solde signé, somme signée, valeurs absolues, annulation, appariement, involution, second moment  
Concepts — barriere, borne, comptage, meta
Repasse — 2026-11-29, Claude (direction) : question de blocage ajoutée en tête, troisième question déplacée en fin de fiche ; complément 2026-12-02, GPT (Fournit, Manque)  

## Questions et réponses

**Comment montrer qu’une somme de termes positifs et négatifs est presque nulle, quand on ne sait borner que la somme de leurs valeurs absolues ?** On ne sait pas encore. Les bornes connues majorent la somme des valeurs absolues ; le seuil porte sur la somme avec ses signes, qui peut être bien plus petite, et rien ne force la compensation.

**Que demande C-238 ?** Que le solde signé du passage entre les tailles M et M+1, rapporté au volume de la boule, soit au plus 1/(24√k) à des longueurs du calendrier arbitrairement grandes. C’est un des six passages dont dépend [C-208](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-208).

**Où en est-on au repère 49 ?** Le reste signé est encadré dans [−0,823915153 ; 0,999919114] d’après [CYC-0050](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md). Le seuil suffisant est 0,00308041622 en valeur absolue : la borne basse vaut environ 267 fois le seuil, la haute environ 325 fois.

## En mots simples

Il faut montrer qu’une somme de termes positifs et négatifs est presque nulle. On sait compter les termes, donc borner la somme de leurs valeurs absolues, mais cette borne est des centaines de fois trop large. Ce qui manque est un mécanisme d’annulation : une façon d’associer à presque chaque terme positif un terme négatif de même poids. Les familles où l’on sait le faire ne couvrent qu’une part infime de l’ensemble. Sur le reste, les deux signes sont présents, mais on ne sait pas les comparer.

## Ce qui manquait

Un contrôle de la somme signée résiduelle au seuil de [C-238](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238). La justification de sa révision 2 le dit : les familles connues atteignent le vrai rayon avec une masse relative O(1/n²), et la somme signée sur les graphes des deux couches exactes reste sans contrôle au seuil requis.

## Témoin

- [CYC-0050](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md) : l’intervalle ci-dessus, avec le seuil 0,00308041622 de son [addendum](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0050-reponse.md), qui précise que ces bornes ne certifient ni ce seuil ni le passage entier de C-238.
- [CYC-0052](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0052.md) : une masse opposée strictement positive aboutit aux mêmes cibles à 49 et aux rayons prescrits. Les deux signes coexistent donc, sans que leur poids soit comparé.
- [CYC-0055](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0055.md), abandonné : à 49, le second moment reste indécidé au seuil de C-238.
- [C-237](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-237), réfutée : des marges toutes équilibrées ne suffisent pas à borner les collisions. Témoin dans la [mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une involution qui renverse le signe et couvre presque tous les termes, au-delà des familles déjà appariées.
- Une symétrie de la population qui impose l’annulation sans construire l’appariement.
- Un argument de concentration d’ordre supérieur au second moment, ou un second moment sur une population mieux choisie.
- Des techniques d’autres domaines où l’on majore une somme oscillante dont les signes sont donnés, par exemple l’analyse de Fourier des fonctions booléennes. À instruire par le bibliothécaire.

Une voie est déjà fermée. Les théorèmes de réarrangement et de discrépance choisissent les signes ou l’ordre des termes. Ici les signes sont imposés par les circuits, et réordonner laisse la somme finale identique. C’est le verdict de la [[3 - Veille OpenAI Math/openai-math-097|famille 097]], instruite pour CYC-0039.
- Familles : spectral, invariants · sphère de départ : combinatoire et graphes · sphère visée : analyse (Fourier sur le cube booléen) ou probabilités.

## Conditions de réexamen

- Un appariement ou une symétrie couvre une fraction de la boule qui ne tend pas vers zéro.
- Le poids des deux orientations sur des cibles distinctes est comparé, question laissée par CYC-0055.
- Le [[2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification|plafond de la chaîne]] est levé : sans cela, annuler cette somme ne donne pas, par cette chaîne, une borne qui atteigne le seuil exigé par l’amplificateur.

## Corrections

- **2 décembre 2026, direction, sur remarque de GPT pendant la repasse complète (lot 53).** Dans « Conditions de réexamen », « sans cela, annuler cette somme ne rapproche pas de P ≠ NP » était formulé comme un jugement de proximité, contraire à la règle numéro 1 de la repasse. La phrase dit maintenant le fait de la chaîne : « sans cela, annuler cette somme ne donne pas, par cette chaîne, une borne qui atteigne le seuil exigé par l'amplificateur » (voir la fiche du plafond).

## Pièces

- Registre : [C-208](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-208), [C-237](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-237), [C-238](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238).
- Fiches : [[2 - Constatations du laboratoire/2026-11-28-masse-relative-et-somme-signee|masse relative et somme signée]], [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|orientations de 49 à 50]], [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|critère faux à la longueur calculée]].

## Autres questions

**Pourquoi les bornes de masse ne suffisent-elles pas ?** Elles majorent la somme des valeurs absolues. Le seuil porte sur la somme avec ses signes, qui peut être bien plus petite, et rien ne force encore cette compensation.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-masse-relative-et-somme-signee|Quelle part du biais cubique les petites tailles peuvent-elles expliquer ?]] (isole la somme signée restée sans contrôle au seuil dans)
- précise : [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Dans quel sens traverse-t-on la frontière de 49 à 50 portes ?]] (précise l’écart entre l’intervalle obtenu et le seuil du passage étudié dans)
- compare : [[2 - Constatations du laboratoire/2026-11-28-blocage-plafond-sous-le-seuil-de-magnification|Blocage · La chaîne Gap-MCSP peut-elle atteindre le seuil de magnification ?]] (relie l’annulation manquante au plafond de la chaîne décrit dans)
- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-097|Famille 097 · Réordonner des vecteurs sans laisser dériver leurs sommes]] (reprend le verdict sur les signes imposés, qui ferme la voie du réarrangement, rendu dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-blocage-somme-signee-sans-annulation.md`](../../../fiches/2026-11-28-blocage-somme-signee-sans-annulation.md)
