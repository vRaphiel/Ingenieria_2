#!./venv/bin/python
import unittest
from random import seed

from src.genetic_algorithm import GeneticAlgorithm
from src.targets.cgi_decode_instrumented import cgi_decode_instrumented
from src.targets.crazy_arithmetic_instrumented import crazy_arithmetic_instrumented


class TestGeneticAlgorithm(unittest.TestCase):
    def test1_cgi_decode(self):
        seed(1)
        ga = GeneticAlgorithm(cgi_decode_instrumented)
        result = ga.run()
        
        self.assertEqual(16, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['RKHx:L4|8', ')y+@JY', "2+yo'% 'k", 'ke\x0c5{E', '~Iw[=\x0b7', 'TRMJB\nHU`u', ')t', 'g1Iu<J', 'T|u%a4G2@', 'x)g$ F', 'T|u%4G2@'],
                         best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)

    def test2_cgi_decode(self):
        seed(945)
        ga = GeneticAlgorithm(cgi_decode_instrumented)
        result = ga.run()
        
        self.assertEqual(76, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['$97|<+rE)1', '%r\x0b1lh:ddI', '{/\nE', 'I', 'b%6,EX7A', 'Jng\r\x0bc@0Ug', 'E', '(.}Hz', 'gUy4nSc1&', '4?^f#ql', '&,x:v', 'Vj G', 'njG', '{%mfv\x0c^aS', 'b%6EX7AW'],
                         best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)

    def test3_cgi_decode(self):
        seed(39)
        ga = GeneticAlgorithm(cgi_decode_instrumented)
        result = ga.run()
        
        self.assertEqual(2, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['&Co', 'V`NhoU', '%71ako=+', 'Z]s)^//<%', 'W$E', 'C<2,-a', '%fnNNoYE', '_\tPuc\\', 'Z;7h%|5=yz', 'aU\x0b+7[fg@F', 'DFdC', '$Zfi4', 'Ip', '<t>lxM0$2'],
                         best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)

    def test4_crazy_arithmetic(self):
        seed(1)
        ga = GeneticAlgorithm(crazy_arithmetic_instrumented)
        result = ga.run()

        self.assertEqual(232, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['51', '+n4#p^v\r', 'SGzI\x0btb', '785', '785', 'H\n', 'H\n', '+n4#p=v/]o', '+n4#p=v/]o', 'SGI\x0btb?', '[qR7{BZ&', '78', 'TP%$~Nyh', ' Wx', '18'],
                         best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)

    def test5_crazy_arithmetic(self):
        seed(945)
        ga = GeneticAlgorithm(crazy_arithmetic_instrumented)
        result = ga.run()

        self.assertEqual(42, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['b5MJ$4v', '.', 'zV', "#{y'T+1s\n+", '%', '9', '9', '26', '14', '26', '18', 'j!nl', '143'], best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)

    def test6_crazy_arithmetic(self):
        seed(39)
        ga = GeneticAlgorithm(crazy_arithmetic_instrumented)
        result = ga.run()

        self.assertEqual(48, ga.get_generation())
        fitness = ga.get_fitness_best_individual()
        self.assertEqual(0, fitness)

        best_individual = ga.get_best_individual()
        self.assertEqual(['34', 'VX=Ji:_&', '2', '82', '82', '82', 'ezLLiIQ1^', 'aFk`Y@u&', '820', 'ezLLiIQ1^', 'COH~', '26', '20'],
                         best_individual.test_suite)

        branch_coverage = ga.get_coverage_best_individual()
        self.assertEqual(100, branch_coverage)