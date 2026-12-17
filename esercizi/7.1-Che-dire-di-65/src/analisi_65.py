# Compito 7.1 - Analisi di MCPrimalityTest(65)
#
# 1. Output di MCPrimalityTest(65) per ogni base a = 2, ..., 63
# 2. Gruppo moltiplicativo Z*_65 e insieme H(65) = {a in Z*_65 : a^64 = 1 (mod 65)}
# 3. Verifica che H(65) e' un sottogruppo di Z*_65
# 4. Un MR-testimone banale e uno non banale del fatto che 65 e' composto
#
# Uso:  python3 analisi_65.py
# Output: output/tabella_basi.txt (una riga per base) e output/risultati_65.txt

from miller_rabin import mcd, potenza_modulare, scomponi, mc_primality_test_base, PROBABILMENTE_PRIMO


n = 65


def e_sottogruppo(H, n):
    # Un sottoinsieme H del gruppo Z*_n e' un sottogruppo se:
    #   (1) contiene l'elemento neutro 1
    #   (2) e' chiuso rispetto al prodotto modulo n
    #   (3) ogni elemento ha l'inverso in H
    if 1 not in H:
        return False
    for x in H:
        for y in H:
            if (x * y) % n not in H:
                return False
    for x in H:
        ha_inverso = False
        for y in H:
            if (x * y) % n == 1:
                ha_inverso = True
        if not ha_inverso:
            return False
    return True


def main():
    righe = []
    s, q = scomponi(n)
    righe.append("n = " + str(n) + ",  n - 1 = " + str(n - 1) + " = " + str(q) + " * 2^" + str(s)
                 + "  ->  q = " + str(q) + ", s = " + str(s))

    # 1. Tabella di tutte le basi a = 2, ..., n - 2
    tabella = []
    bugiardi = []
    testimoni_banali = []
    testimoni_non_banali = []
    for a in range(2, n - 1):
        esito, sequenza = mc_primality_test_base(n, a)
        d = mcd(a, n)
        if esito == PROBABILMENTE_PRIMO:
            tipo = "MR-bugiardo"
            bugiardi.append(a)
        elif d > 1:
            tipo = "MR-testimone banale"
            testimoni_banali.append(a)
        else:
            tipo = "MR-testimone non banale"
            testimoni_non_banali.append(a)
        testo_sequenza = ", ".join(str(x) for x in sequenza)
        tabella.append(str(a) + " | " + str(d) + " | " + testo_sequenza + " | " + esito + " | " + tipo)

    f = open("../output/tabella_basi.txt", "w")
    f.write("a | MCD(a, 65) | sequenza a^q, quadrature successive (mod 65) | output | tipo di base\n")
    for riga in tabella:
        f.write(riga + "\n")
    f.close()

    basi = n - 3   # numero di basi da 2 a n - 2
    righe.append("")
    righe.append("Basi a = 2, ..., " + str(n - 2) + ": " + str(basi))
    righe.append("MR-bugiardi (" + str(len(bugiardi)) + "): " + str(bugiardi))
    righe.append("MR-testimoni banali (" + str(len(testimoni_banali)) + "): " + str(testimoni_banali))
    righe.append("MR-testimoni non banali (" + str(len(testimoni_non_banali)) + "): " + str(testimoni_non_banali))
    righe.append("Frazione di bugiardi: " + str(len(bugiardi)) + "/" + str(basi) + " = "
                 + str(round(len(bugiardi) / basi, 4)) + "  (limite teorico: 1/2)")

    # 2. Z*_65 e H(65)
    Z = []
    for a in range(1, n):
        if mcd(a, n) == 1:
            Z.append(a)
    H = []
    for a in Z:
        if potenza_modulare(a, n - 1, n) == 1:
            H.append(a)
    righe.append("")
    righe.append("|Z*_65| = phi(65) = " + str(len(Z)))
    righe.append("H(65) = " + str(H))
    righe.append("|H(65)| = " + str(len(H)))

    # 3. Verifica del sottogruppo e teorema di Lagrange
    righe.append("H(65) e' un sottogruppo di Z*_65: " + str(e_sottogruppo(H, n)))
    righe.append("Lagrange: |Z*_65| / |H(65)| = " + str(len(Z)) + " / " + str(len(H)) + " = " + str(len(Z) // len(H))
                 + "  (resto " + str(len(Z) % len(H)) + ")")

    # Tutti i bugiardi stanno in H(65)
    tutti_in_H = True
    for a in bugiardi:
        if a not in H:
            tutti_in_H = False
    righe.append("Tutti i MR-bugiardi (e 1, 64) appartengono a H(65): " + str(tutti_in_H and 1 in H and 64 in H))

    # Basi con a^64 = 1 che MR riconosce comunque come testimoni (Fermat non le scoprirebbe)
    fermat_bugiardi_mr_testimoni = []
    for a in H:
        if a in testimoni_non_banali:
            fermat_bugiardi_mr_testimoni.append(a)
    righe.append("Basi di H(65) che sono MR-testimoni (a^64 = 1 ma radice di 1 diversa da +-1): "
                 + str(fermat_bugiardi_mr_testimoni))

    # Insieme dell'Esempio 7.3 delle note
    esempio = [1, 8, 14, 18, 47, 51, 57, 64]
    contenuto = True
    for a in esempio:
        if a not in H:
            contenuto = False
    righe.append("")
    righe.append("Insieme dell'Esempio 7.3 " + str(esempio) + ":")
    righe.append("  e' un sottogruppo: " + str(e_sottogruppo(esempio, n))
                 + ", contenuto in H(65): " + str(contenuto)
                 + ", sottogruppo proprio di H(65): " + str(contenuto and len(esempio) < len(H)))

    # 4. Testimoni scelti
    righe.append("")
    righe.append("Testimone banale: a = 5, MCD(5, 65) = " + str(mcd(5, 65)))
    esito, sequenza = mc_primality_test_base(n, 2)
    righe.append("Testimone non banale: a = 2, MCD(2, 65) = " + str(mcd(2, 65)) + ", sequenza " + str(sequenza)
                 + " -> " + esito + ";  2^64 mod 65 = " + str(potenza_modulare(2, 64, 65)))
    esito, sequenza = mc_primality_test_base(n, 14)
    righe.append("Testimone non banale (radice di 1 anomala): a = 14, sequenza " + str(sequenza) + " -> " + esito
                 + ";  14^2 mod 65 = " + str(potenza_modulare(14, 2, 65)))

    f = open("../output/risultati_65.txt", "w")
    for riga in righe:
        print(riga)
        f.write(riga + "\n")
    f.close()


# Il main viene eseguito solo se il file e' lanciato come programma
if __name__ == "__main__":
    main()
