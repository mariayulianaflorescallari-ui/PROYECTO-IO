"""Funciones de apoyo compartidas por las tres simulaciones."""


def pedir_entero(mensaje, minimo, maximo):
    """
    Pide un número entero hasta que el usuario escriba uno válido.

    Parámetros:
        mensaje (str): texto que se muestra al usuario.
        minimo (int): menor valor aceptado.
        maximo (int): mayor valor aceptado.
    Retorna:
        int: número dentro del rango [minimo, maximo].
    """
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("  Error: escriba un número entero.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"  Error: el valor debe estar entre {minimo} y {maximo}.")
