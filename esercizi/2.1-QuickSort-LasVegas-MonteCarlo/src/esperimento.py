# Compito 2.1 - Esperimento su LVQuickSort e MCQuickSort
#
# 1. Costruisce una sequenza S con |S| = 10^4 (i numeri da 1 a n mescolati)
# 2. Esegue R = 10^5 run di LVQuickSort(S) e conta i confronti di ogni run
# 3. Calcola la media empirica mu e le altre statistiche
# 4. Confronta la disuguaglianza di Markov (3) con la stima empirica (4)
# 5. Calcola la probabilita' di successo di MCQuickSort(S, 3) e lo prova
#
# Uso:  python3 esperimento.py [numero_di_run]
#       (senza argomento esegue 100000 run: circa mezz'ora)
#
# Output (nella cartella output/):
#   confronti.txt  numero di confronti di ogni run, uno per riga
#   risultati.txt  riepilogo dei risultati (stampato anche a video)

import sys
import math
import random

from quicksort import lv_quicksort, mc_quicksort, INFINITO


n = 10000          # dimensione della sequenza S
EPSILON = 1e-5     # soglia della disuguaglianza (4)
K = 3              # numero di run di MCQuickSort(S, k)
PROVE_MC = 1000    # quante volte si esegue MCQuickSort(S, 3) per provarlo


def valore_atteso_teorico(n):
    # Valore atteso esatto dei confronti, dalla formula (2) delle note:
    #   E[X] = somma su i<j di 2 / (j - i + 1)
    # Le coppie con j - i = d sono n - d, quindi basta un solo ciclo su d.
    totale = 0
    for d in range(1, n):
        totale = totale + (n - d) * 2 / (d + 1)
    return totale


def main():
    R = 100000
    if len(sys.argv) == 2:
        R = int(sys.argv[1])

    # Seme fisso: rieseguendo il programma si ottengono gli stessi risultati
    random.seed(2026)

    # 1. Sequenza S: i numeri da 1 a n in ordine casuale (tutti diversi)
    S = list(range(1, n + 1))
    random.shuffle(S)
    ordinata = list(range(1, n + 1))

    # 2. R run di LVQuickSort(S); la sequenza S e' sempre la stessa,
    #    cambia solo la scelta casuale dei pivot
    confronti = []
    for r in range(R):
        contatore = [0]
        risultato = lv_quicksort(S, contatore, INFINITO)
        if risultato != ordinata:
            print("Errore: sequenza non ordinata al run", r)
            return
        confronti.append(contatore[0])
        if (r + 1) % 10000 == 0:
            print("Run eseguiti:", r + 1, flush=True)

    f = open("../output/confronti.txt", "w")
    for x in confronti:
        f.write(str(x) + "\n")
    f.close()

    # 3. Statistiche della distribuzione empirica
    mu = sum(confronti) / R                       # media empirica
    varianza = 0
    for x in confronti:
        varianza = varianza + (x - mu) ** 2
    varianza = varianza / R
    sigma = math.sqrt(varianza)                   # deviazione standard

    minimo = min(confronti)
    massimo = max(confronti)

    # Quanto la distribuzione e' concentrata vicino alla media
    entro_5 = 0
    entro_10 = 0
    oltre_2mu = 0
    for x in confronti:
        if abs(x - mu) <= 0.05 * mu:
            entro_5 = entro_5 + 1
        if abs(x - mu) <= 0.10 * mu:
            entro_10 = entro_10 + 1
        if x >= 2 * mu:
            oltre_2mu = oltre_2mu + 1

    # 4. Disuguaglianza di Markov (3) contro stima empirica (4)
    p_markov = 0.5                    # P(X >= 2 E[X]) <= 1/2
    p_empirica = oltre_2mu / R        # frequenza empirica di X >= 2 mu

    # 5. MCQuickSort(S, 3): fallisce solo se tutti e 3 i run superano 2 mu.
    #    I run sono indipendenti, quindi P(fallimento) = p^3.
    successo_markov = 1 - p_markov ** K          # 1 - 1/8 = 7/8
    successo_empirico = 1 - EPSILON ** K         # usando la (4): p <= epsilon

    # Prova pratica di MCQuickSort(S, 3) con limite 2 mu
    successi = 0
    tentativi_usati = [0] * (K + 1)
    for prova in range(PROVE_MC):
        risultato, tentativi = mc_quicksort(S, K, 2 * mu)
        if risultato == ordinata:
            successi = successi + 1
            tentativi_usati[tentativi] = tentativi_usati[tentativi] + 1

    # Riepilogo
    righe = []
    righe.append("n = " + str(n) + ", run R = " + str(R))
    righe.append("Media empirica mu        = " + str(round(mu, 1)))
    righe.append("Valore atteso teorico    = " + str(round(valore_atteso_teorico(n), 1)) + "  (formula (2))")
    righe.append("2 n ln n (approssimato)  = " + str(round(2 * n * math.log(n), 1)))
    righe.append("Deviazione standard      = " + str(round(sigma, 1)) + "  (" + str(round(100 * sigma / mu, 2)) + "% di mu)")
    righe.append("Minimo / massimo         = " + str(minimo) + " / " + str(massimo))
    righe.append("Massimo / mu             = " + str(round(massimo / mu, 3)))
    righe.append("2 mu                     = " + str(round(2 * mu, 1)))
    righe.append("Run entro +-5% di mu     = " + str(entro_5) + " (" + str(round(100 * entro_5 / R, 2)) + "%)")
    righe.append("Run entro +-10% di mu    = " + str(entro_10) + " (" + str(round(100 * entro_10 / R, 2)) + "%)")
    righe.append("Run con X >= 2 mu        = " + str(oltre_2mu))
    righe.append("P(X >= 2 mu) empirica    = " + str(p_empirica))
    righe.append("Limite di Markov (3)     = " + str(p_markov))
    righe.append("Soglia epsilon (4)       = " + str(EPSILON) + "  -> verificata: " + str(p_empirica <= EPSILON))
    righe.append("P(successo MCQuickSort(S,3)) con Markov = 1 - (1/2)^3 = " + str(successo_markov))
    righe.append("P(successo MCQuickSort(S,3)) con (4)    = 1 - (1e-5)^3 = 1 - 1e-15")
    righe.append("Prova MCQuickSort(S,3), limite 2 mu: " + str(successi) + " successi su " + str(PROVE_MC)
                 + "; run usati: 1 -> " + str(tentativi_usati[1]) + ", 2 -> " + str(tentativi_usati[2])
                 + ", 3 -> " + str(tentativi_usati[3]))

    f = open("../output/risultati.txt", "w")
    for riga in righe:
        print(riga)
        f.write(riga + "\n")
    f.close()


if __name__ == "__main__":
    main()
