# Compito 8.2 - File piccoli ma non troppo piccoli
#
# 1. Sceglie a caso un file a di l = 30 bit e un numero primo p tra 2 e l^2 = 900
# 2. Determina tutti i file b di 30 bit per cui MCStringEqualityVerifier(a, b),
#    con il primo p, risponde "input probabilmente uguali"
# 3. Analizza la probabilita' di errore dell'algoritmo per file di 30 bit
# 4. Calcola la probabilita' che il primo usato sia lo stesso di un'altra relazione
#
# Uso:  python3 compito_82.py
# Output: output/file_a.txt e output/risultati_82.txt

import math
import random

from fingerprint import (primi_fino_a, a_binario, impronta, mc_string_equality_verifier_con_primo,
                         scorri_b, PROBABILMENTE_UGUALI, DIVERSI)


l = 30                 # lunghezza dei file in bit
K = 10                 # quanti file b mostrare all'inizio e alla fine dell'elenco


def primi_che_dividono(d, primi):
    # Restituisce i primi della lista che dividono d (d > 0)
    divisori = []
    for p in primi:
        if d % p == 0:
            divisori.append(p)
    return divisori


def main():
    righe = []
    random.seed(82)    # seme fisso: rieseguendo si ottengono gli stessi a e p

    # 1. Primi tra 2 e l^2 (crivello di Eratostene) e scelta casuale di a e p
    primi = primi_fino_a(l * l)
    a = random.randint(0, 2 ** l - 1)
    p = random.choice(primi)
    r = impronta(a, p)

    f = open("../output/file_a.txt", "w")
    f.write(a_binario(a, l) + "\n")
    f.close()

    righe.append("Numeri primi tra 2 e " + str(l * l) + ": " + str(len(primi)))
    righe.append("File a (" + str(l) + " bit): " + a_binario(a, l) + "  = " + str(a))
    righe.append("Primo p campionato: " + str(p))
    righe.append("Impronta f(a) = a mod p = " + str(r))

    # 2. Tutti i file b con b mod p = a mod p
    quanti, primi_b, ultimi_b = scorri_b(a, p, l, K)
    formula = (2 ** l - 1 - r) // p + 1
    righe.append("")
    righe.append("File b con output 'probabilmente uguali': b = " + str(r) + " + k * " + str(p)
                 + ",  k = 0, 1, ..., " + str(quanti - 1))
    righe.append("Numero di file b (contati uno per uno): " + str(quanti))
    righe.append("Numero di file b (formula (2^30 - 1 - r) // p + 1): " + str(formula))
    righe.append("Frazione di tutti i 2^30 file: " + str(round(quanti / 2 ** l, 6)) + "  (circa 1/p = "
                 + str(round(1 / p, 6)) + ")")
    righe.append("Il file a stesso e' tra questi (k = " + str((a - r) // p) + ")")
    righe.append("")
    righe.append("Primi " + str(K) + " file b:")
    for b in primi_b:
        righe.append("  " + a_binario(b, l) + "  = " + str(b))
    righe.append("Ultimi " + str(K) + " file b:")
    for b in ultimi_b:
        righe.append("  " + a_binario(b, l) + "  = " + str(b))

    # Verifica con l'algoritmo: i file mostrati danno "probabilmente uguali",
    # e anche 1000 file presi a caso dalla progressione; 1000 file presi a caso
    # fuori dalla progressione danno invece "input diversi"
    corretti = True
    for b in primi_b + ultimi_b:
        if mc_string_equality_verifier_con_primo(a, b, p) != PROBABILMENTE_UGUALI:
            corretti = False
    for prova in range(1000):
        k = random.randint(0, quanti - 1)
        if mc_string_equality_verifier_con_primo(a, r + k * p, p) != PROBABILMENTE_UGUALI:
            corretti = False
        b = random.randint(0, 2 ** l - 1)
        if b % p != r and mc_string_equality_verifier_con_primo(a, b, p) != DIVERSI:
            corretti = False
    righe.append("")
    righe.append("Verifica con MCStringEqualityVerifier su file della progressione e fuori: " + str(corretti))

    # 3. Probabilita' di errore per una coppia fissata a != b, sul campionamento di p:
    #    l'algoritmo sbaglia solo se il primo campionato divide |a - b|
    righe.append("")
    righe.append("Probabilita' di errore per una coppia fissata a != b (al variare di p tra i "
                 + str(len(primi)) + " primi):")
    esempi = [("b differisce da a di 1", 1),
              ("b differisce da a di p", p),
              ("|a - b| = 2*3*5*7*11*13*17*19*23 = 223092870", 223092870)]
    for (descrizione, d) in esempi:
        divisori = primi_che_dividono(d, primi)
        righe.append("  " + descrizione + ": primi che dividono |a - b| = " + str(divisori)
                     + " -> P(errore) = " + str(len(divisori)) + "/" + str(len(primi)) + " = "
                     + str(round(len(divisori) / len(primi), 4)))
    # Numero massimo di primi distinti <= 900 che possono dividere un |a - b| < 2^30:
    # il prodotto dei primi piu' piccoli supera 2^30 dopo 9 fattori
    prodotto = 1
    massimo = 0
    for q in primi:
        if prodotto * q < 2 ** l:
            prodotto = prodotto * q
            massimo = massimo + 1
    righe.append("  Al massimo " + str(massimo) + " primi distinti dividono un numero minore di 2^30 -> "
                 + "P(errore) <= " + str(massimo) + "/" + str(len(primi)) + " = " + str(round(massimo / len(primi), 4)))
    righe.append("  Stima delle note P(l) = 2 ln l / l = " + str(round(2 * math.log(l) / l, 4)))

    # 4. Probabilita' che un'altra relazione usi lo stesso primo
    righe.append("")
    righe.append("Probabilita' che un'altra relazione usi lo stesso primo p: 1/" + str(len(primi)) + " = "
                 + str(round(1 / len(primi), 5)))
    for N in [10, 20, 30, 50]:
        prob = 1 - ((len(primi) - 1) / len(primi)) ** N
        righe.append("  almeno una tra " + str(N) + " altre relazioni: 1 - (153/154)^" + str(N) + " = " + str(round(prob, 4)))

    f = open("../output/risultati_82.txt", "w")
    for riga in righe:
        print(riga)
        f.write(riga + "\n")
    f.close()


# Il main viene eseguito solo se il file e' lanciato come programma
if __name__ == "__main__":
    main()
