#!./venv/bin/python
import unittest
import random
from src.magic_fuzzer import MagicFuzzer
from src.crashme import crashme


class TestEjercicio4(unittest.TestCase):

    def test_three_campaigns(self):
        seeds = [1,2,3]
        target = {("crashme", i) for i in range(2, 7)}

        results = []
        for seed in seeds:
            random.seed(seed)
            fuzzer = MagicFuzzer([""], crashme, function_name_to_call="crashme")

            iterations = 0
            iterations = fuzzer.run_until_covered()

            converged = target.issubset(fuzzer.get_covered_locations())
            results.append((seed, iterations if converged else None))

        self.assertEqual(results[0][1],1871)
        self.assertEqual(results[1][1], 3190)
        self.assertEqual(results[2][1], 4490)

        print("Resultados 3 campañas (seed, inputs o None):", results)
        self.assertEqual(len(results), len(seeds))