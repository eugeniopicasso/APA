# Test di MCStringEqualityVerifier e delle funzioni di supporto.
# Si lancia con:  python3 test_fingerprint.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

from fingerprint import (primi_fino_a, da_binario, a_binario, impronta,
                         mc_string_equality_verifier_con_primo, mc_string_equality_verifier,
                         scorri_b, PROBABILMENTE_UGUALI, DIVERSI)

# 1) Crivello di Eratostene
assert primi_fino_a(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert len(primi_fino_a(900)) == 154          # pi(900) = 154
assert primi_fino_a(900)[-1] == 887

# 2) Conversione tra stringhe di bit e numeri naturali
assert da_binario("101") == 5
assert da_binario("000000000000000000000000000001") == 1
assert a_binario(5, 8) == "00000101"
assert a_binario(2 ** 30 - 1, 30) == "1" * 30
assert da_binario(a_binario(123456789, 30)) == 123456789

# 3) Impronta digitale
assert impronta(100, 7) == 2

# 4) File uguali: sempre "probabilmente uguali"
assert mc_string_equality_verifier_con_primo(12345, 12345, 101) == PROBABILMENTE_UGUALI

# 5) File diversi con impronte diverse: "diversi"
assert mc_string_equality_verifier_con_primo(10, 11, 7) == DIVERSI

# 6) File diversi ma con la stessa impronta (p divide a - b): errore del Monte Carlo
assert mc_string_equality_verifier_con_primo(10, 17, 7) == PROBABILMENTE_UGUALI

# 7) Versione con primo casuale: il primo e' tra 2 e l^2
for prova in range(20):
    esito, p = mc_string_equality_verifier(5, 5, 30)
    assert esito == PROBABILMENTE_UGUALI
    assert p in primi_fino_a(900)

# 8) Caso piccolo (file di 10 bit): confronto con la forza bruta su tutti i 1024 file
l = 10
for a in [0, 1, 513, 1023]:
    for p in [2, 3, 7, 31, 97]:
        attesi = []
        for b in range(2 ** l):
            if mc_string_equality_verifier_con_primo(a, b, p) == PROBABILMENTE_UGUALI:
                attesi.append(b)
        quanti, primi, ultimi = scorri_b(a, p, l, 2 ** l)
        assert quanti == len(attesi)
        assert primi == attesi
        assert a in primi                     # il file a stesso e' sempre tra questi

# 9) Campione: primi e ultimi k file
quanti, primi, ultimi = scorri_b(100, 7, 10, 3)
assert primi == [2, 9, 16]
assert ultimi == [1003, 1010, 1017]
assert quanti == 146

print("Tutti i test sono passati.")
