# Compito 7.1 - Che dire di 65?
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Implementazione dell'Algoritmo 7.1 MCPrimalityTest(n) (test di Miller-Rabin)
# delle note "Algoritmi randomizzati" (A. Verri), con le funzioni di supporto:
#   - mcd: massimo comun divisore (algoritmo di Euclide)
#   - potenza_modulare: a^e (mod n) con quadrature successive
#   - scomponi: riscrittura n - 1 = q * 2^s con q dispari (Osservazione 7.3)

import random


PROBABILMENTE_PRIMO = "probabilmente primo"
COMPOSTO = "composto"


def mcd(a, b):
    # Massimo comun divisore con l'algoritmo di Euclide:
    # MCD(a, b) = MCD(b, a mod b), finche' il secondo numero diventa 0
    while b != 0:
        resto = a % b
        a = b
        b = resto
    return a


def potenza_modulare(a, e, n):
    # Calcola a^e (mod n) senza calcolare a^e per intero, che sarebbe enorme.
    # Si scorre l'esponente in binario: a ogni passo la base viene elevata al
    # quadrato (a, a^2, a^4, a^8, ...) e, se il bit corrente dell'esponente e' 1,
    # la si moltiplica nel risultato. Tutte le operazioni sono fatte modulo n.
    risultato = 1 % n
    base = a % n
    while e > 0:
        if e % 2 == 1:
            risultato = (risultato * base) % n
        base = (base * base) % n
        e = e // 2
    return risultato


def scomponi(n):
    # Passi 1-3 dell'algoritmo: scrive n - 1 = q * 2^s con q dispari.
    # Restituisce la coppia (s, q).
    s = 0
    q = n - 1
    while q % 2 == 0:
        s = s + 1
        q = q // 2
    return s, q


def mc_primality_test_base(n, a):
    # Passi 5-8 dell'Algoritmo 7.1 con la base a gia' scelta (n dispari, n >= 3).
    # Restituisce la coppia (esito, sequenza), dove sequenza contiene a^q e
    # i valori ottenuti con le quadrature successive, tutti modulo n.
    s, q = scomponi(n)

    # Passo 5: x = a^q (mod n)
    x = potenza_modulare(a, q, n)
    sequenza = [x]

    # Passo 6: se x = 1 oppure x = -1 (cioe' n - 1), n e' probabilmente primo
    if x == 1 or x == n - 1:
        return PROBABILMENTE_PRIMO, sequenza

    # Passo 7: quadrature successive; se si incontra -1, n e' probabilmente primo
    while s - 1 >= 0:
        x = (x * x) % n
        sequenza.append(x)
        if x == n - 1:
            return PROBABILMENTE_PRIMO, sequenza
        s = s - 1

    # Passo 8: la sequenza non e' di nessuna delle due forme possibili per un primo
    return COMPOSTO, sequenza


def mc_primality_test(n):
    # Algoritmo 7.1 completo: la base a e' campionata uniformemente a caso
    # in {2, 3, ..., n - 2} (passo 4). Restituisce la coppia (esito, a).
    a = random.randint(2, n - 2)
    esito, sequenza = mc_primality_test_base(n, a)
    return esito, a
