#!./venv/bin/python
import unittest
from src.targets.crazy_arithmetic import crazy_arithmetic


class TestCrazyArithmetic(unittest.TestCase):
    def testExample(self):
        # TODO COMPLETAR
        # crazy_arithmetic("1 + 1")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    def test1_c1_false(self):
        t = crazy_arithmetic("")
        self.assertEqual(t, 0)

    def test2_no_sum(self):
        t = crazy_arithmetic("9")
        self.assertEqual(t, 9)

    def test3_invalid_char(self):
        with self.assertRaises(ValueError) as cm:
            crazy_arithmetic("A")
        self.assertEqual(str(cm.exception), "Invalid character in expression")

    def test4_sum_lower_vals(self):
        t = crazy_arithmetic("1+14")
        self.assertEqual(t, 15)

    def test5_sum_lower_vals_big_ret(self):
        t = crazy_arithmetic("16+2")
        self.assertEqual(t, 258)

    def test6_sum_lower_vals_big_ret_2(self):
        t = crazy_arithmetic("16+10")
        self.assertEqual(t, 266)

    def test7_sum_big_vals_big_ret(self):
        t = crazy_arithmetic("100+2")
        self.assertEqual(t, 102)

    def test8_sum_big_vals_low_ret(self):
        t = crazy_arithmetic("99+2")
        self.assertEqual(t, 2)