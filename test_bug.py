def test_reproducir_bug():
    carrito1 = CarritoCompras("Ana")
    carrito1.aplicar_cupon("BIENVENIDA10", 10.0)
    
    carrito2 = CarritoCompras("Carlos")
    assert "BIENVENIDA10" not in carrito2.cupones_aplicados
    
    try:
        carrito2.aplicar_cupon("BIENVENIDA10", 10.0)
    except ValueError:
        pass
    
    assert "BIENVENIDA10" in carrito2.cupones_aplicados
    assert len(carrito1.cupones_aplicados) == 1
    assert len(carrito2.cupones_aplicados) == 1
