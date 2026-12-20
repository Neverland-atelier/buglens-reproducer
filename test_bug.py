import pytest
from app import CarritoCompras


def test_reproducir_bug():
    ana = CarritoCompras("Ana")
    ana.aplicar_cupon("BIENVENIDA10", 10.0)
    
    carlos = CarritoCompras("Carlos")
    assert "BIENVENIDA10" not in carlos.cupones_aplicados
