import pytest
from app import CarritoCompras

def test_reproducir_bug():
    carrito1 = CarritoCompras("Ana")
    carrito1.aplicar_cupon("BIENVENIDA10", 10.0)

    carrito2 = CarritoCompras("Carlos")
    assert "BIENVENIDA10" not in carrito2.cupones_aplicados
    
    carrito2.aplicar_cupon("BIENVENIDA10", 10.0)
    assert "BIENVENIDA10" in carrito2.cupones_aplicados
