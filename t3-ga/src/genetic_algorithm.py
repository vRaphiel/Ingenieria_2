from random import random
from typing import List, Optional

from src.create_population import create_population
from src.crossover import single_point_crossover, crossover
from src.evaluate_population import evaluate_population
from src.get_fitness import get_branch_coverage_percentage, get_fitness_for_target
from src.individual import Individual
from src.mutate import mutate, mutation
from src.selection import selection, tournament_selection


class GeneticAlgorithm:
    def __init__(self, target_function):
        self.target_function = target_function

        self.population_size = 100
        self.tournament_size = 5
        self.p_crossover = 0.70
        self.p_mutation = 0.20

        self.generation = 0
        self.best_individual: Optional[Individual] = None
        self.fitness_best_individual = None

        self.selection_function = tournament_selection
        self.crossover_function = single_point_crossover
        self.mutation_function = mutate

    def get_best_individual(self) -> Optional[Individual]:
        return self.best_individual

    def get_fitness_best_individual(self):
        return self.fitness_best_individual

    def get_coverage_best_individual(self):
        """
        Retorna el porcentaje de cobertura de ramas del mejor individuo.
        """
        if self.best_individual is not None:
            return get_branch_coverage_percentage(self.best_individual, self.target_function)
        return 0

    def get_generation(self):
        return self.generation

    def covered_all_branches(self, fitness_individual):
        """
        Dado el fitness de un individuo, retorna True si cubre todos los objetivos.
        """
        # TODO: COMPLETAR

        return fitness_individual == 0

    def calculate_best_individual(self, population):
        """
        Guarda el mejor individuo y su fitness en las variables de instancia, self.best_individual y
        self.fitness_best_individual
        """
        # TODO: COMPLETAR
        if self.fitness_best_individual is None:
            self.best_individual = population[0]
            self.fitness_best_individual = population[0].get_fitness()

        for individual in population:
            if individual.get_fitness() < self.fitness_best_individual:
                self.best_individual = individual
                self.fitness_best_individual = individual.get_fitness()



    def run(self):
        """
        Ejecuta el algoritmo genetico.
        """
        # Generar y evaluar la poblacion inicial
        population = create_population(self.population_size)
        # TODO: COMPLETAR

        evaluate_population(population, self.target_function)

        # Imprimir el mejor valor de fitness encontrado
        self.calculate_best_individual(population)
        print("Best fitness value:" + str(self.fitness_best_individual))

        # Continuar mientras la cantidad de generaciones es menor que 1000
        # y no haya ningun individuo que cubra todos los objetivos

        while self.generation < 1000 and (not self.covered_all_branches(self.fitness_best_individual)):
            # Producir una nueva poblacion basándose en la anterior, mediante crossover y mutation.
            new_population = [] #Sin elitismo.

            while len(new_population) < self.population_size:
                # selection
                parent1, parent2 = selection(self.selection_function, self.tournament_size,population)

                # crossover
                offspring1, offspring2 = crossover(self.crossover_function, self.p_crossover, parent1, parent2)

                # mutation
                offspring1 = mutation(self.mutation_function,self.p_mutation,offspring1)
                offspring2 = mutation(self.mutation_function, self.p_mutation, offspring2)

                # Añadir los hijos a la nueva poblacion
                new_population.append(offspring1)
                new_population.append(offspring2)

            self.generation += 1

            # Una vez creada, evaluarla y reemplazar la poblacion anterior con la nueva
            # TODO: COMPLETAR
            population = new_population
            evaluate_population(population, self.target_function)

            # Imprimir el mejor valor de fitness
            self.calculate_best_individual(population)
            print("New best fitness value: " + str(self.fitness_best_individual))

        # retornar el mejor individuo de la última generacion
        return self.best_individual
