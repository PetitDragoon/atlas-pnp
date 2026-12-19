"""Cas plus couteux : 3-WL sur Petersen, tore 4x4 (tw et 2-WL). Lancer : python3 -B extra.py"""
import time
from wl import *
V, E = petersen()
t = time.time(); print('petersen 3-WL', wl3([code_B(V, E, {}), code_B(V, E, {0: 1})]), round(time.time() - t), 's')
V, E = torus(4)
t = time.time(); print('tore4 tw =', treewidth(V, E), round(time.time() - t), 's')
t = time.time(); print('tore4 2-WL', wl2([code_B(V, E, {}), code_B(V, E, {(0, 0): 1})]), round(time.time() - t), 's')
