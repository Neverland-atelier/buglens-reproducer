import time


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


def procesar_nota_final(datos_estudiante):
    """
    Recibe un diccionario con 'nombre' y 'notas' (lista de floats).
    Calcula el promedio. Si no tiene notas o el dato es None, debe retornar 0.0.
    """
    notas = datos_estudiante["notas"]
    return round(sum(notas) / len(notas), 2)


class GestorCuposBeca:

    def __init__(self, cupos_disponibles):
        self.cupos = cupos_disponibles

    def asignar_cupo(self, estudiante):
        """
        Asigna 1 cupo si hay disponibilidad.
        Simula una consulta a base de datos con un pequeño retraso.
        """
        if self.cupos > 0:
            # Simula latencia de red o consulta a base de datos
            time.sleep(0.05)
            self.cupos -= 1
            return True
        return False


def procesar_compra_con_cupon(monto, cupon):
    """
    Aplica un cupón de descuento al monto de una compra.
    Cupones válidos: 'BECA20' (20% descuento), 'ESTUDIANTE50' (50% descuento).
    El monto nunca puede ser negativo y el total final no puede ser menor a 0.
    """
    if monto < 0:
        raise ValueError("El monto de la compra no puede ser negativo")

    descuentos = {
        "BECA20": 0.20,
        "ESTUDIANTE50": 0.50
    }

    # Bug intencional: no normaliza mayúsculas/minúsculas y acepta cupones falsos sin avisar
    porcentaje = descuentos[cupon]
    total = monto - (monto * porcentaje)
    return round(total, 2)
import time


class BilleteraDigital:

    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial

    def retirar_dinero(self, monto):
        """
        Retira dinero de la billetera si hay saldo suficiente.
        Simula la verificación con el banco mediante una breve latencia.
        """
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")

        if self.saldo >= monto:
            # Simula latencia de red al validar la transacción
            time.sleep(0.05)
            self.saldo -= monto
            return True
        return False
class TaquillaConcierto:

    def __init__(self, boletas_disponibles):
        self.boletas = boletas_disponibles

    def comprar_boleta(self, cantidad):
        """
        Vende la cantidad solicitada de boletas si hay inventario suficiente.
        Simula la consulta al servidor de pagos con una breve latencia.
        """
        if cantidad <= 0:
            raise ValueError("La cantidad de boletas debe ser mayor a cero")

        if self.boletas >= cantidad:
            # Simula latencia de red al procesar el pago
            time.sleep(0.05)
            self.boletas -= cantidad
            return True
        return False
class PuntosLealtad:

    def __init__(self, puntos_iniciales):
        self.puntos = puntos_iniciales

    def canjear_premio(self, costo_puntos):
        """
        Canjea un premio descontando puntos si el usuario tiene saldo suficiente.
        Simula la validación con el servidor mediante una breve latencia.
        """
        if costo_puntos <= 0:
            raise ValueError("El costo en puntos debe ser positivo")

        if self.puntos >= costo_puntos:
            # Simula latencia de red al validar el canje
            time.sleep(0.05)
            self.puntos -= costo_puntos
            return True
        return False

class CarritoCompras:
    def __init__(self, usuario: str, cupones_aplicados=[]):
        self.usuario = usuario
        self.cupones_aplicados = cupones_aplicados
        self.total = 100.0

    def aplicar_cupon(self, codigo_cupon: str, descuento: float):
        if codigo_cupon in self.cupones_aplicados:
            raise ValueError("Este cupón ya fue utilizado.")
        self.cupones_aplicados.append(codigo_cupon)
        self.total -= descuento
        return self.total
