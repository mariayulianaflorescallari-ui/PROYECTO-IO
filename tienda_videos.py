"""
Simulación 2: Tienda de videos (programación orientada a objetos).

Permite ver el catálogo, agregar películas, alquilar y devolver,
calculando el costo y la multa por retraso.
"""
from utilidades import pedir_entero

PRECIO_DIA = 5     # Bs por día de alquiler
MULTA_DIA = 3      # Bs extra por cada día de retraso


class Video:
    """Una película del catálogo y sus copias."""

    def __init__(self, codigo, titulo, copias):
        """
        Parámetros:
            codigo (int): identificador único.
            titulo (str): nombre de la película.
            copias (int): total de copias que tiene la tienda.
        Retorna: None.
        """
        self.codigo = codigo
        self.titulo = titulo
        self.copias = copias
        self.disponibles = copias

    def __str__(self):
        """Retorna (str): línea descriptiva del video."""
        return f"[{self.codigo}] {self.titulo} - {self.disponibles}/{self.copias} disponibles"


class Tienda:
    """Administra el catálogo, los alquileres y la caja."""

    def __init__(self):
        """Crea una tienda vacía. Parámetros: ninguno. Retorna: None."""
        self.catalogo = {}      # codigo -> Video
        self.alquileres = {}    # (cliente, codigo) -> días pactados
        self.caja = 0

    def agregar_video(self, titulo, copias):
        """
        Registra una película nueva.

        Parámetros:
            titulo (str): nombre, no puede estar vacío.
            copias (int): mayor que cero.
        Retorna:
            Video: el objeto creado.
        """
        if not titulo.strip() or copias <= 0:
            raise ValueError("Título vacío o cantidad de copias no válida.")
        video = Video(len(self.catalogo) + 1, titulo.strip(), copias)
        self.catalogo[video.codigo] = video
        return video

    def alquilar(self, cliente, codigo, dias):
        """
        Alquila una copia a un cliente y cobra por adelantado.

        Parámetros:
            cliente (str): nombre del cliente.
            codigo (int): código del video.
            dias (int): días de alquiler, mayor que cero.
        Retorna:
            int: monto cobrado en Bs.
        """
        clave = (cliente.strip().lower(), codigo)
        if not clave[0]:
            raise ValueError("El nombre del cliente está vacío.")
        if codigo not in self.catalogo:
            raise ValueError("No existe un video con ese código.")
        if dias <= 0:
            raise ValueError("Los días deben ser mayores que cero.")
        if clave in self.alquileres:
            raise ValueError("El cliente ya tiene alquilado ese video.")
        video = self.catalogo[codigo]
        if video.disponibles == 0:
            raise ValueError("No quedan copias disponibles.")

        video.disponibles -= 1
        self.alquileres[clave] = dias
        costo = dias * PRECIO_DIA
        self.caja += costo
        return costo

    def devolver(self, cliente, codigo, dias_usados):
        """
        Recibe un video y cobra la multa si hubo retraso.

        Parámetros:
            cliente (str): nombre del cliente.
            codigo (int): código del video.
            dias_usados (int): días que tuvo la película.
        Retorna:
            int: multa en Bs (0 si entregó a tiempo).
        """
        clave = (cliente.strip().lower(), codigo)
        if clave not in self.alquileres:
            raise ValueError("Ese cliente no tiene alquilado ese video.")
        retraso = max(0, dias_usados - self.alquileres.pop(clave))
        multa = retraso * MULTA_DIA
        self.catalogo[codigo].disponibles += 1
        self.caja += multa
        return multa


def crear_tienda_inicial():
    """
    Crea una tienda con películas de ejemplo.

    Parámetros: ninguno.
    Retorna:
        Tienda: tienda lista para usar.
    """
    tienda = Tienda()
    tienda.agregar_video("El viaje al sur", 3)
    tienda.agregar_video("La ciudad dormida", 2)
    tienda.agregar_video("Código secreto", 1)
    return tienda


def menu_tienda():
    """
    Menú interactivo de la tienda.

    Parámetros: ninguno.
    Retorna: None.
    """
    tienda = crear_tienda_inicial()
    while True:
        print("\n=== TIENDA DE VIDEOS ===")
        print("1. Ver catálogo   2. Agregar video   3. Alquilar")
        print("4. Devolver       5. Ver alquileres y caja   0. Volver")
        opcion = pedir_entero("Opción: ", 0, 5)
        try:
            if opcion == 0:
                return
            if opcion == 1:
                for video in tienda.catalogo.values():
                    print(video)
            elif opcion == 2:
                titulo = input("Título: ")
                copias = pedir_entero("Copias (1-100): ", 1, 100)
                print("Agregado:", tienda.agregar_video(titulo, copias))
            elif opcion == 3:
                cliente = input("Cliente: ")
                codigo = pedir_entero("Código del video: ", 1, 9999)
                dias = pedir_entero("Días (1-30): ", 1, 30)
                print(f"Alquiler registrado. Cobrado: Bs {tienda.alquilar(cliente, codigo, dias)}")
            elif opcion == 4:
                cliente = input("Cliente: ")
                codigo = pedir_entero("Código del video: ", 1, 9999)
                dias = pedir_entero("Días que lo tuvo (0-365): ", 0, 365)
                print(f"Devolución registrada. Multa: Bs {tienda.devolver(cliente, codigo, dias)}")
            else:
                for (cliente, codigo), dias in tienda.alquileres.items():
                    print(f"{cliente}: {tienda.catalogo[codigo].titulo} ({dias} días)")
                print(f"Alquileres activos: {len(tienda.alquileres)} | Caja: Bs {tienda.caja}")
        except ValueError as error:
            print("  Error:", error)


if __name__ == "__main__":
    menu_tienda()
