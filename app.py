def calcular_beca(promedio, estrato):
    """
    Calcula el porcentaje de beca universitaria (0 a 100).
    Reglas:
    - El promedio debe estar entre 0.0 y 5.0.
    - Si el promedio es menor a 4.0, no hay beca (0%).
    - Si el promedio es >= 4.5 y estrato <= 2, beca del 100%.
    - Si el promedio es >= 4.0, beca del 50%.
    """
    if promedio > 5.0:
        raise ValueError("El promedio no puede ser mayor a 5.0")
    
    # BUG OCULTO A PROPÓSITO: No validamos promedios negativos!
    # Si alguien mete -4.8, el código no lanza error.
    
    if promedio >= 4.5 and estrato <= 2:
        return 100
    elif promedio >= 4.0:
        return 50
    else:
        return 0
