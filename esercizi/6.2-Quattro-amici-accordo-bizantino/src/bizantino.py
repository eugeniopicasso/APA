# Compito 6.2 - n = 4 e f = 1: i quattro amici e il cinema
# Corso: Analisi e Progettazione di Algoritmi (80306), a.a. 2025/26
#
# Simulazione dell'Algoritmo 6.1 MCByzantineAgreement delle note
# "Algoritmi randomizzati" (A. Verri) con n = 4 processi, uno dei quali faulty:
#   - amici 1, 2, 3: onesti, seguono fedelmente il protocollo
#   - amico 4: dispettoso, a ogni round puo' mandare un valore diverso a ciascuno
#
# Il "bit" di ogni amico e' il cinema che vuole:
#   CENTRO = 1, PERIFERIA = 0
# Moneta globale: testa -> b = 1 (centro), croce -> b = 0 (periferia), come nelle note.
# In caso di pareggio il valore maggioritario e' il centro (testo del compito).
#
# Uso:  python3 bizantino.py
# Stampa (e salva in output/scenari.txt) la tabella di tutti i casi del primo
# round e alcuni scenari che portano all'accordo sul centro o sulla periferia.

CENTRO = 1
PERIFERIA = 0
TESTA = 1
CROCE = 0

f = 1              # numero di processi faulty
T = 2 * f + 1      # soglia dell'algoritmo: T = 3


def nome(valore):
    # Restituisce il nome del cinema corrispondente al bit
    if valore == CENTRO:
        return "centro"
    return "periferia"


def nome_moneta(moneta):
    if moneta == TESTA:
        return "testa"
    return "croce"


def valore_maggioritario(valori):
    # Passi 3 e 4 dell'algoritmo: restituisce la coppia (maj, tally), dove
    # maj e' il valore maggioritario tra i valori ricevuti e tally e' il
    # numero di valori uguali a maj. In caso di pareggio vince il centro.
    quanti_centro = 0
    quanti_periferia = 0
    for v in valori:
        if v == CENTRO:
            quanti_centro = quanti_centro + 1
        else:
            quanti_periferia = quanti_periferia + 1

    if quanti_centro >= quanti_periferia:
        return CENTRO, quanti_centro
    return PERIFERIA, quanti_periferia


def round_mc(b, messaggi_dispettoso, moneta):
    # Esegue un round di MCByzantineAgreement per i tre amici onesti.
    #   b                   = [b(1), b(2), b(3)], i bit attuali degli onesti
    #   messaggi_dispettoso = valore che l'amico 4 manda a ciascun onesto
    #   moneta              = esito del lancio della moneta globale in questo round
    # Restituisce la lista dei nuovi bit dei tre amici onesti.
    nuovi = []
    for j in range(3):
        # Passi 1 e 2: l'amico j riceve i bit degli altri due onesti
        # (gli onesti mandano lo stesso valore a tutti) e quello del dispettoso.
        # Il proprio valore e' incluso, quindi i valori sono 4.
        valori = [b[0], b[1], b[2], messaggi_dispettoso[j]]

        # Passi 3 e 4
        maj, tally = valore_maggioritario(valori)

        # Passo 5
        if tally >= T:
            nuovi.append(maj)          # maggioranza forte: adotto maj
        else:
            nuovi.append(moneta)       # altrimenti segue la moneta globale
    return nuovi


def accordo(b):
    # Vero se i tre amici onesti vogliono lo stesso cinema
    return b[0] == b[1] and b[1] == b[2]


def esegui_scenario(b0, rounds):
    # Esegue piu' round di fila partendo dai bit iniziali b0.
    # rounds e' una lista di coppie (messaggi del dispettoso, moneta).
    # Restituisce la lista degli stati: quello iniziale e quello dopo ogni round.
    stati = [b0]
    b = b0
    for (messaggi, moneta) in rounds:
        b = round_mc(b, messaggi, moneta)
        stati.append(b)
    return stati


def descrivi(b):
    # Stato dei tre amici come testo, ad esempio "(P, P, C)"
    lettere = []
    for v in b:
        if v == CENTRO:
            lettere.append("C")
        else:
            lettere.append("P")
    return "(" + ", ".join(lettere) + ")"


