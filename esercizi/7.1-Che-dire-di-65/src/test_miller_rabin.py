# Test del test di primalita' di Miller-Rabin (MCPrimalityTest).
# Si lancia con:  python3 test_miller_rabin.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

from miller_rabin import (mcd, potenza_modulare, scomponi, mc_primality_test_base,
                          mc_primality_test, PROBABILMENTE_PRIMO, COMPOSTO)

# 1) Massimo comun divisore (algoritmo di Euclide)
assert mcd(65, 5) == 5
assert mcd(65, 13) == 13
assert mcd(65, 2) == 1
assert mcd(48, 18) == 6

# 2) Potenza modulare: confronto con il calcolo diretto su numeri piccoli
for a in range(0, 20):
    for e in range(0, 20):
        assert potenza_modulare(a, e, 65) == (a ** e) % 65
assert potenza_modulare(2, 64, 65) == 16

# 3) Scomposizione n - 1 = q * 2^s con q dispari
assert scomponi(65) == (6, 1)       # 64 = 1 * 2^6
assert scomponi(7) == (1, 3)        # 6 = 3 * 2^1
assert scomponi(561) == (4, 35)     # 560 = 35 * 2^4

# 4) Per n primo ogni base da' "probabilmente primo" (domanda d'esame 7c con n = 7)
for n in [7, 11, 13, 101]:
    for a in range(2, n - 1):
        esito, sequenza = mc_primality_test_base(n, a)
        assert esito == PROBABILMENTE_PRIMO

# 5) Numeri composti: esistono basi testimoni
for n in [9, 15, 561]:
    testimoni = 0
    for a in range(2, n - 1):
        esito, sequenza = mc_primality_test_base(n, a)
        if esito == COMPOSTO:
            testimoni = testimoni + 1
    assert testimoni > 0

# 6) Per 65 i bugiardi tra 2 e 63 sono esattamente 8, 18, 47, 57
bugiardi = []
for a in range(2, 64):
    esito, sequenza = mc_primality_test_base(65, a)
    if esito == PROBABILMENTE_PRIMO:
        bugiardi.append(a)
assert bugiardi == [8, 18, 47, 57]

# 7) Sequenze delle quadrature dell'Esempio 7.3
assert mc_primality_test_base(65, 8) == (PROBABILMENTE_PRIMO, [8, 64])
assert mc_primality_test_base(65, 14) == (COMPOSTO, [14, 1, 1, 1, 1, 1, 1])

# 8) Versione con base casuale: su un primo risponde sempre "probabilmente primo"
for prova in range(20):
    esito, a = mc_primality_test(101)
    assert esito == PROBABILMENTE_PRIMO
    assert 2 <= a <= 99

print("Tutti i test sono passati.")
