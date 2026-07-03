from random import choice, randint
from string import printable
from typing import List

from src.individual import Individual


def get_random_character() -> str:
    return choice(printable)


def create_test_case() -> str:
    cantidadDeCaracteres = randint(1, 10)
    return ''.join(get_random_character() for _ in range(0, cantidadDeCaracteres))


def create_individual() -> Individual:
    """
    Crea un individuo con una lista de test cases.
    """
    numeroTotalDeTestCases = randint(1, 15)
    return Individual([create_test_case() for _ in range(0, numeroTotalDeTestCases)])


def create_population(population_size: int) -> List[Individual]:
    """
    Crea una población inicial de individuos.
    """
    population = []

    for i in range(0, population_size):
        population.append(create_individual())
    return population
