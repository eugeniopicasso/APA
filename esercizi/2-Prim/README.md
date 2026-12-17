# Compito 2 – Algoritmo di Prim (Puppo)

Testo: `../../materiale/compiti_prima_parte/2-Prim.pdf`. Teoria: dispense §3.5.1, CLRS §23.2.

**Cosa fare:** implementare Prim per l'MST di un grafo pesato non orientato. Input da file, output (l'albero) su un secondo file **nello stesso formato**.

**Formato:** prima riga `N` (nodi numerati 0..N-1), poi una riga per arco `i j costo`.

**Note del docente:**
- usare liste di adiacenza; l'arco (i, j) va in entrambe le liste, con il costo;
- non implementare a mano la coda con priorità: usare quella della libreria;
- per il cambio di priorità: approccio *lazy* (reinserire e scartare gli elementi obsoleti) oppure una libreria con decrease-key (`heapdict` in Python, boost in C++).

**Dati forniti (`data/`):** `Grafo-10-30.txt`, `Grafo-30-150.txt`.

**Da consegnare:**
1. Relazione di 1-3 pagine: problema, algoritmo, dettagli implementativi.
2. Le soluzioni almeno per i file forniti (in `output/`).

Consegna nel modulo "Consegna compiti prima parte" e stampa da portare all'orale.

## Stato: completato

| File | Contenuto |
|---|---|
| `src/prim.py` | il programma (liste di adiacenza, coda `heapq` con approccio lazy) |
| `src/test_prim.py` | test: esempio CLRS delle dispense (costo 37) e casi semplici |
| `output/MST-10-30.txt` | MST del grafo con 10 nodi (9 archi, costo 20.98) |
| `output/MST-30-150.txt` | MST del grafo con 30 nodi (29 archi, costo 62.53) |
| `relazione/relazione_Prim.pdf` | relazione (2 pagine) |

```bash
cd esercizi/2-Prim
python3 src/test_prim.py
python3 src/prim.py data/Grafo-10-30.txt output/MST-10-30.txt
python3 src/prim.py data/Grafo-30-150.txt output/MST-30-150.txt
```
