import unittest
from random import seed

from src.individual import Individual
from src.selection import selection, tournament_selection


class TestSelection(unittest.TestCase):
    def test_basic(self):
        # Test the selection function with a sample population
        population = [
            Individual(["test1"], fitness=10),
            Individual(["test2"], fitness=20),
            Individual(["test3"], fitness=30),
            Individual(["test4"], fitness=40),
            Individual(["test5"], fitness=50),
            Individual(["test6"], fitness=60),
        ]
        # set random seed for reproducibility
        seed(22)

        parent1, parent2 = selection(tournament_selection, 2, population)

        # Check if the selected individuals are from the original population
        self.assertIn(parent1, population)
        self.assertIn(parent2, population)

        # Check if the selected individuals are the ones with the lowest fitness
        self.assertEqual(parent1.get_fitness(), 10)
        self.assertEqual(parent2.get_fitness(), 10)


if __name__ == '__main__':
    unittest.main()
