# Compito 2.1 - LVQuickSort(S) e MCQuickSort(S, k)
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Implementazione dei due algoritmi del capitolo 2 delle note
# "Algoritmi randomizzati" (A. Verri):
#   - Algoritmo 2.1 LVQuickSort(S): QuickSort con pivot scelto a caso
#     (Las Vegas: il risultato e' sempre corretto, il tempo e' casuale)
#   - Algoritmo 2.2 MCQuickSort(S, k): fino a k run di LVQuickSort, ognuno
#     interrotto se supera un limite di confronti
#     (Monte Carlo: il tempo e' limitato, ma l'algoritmo puo' fallire)
#
# Il costo di un run si misura con il numero di confronti effettuati.

import random


INFINITO = float("inf")   # limite "infinito": il run non viene mai interrotto


def lv_quicksort(S, contatore, limite):
    # Ordina la sequenza S dal piu' piccolo al piu' grande (Algoritmo 2.1).
    #
    # contatore: lista con un solo elemento, contatore[0], che conta i
    #            confronti effettuati. E' una lista perche' deve essere
    #            aggiornata da tutte le chiamate ricorsive.
    # limite:    numero massimo di confronti; se viene raggiunto il run e'
    #            interrotto e la funzione restituisce None (serve a MCQuickSort).
    #            Con limite = INFINITO si ottiene il normale LVQuickSort.

    # Caso base: una sequenza con al piu' un elemento e' gia' ordinata
    if len(S) <= 1:
        return S

    # 1. Campiono il pivot s da S con probabilita' uniforme
    indice_pivot = random.randint(0, len(S) - 1)
    s = S[indice_pivot]

    # 2. Formo S< e S>= confrontando ogni numero di S (tranne s) con s
    S_minori = []
    S_maggiori_uguali = []
    for i in range(len(S)):
        if i != indice_pivot:
            if contatore[0] >= limite:
                return None             # limite raggiunto: interrompo il run
            contatore[0] = contatore[0] + 1
            if S[i] < s:
                S_minori.append(S[i])
            else:
                S_maggiori_uguali.append(S[i])

    # 3. e 4. Ordino ricorsivamente le due parti (nello stesso ordine delle note)
    ordinata_maggiori = lv_quicksort(S_maggiori_uguali, contatore, limite)
    if ordinata_maggiori is None:
        return None
    ordinata_minori = lv_quicksort(S_minori, contatore, limite)
    if ordinata_minori is None:
        return None

    # 5. Restituisco la concatenazione di S<, s e S>=
    return ordinata_minori + [s] + ordinata_maggiori


def mc_quicksort(S, k, limite):
    # Algoritmo 2.2: esegue LVQuickSort(S) fino a k volte.
    # Un run che raggiunge il limite di confronti (2 * mu nelle note) viene
    # interrotto e si passa al run successivo; il primo run che termina
    # entro il limite fornisce la sequenza ordinata.
    #
    # Restituisce la coppia (sequenza ordinata, numero di run usati);
    # se tutti i k run vengono interrotti l'algoritmo fallisce e
    # restituisce (None, k).
    for r in range(1, k + 1):
        contatore = [0]
        risultato = lv_quicksort(S, contatore, limite)
        if risultato is not None:
            return risultato, r
    return None, k
