def aplicar_descuento(precio, porcentaje):
    # Bug oculto: acepta porcentajes mayores al 100%, haciendo que el precio quede negativo
    return precio - (precio * porcentaje / 100)
