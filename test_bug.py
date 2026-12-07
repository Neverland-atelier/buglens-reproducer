import pytest
from app import calcular_beca

def test_reproducir_bug():
    with pytest.raises(ValueError):
        calcular_beca(-4.8, 1)
