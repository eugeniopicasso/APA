# Compito 8.2 – File piccoli ma non troppo piccoli (Verri)

Testo: `../../materiale/noteAR2026.pdf`, capitolo 8 "Verifiche di uguaglianza", Compito 8.2 (p. 33). Su AulaWeb è indicato come "compito 82".

**Cosa fare (in sintesi):**
- rispondere alle domande in fondo al capitolo;
- prendere un file `a` di 30 bit e un primo `p` scelto a caso tra 2 e 900;
- trovare tutti i file `b` per cui MCStringEqualityVerifier(a, b), usando sempre quel `p`, risponde "probabilmente uguali";
- calcolare la probabilità che il tuo primo sia lo stesso usato in un'altra relazione.

**Elaborato:** descrivi a parole (a) il problema, (b) come funziona MCStringEqualityVerifier, (c) i risultati.

File da caricare: `CognomeNome.pdf`, nel modulo "File piccolo ma non troppo piccoli".

## Stato: completato

| File | Contenuto |
|---|---|
| `src/fingerprint.py` | MCStringEqualityVerifier (Algoritmo 8.2), crivello di Eratostene, impronte, elenco dei file b |
| `src/test_fingerprint.py` | test: crivello (π(900) = 154), conversioni binarie, algoritmo, confronto a forza bruta su file di 10 bit |
| `src/compito_82.py` | sceglie a e p, conta tutti i file b, analizza l'errore e la probabilità del primo uguale |
| `output/file_a.txt` | il file a (30 bit) |
| `output/risultati_82.txt` | riepilogo dei risultati |
| `relazione/PicassoEugenio.pdf` | elaborato da caricare nel modulo "File piccolo ma non troppo piccoli" |

```bash
cd esercizi/8.2-File-piccoli-ma-non-troppo/src
python3 test_fingerprint.py
python3 compito_82.py
```
