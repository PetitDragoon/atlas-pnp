# CYC-0028 · Deux lemmes de la preuve

Dans `ToreGarde.projection`, W est le type des valuations sur le même alphabet frais. Pour deux prédicats A et B ayant chacun un témoin et aucun témoin commun, une valuation sous gardes existe exactement pour les trois choix de p,q qui vérifient leur disjonction. La cible a été figée en phase 5. Son empreinte est `90ead2cf21cc2e5076f3f78a1703ec36a3121e5863d1509dc76434b7b10c7b71`. [Cible](cible.lean.txt) · [Source compilée](Gardes.lean)

Dans `ToreGarde.classe_exacte`, K est une famille de vecteurs booléens. Lorsque toutes les coordonnées de H coïncident sur K et que l'indicatrice de H appartient à K, chaque indice de H a exactement H pour classe de coordonnées identiques. L'indicatrice atteste aussi que la coordonnée commune prend la valeur vraie. La preuve mathématique du cycle construit cette indicatrice et établit l'égalité des coordonnées à partir des clauses. [Démonstration mathématique](../../05_PROOFS/DRAFTS/CYC-0028.md)

Lean 4.24.0 a vérifié les deux déclarations sans axiomes. Le fichier source a l'empreinte SHA-256 `ca28c92608ae42d59fba1dc55507a3441bfff2529c902260adc57b799b47a032`. La formalisation couvre la projection sémantique et le dernier argument de séparation. La correction de la sonde, les ancrages d'incidence concrets, le coût et la relecture des occurrences relèvent de la démonstration et des contrôles du cycle.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0028/Gardes.lean
```
