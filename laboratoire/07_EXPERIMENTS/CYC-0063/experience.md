# Éprouver le gain des cellules affines et la comparaison des échelles
Commande à exécuter depuis la racine du projet.
```
python3 -B laboratoire/07_EXPERIMENTS/CYC-0063/experience.py
```
Sur quatre fils, le programme optimise exactement le nombre de mots acceptés sur tous les arbres adaptatifs de parités de profondeur 0 à 4 qui couvrent la boule de Hamming. Pour les rayons 0, 1 et 2, les nombres sont respectivement [16,8,4,2,1], [16,16,8,6,5] et [16,16,16,12,11]. Le calcul vérifie la borne 2^(−max(0,profondeur−rayon)) à chaque case et l’égalité avec le volume de la boule à profondeur 4. Ce test isole le lemme de cellules ; le support de η aux longueurs du calendrier est différent.

Au vrai calendrier pour c=10 et β=1/4, les longueurs 320 et 321 donnent des rayons de mots de faible poids certifiés 19 377 666 et 19 875 085 par le décodeur partagé. Les racines et les comparaisons sont entières. Le nombre de bits de description des tirages augmenté de celui des fonctions cibles reste strictement inférieur à K ; le majorant de log₂(tirages), plus un, est inférieur au minorant de log₂ V par arbre de multiplexeurs. On vérifie aussi le nombre de faces disjointes, le coût de K copies de taille 3Q² et le comptage des tables pour la réduction par ET. Ces derniers contrôles vérifient l’arithmétique conditionnelle. Ils ne construisent aucun lecteur local du coût supposé.
