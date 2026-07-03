#!./venv/bin/python
import unittest
import random
from src.magic_fuzzer import MagicFuzzer
from src.my_parser import my_parser
from src.get_source_lines import get_source_lines

class TestEjercicio5(unittest.TestCase):

    def test1_three_campaigns(self):
        n = 5000
        seeds = [10, 20, 30] # Amo los multiplos de 10

        total_lines = get_source_lines(my_parser)
        target_count = max(0, total_lines - 1)

        results = []
        for sd in seeds:
            random.seed(sd)
            fuzzer = MagicFuzzer([""], my_parser, function_name_to_call=None)
            fuzzer.run_iterations(n)
            # Me quedo solo con los my_parser. Evito los HTML Tags.
            covered_my_parser = sum(1 for fn, _ in fuzzer.get_covered_locations() if fn == "my_parser")
            results.append((sd, covered_my_parser))

        self.assertEqual(len(results), len(seeds))
        for _, covered in results:
            self.assertLessEqual(covered, target_count)