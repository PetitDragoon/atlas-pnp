# CYC-0083 · Expérience : symétries cycliques, pliées et idempotentes de (A, OU₅)

Programmes de contrôle et de certification des trois explorations du cycle 83, copiés depuis les dossiers de travail des explorateurs le 3 décembre 2026, et contrôle croisé du calculateur. Rapport : `../RESULTS/CYC-0083-experience.md`.

Outils : Python 3 (bibliothèque standard), `cadical` 3.1.0, `kissat` 4.0.4, un compilateur C et C++ (Apple clang 21). Les commandes se lancent depuis le sous-dossier indiqué.

## Construire

```
zsh construire.sh            # compile b/plages, b/verif_x, b/verif_y, c/gen4, c/lratcheck
zsh construire.sh nettoyer   # supprime ces exécutables (ils ne sont pas conservés)
```

`b/verif_x` et `b/verif_y` sont compilés, sans modification, depuis `../C2-cyclique/x/verifier_lrat_x.cpp` et `../C2-cyclique/y/verifier_lrat_y.cpp`.

## Contenu

| Dossier | Origine | Rôle | Commandes |
|---|---|---|---|
| `a/` | explorateur A | contrôle sans solveur des pas de la preuve de A (n ≥ 11, 3 ∤ n) ; certificat de toutes les matrices de la preuve | [a/README.md](a/README.md) |
| `b/` | explorateur B | contrôle sans solveur des pas de la preuve de B (démonstration retenue) ; famille à cinq plages certifiée de 9 à 63 | [b/README.md](b/README.md) |
| `c/` | explorateur C | gabarits des lemmes 2 à 4 de C ; système à deux plages certifié de 9 à 251 ; témoin non idempotent à 9 | [c/README.md](c/README.md) |
| `croise/` | calculateur | contrôle croisé indépendant : ¬MAJ_n de 9 à 61, MAJ_9, MAJ_7 | ci-dessous |

## Contrôle croisé (calculateur)

```
cd croise
python3 -B controle_croise.py 83          # ¬MAJ_n pour n impair de 9 à 61 ; MAJ_9 ; MAJ_7 (environ 50 s)
python3 -B force_brute_9.py               # force brute directe sur les 6^9 matrices, MAJ_9 et ¬MAJ_9 (environ 30 s)
python3 -B temoin_non_idempotent_9.py     # témoin non idempotent de C à 9, par la méthode exhaustive de controle_croise.py
```

## Certificats conservés

Seuls quelques certificats sont gardés ici : A à 23, 25, 29, 31, 101 ; B à 23, 25, 29, 31, 63 ; C à 23, 25, 29, 31, 251. Les empreintes SHA-256 de tous les certificats produits par les explorateurs sont dans `a/empreintes_certificats.sha256`, `b/empreintes_cert.sha256` et `c/empreintes_runs.sha256` (chemins relatifs aux dossiers de travail `cyc83-a/`, `cyc83-b/`, `cyc83-c/`). Les chaînes rejouées réécrivent les mêmes fichiers à l'identique (CaDiCaL et les générateurs sont déterministes) : on peut le vérifier avec `shasum -a 256 -c` sur les lignes concernées.

## Chemins modifiés dans les copies

Trois fichiers appelaient le vérificateur du cycle 71 par un chemin absolu ; les copies le trouvent désormais par un chemin relatif au fichier (`../../CYC-0071/verifier_lrat.py`) : `a/preuve_uniforme.py`, `b/lrat_c71.py`, `c/lab_lrat.py`. L'en-tête de `b/certifier.sh` a été mis à jour. Aucun autre changement.
