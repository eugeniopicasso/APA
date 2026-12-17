# Compito 1 - Longest Common Subsequence (LCS)
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Il programma legge due stringhe da due file, calcola una loro
# sottosequenza comune di lunghezza massima (LCS) con la programmazione
# dinamica e la scrive su un terzo file.
#
# L'algoritmo segue quello delle dispense (Sezione 2.1.2):
#   - matrice L delle lunghezze, di dimensione (m+1) x (n+1)
#   - matrice R dei riferimenti ("frecce"), della stessa dimensione
#   - ricostruzione all'indietro della LCS partendo dalla casella (m, n)
#
# Uso:  python3 lcs.py file_input_1 file_input_2 file_output

import sys


# Valori convenzionali usati nella matrice R per le tre frecce
DIAG = "diag"   # freccia diagonale: X[i] = Y[j], il carattere fa parte della LCS
SX = "sx"       # freccia verso sinistra: si prosegue dalla casella (i, j-1)
SU = "su"       # freccia verso l'alto: si prosegue dalla casella (i-1, j)


def leggi_file(nome_file):
    # Legge tutto il contenuto del file e lo restituisce come stringa.
    # Spazi e "a capo" restano nella stringa: per l'algoritmo sono
    # caratteri come tutti gli altri.
    f = open(nome_file, "r")
    testo = f.read()
    f.close()
    return testo


def scrivi_file(nome_file, testo):
    # Scrive la stringa testo nel file indicato (sovrascrivendolo)
    f = open(nome_file, "w")
    f.write(testo)
    f.close()


def calcola_tabelle(X, Y):
    # Costruisce le matrici L (lunghezze) e R (frecce) come nelle dispense.
    # L[i][j] = lunghezza della LCS tra i prefissi X[1..i] e Y[1..j]
    #
    # Nota sugli indici: nelle dispense le stringhe sono indicizzate da 1,
    # in Python da 0. Il carattere X(i) delle dispense e' quindi X[i-1].
    m = len(X)
    n = len(Y)

    # Creo le due matrici (m+1) x (n+1): L piena di 0, R vuota (None)
    L = []
    R = []
    for i in range(m + 1):
        L.append([0] * (n + 1))
        R.append([None] * (n + 1))

    # Caso base: prima colonna e prima riga a 0
    # (la LCS con una sequenza vuota e' vuota)
    for i in range(m + 1):
        L[i][0] = 0
    for j in range(n + 1):
        L[0][j] = 0

    # Riempio la tabella riga per riga
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                # Caratteri uguali: allungo di 1 la LCS di (i-1, j-1)
                L[i][j] = L[i - 1][j - 1] + 1
                R[i][j] = DIAG
            elif L[i][j - 1] > L[i - 1][j]:
                # Caratteri diversi: prendo la piu' lunga tra sinistra e sopra
                L[i][j] = L[i][j - 1]
                R[i][j] = SX
            else:
                # In caso di parita' si sceglie la casella sopra (come nelle dispense)
                L[i][j] = L[i - 1][j]
                R[i][j] = SU

    return L, R


def ricostruisci_lcs(X, R, m, n):
    # Ricostruisce la LCS partendo dall'ultima casella (m, n) e seguendo
    # le frecce all'indietro fino a raggiungere la prima riga o la prima colonna.
    # Ogni freccia diagonale corrisponde a un carattere della LCS.
    # I caratteri si trovano dall'ultimo al primo, quindi alla fine
    # la lista va rovesciata.
    caratteri = []
    i = m
    j = n
    while i > 0 and j > 0:
        if R[i][j] == DIAG:
            caratteri.append(X[i - 1])
            i = i - 1
            j = j - 1
        elif R[i][j] == SX:
            j = j - 1
        else:
            i = i - 1

    caratteri.reverse()
    return "".join(caratteri)


def main():
    # Controllo che siano stati passati i tre nomi di file
    if len(sys.argv) != 4:
        print("Uso: python3 lcs.py file_input_1 file_input_2 file_output")
        return

    X = leggi_file(sys.argv[1])
    Y = leggi_file(sys.argv[2])
    m = len(X)
    n = len(Y)

    L, R = calcola_tabelle(X, Y)
    risultato = ricostruisci_lcs(X, R, m, n)

    scrivi_file(sys.argv[3], risultato)

    # Riepilogo a video
    print("Lunghezza prima stringa  (m):", m)
    print("Lunghezza seconda stringa (n):", n)
    print("Lunghezza della LCS  L[m][n]:", L[m][n])
    print("LCS scritta nel file:", sys.argv[3])


# Il main viene eseguito solo se il file e' lanciato come programma
# (e non quando viene importato, ad esempio dal file di test)
if __name__ == "__main__":
    main()
