# Compito 6.2 – n = 4 e f = 1, "quattro amici" (Verri)

Testo: `../../materiale/noteAR2026.pdf`, capitolo 6 "Accordo bizantino", Compito 6.2 (p. 25).

**Cosa fare (in sintesi):** quattro amici scelgono tra un cinema in centro e uno in periferia; tre sono onesti e uno è dispettoso (faulty). In caso di pareggio si va in centro. Partendo da due onesti per la periferia e uno per il centro, mostra come i messaggi del dispettoso e gli esiti della moneta globale possano portare all'accordo **sia sul centro sia sulla periferia** (algoritmo MCByzantineAgreement).

Prima rispondi alle domande in fondo al capitolo.

**Elaborato:** descrivi a parole (a) il problema, (b) come funziona MCByzantineAgreement, (c) i risultati.

File da caricare: `CognomeNome.pdf`, nel modulo "Compito 6.2".

## Stato: completato

| File | Contenuto |
|---|---|
| `src/bizantino.py` | un round di MCByzantineAgreement (Algoritmo 6.1) per n = 4 e f = 1, tabella dei 16 casi del primo round, scenari |
| `src/test_bizantino.py` | test: maggioranza e pareggio, soglia T = 3, scenari chiave, stabilità dell'accordo |
| `output/scenari.txt` | tabella e scenari prodotti dal programma |
| `relazione/PicassoEugenio.pdf` | elaborato da caricare nel modulo "Compito 6.2" |

```bash
cd esercizi/6.2-Quattro-amici-accordo-bizantino/src
python3 test_bizantino.py
python3 bizantino.py
```
