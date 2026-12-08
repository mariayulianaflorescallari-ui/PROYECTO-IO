"""Menú principal que reúne las tres simulaciones."""
from loteria import menu_loteria
from paradas_bus import menu_bus
from tienda_videos import menu_tienda
from utilidades import pedir_entero


def main():
    """
    Muestra el menú principal hasta que el usuario decida salir.

    Parámetros: ninguno.
    Retorna: None.
    """
    opciones = {1: menu_loteria, 2: menu_tienda, 3: menu_bus}
    while True:
        print("\n===== SIMULACIONES COMPUTACIONALES =====")
        print("1. Lotería")
        print("2. Tienda de videos")
        print("3. Paradas de bus")
        print("0. Salir")
        opcion = pedir_entero("Opción: ", 0, 3)
        if opcion == 0:
            print("¡Hasta luego!")
            return
        opciones[opcion]()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma finalizado.")
