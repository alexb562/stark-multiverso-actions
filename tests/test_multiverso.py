import unittest

from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    # funcion reto final
    contar_total_heroes_cada_universo,
    universos
)


class TestMultiverso(unittest.TestCase):

    def setUp(self):
        """Restaura los datos antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Scarlet Witch"],
            "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
            "Tierra-Arácnida": ["Spider-Man", "Miles Morales"]
        })

    def test_contar_heroes(self):
        """Comprueba que se cuenta el número correcto de héroes."""
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_obtener_heroes(self):
        """Comprueba que se pueden consultar los héroes."""
        self.assertIn("Thor", obtener_heroes("Tierra-616"))

    def test_agregar_heroe(self):
        """Comprueba que se pueden añadir héroes."""
        agregar_heroe("Tierra-616", "Hawkeye")
        self.assertTrue(existe_heroe("Tierra-616", "Hawkeye"))

    def test_evitar_duplicados(self):
        """Comprueba que no se añaden héroes repetidos."""
        agregar_heroe("Tierra-616", "Thor")
        self.assertEqual(contar_heroes("Tierra-616"), 3)

    def test_universo_inexistente(self):
        """Comprueba que un universo inexistente devuelve una lista vacía."""
        self.assertEqual(obtener_heroes("Tierra-999"), [])

    def test_universo_spiderman(self):
        self.assertEqual(
            contar_heroes("Tierra-120703"), 2)
    
    def test_universo_asgard(self):
        """Comprueba que Tierra-Asgard tiene tres héroes."""
        self.assertEqual(contar_heroes("Tierra-Asgard"), 3)

    def test_universo_aracnida(self):
        """Comprueba que Tierra-Arácnida tiene dos héroes."""
        self.assertEqual(contar_heroes("Tierra-Arácnida"), 2)

    def test_universo_mistico(self):
        """Comprueba que Tierra-Mística tiene tres héroes."""
        self.assertEqual(contar_heroes("Tierra-Mística"), 3)

    # pruebas unitarias para nuestra funcion final

    # caso normal
    def test_contar_total_heroes_cada_universo(self):
        resultado = contar_total_heroes_cada_universo()
        # comprueba si el resultado es exactamente 3
        self.assertEqual(resultado["Tierra-616"], 3)


    # caso limite - si tenemos un resultado inusual
    def test_contar_total_universo_vacio(self):
    # Añadir un universo sin héroes
        universos["Tierra Vacia"] = []
        resultado = contar_total_heroes_cada_universo()
        self.assertEqual(resultado["Tierra Vacia"], 0)


    # caso invalido - si guardamos un valor no valido como None
    def test_contar_total_datos_invalidos(self):
        universos["Tierra-Error"] = None
        with self.assertRaises(TypeError):
            resultado = contar_total_heroes_cada_universo()
      

if __name__ == "__main__":
    unittest.main()
