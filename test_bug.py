import threading
from app import TaquillaConcierto

def test_reproducir_bug():
    taquilla = TaquillaConcierto(1)
    resultados = []

    def comprar():
        res = taquilla.comprar_boleta(1)
        resultados.append(res)

    hilo1 = threading.Thread(target=comprar)
    hilo2 = threading.Thread(target=comprar)

    hilo1.start()
    hilo2.start()

    hilo1.join()
    hilo2.join()

    assert taquilla.boletas >= 0
    assert sum(1 for r in resultados if r) == 1
