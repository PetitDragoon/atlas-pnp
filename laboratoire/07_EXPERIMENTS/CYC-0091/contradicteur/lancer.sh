#!/bin/bash
# Lance designs.py sur une liste de cas et ajoute temps mur et mémoire maximale.
# Usage : bash lancer.sh "k r d corps groupe" ...
for args in "$@"; do
  /usr/bin/time -l python3 -B designs.py $args 2> /tmp/claude_t.txt
  echo "   temps mur $(grep ' real' /tmp/claude_t.txt | awk '{print $1}') s ; mémoire max $(grep 'maximum resident' /tmp/claude_t.txt | awk '{printf "%.0f", $1/1048576}') Mo"
done
