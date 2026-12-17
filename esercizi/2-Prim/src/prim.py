# Compito 2 - Algoritmo di Prim
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Il programma legge da file un grafo pesato non orientato, calcola un
# albero di ricoprimento di costo minimo (MST) con l'algoritmo di Prim e
# lo scrive su un secondo file, nello stesso formato dell'input.
#
# L'algoritmo segue lo pseudocodice Prim(G, s) delle dispense (Sezione 3.5.1).
# Il grafo e' memorizzato con liste di adiacenza.
#
# Formato dei file:
#   prima riga:      N  (numero di nodi, numerati da 0 a N-1)
#   righe seguenti:  u v costo   (un arco non orientato per riga)
#
# Uso:  python3 prim.py file_grafo file_output

import sys
import heapq   # coda con priorita' (heap) della libreria standard di Python


INFINITO = float("inf")


def crea_grafo_vuoto(N):
    # Crea le liste di adiacenza di un grafo con N nodi e nessun arco:
    # adiacenti[u] sara' la lista dei vicini di u
    adiacenti = []
    for u in range(N):
        adiacenti.append([])
    return adiacenti


def aggiungi_arco(adiacenti, u, v, costo):
    # Il grafo e' non orientato: l'arco (u, v) va memorizzato in entrambe
    # le liste di adiacenza, insieme al suo costo.
    # Ogni elemento della lista e' una coppia [vicino, costo].
    adiacenti[u].append([v, costo])
    adiacenti[v].append([u, costo])


def leggi_grafo(nome_file):
    # Legge il grafo dal file e restituisce N e le liste di adiacenza
    f = open(nome_file, "r")
    righe = f.read().split("\n")
    f.close()

    N = int(righe[0])
    adiacenti = crea_grafo_vuoto(N)

    for i in range(1, len(righe)):
        parti = righe[i].split()
        if len(parti) == 3:          # salto eventuali righe vuote
            u = int(parti[0])
            v = int(parti[1])
            costo = float(parti[2])
            aggiungi_arco(adiacenti, u, v, costo)

    return N, adiacenti


def prim(N, adiacenti, s):
    # Algoritmo di Prim a partire dal nodo s.
    # Restituisce due array:
    #   parent[v] = nodo a cui v e' collegato nell'albero (None per la radice s)
    #   dist[v]   = costo dell'arco (parent[v], v), cioe' la "distanza" di v dall'albero
    #
    # Coda con priorita': heapq non permette di cambiare la priorita' di un
    # elemento gia' in coda (changePriority dello pseudocodice). Si usa quindi
    # l'approccio "lazy" suggerito nel testo del compito: quando dist[v]
    # migliora, si rimette in coda v con la nuova priorita'; quando si estrae
    # un nodo gia' visitato (elemento con priorita' obsoleta), lo si scarta.

    visitato = [False] * N     # nodi gia' nell'albero ("neri")
    dist = [INFINITO] * N      # distanza di ogni nodo dall'albero costruito
    parent = [None] * N        # padre di ogni nodo nell'albero

    dist[s] = 0
    Q = []                     # heap vuoto: contiene coppie (priorita', nodo)
    heapq.heappush(Q, (0, s))

    while len(Q) > 0:
        # Estraggo il nodo a distanza minima dall'albero
        (d, u) = heapq.heappop(Q)

        if visitato[u]:
            # Elemento obsoleto: u e' gia' stato aggiunto all'albero
            continue

        visitato[u] = True     # u diventa nero

        # Aggiorno i vicini di u non ancora visitati
        for (v, costo) in adiacenti[u]:
            if not visitato[v] and costo < dist[v]:
                parent[v] = u
                dist[v] = costo
                heapq.heappush(Q, (dist[v], v))   # al posto di changePriority

    return parent, dist


def scrivi_albero(nome_file, N, parent, dist):
    # Scrive l'albero nello stesso formato dell'input:
    # prima N, poi un arco "parent[v] v costo" per ogni nodo v diverso dalla radice
    f = open(nome_file, "w")
    f.write(str(N) + "\n")
    for v in range(N):
        if parent[v] is not None:
            f.write(str(parent[v]) + " " + str(v) + " " + str(dist[v]) + "\n")
    f.close()


def main():
    # Controllo che siano stati passati i due nomi di file
    if len(sys.argv) != 3:
        print("Uso: python3 prim.py file_grafo file_output")
        return

    N, adiacenti = leggi_grafo(sys.argv[1])

    s = 0                      # nodo di partenza (la scelta e' arbitraria)
    parent, dist = prim(N, adiacenti, s)

    scrivi_albero(sys.argv[2], N, parent, dist)

    # Riepilogo a video: numero di archi e costo totale dell'albero
    numero_archi = 0
    costo_totale = 0
    for v in range(N):
        if parent[v] is not None:
            numero_archi = numero_archi + 1
            costo_totale = costo_totale + dist[v]

    print("Nodi del grafo:", N)
    print("Archi dell'albero:", numero_archi)
    print("Costo totale dell'albero:", round(costo_totale, 2))
    print("Albero scritto nel file:", sys.argv[2])

    # Se il grafo non e' connesso, Prim ricopre solo i nodi raggiungibili da s
    if numero_archi != N - 1:
        print("Attenzione: il grafo non e' connesso, l'albero non ricopre tutti i nodi.")


# Il main viene eseguito solo se il file e' lanciato come programma
# (e non quando viene importato, ad esempio dal file di test)
if __name__ == "__main__":
    main()
