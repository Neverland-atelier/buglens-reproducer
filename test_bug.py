import threading
from app import PuntosLealtad

def test_reproducir_bug():
    puntos = PuntosLealtad(100)
    hilos = []
    for _ in range(2):
        hilo = threading.Thread(target=puntos.canjear_premio, args=(100,))
        hilos.append(hilo)
        hilo.start()
    for hilo in hilos:
        hilo.join()
    assert puntos.puntos >= 0
