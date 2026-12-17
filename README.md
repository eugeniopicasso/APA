# APA – Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26

Repository di lavoro per i compiti a casa del corso (UniGe, AulaWeb `course/view.php?id=1012`).

- **Prima parte:** Prof. Enrico Puppo
- **Seconda parte:** Prof. Alessandro Verri

## Come funziona l'esame

1. **Compiti a casa (obbligatori, tutti e 6)**: vanno consegnati prima dell'esame e possono essere discussi all'orale.
2. **Quiz di ammissione**: 10 minuti, 8 punti, sufficienza 5/8, il giorno dell'appello.
3. **Orale** su tutto il programma. Gli argomenti con (*) servono solo per la lode.

Non c'è una prova scritta. Prossimi appelli: **11 gennaio 2027** e **5 febbraio 2027**.

## Compiti da consegnare

| # | Cartella | Docente | Testo | Dove si consegna |
|---|---|---|---|---|
| 1 | [esercizi/1-LCS](esercizi/1-LCS) | Puppo | `materiale/compiti_prima_parte/1-LCS.pdf` | Modulo "Consegna compiti prima parte" + stampa all'orale |
| 2 | [esercizi/2-Prim](esercizi/2-Prim) | Puppo | `materiale/compiti_prima_parte/2-Prim.pdf` | Modulo "Consegna compiti prima parte" + stampa all'orale |
| 3 | [esercizi/2.1-QuickSort-LasVegas-MonteCarlo](esercizi/2.1-QuickSort-LasVegas-MonteCarlo) | Verri | Note, Compito 2.1 (p. 9) | Modulo "Compito 2.1: QuickSort" |
| 4 | [esercizi/6.2-Quattro-amici-accordo-bizantino](esercizi/6.2-Quattro-amici-accordo-bizantino) | Verri | Note, Compito 6.2 (p. 25) | Modulo "Compito 6.2: quattro amici" |
| 5 | [esercizi/7.1-Che-dire-di-65](esercizi/7.1-Che-dire-di-65) | Verri | Note, Compito 7.1 (p. 29) | Modulo "Che dire di 65?" |
| 6 | [esercizi/8.2-File-piccoli-ma-non-troppo](esercizi/8.2-File-piccoli-ma-non-troppo) | Verri | Note, Compito 8.2 (p. 33) | Modulo "File piccolo ma non troppo piccoli" |

I numeri di pagina si riferiscono a `materiale/noteAR2026.pdf` (versione finale del 21 maggio 2026).

**Formato file per la seconda parte:** `CognomeNome.pdf`.

**Avvertenza dei docenti:** implementazioni e relazioni generate da AI sono riconoscibili e vengono giudicate negativamente.

### Checklist

- [x] 1 – LCS: codice, soluzioni sui file forniti, relazione 1-3 pagine (da caricare nel modulo e stampare)
- [x] 2 – Prim: codice, soluzioni sui file forniti, relazione 1-3 pagine (da caricare nel modulo e stampare)
- [x] 2.1 – QuickSort LV/MC: esperimenti, istogramma, relazione (PicassoEugenio.pdf da caricare)
- [x] 6.2 – Quattro amici: scenari di accordo su centro e su periferia, relazione (PicassoEugenio.pdf da caricare)
- [x] 7.1 – 65: output del test per a = 2..63, H(65), testimoni, relazione (PicassoEugenio.pdf da caricare)
- [x] 8.2 – File piccoli: tutti i file b che passano il test, probabilità del primo uguale, relazione (PicassoEugenio.pdf da caricare)
- [ ] Iscrizione all'appello

## Struttura

```
APA/
├── materiale/                  materiale del corso scaricato da AulaWeb (solo in locale, escluso da git)
│   ├── Dispense prima parte.pdf   note Puppo/Zucca (prima parte)
│   ├── noteAR2026.pdf             note Verri (seconda parte, algoritmi randomizzati)
│   ├── compiti_prima_parte/       testi e dati dei compiti LCS e Prim
│   └── zip_originali/             archivi originali di AulaWeb
└── esercizi/<compito>/
    ├── README.md   consegna e cosa produrre
    ├── data/       input forniti (solo prima parte)
    ├── src/        codice
    ├── output/     risultati
    └── relazione/  relazione da consegnare
```

## Programma (sintesi)

**Prima parte (Puppo):** notazioni asintotiche; complessità di algoritmi iterativi e ricorsivi (Master theorem); correttezza (induzione, invarianti); programmazione dinamica (knapsack, LCS); greedy (zaino frazionario, Huffman, convex hull/Jarvis); grafi: visite BFS/DFS, ordinamento topologico, componenti fortemente connesse, MST (Prim, Kruskal, union-find), cammini minimi (Dijkstra, Floyd-Warshall); (*) NP-completezza. Ogni sezione delle dispense termina con "Esempi di domande d'esame".

**Seconda parte (Verri):** algoritmi randomizzati Las Vegas e Monte Carlo; QuickSort randomizzato; programmazione lineare; teoria dei giochi (von Neumann, Yao); valutazione dell'albero di gioco; accordo bizantino; test di primalità di Miller-Rabin; verifiche di uguaglianza (AB = C, fingerprinting); taglio minimo. Ogni capitolo ha domande in fondo, che i compiti chiedono di saper rispondere.

> La cartella `materiale/` (PDF e testi dei docenti) resta solo in locale ed è esclusa dal repository con `.gitignore`. Va riscaricata da AulaWeb.
