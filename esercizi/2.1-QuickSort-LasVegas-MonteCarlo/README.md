# Compito 2.1 – LVQuickSort e MCQuickSort (Verri)

Testo: `../../materiale/noteAR2026.pdf`, capitolo 2 "Ordinamento", Compito 2.1 (p. 9).

**Cosa fare (in sintesi):**
- saper rispondere alle domande in fondo al capitolo;
- costruire una sequenza S con |S| = 10^4;
- implementare LVQuickSort e contare i confronti in ogni run;
- calcolare la media empirica µ̂ e fare un istogramma delle frequenze, segnando µ̂ e 2µ̂;
- confrontare la disuguaglianza di Markov (3) con la stima empirica (4) P(X ≥ 2µ̂) ≤ ε, con ε = 10^-5 (le note parlano di 10^5 run);
- usando (4) al posto di (3), calcolare la probabilità che MCQuickSort(S, 3) ordini S e confrontarla con 7/8.

**Elaborato:** descrivi a parole (a) il problema, (b) come funzionano LVQuickSort e MCQuickSort(S, 3), (c) i risultati.

File da caricare: `CognomeNome.pdf`, nel modulo "Compito 2.1".

## Stato: completato

| File | Contenuto |
|---|---|
| `src/quicksort.py` | LVQuickSort (Algoritmo 2.1) e MCQuickSort (Algoritmo 2.2), con contatore dei confronti |
| `src/test_quicksort.py` | test: ordinamento corretto, numero di confronti, interruzione, successo/fallimento di MC |
| `src/esperimento.py` | 10^5 run su \|S\| = 10^4, statistiche, Markov contro stima empirica, prove di MCQuickSort(S, 3) |
| `src/istogramma.py` | istogramma con µ e 2µ (usa matplotlib, solo per il grafico) |
| `output/confronti.txt` | confronti di ogni run |
| `output/risultati.txt` | riepilogo numerico |
| `output/istogramma.png` | istogramma |
| `relazione/PicassoEugenio.pdf` | elaborato da caricare nel modulo "Compito 2.1" |

```bash
cd esercizi/2.1-QuickSort-LasVegas-MonteCarlo/src
python3 test_quicksort.py
python3 esperimento.py            # circa 30 minuti; per una prova veloce: python3 esperimento.py 200
../../../.venv/bin/python istogramma.py
```

matplotlib si installa una volta sola, dalla cartella `APA`:

```bash
python3 -m venv .venv && .venv/bin/pip install matplotlib
```
