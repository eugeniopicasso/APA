# Compito 2.1 - Istogramma delle frequenze dei confronti
#
# Legge output/confronti.txt (prodotto da esperimento.py) e disegna
# l'istogramma delle frequenze, indicando le posizioni di mu e 2 mu.
# Usa la libreria matplotlib, solo per il disegno del grafico.
#
# Uso:  ../../../.venv/bin/python istogramma.py

import matplotlib
matplotlib.use("Agg")              # disegna su file, senza aprire finestre
import matplotlib.pyplot as plt


# Lettura dei confronti, uno per riga
f = open("../output/confronti.txt", "r")
confronti = []
for riga in f.read().split("\n"):
    if riga != "":
        confronti.append(int(riga))
f.close()

R = len(confronti)
mu = sum(confronti) / R

# Due grafici affiancati:
#  - a sinistra l'asse va da 0 a oltre 2 mu, per vedere quanto 2 mu e' lontano
#  - a destra lo zoom intorno alla media, per vedere la forma della distribuzione
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))

ax1.hist(confronti, bins=110, range=(0, 2.2 * mu), color="steelblue")
ax1.axvline(mu, color="green", linestyle="-", label="μ = " + str(round(mu)))
ax1.axvline(2 * mu, color="red", linestyle="--", label="2μ = " + str(round(2 * mu)))
ax1.set_xlim(0, 2.2 * mu)
ax1.set_xlabel("numero di confronti")
ax1.set_ylabel("frequenza (numero di run)")
ax1.set_title("Distribuzione dei confronti su " + str(R) + " run")
ax1.legend()

ax2.hist(confronti, bins=80, color="steelblue")
ax2.axvline(mu, color="green", linestyle="-", label="μ")
ax2.set_xlabel("numero di confronti")
ax2.set_title("Zoom intorno alla media")
ax2.legend()

plt.tight_layout()
plt.savefig("../output/istogramma.png", dpi=150)
print("Istogramma salvato in output/istogramma.png")
