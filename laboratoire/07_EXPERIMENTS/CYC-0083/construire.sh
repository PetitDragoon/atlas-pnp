#!/bin/zsh
# CYC-0083 : compile les programmes C et C++ de l'expérience, à lancer depuis ce dossier.
# Les exécutables ne sont pas conservés dans le carnet ; `nettoyer` les supprime.
set -e
ici=${0:A:h}
cd $ici
if [[ "$1" == "nettoyer" ]]; then
  rm -f b/plages b/verif_x b/verif_y c/gen4 c/lratcheck
  echo "exécutables supprimés"; exit 0
fi
c++ -O2 -std=c++17 -o b/plages b/plages.cpp
# vérificateurs LRAT des programmes X et Y du test cyclique, compilés sans modification
c++ -O2 -std=c++17 -o b/verif_x ../C2-cyclique/x/verifier_lrat_x.cpp
c++ -O2 -std=c++17 -o b/verif_y ../C2-cyclique/y/verifier_lrat_y.cpp
cc -O2 -o c/gen4 c/gen4.c
cc -O2 -o c/lratcheck c/lratcheck.c
echo "construit : b/plages b/verif_x b/verif_y c/gen4 c/lratcheck"
