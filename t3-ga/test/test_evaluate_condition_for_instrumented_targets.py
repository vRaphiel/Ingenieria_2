#!./venv/bin/python
import unittest
from src.targets.cgi_decode import cgi_decode
from src.targets.cgi_decode_instrumented import cgi_decode_instrumented
from src.targets.crazy_arithmetic import crazy_arithmetic
from src.targets.crazy_arithmetic_instrumented import crazy_arithmetic_instrumented
from src.evaluate_condition import clear_maps, get_true_distance, get_false_distance


class TestEvaluateConditionForInstrumentedTargets(unittest.TestCase):
    def test1ForCgiDecode(self):
        # TODO COMPLETAR
        cgi_decode_instrumented("Hello+Reader")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    def test1ForCrazyArithmetic(self):
        # TODO COMPLETAR
        cgi_decode_instrumented("Hello+Reader")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

class TestEvaluateConditionForInstrumentedTargetsCgiDecode(unittest.TestCase):
    def test1ForCgiDecode(self):
        # TODO COMPLETAR
        cgi_decode_instrumented("Hello+Reader")
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    def setUp(self):
        clear_maps()

    def test_basic_decode_plus(self):
        s = "Hello+Reader"
        expected_result = cgi_decode(s)
        actual_result = cgi_decode_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(1), 0)
        self.assertEqual(get_false_distance(1), 0)
        self.assertEqual(get_true_distance(2), 0)
        self.assertEqual(get_false_distance(2), 0)
        self.assertEqual(get_true_distance(3), 35) # La H es la mas cercana a llegar porque el + solo entra en C2
        self.assertEqual(get_false_distance(3), 0)
        self.assertIsNone(get_true_distance(4))
        self.assertIsNone(get_false_distance(4))
        self.assertIsNone(get_true_distance(5))
        self.assertIsNone(get_false_distance(5))

    def test_basic_decode_hex(self):
        s = "Hello%20World"
        expected_result = cgi_decode(s)
        actual_result = cgi_decode_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(1), 0)
        self.assertEqual(get_false_distance(1), 0)
        self.assertEqual(get_true_distance(2), 6)
        self.assertEqual(get_false_distance(2), 0)
        self.assertEqual(get_true_distance(3), 0)
        self.assertEqual(get_false_distance(3), 0)
        self.assertEqual(get_true_distance(4), 0)
        self.assertEqual(get_false_distance(4), 1)
        self.assertEqual(get_true_distance(5), 0)
        self.assertEqual(get_false_distance(5), 1)

    def test_invalid_hex_digit_high(self):
        s = "Hello%GZ"
        with self.assertRaises(ValueError):
            cgi_decode_instrumented(s)
        
        with self.assertRaises(ValueError):
            cgi_decode(s)

        self.assertEqual(get_true_distance(4), 1)
        self.assertEqual(get_false_distance(4), 0)

    def test_invalid_hex_digit_low(self):
        s = "Hello%2G"
        with self.assertRaises(ValueError):
            cgi_decode_instrumented(s)
        
        with self.assertRaises(ValueError):
            cgi_decode(s)

        self.assertEqual(get_true_distance(4), 0)
        self.assertEqual(get_false_distance(4), 1)
        self.assertEqual(get_true_distance(5), 1)
        self.assertEqual(get_false_distance(5), 0)

    def test_invalid_character(self):
        s = "Hello*Reader"
        with self.assertRaises(ValueError) as cm:
            cgi_decode_instrumented("%SS")
            
        with self.assertRaises(ValueError) as cm:
            cgi_decode("%SS")
            
        self.assertEqual(str(cm.exception), "Invalid encoding: digit high is not a hex digit")
        self.assertEqual(get_true_distance(2), 6) #ORD(+) - ORD(%) = 43 - 37 = 6
        self.assertEqual(get_false_distance(2), 0)
        self.assertEqual(get_true_distance(3), 0)
        self.assertEqual(get_false_distance(3), 1)
        self.assertEqual(get_true_distance(4), 13)
        self.assertEqual(get_false_distance(4), 0)


class TestEvaluateConditionForInstrumentedTargetsCrazyArithmetic(unittest.TestCase):

    def setUp(self):
        clear_maps()

    def test_simple_addition(self):
        s = "10+5"
        expected_result = crazy_arithmetic(s)
        actual_result = crazy_arithmetic_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(1), 0)
        self.assertEqual(get_false_distance(1), 0)
        self.assertEqual(get_true_distance(2), 0)
        self.assertEqual(get_false_distance(2), 0)
        self.assertEqual(get_true_distance(3), 0)
        self.assertEqual(get_false_distance(3), 1)
        self.assertEqual(get_true_distance(4), 6)
        self.assertEqual(get_false_distance(4), 0)

    def test_gt_15_le_24_branch(self):
        s = "20+5"
        expected_result = crazy_arithmetic(s)
        actual_result = crazy_arithmetic_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(4), 0)
        self.assertEqual(get_true_distance(5), 0)

    def test_lt_100_branch(self):
        s = "50+2"
        expected_result = crazy_arithmetic(s)
        actual_result = crazy_arithmetic_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(4), 0)
        self.assertEqual(get_false_distance(5), 0)
        self.assertEqual(get_true_distance(6), 0)

    def test_gt_100_branch(self):
        s = "120+2"
        expected_result = crazy_arithmetic(s)
        actual_result = crazy_arithmetic_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(4), 0)
        self.assertEqual(get_false_distance(5), 0)
        self.assertEqual(get_false_distance(6), 0)

    def test_invalid_character(self):
        s = "H"
        with self.assertRaises(ValueError):
            crazy_arithmetic_instrumented(s)
        
        with self.assertRaises(ValueError):
            crazy_arithmetic(s)

        self.assertEqual(get_false_distance(2), 0)
        self.assertEqual(get_true_distance(2), 15)

    def test_empty_string(self):
        s = ""
        expected_result = crazy_arithmetic(s)
        actual_result = crazy_arithmetic_instrumented(s)

        self.assertEqual(actual_result, expected_result)
        self.assertEqual(get_true_distance(1), 0)
        self.assertEqual(get_false_distance(1), 0)
        
   