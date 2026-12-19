# Chantier des citations sans ligne — bilan (4 décembre 2026)

| | Avant | Après |
|---|---:|---:|
| Travaux dans `memoire/bibliographie.csv` | 7 312 | 7 724 |
| Citations sans ligne (`verifier_bibliographie.py`) | 583 | 13 (faux positifs connus) |
| Travaux sans identifiant | 2 386 | 2 337 |
| Conflits d'identifiant | 8 | 8 |

Comparaison avec `.sauvegardes/2026-12-04-bibliographie-avant-chantier-manquantes.csv` : aucun ID, titre ni clé
perdu ; 412 travaux nouveaux ; 47 lignes enrichies (clé ou identifiant ajouté). Les seuls « identifiants » disparus
sont des débris de colonnes décalées (réparées) et un ISBN normalisé sans tirets.

## Cinq documentalistes, une consigne commune (`CONSIGNE.md`)
| Lot | Lignes | Nouvelles | Compléments | Faux positifs | Tokens mesurés |
|---|---:|---:|---:|---:|---:|
| 1 arXiv A | 109 | 108 | 1 | 0 | 158 717 |
| 2 arXiv B | 108 | 108 | 0 | 0 | 152 754 |
| 3 DOI, ISBN | 111 | 91 | 20 | 0 | 241 406 |
| 4 noms A | 61 | 54 | 7 | 18 | 367 079 |
| 5 noms B | 105 | 95 | 10 | 22 | 290 808 |
| direction | 2 | 2 | 0 | — | — |
Total agents : 1 210 764 tokens. Aucun agent n'a écrit dans `bibliographie.csv` (horodatage contrôlé).

## Corrections d'outils faites par la direction (sauvegardes dans `.sauvegardes/`)
1. `importer_bibliographie.py` : les clés sont réunies à la fusion (avant : la liste la plus longue seulement ; 19 clés récupérées).
2. `importer_bibliographie.py` : « isbn: » reconnu quelle que soit la casse (avant : ISBN perdus à la fusion).
3. `verifier_bibliographie.py` : DOI à parenthèses (`10.1016/0022-0000(91)90024-Y`) et `%28`/`%29` décodés.
4. `verifier_bibliographie.py` : éditeurs, revues et lieux ajoutés à NON_AUTEURS (Press, Letters, Tokyo…).
5. Sept lignes à colonnes décalées réparées dans cinq registres d'attente (point-virgule non protégé) :
   critique-gpt-grammaire (3), corbeaux (Brandts, BIB-07292), cyc84-recherche-c, cyc85-a (Levin), cyc85-c (Alon et al.).

## Restent
- 13 faux positifs (Séminaire Bourbaki ×4, sujet en tête « Ising, Lucas 2014 », etc.) : à reformuler dans le texte ou à laisser.
- Erreurs de citation dans le carnet, signalées par les lots 4 et 5 — **corrigées le 4 décembre 2026** (sauvegardes dans `.sauvegardes/2026-12-04-erreurs-citation/`) ; Chevalley et Berndt–Evans revérifiés par la direction (Numdam, Crossref). Le jet 03 est scellé : erratum consigné dans `GRILLE.md`, empreinte inchangée :
  « Savický (1987) » dans `schema-transportable/jets/03-somme-signee.md` (publications 1988 et 1990) ;
  lien Numdam SB_1948-1951__1__53_0 attribué à Weil dans `acces-aux-travaux.md` (exposé de Chevalley, BIB-06998) ;
  « Bogdanov et Trevisan 2000 » dans `panorama-p-np/fondements-et-frontieres.md` (version la plus ancienne : FOCS 2003) ;
  pages de Berndt–Evans 1981 « non confirmées » dans `acces-aux-travaux.md` (Crossref : 107–129).
- Liens du répertoire des annonces dont le titre arXiv diffère de l'annonce (rapports des lots 1 et 2).
- 10 notices non vérifiées en ligne (« à contrôler ») : listes dans les rapports 3, 4 et 5.
- La limite connue du contrôle demeure : 10 116 lignes de tableau « Auteurs, Titre | année » ne sont pas contrôlées.
