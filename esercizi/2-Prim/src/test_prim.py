# Test del programma Prim.
# Si lancia con:  python3 test_prim.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

import os
import tempfile

from prim import crea_grafo_vuoto, aggiungi_arco, prim, leggi_grafo, scrivi_albero


def costo_totale(N, dist, s):
    # Somma dei costi degli archi dell'albero (dist[v] = costo dell'arco parent[v]-v)
    totale = 0
    for v in range(N):
        if v != s:
            totale = totale + dist[v]
    return totale


# 1) Esempio del CLRS riportato nelle dispense (nodi a..i numerati 0..8).
#    L'albero di ricoprimento minimo ha costo 37.
N = 9
adiacenti = crea_grafo_vuoto(N)
archi = [(0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7), (2, 5, 4), (2, 8, 2),
         (3, 4, 9), (3, 5, 14), (4, 5, 10), (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7)]
for (u, v, c) in archi:
    aggiungi_arco(adiacenti, u, v, c)

parent, dist = prim(N, adiacenti, 0)
assert costo_totale(N, dist, 0) == 37
assert parent[0] is None
# Tutti gli altri nodi hanno un padre: l'albero ha N-1 archi
for v in range(1, N):
    assert parent[v] is not None

# 2) Ogni arco e' memorizzato in entrambe le liste di adiacenza
assert [1, 4] in adiacenti[0]
assert [0, 4] in adiacenti[1]

# 3) Grafo con un solo nodo: nessun arco nell'albero
parent, dist = prim(1, crea_grafo_vuoto(1), 0)
assert parent == [None]

# 4) Triangolo: si scarta l'arco piu' costoso
adiacenti = crea_grafo_vuoto(3)
aggiungi_arco(adiacenti, 0, 1, 1.0)
aggiungi_arco(adiacenti, 1, 2, 2.0)
aggiungi_arco(adiacenti, 0, 2, 5.0)
parent, dist = prim(3, adiacenti, 0)
assert parent == [None, 0, 1]
assert costo_totale(3, dist, 0) == 3.0

# 5) Lettura da file e scrittura dell'albero nello stesso formato
cartella = tempfile.mkdtemp()
nome_input = os.path.join(cartella, "grafo.txt")
nome_output = os.path.join(cartella, "albero.txt")
f = open(nome_input, "w")
f.write("3\n0 1 1.5\n1 2 2.25\n0 2 9.0\n")
f.close()

N, adiacenti = leggi_grafo(nome_input)
assert N == 3
parent, dist = prim(N, adiacenti, 0)
scrivi_albero(nome_output, N, parent, dist)

f = open(nome_output, "r")
righe = f.read().split("\n")
f.close()
assert righe[0] == "3"
assert righe[1] == "0 1 1.5"
assert righe[2] == "1 2 2.25"

print("Tutti i test sono passati.")
