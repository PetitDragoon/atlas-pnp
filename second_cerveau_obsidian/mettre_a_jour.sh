#!/bin/zsh
# Met à jour le second cerveau Obsidian de PNP après un changement des fiches ou des relations :
#   1. régénère le coffre à partir de fiches/ et de memoire/ ;
#   2. recalcule l'atelier 3D (seuls les morceaux modifiés repassent par bge-m3, grâce au cache) ;
#   3. cherche les ponts des fiches de blocage à partir de leur seule section « En mots simples » ;
#   4. reconstruit l'index par le sens lu par mots_sens.py, sans toucher à l'atelier.
# Il n'ouvre rien : la page se lance avec atelier_3d/lancer.sh.
#
#   second_cerveau_obsidian/mettre_a_jour.sh            # coffre puis atelier
#   second_cerveau_obsidian/mettre_a_jour.sh --coffre   # coffre seulement
set -e
cd "${0:A:h}"

python3 -B generer_coffre.py
[[ "$1" == "--coffre" ]] && exit 0

PY=.venv/bin/python
[[ -x atelier_3d/$PY ]] || { echo "Environnement de l'atelier absent : lancer une fois atelier_3d/installer.sh."; exit 1; }
if ! curl -s -m 2 http://127.0.0.1:11434/api/version >/dev/null; then
  echo "Ollama ne répond pas sur 127.0.0.1:11434 : le démarrer, puis relancer."; exit 1
fi
cd atelier_3d
for etape in corpus plonger analyser assembler a_relire ponts_blocages; do
  $PY -I pipeline/$etape.py
done
echo "Atelier recalculé. S'il reste des groupes à nommer ou des ponts à lire, voir donnees/lecture/."
echo "Candidats des fiches de blocage : atelier_3d/Ponts des blocages.md."

# Index par le sens lu par mots_sens.py (workflow agentique). Il s'ajoute à l'atelier sans le remplacer ;
# les fragments déjà plongés sont repris.
cd ..
python3 -I ~/.claude/skills/second-cerveau-ia/scripts/index_vectoriel.py construire "Second cerveau PNP" --sortie ~/.cache/second-cerveau/pnp
echo "Index par le sens : ~/.cache/second-cerveau/pnp."