def main():
    righe = []
    iniziale = [PERIFERIA, PERIFERIA, CENTRO]   # due amici per la periferia, uno per il centro

    # 1. Tabella di tutti i casi del primo round: 2^3 combinazioni di messaggi
    #    del dispettoso per 2 esiti della moneta = 16 casi
    righe.append("Stato iniziale degli amici onesti (1, 2, 3): " + descrivi(iniziale) + "   [C = centro, P = periferia]")
    righe.append("")
    righe.append("Primo round: tutti i casi")
    righe.append("messaggi del dispettoso -> 1, 2, 3 | moneta | nuovo stato | esito")
    for m1 in [PERIFERIA, CENTRO]:
        for m2 in [PERIFERIA, CENTRO]:
            for m3 in [PERIFERIA, CENTRO]:
                for moneta in [TESTA, CROCE]:
                    messaggi = [m1, m2, m3]
                    nuovo = round_mc(iniziale, messaggi, moneta)
                    if accordo(nuovo):
                        esito = "accordo sul cinema in " + nome(nuovo[0])
                    else:
                        esito = "nessun accordo"
                    righe.append(descrivi(messaggi) + " | " + nome_moneta(moneta) + " | "
                                 + descrivi(nuovo) + " | " + esito)

    # 2. Alcuni scenari completi
    scenari = [
        ("A. Periferia senza bisogno della moneta: il dispettoso manda P a tutti",
         [([PERIFERIA, PERIFERIA, PERIFERIA], TESTA)]),
        ("B. Periferia grazie alla moneta: il dispettoso manda C a tutti, esce croce",
         [([CENTRO, CENTRO, CENTRO], CROCE)]),
        ("C. Centro grazie alla moneta: il dispettoso manda C a tutti, esce testa",
         [([CENTRO, CENTRO, CENTRO], TESTA)]),
        ("D. Centro in due round guidato dal dispettoso",
         [([PERIFERIA, CENTRO, CENTRO], TESTA), ([CENTRO, CENTRO, CENTRO], CROCE)]),
        ("E. Il dispettoso ritarda l'accordo per due round, poi la moneta chiude sulla periferia",
         [([CENTRO, PERIFERIA, CENTRO], TESTA), ([PERIFERIA, CENTRO, PERIFERIA], CROCE),
          ([CENTRO, CENTRO, CENTRO], CROCE)]),
    ]
    for (titolo, rounds) in scenari:
        righe.append("")
        righe.append(titolo)
        stati = esegui_scenario(iniziale, rounds)
        righe.append("  inizio: " + descrivi(stati[0]))
        for r in range(len(rounds)):
            messaggi, moneta = rounds[r]
            riga = ("  round " + str(r + 1) + ": dispettoso manda " + descrivi(messaggi)
                    + ", moneta " + nome_moneta(moneta) + " -> " + descrivi(stati[r + 1]))
            if accordo(stati[r + 1]):
                riga = riga + "  ACCORDO: " + nome(stati[r + 1][0])
            righe.append(riga)

    # 3. Verifica: da ogni stato senza accordo, qualunque cosa mandi il dispettoso,
    #    almeno uno dei due esiti della moneta porta all'accordo nel round successivo
    #    (quindi l'accordo arriva a ogni round con probabilita' almeno 1/2)
    sempre_almeno_meta = True
    for b1 in [PERIFERIA, CENTRO]:
        for b2 in [PERIFERIA, CENTRO]:
            for b3 in [PERIFERIA, CENTRO]:
                b = [b1, b2, b3]
                if not accordo(b):
                    for m1 in [PERIFERIA, CENTRO]:
                        for m2 in [PERIFERIA, CENTRO]:
                            for m3 in [PERIFERIA, CENTRO]:
                                esiti_buoni = 0
                                for moneta in [TESTA, CROCE]:
                                    if accordo(round_mc(b, [m1, m2, m3], moneta)):
                                        esiti_buoni = esiti_buoni + 1
                                if esiti_buoni == 0:
                                    sempre_almeno_meta = False
    righe.append("")
    righe.append("Verifica: da ogni stato senza accordo e per ogni scelta del dispettoso, "
                 "almeno un esito della moneta porta all'accordo: " + str(sempre_almeno_meta))

    f_out = open("../output/scenari.txt", "w")
    for riga in righe:
        print(riga)
        f_out.write(riga + "\n")
    f_out.close()


# Il main viene eseguito solo se il file e' lanciato come programma
# (e non quando viene importato, ad esempio dal file di test)
if __name__ == "__main__":
    main()
