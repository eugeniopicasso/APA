# Test di LVQuickSort e MCQuickSort.
# Si lancia con:  python3 test_quicksort.py
# Se un controllo fallisce, assert interrompe il programma e indica la riga.

import random

from quicksort import lv_quicksort, mc_quicksort, INFINITO

random.seed(1)

# 1) LVQuickSort ordina sempre correttamente (e' un algoritmo Las Vegas)
for prova in range(200):
    n = random.randint(0, 50)
    S = list(range(1, n + 1))
    random.shuffle(S)
    contatore = [0]
    assert lv_quicksort(S, contatore, INFINITO) == list(range(1, n + 1))

# 2) Sequenze con 0 o 1 elementi: nessun confronto
contatore = [0]
assert lv_quicksort([], contatore, INFINITO) == []
assert lv_quicksort([7], contatore, INFINITO) == [7]
assert contatore[0] == 0

# 3) Due elementi: esattamente 1 confronto, qualunque sia il pivot
contatore = [0]
assert lv_quicksort([2, 1], contatore, INFINITO) == [1, 2]
assert contatore[0] == 1

# 4) Tre elementi: 2 confronti se il pivot e' il mediano, 3 altrimenti
for prova in range(50):
    contatore = [0]
    lv_quicksort([3, 1, 2], contatore, INFINITO)
    assert contatore[0] == 2 or contatore[0] == 3

# 5) In ogni caso i confronti sono tra n-1 e n(n-1)/2
n = 100
S = list(range(1, n + 1))
random.shuffle(S)
contatore = [0]
lv_quicksort(S, contatore, INFINITO)
assert n - 1 <= contatore[0] <= n * (n - 1) // 2

# 6) Con un limite raggiunto, il run viene interrotto e restituisce None
contatore = [0]
assert lv_quicksort(S, contatore, 10) is None
assert contatore[0] == 10

# 7) MCQuickSort con limite alto: ordina al primo tentativo
risultato, tentativi = mc_quicksort(S, 3, 100000)
assert risultato == list(range(1, n + 1))
assert tentativi == 1

# 8) MCQuickSort con limite troppo basso: fallisce dopo k tentativi
risultato, tentativi = mc_quicksort(S, 3, 50)
assert risultato is None
assert tentativi == 3

print("Tutti i test sono passati.")
