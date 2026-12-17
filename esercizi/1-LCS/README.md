# Compito 1 – Longest Common Subsequence (Puppo)

Testo: `../../materiale/compiti_prima_parte/1-LCS.pdf`. Teoria: dispense §2.1.2, CLRS §15.4.

**Cosa fare:** implementare LCS (linguaggio a scelta). Input: due stringhe lette da **due file distinti**; output: la LCS scritta su un **terzo file**.

**Dati forniti (`data/`):** `dna_sequence_100.txt`, `dna_sequence_200.txt`, `code_snippet_1.py`, `code_snippet_2.py`.

**Da consegnare:**
1. Relazione di 1-3 pagine: problema, algoritmo, dettagli implementativi.
2. Le soluzioni almeno per i file forniti (in `output/`).

Consegna nel modulo "Consegna compiti prima parte" e stampa da portare all'orale.

## Stato: completato

| File | Contenuto |
|---|---|
| `src/lcs.py` | il programma (matrici L e R, ricostruzione all'indietro) |
| `src/test_lcs.py` | test: esempio delle dispense (ACAB) e casi limite |
| `output/lcs_dna.txt` | LCS delle sequenze di DNA (85 caratteri) |
| `output/lcs_code.txt` | LCS dei due file Python (251 caratteri) |
| `relazione/relazione_LCS.pdf` | relazione (2 pagine) |

```bash
cd esercizi/1-LCS
python3 src/test_lcs.py
python3 src/lcs.py data/dna_sequence_100.txt data/dna_sequence_200.txt output/lcs_dna.txt
python3 src/lcs.py data/code_snippet_1.py data/code_snippet_2.py output/lcs_code.txt
```
