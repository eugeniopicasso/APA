# Test di MCByzantineAgreement nel caso n = 4, f = 1 (quattro amici).
# Si lancia con:  python3 test_bizantino.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

from bizantino import (CENTRO, PERIFERIA, TESTA, CROCE, T,
                       valore_maggioritario, round_mc, accordo, esegui_scenario)

P = PERIFERIA
C = CENTRO

# 1) Soglia T = 2f + 1 con f = 1
assert T == 3

# 2) Maggioranza 3 a 1: valore maggioritario e tally = 3
assert valore_maggioritario([P, P, C, P]) == (P, 3)
assert valore_maggioritario([C, C, C, P]) == (C, 3)

# 3) Pareggio 2 a 2: per il testo del compito vince il centro, tally = 2
assert valore_maggioritario([P, P, C, C]) == (C, 2)

# 4) Unanimita': tally = 4
assert valore_maggioritario([P, P, P, P]) == (P, 4)

# 5) Situazione iniziale (P, P, C) e il dispettoso manda periferia a tutti:
#    tutti vedono 3 periferia su 4 e scelgono periferia, qualunque sia la moneta
assert round_mc([P, P, C], [P, P, P], TESTA) == [P, P, P]
assert round_mc([P, P, C], [P, P, P], CROCE) == [P, P, P]

# 6) Il dispettoso manda centro a tutti: tutti in pareggio, decide la moneta
assert round_mc([P, P, C], [C, C, C], TESTA) == [C, C, C]
assert round_mc([P, P, C], [C, C, C], CROCE) == [P, P, P]

# 7) Messaggi misti e testa: ognuno finisce sul valore ricevuto dal dispettoso
assert round_mc([P, P, C], [P, C, C], TESTA) == [P, C, C]

# 8) Una volta raggiunto, l'accordo non cambia piu' (qualunque messaggio e moneta)
for m1 in [P, C]:
    for m2 in [P, C]:
        for m3 in [P, C]:
            for moneta in [TESTA, CROCE]:
                assert round_mc([C, C, C], [m1, m2, m3], moneta) == [C, C, C]
                assert round_mc([P, P, P], [m1, m2, m3], moneta) == [P, P, P]

# 9) accordo() riconosce i tre bit uguali
assert accordo([C, C, C])
assert not accordo([P, C, C])

# 10) Uno scenario di due round: lo stato dopo ogni round
stati = esegui_scenario([P, P, C], [([P, C, C], TESTA), ([C, C, C], CROCE)])
assert stati == [[P, P, C], [P, C, C], [C, C, C]]

print("Tutti i test sono passati.")
