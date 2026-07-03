#!./venv/bin/python
import unittest
from src.get_fitness import get_fitness_for_target
from src.individual import Individual
from src.targets.crazy_arithmetic_instrumented import crazy_arithmetic_instrumented

class TestGetFitnessCgiDecode(unittest.TestCase):
    def testFitnessAllBranches(self):
        self.assertEqual(5.333333333333334, get_fitness_for_target(Individual(["1+11"]), crazy_arithmetic_instrumented))
        self.assertEqual(1.986842105263158, get_fitness_for_target(Individual(["1+99"]), crazy_arithmetic_instrumented))
        self.assertEqual(3.4, get_fitness_for_target(Individual(["1+16"]), crazy_arithmetic_instrumented))
        self.assertEqual(1.986842105263158, get_fitness_for_target(Individual(["1+25"]), crazy_arithmetic_instrumented))
        self.assertEqual(1.0, get_fitness_for_target(Individual(["1+25+16+11", "1+99"]), crazy_arithmetic_instrumented))
        self.assertEqual(0.5,get_fitness_for_target(Individual(["1+25+16+11", "1+99", "s"]), crazy_arithmetic_instrumented))