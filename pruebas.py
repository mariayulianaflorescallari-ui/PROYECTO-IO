"""Casos de prueba de las tres simulaciones. Ejecutar: python pruebas.py"""
import random
import unittest

import loteria
from paradas_bus import Bus, Parada, simular_recorrido
from tienda_videos import crear_tienda_inicial


class PruebasLoteria(unittest.TestCase):
    """Pruebas de la lotería."""

    def test_sorteo_valido(self):
        for semilla in range(100):
            sorteo = loteria.generar_numeros(random.Random(semilla))
            self.assertTrue(loteria.validar_boleto(sorteo))

    def test_rechaza_repetidos(self):
        self.assertFalse(loteria.validar_boleto([1, 1, 2, 3, 4, 5]))

    def test_aciertos_y_premio(self):
        aciertos = loteria.contar_aciertos([1, 2, 3, 4, 5, 6], [1, 2, 3, 40, 41, 42])
        self.assertEqual(aciertos, 3)
        self.assertEqual(loteria.calcular_premio(aciertos), 20)

    def test_simulacion_masiva(self):
        resultado = loteria.simular_sorteos([1, 2, 3, 4, 5, 6], 500, random.Random(1))
        self.assertEqual(sum(resultado["frecuencias"]), 500)
        self.assertEqual(resultado["gastado"], 2500)


class PruebasTienda(unittest.TestCase):
    """Pruebas de la tienda de videos."""

    def setUp(self):
        self.tienda = crear_tienda_inicial()

    def test_alquiler_y_devolucion_con_multa(self):
        self.assertEqual(self.tienda.alquilar("Ana", 1, 2), 10)
        self.assertEqual(self.tienda.devolver("ana", 1, 4), 6)
        self.assertEqual(self.tienda.caja, 16)
        self.assertEqual(self.tienda.catalogo[1].disponibles, 3)

    def test_sin_copias(self):
        self.tienda.alquilar("Ana", 3, 1)
        with self.assertRaises(ValueError):
            self.tienda.alquilar("Luis", 3, 1)

    def test_devolucion_inexistente(self):
        with self.assertRaises(ValueError):
            self.tienda.devolver("Ana", 1, 1)


class PruebasBus(unittest.TestCase):
    """Pruebas de las paradas de bus."""

    def test_respeta_capacidad(self):
        bus = Bus(2)
        parada = Parada("Plaza")
        parada.fila = [3, 4, 5]
        self.assertEqual(bus.subir(parada), 2)
        self.assertEqual(parada.fila, [5])
        self.assertEqual(bus.bajar(3), 1)

    def test_no_se_pierden_pasajeros(self):
        r = simular_recorrido(5, 10, semilla=7, mostrar=False)
        self.assertEqual(r["generados"], r["transportados"] + r["esperando"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
