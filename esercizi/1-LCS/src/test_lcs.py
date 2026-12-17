# Test del programma LCS.
# Si lancia con:  python3 test_lcs.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

from lcs import calcola_tabelle, ricostruisci_lcs


def lcs_di(X, Y):
    # Funzione di comodo: calcola le tabelle e ricostruisce la LCS
    m = len(X)
    n = len(Y)
    L, R = calcola_tabelle(X, Y)
    return ricostruisci_lcs(X, R, m, n)


# 1) Esempio delle dispense (p. 33): righe BACATBA, colonne ATCBAB.
#    La tabella delle dispense ha lunghezza 4 e, seguendo le frecce
#    dall'ultima casella, si ottiene ACAB.
X = "BACATBA"
Y = "ATCBAB"
L, R = calcola_tabelle(X, Y)
assert L[7][6] == 4
assert lcs_di(X, Y) == "ACAB"

# 2) Prima riga e prima colonna della matrice L valgono 0
for j in range(len(Y) + 1):
    assert L[0][j] == 0
for i in range(len(X) + 1):
    assert L[i][0] == 0

# 3) Una delle due stringhe e' vuota: la LCS e' vuota
assert lcs_di("", "ABC") == ""
assert lcs_di("ABC", "") == ""

# 4) Nessun carattere in comune: la LCS e' vuota
assert lcs_di("AAA", "BBB") == ""

# 5) Stringhe uguali: la LCS e' la stringa stessa
assert lcs_di("GATTACA", "GATTACA") == "GATTACA"

# 6) Anche spazi e "a capo" sono caratteri come gli altri
assert lcs_di("a b\nc", "ab\nc") == "ab\nc"

print("Tutti i test sono passati.")
