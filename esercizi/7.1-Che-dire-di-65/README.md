# Compito 7.1 – Che dire di 65? (Verri)

Testo: `../../materiale/noteAR2026.pdf`, capitolo 7 "Test di primalità", Compito 7.1 (p. 29).

**Cosa fare (in sintesi):**
- rispondere alle domande in fondo al capitolo;
- determinare l'output di MCPrimalityTest(65) per a = 2, …, 63;
- verificare che H(65) è un sottogruppo di Z*_65;
- trovare un MR-testimone **banale** e uno **non banale** del fatto che 65 è composto.

Precisazione del docente (21/5): nell'esempio 7.3, {1, 8, 14, 18, 47, 51, 57, 64} non è H65 ma un suo sottogruppo proprio. Entrambe le interpretazioni sono difendibili.

**Elaborato:** una relazione sui risultati, con la struttura usuale: (a) problema, (b) algoritmo, (c) risultati.

File da caricare: `CognomeNome.pdf`, nel modulo "Che dire di 65?".

## Stato: completato

| File | Contenuto |
|---|---|
| `src/miller_rabin.py` | MCPrimalityTest (Algoritmo 7.1), MCD di Euclide, potenza modulare con quadrature successive |
| `src/test_miller_rabin.py` | test: primi piccoli, composti (9, 15, 561), bugiardi di 65, sequenze dell'Esempio 7.3 |
| `src/analisi_65.py` | output per a = 2..63, Z*_65, H(65) e verifica di sottogruppo, testimoni |
| `output/tabella_basi.txt` | una riga per base: MCD, sequenza delle quadrature, output, tipo |
| `output/risultati_65.txt` | riepilogo |
| `relazione/PicassoEugenio.pdf` | elaborato da caricare nel modulo "Che dire di 65?" |

```bash
cd esercizi/7.1-Che-dire-di-65/src
python3 test_miller_rabin.py
python3 analisi_65.py
```
