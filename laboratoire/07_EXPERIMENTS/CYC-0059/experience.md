# Certificat exécutable du désaccord entre interfaces

Depuis la racine, exécuter `python3 -B experiences/glace_barriere_desaccord.py`. La sortie reproduit le résultat archivé. Le générateur fournit les 128 sites et les 256 liaisons de la période quatre. Dans le mot suivant, le coefficient de (2^e) code la lecture A → B de la liaison d’indice (e). Le bit 0 vaut 1.

```text
5c5a5ca555c5ccc55a3c3ac535c3cca35c5c55c563c5ccc95a3c63c365a3cc99
```

| Pas | Cycle en ordre de parcours | Masques des interfaces 0 à 3 (hex.) | D |
|---:|---|---|---:|
| 0 | | 522f 522f 562e 562e | 4 |
| 1 | 89 159 156 174 173 168 171 90 | 522f 522f 52ae 562e | 6 |
| 2 | 223 220 217 218 232 235 173 174 | 522f 522f 52ae 52ae | 4 |
| 3 | 64 131 129 158 159 92 93 66 | 522f 522f 522f 52ae | 4 |
| 4 | 128 195 194 221 223 156 158 129 | 522f 522f 522f 522f | 0 |

Le vérificateur contrôle la direction avant chaque inversion et les quotas aux 128 sites après chaque pas, y compris à l’initialisation. Les quatre interfaces restent de poids huit tout le long de ce chemin.

Pour recenser les mouvements possibles, enlever la liaison 0, puis joindre deux chemins simples de même longueur comprise entre deux et quatre, à extrémités communes et intérieurs disjoints. Dans un cycle de longueur (2r), deux sommets opposés donnent toujours une telle paire de chemins de longueur (r). Le réseau est biparti et simple. Le tri des numéros de liaisons supprime les répétitions d’un même support, en conservant toutes les étiquettes. On obtient 250 hexagones et 653 octogones. La recherche des bornes inférieures autorise chacun de ces 903 supports à tout instant, quelle que soit sa direction.

Pour les quatre différences successives par XOR, le profil initial est (0000, 0401, 0000, 0401). Si l’on retourne les bits de chaque support à partir de ce profil, 123 donnent un désaccord de 4, 160 donnent 6, 540 donnent 8, 16 donnent 10 et 64 donnent 12. Les 123 de désaccord 4 préservent le profil entier. Le premier changement de profil exige donc un désaccord d’au moins 6, quelle que soit la durée passée au niveau 4.

Les 903 supports induisent 289 modifications distinctes du profil, dont zéro. Les XOR de deux modifications donnent 38 009 résultats distincts. Aucun de ces résultats n’est égal au XOR du profil initial avec l’une des 289 modifications. Cela exclut une annulation en trois mouvements ou moins, même en autorisant des hausses quelconques et des supports momentanément non dirigés. Les quotas de couche forcent les poids des quatre masques à coïncider. Le désaccord d’un état réalisable est donc nul ou au moins quatre. L’annulation est ici la seule baisse possible.

Un autre état initial de poids huit sépare les deux notions d’optimum. Dans le rapport A, la distance est quatre en montant à huit. Si l’on plafonne le désaccord à six, il faut sept mouvements. La recherche en largeur sous ce plafond traite le mot étiqueté complet et tous les supports dirigés à chaque état. Les couches nouvelles aux distances 1 à 6 comportent 2, 6, 14, 40, 141 et 562 mots, tous de désaccord positif. Le rapport fournit les deux chemins et le bloc Python de reproduction. [Second état et vérificateur](a.md)

[Code](../../../experiences/glace_barriere_desaccord.py) · [Sortie archivée](../RESULTS/CYC-0059-barriere.json) · [Rattachement à P une fois le désaccord annulé](../../05_PROOFS/DRAFTS/CYC-0056.md)
