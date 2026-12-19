# CYC-0083 · c/ · programmes de l'explorateur C

Rapport d'origine : `laboratoire/03_EXPLORATION/CYC-0083-C.md`.

| Fichier | Rôle |
|---|---|
| `templates.py` | `lo hi` : pour chaque n impair, reconstruit les clauses des gabarits des lemmes 2, 3 et 4 à partir de leurs mots explicites et vérifie l'insatisfiabilité par énumération des variables restantes. |
| `gen4.c` | générateur du système réduit S1 à S4 (mots cycliques à 3 ou 5 blocs, ensembles à deux plages dont une plage ≤ 2) : `gen4 n filt sortie.cnf sortie.wit sortie.var`. |
| `lratcheck.c` | vérificateur LRAT (RUP) de C ; écrit les identifiants des clauses d'origine utilisées. |
| `extract_core.py` | extrait le noyau (clauses et témoins). |
| `lab_lrat.py` | applique le vérificateur du cycle 71. |
| `witcheck.py` | recalcule chaque clause du noyau depuis son témoin (mot cyclique explicite) : lignes bit à bit, collier par rotation minimale en force brute. |
| `run_n.sh` | chaîne complète pour une arité (écrit dans `runs/`) ; `run_n2.sh`, `batch.sh`, `batch2.sh` : variantes par lots de l'explorateur. |
| `check_ni.py` | contrôle exhaustif (6⁹ matrices) du témoin non idempotent d'arité 9 (`varmap_ni9.txt`, `model_ni9.txt`). |
| `runs/` | `cN.{cnf,wit,lrat,core2,all}` et `rN.{core,var}` pour N = 23, 25, 29, 31, 251. |
| `empreintes_runs.sha256` | empreintes des 867 fichiers des dossiers `runs/` et `runs2/` d'origine (122 arités impaires de 9 à 251, plus des fichiers intermédiaires, dont un `r225.cnf` de 432 Mo laissé par une exécution). |
| `log_9_61.txt`, `log_63_251.txt`, `log_215_251_desc.txt` | journaux d'origine. |

## Commandes (depuis `c/`, après `zsh ../construire.sh`)

```
python3 -B templates.py 13 501   # environ 6 s
./run_n.sh 29                    # génération, CaDiCaL --lrat, lratcheck, noyau, nouvelle LRAT, lratcheck, cycle 71, witcheck
python3 -B check_ni.py           # environ 10 s
```
