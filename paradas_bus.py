"""
Simulación 3: Paradas de bus (programación orientada a objetos).

Un bus recorre varias paradas. En cada una bajan los pasajeros que
llegaron a su destino y suben los que esperan, mientras haya asientos.
"""
import random

from utilidades import pedir_entero

NOMBRES_PARADAS = ["Terminal", "Mercado", "Plaza", "Universidad", "Hospital", "Estadio"]


class Parada:
    """Parada con una fila de espera."""

    def __init__(self, nombre):
        """
        Parámetros:
            nombre (str): nombre de la parada.
        Retorna: None.
        """
        self.nombre = nombre
        self.fila = []    # cada elemento es el índice de destino de un pasajero


class Bus:
    """Bus con capacidad limitada."""

    def __init__(self, capacidad):
        """
        Parámetros:
            capacidad (int): máximo de pasajeros.
        Retorna: None.
        """
        self.capacidad = capacidad
        self.pasajeros = []    # índices de destino

    def bajar(self, posicion):
        """
        Parámetros:
            posicion (int): índice de la parada actual.
        Retorna:
            int: cantidad de pasajeros que bajaron.
        """
        antes = len(self.pasajeros)
        self.pasajeros = [destino for destino in self.pasajeros if destino != posicion]
        return antes - len(self.pasajeros)

    def subir(self, parada):
        """
        Sube pasajeros en orden de llegada hasta llenar el bus.

        Parámetros:
            parada (Parada): parada actual.
        Retorna:
            int: cantidad de pasajeros que subieron.
        """
        cantidad = min(self.capacidad - len(self.pasajeros), len(parada.fila))
        self.pasajeros += parada.fila[:cantidad]
        del parada.fila[:cantidad]
        return cantidad


def simular_recorrido(capacidad, vueltas, semilla=None, mostrar=True):
    """
    Simula varios recorridos desde la primera hasta la última parada.

    Parámetros:
        capacidad (int): asientos del bus.
        vueltas (int): número de recorridos.
        semilla (int | None): permite repetir los mismos resultados.
        mostrar (bool): si es True imprime cada parada.
    Retorna:
        dict: totales 'generados', 'transportados' y 'esperando'.
    """
    azar = random.Random(semilla)
    paradas = [Parada(nombre) for nombre in NOMBRES_PARADAS]
    bus = Bus(capacidad)
    generados = 0
    transportados = 0
    ultima = len(paradas) - 1

    for vuelta in range(1, vueltas + 1):
        if mostrar:
            print(f"\n--- Recorrido {vuelta} ---")
        for posicion, parada in enumerate(paradas):
            bajan = bus.bajar(posicion)
            transportados += bajan

            suben = 0
            if posicion < ultima:    # en la última parada nadie sube
                nuevos = azar.randint(0, 5)
                parada.fila += [azar.randint(posicion + 1, ultima) for _ in range(nuevos)]
                generados += nuevos
                suben = bus.subir(parada)

            if mostrar:
                print(f"{parada.nombre:<12} bajan: {bajan:>2} | suben: {suben:>2} | "
                      f"a bordo: {len(bus.pasajeros):>2}/{capacidad} | "
                      f"esperan: {len(parada.fila):>2}")

    esperando = sum(len(parada.fila) for parada in paradas)
    return {"generados": generados, "transportados": transportados, "esperando": esperando}


def menu_bus():
    """
    Menú interactivo de la simulación de bus.

    Parámetros: ninguno.
    Retorna: None.
    """
    print("\n=== SIMULACIÓN DE PARADAS DE BUS ===")
    capacidad = pedir_entero("Capacidad del bus (1-60): ", 1, 60)
    vueltas = pedir_entero("Número de recorridos (1-20): ", 1, 20)
    resumen = simular_recorrido(capacidad, vueltas)
    print("\nRESUMEN")
    print("Pasajeros que llegaron:", resumen["generados"])
    print("Pasajeros transportados:", resumen["transportados"])
    print("Quedaron esperando:", resumen["esperando"])


if __name__ == "__main__":
    menu_bus()
