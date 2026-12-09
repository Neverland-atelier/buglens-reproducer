import threading
from app import BilleteraDigital


def test_reproducir_bug():
    billetera = BilleteraDigital(100)
    hilo1 = threading.Thread(target=billetera.retirar_dinero, args=(80,))
    hilo2 = threading.Thread(target=billetera.retirar_dinero, args=(80,))
    hilo1.start()
    hilo2.start()
    hilo1.join()
    hilo2.join()
    assert billetera.saldo >= 0
