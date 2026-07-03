from os.path import split
from random import randint
from typing import Tuple
import random

from src.individual import Individual


def single_point_crossover(parent1: Individual, parent2: Individual) -> Tuple[Individual, Individual]:
        """
        Realiza un cruce de un punto entre dos padres.
        """
        offspring1, offspring2 = None, None
        corte = random.randint(0, min(len(parent1.test_suite)-1,len(parent2.test_suite)-1))

        testSuiteCrossoverHijo1= parent1.test_suite[0:corte] + parent2.test_suite[corte:]
        testSuiteCrossoverHijo2 = parent2.test_suite[0:corte] + parent1.test_suite[corte:]

        offspring1 = Individual(testSuiteCrossoverHijo1)
        offspring2 = Individual(testSuiteCrossoverHijo2)

        return offspring1, offspring2

#crossover_prob: es la probabilidad de hacer el crossover o no. Es decir, cruzamos a los padres o creamos a los hijos sin mutacion genetica
def crossover(crossover_function, crossover_prob, parent1: Individual, parent2: Individual) -> Tuple[Individual, Individual]:
    """
    Realiza el cruce entre dos padres, dada una probabilidad.
    """
    # TODO: COMPLETAR
    offspring1, offspring2 = None, None

    randomCrossOverProb = random.random()

    if randomCrossOverProb <= crossover_prob:
        offspring1, offspring2 = crossover_function(parent1, parent2)
    else:
        offspring1 = Individual(parent1.test_suite)
        offspring2 = Individual(parent2.test_suite)

    return offspring1, offspring2

