# Retrouver la fiche sur le coût d’un témoin unique

Contrôle du 28 novembre 2026 après reconstruction des index et de l’atelier Obsidian. La [fiche cible](../../fiches/veille-cikp-2008/README.md) figure dans un corpus de 487 fiches pour la commande `memoire.py sens` et de 510 notes pour l’atelier, concepts et navigation compris. Les deux recherches portent sur tout leur corpus. Ce relevé est conservé hors des fiches indexées.

| Question soumise | Rang dans `memoire.py sens` | Rang dans l’atelier Obsidian, modèle `bge-m3` |
|---|---:|---:|
| Si plusieurs réglages conviennent, combien de tentatives aléatoires faut-il pour en conserver un seul et répondre oui ou non ? | 1 | 15 sur 510, score 0,574. La fiche est hors des douze résultats affichés. |
| Pour décider si une solution existe, combien de répétitions du filtrage aléatoire faut-il payer pour garder un témoin unique ? | 1 | 1 sur 510, score 0,690. La fiche est visible en tête. |

La première question a été choisie avant l’indexation. La seconde précise le mécanisme après le premier essai. Les notes et leur index sont identiques pour ces deux mesures. Le serveur local de l’atelier renvoie les douze premières notes. Pour mesurer le premier rang au-delà de douze, le vecteur de la question a été normalisé et comparé aux 510 lignes de la matrice publiée avec le même produit scalaire et le même tri que le serveur. Les douze premiers identifiants obtenus coïncidaient dans l’ordre avec sa réponse. [Méthode du serveur](../../second_cerveau_obsidian/atelier_3d/pipeline/serveur.py) · [Note du coffre](<../../second_cerveau_obsidian/Second cerveau PNP/4 - Dépôts extérieurs/veille-cikp-2008.md>)
