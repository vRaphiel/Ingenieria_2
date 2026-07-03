#!./venv/bin/python
import unittest
from src.evaluate_condition import evaluate_condition, clear_maps, get_true_distance, get_false_distance, has_reached_condition

class TestEvaluateCondition(unittest.TestCase):
    def testExample(self):
        # TODO COMPLETAR
        evaluate_condition(1, "Eq", 10, 20)
        self.assertTrue(True)
        self.assertFalse(False)
        self.assertEqual(True, True)

    def setUp(self):
        clear_maps()

    def test_1_eq_int(self):
        self.assertTrue(evaluate_condition(1, "Eq", 10, 10))
        self.assertFalse(evaluate_condition(2, "Eq", 10, 20))

    def test_2_ne_int(self):
        self.assertTrue(evaluate_condition(3, "Ne", 10, 20))
        self.assertFalse(evaluate_condition(4, "Ne", 10, 10))

    def test_3_lt_gt_int(self):
        self.assertTrue(evaluate_condition(5, "Lt", 10, 20))
        self.assertFalse(evaluate_condition(6, "Gt", 10, 20))

    def test_4_le_ge_int(self):
        self.assertTrue(evaluate_condition(7, "Le", 10, 10))
        self.assertTrue(evaluate_condition(8, "Ge", 10, 10))

    def test_5_in_int(self):
        self.assertTrue(evaluate_condition(9, "In", 10, [10, 20]))
        self.assertFalse(evaluate_condition(10, "In", 5, [10, 20]))

    def test_in_distancia_minima(self):
        self.assertFalse(evaluate_condition(22, "In", 13, [11, 12, 18]))
        self.assertEqual(get_true_distance(22), 1)

        self.assertFalse(evaluate_condition(23, "In", 10, []))
        self.assertEqual(get_true_distance(23), 9223372036854775807)

    def test_6_char_comparison(self):
        self.assertTrue(evaluate_condition(11, "Eq", 'a', 'a'))
        self.assertFalse(evaluate_condition(12, "Ne", 'a', 'a'))
        self.assertTrue(evaluate_condition(13, "Lt", 'a', 'b'))
        self.assertFalse(evaluate_condition(14, "Gt", 'a', 'b'))

    def test_7_char_le_ge(self):
        self.assertTrue(evaluate_condition(15, "Le", 'a', 'a'))
        self.assertTrue(evaluate_condition(16, "Ge", 'a', 'a'))

    def test_8_char_in_dict(self):
        self.assertTrue(evaluate_condition(17, "In", 'F', {'1': 1, 'F': 15}))
        self.assertFalse(evaluate_condition(18, "In", 'Z', {'1': 1, 'F': 15}))

    def test_9_invalid_op_int_comparison(self):
        with self.assertRaises(ValueError):
            evaluate_condition(19, "Unknown", 1, 2)

    def test_10_invalid_op_char_comparison(self):
        with self.assertRaises(ValueError):
            evaluate_condition(20, "Unknown", 'a', 'b')

    def test_11_type_error_in_char_comparison(self):
        with self.assertRaises(TypeError):
            evaluate_condition(21, "Eq", 'a', 10)

    def test_12_update_maps_min(self):
        evaluate_condition(1, "Eq", 10, 20)
        evaluate_condition(1, "Eq", 10, 30)

    def test_13_missing_functions(self):
        evaluate_condition(1, "Eq", 10, 20)

        self.assertEqual(get_true_distance(1), 10)
        self.assertIsNone(get_true_distance(-1))

        self.assertEqual(get_false_distance(1), 0)
        self.assertIsNone(get_false_distance(-1))

        self.assertTrue(has_reached_condition(1))
        self.assertFalse(has_reached_condition(-1))
    
    def test_14_different_typesComparison_raiseError(self):
        with self.assertRaises(TypeError):
            evaluate_condition(1, "Eq", 10, "20")