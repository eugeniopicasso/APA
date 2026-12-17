# Compito 1 – LCS: design breve

**Scopo:** completare il Compito 1 (Puppo): programma LCS, soluzioni sui file forniti e relazione di 1-3 pagine.

**Vincoli (dall'utente):** codice pulito e di livello base, che usa solo ciò che si è visto nel corso, segue lo pseudocodice delle dispense (§2.1.2) ed è commentato in modo chiaro.

**Approcci considerati:**
- Python base che ricalca lo pseudocodice (matrici L e R): **scelto**. È leggibile e ha gli stessi nomi delle dispense.
- C o Java: più vicini alla sintassi dello pseudocodice, ma più verbosi. Scartati, l'utente ha approvato Python.
- Ricorsione con memoization: non è l'approccio bottom-up presentato a lezione. Scartato.

**Design:**
- `src/lcs.py` contiene:
  - `leggi_file`: legge il file intero, "a capo" compresi;
  - `calcola_tabelle(X, Y)`: restituisce L (lunghezze) e R (frecce "diag"/"sx"/"su"); a parità si sceglie "su", come nelle dispense;
  - `ricostruisci_lcs(X, R, m, n)`: un `while` all'indietro da (m, n);
  - `main`: lanciato con `python3 lcs.py file1 file2 file_output`, scrive la LCS sul file e stampa le lunghezze.
- `src/test_lcs.py`: l'esempio delle dispense (BACATBA / ATCBAB) deve dare ACAB; più casi limite (stringa vuota, nessun carattere comune, stringhe uguali).
- Output: `output/lcs_dna.txt` e `output/lcs_code.txt`.
- Relazione: `relazione/relazione_LCS.md` e il PDF (l'utente ha confermato con i docenti che si può fare con l'AI).
