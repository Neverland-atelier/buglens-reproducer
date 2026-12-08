import pytest
from app import procesar_compra_con_cupon

def test_reproducir_bug():
    # Debe normalizar a mayúsculas y aplicar descuento
    assert procesar_compra_con_cupon(100, "beca20") == 80.0
    
    # Debe lanzar ValueError si el cupón no es válido
    with pytest.raises(ValueError):
        procesar_compra_con_cupon(100, "INVALIDO")
