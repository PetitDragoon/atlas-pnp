# CYC-0083 · a/ · programmes de l'explorateur A

Rapport d'origine : `laboratoire/03_EXPLORATION/CYC-0083-A.md`.

| Fichier | Rôle |
|---|---|
| `preuve_uniforme.py` | `controle N` et `balayage A B` : reconstruit, pour chaque n impair, les matrices de la preuve de A (règle G, paires, sous-groupe, parité, intervalles, cinq matrices finales) et rejoue la déduction sans solveur ; refuse 3 \| n et n < 11. `certificat N dossier` : écrit la CNF de toutes les matrices de la preuve, la fait résoudre par CaDiCaL avec trace LRAT et contrôle la trace par le vérificateur du cycle 71. |
| `verifier_certificat.py` | recalcule les clauses du certificat à partir des matrices (chaînes de caractères, sans le code de `preuve_uniforme.py`) et demande l'avis de kissat. |
| `test_adverse.py` | retire les cinq matrices finales (la CNF doit devenir satisfiable) et compte les matrices violées par la majorité. |
| `certificats/` | `preuve_nN.{cnf,lrat,matrices}` pour N = 23, 25, 29, 31, 101 ; `journal.txt` de l'explorateur. |
| `empreintes_certificats.sha256` | empreintes des 94 fichiers du dossier `certificats/` d'origine (31 arités de 11 à 101, 3 ∤ n). |
| `balayage_9_1001.txt`, `test_adverse.txt` | sorties d'origine. |

## Commandes (depuis `a/`)

```
python3 -B preuve_uniforme.py balayage 9 1001          # environ 50 s
python3 -B preuve_uniforme.py certificat 29 certificats # génération, CaDiCaL --lrat, vérificateur du cycle 71
python3 -B verifier_certificat.py 29 certificats        # recalcul des clauses, kissat
python3 -B test_adverse.py
```

Remarque : le certificat de A instancie les matrices de sa propre preuve ; il n'est pas indépendant d'elle.
