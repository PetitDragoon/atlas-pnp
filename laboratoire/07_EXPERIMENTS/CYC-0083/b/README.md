# CYC-0083 · b/ · programmes de l'explorateur B

Rapports d'origine : `laboratoire/03_EXPLORATION/CYC-0083-B.md` (s'arrête à n = 55) ; le complément (certification de 57 à 63) est relevé dans `lot2.log`.

| Fichier | Rôle |
|---|---|
| `verifier_preuve.py` | `nmin nmax` : reconstruit pour chaque n les matrices de la preuve de B (fermeture, G1, G2, G3 pour chaque ℓ, M1 à M4, listes finies à 9 et 11), recalcule lignes et orbites par force brute, rejoue la déduction sans solveur. |
| `plages.cpp` | générateur de la famille des matrices à au plus K plages cycliques (`plages n K sortie.cnf sortie.mat`), avec la table des variables `.var`. |
| `noyau.py` | extrait d'une trace LRAT les clauses d'origine utilisées. |
| `certifier.sh` | chaîne complète pour une arité : famille (K = 5), CaDiCaL avec LRAT, noyau, nouvelle preuve LRAT du noyau, trois vérificateurs (`verif_y`, `verif_x`, `lrat_c71.py`), kissat, recalcul de provenance. Écrit dans `cert/nN/` et efface la famille. |
| `verifier_provenance.py` | recalcul indépendant (Python, sans le code C++) de chaque clause du noyau à partir de sa matrice et des orbites. |
| `lrat_c71.py` | appelle sans modification `verifier_lrat()` du cycle 71. |
| `anti_majorite.py` | ¬MAJ_n est une symétrie aux arités impaires ≤ N (par les effectifs de colonnes). |
| `cert/nN/` | noyaux (`noyau.cnf`, `.mat`, `.var`, `.lrat`) et sorties de CaDiCaL pour N = 23, 25, 29, 31, 63. |
| `empreintes_cert.sha256` | empreintes des 168 fichiers de `cert/` d'origine (28 arités impaires de 9 à 63). |
| `lot1.log`, `lot2.log`, `preuve_3_301.log` | journaux d'origine (durées, empreintes). |

## Commandes (depuis `b/`, après `zsh ../construire.sh`)

```
python3 -B verifier_preuve.py 3 301   # environ 50 s
zsh certifier.sh 29                   # environ 12 s ; 63 : 7 à 11 min et 2 à 3,3 Go de mémoire
python3 -B anti_majorite.py 41        # environ 5 s
```
