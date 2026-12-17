# Compito 8.2 - File piccoli ma non troppo piccoli
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Implementazione dell'Algoritmo 8.2 MCStringEqualityVerifier(a, b) delle note
# "Algoritmi randomizzati" (A. Verri): verifica se due file di l bit sono uguali
# confrontando solo le loro impronte digitali f(x) = x mod p, con p primo
# campionato a caso tra 2 e l^2.

import random


PROBABILMENTE_UGUALI = "input probabilmente uguali"
DIVERSI = "input diversi"


def primi_fino_a(m):
    # Crivello di Eratostene: restituisce la lista dei numeri primi tra 2 e m.
    # Si parte supponendo tutti i numeri primi e, per ogni primo trovato,
    # si cancellano i suoi multipli.
    e_primo = [True] * (m + 1)
    e_primo[0] = False
    if m >= 1:
        e_primo[1] = False
    i = 2
    while i * i <= m:
        if e_primo[i]:
            multiplo = i * i          # i multipli piu' piccoli sono gia' stati cancellati
            while multiplo <= m:
                e_primo[multiplo] = False
                multiplo = multiplo + i
        i = i + 1

    primi = []
    for k in range(2, m + 1):
        if e_primo[k]:
            primi.append(k)
    return primi


def da_binario(stringa):
    # Legge un file (stringa di bit) come numero naturale, come fa Alice
    numero = 0
    for bit in stringa:
        numero = numero * 2 + int(bit)
    return numero


def a_binario(numero, l):
    # Scrive il numero come stringa di esattamente l bit (zeri iniziali compresi)
    bit = []
    for i in range(l):
        bit.append(str(numero % 2))
        numero = numero // 2
    bit.reverse()
    return "".join(bit)


def impronta(x, p):
    # Impronta digitale (Definizione 8.1): f(x) = x mod p
    return x % p


def mc_string_equality_verifier_con_primo(a, b, p):
    # Passi 2-4 dell'Algoritmo 8.2 con il primo p gia' scelto
    fa = impronta(a, p)        # calcolata da Alice e spedita a Bob
    fb = impronta(b, p)        # calcolata da Bob
    if abs(fa - fb) % p == 0:
        return PROBABILMENTE_UGUALI
    return DIVERSI


def mc_string_equality_verifier(a, b, l):
    # Algoritmo 8.2 completo: il primo p e' campionato uniformemente tra i primi
    # in {2, ..., l^2} (passo 1), usando una lista precalcolata con il crivello.
    # Restituisce la coppia (esito, p).
    primi = primi_fino_a(l * l)
    p = random.choice(primi)
    return mc_string_equality_verifier_con_primo(a, b, p), p


def scorri_b(a, p, l, k):
    # Elenca tutti i file b di l bit per cui l'algoritmo, con il primo p,
    # risponde "input probabilmente uguali", cioe' tutti i b con b mod p = a mod p:
    #     b = r, r + p, r + 2p, ...   con r = a mod p e b < 2^l
    # Possono essere milioni, quindi non vengono memorizzati tutti: si contano
    # e si conservano solo i primi k e gli ultimi k.
    # Restituisce la tripla (quanti, primi k, ultimi k).
    r = impronta(a, p)
    limite = 2 ** l               # i file di l bit sono i numeri da 0 a 2^l - 1
    quanti = 0
    primi = []
    ultimi = []
    b = r
    while b < limite:
        quanti = quanti + 1
        if len(primi) < k:
            primi.append(b)
        ultimi.append(b)
        if len(ultimi) > k:
            ultimi.pop(0)            # tengo solo gli ultimi k
        b = b + p
    return quanti, primi, ultimi
