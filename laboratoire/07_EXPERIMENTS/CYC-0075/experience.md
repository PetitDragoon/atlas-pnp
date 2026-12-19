# CYC-0075 · Reproduire le certificat de mobilité

Depuis la racine du dépôt, la première commande construit les clauses et vérifie le graphe, chaque cycle et la référence. La seconde régénère la réfutation et vérifie toutes ses justifications jusqu’à la clause vide.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py --prouver
```

**Rejeu sans solveur.** La commande `python3 -B laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py --verifier` utilise uniquement la bibliothèque standard de Python et les fichiers du dépôt. Elle reconstruit les clauses puis relit le [certificat LRAT compressé](mobilite.lrat.xz). On a extrait de la trace intégrale les ancêtres de la clause vide, en conservant leurs identifiants et ceux des clauses d’entrée. Les suppressions sont facultatives dans ce rejeu. La dérivation archivée contient 146 626 ajouts et cite 11 942 clauses initiales distinctes. Le fichier compressé occupe 5 490 160 octets et son SHA-256 vaut `56a22e0186071ecc194389a4dce577373941ec71ac21f64e8a98039fcec44fda`.

Utiliser Python sans optimisation. Le solveur par défaut est le CaDiCaL livré dans le dépôt pour macOS arm64. Sur une autre plateforme, passer `--solveur /chemin/vers/cadical` avec une version capable d’émettre du LRAT textuel. L’option `--cnf fichier.cnf` exporte aussi la formule. Le générateur et le vérificateur LRAT sont locaux. Les fichiers temporaires du solveur sont régénérables.

| Objet | Résultat |
|---|---|
| Sites, liaisons, arcs cachés | 432, 864, 863 |
| Plus court mouvement depuis P, BFS sur les arcs cachés | 12 |
| Supports de longueurs 6, 8, 10, 12 | 858, 1 284, 10 248, 43 467 |
| CNF complète | 864 variables, 115 171 clauses |
| SHA-256 du DIMACS | `16f94f46a1356a0fbd8f20450dca19c2239d3dff3c8e1978108f3968a0d54f2c` |
| Rejeu de la trace LRAT | 313 969 ajouts RUP, clause vide vérifiée |
| Octets et SHA-256 de la trace relue | 62 488 072, `243ac71992e601a7290c1c9846a3403460d53e7e717dd9f6ebd72e342409e075` |

Un prototype C++ d’énumération puis construction des clauses a produit le même DIMACS que le parcours Python publié. Les deux programmes partent des numéros de sites et de liaisons. Le parcours Python utilise directement `reseau(6)`. Le contrôle des cycles reconstruit en plus la suite des sites à partir des étiquettes. Le témoin P est vérifié par des distances orientées calculées séparément de cet inventaire. Une exécution de production de la trace seule a pris 9,57 secondes de temps écoulé sur ce poste. Cette mesure concerne cet encodage et cette exécution. [Programme](mobilite.py) · [Preuve](../../05_PROOFS/DRAFTS/CYC-0075.md)
