"""R5 complement : cercle etiquete sur les valeurs, grille 4x4 et tore 3x3 (tw 4 et 5)."""
from cfi_wl import *
for name, G in [('grille 4x4', grid(4)), ('tore 3x3', grid(3, torus=True))]:
    n, E = G
    for mode in ('blocs', 'valeurs'):
        s0 = code_B(G, charge(n), circle=mode); s1 = code_B(G, charge(n, [0]), circle=mode)
        print(name, mode, '1-WL', wl([s0, s1], 1), '2-WL', wl([s0, s1], 2), flush=True)
