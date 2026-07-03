#!./venv/bin/python
import unittest
from random import seed
from src.mutation_utils import insert_random_character, delete_random_character, change_random_character
from string import printable

""" insert_random_character:
    - string vacio: retorna string con un elemento.
    - string con mas de un elemento:
        - longitud es longitud + 1
        - todos los caracteres pertenecen a la from string import printable
        - el caracter agregado esta en una posicion valida
        - puede aparecer caracter al principio o al final y no romper 
"""

class TestMutationUtils(unittest.TestCase):
    def setUp(self):
        seed(1)

    def testExample(self):
        insert_random_character("Hello World")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    def test1InsertRandomCharacter(self):
        cadena = insert_random_character("")
        self.assertEqual(1, len(cadena))
        self.assertTrue(cadena[0] in printable)

    def test2InsertRandomCharacter(self):
        cadena = "abc123XYZ"
        cadena_len = len(cadena)
        nueva_cadena = insert_random_character(cadena)
        self.assertEqual(cadena_len + 1, len(nueva_cadena))
        for item in nueva_cadena:
            self.assertTrue(item in printable)

    def test3InsertRandomCharacter(self):
        cadena = "1234567890-"
        new_cadena = insert_random_character(cadena)
        self.assertEqual(new_cadena[9], 'h')
        self.assertEqual(new_cadena, "123456789h0-")
        self.assertEqual(new_cadena[:9], cadena[:9])
        self.assertEqual(new_cadena[10:], cadena[9:])

    def test4InsertRandomCharacter(self):
        cadena = "AB"
        new_cadena = insert_random_character(cadena)
        self.assertEqual(new_cadena, "ABh")

    def test5InsertRandomCharacter(self):
        cadena = "AB"
        new_cadena = insert_random_character(cadena)
        self.assertEqual(new_cadena, "ABh")
