import threading
from app import GestorCuposBeca

def test_reproducir_bug():
    gestor = GestorCuposBeca(1)
    resultados = []

    def intentar_asignar():
        exito = gestor.asignar_cupo("estudiante")
        resultados.append(exito)

    hilos = [threading.Thread(target=intentar_asignar) for _ in range(5)]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()

    assert sum(1 for r in resultados if r) == 1
    assert gestor.cupos >= 0
