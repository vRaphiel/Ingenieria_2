#!./venv/bin/python
import unittest

from src.create_population import create_population
from src.get_fitness import get_fitness_for_target, get_branch_coverage_percentage
from src.individual import Individual
from src.targets.cgi_decode_instrumented import cgi_decode_instrumented

from src.mutate import  mutate

class TestGetFitnessCgiDecode(unittest.TestCase):
    def test01Catedra(self):
      self.assertEqual(get_fitness_for_target(Individual(["%AA"]), cgi_decode_instrumented), 2.357142857142857)

    def test02Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["\%AU"]), cgi_decode_instrumented),3.03021978021978)

    def test03Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["\%UU"]), cgi_decode_instrumented),4.53021978021978)

    def test04Catedra(self):
      self.assertEqual(get_fitness_for_target(Individual(["+"]), cgi_decode_instrumented), 6.5)

    def test05Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["Hello+Reader"]), cgi_decode_instrumented),4.972222222222222)

    def test06Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual([""]), cgi_decode_instrumented),8.5)

    def test07Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["%A"]), cgi_decode_instrumented),6.023809523809524)

    def test08Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["%A", "%", "\%1+", "%+1", "a+%AA"]) , cgi_decode_instrumented),0)

    def test09Catedra(self):
        self.assertEqual(get_fitness_for_target(Individual(["%"]), cgi_decode_instrumented),5.857142857142858)
