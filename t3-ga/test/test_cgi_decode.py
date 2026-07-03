#!./venv/bin/python
import unittest
from src.targets.cgi_decode import cgi_decode

class TestCgiDecode(unittest.TestCase):
    def testExample(self):
        # TODO COMPLETAR
        cgi_decode("Hello World")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    # TODO: ACTUALIZAR NOMBRES DE ESTOS TESTS. PEREZA DE DOMINGO
    # TEST C1 = FALSE
    def test01(self):
        t = cgi_decode("")
        self.assertEqual(t, "")

    # TEST C1 TRUE C2 = TRUE
    def test2(self):
        t = cgi_decode("+")
        self.assertEqual(t, " ")

    # TEST C1 = TRUE C2 = FALSE C3 = FALSE
    def test3(self):
        t = cgi_decode("-")
        self.assertEqual(t, "-")

    # TEST C1 = TRUE C2 = FALSE C3 = TRUE C4 = FALSE
    def test4(self):
        with self.assertRaises(ValueError) as cm:
            cgi_decode("%SS")
        self.assertEqual(str(cm.exception), "Invalid encoding: digit high is not a hex digit")

    # TEST C1 = TRUE C2 = FALSE C3 = TRUE C4 = TRUE C5 = FALSE
    def test5(self):
        with self.assertRaises(ValueError) as cm:
            cgi_decode("%ES")
        self.assertEqual(str(cm.exception), "Invalid encoding: digit low is not a hex digit")

    # TEST C1 = TRUE C2 = FALSE C3 = TRUE C4 = TRUE C5 = TRUE
    def test6(self):
        t = cgi_decode("%67")
        self.assertEqual(t, "g")
