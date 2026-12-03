def recibir_dano(vida_actual, dano):
    # Bug oculto: si el daño es mayor a la vida, la vida queda negativa en vez de 0
    return vida_actual - dano
