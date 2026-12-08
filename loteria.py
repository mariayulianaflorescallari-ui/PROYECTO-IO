"""
Simulación 1: Lotería (programación estructurada).

El jugador elige 6 números distintos del 1 al 45. Se sortean 6 números
y se paga un premio según la cantidad de aciertos.
"""
import random

from utilidades import pedir_entero

CANTIDAD = 6          # números por boleto
MAXIMO = 45           # número más alto del bombo
PRECIO = 5            # costo de un boleto en Bs
PREMIOS = {3: 20, 4: 200, 5: 5000, 6: 500000}  # aciertos -> premio en Bs


def generar_numeros(generador=random):
    """
    Genera una combinación aleatoria sin números repetidos.

    Parámetros:
        generador: módulo random u objeto random.Random.
    Retorna:
        list[int]: 6 números ordenados.
    """
    return sorted(generador.sample(range(1, MAXIMO + 1), CANTIDAD))


def validar_boleto(numeros):
    """
    Comprueba que un boleto cumpla las reglas.

    Parámetros:
        numeros (list[int]): combinación elegida.
    Retorna:
        bool: True si son 6 números distintos entre 1 y 45.
    """
    return (len(numeros) == CANTIDAD
            and len(set(numeros)) == CANTIDAD
            and all(1 <= n <= MAXIMO for n in numeros))


def contar_aciertos(boleto, sorteo):
    """
    Cuenta cuántos números del boleto salieron en el sorteo.

    Parámetros:
        boleto (list[int]): números del jugador.
        sorteo (list[int]): números ganadores.
    Retorna:
        int: cantidad de coincidencias (0 a 6).
    """
    return len(set(boleto) & set(sorteo))


def calcular_premio(aciertos):
    """
    Obtiene el premio que corresponde a los aciertos.

    Parámetros:
        aciertos (int): cantidad de coincidencias.
    Retorna:
        int: premio en Bs (0 si no hay premio).
    """
    return PREMIOS.get(aciertos, 0)


def simular_sorteos(boleto, veces, generador=random):
    """
    Juega el mismo boleto muchas veces para obtener estadísticas.

    Parámetros:
        boleto (list[int]): números del jugador.
        veces (int): cantidad de sorteos.
        generador: fuente de números aleatorios.
    Retorna:
        dict: 'frecuencias' (lista, índice = aciertos), 'gastado' y 'ganado'.
    """
    frecuencias = [0] * (CANTIDAD + 1)
    ganado = 0
    for _ in range(veces):
        aciertos = contar_aciertos(boleto, generar_numeros(generador))
        frecuencias[aciertos] += 1
        ganado += calcular_premio(aciertos)
    return {"frecuencias": frecuencias, "gastado": veces * PRECIO, "ganado": ganado}


def pedir_boleto():
    """
    Permite elegir los números a mano o al azar.

    Parámetros: ninguno.
    Retorna:
        list[int]: boleto válido y ordenado.
    """
    print("1. Elegir mis números   2. Boleto automático")
    if pedir_entero("Opción: ", 1, 2) == 2:
        return generar_numeros()

    boleto = []
    while len(boleto) < CANTIDAD:
        numero = pedir_entero(f"Número {len(boleto) + 1} (1-{MAXIMO}): ", 1, MAXIMO)
        if numero in boleto:
            print("  Ese número ya fue elegido.")
        else:
            boleto.append(numero)
    return sorted(boleto)


def menu_loteria():
    """
    Menú interactivo de la lotería.

    Parámetros: ninguno.
    Retorna: None.
    """
    while True:
        print("\n=== SIMULACIÓN DE LOTERÍA ===")
        print("1. Jugar un sorteo")
        print("2. Simular muchos sorteos")
        print("0. Volver")
        opcion = pedir_entero("Opción: ", 0, 2)
        if opcion == 0:
            return

        boleto = pedir_boleto()
        print("Su boleto:", boleto)

        if opcion == 1:
            sorteo = generar_numeros()
            aciertos = contar_aciertos(boleto, sorteo)
            print("Números ganadores:", sorteo)
            print(f"Aciertos: {aciertos} | Premio: Bs {calcular_premio(aciertos)}")
        else:
            veces = pedir_entero("Cantidad de sorteos (1-100000): ", 1, 100000)
            resultado = simular_sorteos(boleto, veces)
            for aciertos, frecuencia in enumerate(resultado["frecuencias"]):
                print(f"  {aciertos} aciertos: {frecuencia} veces "
                      f"({frecuencia * 100 / veces:.3f}%)")
            print(f"Gastado: Bs {resultado['gastado']} | "
                  f"Ganado: Bs {resultado['ganado']} | "
                  f"Balance: Bs {resultado['ganado'] - resultado['gastado']}")


if __name__ == "__main__":
    menu_loteria()
