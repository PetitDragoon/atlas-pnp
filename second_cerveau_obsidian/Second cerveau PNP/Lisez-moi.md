# Lisez-moi

Ce coffre est une **vue fabriquée** du second cerveau du projet PNP. Il se régénère depuis la racine du projet :

```sh
python3 -B second_cerveau_obsidian/generer_coffre.py
```

- La source fait foi : `fiches/` pour le texte, `memoire/relations.json` pour les liaisons, `memoire/concepts.json` pour les concepts. Une correction se fait là-bas, pas ici.
- Une note modifiée dans Obsidian est écrasée à la régénération suivante. Un fichier ajouté à la main et le dossier `.obsidian/` sont conservés.
- Les liens entre fiches sont des liens du coffre. Les liens vers le laboratoire ouvrent le fichier du dépôt.
- La section « Liaisons » de chaque note reprend le type et le libellé rédigé de la relation.

Point d'entrée : [[00 - Carte du coffre]].
