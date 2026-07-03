from typing import List

from src.get_fitness import get_fitness_for_target
from src.individual import Individual

#Evalúa la población y asigna el valor de fitness a cada individuo.
def evaluate_population(population: List[Individual], target_function):

    for individual in population:
        individual.set_fitness(get_fitness_for_target(individual,target_function))


