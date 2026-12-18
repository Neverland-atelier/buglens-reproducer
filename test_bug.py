import pytest
from app import CarritoCompras

def test_reproducir_bug():
    carrito_ana = CarritoCompras("Ana")
    carrito_ana.aplicar_cupon("BIENVENIDA10", 10.0)
    
    carrito_carlos = CarritoCompras("Carlos")
    assert "BIENVENIDA10" not in carrito_carlos.cupones_aplicados
    carrito_carlos.aplicar_cupon("BIENVENIDA10", 10.0)
    assert "BIENVENIDA10" in carrito_carlos.cupones_aplicados
